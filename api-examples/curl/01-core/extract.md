# Extract several fields in one request

## With text

```bash
curl -s https://api.articul8.ai/bivia/extract \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "Either party may terminate this agreement with 60 days written notice.",
    "fields": ["termination notice period", "governing law"]
  }' | python3 -m json.tool
```

## With a document URL (text extraction only; images are rejected with 422)

```bash
curl -s https://api.articul8.ai/bivia/extract \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "fields": ["termination notice period", "governing law"],
    "documents": [{"url": "https://example.com/contract.pdf"}]
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/extract \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "fields": ["termination notice period", "governing law"],
    "documents": [{"b64": "<base64-encoded-bytes>", "filename": "contract.pdf", "mime": "application/pdf"}]
  }' | python3 -m json.tool
```

## With a local document upload (multipart/form-data)

```bash
curl -s https://api.articul8.ai/bivia/extract \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"fields":["termination notice period","governing law"]}' \
  -F "document=@contract.pdf" | python3 -m json.tool
```

## Example response

```json
{
  "type": "extract",
  "values": {
    "termination notice period": {
      "type": "extract",
      "field": "termination notice period",
      "value": "60 days",
      "start": 47,
      "end": 54,
      "confidence": 0.94,
      "found": true,
      "grounded": true
    },
    "governing law": {
      "type": "extract",
      "field": "governing law",
      "value": null,
      "confidence": 0.0,
      "found": false,
      "grounded": true
    }
  },
  "grounded": true,
  "input_tokens": 71,
  "image_tokens": 0,
  "billable_tokens": 1000
}
```
