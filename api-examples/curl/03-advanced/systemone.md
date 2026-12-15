# Multiple typed questions in one request

```bash
curl -s https://api.articul8.ai/bivia/v1/systemone \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "bivia",
    "state": "I was double-charged and support never replied.",
    "questions": {
      "team": {
        "type": "choice",
        "instructions": "Which team?",
        "criteria": {
          "billing": "Billing disputes and invoices",
          "tech": "Product defects",
          "sales": "New purchases"
        }
      },
      "urgent": {
        "type": "boolean",
        "instructions": "Is this urgent?"
      },
      "risk": {
        "type": "score",
        "instructions": "Churn risk",
        "levels": ["low", "normal", "elevated", "high", "critical"]
      }
    }
  }' | python3 -m json.tool
```

## Example response

```json
{
  "model": "dec-1",
  "model_version": "0.2.0",
  "answers": {
    "team": {
      "type": "choice",
      "choice": "billing",
      "confidence": 0.93,
      "distribution": { "billing": 0.93, "tech": 0.04, "sales": 0.03 },
      "abstain": false,
      "abstain_reason": null,
      "abstained": false
    },
    "urgent": {
      "type": "noul",
      "noul": 0.88,
      "probability": 0.88,
      "confidence": 0.88,
      "abstain": false,
      "abstain_reason": null,
      "abstained": false
    },
    "risk": {
      "type": "score",
      "score": 3.38,
      "confidence": 0.49,
      "legend": { "0": "low", "1": "normal", "2": "elevated", "3": "high", "4": "critical" },
      "abstain": false,
      "abstain_reason": null,
      "abstained": false
    }
  },
  "usage": {
    "questions": 3,
    "context_tokens": 18,
    "input_tokens": 63,
    "processed_tokens": 554,
    "output_tokens": 0,
    "billable_tokens": 1000
  }
}
```
