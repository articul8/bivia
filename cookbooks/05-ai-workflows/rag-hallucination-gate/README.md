# RAG & LLM Hallucination Gate (`/boolean` + `/span`)

Verify a draft LLM answer against retrieved source passages (`data/rag_case.json`) before showing it to a user:
1. `POST /boolean` (`mode: "deep"`, `allow_abstain: true`) checks whether every factual claim in the draft is supported by the source.
2. Only approved drafts proceed to `POST /span`, which returns verbatim character offsets (`[start:end]`) into the source for inline citations.

## Run

```bash
python3 run.py     # official Bivia Python SDK
./run.sh           # curl + jq
```

## Example output

```text
[grounded    ] ALLOW  value=yes  p=0.94  status=answered
    citation [0:92]: 'Standard Enterprise plans include 99.95% uptime SLA and 24/7 priority support.'
[hallucinated] BLOCK  value=no   p=0.96  status=answered
```

## How to adapt

- **Fail closed on abstention:** The script blocks unless `status == "answered"` and `value == "yes"`; any ambiguity or missing evidence is safely blocked or routed to regeneration.
- **Require a confidence floor:** Tighten the gate by adding `and res["probability"] >= 0.85` for regulated domains (legal, healthcare, finance).
- **Render clickable citations:** Use the `[start:end]` character offsets from `/span` to highlight exact supporting sentences in your UI.
