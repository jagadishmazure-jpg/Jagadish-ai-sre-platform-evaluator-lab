import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ai_sre_platform_evaluator.core import evaluate_gate
ok,checks=evaluate_gate()
for k,v in checks.items(): print(f"{k}: {'ok' if v else 'FAIL'}")
print("PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
