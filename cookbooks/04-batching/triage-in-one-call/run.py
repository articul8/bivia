"""Compare question-array batching (/boolean) and mixed-type batching (/v1/systemone).

    python3 run.py
"""
from bivia import Bivia

TICKET = (
    "Enterprise account #4821: We were double-charged $4,800 on invoice INV-9042 "
    "last Friday. Support has not replied in 5 days and our CFO is considering "
    "cancelling renewal next month unless this is refunded immediately."
)

client = Bivia()

print("=== 1. Question-array batching (POST /boolean) ===")
questions = [
    "Is this urgent?",
    "Is the customer requesting a refund?",
    "Is there a churn risk?",
]
batch = client.decisions.boolean(state=TICKET, question=questions, mode="fast")
for q, item in zip(questions, batch.results):
    print(f"  {q:<40} -> {item.value} (p={item.probability})")
print(f"  usage: {batch.usage}\n")

print("=== 2. Mixed-type batching (POST /v1/systemone) ===")
res = client.batch.create(
    model="bivia",
    state=TICKET,
    questions={
        "team": {
            "type": "choice",
            "instructions": "Which team should own this ticket?",
            "criteria": {
                "billing": "Billing disputes, double-charges, and refunds",
                "tech": "Product bugs or outages",
                "account_mgmt": "Renewals and executive escalations",
            },
        },
        "urgent": {
            "type": "boolean",
            "instructions": "Does this require same-day escalation?",
        },
        "churn_risk": {
            "type": "score",
            "instructions": "Churn risk",
            "levels": ["low", "normal", "elevated", "high", "critical"],
        },
    },
)
for name, ans in res.answers.items():
    data = ans if isinstance(ans, dict) else ans.model_dump(exclude_none=True)
    print(f"  {name:<12} ({data.get('type')}) -> {data}")
print(f"  usage: {res.usage}")
