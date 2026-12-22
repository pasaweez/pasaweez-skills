"""usage: python3 cues.py WORK_DIR CAPTIONS.srt
Converts meeting captions (Google Meet style: each cue's text starts with "(Display Name)") into
WORK_DIR/cues.json = [[start_abs, end_abs, "P<n>"], ...] in seconds since local midnight.
Name -> label map comes from config.json "speakers"; unknown names get the next free P<n> and are added to it.
"""
import json, re, sys

W, SRT = sys.argv[1], sys.argv[2]
cfg = json.load(open(f"{W}/config.json"))
T0, MAP = cfg["start"], cfg.setdefault("speakers", {})
cues = []
for block in open(SRT, encoding="utf-8").read().strip().split("\n\n"):
    m = re.search(r"(\d+):(\d+):(\d+)[,.]\d+ --> (\d+):(\d+):(\d+)[,.]\d+\s*\n\s*\((.+?)\)", block)
    if not m:
        continue
    h, mi, s, h2, mi2, s2, name = m.groups()
    if name not in MAP:
        MAP[name] = f"P{len(MAP) + 1}"
    cues.append([T0 + int(h) * 3600 + int(mi) * 60 + int(s), T0 + int(h2) * 3600 + int(mi2) * 60 + int(s2), MAP[name]])
json.dump(cues, open(f"{W}/cues.json", "w"), ensure_ascii=False)
json.dump(cfg, open(f"{W}/config.json", "w"), ensure_ascii=False, indent=1)
print(len(cues), "cues,", len(MAP), "speakers:", MAP)
