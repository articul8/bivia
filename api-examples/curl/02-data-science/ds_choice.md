# Pick one best option from numeric signals (kind: choice)

```bash
curl -s https://api.articul8.ai/bivia/ds \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "signals": [
      {
        "name": "temperature",
        "data": [[72.1, 73.5, 89.2, 91.0, 88.5, 72.0]],
        "fs": 1
      }
    ],
    "question": "Which analysis method fits this signal?",
    "options": ["spectral analysis (FFT)", "linear regression"],
    "kind": "choice",
    "think": false
  }' | python3 -m json.tool
```

## Example response

```json
{
  "type": "choice",
  "value": "linear regression",
  "probability": 0.88,
  "distribution": {
    "spectral analysis (FFT)": 0.12,
    "linear regression": 0.88
  },
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "mode": "fast",
  "model": "dec-1",
  "policy": "fast-1",
  "input_tokens": 224,
  "billable_tokens": 1000
}
```
