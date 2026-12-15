#!/usr/bin/env bash
# Extract PO fields (/extract), ground invoice total (/ground), and verify match (/boolean).
#   ./run.sh [path/to/invoice.png]
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

INV_FILE="${1:-data/invoice.png}"

echo "=== 1. Extract PO fields (POST /extract) ==="
jq -n --rawfile state data/po.txt '{
  state: $state,
  fields: ["PO Number", "Vendor", "Approved Total"]
}' | bivia /extract | jq '.values'

echo
echo "=== 2. Ground total on invoice image (POST /ground) ==="
curl -sS -X POST "${BIVIA_URL%/}/ground" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"the invoice total"}' \
  -F "image=@${INV_FILE}" | jq '{found, count, value}'

echo
echo "=== 3. Verify match (POST /boolean) ==="
curl -sS -X POST "${BIVIA_URL%/}/boolean" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"state":"Approved Purchase Order Total: $4,500.00","question":"Does the total shown on this invoice match the approved PO total of $4,500.00?","mode":"deep","allow_abstain":true}' \
  -F "image=@${INV_FILE}" | jq '{status, value, probability, abstain_reason}'
