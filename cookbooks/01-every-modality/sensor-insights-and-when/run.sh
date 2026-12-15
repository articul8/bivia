#!/usr/bin/env bash
# Upload data/spindle.csv via multipart/form-data to POST /ds for insights and localization.
#   ./run.sh
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

echo "=== 1. Insights (kind: insights) ==="
curl -sS -X POST "${BIVIA_URL%/}/ds" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"What stands out in these signals?","kind":"insights"}' \
  -F "signal=@data/spindle.csv" | jq '{type, summary, insights}'

echo
echo "=== 2. Temporal localization (kind: when) ==="
curl -sS -X POST "${BIVIA_URL%/}/ds" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"When did a signal spike or shift?","kind":"when"}' \
  -F "signal=@data/spindle.csv" | jq '{type, summary, value}'
