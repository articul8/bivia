# Risk & Priority Queueing (`/score` + `/set`)

Use calibrated tail probabilities from `POST /score` (`levels`) instead of a single point estimate to assign SLA tiers, and pair it with `POST /set` to tag every downstream team that needs to be notified.

## Run

```bash
python3 run.py     # official Bivia Python SDK
./run.sh           # curl + jq
```

## Example output

```text
CASE-101  score=0.90  P(>=0.8)=0.82  tier=P0 (15m SLA)   tags=['page on-call']
CASE-102  score=0.60  P(>=0.8)=0.18  tier=P1 (4h SLA)    tags=['billing']
CASE-103  score=0.20  P(>=0.8)=0.01  tier=P2 (standard)  tags=['documentation']
```

## Why tail probability matters

Two tickets can have the same expected score (`0.60`), while one has a 40% chance of being critical (`>= 0.8`) and the other has a 2% chance. Summing `levels` above `0.8` lets you set explicit risk budgets for paging on-call.

## How to adapt

- **Tune your SLA thresholds:** Adjust the `P(>=0.8) >= 0.35` P0 cutoff in `run.py` to match your team's alert tolerance.
- **Change the scale:** Pass any `"range": [min, max]` and `"buckets"` count (e.g., `[1, 5]` with `5` buckets).
- **Customize tags:** Replace `options` in the `/set` call with your own ticketing labels or routing queues.
