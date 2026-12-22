"""usage: python3 validate.py WORK_DIR NN -> checks corrected/chunk_NN.json against chunks/chunk_NN.json; exit 1 on failure.
Each item: {id, spk, text} | {id, turns: [{spk, text}, ...]} | {id, drop: true}."""
import json, re, sys

W, k = sys.argv[1], sys.argv[2]
src = json.load(open(f"{W}/chunks/chunk_{k}.json"))
out = json.load(open(f"{W}/corrected/chunk_{k}.json"))
err = []
if [o.get("id") for o in out] != [s["id"] for s in src]:
    err.append("id list differs from source (keep every id, same order)")
turns = [t for o in out if not o.get("drop") for t in (o.get("turns") or [o])]
r = sum(len(t.get("text") or "") for t in turns) / max(sum(len(s["text_main"]) for s in src), 1)
if not 0.3 <= r <= 1.6:
    err.append(f"length ratio {r:.2f} outside 0.3-1.6")
for t in turns:
    if not re.fullmatch(r"P\d+|P\?", str(t.get("spk"))):
        err.append(f"spk must be P<n> or P?, got {t.get('spk')!r}")
        break
    if not (t.get("text") or "").strip():
        err.append("empty text in a kept segment (use drop: true)")
        break
unclear = sum("[ไม่ชัด]" in (t.get("text") or "") or "[inaudible]" in (t.get("text") or "") for t in turns)
# ponytail: unclear ratio is reported, never capped -- a cap makes correctors guess
print(f"chunk {k}: ratio={r:.2f} unclear={unclear}/{len(turns)} dropped={sum(bool(o.get('drop')) for o in out)}",
      "OK" if not err else "FAIL: " + "; ".join(err))
sys.exit(1 if err else 0)
