#!/usr/bin/env bash
# Gate a high-value proposed agent tool call via POST /choice.
#   ./run.sh
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

POLICY=$(jq -r '.policy' data/proposed_actions.json)
PROPOSED=$(jq -r '.actions[1].proposed' data/proposed_actions.json)

jq -n --arg state "POLICY:\n$POLICY\n\nPROPOSED TOOL CALL:\n$PROPOSED" '{
  state: $state,
  question: "What should the execution gate do with this proposed tool call?",
  choices: ["approve", "require_human", "block"],
  mode: "deep",
  allow_abstain: true
}' | bivia /choice | jq '{status, value, probability, distribution, abstain_reason}'
