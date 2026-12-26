"""Score an AI SRE platform on five infrastructure criteria. By Aventure Cloud.

Offline fictional evaluation: criteria are grouped into Effort / Time-to-Value
and Accuracy / Latency buckets, and known red flags cap the verdict no matter
how polished the feature list looks.
"""
from dataclasses import dataclass

__all__=["CRITERIA","BUCKETS","Platform","evaluate","red_flags","fictional_platforms","evaluate_gate"]

CRITERIA={
 "agentless_readonly_all_data":"Agentless, read-only access to all production data, no gaps or rate limits, push and pull",
 "reason_at_scale_no_sampling":"Reasons at scale without cost blowup or sampling signal loss",
 "gets_smarter_itself":"Gets smarter by itself instead of maintained runbooks and markdown",
 "live_causal_map":"Maintains a live causal map of millions of entities in real time",
 "far_root_cause_minutes":"Finds far root causes in minutes, unprompted, across multiple hops",
}
BUCKETS={
 "effort_time_to_value":["agentless_readonly_all_data","gets_smarter_itself"],
 "accuracy_latency":["reason_at_scale_no_sampling","live_causal_map","far_root_cause_minutes"],
}
RED_FLAG_RULES={
 "sampling":"samples telemetry, so rare causal signals can be discarded before reasoning",
 "runbook_only":"knowledge lives in maintained runbooks/markdown, so effort grows with the estate",
 "ondemand_rate_limits":"queries data on demand under rate limits, so investigations stall or see gaps",
 "agents_everywhere":"needs agents/sidecars everywhere, so coverage and rollout effort stay high",
 "write_access_required":"asks for write access to observe, widening the safety boundary",
}

@dataclass(frozen=True)
class Platform:
    name:str
    scores:dict          # criterion -> 0..5
    flags:tuple=()       # keys of RED_FLAG_RULES

def _validate(p):
    missing=[c for c in CRITERIA if c not in p.scores]
    if missing: raise ValueError(f"missing criteria: {missing}")
    for c,v in p.scores.items():
        if c not in CRITERIA: raise ValueError(f"unknown criterion: {c}")
        if not 0<=v<=5: raise ValueError(f"score for {c} must be 0..5")
    for f in p.flags:
        if f not in RED_FLAG_RULES: raise ValueError(f"unknown red flag: {f}")

def red_flags(p):
    _validate(p); return [RED_FLAG_RULES[f] for f in p.flags]

def evaluate(p):
    """Return bucket averages, overall score, verdict and red-flag notes."""
    _validate(p)
    buckets={b:round(sum(p.scores[c] for c in cs)/len(cs),2) for b,cs in BUCKETS.items()}
    overall=round(sum(p.scores.values())/len(CRITERIA),2)
    weakest=min(CRITERIA,key=lambda c:p.scores[c])
    # Red flags and a weak criterion cap the verdict: infrastructure first.
    if p.flags and overall>=4: verdict="promising on paper, capped by red flags - verify in production-like trial"
    elif overall>=4 and p.scores[weakest]>=3: verdict="strong candidate - prove it on held-out incidents"
    elif overall>=3: verdict="mixed - close the weakest criterion before trusting it on call"
    else: verdict="weak - feature polish is hiding infrastructure gaps"
    return {"name":p.name,"buckets":buckets,"overall":overall,"weakest":weakest,
            "verdict":verdict,"red_flags":red_flags(p)}

def fictional_platforms():
    strong=Platform("Platform A (infrastructure-first)",
        {"agentless_readonly_all_data":5,"reason_at_scale_no_sampling":4,"gets_smarter_itself":4,
         "live_causal_map":5,"far_root_cause_minutes":4})
    shiny=Platform("Platform B (feature-rich demo)",
        {"agentless_readonly_all_data":2,"reason_at_scale_no_sampling":2,"gets_smarter_itself":1,
         "live_causal_map":2,"far_root_cause_minutes":3},
        flags=("sampling","runbook_only","ondemand_rate_limits"))
    return [strong,shiny]

def evaluate_gate():
    a,b=[evaluate(p) for p in fictional_platforms()]
    checks={
      "infrastructure_first_wins": a["overall"]>b["overall"],
      "buckets_present": set(a["buckets"])==set(BUCKETS),
      "red_flags_surfaced": len(b["red_flags"])==3,
      "weak_platform_not_strong": "strong candidate" not in b["verdict"],
      "weakest_named": b["weakest"]=="gets_smarter_itself",
    }
    return all(checks.values()),checks
