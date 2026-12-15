#!/usr/bin/env bash
# Classify audio emotion/condition and route a customer call via multipart/form-data.
#   ./run.sh [path/to/call.mp3]
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

AUDIO_FILE="${1:-data/customer_call.mp3}"
case "${AUDIO_FILE##*.}" in
  wav|WAV)   AUDIO_MIME="audio/wav" ;;
  ogg|OGG)   AUDIO_MIME="audio/ogg" ;;
  flac|FLAC) AUDIO_MIME="audio/flac" ;;
  m4a|M4A)   AUDIO_MIME="audio/mp4" ;;
  *)         AUDIO_MIME="audio/mpeg" ;;
esac

echo "=== 1. Emotion (POST /audio/attribute) ==="
curl -sS -X POST "${BIVIA_URL%/}/audio/attribute" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"attr":"emotion"}' \
  -F "audio=@${AUDIO_FILE};type=${AUDIO_MIME}" | jq '{attribute, value, scores}'

echo
echo "=== 2. Recording condition (POST /audio/attribute) ==="
curl -sS -X POST "${BIVIA_URL%/}/audio/attribute" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"attr":"condition"}' \
  -F "audio=@${AUDIO_FILE};type=${AUDIO_MIME}" | jq '{attribute, value, scores}'

echo
echo "=== 3. Team routing (POST /choice) ==="
curl -sS -X POST "${BIVIA_URL%/}/choice" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"Which team should handle this customer call?","choices":["billing & refunds","technical support","sales","account management"]}' \
  -F "audio=@${AUDIO_FILE};type=${AUDIO_MIME}" | jq '{status, value, probability, distribution}'
