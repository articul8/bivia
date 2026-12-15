#!/usr/bin/env bash
# Check a grounded LLM draft (/boolean) and pull its verbatim citation (/span).
#   ./run.sh
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

SOURCE=$(jq -r '.source' data/rag_case.json)
DRAFT=$(jq -r '.drafts[0].answer' data/rag_case.json)

echo "=== 1. Grounding check (POST /boolean) ==="
jq -n --arg state "SOURCE:\n$SOURCE\n\nDRAFT ANSWER:\n$DRAFT" '{
  state: $state,
  question: "Is every factual claim in the DRAFT ANSWER fully supported by the SOURCE?",
  mode: "deep",
  allow_abstain: true
}' | bivia /boolean | jq '{status, value, probability, abstain_reason}'

echo
echo "=== 2. Verbatim citation (POST /span) ==="
jq -n --arg state "$SOURCE" --arg q "Which exact passage supports: $DRAFT" '{
  state: $state,
  question: $q
}' | bivia /span | jq '{status, value}'
