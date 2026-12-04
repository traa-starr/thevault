"""Spike: suggest likely versions of each fire (Favorite) song among his kept songs.

Read-only, same rules as version_finder_test.py: a COPY of vault.db opened read-only, the
library's own audio read through ffmpeg, output only to spike/output/. Suggestions only.
Strong = sound score >= CUT and lengths within 10 s; maybe = sound only.
Earliest render = earliest source-file modified time among the Favorite, its family and its matches.

usage: python spike/version_finder_favorites.py <copy of vault.db> <Vault library folder>
"""
import json, sqlite3, subprocess, sys, time
from datetime import datetime
from pathlib import Path
from version_finder_test import OUT, CACHE, MIN_OVERLAP, LEN_SLACK, fingerprint, spectra, best_match

CUT = 0.70
SKIP_TITLES = {"NUN2SAY MASTER-006"}  # muted render (Mojo, 2026-12-04)


def main(db, lib):
    CACHE.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect("file:" + db + "?mode=ro", uri=True)
    rows = c.execute(
        """select i.song_id, s.title, i.code, i.name, l.seconds, i.src_mtime,
                  coalesce(f.main_id, i.song_id), r.value
           from imported i join songs s on s.id=i.song_id
           join song_fields m on m.song_id=i.song_id and m.field='mine' and m.value='mine'
           left join song_lengths l on l.song_id=i.song_id
           left join song_family f on f.song_id=i.song_id
           left join song_ratings r on r.song_id=i.song_id""").fetchall()
    fam_of = {}
    songs, t0 = [], time.time()
    for n, (sid, title, code, name, secs, mtime, fam, rating) in enumerate(rows, 1):
        fam_of.setdefault(fam, []).append((title, mtime))
        if title in SKIP_TITLES:
            continue
        try:
            fp = fingerprint(Path(lib, "audio", code, name), code)
        except (subprocess.CalledProcessError, FileNotFoundError):
            continue
        if len(fp) < MIN_OVERLAP:
            continue
        songs.append(dict(id=sid, title=title, secs=secs, mtime=mtime, fam=fam, fire=rating == "fire", fp=fp))
        if n % 100 == 0:
            print(f"fingerprinted {n}/{len(rows)}  {time.time() - t0:.0f}s", flush=True)
    for s in songs:
        s["spec"] = spectra(s.pop("fp"))
    favs = [s for s in songs if s["fire"]]
    day = lambda t: datetime.fromtimestamp(t).strftime("%Y-%m-%d")
    report = []
    for f in favs:
        hits = []
        for o in songs:
            if o["id"] == f["id"]:
                continue
            score = best_match(f["spec"], o["spec"])
            if score is None or score < CUT:
                continue
            gap = abs(f["secs"] - o["secs"]) if f["secs"] and o["secs"] else None
            hits.append(dict(title=o["title"], score=round(score, 3), len_gap=None if gap is None else round(gap, 1),
                             kind="strong" if gap is not None and gap <= LEN_SLACK else "maybe",
                             in_family=o["fam"] == f["fam"],
                             render=day(o["mtime"])))
        times = [f["mtime"]] + [m for _, m in fam_of.get(f["fam"], [])] + \
                [o["mtime"] for o in songs if any(h["title"] == o["title"] for h in hits)]
        report.append(dict(title=f["title"], render=day(f["mtime"]), earliest=day(min(times)),
                           family_size=len(fam_of[f["fam"]]),
                           matches=sorted(hits, key=lambda h: -h["score"])))
    (OUT / "version-finder-favorites.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    missing = len([r for r in rows if r[7] == "fire"]) - len(favs)
    print(f"songs {len(songs)}  favorites {len(favs)} (+{missing} not fingerprinted)  {time.time() - t0:.0f}s")
    for r in report:
        new = [h for h in r["matches"] if not h["in_family"]]
        old = len(r["matches"]) - len(new)
        print(f"\n{r['title']}  (render {r['render']}, earliest {r['earliest']}, already-in-family matches {old})")
        for h in new:
            print(f"   NEW {h['kind']:6s} {h['score']:.3f} gap {h['len_gap']}s  {h['title']}  ({h['render']})")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
