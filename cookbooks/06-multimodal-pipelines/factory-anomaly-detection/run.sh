#!/usr/bin/env bash
# Combine /ds CSV insights + localization with /audio/attribute sound_event into a /choice decision.
#   ./run.sh [path/to/machine.wav]
set -euo pipefail
cd "$(dirname "$0")"
. ../../lib/bivia.sh

AUDIO_FILE="${1:-data/machine.wav}"

INS=$(curl -sS -X POST "${BIVIA_URL%/}/ds" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"What stands out in these sensor readings?","kind":"insights"}' \
  -F "signal=@data/machine.csv" | jq -r '.summary')

WHN=$(curl -sS -X POST "${BIVIA_URL%/}/ds" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"When did a signal spike or shift?","kind":"when"}' \
  -F "signal=@data/machine.csv" | jq -r '.summary')

AUD=$(curl -sS -X POST "${BIVIA_URL%/}/audio/attribute" \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"attr":"sound_event"}' \
  -F "audio=@${AUDIO_FILE}" | jq -r '.value')

echo "Sensor insights : $INS"
echo "Event timing    : $WHN"
echo "Audio event     : $AUD"
echo

jq -n --arg ins "$INS" --arg whn "$WHN" --arg aud "$AUD" '{
  state: ("Line 4 CNC Spindle Telemetry:\n- Insights: " + $ins + "\n- Events: " + $whn + "\n- Microphone sound_event: " + $aud),
  question: "What operational action should the floor supervisor take?",
  choices: ["continue", "schedule_maintenance", "halt_line"],
  mode: "deep",
  allow_abstain: true
}' | bivia /choice | jq '{status, value, probability, distribution}'
