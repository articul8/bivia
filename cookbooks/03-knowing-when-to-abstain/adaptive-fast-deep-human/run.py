"""Adaptive routing: try mode=fast first, escalate to mode=deep if uncertain, else route to human.

    python3 run.py
"""
import json
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
THRESHOLD = 0.85
CHOICES = ["billing", "refunds", "technical", "account_management"]
tickets = json.loads((HERE / "data" / "tickets.json").read_text(encoding="utf-8"))

client = Bivia()

for t in tickets:
    res = client.decisions.choice(
        state=t["text"],
        question="Which team should handle this ticket?",
        choices=CHOICES,
        mode="fast",
        allow_abstain=True,
    )
    if res.status == "answered" and (res.probability or 0) >= THRESHOLD:
        print(f"{t['id']}  [fast  -> auto]   {res.value} (p={res.probability:.2f})")
        continue

    res2 = client.decisions.choice(
        state=t["text"],
        question="Which team should handle this ticket?",
        choices=CHOICES,
        mode="deep",
        allow_abstain=True,
    )
    if res2.status == "answered" and (res2.probability or 0) >= THRESHOLD:
        print(f"{t['id']}  [deep  -> auto]   {res2.value} (p={res2.probability:.2f})")
    else:
        print(f"{t['id']}  [deep  -> HUMAN]  status={res2.status} reason={res2.abstain_reason} p={res2.probability}")
