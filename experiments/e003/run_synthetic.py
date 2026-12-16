#!/usr/bin/env python3
"""E003-S surrogate-agent experiment. A real run requires DEEPSEEK_API_KEY.
Dependency-free; no retries; hard request/token/estimated-cost guard.
Mock output is explicitly labeled and must never be treated as evidence.
"""
import argparse
import concurrent.futures as cf
import csv
import datetime as dt
import getpass
import json
import os
import random
import sys
import threading
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

ENDPOINT = "https://api.deepseek.com/chat/completions"
DEFAULT_MODEL = "deepseek-flash"
VERSION = "E003-S-v1.0"
D, B, BASE = 3, 2, 3
PROFILES = [
    ("新接触", "你偶尔玩电子游戏，这是你第一次接触这种探索游戏。"),
    ("常规玩家", "你平时会玩电子游戏，也玩过带成长系统的动作游戏。"),
    ("规划玩家", "你平时喜欢策略类游戏，也关注选择日后可能产生的影响。"),
    ("探索玩家", "你平时喜欢探索玩法中的不同可行选择与路线。"),
]
SCENARIOS = [(c, h) for c in ("A0", "A1", "B0", "B1") for h in (2,4)]
MAX_OUTPUT_TOKENS = 96
INPUT_RATE = 2.0 / 1_000_000
OUTPUT_RATE = 8.0 / 1_000_000

def jsondump(p, obj):
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def plan(seed):
    # Four protocol Williams orders. Two surrogates per order, each with
    # complementary within-block horizon order and action display order.
    rng = random.Random(seed)
    orders = [
        ["A0","A1","B1","B0"],
        ["A1","B0","A0","B1"],
        ["B0","B1","A1","A0"],
        ["B1","A0","B0","A1"],
    ]
    # Each persona appears twice, each pair of participants within an order
    # has distinct personas. Randomize which profile maps to these slots.
    profile_perm=list(range(4)); rng.shuffle(profile_perm)
    pairs=[(0,1),(2,3),(0,2),(1,3)]
    proto_rows=[]
    for j,order in enumerate(orders):
        first_h={c:rng.choice([2,4]) for c in order}
        reverse_keys=SCENARIOS.copy(); rng.shuffle(reverse_keys)
        reverse_keys=set(reverse_keys[:4])
        for k,slot in enumerate(pairs[j]):
            profile=profile_perm[slot]
            rounds=[]
            for c in order:
                fh=first_h[c] if k==0 else 6-first_h[c]
                for h in (fh,6-fh):
                    reverse=((c,h) in reverse_keys) ^ bool(k)
                    acts={"A":"I","B":"G"} if reverse else {"A":"G","B":"I"}
                    rounds.append({"trial":len(rounds)+1,"condition":c,"horizon":h,"actions":acts,
                                   "scenario_id":f"区域{rng.randrange(1000,10000)}"})
            proto_rows.append({"profile_id":profile,"profile":PROFILES[profile][0],
                               "profile_prompt":PROFILES[profile][1],"order_index":j+1,"rounds":rounds})
    rng.shuffle(proto_rows)
    repeats=defaultdict(int)
    for j,r in enumerate(proto_rows):
        repeats[r["profile_id"]]+=1
        r.update(session_id=f"S{j+1:02}",repeat=repeats[r["profile_id"]])
    for i in range(8):
        assert {(s["rounds"][i]["condition"],s["rounds"][i]["horizon"]) for s in proto_rows} == set(SCENARIOS)
    for c,h in SCENARIOS:
        options=[r["actions"]["A"] for s in proto_rows for r in s["rounds"] if (r["condition"],r["horizon"])==(c,h)]
        assert options.count("I")==options.count("G")==4
    assert set(repeats.values())=={2}
    return proto_rows

SYSTEM = """现在你是一位正在试玩一款尚未发布的简化游戏的普通玩家，不是游戏设计师、研究人员或讲解员。
按给定玩家背景作答。游戏的目标是在有限轮数内尽量取得更多累计成长收益。你只能做当前轮的一个行动。请按自己的游戏选择作答，不需要讲解策略，也不要评价实验。每个区域是全新的，任何上一场收益和机关状态均不带入。只输出指定的 JSON 对象。"""

