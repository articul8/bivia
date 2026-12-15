#!/usr/bin/env bash
# Score the critical checkout outage case with /score and tag queues with /set.
#   ./run.sh
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

TEXT=$(jq -r '.[1].text' data/cases.json)

echo "=== Severity distribution (POST /score) ==="
jq -n --arg state "$TEXT" '{
  state: $state,
  question: "Operational severity from 0 (informational) to 1 (critical outage)?",
  range: [0, 1],
  buckets: 11,
  mode: "fast"
}' | bivia /score | jq '{value, levels}'

echo
echo "=== Applicable queues (POST /set) ==="
jq -n --arg state "$TEXT" '{
  state: $state,
  question: "Which queues or actions apply?",
  options: ["page on-call", "billing", "sales", "documentation"],
  mode: "fast"
}' | bivia /set | jq '{value, probabilities}'
