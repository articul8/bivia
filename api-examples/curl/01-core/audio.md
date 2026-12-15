# Paralinguistic audio attribute classification

Classify how an audio clip *sounds* (acoustic / paralinguistic properties) rather than what words were spoken.

## Supported attributes (`attr`)

| `attr` | Classes |
| :--- | :--- |
| `emotion` | `angry`, `disgusted`, `fearful`, `happy`, `neutral`, `sad` |
| `condition` | `accented`, `clean`, `inaudible`, `low_snr`, `noisy`, `out_of_scope`, `overlapping`, `silence`, `wrong_language` |
| `sound_event` | `alarm`, `applause`, `bell`, `cat`, `cough`, `dog`, `engine`, `footsteps`, `glass`, `knock`, `laughter`, `music`, `no`, `typing`, `water`, `yes` |

## With URL (`emotion`)

```bash
curl -s https://api.articul8.ai/bivia/audio/attribute \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "attr": "emotion",
    "audio": [{"url": "https://example.com/support-call.wav"}]
  }' | python3 -m json.tool
```

## Recording quality (`condition`)

```bash
curl -s https://api.articul8.ai/bivia/audio/attribute \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "attr": "condition",
    "audio": [{"url": "https://example.com/support-call.wav"}]
  }' | python3 -m json.tool
```

## Background sounds (`sound_event`)

```bash
curl -s https://api.articul8.ai/bivia/audio/attribute \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "attr": "sound_event",
    "audio": [{"url": "https://example.com/factory-floor.wav"}]
  }' | python3 -m json.tool
```

## With base64

```bash
curl -s https://api.articul8.ai/bivia/audio/attribute \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "attr": "emotion",
    "audio": [{"b64": "<base64-encoded-bytes>", "mime": "audio/wav"}]
  }' | python3 -m json.tool
```

## With a local audio upload (`multipart/form-data`)

```bash
curl -s https://api.articul8.ai/bivia/audio/attribute \
  -H "Authorization: Bearer $A8_API_KEY" \
  -F 'json={"attr":"emotion"}' \
  -F "audio=@support-call.wav" | python3 -m json.tool
```

## Example response

```json
{
  "type": "attribute",
  "attribute": "emotion",
  "value": "angry",
  "label": "angry",
  "scores": {
    "angry": 0.84,
    "disgusted": 0.0,
    "fearful": 0.0,
    "happy": 0.05,
    "neutral": 0.11,
    "sad": 0.0
  },
  "status": "answered",
  "abstain": false,
  "abstain_reason": null,
  "input_tokens": 169,
  "image_tokens": 0,
  "billable_tokens": 1000
}
```
