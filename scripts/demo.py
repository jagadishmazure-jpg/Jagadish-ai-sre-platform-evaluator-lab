import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ai_sre_platform_evaluator.core import CRITERIA,fictional_platforms,evaluate
for p in fictional_platforms():
    r=evaluate(p)
    print(f"{r['name']}: overall {r['overall']}/5")
    for c,label in CRITERIA.items(): print(f"  {p.scores[c]}/5  {label}")
    print(f"  buckets: {r['buckets']}")
    print(f"  weakest: {r['weakest']}")
    for f in r["red_flags"]: print(f"  RED FLAG: {f}")
    print(f"  verdict: {r['verdict']}")
