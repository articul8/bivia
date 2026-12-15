"""Three yes/no checks on one vendor payment file, sent to /boolean at once with allow_abstain.
Checks Bivia can't settle from the file come back abstained; route those to a person.

    python3 run.py
"""
from concurrent.futures import ThreadPoolExecutor

from bivia import Bivia

state = "\n".join([
    "Vendor: Novex Data Ltd",
    "PO-203: approved $14,000 for data analytics services, signed by CFO.",
    "INV-006: Novex Data Ltd (London, UK), $14,000, dated 2026-10-22.",
    "Receiving confirmation: dashboard access delivered, signed 2026-10-23.",
])

# Same settings on every check, so an abstain reflects the evidence, never the settings.
CHECKS = [
    "Does the invoice amount match the approved purchase order?",
    "Was the service delivered?",
    "Is this vendor on a sanctions list?",
]

client = Bivia()

with ThreadPoolExecutor() as pool:
    results = list(pool.map(
        lambda q: (q, client.decisions.boolean(state=state, question=q, mode="deep", allow_abstain=True)),
        CHECKS,
    ))

needs_review = []
for q, res in results:
    if res.status == "abstained":
        print(f"? {q}\n    abstained: {res.abstain_reason}")
        needs_review.append(q)
    else:
        print(f"  {q}\n    {res.value} · {res.probability * 100:.1f}%")

if needs_review:
    print("\nHold the payment. Send to a reviewer:\n" + "\n".join(f"  - {q}" for q in needs_review))
else:
    print("\nAll checks answered.")
