#!/usr/bin/env python3
"""E003a V1.0 deterministic baseline; Python 3 standard library only.

Run: python e003_baseline.py [--out-dir PATH]
Enumeration and dynamic programming use separately implemented state transitions.
The analytic oracle is only consulted after simulation.
"""
from __future__ import annotations
import argparse
import csv
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
from random import Random
from statistics import mean

VERSION = "E003 protocol V1.0"
IMPLEMENTATION_VERSION = "E003a 1.0"
HUNT, INVEST, HIGH = "HUNT", "INVEST", "HIGH_ROUTE"
ORDER = (HUNT, INVEST, HIGH)
CONDITIONS = ("A0", "A1", "B0", "B1")


def actions(condition, remaining, active, d, b):
    """Explicit legal actions; reward shown to the player."""
    if not remaining:
        return {}
    out = {HUNT: 3 if condition.startswith("A") or not active else 3+b,
           INVEST: 3-d}
    if condition.startswith("A") and active:
        out[HIGH] = 3+b
    return out


def transition(condition, remaining, active, a, d, b):
    """Simulator transition. The effect updates for the next step only."""
    legal = actions(condition, remaining, active, d, b)
    if a not in legal:
        raise ValueError(f"illegal action {a} in {condition}, {remaining}, {active}")
    return remaining-1, active or condition.endswith("0") or a == INVEST, legal[a]


def state_dict(condition, remaining, active, d, b):
    return {
        "remaining": remaining, "effect_active": active,
        "actions_rewards": actions(condition, remaining, active, d, b),
    }


def enumerate_traces(condition, remaining, active, d, b):
    """Exhaustively construct every legal path and explicit transition, no pruning."""
    if remaining == 0:
        return [dict(trajectory=[], total=0)]
    found = []
    for a in actions(condition, remaining, active, d, b):
        t, f, reward = transition(condition, remaining, active, a, d, b)
        step = {
            "state": state_dict(condition, remaining, active, d, b),
            "action": a, "reward": reward,
            "next_state": state_dict(condition, t, f, d, b),
            "visible_info": {
                "remaining": remaining, "current_rewards": actions(condition, remaining, active, d, b),
                "investment_reward": 3-d,
                "high_value_reward": 3+b,
                "trigger": "FIRST_ACTION" if condition.endswith("0") else "INVEST",
                "effect_active": active,
                "effect_begins": "NEXT_ACTION",
            },
        }
        for suffix in enumerate_traces(condition, t, f, d, b):
            found.append(dict(trajectory=[step]+suffix["trajectory"], total=reward+suffix["total"]))
    return found


@lru_cache(None)
def dp_value(condition, remaining, effect_active, d, b):
    """Independent Bellman recursion: does not call actions/transition/enumerate_traces."""
    if remaining <= 0:
        return 0, ()
    # Model cases expressed differently from the explicit simulator.
    can_unlock_by_time = condition in ("A0", "B0")
    future_if_no_investment = bool(effect_active or can_unlock_by_time)
    if condition in ("B0", "B1"):
        hunting_payoff = 3+b if effect_active else 3
    else:
        hunting_payoff = 3
    values = [
        (HUNT, hunting_payoff + dp_value(condition, remaining-1, future_if_no_investment, d, b)[0]),
        (INVEST, (3-d) + dp_value(condition, remaining-1, True, d, b)[0]),
    ]
    if condition in ("A0", "A1") and effect_active:
        values.append((HIGH, 3+b+dp_value(condition, remaining-1, True, d, b)[0]))
    best = max(v for _, v in values)
    return best, tuple(a for a, v in values if v == best)


