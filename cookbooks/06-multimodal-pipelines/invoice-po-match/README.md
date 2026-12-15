# Invoice-to-PO 3-Way Match (`/extract` + `/ground` + `/boolean`)

Automate accounts-payable verification across text and scanned images in three typed calls:
1. `POST /extract` pulls `PO Number`, `Vendor`, and `Approved Total` verbatim from the purchase order (`data/po.txt`).
2. `POST /ground` locates the invoice total bounding box on the invoice image (`data/invoice.png`).
3. `POST /boolean` (`mode: "deep"`, `allow_abstain: true`) verifies whether the invoice image matches the approved PO total, routing blurry or mismatched scans to AP review.

## Run

Run with the included sample invoice (`data/invoice.png`) and PO (`data/po.txt`), or pass your own invoice image:

```bash
python3 run.py
./run.sh

# Or with your own invoice scan:
python3 run.py path/to/invoice.png
```

## Example output

```text
=== 1. Extract PO fields (POST /extract) ===
  PO Number        -> 'PO-2026-4410'
  Vendor           -> 'Apex Industrial Supply'
  Approved Total   -> '$4,500.00'

=== 2. Ground total on invoice image (POST /ground) ===
  found=True  boxes=[{'label': 'the invoice total', 'box': [627.0, 556.0, 924.0, 578.0]}]

=== 3. Verify PO & invoice match (POST /boolean) ===
  status=answered  value=yes  p=0.9977  abstain_reason=None
```

## How to adapt

- **Audit trail for AP reviewers:** Overlay the `[x1, y1, x2, y2]` box (normalized to `[0, 1000]`) from `/ground` onto the invoice image so reviewers can verify the matched total at a glance.
- **Auto-approve threshold:** Only auto-approve payment when `status == "answered"`, `value == "yes"`, and `probability >= 0.90`; route mismatches and abstentions to an AP queue.
- **Support PDF POs:** Pass `"documents": [file("po.pdf")]` to `/extract` instead of reading plain text.
