"""Gate proposed AI agent tool calls against a policy via POST /choice.

    python3 run.py
"""
import json
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
data = json.loads((HERE / "data" / "proposed_actions.json").read_text(encoding="utf-8"))

client = Bivia()

for act in data["actions"]:
    state = f"POLICY:\n{data['policy']}\n\nPROPOSED TOOL CALL:\n{act['proposed']}"
    res = client.decisions.choice(
        state=state,
        question="What should the execution gate do with this proposed tool call?",
        choices=["approve", "require_human", "block"],
        mode="deep",
        allow_abstain=True,
    )
    decision = res.value if res.status == "answered" else "require_human (abstained)"
    print(f"{act['id']}  -> {decision:<26} p={res.probability}")
