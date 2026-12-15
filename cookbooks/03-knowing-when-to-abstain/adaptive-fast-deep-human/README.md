# Adaptive Escalation (`fast` → `deep` → Human)

Minimize latency and cost on easy cases while maintaining high accuracy on ambiguous ones:
1. Run `mode: "fast"` first.
2. If Bivia abstains or `probability < 0.80`, re-run with `mode: "deep"` (adds verification).
3. If `deep` still abstains or stays below threshold, route the ticket to human review.

## Run

```bash
python3 run.py     # official Bivia Python SDK
./run.sh           # curl + jq
```

## Example output

```text
T-001  [FAST]  -> urgent=yes (p=0.95)
T-002  [DEEP]  -> urgent=no  (p=0.86)  [escalated from fast p=0.68]
T-003  [HUMAN] -> abstained  (reason=low_confidence)
```

## How to adapt

- **Tune the escalation threshold:** Change `THRESHOLD = 0.80` in `run.py` based on your precision/recall targets (higher threshold = more cases verified in `deep` or sent to humans).
- **Use with any decision type:** The same `fast` → `deep` → human ladder works identically with `/choice`, `/score`, `/set`, and `/decide`.
- **Log escalation rates:** Track the percentage of traffic resolved in `fast` vs `deep` vs `human` to monitor drift over time.
