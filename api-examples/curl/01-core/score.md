# Numeric score on a 0-1 scale

## With text

```bash
curl -s https://api.articul8.ai/bivia/score \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "Customer threatened to cancel today.",
    "question": "How urgent is this (0=none, 1=critical)?",
    "range": [0, 1],
    "buckets": 11,
    "mode": "fast"
  }' | python3 -m json.tool
```

## With a document/image/audio URL

```bash
curl -s https://api.articul8.ai/bivia/score \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "How urgent is this (0=none, 1=critical)?",
    "range": [0, 1],
    "buckets": 11,
    "documents": [{"url": "https://example.com/report.pdf"}]
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/score \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "How urgent is this (0=none, 1=critical)?",
    "range": [0, 1],
    "buckets": 11,
    "documents": [{"b64": "<base64-encoded-bytes>", "filename": "report.pdf", "mime": "application/pdf"}]
  }' | python3 -m json.tool
```

## With a local file upload (multipart/form-data: document, image, or audio)

```bash
curl -s https://api.articul8.ai/bivia/score \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"How urgent is this (0=none, 1=critical)?","range":[0,1],"buckets":11}' \
  -F "document=@report.pdf" | python3 -m json.tool
```

## Example response

```json
{
  "type": "score",
  "value": 0.8,
  "levels": {
    "0.0": 0.01,
    "0.1": 0.01,
    "0.2": 0.02,
    "0.3": 0.02,
    "0.4": 0.03,
    "0.5": 0.05,
    "0.6": 0.08,
    "0.7": 0.16,
    "0.8": 0.34,
    "0.9": 0.2,
    "1.0": 0.08
  },
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "mode": "fast",
  "model": "dec-1",
  "policy": "fast-1",
  "input_tokens": 48,
  "billable_tokens": 1000
}
```
