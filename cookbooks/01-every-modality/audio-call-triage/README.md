# Triage a Customer Call from Audio

Combine `POST /audio/attribute` (how the call *sounds*: speaker `emotion` and recording `condition`) with `POST /choice` (what the caller is *asking for*) to route a recorded customer support call (`data/customer_call.mp3`) without running a separate transcription pipeline.

## Run

Run with the included customer call (`data/customer_call.mp3`), or pass your own `.mp3` / `.wav` recording:

```bash
python3 run.py
./run.sh                         # multipart/form-data (curl + jq)

# Or use your own clip:
python3 run.py path/to/call.wav
```

## Example output

```text
emotion    -> angry (angry=0.84, neutral=0.11, happy=0.05)  [412 ms]
condition  -> clean (clean=0.95, low_snr=0.03, noisy=0.02)  [380 ms]
route      -> billing & refunds (p=0.96, status=answered)  [510 ms]
```

## Supported `attr` values (`POST /audio/attribute`)

- **`emotion`:** `angry`, `disgusted`, `fearful`, `happy`, `neutral`, `sad`
- **`condition`:** `accented`, `clean`, `inaudible`, `low_snr`, `noisy`, `out_of_scope`, `overlapping`, `silence`, `wrong_language`
- **`sound_event`:** `alarm`, `applause`, `bell`, `cat`, `cough`, `dog`, `engine`, `footsteps`, `glass`, `knock`, `laughter`, `music`, `no`, `typing`, `water`, `yes`

## How to adapt

- **Escalate angry calls automatically:** Check `scores["angry"] >= 0.7` to prioritize a supervisor queue even before an agent listens.
- **Guard against bad recordings:** If `condition` returns `inaudible`, `silence`, or `low_snr`, route to callback instead of automated triage.
- **Customize queues:** Replace the `choices` array in `run.py` / `run.sh` with your own support queues.
