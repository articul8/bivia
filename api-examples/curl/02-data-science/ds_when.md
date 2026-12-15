# Deterministic temporal localization (when) of spikes and level shifts in numeric signals

```bash
curl -s https://api.articul8.ai/bivia/ds \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "signals": [
      {
        "name": "vibration",
        "data": [[1.0, 1.1, 0.9, 1.0, 1.1, 9.8, 1.0, 1.1, 0.9, 1.0]],
        "fs": 10.0
      }
    ],
    "question": "When did the signal spike or shift?",
    "kind": "when"
  }' | python3 -m json.tool
```

## Example response

```json
{
  "type": "localization",
  "value": [
    {
      "signal": "vibration",
      "kind": "spike",
      "at": { "index": 5, "seconds": 0.5 },
      "span": {
        "start": { "index": 5, "seconds": 0.5 },
        "end": { "index": 5, "seconds": 0.5 }
      },
      "detail": "an unusual value (9.80)",
      "confidence": 0.8
    }
  ],
  "summary": "The notable moments: an unusual value (9.80) around 0s.",
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "input_tokens": 10,
  "image_tokens": 0,
  "billable_tokens": 1000
}
```
