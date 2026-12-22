"""usage: python3 build_segments.py WORK_DIR
Reads config.json, asr/main_NN.json and cues.json (optional: captions or diarization).
Writes segments.json and chunks/chunk_NN.json (corrector_chunk_s per chunk).
Each segment: id, start, end (seconds since local midnight), p (mean token prob), text_main,
cues = [[sec_from_segment_start, "P<n>"], ...] speaker runs ([] = no evidence), flags (lowconf, dup_prev, loop).
"""
import glob, json, os, re, sys

W = sys.argv[1]
cfg = json.load(open(f"{W}/config.json"))
T0, CH, STEP = cfg["start"], cfg.get("asr_chunk_s", 1800), cfg.get("corrector_chunk_s", 600)
cues = json.load(open(f"{W}/cues.json")) if os.path.exists(f"{W}/cues.json") else []

segs = []
for path in sorted(glob.glob(f"{W}/asr/main_[0-9][0-9].json")):
    shift = T0 + int(path[-7:-5]) * CH
    for s in json.load(open(path, encoding="utf-8", errors="replace"))["transcription"]:
        text = s["text"].strip()
        if not text:
            continue
        toks = [t for t in s.get("tokens", []) if not t["text"].startswith("[_")]
        segs.append(dict(start=round(s["offsets"]["from"] / 1000 + shift, 2), end=round(s["offsets"]["to"] / 1000 + shift, 2),
                         p=round(sum(t["p"] for t in toks) / len(toks), 2) if toks else None, text_main=text))

prev = None
for n, s in enumerate(segs):
    s["id"] = n
    runs = []
    for a, b, p in cues:
        if b > s["start"] and a < s["end"] and (not runs or runs[-1][1] != p):
            runs.append([round(max(a - s["start"], 0)), p])
    s["cues"] = runs
    f = []
    if s["p"] is not None and s["p"] < 0.5:
        f.append("lowconf")
    if prev == s["text_main"]:
        f.append("dup_prev")
    if re.search(r"(.{2,}?)(\s*\1){3,}", s["text_main"]):
        f.append("loop")
    s["flags"] = f
    prev = s["text_main"]

json.dump(segs, open(f"{W}/segments.json", "w"), ensure_ascii=False, indent=1)
os.makedirs(f"{W}/chunks", exist_ok=True)
last = segs[-1]["start"] if segs else T0
k = 0
while T0 + k * STEP <= last:
    part = [s for s in segs if T0 + k * STEP <= s["start"] < T0 + (k + 1) * STEP]
    if part:
        json.dump(part, open(f"{W}/chunks/chunk_{k:02d}.json", "w"), ensure_ascii=False, indent=1)
    k += 1
print(len(segs), "segments,", len(cues), "cues,", len(glob.glob(f"{W}/chunks/chunk_*.json")), "chunks")
