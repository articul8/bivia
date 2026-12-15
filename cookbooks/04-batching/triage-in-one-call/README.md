# Triage a Ticket in One Call (Batching & Shared Context)

Compare the two ways to ask multiple questions against the same context in a single API call:
1. **Question-array batching (`POST /boolean`):** pass an array of `question` strings when every question shares the same decision type.
2. **Mixed-type batching (`POST /v1/systemone`):** evaluate named `choice`, `boolean`, `score`, `set`, and `box` questions together with shared-context billing.

## Run

```bash
python3 run.py     # official Bivia Python SDK
./run.sh           # curl + jq
```

## Example output

```text
=== 1. Question-array batching (POST /boolean) ===
  Is this urgent?                          -> yes (p=0.96)
  Is the customer requesting a refund?     -> yes (p=0.98)
  Is there a churn risk?                   -> yes (p=0.94)
  usage: {'input_tokens': 89, 'billable_tokens': 1000}  [340 ms]

=== 2. Mixed-type batching (POST /v1/systemone) ===
  team         (choice)  -> {'type': 'choice', 'value': 'billing', 'probability': 0.91, ...}
  urgent       (boolean) -> {'type': 'boolean', 'value': 'yes', 'probability': 0.96, ...}
  churn_risk   (score)   -> {'type': 'score', 'value': 'critical', 'probability': 0.88, ...}
  usage: {'input_tokens': 112, 'billable_tokens': 1000}  [520 ms]
```

## How to adapt

- **Choose the right batching API:** Use `question: [...]` when all questions have the same type (available on `/boolean`, `/choice`, `/decide`, `/score`, `/set`, `/span`). Use `/v1/systemone` when you need a structured multi-field triage object mixing different types.
- **Attach documents or images once:** With large PDFs or images, batching avoids paying input-token cost repeatedly for the same file.
