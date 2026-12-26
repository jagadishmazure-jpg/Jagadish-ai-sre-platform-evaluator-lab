# Jagadish-ai-sre-platform-evaluator-lab

By Aventure Cloud

## AI SRE Platform Evaluator: Five Infrastructure Criteria

Score a fictional AI SRE platform the infrastructure way, not the feature-list way. Five criteria — agentless read-only access to all production data; reasoning at scale without sampling; getting smarter by itself instead of maintained runbooks; a live causal map; far root cause in minutes, unprompted — are grouped into Effort / Time-to-Value and Accuracy / Latency buckets. Red flags (sampling, runbook-only knowledge, on-demand queries under rate limits, agents everywhere, write access to observe) cap the verdict however polished the demo looks.

All platforms are fictional and offline. Standard library only; no keys, no live services, no vendor is contacted or scored.

## Run it

```bash
python3 scripts/demo.py
python3 scripts/eval_gate.py
uv run --with pytest python -m pytest -q
```

## Layout

- `ai_sre_platform_evaluator/core.py` — criteria, buckets, red flags, scoring, gate
- `tests/test_core.py` — the test suite
- `scripts/demo.py` — runnable demonstration
- `scripts/eval_gate.py` — evaluation gate (prints PASS only when every check holds)

## Honest limits

A deterministic scoring aid over scores a human supplies from evidence. It cannot verify a vendor claim: each score must be earned in a production-like trial on held-out incidents, with data coverage, sampling behaviour, and rate limits observed directly. Equal weighting is a teaching choice; a real evaluation weights criteria by the estate and the on-call pain being solved.
