# Multi-select: zero or more labels

## With text

```bash
curl -s https://api.articul8.ai/bivia/set \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "Ticket: I was charged twice for my order and support has not replied in a week.",
    "question": "Which actions are needed?",
    "options": ["refund", "apology", "escalate to engineering"],
    "mode": "fast"
  }' | python3 -m json.tool
```

## With a document/image/audio URL

```bash
curl -s https://api.articul8.ai/bivia/set \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Which actions are needed?",
    "options": ["refund", "apology", "escalate to engineering"],
    "documents": [{"url": "https://example.com/ticket.pdf"}]
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/set \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Which actions are needed?",
    "options": ["refund", "apology", "escalate to engineering"],
    "documents": [{"b64": "<base64-encoded-bytes>", "filename": "ticket.pdf", "mime": "application/pdf"}]
  }' | python3 -m json.tool
```

## With a local file upload (multipart/form-data: document, image, or audio)

```bash
curl -s https://api.articul8.ai/bivia/set \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"Which actions are needed?","options":["refund","apology","escalate to engineering"]}' \
  -F "document=@ticket.pdf" | python3 -m json.tool
```

## Example response

```json
{
  "type": "set",
  "value": ["refund", "apology"],
  "probabilities": {
    "refund": 0.95,
    "apology": 0.87,
    "escalate to engineering": 0.14
  },
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "mode": "fast",
  "model": "dec-1",
  "policy": "fast-1",
  "input_tokens": 58,
  "billable_tokens": 1000
}
```
