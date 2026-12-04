"""Spike: title signal for the version finder. Finds kept songs not yet in one family whose titles
look like the same song ("pretzel-001" / "pretzel 2", "quit" / "quit_playin"), then scores their sound.
title + sound >= 0.70 = both agree; otherwise title only (could be two songs with one name: check by ear).

Read-only, same rules as version_finder_test.py. Run after version_finder_all.py (uses its fingerprint cache).
usage: python spike/version_finder_titles.py <copy of vault.db> <Vault library folder>
"""
import json, re, sqlite3, subprocess, sys
from difflib import SequenceMatcher
from pathlib import Path
from version_finder_test import OUT, CACHE, MIN_OVERLAP, fingerprint, spectra, best_match

SKIP_TITLES = {"NUN2SAY MASTER-006"}
EXTRA = r"(new|old|mix|remix|master|mastered|remaster|final|edit|ver|version|v\d+|demo|rough|bounce|open|copy|1st|2nd|3rd|joint|prod.*)"


def base(title):
    t = title.lower()
    if re.match(r"\s*project[_ ]?\d", t):   # FL's default names say nothing about the song
        return ""
    t = re.sub(r"\(\d+\)", " ", t)
    t = re.sub(r"[-_.]+", " ", t)
    t = re.sub(r"\b(\d{1,3})\b", " ", t)           # take numbers like -001, 2, 3
    t = re.sub(r"\b" + EXTRA + r"\b", " ", t)
    return re.sub(r"[^a-z0-9!]+", "", t)


def same_title(a, b):
    if len(a) < 3 or len(b) < 3:
        return False
    if a == b:
        return True
    short, long_ = sorted((a, b), key=len)
    if long_.startswith(short) and len(short) >= 4:   # quit / quitplayin
        return True
    return SequenceMatcher(None, a, b).ratio() >= 0.88


def main(db, lib):
    c = sqlite3.connect("file:" + db + "?mode=ro", uri=True)
    rows = c.execute(
        """select i.song_id, s.title, i.code, i.name, coalesce(f.main_id, i.song_id)
           from imported i join songs s on s.id=i.song_id
           join song_fields m on m.song_id=i.song_id and m.field='mine' and m.value='mine'
           left join song_family f on f.song_id=i.song_id""").fetchall()
    rows = [r for r in rows if r[1] not in SKIP_TITLES]
    keys = [base(r[1]) for r in rows]
    pairs = [(i, j) for i in range(len(rows)) for j in range(i + 1, len(rows))
             if rows[i][4] != rows[j][4] and same_title(keys[i], keys[j])]
    spec = {}
    def get(k):
        if k not in spec:
            try:
                fp = fingerprint(Path(lib, "audio", rows[k][2], rows[k][3]), rows[k][2])
                spec[k] = spectra(fp) if len(fp) >= MIN_OVERLAP else None
            except (subprocess.CalledProcessError, FileNotFoundError):
                spec[k] = None
        return spec[k]
    out = []
    for i, j in pairs:
        a, b = get(i), get(j)
        s = best_match(a, b) if a is not None and b is not None else None
        out.append(dict(a=rows[i][1], b=rows[j][1], sound=None if s is None else round(s, 3),
                        both=s is not None and s >= 0.70))
    out.sort(key=lambda p: (not p["both"], p["a"].lower()))
    (OUT / "version-finder-titles.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"title pairs {len(out)}: title + sound {sum(p['both'] for p in out)}, "
          f"title only {sum(not p['both'] for p in out)}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
