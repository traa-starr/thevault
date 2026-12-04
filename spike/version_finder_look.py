"""Spike: list the known pairs it missed and how 'busy' each fingerprint is (few distinct values = mostly silence or one loop)."""
import json
from pathlib import Path

OUT = Path(__file__).parent / "output"
pairs = json.loads((OUT / "version-finder-pairs.json").read_text(encoding="utf-8"))
print("missed known pairs (score < 0.70):")
for p in sorted((p for p in pairs if p["same"] and p["score"] < 0.70), key=lambda p: p["score"]):
    print(f"  {p['score']:.3f}  gap {p['len_gap']}s  {p['a']}  |  {p['b']}")
hub = {}
for p in pairs:
    if not p["same"] and p["score"] >= 0.70:
        for t in (p["a"], p["b"]):
            hub[t] = hub.get(t, 0) + 1
print("songs in false matches >= 0.70:", sorted(hub.items(), key=lambda x: -x[1]))
