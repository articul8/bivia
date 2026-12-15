"""Supplier dispute: ask one question per input across PDF, images, signals, and video,
then chain the typed answers as text into a single /decide call.

    python3 run.py
"""
import datetime
import json
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"

US = "We are Acme Manufacturing (乙 in the attached supplier contract). Our supplier is Toho Seiki (甲)."

contract = DATA / "contract_ja.pdf"
scorecard = DATA / "scorecard.png"
delay_email = DATA / "delay_email.png"
dock_photo = DATA / "dock_photo.jpg"
call_video = DATA / "call.mp4"
gauge = json.loads((DATA / "gauge.json").read_text(encoding="utf-8"))

client = Bivia(timeout=180.0)


def summarize(res) -> str:
    if getattr(res, "status", None) == "abstained":
        return f"abstained ({res.abstain_reason})"
    if hasattr(res, "hits"):
        return ", ".join(f"{round(h.start)}–{round(h.end)} s" for h in res.hits) or "not found"
    val = getattr(res, "value", None)
    if val is None:
        return "not available"
    if isinstance(val, list):
        items = [getattr(x, "label", str(x)) for x in val]
        return ", ".join(items) or "none"
    prob = getattr(res, "probability", None)
    return f"{val} ({round(prob * 100)}%)" if isinstance(prob, (int, float)) else str(val)


def step(label: str, endpoint: str, res):
    print(f"== {label}  ({endpoint})")
    print(f"   {summarize(res)}")
    return res


renew = step(
    "Does the contract renew automatically?",
    "/boolean",
    client.decisions.boolean(
        state="Attached: our supplier contract.",
        question="Does this contract renew automatically?",
        documents=[contract],
        mode="fast",
        allow_abstain=True,
    ),
)

clauses = step(
    "Which clauses matter if we leave Toho?",
    "/set",
    client.decisions.multi_select(
        state=f"{US} Toho Seiki keeps shipping late and we plan to move GH-220 to another supplier. The screenshot is our supplier scorecard.",
        question="Which contract clauses create a right, a cost, or a deadline for us if we move away from Toho Seiki?",
        options=[
            "Art. 1: Purpose (第1条)",
            "Art. 5: Late-delivery damages (第5条)",
            "Art. 8: Quality warranty (第8条)",
            "Art. 12: Term & automatic renewal (第12条)",
            "Art. 14: Termination for repeated late delivery (第14条)",
            "Art. 16: Minimum purchase volume (第16条)",
            "Art. 19: Governing law (第19条)",
            "Art. 20: Confidentiality (第20条)",
        ],
        images=[scorecard],
        documents=[contract],
        mode="fast",
        allow_abstain=True,
    ),
)

quality = step(
    "Is Toho's part quality slipping?",
    "/ds",
    client.data.decide(
        signals=[{"name": gauge["name"], "data": [gauge["data"]], "fs": 1, "dtype": "float32"}],
        question=(
            f"Bore diameter (mm) of incoming Toho Seiki GH-220 lots, nominal {gauge['nominal']} "
            f"± {gauge['tolerance']}, one value per lot in arrival order. What is happening to the process?"
        ),
        options=["Process stable (in control)", "Mean drifting upward (trend)", "Variance increasing", "Sensor noise only"],
        kind="set",
    ),
)

crate = step(
    "Damage in Toho's last shipment?",
    "/ground",
    client.grounding.image(question="Find the broken wooden crate.", images=[dock_photo]),
)

angry = step(
    "When does the customer look angry on the call?",
    "/ground",
    client.grounding.video(
        video=call_video,
        question="the customer on the call looks angry",
        kind="object",
        coarse_step=3,
        fine_resolution=0.5,
        boxes_on_hits=False,
        max_probes=80,
    ),
)

supplier = step(
    "Which supplier should we choose?",
    "/choice",
    client.decisions.choice(
        state=f"{US} Our customer Northline Automotive is escalating late GH-220 gear housings. Attached: our supplier scorecard and the delay email from Toho.",
        question="Which supplier should we choose for GH-220 going forward?",
        choices=[
            "Stay with Toho Seiki",
            "Switch to Kestrel Components",
            "Switch to Meridian Castings",
            "Split volume: Toho Seiki + Meridian Castings",
        ],
        images=[scorecard, delay_email],
        documents=[contract],
        mode="fast",
        allow_abstain=True,
    ),
)

findings = "\n".join([
    f"1. Does the contract auto-renew? -> {summarize(renew)}",
    f"2. Which contract clauses apply if we move away from Toho? -> {summarize(clauses)}",
    f"3. Is Toho's part quality slipping? -> {summarize(quality)}",
    f"4. Damage found in the dock photo -> {summarize(crate)}",
    f"5. Customer looks angry on the call at -> {summarize(angry)}",
    f"6. Which supplier should we choose? -> {summarize(supplier)}",
])

print("\n== Decision from these findings  (/decide)")
print(findings)
today = datetime.date.today().strftime("%d %B %Y")
final = client.decisions.create(
    state=(
        f"We are Acme Manufacturing; our GH-220 supplier is Toho Seiki. Today is {today}.\n\n"
        f"Questions we already answered from the call, the contract, the screenshots, the dock photo and the gauge data:\n{findings}"
    ),
    question="Given these findings, what should Acme do about GH-220 now?",
    outcomes=[
        "Stay with Toho Seiki and accept their recovery plan",
        "Terminate Toho now under Art. 14, claim Art. 5 late-delivery damages, and move GH-220 to Kestrel",
        "Keep the Toho contract running, shift GH-220 volume to Kestrel, and pay the Art. 16 shortfall fee",
        "Send Toho a non-renewal notice under Art. 12 and move to Kestrel when the contract ends in March 2027",
        "Move GH-220 to Meridian Castings",
    ],
    mode="fast",
    allow_abstain=True,
)
print(f"\nFinal decision -> {summarize(final)}")
