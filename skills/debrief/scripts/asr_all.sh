#!/usr/bin/env bash
# usage: asr_all.sh WORK_DIR [CHUNK_S]
# Splits WORK_DIR/audio/main.wav into CHUNK_S chunks (default 1800) and transcribes them one at a time
# into WORK_DIR/asr/main_NN.json. Resumable: a chunk whose .json exists is skipped.
# ponytail: fixed cut points may clip one word per chunk boundary.
set -euo pipefail
W=$1 CH=${2:-1800}
HERE=$(cd "$(dirname "$0")" && pwd)
MODEL=${MODEL:-$HOME/.cache/whisper.cpp/ggml-large-v3.bin}
mkdir -p "$W/asr" "$W/audio/chunks"
ls "$W/audio/chunks/main_"*.wav >/dev/null 2>&1 ||
  ffmpeg -nostdin -v error -i "$W/audio/main.wav" -f segment -segment_time "$CH" -c copy "$W/audio/chunks/main_%02d.wav"
for wav in "$W/audio/chunks/main_"*.wav; do
  name=$(basename "$wav" .wav)
  [ -s "$W/asr/$name.json" ] && { echo "skip $name"; continue; }
  echo "$(date +%T) start $name"
  "$HERE/asr.sh" "$MODEL" "$wav" "$W/asr/$name" -bs 1 -bo 2
done
echo "$(date +%T) all done"
