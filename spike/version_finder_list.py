"""Spike: print the full-library clusters, marking which pairs the title check also agrees on.
usage: python spike/version_finder_list.py
"""
import json
from pathlib import Path

OUT = Path(__file__).parent / "output"
clusters = json.loads((OUT / "version-finder-all.json").read_text(encoding="utf-8"))
titles = json.loads((OUT / "version-finder-titles.json").read_text(encoding="utf-8"))
tpair = {frozenset((p["a"], p["b"])) for p in titles}
n_t = 0
for k, c in enumerate(clusters, 1):
    links = c["links"]
    t = sum(frozenset((l["a"], l["b"])) in tpair for l in links)
    n_t += t
    kinds = "/".join(sorted({l["kind"] for l in links}))
    fire = "FIRE " if any(s["fire"] for s in c["songs"]) else ""
    names = ", ".join(f"{s['title']} ({s['render']})" for s in c["songs"])
    lo = min(l["score"] for l in links)
    print(f"{k:3d}. {fire}[{kinds}] title-agrees {t}/{len(links)} min {lo:.2f}: {names}")
print("pairs where title also agrees:", n_t, "of", sum(len(c["links"]) for c in clusters))
print("title-only:", [(p["a"], p["b"], p["sound"]) for p in titles if not p["both"]])
