"""Spike: score spike/output/version-finder-pairs.json against my families at a few cut-offs.

Strong = sound at or above the cut-off AND lengths within 10 s. Maybe = sound only.
usage: python spike/version_finder_score.py
"""
import json
from pathlib import Path

OUT = Path(__file__).parent / "output"
pairs = json.loads((OUT / "version-finder-pairs.json").read_text(encoding="utf-8"))
known = [p for p in pairs if p["same"]]
other = [p for p in pairs if not p["same"]]


def pct(xs, q):
    xs = sorted(x["score"] for x in xs)
    return xs[min(len(xs) - 1, int(q * len(xs)))]


print(f"known pairs {len(known)}, other pairs {len(other)}")
for name, xs in (("known", known), ("other", other)):
    print(name, "score at 10/25/50/75/90/99%:", [pct(xs, q) for q in (.1, .25, .5, .75, .9, .99)])
print()
print("cut   found(any)  strong  maybe | false(any)  false strong")
for cut in (0.60, 0.62, 0.64, 0.66, 0.68, 0.70, 0.75, 0.80):
    hit = [p for p in known if p["score"] >= cut]
    bad = [p for p in other if p["score"] >= cut]
    strong = lambda xs: sum(1 for p in xs if p["len_gap"] is not None and p["len_gap"] <= 10)
    print(f"{cut:.2f}  {len(hit):4d} ({len(hit) / len(known):4.0%})  {strong(hit):4d}  {len(hit) - strong(hit):4d}"
          f"  | {len(bad):5d}  {strong(bad):5d}")
print("\nlength check alone (within 10 s):",
      sum(1 for p in known if p["len_gap"] is not None and p["len_gap"] <= 10), "known,",
      sum(1 for p in other if p["len_gap"] is not None and p["len_gap"] <= 10), "other")
print("\ntop 15 cross-family pairs (maybe the same song, unfiled):")
for p in sorted(other, key=lambda p: -p["score"])[:15]:
    print(f"  {p['score']:.3f}  gap {p['len_gap']}s  {p['a']}  |  {p['b']}")
