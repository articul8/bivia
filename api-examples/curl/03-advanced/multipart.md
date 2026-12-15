# Multipart file upload: put the JSON body in the "json" part and attach binary files

Supported file parts: image, audio, document, video, signal (repeat for multiple files)

```bash
curl -s https://api.articul8.ai/bivia/boolean \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"Does this invoice show a past-due balance?","mode":"fast"}' \
  -F "image=@invoice.png" | python3 -m json.tool
```
