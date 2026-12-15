#!/usr/bin/env bash
# Extract key contract fields (/extract) and run compliance checks (/boolean batch).
#   ./run.sh
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

echo "=== 1. Extract exact fields (POST /extract) ==="
jq -n --rawfile state data/msa.txt '{
  state: $state,
  fields: [
    "effective date",
    "termination notice period",
    "liability cap",
    "governing law",
    "data residency requirement"
  ]
}' | bivia /extract | jq '.values'

echo
echo "=== 2. Policy compliance checks (POST /boolean batch) ==="
jq -n --rawfile state data/msa.txt '{
  state: $state,
  question: [
    "Does this agreement automatically renew?",
    "Is the payment term net 30 or shorter?",
    "Is aggregate liability capped at 12 months of fees?"
  ],
  mode: "fast"
}' | bivia /boolean | jq '{count, results: [.results[] | {value, probability, status}], usage}'
