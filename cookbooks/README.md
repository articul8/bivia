# Bivia Cookbook

Runnable recipes for Bivia by Articul8. Each recipe ships sample inputs, a script, and a guide to the request, the response, and how to adapt it to your own data.

Every Bivia call has the same shape:

```
state + question + candidates  →  { value, probability, status }
```

- `state`: the context, as text. Files go alongside it in `images[]`, `audio[]`, `documents[]`, `video` or `signals[]`.
- `question`: what you want decided, in plain language.
- `candidates`: the allowed answers. Their name depends on the endpoint (`choices`, `options`, `outcomes`, or a `range` for scores). `/boolean`, `/span` and `/ground` don't take any.
- `status` is `answered` or `abstained`. With `allow_abstain: true`, Bivia returns `value: null` and an `abstain_reason` when the evidence doesn't support an answer. Your code decides what happens next.

## Recipes

### 1. One input, every modality

| Recipe | Endpoint | Use it to |
|---|---|---|
| [Find the moment in a video](01-every-modality/video-find-the-moment) | `/ground` (video) | Find when something is visible, or when it starts, in a whole video file |
| [Box the damage in a photo](01-every-modality/image-box-the-damage) | `/ground` | Get a labelled bounding box for an object in an image |
| [Quote it verbatim](01-every-modality/span-quote-it-verbatim) | `/span` | Pull the exact words that answer a question, with character offsets |
| [Ask a French PDF in French](01-every-modality/french-pdf) | `/boolean`, `/choice` | Ask questions of a PDF sent as the file itself, in any language |
| [Read a raw sensor signal](01-every-modality/sensor-signal-patterns) | `/ds` | Classify patterns in raw numeric readings |
| [Signal insights, localization & CSV upload](01-every-modality/sensor-insights-and-when) | `/ds` (`insights`, `when`) | Ranked statistical findings, spike/shift timestamps, and CSV upload |
| [Triage a support call from audio](01-every-modality/audio-call-triage) | `/audio/attribute`, `/choice` | Classify emotion/condition and route a call directly from audio |
| [Contract field audit](01-every-modality/contract-field-audit) | `/extract`, `/boolean` | Extract exact clauses with offsets and run batched compliance checks |
| [Risk & priority queueing](01-every-modality/risk-priority-queue) | `/score`, `/set` | Use calibrated tail probabilities (`levels`) for SLA routing |
| [Video event onset detection](01-every-modality/video-event-onset) | `/ground` (`event`) | Pinpoint the exact onset timestamp of an event in a video clip |

### 2. The decision changes as evidence arrives

| Recipe | Use it to |
|---|---|
| [Supplier dispute](02-evidence-changes-the-decision/supplier-dispute) | Ask one question per input across video, documents, images and signals, then chain the answers into one `/decide` call |
| [Insurance claim flips with one new record](02-evidence-changes-the-decision/claim-flips-with-new-record) | Use an abstain as a signal to fetch more evidence, then ask again |

### 3. Knowing when not to answer

| Recipe | Use it to |
|---|---|
| [Is the vendor sanctioned?](03-knowing-when-to-abstain/vendor-sanctions-check) | Route the checks Bivia can't settle to a human |
| [Adaptive escalation (`fast` → `deep` → Human)](03-knowing-when-to-abstain/adaptive-fast-deep-human) | Escalate low-confidence fast calls to deep mode, then human review |

### 4. Batching & shared context

| Recipe | Endpoint | Use it to |
|---|---|---|
| [Triage a ticket in one call](04-batching/triage-in-one-call) | `/boolean`, `/v1/systemone` | Evaluate multiple questions against shared context in one request |

### 5. AI engineering workflows

| Recipe | Endpoint | Use it to |
|---|---|---|
| [RAG & LLM hallucination gate](05-ai-workflows/rag-hallucination-gate) | `/boolean`, `/span` | Verify draft LLM answers against retrieved sources and attach verbatim citations |
| [AI agent action approval gate](05-ai-workflows/agent-action-gate) | `/choice` | Approve, block, or require human sign-off before an agent executes a tool call |

### 6. Multimodal pipelines

| Recipe | Endpoint | Use it to |
|---|---|---|
| [Invoice-to-PO 3-way match](06-multimodal-pipelines/invoice-po-match) | `/extract`, `/ground`, `/boolean` | Extract PO terms, visually ground the invoice total, and verify match |
| [Factory anomaly detection](06-multimodal-pipelines/factory-anomaly-detection) | `/ds`, `/audio/attribute`, `/choice` | Combine CSV telemetry (`insights`/`when`) with machine audio (`sound_event`) |

## Setup

You need a Bivia API key: **[sign up at Articul8](https://app.articul8.ai/registration?source=bivia&code=bivia)**. Full API reference: **[docs.articul8.ai/bivia](https://docs.articul8.ai/bivia)**.

```bash
pip install bivia
export A8_API_KEY="your-api-key"
cd 01-every-modality/span-quote-it-verbatim
python3 run.py           # official Bivia Python SDK
./run.sh                 # or the same calls with curl + jq (reads cookbooks/.env or $A8_API_KEY)
```

Each recipe ships both a `run.py` (using the official `bivia` Python SDK) and a `run.sh` (`curl` + `jq`) that make the same calls and print the answers to the terminal.

## Calling Bivia from your own code

Install the official Python SDK (`pip install bivia`). It reads `$A8_API_KEY` automatically and accepts local file paths directly for `images`, `audio`, `documents`, `signals`, and `video`:

```python
from bivia import Bivia

client = Bivia()

res = client.decisions.boolean(
    state="Invoice INV-8841 total $5,000. Purchase order PO-2207 total $5,000.",
    question="Does the invoice total match the purchase order total?",
    allow_abstain=True,
)
# res.status, res.value, res.probability
```

## About the inputs

All documents, photos, people and data in this repo were made for these recipes. They are not real customers, claims or contracts. The car and dock photos and the people on the supplier call are AI-generated.
