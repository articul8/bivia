#!/usr/bin/env bash
# Adaptive routing: mode=fast -> mode=deep -> human review.
#   ./run.sh
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

TEXT=$(jq -r '.[1].text' data/tickets.json)

call_mode() {
  jq -n --arg state "$TEXT" --arg mode "$1" '{
    state: $state,
    question: "Which team should handle this ticket?",
    choices: ["billing", "refunds", "technical", "account_management"],
    allow_abstain: true,
    mode: $mode
  }' | bivia /choice
}

FAST=$(call_mode fast)
STATUS=$(echo "$FAST" | jq -r '.status')
PROB=$(echo "$FAST" | jq -r '.probability // 0')

if [ "$STATUS" = "answered" ] && awk -v p="$PROB" 'BEGIN{exit !(p >= 0.85)}'; then
  echo "Handled in fast mode:"
  echo "$FAST" | jq '{mode, status, value, probability}'
else
  echo "Escalating to deep mode (fast was status=$STATUS, p=$PROB)..."
  DEEP=$(call_mode deep)
  echo "$DEEP" | jq '{mode, status, value, probability, abstain_reason}'
fi
