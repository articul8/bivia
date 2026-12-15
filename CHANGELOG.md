# Changelog

All notable changes to the Bivia API specification and examples are documented in this file.

## [1.1.0] - 2026-12-03

### Added
- **Paralinguistic audio classification (`POST /audio/attribute`)**: Classify speaker `emotion` (6 classes), recording `condition` (9 classes), or non-speech `sound_event` (16 classes) from a single audio clip.
- **Deterministic signal insights & localization (`POST /ds`)**:
  - `kind: "insights"` returns ranked statistical findings (`trend`, `outliers`, `changepoint`, `seasonality`, etc.) with test evidence (`InsightsDecision`).
  - `kind: "when"` returns deterministic temporal localization of spikes and level shifts with sample indices and timestamps (`LocalizationDecision`).
  - Auto-inference of `when` or `insights` from `question` when both `kind` and `options` are omitted.
  - `SignalRef.data` now accepts 1-D arrays and base64-encoded raw numeric buffers in addition to 2-D `[channels][timesteps]` arrays.
- **Multipart file uploads (`multipart/form-data`)**: Upload local binary files (`image`, `audio`, `document`, `video`, `signal`) alongside a `json` form field across all single-call endpoints (`/boolean`, `/choice`, `/decide`, `/score`, `/set`, `/span`, `/extract`, `/ground`, `/audio/attribute`, `/ds`).
- **Question batching**: Pass an array of strings for `question` on `/boolean`, `/choice`, `/decide`, `/score`, `/set`, and `/span` to evaluate multiple questions against shared context in a single request (`QuestionBatchResponse`).
- **Shared-context billing & token transparency**: Added `context_tokens` and `processed_tokens` to `Usage` and per-item batch results; `/v1/systemone` now bills shared context once with a call-level minimum of 1,000 `billable_tokens`.
- **Model metadata & policy fields**: Added `model_version` to `BatchResponse`, `version` and `aliases` to `GET /v1/models`, `policy` and `abstain` to decision envelopes, `document` to `Span`, and `signals` to `GET /capabilities`.
- **cURL examples**: Reorganized [`api-examples/curl/`](api-examples/curl/README.md) into numbered sections (`01-core/`, `02-data-science/`, `03-advanced/`) as copy-pasteable Markdown docs with URL, base64, and multipart examples.

### Changed
- **`POST /v1/systemone` score scale**: `BatchScoreAnswer.score` now returns the expected level index on `0..N-1` (where `N` is the number of levels/buckets) instead of `[0, 1]`.
- **`POST /v1/systemone` abstention fields**: Added `abstain` and `abstain_reason` to all batch answer schemas (`abstained` remains as a legacy alias).
- **`POST /v1/systemone` model validation**: Passing an unknown `model` name/alias now returns `422`.
- **`POST /score` buckets**: `buckets` is now bounded to `2–26`.
- **`POST /decide` with audio**: `question` is optional when `audio` is provided (the command is read from speech).
- **`POST /extract` scope**: Clarified text-extraction-only behavior (no OCR; images are rejected with `422`).

### Removed
- Removed unused `VideoScanRequest` schema (superseded by `GroundRequest` with `video`).

## [1.0.0] - 2026-10-28

### Added
- Initial public release of the Bivia API (`openapi.yaml`), cURL examples, and runnable cookbooks.
