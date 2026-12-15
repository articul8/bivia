# Calibrated yes/no decision over numeric signals (kind: boolean)

```bash
curl -s https://api.articul8.ai/bivia/ds \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "signals": [
      {
        "name": "spindle_load",
        "data": [[20.1, 20.3, 20.5, 21.2, 24.8, 29.1, 35.4, 41.0]],
        "fs": 1.0
      }
    ],
    "question": "Does this signal show an upward trend?",
    "kind": "boolean"
  }' | python3 -m json.tool
```

## Example response

```json
{
  "type": "boolean",
  "value": "yes",
  "probability": 0.98,
  "distribution": {
    "yes": 0.98,
    "no": 0.02
  },
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "mode": "fast",
  "model": "dec-1",
  "policy": "fast-1",
  "input_tokens": 190,
  "billable_tokens": 1000
}
```
