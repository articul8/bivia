# Signal Insights, Temporal Localization & CSV Upload (`POST /ds`)

Analyze multi-channel sensor telemetry (`data/spindle.csv`) with two `/ds` modes:
1. **`kind: "insights"`:** returns deterministic, ranked statistical findings across channels.
2. **`kind: "when"`:** pinpoints the exact sample index and timestamp (`seconds`) of spikes, step shifts, or regime changes.

## Run

```bash
python3 run.py     # official Bivia Python SDK (multipart CSV upload)
./run.sh           # multipart/form-data CSV upload (curl + jq)
```

## Example output

```text
=== 1. Insights (kind: insights) ===
Summary (210 ms): Strong upward spike detected in vibration and elevated temperature trend.
  - [anomaly] Sharp spike in vibration channel (z-score=4.8 at t=7.0s)
  - [trend] Monotonic rise in temperature (+14.2 C over window)

=== 2. Temporal localization (kind: when) ===
Summary (195 ms): Primary anomaly localized at t=7.0s on vibration.
  - vibration (spike) at index 7 (t=7.0s): peak 8.90 vs baseline 1.15
```

## How to adapt

- **Upload raw CSVs directly:** Use `run.sh`'s `multipart/form-data` form (`-F "signal=@your_data.csv"`) so you don't need to serialize arrays into JSON.
- **Set the right sampling rate:** Update `"fs"` (samples per second) to match your sensor hardware so `at.seconds` maps to real wall-clock time.
- **Feed into downstream decisions:** Pass the returned `summary` strings into `POST /choice` or `POST /boolean` (see [factory-anomaly-detection](../../06-multimodal-pipelines/factory-anomaly-detection)).
