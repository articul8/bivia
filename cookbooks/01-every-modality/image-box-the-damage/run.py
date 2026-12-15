"""Point to the damage in a dock photo. /ground returns one box per call, so each object is its own question.

    python3 run.py
    python3 run.py "Find the forklift."      ask your own question
"""
import pathlib
import sys
from concurrent.futures import ThreadPoolExecutor

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
photo_path = HERE / "data" / "dock_photo.jpg"
questions = sys.argv[1:2] or ["Find the broken wooden crate.", "Find the rusted gear housing."]

client = Bivia()

with ThreadPoolExecutor() as pool:
    results = list(pool.map(lambda q: (q, client.grounding.image(question=q, images=[photo_path])), questions))

for q, res in results:
    print(f"\n{q}")
    if not res.found:
        print("  not found")
    for region in res.value:
        print(f"  {region.label}: box {region.box}")  # [x1, y1, x2, y2]
