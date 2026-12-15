"""Combine /ds signal insights + localization with /audio/attribute sound_event into one /choice decision.

    python3 run.py [path/to/machine.wav]
"""
import pathlib
import sys

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
csv_path = HERE / "data" / "machine.csv"
audio_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "data" / "machine.wav"

client = Bivia()

ins = client.data.decide(signals=[csv_path], question="What stands out in these sensor readings?", kind="insights")
whn = client.data.decide(signals=[csv_path], question="When did a signal spike or shift?", kind="when")
aud = client.audio.attribute(attr="sound_event", audio=[audio_path])

print(f"Sensor insights : {ins.summary}")
print(f"Event timing    : {whn.summary}")
print(f"Audio event     : {aud.value}\n")

state = (
    f"Line 4 CNC Spindle Telemetry:\n"
    f"- Insights: {ins.summary}\n"
    f"- Events: {whn.summary}\n"
    f"- Microphone sound_event classification: {aud.value}\n"
)
res = client.decisions.choice(
    state=state,
    question="What operational action should the floor supervisor take?",
    choices=["continue", "schedule_maintenance", "halt_line"],
    mode="deep",
    allow_abstain=True,
)
print(f"Recommended action -> {res.value} (p={res.probability}, status={res.status})")
