# Deterministic ranked findings (insights) over numeric signals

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
    "question": "What stands out in this signal?",
    "kind": "insights"
  }' | python3 -m json.tool
```

## Example response

```json
{
  "type": "insights",
  "value": [
    "a strong upward trend (+104% from start to end)"
  ],
  "insights": [
    {
      "category": "trend",
      "finding": "a strong upward trend (+104% from start to end)",
      "confidence": 1.0,
      "evidence": "Mann-Kendall tau=+1.00, p=0.000"
    }
  ],
  "summary": "The clearest thing in the data is a strong upward trend (+104% from start to end).",
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "input_tokens": 10,
  "image_tokens": 0,
  "billable_tokens": 1000
}
```
