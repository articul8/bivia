"""Run deterministic insights and temporal localization over data/spindle.csv.

    python3 run.py
"""
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
csv_path = HERE / "data" / "spindle.csv"

client = Bivia()

print("=== 1. Insights (kind: insights) ===")
ins = client.data.decide(
    signals=[csv_path],
    question="What stands out in these signals?",
    kind="insights",
)
print(f"Summary: {ins.summary}")
for item in ins.insights:
    print(f"  - [{item.category}] {item.finding} ({item.evidence})")

print("\n=== 2. Temporal localization (kind: when) ===")
whn = client.data.decide(
    signals=[csv_path],
    question="When did a signal spike or shift?",
    kind="when",
)
print(f"Summary: {whn.summary}")
for hit in whn.value:
    print(f"  - {hit.signal} ({hit.kind}) at index {hit.at.index} (t={hit.at.seconds}s): {hit.detail}")
