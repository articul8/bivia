# Upload a CSV (or JSON) numeric signal file via multipart/form-data

```bash
curl -s https://api.articul8.ai/bivia/ds \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"question":"What stands out in this signal?","kind":"insights"}' \
  -F "signal=@signal.csv" | python3 -m json.tool
```
