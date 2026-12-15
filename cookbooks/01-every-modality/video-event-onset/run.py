"""Find the onset timestamp of an event in a video clip via POST /ground (kind: event).

    python3 run.py [path/to/clip.mp4] [event description]
"""
import pathlib
import sys

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
video_path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "data" / "event.mp4"
question = sys.argv[2] if len(sys.argv) > 2 else "the red square appears"

client = Bivia(timeout=180.0)

res = client.grounding.video(
    video=video_path,
    question=question,
    kind="event",
    coarse_step=1.0,
    fine_resolution=0.25,
)
print(f"duration={res.duration_s}s  scanned={res.scanned} frames")
for hit in res.hits:
    print(f"  onset_t={hit.onset_t}s  confidence={hit.confidence:.2f}")
