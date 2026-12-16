#!/usr/bin/env python3
"""Q1.3 exploratory grammar feasibility pilot; not E004, not creative/fun proof.

Single predetermined program family: hunt A/B with shared action time,
direct scalar growth drops, and a temporary ecological counter q.
All 32 parameter programs x 12 contexts, including negative results.
No API or dependencies. A relative heuristic's best and worst tie continuations
are evaluated to avoid confounding a planning benefit with tie-breaking.
"""
from itertools import product
from dataclasses import dataclass, asdict
from functools import lru_cache
from collections import Counter
from pathlib import Path
import csv
import json

@dataclass(frozen=True)
class Spec:
    # L×P: A causes q+=1; X×P: payoff event optionally spends q.
    # C×R: conditional payoff, or C×A: conditional additional action.
    downstream: str
    reset: bool
    threshold: int
    bonus: int
    opportunity_cost: int

def legal(q, s):
    a = [("A", 3 - s.opportunity_cost), ("B", 3)]
    if q >= s.threshold:
        if s.downstream == "reward":
            a[-1] = ("B", 3+s.bonus)
        else:
            a.append(("E", 3+s.bonus))
    return a

def update(q, a, s, ablate_source=False):
    if a == "A":
        return q if ablate_source else min(q+1, 2)
    payout = (s.downstream == "reward" and a == "B") or (s.downstream == "gate" and a == "E")
    return 0 if s.reset and payout else q

def evaluator(s, ablate_source=False):
    @lru_cache(None)
    def optimal(q, h):
        if not h: return 0
        return max(r + optimal(update(q,a,s,ablate_source),h-1) for a,r in legal(q,s))
    @lru_cache(None)
    def greedy(q, h, tie):
        if not h: return 0
        immediate = max(r for a,r in legal(q,s))
        # Greedy policies may choose any immediate maximizing action.
        # best ties grants oracle assistance only within that set.
        vals=[r+greedy(update(q,a,s,ablate_source),h-1,tie)
              for a,r in legal(q,s) if r == immediate]
        return max(vals) if tie == "best" else min(vals)
    def brute(q, h):
        # Independent complete action-sequence traversal (same rule interpreter).
        if not h: return [0]
        return [r+v for a,r in legal(q,s)
                for v in brute(update(q,a,s,ablate_source),h-1)]
    def observe(q,h):
        opt=optimal(q,h)
        assert opt == max(brute(q,h))
        first = [a for a,r in legal(q,s)
                 if r+optimal(update(q,a,s,ablate_source),h-1)==opt]
        good=greedy(q,h,"best")
        bad=greedy(q,h,"worst")
        assert opt >= good >= bad
        return opt, good, bad, first
    return observe

def cases():
    return (Spec(field, reset, tau, b, d)
            for field, reset, tau, b, d
            in product(("reward","gate"), (False,True),(1,2),(1,3),(0,1)))

def main():
    programs=[]
    contexts=[]
    score_signatures=set()
    for i,s in enumerate(cases(),1):
        eval=evaluator(s)
        control=evaluator(s,True)
        this=[]
        for q,h in product(range(3),range(1,5)):
            opt, good,bad, first=eval(q,h)
            copt,cgood,cbad,cfirst=control(q,h)
            row=dict(id=i, **asdict(s), q=q,h=h, optimal=opt,
                greedy_best=good,greedy_worst=bad, optimal_first="/".join(first),
                best_tie_gap=opt-good, control_optimal=copt,control_greedy_best=cgood,
                control_gap=copt-cgood,control_first="/".join(cfirst))
            this.append(row)
        contexts += this
        strict_A=any(r["optimal_first"]=="A" for r in this)
        strict_other=any(r["optimal_first"] in {"B","E"} for r in this)
        T=strict_A and strict_other
        L=any(r["best_tie_gap"]>0 for r in this)
        # Only a payoff/greedy score fingerprint, not full transition equivalence.
        signature=tuple((r["optimal"],r["greedy_best"],r["greedy_worst"]) for r in this)
        score_signatures.add(signature)
        programs.append(dict(id=i,**asdict(s),T=T,L=L,passes=T and L,
            gap_sum=sum(r["best_tie_gap"] for r in this),
            control_gap_sum=sum(r["control_gap"] for r in this)))
    out=Path(__file__).parent
    for name,rows in (("q13_micro_contexts",contexts),("q13_micro_programs",programs)):
        with (out/(name+".csv")).open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    category=Counter((r["T"],r["L"]) for r in programs)
    summary=dict(scope="Exploratory single-family grammar demonstration; not E004",
        programs=len(programs),contexts=len(contexts),crosschecked_cases=len(contexts)*2,
        passes=sum(r["passes"] for r in programs),
        T_and_L_counts={f"T={t},L={l}":n for (t,l),n in category.items()},
        no_cost_programs=sum(r["opportunity_cost"]==0 for r in programs),
        no_cost_passes=sum(r["opportunity_cost"]==0 and r["passes"] for r in programs),
        cost_programs=sum(r["opportunity_cost"]==1 for r in programs),
        cost_passes=sum(r["opportunity_cost"]==1 and r["passes"] for r in programs),
        distinct_score_only_signatures=len(score_signatures),
        any_control_planning_gaps=sum(r["control_gap_sum"]>0 for r in programs),
        definitions={
          "T":"some context strictly prefers A, another strictly prefers B or E",
          "L":"positive V* minus best immediate-greedy continuation in >=1 context",
          "control":"remove A->q increment only, retain threshold, action gating, and reset",
          "greedy_best":"give tie choices best achievable future value among immediate greedy policies at each step (conservative)"})
    (out/"q13_micro_summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