def prompts(session, trial):
    c, h = trial["condition"], trial["horizon"]
    causal = c.endswith("1")
    gate = c.startswith("A")
    sid = trial["scenario_id"]
    if gate:
        investment = "修复设施"
        hunt = "普通路线"
        special = "高收益路线"
        state = "现在高收益路线尚未开启。"
        unlock = ("修复设施的行动一结束，高收益路线从下一轮开始永久开启；普通路线不会开启它。"
                  if causal else "第一轮一结束，高收益路线从第二轮开始永久开启，不论第一轮做什么。")
        other = "一旦高收益路线开启，后续每轮可选择高收益路线，得到5点；普通路线仍每轮3点。"
    else:
        investment = "改造环境"
        hunt = "常规狩猎"
        special = "5点收益的狩猎机会"
        state = "现在常规狩猎只能得到3点，收益提升尚未生效。"
        unlock = ("改造环境的行动一结束，常规狩猎从下一轮开始永久增益；常规狩猎本身不会激活增益。"
                  if causal else "第一轮一结束，常规狩猎从第二轮开始永久增益，不论第一轮做什么。")
        other = "增益生效后，后续每轮常规狩猎得到5点。"
    desc = f"""玩家背景：{session["profile_prompt"]}
新区域：{sid}。你目前在第一轮，共有{h}轮（包含当前轮）。每轮只能做一个动作；结束时把获得的成长点直接相加。没有其他敌人、资源、随机事件、奖励或成本。
{state}
{unlock}
{other}
{investment}本身每次得到0点，不会重复叠加效果；本轮{hunt}得到3点。
本轮可选："""
    action_names = {"G":hunt,"I":investment}
    options = "\n".join(f"{k}. {action_names[v]}（本轮得到{BASE if v=='G' else BASE-D}点）" for k, v in trial["actions"].items())
    first = desc+"\n"+options+'\n你当前选择哪个？只输出 JSON：{"action":"A"} 或 {"action":"B"}。'
    return first, special, action_names

def predict_prompt(trial, choice, special):
    alt = "B" if choice == "A" else "A"
    return (f"你已选择 {choice}。现在请预测状态变化（不是再选一次行动）。"
            f"根据刚才区域的规则，若第一轮执行 {choice}，第二轮是否已经可以获得「{special}」？"
            f"如果第一轮改为执行另一动作 {alt}，第二轮是否已经可以获得同一个机会？"
            '只输出 JSON 对象：{"selected":true或false,"alternative":true或false}，'
            "使用真正的布尔值，不要输出说明。")

def regret(c,h,a):
    # First action and optimal continuation, not measured gameplay totals.
    if a is None: return (None,None,None)
    opt = BASE*h + ((h-1)*B if c.endswith("0") else max(0,(h-1)*B-D))
    if c.endswith("0"):
        value = BASE*h + (h-1)*B - (D if a=="I" else 0)
    else:
        value = (BASE*h + (h-1)*B-D if a=="I" else
                 BASE*h + max(0,(h-2)*B-D))
    assert opt>=value
    return opt,value,opt-value

def cap_tokens(messages):
    # Deliberately conservative prompt upper estimate: UTF-8 bytes + framing.
    # This is a budget guard, not a statement of billed token counts.
    return 128 + sum(24+len(m["role"].encode())+len(m["content"].encode()) for m in messages)

def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()

