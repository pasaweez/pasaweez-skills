"""usage: python3 assemble.py WORK_DIR OUT_PREFIX
Writes OUT_PREFIX_transcript.{json,md,srt} from segments.json + corrected/chunk_*.json + speakers.json + transcript_header.md.
.md uses wall-clock [HH:MM:SS]; .srt is relative to the recording start so it lines up with the video.
speakers.json: {"P1": {"label": "<name called in meetings>", "name": "<optional: account, side>"}, ...} -> "label (name)"
"""
import glob, json, sys

W, OUT = sys.argv[1], sys.argv[2]
segs = json.load(open(f"{W}/segments.json"))
cor = {o["id"]: o for f in sorted(glob.glob(f"{W}/corrected/chunk_*.json")) for o in json.load(open(f))}
spk = json.load(open(f"{W}/speakers.json"))
T0 = json.load(open(f"{W}/config.json"))["start"]
lab = lambda k: (lambda s: s["label"] + (f" ({s['name']})" if s.get("name") else ""))(spk.get(k, {"label": "?"}))
hms = lambda t: f"{int(t) // 3600:02d}:{int(t) % 3600 // 60:02d}:{int(t) % 60:02d}"
srt = lambda t: f"{hms(t - T0)},{int(round((t - int(t)) * 1000)) % 1000:03d}"

missing = [s["id"] for s in segs if s["id"] not in cor]
if missing:
    raise SystemExit(f"missing corrected segments: {missing[:10]} ({len(missing)})")
rows = []
for s in segs:
    c = cor[s["id"]]
    if c.get("drop"):
        continue
    turns = [t for t in (c.get("turns") or [c]) if (t.get("text") or "").strip()]
    total, t0 = sum(len(t["text"]) for t in turns) or 1, s["start"]
    for t in turns:  # split a segment's time span across its turns by text length
        t1 = t0 + (s["end"] - s["start"]) * len(t["text"]) / total
        rows.append(dict(id=s["id"], start=round(t0, 2), end=round(t1, 2), spk=t["spk"], text=t["text"].strip()))
        t0 = t1
json.dump(rows, open(f"{OUT}_transcript.json", "w"), ensure_ascii=False, indent=1)
md, prev = [], None
for r in rows:
    if r["spk"] != prev:
        md.append(f"\n**{lab(r['spk'])}**  ")
        prev = r["spk"]
    md.append(f"`[{hms(r['start'])}]` {r['text']}  ")
open(f"{OUT}_transcript.md", "w").write(open(f"{W}/transcript_header.md").read() + "\n".join(md) + "\n")
with open(f"{OUT}_transcript.srt", "w") as f:
    for n, r in enumerate(rows, 1):
        f.write(f"{n}\n{srt(r['start'])} --> {srt(r['end'])}\n{lab(r['spk'])}: {r['text']}\n\n")
print(len(rows), "rows,", sum(bool(c.get("drop")) for c in cor.values()), "segments dropped")
