"""Send a whole video to /ground and get back when something is visible (kind "object")
or when something starts (kind "event"). Bivia decodes and scans the clip server-side.

    python3 run.py
"""
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent

CASES = [
    {"clip": "syn_traffic_light", "question": "the red traffic light is lit", "kind": "object"},
    {"clip": "syn_traffic_light", "question": "the traffic light turns red", "kind": "event"},
    {"clip": "syn_ball_three_times", "question": "a red ball", "kind": "object"},
    {"clip": "syn_tank_overflow", "question": "the alarm lamp is lit bright red", "kind": "object"},
    {"clip": "syn_tank_overflow", "question": "a dog", "kind": "object"},
    {"clip": "syn_haystack_forklift", "question": "a yellow forklift", "kind": "object", "coarse_step": 3, "fine_resolution": 0.5},
]

client = Bivia(timeout=180.0)

# One at a time: a scan is heavy (each probed frame is an image), and some deployments process one request at a time.
for c in CASES:
    res = client.grounding.video(
        video=HERE / "data" / f"{c['clip']}.mp4",
        question=c["question"],
        kind=c["kind"],
        coarse_step=c.get("coarse_step", 1.0),
        fine_resolution=c.get("fine_resolution", 0.25),
        boxes_on_hits=False,
        max_probes=150,
    )
    shown = ", ".join(
        f"starts {h.onset_t} s" if h.onset_t is not None else f"{h.start}–{h.end} s"
        for h in res.hits
    ) or "no hit"
    print(f"{c['clip']}  \"{c['question']}\" ({c['kind']})\n    {shown}")
