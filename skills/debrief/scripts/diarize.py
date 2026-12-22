# /// script
# requires-python = ">=3.10,<3.13"
# dependencies = ["pyannote.audio>=3.3,<4", "torch<2.6", "torchaudio<2.6", "huggingface_hub<1"]  # pyannote 3: torch 2.6 weights_only breaks its checkpoints, hub 1.0 dropped use_auth_token
# ///
"""usage: uv run diarize.py WORK_DIR
Speaker diarization with pyannote for recordings without captions.
Reads WORK_DIR/audio/main.wav and config.json "start"; writes WORK_DIR/cues.json = [[start_abs, end_abs, "P<n>"], ...].
Needs a Hugging Face token (run `hf auth login` once) and accepted terms for pyannote/speaker-diarization-3.1.
Optional config.json "num_speakers" helps when the head count is known.
"""
import json, sys
import torch
from pyannote.audio import Pipeline

W = sys.argv[1]
cfg = json.load(open(f"{W}/config.json"))
pipe = Pipeline.from_pretrained("pyannote/speaker-diarization-3.1")
if torch.backends.mps.is_available():
    pipe.to(torch.device("mps"))
kw = {"num_speakers": cfg["num_speakers"]} if cfg.get("num_speakers") else {}
dia = pipe(f"{W}/audio/main.wav", **kw)
labels, cues = {}, []
for turn, _, spk in dia.itertracks(yield_label=True):
    labels.setdefault(spk, f"P{len(labels) + 1}")
    cues.append([round(cfg["start"] + turn.start, 2), round(cfg["start"] + turn.end, 2), labels[spk]])
json.dump(cues, open(f"{W}/cues.json", "w"))
print(len(cues), "turns,", len(labels), "speakers", file=sys.stderr)
