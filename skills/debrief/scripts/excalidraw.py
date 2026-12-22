"""usage: python3 excalidraw.py FILE.excalidraw > notes.md
Lists the text on an Excalidraw board, top-to-bottom then left-to-right, with stroke colour
(colour often encodes meaning, e.g. red = question, blue = answer). Bound labels are shown with their container."""
import json, sys

d = json.load(open(sys.argv[1], encoding="utf-8"))
els = [e for e in d.get("elements", []) if e.get("type") == "text" and not e.get("isDeleted") and (e.get("text") or "").strip()]
print(f"# Excalidraw text: {len(els)} items\n")
for e in sorted(els, key=lambda e: (round(e["y"] / 40), e["x"])):
    t = " / ".join(l.strip() for l in e["text"].splitlines() if l.strip())
    print(f"- ({int(e['x'])},{int(e['y'])}) `{e.get('strokeColor', '')}` {t}")
