# Pick one from a list

## With text

```bash
curl -s https://api.articul8.ai/bivia/choice \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "I am NOT asking for a refund, I only need a copy of my invoice.",
    "question": "Which team handles this?",
    "choices": ["billing", "refunds", "technical"],
    "mode": "fast",
    "think": true
  }' | python3 -m json.tool
```

## With a document/image/audio URL

```bash
curl -s https://api.articul8.ai/bivia/choice \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Which team handles this?",
    "choices": ["billing", "refunds", "technical"],
    "documents": [{"url": "https://example.com/invoice.pdf"}]
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/choice \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Which team handles this?",
    "choices": ["billing", "refunds", "technical"],
    "documents": [{"b64": "<base64-encoded-bytes>", "filename": "invoice.pdf", "mime": "application/pdf"}]
  }' | python3 -m json.tool
```

## With a local file upload (multipart/form-data: document, image, or audio)

```bash
curl -s https://api.articul8.ai/bivia/choice \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"Which team handles this?","choices":["billing","refunds","technical"]}' \
  -F "document=@invoice.pdf" | python3 -m json.tool
```

## Example response

```json
{
  "type": "choice",
  "value": "billing",
  "probability": 0.94,
  "distribution": {
    "billing": 0.94,
    "refunds": 0.04,
    "technical": 0.02
  },
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "mode": "fast",
  "model": "dec-1",
  "policy": "fast-1",
  "input_tokens": 56,
  "billable_tokens": 1000
}
```
