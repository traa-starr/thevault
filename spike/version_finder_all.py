"""Spike: suggest likely versions across all his kept songs, as clusters not yet in one family.

Read-only, same rules as version_finder_test.py. Cut-offs from Mojo's check of the Favorites run (2026-12-04):
strong = sound >= 0.70 and lengths within 10 s; maybe = sound >= 0.80 with lengths further apart.

usage: python spike/version_finder_all.py <copy of vault.db> <Vault library folder>
"""
import json, sqlite3, subprocess, sys, time
from datetime import datetime
from pathlib import Path
from version_finder_test import OUT, CACHE, MIN_OVERLAP, LEN_SLACK, fingerprint, spectra, best_match

STRONG, MAYBE = 0.70, 0.80
SKIP_TITLES = {"NUN2SAY MASTER-006"}  # muted render (Mojo, 2026-12-04)


def main(db, lib):
    CACHE.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect("file:" + db + "?mode=ro", uri=True)
    rows = c.execute(
        """select i.song_id, s.title, i.code, i.name, l.seconds, i.src_mtime, coalesce(f.main_id, i.song_id), r.value
           from imported i join songs s on s.id=i.song_id
           join song_fields m on m.song_id=i.song_id and m.field='mine' and m.value='mine'
           left join song_lengths l on l.song_id=i.song_id
           left join song_family f on f.song_id=i.song_id
           left join song_ratings r on r.song_id=i.song_id""").fetchall()
    songs, t0 = [], time.time()
    for sid, title, code, name, secs, mtime, fam, rating in rows:
        if title in SKIP_TITLES:
            continue
        try:
            fp = fingerprint(Path(lib, "audio", code, name), code)
        except (subprocess.CalledProcessError, FileNotFoundError):
            continue
        if len(fp) >= MIN_OVERLAP:
            songs.append(dict(title=title, secs=secs, mtime=mtime, fam=fam, fire=rating == "fire", spec=spectra(fp)))
    print(f"songs {len(songs)} fingerprinted  {time.time() - t0:.0f}s", flush=True)
    hits = []
    for i in range(len(songs)):
        for j in range(i + 1, len(songs)):
            a, b = songs[i], songs[j]
            if a["fam"] == b["fam"]:
                continue  # already in one family
            s = best_match(a["spec"], b["spec"])
            if s is None or s < STRONG:
                continue
            gap = abs(a["secs"] - b["secs"]) if a["secs"] and b["secs"] else None
            kind = "strong" if gap is not None and gap <= LEN_SLACK else ("maybe" if s >= MAYBE else None)
            if kind:
                hits.append((i, j, kind, round(s, 3), None if gap is None else round(gap, 1)))
        if i % 100 == 0:
            print(f"compared {i}/{len(songs)}  {time.time() - t0:.0f}s", flush=True)
    # clusters: songs joined by any suggestion; a song's existing family counts as one node
    parent = {}
    def find(x):
        parent.setdefault(x, x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for i, j, *_ in hits:
        parent[find(songs[i]["fam"])] = find(songs[j]["fam"])
    clusters = {}
    for i, j, kind, s, gap in hits:
        clusters.setdefault(find(songs[i]["fam"]), []).append((i, j, kind, s, gap))
    day = lambda t: datetime.fromtimestamp(t).strftime("%Y-%m-%d")
    report = []
    for links in clusters.values():
        idx = sorted({k for i, j, *_ in links for k in (i, j)}, key=lambda k: songs[k]["mtime"])
        report.append(dict(
            songs=[dict(title=songs[k]["title"], render=day(songs[k]["mtime"]), fire=songs[k]["fire"]) for k in idx],
            links=[dict(a=songs[i]["title"], b=songs[j]["title"], kind=kind, score=s, len_gap=gap)
                   for i, j, kind, s, gap in links],
            strong=any(l[2] == "strong" for l in links)))
    report.sort(key=lambda r: (not any(s["fire"] for s in r["songs"]), not r["strong"], r["songs"][0]["render"]))
    (OUT / "version-finder-all.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    print(f"done {time.time() - t0:.0f}s  pairs {len(hits)} "
          f"(strong {sum(h[2] == 'strong' for h in hits)}, maybe {sum(h[2] == 'maybe' for h in hits)})  "
          f"clusters {len(report)}  songs in them {sum(len(r['songs']) for r in report)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