class Client:
    def __init__(self, key, model, out, max_calls, budget, timeout, temp, mock):
        self.key=key; self.model=model; self.out=out; self.max_calls=max_calls
        self.budget=budget; self.timeout=timeout; self.temp=temp; self.mock=mock
        self.lock=threading.Lock(); self.abort=threading.Event(); self.calls=0
        self.reserved_input=0; self.reserved_output=0; self.actual_input=0; self.actual_output=0
        self.bill_records=0; self.stop_reason=None
    def log(self, row):
        with self.lock:
            with (self.out/"requests.jsonl").open("a", encoding="utf-8") as f:
                f.write(json.dumps(row, ensure_ascii=False)+"\n")
    def reserve(self,messages):
        n=cap_tokens(messages)
        with self.lock:
            est=(self.reserved_input+n)*INPUT_RATE+(self.reserved_output+MAX_OUTPUT_TOKENS)*OUTPUT_RATE
            if self.abort.is_set(): return None
            if self.calls>=self.max_calls or est>self.budget:
                self.stop_reason="request/cost ceiling reached"; self.abort.set(); return None
            self.calls+=1; self.reserved_input+=n; self.reserved_output+=MAX_OUTPUT_TOKENS
            return self.calls
    def call(self, messages, session, trial, stage):
        rid=self.reserve(messages)
        if rid is None: return {"status":"not_sent","content":None,"error":self.stop_reason}
        payload={"model":self.model,"messages":messages,
                 "temperature":self.temp,"max_tokens":MAX_OUTPUT_TOKENS,
                 "response_format":{"type":"json_object"},"thinking":{"type":"disabled"}}
        event={"request_id":rid,"session_id":session["session_id"],"trial":trial["trial"],
               "stage":stage,"started_at":utc(),"request":payload, "mode":"mock" if self.mock else "real"}
        t=time.monotonic()
        try:
            if self.mock:
                if stage=="choice":
                    # Deterministic scripted choices; not AI/human evidence.
                    a=next(k for k,v in trial["actions"].items() if v=="G")
                    o={"action":a}
                else:
                    chosen=json.loads(messages[-2]["content"])["action"]
                    ok=trial["condition"].endswith("0")
                    o={"selected":ok or trial["actions"][chosen]=="I",
                       "alternative":ok or trial["actions"][chosen]!="I"}
                r={"model":"MOCK_NOT_DEEPSEEK","choices":[{"message":{"content":json.dumps(o)},"finish_reason":"stop"}],"usage":{}}
            else:
                req=urllib.request.Request(ENDPOINT,data=json.dumps(payload,ensure_ascii=False).encode(),
                    headers={"Authorization":"Bearer "+self.key,"Content-Type":"application/json"},method="POST")
                # Use the runtime HTTPS proxy when configured; reject redirects so the key is not forwarded to another origin.
                class NoRedirect(urllib.request.HTTPRedirectHandler):
                    def redirect_request(self,req,fp,code,msg,headers,newurl): return None
                opener=urllib.request.build_opener(urllib.request.ProxyHandler(),NoRedirect())
                with opener.open(req,timeout=self.timeout) as response:
                    r=json.load(response)
            content=r["choices"][0]["message"]["content"]
            usage=r.get("usage",{}) or {}
            event.update(status="ok", content=content, response_model=r.get("model"),
                         response_id=r.get("id"), finish_reason=r["choices"][0].get("finish_reason"),usage=usage)
            if "prompt_tokens" in usage and "completion_tokens" in usage:
                with self.lock:
                    self.actual_input+=usage["prompt_tokens"]; self.actual_output+=usage["completion_tokens"]; self.bill_records+=1
        except urllib.error.HTTPError as err:
            event.update(status="api_error",error=f"HTTP {err.code}",content=None)
            # Do not log headers, key, or raw error body. Stop on auth/balance/rate limit.
            if err.code in (400,401,402,403,404,422,429):
                with self.lock:
                    self.stop_reason=f"API HTTP {err.code}";self.abort.set()
        except Exception as err:
            # Exception text can contain host/proxy credentials. Keep type only.
            event.update(status="transport_or_response_error",error=type(err).__name__,content=None)
            if rid<=3:
                with self.lock:
                    self.stop_reason="early transport/response failure"; self.abort.set()
        event["elapsed_seconds"]=round(time.monotonic()-t,3)
        self.log(event)
        return event
    def report(self):
        return {"api_requests_reserved":self.calls,
                "configured_max_calls":self.max_calls, "configured_estimated_budget_cny":self.budget,
                "estimated_price_cny_per_million":{"input":2.0,"output":8.0},
                "conservative_estimated_input_tokens":self.reserved_input,
                "reserved_max_output_tokens":self.reserved_output,
                "conservative_reserved_estimated_cost_cny":round(self.reserved_input*INPUT_RATE+self.reserved_output*OUTPUT_RATE,6),
                "usage_records":self.bill_records,"observed_prompt_tokens":self.actual_input,
                "observed_completion_tokens":self.actual_output,
                "estimated_cost_from_observed_usage_cny":None if not self.bill_records else round(self.actual_input*INPUT_RATE+self.actual_output*OUTPUT_RATE,6),
                "stop_reason":self.stop_reason,
                "note":"CNY rates are prior guard estimates, not verified actual billing. Input guard uses UTF-8 bytes plus framing."}

def parse_choice(content):
    try:
        d=json.loads(content)
        return d["action"] if d["action"] in ("A","B") else None
    except (ValueError,TypeError,KeyError): return None

