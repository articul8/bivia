# AI Agent Action Approval Gate (`POST /choice`)

Place Bivia in front of an autonomous agent's tool-execution layer to evaluate each proposed tool call against your written policy (`data/proposed_actions.json`) and decide whether to `approve`, `require_human`, or `block`, with abstention defaulting safely to human review.

## Run

```bash
python3 run.py     # official Bivia Python SDK
./run.sh           # curl + jq
```

## Example output

```text
ACT-01  -> approve                     p=0.95  [480 ms]
ACT-02  -> require_human               p=0.89  [510 ms]
ACT-03  -> block                       p=0.97  [495 ms]
```

## How to adapt

- **Fail-safe default:** Always treat `status == "abstained"` or low `probability` (e.g., `< 0.85`) as `require_human` rather than `approve`.
- **Replace the policy:** Swap `policy` in `data/proposed_actions.json` with your own authorization rules (refund caps, production DB write restrictions, PII export rules).
- **Use `mode: "deep"` for high-stakes actions:** Keep `mode: "deep"` on irreversible tool calls (payments, deletes, external emails) and `mode: "fast"` on read-only checks.
