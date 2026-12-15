# Bivia cURL Examples

Set your API key before running any command:

```bash
export A8_API_KEY="your-api-key"
```

## 01 - Core Endpoints

Each file includes text/URL, base64 (`b64`), and `multipart/form-data` examples where supported.

| Example | Endpoint | Description |
| :--- | :--- | :--- |
| [boolean.md](01-core/boolean.md) | `POST /boolean` | Calibrated yes/no decision |
| [choice.md](01-core/choice.md) | `POST /choice` | Pick one option from a list |
| [decide.md](01-core/decide.md) | `POST /decide` | Auto-detect decision type from the question |
| [score.md](01-core/score.md) | `POST /score` | Numeric score over a range and bucket count |
| [set.md](01-core/set.md) | `POST /set` | Multi-select (zero or more labels) |
| [span.md](01-core/span.md) | `POST /span` | Locate text spans with character offsets |
| [extract.md](01-core/extract.md) | `POST /extract` | Extract exact field values with offsets |
| [ground_image.md](01-core/ground_image.md) | `POST /ground` | Locate bounding boxes in an image |
| [ground_video.md](01-core/ground_video.md) | `POST /ground` | Locate objects or events in a video |
| [audio.md](01-core/audio.md) | `POST /audio/attribute` | Classify audio emotion, condition, or sound event |

## 02 - Data Science (`POST /ds`)

| Example | Description |
| :--- | :--- |
| [ds_boolean.md](02-data-science/ds_boolean.md) | Yes/no decision over signals (`kind: "boolean"`) |
| [ds_choice.md](02-data-science/ds_choice.md) | Pick one option over signals (`kind: "choice"`) |
| [ds_set.md](02-data-science/ds_set.md) | Multi-select over signals (`kind: "set"`) |
| [ds_insights.md](02-data-science/ds_insights.md) | Deterministic ranked findings (`kind: "insights"`) |
| [ds_when.md](02-data-science/ds_when.md) | Temporal localization of spikes and shifts (`kind: "when"`) |
| [ds_file_upload.md](02-data-science/ds_file_upload.md) | Upload a CSV/JSON signal file via `multipart/form-data` |

## 03 - Advanced

| Example | Description |
| :--- | :--- |
| [multipart.md](03-advanced/multipart.md) | Attach local binary files via `multipart/form-data` |
| [question_batch.md](03-advanced/question_batch.md) | Evaluate an array of `question` strings against shared context |
| [systemone.md](03-advanced/systemone.md) | Multiple named, differently-typed questions via `POST /v1/systemone` |
