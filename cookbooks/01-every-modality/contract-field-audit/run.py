"""Extract key clauses with character offsets (/extract) and run compliance checks (/boolean batch).

    python3 run.py
"""
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
contract = (HERE / "data" / "msa.txt").read_text(encoding="utf-8")

client = Bivia()

print("=== 1. Extract exact fields (POST /extract) ===")
fields = [
    "effective date",
    "termination notice period",
    "liability cap",
    "governing law",
    "data residency requirement",
]
ext = client.extract.extract_many(state=contract, fields=fields)
for name, info in (ext.values or {}).items():
    if info.found:
        span = f"  [{info.start}:{info.end}]" if info.start is not None and info.end is not None else ""
        print(f"  {name:<28} -> {info.value!r}{span}")
    else:
        print(f"  {name:<28} -> NOT FOUND")

print("\n=== 2. Policy compliance checks (POST /boolean batch) ===")
checks = [
    "Does this agreement automatically renew?",
    "Is the payment term net 30 or shorter?",
    "Is aggregate liability capped at 12 months of fees?",
]
batch = client.decisions.boolean(state=contract, question=checks, mode="fast")
for q, item in zip(checks, batch.results):
    print(f"  {q:<54} -> {item.value} (p={item.probability})")
