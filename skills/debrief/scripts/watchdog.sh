#!/usr/bin/env bash
# usage: watchdog.sh LOG PID
# Logs CPU% / RSS / free-mem% of PID every 10 s. Over cap -> SIGSTOP 15 s, then SIGCONT.
# Caps: LIM_CPU (default 80% of cores), LIM_MB (default 12800), MIN_FREE (default 20, macOS only).
# ponytail: soft cap only; macOS has no hard per-process caps for a normal user.
LOG=$1 PID=$2
CORES=$(sysctl -n hw.ncpu 2>/dev/null || nproc)
LIM_CPU=${LIM_CPU:-$((CORES * 80))} LIM_MB=${LIM_MB:-12800} MIN_FREE=${MIN_FREE:-20}
while kill -0 "$PID" 2>/dev/null; do
  read -r cpu rss < <(ps -o pcpu=,rss= -p "$PID" | awk '{print int($1), int($2/1024)}')
  free=$(memory_pressure 2>/dev/null | awk -F': ' '/free percentage/ {gsub(/%/, "", $2); print int($2)}')
  echo "$(date +%T) cpu=${cpu}% rss=${rss}MB free=${free:-?}%" >> "$LOG"
  if [ "${cpu:-0}" -gt "$LIM_CPU" ] || [ "${rss:-0}" -gt "$LIM_MB" ] || [ "${free:-100}" -lt "$MIN_FREE" ]; then
    echo "$(date +%T) OVER CAP -> pause 15s" >> "$LOG"
    kill -STOP "$PID"; sleep 15; kill -CONT "$PID"
  fi
  sleep 10
done
