#!/usr/bin/env bash
# Find the onset timestamp of an event in a video clip via multipart/form-data.
#   ./run.sh [path/to/clip.mp4] [event description]
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

VIDEO_FILE="${1:-data/event.mp4}"
QUESTION="${2:-the red square appears}"

JSON_PAYLOAD=$(jq -n --arg q "$QUESTION" '{question: $q, kind: "event", coarse_step: 1.0, fine_resolution: 0.25}')
curl -sS -X POST "${BIVIA_URL%/}/ground" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F "json=${JSON_PAYLOAD}" \
  -F "video=@${VIDEO_FILE}" | jq '{type, kind, duration_s, scanned, hits}'