def rollout(condition, H, d, b, depth=None, random_agent=None):
    """Receding-horizon; a new exact truncated plan is solved each action."""
    actual_remaining, active = H, False
    trajectory, total = [], 0
    while actual_remaining:
        legal = actions(condition, actual_remaining, active, d, b)
        if random_agent is None:
            planned_depth = min(depth, actual_remaining)
            plan_value, tied_best = dp_value(condition, planned_depth, active, d, b)
            a = next(x for x in ORDER if x in tied_best)
        else:
            planned_depth, plan_value, tied_best = None, None, ()
            a = random_agent.choice(list(legal))
        t, f, reward = transition(condition, actual_remaining, active, a, d, b)
        trajectory.append({
            "state": state_dict(condition, actual_remaining, active, d, b),
            "action": a, "reward": reward,
            "next_state": state_dict(condition, t, f, d, b),
            "visible_info": {
                "remaining": actual_remaining, "current_rewards": legal,
                "investment_reward": 3-d, "high_value_reward": 3+b,
                "trigger": "FIRST_ACTION" if condition.endswith("0") else "INVEST",
                "effect_active": active, "effect_begins": "NEXT_ACTION",
            },
            "planned_depth": planned_depth, "plan_value": plan_value, "plan_ties": list(tied_best),
        })
        total += reward
        actual_remaining, active = t, f
    return {"agent_depth": depth if random_agent is None else "random", "trajectory": trajectory,
            "first_action": trajectory[0]["action"] if trajectory else None, "total": total}


def oracle(condition,H,d,b):
    m=(H-1)*b-d
    if condition.endswith("0"):
        total=3*H+(H-1)*b if H else 0
        first=[HUNT] if H else []
        greedy=total
    else:
        greedy=3*H
        total=greedy+max(0,m)
        first=[] if H==0 else ([INVEST] if m>0 else ([HUNT] if m<0 else [HUNT,INVEST]))
    return {"margin": m, "optimal_total":total, "greedy_total":greedy, "gap":total-greedy,
            "optimal_first_choices": first}


def first_choices(traces):
    best=max(t["total"] for t in traces)
    choices=tuple(a for a in ORDER if any(t["trajectory"] and t["trajectory"][0]["action"]==a and t["total"]==best for t in traces))
    return best,choices


