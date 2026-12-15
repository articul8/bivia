# Question batching: evaluate multiple questions against shared context in one request

Supported on /boolean, /choice, /decide, /score, /set, and /span

```bash
curl -s https://api.articul8.ai/bivia/boolean \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "Customer was double-charged and threatened to cancel today.",
    "question": [
      "Is this urgent?",
      "Is the customer asking for a refund?",
      "Is this a billing issue?"
    ],
    "mode": "fast"
  }' | python3 -m json.tool
```

## Example response

```json
{
  "model": "dec-1",
  "count": 3,
  "results": [
    { "type": "boolean", "value": "yes", "probability": 0.94, "status": "answered", "abstain": false },
    { "type": "boolean", "value": "no", "probability": 0.78, "status": "answered", "abstain": false },
    { "type": "boolean", "value": "yes", "probability": 0.97, "status": "answered", "abstain": false }
  ],
  "usage": {
    "questions": 3,
    "context_tokens": 16,
    "input_tokens": 58,
    "processed_tokens": 112,
    "output_tokens": 0,
    "billable_tokens": 1000
  }
}
```
