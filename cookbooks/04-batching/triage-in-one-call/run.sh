#!/usr/bin/env bash
# Compare question-array batching (/boolean) and mixed-type batching (/v1/systemone).
#   ./run.sh
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

TICKET="Enterprise account #4821: We were double-charged \$4,800 on invoice INV-9042 last Friday. Support has not replied in 5 days and our CFO is considering cancelling renewal next month unless this is refunded immediately."

echo "=== 1. Question-array batching (POST /boolean) ==="
jq -n --arg state "$TICKET" '{
  state: $state,
  question: [
    "Is this urgent?",
    "Is the customer requesting a refund?",
    "Is there a churn risk?"
  ],
  mode: "fast"
}' | bivia /boolean | jq '{count, results: [.results[] | {value, probability, status}], usage}'

echo
echo "=== 2. Mixed-type batching (POST /v1/systemone) ==="
jq -n --arg state "$TICKET" '{
  model: "bivia",
  state: $state,
  questions: {
    team: {
      type: "choice",
      instructions: "Which team should own this ticket?",
      criteria: {
        billing: "Billing disputes, double-charges, and refunds",
        tech: "Product bugs or outages",
        account_mgmt: "Renewals and executive escalations"
      }
    },
    urgent: {
      type: "boolean",
      instructions: "Does this require same-day escalation?"
    },
    churn_risk: {
      type: "score",
      instructions: "Churn risk",
      levels: ["low", "normal", "elevated", "high", "critical"]
    }
  }
}' | bivia /v1/systemone | jq '{model, model_version, answers, usage}'
