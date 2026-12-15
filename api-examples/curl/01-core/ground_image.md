# Visual grounding: locate objects in an image

## With URL

```bash
curl -s https://api.articul8.ai/bivia/ground \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "the invoice total",
    "images": [{"url": "https://example.com/invoice.png"}]
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/ground \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "the invoice total",
    "images": [{"b64": "<base64-encoded-bytes>", "mime": "image/png"}]
  }' | python3 -m json.tool
```

## With a local image upload (multipart/form-data)

```bash
curl -s https://api.articul8.ai/bivia/ground \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"the invoice total"}' \
  -F "image=@invoice.png" | python3 -m json.tool
```

## Example response

```json
{
  "type": "ground",
  "value": [
    {
      "label": "the invoice total",
      "box": [627.0, 556.0, 924.0, 578.0]
    }
  ],
  "count": 1,
  "found": true,
  "grounded": true,
  "input_tokens": 3358,
  "image_tokens": 3328,
  "billable_tokens": 3358
}
```
