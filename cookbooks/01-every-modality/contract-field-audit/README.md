# Contract Field Audit (`/extract` + `/boolean` Batch)

Audit an agreement (`data/msa.txt`) in two calls: pull exact clause values with verbatim character offsets via `POST /extract`, then evaluate multiple policy compliance checks against the same contract in a single batched `POST /boolean` request.

## Run

```bash
python3 run.py     # official Bivia Python SDK
./run.sh           # curl + jq
```

## Example output

```text
=== 1. Extract exact fields (POST /extract) ===
  effective date               -> 'January 15, 2026'  [94:110]
  termination notice period    -> NOT FOUND
  liability cap                -> NOT FOUND
  governing law                -> 'Delaware'  [931:939]
  data residency requirement   -> NOT FOUND

=== 2. Policy compliance checks (POST /boolean batch) ===
  Does this agreement automatically renew?               -> yes (p=0.995)
  Is the payment term net 30 or shorter?                 -> no (p=0.993)
  Is aggregate liability capped at 12 months of fees?    -> yes (p=0.993)
```

Notice `data residency requirement` returns `found: false` (`NOT FOUND`) rather than fabricating a clause that is not in the contract.

## How to adapt

- **Audit PDFs directly:** Replace `"state": contract` with `"documents": [file("path/to/contract.pdf")]` to audit digital PDFs without pre-extracting text (note: `/extract` is text-extraction only; images are rejected with `422`).
- **Highlight citations in your UI:** Use the returned `[start:end]` character offsets to highlight exact source clauses for legal reviewers.
- **Add your own playbook rules:** Extend the `fields` and `checks` lists with your organization's procurement or legal review checklist.
