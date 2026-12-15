"""Gate LLM draft answers against retrieved sources (/boolean) and attach verbatim citations (/span).

    python3 run.py
"""
import json
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
case = json.loads((HERE / "data" / "rag_case.json").read_text(encoding="utf-8"))
source = case["source"]

client = Bivia()

for draft in case["drafts"]:
    state = f"SOURCE:\n{source}\n\nDRAFT ANSWER:\n{draft['answer']}"
    res = client.decisions.boolean(
        state=state,
        question="Is every factual claim in the DRAFT ANSWER fully supported by the SOURCE?",
        mode="deep",
        allow_abstain=True,
    )
    verdict = "ALLOW" if (res.status == "answered" and res.value == "yes") else "BLOCK"
    print(f"[{draft['label']:<12}] {verdict:<5}  value={res.value}  p={res.probability}  status={res.status}")

    if verdict == "ALLOW":
        sp = client.decisions.span(
            state=source,
            question=f"Which exact passage supports: {draft['answer']}",
        )
        for s in sp.value or []:
            print(f"    citation [{s.start}:{s.end}]: {s.text!r}")
