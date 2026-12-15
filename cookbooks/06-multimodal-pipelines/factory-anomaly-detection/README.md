# Factory Anomaly Detection (`/ds` + `/audio/attribute` + `/choice`)

Combine multi-channel sensor telemetry (`data/machine.csv`) and floor-microphone audio (`data/machine.wav`) into a single operational decision:
1. `POST /ds` (`kind: "insights"` and `kind: "when"`) detects anomalies and pinpoints spike timestamps in vibration and temperature readings.
2. `POST /audio/attribute` (`attr: "sound_event"`) classifies the machine room audio (`alarm`, `engine`, etc.).
3. `POST /choice` (`mode: "deep"`, `allow_abstain: true`) fuses those structured findings into a calibrated action (`continue`, `schedule_maintenance`, or `halt_line`).

## Run

Run with the included sensor CSV and alarm audio (`data/machine.wav`), or pass your own `.wav` recording:

```bash
python3 run.py
./run.sh

# Or with your own machine audio:
python3 run.py path/to/machine.wav
```

## Example output

```text
Sensor insights : Sharp spike in vibration and rising spindle temperature.
Event timing    : Anomaly onset at t=6.0s on vibration channel.
Audio event     : alarm

Recommended action -> halt_line (p=0.93, status=answered)
```

## How to adapt

- **Chain without re-sending raw media:** Notice step 3 sends only the concise typed summaries to `/choice`, keeping token usage and latency low.
- **Add safety thresholds:** Trigger an immediate line halt if `value == "halt_line"` with `probability >= 0.80`, or alert a floor supervisor whenever `status == "abstained"`.
- **Match your sensor sampling rate:** Adjust `"fs"` in `run.py` to match your PLC/SCADA telemetry rate.
