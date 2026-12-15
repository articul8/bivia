# Find the answer as character offsets into the input text

## With text

```bash
curl -s https://api.articul8.ai/bivia/span \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "The launch window opens on March 3. The launch code word is HELIOTROPE.",
    "question": "What is the launch code word?"
  }' | python3 -m json.tool
```

## With a document/image/audio URL

```bash
curl -s https://api.articul8.ai/bivia/span \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Where is the auto-renewal clause?",
    "documents": [{"url": "https://example.com/contract.pdf"}]
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/span \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "question": "Where is the auto-renewal clause?",
    "documents": [{"b64": "<base64-encoded-bytes>", "filename": "contract.pdf", "mime": "application/pdf"}]
  }' | python3 -m json.tool
```

## With a local file upload (multipart/form-data: document, image, or audio)

```bash
curl -s https://api.articul8.ai/bivia/span \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"Where is the auto-renewal clause?"}' \
  -F "document=@contract.pdf" | python3 -m json.tool
```

## Example response

```json
{
  "type": "span",
  "value": [
    {
      "start": 60,
      "end": 70,
      "text": "HELIOTROPE",
      "document": null
    }
  ],
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "mode": "fast",
  "model": "dec-1",
  "input_tokens": 39,
  "billable_tokens": 1000
}
```
