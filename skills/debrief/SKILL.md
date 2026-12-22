---
name: debrief
description: Turns a meeting's raw inputs (video or voice recording, notes, photos, Excalidraw boards, existing transcripts) into a speaker-separated transcript and an essay-style article (บทความสรุปประชุม) with pictures and diagrams that ends with open questions and action items, as PDF. On request it also writes a bullet topic summary and ISO/IEC 29110 meeting minutes (รายงานการประชุม) as PDF and .docx. Thai-first, works in English. Use when the user says "debrief", "สรุปประชุม", "ทำรายงานการประชุม", "ถอดเสียงประชุม", "meeting minutes from this recording", or hands over a meeting recording or notes to write up.
argument-hint: "[path to recording, notes or folder]"
---

# debrief

Make these files for a meeting, each named `<DDMMYYYYNN>_<topic>_<type>`. By default: `transcript` and `article`. Add `summary` and `minutes` when the user asks or `outputs` in `.debrief/debrief.md` lists them.

| type | Thai title | for | what |
|---|---|---|---|
| `transcript` (.md/.srt/.json) | ถอดเสียงประชุม | team | verbatim, by speaker, `[HH:MM:SS]` time of day |
| `article` (.md + .pdf) | บทความสรุปประชุม | team | essay by topic, pictures and diagrams, `[HH:MM]` refs, writer's view boxes, open questions, action items last |
| `summary` (.md, PDF on request) | สรุปการประชุม | team only | narrative by topic, reasons, `[HH:MM]` refs, screenshots, diagrams |
| `minutes` (.md + .pdf + .docx) | รายงานการประชุม | attendees | ISO/IEC 29110 Meeting Record: agreements A, actions T, open issues O |

## Rules that always apply
- **Project rules win.** Read the project's CLAUDE.md and `.debrief/debrief.md` first, and follow them over this skill's defaults.
- **Exactly one stop for the user:** the checkpoint after the transcript (`references/checkpoint.md`). Infer everything else, or read it from `.debrief/`. With no audio, the checkpoint still runs.
- **Never invent content.** No summarising inside the transcript. An item that isn't agreed goes to open issues, never to agreements.
- **Long jobs** (ASR, diarization) run as background Bash commands. Never use a `!` command for them. Keep `_work/state.json` current so a re-run resumes (`references/pipeline.md`).
- **Copy inputs into `record/`. Never move or delete the originals.**
- **Personal data stays local.** Never upload recordings or transcripts to an external service. Mask ID and account numbers in transcripts.
- **Don't edit signed minutes.** If minutes were already signed or confirmed by the customer, put corrections in a note for the next meeting.

## Steps
1. **Config.** If `.debrief/debrief.md` is missing in the project root, set it up (`references/config.md`). Read `.debrief/people.md` and `.debrief/glossary.md`.
2. **Tools.** Run `bash ${CLAUDE_SKILL_DIR}/scripts/doctor.sh` (add `--diarize` when there are no captions). Fix what's missing, or tell the user the exact install command.
3. **Resume or start.** If `$ARGUMENTS` is a meeting folder with `_work/state.json`, continue from that state. Otherwise:
   - take `$ARGUMENTS` as the input file or folder
   - with no argument, take the newest item in `inbox_dir` and confirm it with the user
   - create the meeting folder (`references/pipeline.md` §intake).
4. **Pipeline.** Follow `references/pipeline.md`: intake → asr → speakers → segments → correct (parallel subagents, `references/corrector.md`) → assemble → **checkpoint** → write → verify (`references/verifier.md`) → export.
5. **Write** each output per `references/writing.md`, using templates from `.debrief/templates/` or `${CLAUDE_SKILL_DIR}/assets/templates/<th|en>/`.
6. **Export.** `python3 ${CLAUDE_SKILL_DIR}/scripts/export.py <article.md> --pdf --font "<font>" --size <n>`; minutes also take `--docx`. Look at every page.
7. **Hand back.** List the files with links, the verifier rounds and findings, any open questions, and what the user should check before sending anything. Do not send anything yourself.

## Scripts (`${CLAUDE_SKILL_DIR}/scripts/`)
| script | does |
|---|---|
| `doctor.sh [--diarize]` | checks ffmpeg, whisper-cli, models, pandoc, uv, Chrome, HF token |
| `asr_all.sh W [chunk_s]` | splits `W/audio/main.wav`, runs whisper.cpp per chunk (resumable, watchdog) |
| `cues.py W captions.srt` | meeting captions → `W/cues.json` speaker cues |
| `diarize.py W` (`uv run`) | pyannote diarization → `W/cues.json` |
| `build_segments.py W` | ASR + cues → `segments.json`, `chunks/chunk_NN.json` |
| `validate.py W NN` | checks one corrected chunk |
| `assemble.py W PREFIX` | → `PREFIX_transcript.{md,srt,json}` |
| `keyframes.py DIR step thresh` (`uv run`) | picks distinct screen-share frames |
| `excalidraw.py FILE` | board text → markdown |
| `export.py FILE.md` | → PDF (Chrome) and .docx (pandoc, font patched) |
