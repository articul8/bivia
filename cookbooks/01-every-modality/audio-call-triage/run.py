"""Classify audio emotion/condition and route a customer call directly from audio.

    python3 run.py [path/to/call.mp3]
"""
import pathlib
import sys

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
audio_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "data" / "customer_call.mp3"

client = Bivia()

for attr in ("emotion", "condition"):
    res = client.audio.attribute(attr=attr, audio=[audio_path])
    top = sorted((res.scores or {}).items(), key=lambda kv: -kv[1])[:3]
    top_str = ", ".join(f"{k}={v:.2f}" for k, v in top)
    print(f"{attr:<10} -> {res.value} ({top_str})")

res = client.decisions.choice(
    question="Which team should handle this customer call?",
    choices=["billing & refunds", "technical support", "sales", "account management"],
    audio=[audio_path],
)
print(f"route      -> {res.value} (p={res.probability}, status={res.status})")
