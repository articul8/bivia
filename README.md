# Bivia

<p>
  <a href="https://app.articul8.ai/registration?source=bivia&code=bivia"><img alt="Get an API key" src="https://img.shields.io/badge/Get_an_API_key-0A66C2?style=for-the-badge"></a>
  <a href="https://docs.articul8.ai/bivia"><img alt="API Docs" src="https://img.shields.io/badge/API_Docs-2EA44F?style=for-the-badge"></a>
  <a href="openapi.yaml"><img alt="OpenAPI 3.1" src="https://img.shields.io/badge/OpenAPI-3.1-6BA539?style=for-the-badge"></a>
</p>

Bivia is a **calibrated decision model** by [Articul8 AI](https://articul8.ai/?utm_source=github&utm_medium=readme&utm_campaign=bivia&utm_content=intro). Send a question with context (text, documents, images, audio, video, or raw numeric signals) and receive a **typed, machine-readable decision** with calibrated probabilities, traceable evidence, and explicit abstention when confidence is insufficient.

Built for production workflows where free-form LLM text is too brittle, uncalibrated, or unauditable.

**[API Documentation →](https://docs.articul8.ai/bivia)** &nbsp;·&nbsp; **[Get an API Key →](https://app.articul8.ai/registration?source=bivia&code=bivia)** &nbsp;·&nbsp; **[cURL Examples →](api-examples/curl)** &nbsp;·&nbsp; **[Cookbooks →](cookbooks)**

---

## Why Bivia for Enterprise Workflows

- **Deterministic, typed contracts:** `boolean`, `choice`, `decide`, `score`, `set`, `span`, `extract`, `ground` (image & video), `audio/attribute` (emotion, condition, sound event), `ds` (signal decisions, `insights`, `when` localization), and `/v1/systemone` batching. Every response fits a strict schema ready for downstream automation.
- **Calibrated confidence:** Real calibrated probability distributions you can set SLA and escalation thresholds on, not uncalibrated softmax scores.
- **Safe abstention & human-in-the-loop:** When evidence is ambiguous or missing, Bivia returns `status: "abstained"` instead of hallucinating, so uncertain cases route cleanly to human review.
- **Auditable evidence:** Trace answers back to source character offsets, verbatim extractions, image bounding boxes, video timestamps, or signal spikes.
- **Unified multimodal API:** One consistent API across text, PDFs, images, audio, video, and time-series signals, including shared-context batching (`/v1/systemone`).

For full endpoint reference, request/response schemas, modes (`fast` / `deep`), and multimodal upload guides, see **[docs.articul8.ai/bivia](https://docs.articul8.ai/bivia)**.

---

## Quickstart

1. **[Create an API key](https://app.articul8.ai/registration?source=bivia&code=bivia)** and export it:

```bash
export A8_API_KEY="your-api-key"
```

2. Run your first decision:

```bash
curl -s https://api.articul8.ai/bivia/boolean \
  -H "Authorization: Bearer $A8_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "state": "Customer threatened to cancel today.",
    "question": "Is this urgent?"
  }'
```

```json
{
  "type": "boolean",
  "value": "yes",
  "probability": 0.92,
  "distribution": { "yes": 0.92, "no": 0.08 },
  "status": "answered",
  "model": "dec-1"
}
```

Next: explore the full **[API Documentation](https://docs.articul8.ai/bivia)** or try a runnable recipe in [`cookbooks/`](cookbooks).

---

## What's in This Repository

| Directory / File | Purpose |
| :--- | :--- |
| **[`openapi.yaml`](openapi.yaml)** | Official OpenAPI 3.1 specification (source of truth for client generation and [docs.articul8.ai/bivia](https://docs.articul8.ai/bivia)) |
| **[`cookbooks/`](cookbooks)** | End-to-end production recipes with sample data in Python and Bash |
| **[`api-examples/curl/`](api-examples/curl)** | Copy-paste `curl` examples for every endpoint, modality, and batching pattern |
| **[`CHANGELOG.md`](CHANGELOG.md)** | API and repository release notes |

---

## Featured Enterprise Cookbooks

Runnable workflows with sample inputs. See **[`cookbooks/`](cookbooks)** for all 19 recipes.

| Workflow | Pattern Demonstrated |
| :--- | :--- |
| [AI Agent Action Approval Gate](cookbooks/05-ai-workflows/agent-action-gate) | Approve, block, or escalate proposed agent tool calls before execution (`/choice`) |
| [RAG & LLM Hallucination Gate](cookbooks/05-ai-workflows/rag-hallucination-gate) | Verify LLM outputs against source documents (`/boolean`) with verbatim citations (`/span`) |
| [Adaptive Escalation (`fast` → `deep` → Human)](cookbooks/03-knowing-when-to-abstain/adaptive-fast-deep-human) | Confidence-thresholded routing from fast inference to deep verification to human review |
| [Contract Field Audit](cookbooks/01-every-modality/contract-field-audit) | Verbatim clause extraction (`/extract`) paired with batched compliance checks |
| [Invoice-to-PO 3-Way Match](cookbooks/06-multimodal-pipelines/invoice-po-match) | Cross-document extraction, visual grounding on invoices, and automated match verification |
| [Customer Call Triage](cookbooks/01-every-modality/audio-call-triage) | Speaker emotion & call quality classification (`/audio/attribute`) + team routing (`/choice`) |

---

## Official SDKs

All SDKs read `$A8_API_KEY` automatically and mirror the [API documentation](https://docs.articul8.ai/bivia).

| Language | Install | Repository |
| :--- | :--- | :--- |
| **Python** | `pip install bivia` | [articul8/bivia-python](https://github.com/articul8/bivia-python) |
| **Node.js** | `npm install @articul8/bivia` | [articul8/bivia-node](https://github.com/articul8/bivia-node) |
| **Go** | `go get github.com/articul8/bivia-go` | [articul8/bivia-go](https://github.com/articul8/bivia-go) |
| **Rust** | `cargo add bivia` | [articul8/bivia-rust](https://github.com/articul8/bivia-rust) |

---

## Support & Licensing

- **Documentation:** [docs.articul8.ai/bivia](https://docs.articul8.ai/bivia)
- **API Keys & Console:** [app.articul8.ai](https://app.articul8.ai/registration?source=bivia&code=bivia)
- **Enterprise & Technical Support:** [support@articul8.ai](mailto:support@articul8.ai)
- **License:** Cookbooks, examples, and OpenAPI specification are licensed under the [Apache License 2.0](LICENSE). Pre-built application binaries (Bivia Desktop, CLI, Turbo, and Browser Extension) distributed via GitHub Releases are proprietary software governed by the [Articul8 EULA](https://articul8.ai/eula).
