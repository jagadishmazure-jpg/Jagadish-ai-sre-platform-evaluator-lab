import pytest
from ai_sre_platform_evaluator.core import *
def full(v=4,**kw):
    s={c:v for c in CRITERIA}; s.update(kw); return Platform("P",s)
def test_five_criteria(): assert len(CRITERIA)==5
def test_two_buckets_cover_all_criteria():
    assert sorted(sum(BUCKETS.values(),[]))==sorted(CRITERIA)
def test_infrastructure_first_wins():
    a,b=[evaluate(p) for p in fictional_platforms()]; assert a["overall"]>b["overall"]
def test_red_flags_surfaced():
    _,b=fictional_platforms(); assert len(red_flags(b))==3
def test_no_flags_no_notes(): assert red_flags(full())==[]
def test_missing_criterion_raises():
    with pytest.raises(ValueError): evaluate(Platform("P",{"agentless_readonly_all_data":3}))
def test_unknown_criterion_raises():
    s={c:3 for c in CRITERIA}; s["shiny_dashboard"]=5
    with pytest.raises(ValueError): evaluate(Platform("P",s))
def test_score_above_five_raises():
    with pytest.raises(ValueError): evaluate(full(agentless_readonly_all_data=6))
def test_negative_score_raises():
    with pytest.raises(ValueError): evaluate(full(live_causal_map=-1))
def test_unknown_flag_raises():
    with pytest.raises(ValueError): evaluate(Platform("P",{c:3 for c in CRITERIA},("mystery",)))
def test_sampling_flag_explained():
    p=Platform("P",{c:3 for c in CRITERIA},("sampling",)); assert "samples" in red_flags(p)[0]
def test_runbook_flag_explained():
    p=Platform("P",{c:3 for c in CRITERIA},("runbook_only",)); assert "runbooks" in red_flags(p)[0]
def test_rate_limit_flag_explained():
    p=Platform("P",{c:3 for c in CRITERIA},("ondemand_rate_limits",)); assert "rate limits" in red_flags(p)[0]
def test_strong_platform_verdict():
    assert "strong candidate" in evaluate(full(5))["verdict"]
def test_weak_platform_verdict():
    assert evaluate(full(1))["verdict"].startswith("weak")
def test_high_scores_capped_by_red_flags():
    p=Platform("P",{c:5 for c in CRITERIA},("sampling",))
    assert "capped by red flags" in evaluate(p)["verdict"]
def test_bucket_averages():
    r=evaluate(full(4,agentless_readonly_all_data=2,gets_smarter_itself=2))
    assert r["buckets"]["effort_time_to_value"]==2.0 and r["buckets"]["accuracy_latency"]==4.0
def test_weakest_criterion_named():
    assert evaluate(full(4,gets_smarter_itself=0))["weakest"]=="gets_smarter_itself"
def test_gate_passes():
    ok,checks=evaluate_gate(); assert ok and all(checks.values())
def test_overall_is_mean():
    assert evaluate(full(3))["overall"]==3.0
