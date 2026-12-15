"""Is the supplier's part quality slipping? Send 96 raw bore-diameter readings to /ds and ask which patterns are present.

    python3 run.py
"""
import json
import pathlib

from bivia import Bivia

HERE = pathlib.Path(__file__).resolve().parent
gauge = json.loads((HERE / "data" / "gauge.json").read_text(encoding="utf-8"))

client = Bivia()

res = client.data.decide(
    signals=[{"name": gauge["name"], "data": [gauge["data"]], "fs": 1, "dtype": "float32"}],
    question=(
        f"Bore diameter (mm) of incoming GH-220 lots, nominal {gauge['nominal']:.3f} ± {gauge['tolerance']}, "
        "one value per lot in arrival order. What is happening to the process?"
    ),
    options=["Process stable (in control)", "Mean drifting upward (trend)", "Variance increasing", "Sensor noise only"],
    kind="set",
)
print(f"{len(gauge['data'])} readings, status {res.status}\n")
for option, p in sorted((res.probabilities or {}).items(), key=lambda kv: -kv[1]):
    print(f"  {'●' if option in (res.value or []) else '○'} {option:<30} {p * 100:.1f}%")
