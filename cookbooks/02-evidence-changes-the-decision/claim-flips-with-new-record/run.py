"""Three yes/no checks on an auto claim. If a check abstains, add the missing record to the state
and ask the same question again with the same settings.

    python3 run.py
"""
import pathlib
from concurrent.futures import ThreadPoolExecutor

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
photo_path = HERE / "data" / "car_damage.jpg"

CLAIM = [
    "Auto claim CLM-30418, Lakeshore Mutual.\nClaimant: Maria Lopez. Vehicle: 2019 sedan, dark blue.",
    'Date of loss: 2026-10-18. Reported: 2026-10-19. Description: "Rear-ended while stopped at a red light. '
    'Rear bumper crushed, left tail light broken."',
    "The other driver was cited for following too closely. Their insurer, Crestline Auto, has been notified; "
    "we pay the claim now and recover the payment and the deductible from Crestline.",
    "Repair estimate RE-7790, Rivera Auto Body, 2026-10-21: rear bumper cover replace $640; bumper reinforcement $310; "
    "left tail lamp $285; trunk lid repair $420; refinish $560; labor $820; total $3,035.",
    "Policy AU-55219, holder Maria Lopez. Coverage: collision, $500 deductible, $25,000 limit. "
    "Policy term: 2025-10-15 to 2026-10-15. Renewal notice for the 2026-10-15 to 2027-10-15 term sent 2026-09-15. "
    "Status: pending renewal, payment not yet posted.",
    "Fast-track rule: estimates under $5,000 can be paid without an adjuster visit.",
]
# The record an adjuster would fetch when the payment check abstains.
BILLING_RECORD = (
    "Billing record: renewal premium for the 2026-10-15 to 2027-10-15 term received by mailed check "
    "on 2026-10-12, posted to the policy late on 2026-10-22."
)

CHECKS = [
    {"id": "photo", "question": "Does the photo show damage to the rear of the car?",
     "extra": "Attached: the claimant's photo of the car.", "images": [photo_path]},
    {"id": "fast_track", "question": "Is the repair estimate under the fast-track limit?"},
    {"id": "paid", "question": "Has the renewal premium been paid for the policy term that includes the date of loss?"},
]

client = Bivia()


def run_check(check, lines):
    state = "\n".join(lines + ([check["extra"]] if "extra" in check else []))
    return client.decisions.boolean(
        state=state,
        question=check["question"],
        images=check.get("images"),
        mode="deep",
        allow_abstain=True,
    )


def show(label, res):
    abstained = res.status == "abstained"
    answer = f"abstained: {res.abstain_reason}" if abstained else f"{res.value} · {res.probability * 100:.1f}%"
    print(f"{'?' if abstained else ' '} {label}\n    {answer}")


# Round 1: the claim file as it is.
print("Round 1: the claim file\n")
with ThreadPoolExecutor() as pool:
    first = list(pool.map(lambda c: run_check(c, CLAIM), CHECKS))
for check, res in zip(CHECKS, first):
    show(check["question"], res)

# Round 2: resend only what abstained, with the billing record added.
abstained = [c for c, res in zip(CHECKS, first) if res.status == "abstained"]
if abstained:
    print(f"\nRound 2: added the billing record, resending {len(abstained)} check(s)\n")
    for check in abstained:
        res = run_check(check, CLAIM + [BILLING_RECORD])
        show(check["question"], res)
else:
    print("\nNo check abstained, so there's nothing to resend.")