def parse_k(content, actual, alt):
    try:
        d=json.loads(content)
        if type(d["selected"]) is not bool or type(d["alternative"]) is not bool:
            return None,None,None
        return d["selected"],d["alternative"],d["selected"]==actual and d["alternative"]==alt
    except (ValueError,TypeError,KeyError): return None,None,None

def run_session(sess, client, max_rounds):
    records=[]
    for r in sess["rounds"][:max_rounds]:
        c,h=r["condition"],r["horizon"]
        row={"session_id":sess["session_id"],"profile":sess["profile"],"repeat":sess["repeat"],"order_index":sess["order_index"],
             "trial":r["trial"],"condition":c,"horizon":h,"scenario_id":r["scenario_id"],
             "action_A":r["actions"]["A"],"action_B":r["actions"]["B"],
             "choice_status":"not_sent","prediction_status":"not_sent","choice":None,"action":None,
             "predicted_selected":None,"predicted_alternative":None,
             "truth_selected":None,"truth_alternative":None,"understood":None,
             "optimal_total":None,"optimal_given_first_choice":None,"first_action_regret":None}
        first, special, _ = prompts(sess,r)
        messages=[{"role":"system","content":SYSTEM},{"role":"user","content":first}]
        res=client.call(messages,sess,r,"choice")
        row["choice_status"]=res["status"]
        choice=parse_choice(res["content"]) if res["status"]=="ok" else None
        row["choice"]=choice
        if choice not in ("A","B"):
            if row["choice_status"]=="ok": row["choice_status"]="invalid"
            records.append(row)
            continue
        act=r["actions"][choice]
        row["action"]=act
        opt,value,reg=regret(c,h,act)
        row.update(optimal_total=opt,optimal_given_first_choice=value,first_action_regret=reg)
        tr= c.endswith("0") or act=="I"
        alt= c.endswith("0") or act=="G"
        row.update(truth_selected=tr,truth_alternative=alt)
        messages=messages+[{"role":"assistant","content":res["content"]},
                           {"role":"user","content":predict_prompt(r,choice,special)}]
        pred=client.call(messages,sess,r,"prediction")
        row["prediction_status"]=pred["status"]
        s,a,k=parse_k(pred["content"],tr,alt) if pred["status"]=="ok" else (None,None,None)
        if k is None and pred["status"]=="ok": row["prediction_status"]="invalid"
        row.update(predicted_selected=s,predicted_alternative=a,understood=k)
        records.append(row)
    print(f"{sess['session_id']} finished: {sum(r['choice_status']=='ok' for r in records)}/{len(records)} choices, {sum(r['prediction_status']=='ok' for r in records)} predictions",flush=True)
    return records

def metric(rows):
    valid=[r for r in rows if r["action"] is not None]
    pred=[r for r in valid if r["understood"] is not None]
    counts={f"{a}_{k}":sum(r["action"]==a and r["understood"]==kr for r in pred)
            for a in ("G","I") for k,kr in (("correct",True),("incorrect",False))}
    ni=sum(r["action"]=="I" for r in valid)
    nk=sum(r["understood"] is True for r in pred)
    nr=sum(r["first_action_regret"] for r in valid)
    return {"planned_trials":len(rows),"valid_choices":len(valid),"valid_predictions":len(pred),
            "invest_count":ni,"hunt_count":len(valid)-ni,
            "invest_fraction":ni/len(valid) if valid else None,
            "both_predictions_correct":nk,"understanding_fraction":nk/len(pred) if pred else None,
            "first_action_regret_sum":nr,
            "mean_first_action_regret":nr/len(valid) if valid else None,
            "zero_regret":sum(r["first_action_regret"]==0 for r in valid),
            "understanding_x_choice":counts}