def run(out_dir):
    out_dir.mkdir(parents=True,exist_ok=True)
    raw, rows, agents, failures = [], [], [], []
    states_checked = 0
    random_agent=Random(20261216)
    for condition,H,d,b in product(CONDITIONS,range(1,5),range(1,4),range(1,5)):
        traces=enumerate_traces(condition,H,False,d,b)
        enum_total,enum_first=first_choices(traces)
        dp_total,dp_first=dp_value(condition,H,False,d,b)
        expected=oracle(condition,H,d,b)
        ladder=[rollout(condition,H,d,b,k) for k in range(1,5)]
        ladder.append(rollout(condition,H,d,b,random_agent=random_agent))
        greedy=ladder[0]["total"]
        gap=enum_total-greedy
        # Cross-check all reachable suffix states as well as both flags at t=0.
        errors=[]
        seen={(0,False),(0,True),(H,False)}
        for path in traces:
            for step in path["trajectory"]:
                for st in (step["state"], step["next_state"]):
                    seen.add((st["remaining"],st["effect_active"]))
        for t,f in sorted(seen):
            es=first_choices(enumerate_traces(condition,t,f,d,b))
            ds=dp_value(condition,t,f,d,b)
            states_checked+=1
            if es!=ds:
                errors.append(f"state(t={t},active={f}): enumeration={es}, DP={ds}")
        if (enum_total,enum_first)!=(dp_total,dp_first):
            errors.append("initial enumeration/DP mismatch")
        if (enum_total, list(enum_first), greedy, gap)!=(expected["optimal_total"],expected["optimal_first_choices"],expected["greedy_total"],expected["gap"]):
            errors.append("analytic oracle mismatch")
        if ladder[3]["total"] != enum_total:
            errors.append("depth 4 must be fully optimal")
        if any(ladder[k]["total"] > ladder[k+1]["total"] for k in range(3)):
            errors.append("planning depth ladder decreased")
        if ladder[0]["first_action"] != HUNT:
            errors.append("greedy first action is not HUNT")
        if ladder[3]["first_action"] != enum_first[0]:
            errors.append("depth4 tie target mismatch")
        if errors:
            failures.append({"condition":condition,"H":H,"d":d,"b":b,"errors":errors})
        # Each legal trajectory contains its actions, actual rewards, visible info, and states.
        record={"protocol_version": VERSION,"implementation_version":IMPLEMENTATION_VERSION,
                "condition":condition,"mechanism":condition[0],"H":H,"d":d,"b":b,
                "oracle_expected":expected,"enumeration":{"optimal_total":enum_total,
                                                         "optimal_first_choices":list(enum_first),
                                                         "legal_trace_count":len(traces),
                                                         "traces":traces},
                "dp":{"optimal_total":dp_total,"optimal_first_choices":list(dp_first)},
                "greedy_total":greedy,"gap":gap,"passes":not errors,"errors":errors,
                "ladder":ladder}
        raw.append(record)
        rows.append({"protocol_version":VERSION,"condition":condition,"mechanism":condition[0],
                     "H":H,"d":d,"b":b,"margin":expected["margin"],
                     "enumeration_optimal_total":enum_total,"dp_optimal_total":dp_total,
                     "greedy_total":greedy,"gap":gap,
                     "optimal_first_choices":"|".join(enum_first),"ties":len(enum_first)>1,
                     "legal_trace_count":len(traces),"states_checked":len(seen),
                     "oracle_expected_total":expected["optimal_total"],"passes":not errors,
                     "errors":" | ".join(errors)})
        for row in ladder:
            agents.append({"condition":condition,"H":H,"d":d,"b":b,
                           "agent_depth":row["agent_depth"],"first_action":row["first_action"],
                           "total":row["total"],"optimal_total":enum_total,
                           "gap":enum_total-row["total"],"gain_over_greedy":row["total"]-greedy,
                           "actions":"|".join(s["action"] for s in row["trajectory"]),
                           "rewards":"|".join(str(s["reward"]) for s in row["trajectory"]),
                           "passes":not errors})
    summaries={}
    for c in CONDITIONS:
        r=[x for x in rows if x["condition"]==c]
        depth={}
        for k in (1,2,3,4,"random"):
            a=[x for x in agents if x["condition"]==c and x["agent_depth"]==k]
            depth[str(k)]={"first_invest_count":sum(x["first_action"]==INVEST for x in a),
                           "gain_sum":sum(x["gain_over_greedy"] for x in a),
                           "mean_gain":mean(x["gain_over_greedy"] for x in a)}
        by_h={}
        for h in range(1,5):
            rh=[x for x in r if x["H"]==h]
            by_h[str(h)] = {"n":len(rh),"strict_invest":sum(x["optimal_first_choices"]==INVEST for x in rh),
                            "strict_hunt":sum(x["optimal_first_choices"]==HUNT for x in rh),
                            "ties":sum(x["ties"] for x in rh),"gap_sum":sum(x["gap"] for x in rh)}
        summaries[c]={"n":len(r),"passed":sum(x["passes"] for x in r),"gap_sum":sum(x["gap"] for x in r),
                      "mean_gap":mean(x["gap"] for x in r),"legal_trace_count":sum(x["legal_trace_count"] for x in r),
                      "strict_invest":sum(x["optimal_first_choices"]==INVEST for x in r),
                      "strict_hunt":sum(x["optimal_first_choices"]==HUNT for x in r),
                      "ties":sum(x["ties"] for x in r),
                      "depth_ladder":depth,"by_H":by_h}
    # Frozen aggregate expectations independent of the simulator.
    aggregate_checks = []
    for c,s in summaries.items():
        if c.endswith("1"):
            actual=(s["strict_invest"],s["strict_hunt"],s["ties"],s["gap_sum"])
            expected=(27,16,5,113)
            horizon= [(s["by_H"][str(h)]["strict_invest"],s["by_H"][str(h)]["strict_hunt"],
                       s["by_H"][str(h)]["ties"],s["by_H"][str(h)]["gap_sum"]) for h in range(1,5)]
            exp_h=[(0,12,0,0),(6,3,3,10),(10,1,1,37),(11,0,1,66)]
            exp_depth=[(0,0),(18,90),(26,112),(27,113)]
        else:
            actual=(s["strict_invest"],s["strict_hunt"],s["ties"],s["gap_sum"])
            expected=(0,48,0,0)
            horizon=[(s["by_H"][str(h)]["strict_invest"],s["by_H"][str(h)]["strict_hunt"],
                      s["by_H"][str(h)]["ties"],s["by_H"][str(h)]["gap_sum"]) for h in range(1,5)]
            exp_h=[(0,12,0,0)]*4
            exp_depth=[(0,0)]*4
        actual_depth=[(s["depth_ladder"][str(k)]["first_invest_count"],s["depth_ladder"][str(k)]["gain_sum"]) for k in range(1,5)]
        aggregate_checks.append({"condition":c,"counts_and_gap":actual,"expected_counts_and_gap":expected,
                                 "by_H":horizon,"expected_by_H":exp_h,
                                 "depth_ladder":actual_depth,"expected_depth_ladder":exp_depth,
                                 "passes":actual==expected and horizon==exp_h and actual_depth==exp_depth})
    # Explicit benchmark sample validation, plus illegal-high-route and no-stacking checks.
    tests=[]
    def check(name, observed, expected):
        tests.append({"name":name,"observed":observed,"expected":expected,"passes":observed==expected})
    for c,h,d,b,total,gap in [("A1",2,3,4,7,1),("B1",2,1,4,9,3),
                             ("A1",1,1,4,3,0),("B1",2,1,1,6,0)]:
        match=next(x for x in rows if (x["condition"],x["H"],x["d"],x["b"])==(c,h,d,b))
        check(f"{c}-H{h}-d{d}-b{b}",[match["enumeration_optimal_total"],match["gap"]],[total,gap])
    for c in CONDITIONS:
        check(f"{c}: terminal",actions(c,0,True,1,1),{})
        check(f"{c}: repeated INVEST remains one flag",transition(c,2,True,INVEST,1,4),(1,True,2))
        # first-step high route is illegal in A; in B never an action
        try:
            transition(c,2,False,HIGH,1,4)
            legal_high=True
        except ValueError:
            legal_high=False
        check(f"{c}: inaccessible HIGH_ROUTE blocked",legal_high,False)
    for c in ("A1","B1"):
        # Delaying investment by one loses exactly b, independent from first-action formulas.
        H,d,b=4,2,3
        traces=enumerate_traces(c,H,False,d,b)
        ideal=(INVEST,HIGH,HIGH,HIGH) if c=="A1" else (INVEST,HUNT,HUNT,HUNT)
        delayed=(HUNT,INVEST,HIGH,HIGH) if c=="A1" else (HUNT,INVEST,HUNT,HUNT)
        lookup={tuple(t["action"] for t in p["trajectory"]):p["total"] for p in traces}
        check(f"{c}: one-step investment delay costs b",lookup[ideal]-lookup[delayed],b)
    summary={"protocol_version":VERSION,"implementation_version":IMPLEMENTATION_VERSION,
             "configurations":len(rows),"passed_configurations":sum(x["passes"] for x in rows),
             "cross_checked_suffix_states":states_checked,
             "enumerated_legal_trajectories":sum(x["legal_trace_count"] for x in rows),
             "condition_summaries":summaries,"aggregate_checks":aggregate_checks,
             "explicit_checks":tests,"failures":failures,
             "overall_pass":len(rows)==192 and not failures and all(x["passes"] for x in aggregate_checks+tests),
             "random_seed":20261216,
             "interpretation":"Deterministic implementation and analytic prediction are consistent iff overall_pass; not evidence of human behavior, enjoyment, or creativity."}
    for name,data in (("baseline_configs.csv",rows),("baseline_strategy_ladder.csv",agents)):
        with (out_dir/name).open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    (out_dir/"baseline_raw.json").write_text(json.dumps(raw,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    (out_dir/"baseline_summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False,indent=2))
    return summary


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir",type=Path,default=Path(__file__).parent/"baseline_results")
    args=parser.parse_args()
    result=run(args.out_dir)
    raise SystemExit(0 if result["overall_pass"] else 1)
