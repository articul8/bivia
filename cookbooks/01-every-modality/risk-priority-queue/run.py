"""Score incoming cases with /score tail probability and tag queues with /set.

    python3 run.py
"""
import json
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
cases = json.loads((HERE / "data" / "cases.json").read_text(encoding="utf-8"))

client = Bivia()

for case in cases:
    r_score = client.decisions.score(
        state=case["text"],
        question="Operational severity from 0 (informational) to 1 (critical outage)?",
        range=[0, 1],
        buckets=11,
        mode="fast",
    )
    r_set = client.decisions.multi_select(
        state=case["text"],
        question="Which queues or actions apply?",
        options=["page on-call", "billing", "sales", "documentation"],
        mode="fast",
    )
    levels = r_score.levels or {}
    tail_risk = sum(p for k, p in levels.items() if float(k) >= 0.8)
    tier = "P0 (15m SLA)" if tail_risk >= 0.35 else ("P1 (4h SLA)" if (r_score.value or 0) >= 0.5 else "P2 (standard)")
    tags = r_set.value or []
    print(f"{case['id']}  score={r_score.value}  P(>=0.8)={tail_risk:.2f}  tier={tier:<14}  tags={tags}")