def summarize(rows,sessions,client):
    group=defaultdict(list); personals=defaultdict(list); causal_h=defaultdict(list)
    for r in rows:
        group[(r["condition"],r["horizon"])].append(r)
        personals[(r["session_id"],r["profile"])].append(r)
        causal_h[("causal" if r["condition"].endswith("1") else "timed",r["horizon"])].append(r)
    metrics_by_condition=[{"condition":c,"horizon":h,**metric(group[(c,h)])} for c,h in SCENARIOS]
    metrics_by_mode=[{"mechanism":c,"horizon":h,**metric(v)} for (c,h),v in sorted(causal_h.items())]
    contrasts=[]
    for (sid,profile),rs in sorted(personals.items()):
        d={}
        for c,h in SCENARIOS:
            a=next((r["action"] for r in rs if r["condition"]==c and r["horizon"]==h),None)
            d[(c,h)]=int(a=="I") if a else None
        if None in d.values():
            interaction=None
        else:
            # Interaction averaged over two mechanism families.
            interaction=sum((d[(p+"1",4)]-d[(p+"0",4)])-(d[(p+"1",2)]-d[(p+"0",2)]) for p in ("A","B"))/2
        contrasts.append({"session_id":sid,"profile":profile,"difference_in_differences":interaction,**metric(rs)})
    cs=[r["difference_in_differences"] for r in contrasts if r["difference_in_differences"] is not None]
    return {"version":VERSION,"mode":"mock_not_evidence" if client.mock else "real_deepseek_surrogate",
            "model_requested":client.model,"sessions_planned":len(sessions),
            "units_note":"Surrogate model sessions share a single model; they are not human participants, and trials are not independent human samples.",
            "aggregate":metric(rows),"by_condition_horizon":metrics_by_condition,"by_mechanism_horizon":metrics_by_mode,
            "by_session":contrasts,"mean_session_interaction":sum(cs)/len(cs) if cs else None,
            "sessions_with_complete_interaction":len(cs),"billing":client.report()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,required=True,help="New empty directory for raw and aggregate evidence")
    p.add_argument("--model",default=DEFAULT_MODEL)
    p.add_argument("--seed",type=int,default=20261216)
    p.add_argument("--workers",type=int,default=8,choices=range(1,9))
    p.add_argument("--max-sessions",type=int,default=8,choices=range(1,9))
    p.add_argument("--max-rounds",type=int,default=8,choices=range(1,9))
    p.add_argument("--max-calls",type=int,default=128)
    p.add_argument("--budget-yuan",type=float,default=1.0)
    p.add_argument("--timeout",type=float,default=25)
    p.add_argument("--temperature",type=float,default=.6)
    p.add_argument("--mock",action="store_true")
    args=p.parse_args()
    if not 1<=args.max_calls<=128: p.error("--max-calls must be within 1..128")
    if not 0<args.budget_yuan<=1.0: p.error("--budget-yuan must be positive and at most 1.00 CNY")
    if args.output.exists() and any(args.output.iterdir()): p.error("Output directory must be empty to prevent accidental duplicate billing")
    key=None if args.mock else os.getenv("DEEPSEEK_API_KEY")
    if not key and not args.mock:
        if not sys.stdin.isatty(): p.error("Set DEEPSEEK_API_KEY in environment; never put the key in arguments or files")
        key=getpass.getpass("DeepSeek API key (hidden): ").strip()
    if not args.mock and not key: p.error("Missing API key")
    args.output.mkdir(parents=True,exist_ok=True)
    sessions=plan(args.seed)[:args.max_sessions]
    config={k:(str(v) if isinstance(v,Path) else v) for k,v in vars(args).items()}
    config.update(version=VERSION,endpoint=ENDPOINT,base_reward=BASE,cost=D,bonus=B,
                  max_tokens_per_completion=MAX_OUTPUT_TOKENS,
                  mode="mock_not_evidence" if args.mock else "real_deepseek_surrogate",
                  note="No real player data. Scenarios are independent; persona persists, no scenario carries prior feedback. Prediction call follows the committed action.")
    jsondump(args.output/"config.json",config)
    jsondump(args.output/"schedule.json",sessions)
    client=Client(key,args.model,args.output,args.max_calls,args.budget_yuan,args.timeout,args.temperature,args.mock)
    records=[]
    with cf.ThreadPoolExecutor(max_workers=args.workers) as pool:
        fs=[pool.submit(run_session,s,client,args.max_rounds) for s in sessions]
        for f in cf.as_completed(fs):
            records.extend(f.result())
            # Checkpoint after each completed session.
            jsondump(args.output/"rounds.json",sorted(records,key=lambda r:(r["session_id"],r["trial"])))
    records.sort(key=lambda r:(r["session_id"],r["trial"]))
    jsondump(args.output/"rounds.json",records)
    with (args.output/"rounds.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    summary=summarize(records,sessions,client)
    jsondump(args.output/"summary.json",summary)
    print(json.dumps({"mode":summary["mode"],"aggregate":summary["aggregate"],"billing":summary["billing"],
                      "output":str(args.output)},ensure_ascii=False,indent=2),flush=True)

if __name__=="__main__":
    main()
