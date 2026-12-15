# Auto-detect the decision type from the question

Ask a natural question and let Bivia infer the right decision type (`boolean`, `choice`, `score`, `ground`, etc.) automatically.

## With text

```bash
curl -s https://api.articul8.ai/bivia/decide \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "Ticket: I was charged twice for my order and support has not replied in a week.",
    "question": "Should this ticket go to billing, technical support, or shipping?",
    "mode": "fast"
  }' | python3 -m json.tool
```

## With a document, image, or audio URL

```bash
curl -s https://api.articul8.ai/bivia/decide \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Is this vendor contract ready for legal sign-off?",
    "documents": [{"url": "https://example.com/vendor-contract.pdf"}]
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/decide \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Does this invoice show a duplicate charge?",
    "documents": [{"b64": "<base64-encoded-bytes>", "filename": "invoice.pdf", "mime": "application/pdf"}]
  }' | python3 -m json.tool
```

## With a local file upload (`multipart/form-data`)

```bash
curl -s https://api.articul8.ai/bivia/decide \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"On a scale of 1 to 5, how urgent is this customer escalation?"}' \
  -F "document=@ticket.pdf" | python3 -m json.tool
```

## Example response

```json
{
  "type": "choice",
  "value": "billing",
  "probability": 0.91,
  "distribution": {
    "billing": 0.91,
    "technical support": 0.05,
    "shipping": 0.04
  },
  "interpreted": {
    "read_as": "choice",
    "question": "Should this ticket go to billing, technical support, or shipping?",
    "choices": ["billing", "technical support", "shipping"]
  },
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "mode": "fast",
  "model": "dec-1",
  "policy": "fast-1",
  "input_tokens": 61,
  "billable_tokens": 1000
}
```
