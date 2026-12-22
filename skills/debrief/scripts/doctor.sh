#!/usr/bin/env bash
# usage: doctor.sh [--diarize]   Checks what debrief needs; prints a fix for each missing piece. Exit 1 if anything required is missing.
miss=0
ok()   { printf '  ok    %s\n' "$1"; }
bad()  { printf '  MISS  %s -> %s\n' "$1" "$2"; miss=1; }
warn() { printf '  warn  %s -> %s\n' "$1" "$2"; }
brew=$(command -v brew >/dev/null && echo "brew install" || echo "install")
for c in ffmpeg pandoc uv python3; do command -v $c >/dev/null && ok $c || bad $c "$brew $c"; done
command -v whisper-cli >/dev/null && ok whisper-cli || bad whisper-cli "$brew whisper-cpp"
M=${MODEL:-$HOME/.cache/whisper.cpp/ggml-large-v3.bin}
[ -s "$M" ] && ok "model $(basename "$M")" || bad "whisper model" "mkdir -p ~/.cache/whisper.cpp && curl -L -o $M https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3.bin"
V=${VAD_MODEL:-$HOME/.cache/whisper.cpp/ggml-silero-v5.1.2.bin}
[ -s "$V" ] && ok "VAD $(basename "$V")" || bad "VAD model" "curl -L -o $V https://huggingface.co/ggml-org/whisper-vad/resolve/main/ggml-silero-v5.1.2.bin"
python3 "$(dirname "$0")/export.py" --help >/dev/null 2>&1 && ok export.py || bad export.py "check python3"
have_chrome() { [ -n "$CHROME" ] || [ -d "/Applications/Google Chrome.app" ] || [ -d /Applications/Chromium.app ] \
  || compgen -G "$HOME/Library/Caches/ms-playwright/chromium_headless_shell-*" >/dev/null || command -v chromium >/dev/null; }
have_chrome && ok "chrome (PDF export)" || warn "chrome (PDF export)" "install Google Chrome, or: npx playwright install chromium-headless-shell"
if [ "$1" = "--diarize" ]; then
  { [ -n "$HF_TOKEN" ] || [ -s "${HF_HOME:-$HOME/.cache/huggingface}/token" ]; } && ok "Hugging Face token" \
    || bad "Hugging Face token" "uvx --from huggingface_hub hf auth login  (then accept terms at https://huggingface.co/pyannote/speaker-diarization-3.1)"
fi
exit $miss
