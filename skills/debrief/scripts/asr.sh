#!/usr/bin/env bash
# usage: asr.sh MODEL WAV OUT_PREFIX [extra whisper-cli flags...]
# Writes OUT_PREFIX.json (with token probs), .srt, .log, .wd.log. LANG_CODE env (default th), THREADS (default 4).
set -euo pipefail
MODEL=$1 WAV=$2 OUT=$3; shift 3
HERE=$(cd "$(dirname "$0")" && pwd)
VAD=${VAD_MODEL:-$HOME/.cache/whisper.cpp/ggml-silero-v5.1.2.bin}
NICE=(); command -v taskpolicy >/dev/null && NICE=(taskpolicy -c utility)  # macOS: run as background QoS
trap 'kill $(jobs -p) 2>/dev/null || true' EXIT
${NICE[@]+"${NICE[@]}"} whisper-cli -m "$MODEL" -f "$WAV" -of "$OUT" -ojf -osrt \
  -l "${LANG_CODE:-th}" -t "${THREADS:-4}" -mc 0 --vad -vm "$VAD" "$@" > "$OUT.log" 2>&1 &
PID=$!
"$HERE/watchdog.sh" "$OUT.wd.log" "$PID" &
wait "$PID"
grep -E "total time" "$OUT.log" || true
