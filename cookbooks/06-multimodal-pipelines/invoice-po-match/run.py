"""Extract PO fields (/extract), locate the invoice total (/ground), and verify match (/boolean).

    python3 run.py [path/to/invoice.png]
"""
import pathlib
import sys

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
po_text = (HERE / "data" / "po.txt").read_text(encoding="utf-8")
inv_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "data" / "invoice.png"

client = Bivia()

print("=== 1. Extract PO fields (POST /extract) ===")
ext = client.extract.extract_many(state=po_text, fields=["PO Number", "Vendor", "Approved Total"])
fields = ext.values or {}
for k, v in fields.items():
    print(f"  {k:<16} -> {v.value!r}")

print("\n=== 2. Ground total on invoice image (POST /ground) ===")
gnd = client.grounding.image(question="the invoice total", images=[inv_path])
print(f"  found={gnd.found}  boxes={[r.model_dump(exclude_none=True) for r in gnd.value]}")

print("\n=== 3. Verify PO & invoice match (POST /boolean) ===")
approved = fields["Approved Total"].value if "Approved Total" in fields and fields["Approved Total"].found else "$4,500.00"
res = client.decisions.boolean(
    state=f"Approved Purchase Order Total: {approved}",
    images=[inv_path],
    question=f"Does the total shown on this invoice match the approved PO total of {approved}?",
    mode="deep",
    allow_abstain=True,
)
print(f"  status={res.status}  value={res.value}  p={res.probability}  abstain_reason={res.abstain_reason}")
