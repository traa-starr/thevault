"""Spike: would sound fingerprints have found the song families I already made?

Read-only. Opens a COPY of vault.db read-only, reads the Vault library's own audio copies
through ffmpeg's built-in Chromaprint (no install), and writes only to spike/output/.
Never writes to the database or to song_family; suggestions only.

usage: python spike/version_finder_test.py <copy of vault.db> <Vault library folder>
"""
import json, sqlite3, subprocess, sys, time
from pathlib import Path
import numpy as np

OUT = Path(__file__).parent / "output"
CACHE = OUT / "fp-cache"
MAX_SEC = 360          # fingerprint the first 6 minutes
N = 8192               # FFT size: fits two 6-minute prints
ITEMS_PER_SEC = 8.07   # Chromaprint frames per second (about 0.124 s each)
MIN_OVERLAP = int(30 * ITEMS_PER_SEC)
LEN_SLACK = 10.0       # seconds, the soft length check


def family_songs(db):
    c = sqlite3.connect("file:" + db + "?mode=ro", uri=True)
    return c.execute(
        """select f.song_id, f.main_id, s.title, i.code, i.name, l.seconds
           from song_family f join songs s on s.id=f.song_id
           join imported i on i.song_id=f.song_id
           left join song_lengths l on l.song_id=f.song_id order by f.main_id""").fetchall()


def fingerprint(path, key):
    cache = CACHE / (key + ".npy")
    if cache.exists():
        return np.load(cache)
    out = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-t", str(MAX_SEC), "-ac", "1",
         "-f", "chromaprint", "-fp_format", "raw", "-"], capture_output=True, check=True).stdout
    fp = np.frombuffer(out, dtype="<u4").copy()
    np.save(cache, fp)
    return fp


def spectra(fp):
    """32 bit-planes as +1/-1, plus a ones mask, both as FFTs."""
    bits = ((fp[None, :] >> np.arange(32, dtype=np.uint32)[:, None]) & 1).astype(np.float32) * 2 - 1
    planes = np.fft.rfft(bits, N).astype(np.complex64)
    mask = np.fft.rfft(np.ones(len(fp), np.float32), N).astype(np.complex64)
    return planes, mask


def best_match(a, b):
    """Highest share of matching bits at any offset with at least 30 s of overlap; 0.5 is chance."""
    pa, ma = a
    pb, mb = b
    corr = np.fft.irfft((pa * np.conj(pb)).sum(0), N)
    ov = np.rint(np.fft.irfft(ma * np.conj(mb), N))
    ok = ov >= MIN_OVERLAP
    if not ok.any():
        return None
    share = 0.5 + corr[ok] / (2 * 32 * ov[ok])
    return float(share.max())


def main(db, lib):
    OUT.mkdir(exist_ok=True)
    CACHE.mkdir(exist_ok=True)
    rows = family_songs(db)
    t0 = time.time()
    songs = []
    for n, (sid, main_id, title, code, name, secs) in enumerate(rows, 1):
        path = Path(lib, "audio", code, name)
        try:
            fp = fingerprint(path, code)
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            print("skip (no audio):", title, type(e).__name__)
            continue
        if len(fp) < MIN_OVERLAP:
            print("skip (under 30 s):", title)
            continue
        songs.append(dict(id=sid, fam=main_id, title=title, secs=secs, spec=spectra(fp)))
        if n % 25 == 0:
            print(f"fingerprinted {n}/{len(rows)}  {time.time() - t0:.0f}s", flush=True)
    pairs = []
    for i in range(len(songs)):
        for j in range(i + 1, len(songs)):
            a, b = songs[i], songs[j]
            s = best_match(a["spec"], b["spec"])
            if s is None:
                continue
            gap = abs((a["secs"] or 0) - (b["secs"] or 0)) if a["secs"] and b["secs"] else None
            pairs.append(dict(a=a["title"], b=b["title"], same=a["fam"] == b["fam"], score=round(s, 4),
                              len_gap=None if gap is None else round(gap, 1)))
    (OUT / "version-finder-pairs.json").write_text(json.dumps(pairs, indent=1), encoding="utf-8")
    print(f"songs {len(songs)}  pairs {len(pairs)}  known pairs {sum(p['same'] for p in pairs)}  "
          f"{time.time() - t0:.0f}s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
