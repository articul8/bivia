# Yes/no decision

## With text

```bash
curl -s https://api.articul8.ai/bivia/boolean \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "Customer threatened to cancel today.",
    "question": "Is this urgent?",
    "mode": "fast"
  }' | python3 -m json.tool
```

## With a document/image/audio URL

```bash
curl -s https://api.articul8.ai/bivia/boolean \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Does this contract auto-renew?",
    "documents": [{"url": "https://example.com/contract.pdf"}],
    "mode": "fast"
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/boolean \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Does this contract auto-renew?",
    "documents": [{"b64": "<base64-encoded-bytes>", "filename": "contract.pdf", "mime": "application/pdf"}],
    "mode": "fast"
  }' | python3 -m json.tool
```

## With a local file upload (multipart/form-data: document, image, or audio)

```bash
curl -s https://api.articul8.ai/bivia/boolean \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"Does this contract auto-renew?","mode":"fast"}' \
  -F "document=@contract.pdf" | python3 -m json.tool
```

## Example response

```json
{
  "type": "boolean",
  "value": "yes",
  "probability": 0.92,
  "distribution": {
    "yes": 0.92,
    "no": 0.08
  },
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "mode": "fast",
  "model": "dec-1",
  "policy": "fast-1",
  "input_tokens": 42,
  "billable_tokens": 1000
}
```
