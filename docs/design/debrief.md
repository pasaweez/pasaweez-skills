# `/pasaweez:debrief` design

Status: agreed on 2026-11-11 in a grilling session. Built from a working manual pipeline that ran on a real 2-hour Thai requirements meeting. That meeting's data stays private and is not in this repo.

## Goal

Turn meeting inputs into three files a PM can forward as is:

| File | Thai title | Audience | Content |
|---|---|---|---|
| `<code>_<topic>_transcript.md/.srt/.json` | ถอดเสียงประชุม | team | verbatim, by speaker, real-time `[HH:MM]` stamps |
| `<code>_<topic>_summary.md` | สรุปการประชุม | team (internal) | narrative by topic, reasoning, `[HH:MM]` refs, screenshots, diagrams |
| `<code>_<topic>_minutes.md` + `.pdf` + `.docx` | รายงานการประชุม | attendees | ISO/IEC 29110 Meeting Record: agreements A, actions T, open issues O |

Naming: "minutes" means the record of what was decided (Robert's Rules; ISO 29110 calls its Meeting Record "minutes"). รายงานการประชุม is the Royal Institute term for minutes. "MoM" is not used because it is not a dictionary term.

## Decisions

| # | Topic | Decision |
|---|---|---|
| 1–2 | Packaging | Plugin `pasaweez` (was `zx`, then `pasaweez-skills`). Skills live under `skills/`. This skill is `debrief`. |
| 3 | License | MIT, public repo `pasaweez/skills` (was `pasaweez/pasaweez-skills`). |
| 4 | ASR | whisper.cpp large-v3 + silero VAD, chunked (default 1800 s), with a RAM/CPU watchdog. If a transcript already exists, skip ASR. |
| 5 | Project config | `.debrief/` in the project repo: `debrief.md` (settings), `people.md` (formal first name, nickname, meeting account, position, side), `glossary.md`, `templates/` (overrides). Created on first run. Never stored in this plugin. |
| 6 | Meeting folder | `<out>/<DDMMYYYYNN> <topic>/` with `record/` (raw inputs), `attachment/` (screenshots), `diagrams/` and `_work/` (intermediates). `_work/` is committed except audio and raw ASR; the skill adds the `.gitignore` lines. |
| 7 | User checkpoint | One stop, after the transcript. Ask one question at a time, grilling style, each with a recommended answer, for high-impact items: speaker identity, names, meeting title, money. List unclear words and glossary candidates in one table, to be accepted in bulk or by item number. Everything else is inferred or read from `.debrief/`. Credit: Matt Pocock's grilling skill (MIT). |
| 8 | Language | Skill text in English. Templates in `assets/templates/th/` and `en/`. Output language comes from config; if unset, the meeting's language. Thai is a first-class target: พ.ศ. dates, honorifics, Thai fonts. |
| 9 | Export | Markdown is the source. Minutes are exported to PDF and .docx. Summary goes to PDF only when asked. Font is set in config (e.g. TH Sarabun New 16). Headings stay with their content on the page. |
| 10 | Diagrams | Screenshots are cut from video automatically, picked by frame change, then curated and named by Claude. Redrawn flows: `diagrams: auto` uses the `diagram-design` skill if installed, otherwise Mermaid. |
| 11 | Speakers | Meeting captions first (Meet, Zoom or Teams). If none, pyannote diarization. Then Claude maps labels to people from content and `people.md`. Confirmed at the checkpoint. |
| 12 | Setup | Python scripts declare dependencies inline (PEP 723) and run with `uv run`. A `doctor` script checks ffmpeg, whisper-cli, models, VAD and the Hugging Face token (`hf auth login`; never stored in a repo). Target: macOS on Apple Silicon. Linux is best effort (skips `taskpolicy`). |
| 13 | Transcript correction | Split into chunks (default 600 s). Parallel subagents correct each chunk using the corrector rules + glossary + people. A validator checks for no dropped segments and complete ids; too many `[ไม่ชัด]` only produces a warning. |
| 14 | Summary layout | Title, internal-use note, header table, attendees, people mentioned, key points, numbered topics (ordered by agenda if one was given, else by content), Next Actions, open questions, extra images. |
| 15 | Confirmation | No confirmation section in the document. The email or chat reply is the proof. On request, the skill sets สถานะ to "ยืนยันแล้ว <date>". |
| 16 | Invocation | `/pasaweez:debrief <path>` takes a file or folder and copies inputs into `record/`. With no path, it takes the newest item in the configured inbox and asks for confirmation. |
| 17 | Resume | `_work/state.json` records each stage, ASR chunks, correction chunks and checkpoint answers. Re-running resumes. |
| 18 | Evals | Public set in this repo: synthetic Thai meetings made with `say -v Kanya`, (1) audio only and (2) notes + images. Private set in the user's project repo, never pushed: a real meeting with the user's final files as the reference. |
| 19 | No audio | Skip the transcript. Pull text from `.excalidraw`, read images and notes, and cite `[โน้ต]` / `[ภาพที่ n]`. The summary header says it was built from notes and images. |
| 21 | Article output | Default output is an essay-style article (`_article.md` + PDF): headline, dek, meta line, topic sections whose headings state the point, pictures under the text they support, writer's views only in view boxes, then open questions, then action items last (task, owner, due, time ref; "ไม่ระบุ" when not stated). Summary and minutes are made on request (`outputs`). A verifier subagent loop checks the article before export. Built from a real 6-page article the user approved, which took 5 verifier rounds (25, 3, 2, 1, 0 findings). |
| 20 | Release | Push and tag `v0.1.0` only after the public evals pass, a run on the real meeting comes close to the reference, and a scan finds no project data. Push only on the user's order. |

## Minutes template rules (from the final reference document)

- Title: `รายงานการประชุม: <what the meeting was for>`.
- Header rows: ประเภทเอกสาร (Meeting Record ตาม ISO/IEC 29110), เลขที่ / version (`MR-<YYYYMMDD>-<nn>`), สถานะ, วัตถุประสงค์, วัน เวลา, สถานที่ / ช่องทาง, อ้างอิงรายงานการประชุมครั้งก่อน, ผู้จดรายงานการประชุม, เอกสารแนบ.
- Attendees use formal first names and positions. People who did not attend may keep the names they were called in the meeting.
- An open issue, once closed, is removed and folded into an agreement. Other numbers are not changed.
- Change Requests: write "ไม่มี" when there are none.
- Figures go at the end under เอกสารแนบ as **ภาพที่ n** + image.

## Conventions taken from the reference run

- Transcript header states the method (whisper large-v3 + AI correction, not human), `[?]` = guessed word, `[ไม่ชัด]` = inaudible, and how speakers were identified.
- `.srt` is timed from the start of the recording; `.md` uses real time of day (recording start from the file name or config).
- Screenshot names: `NN <short description> HH.MM.png`.
- Per-meeting `_work/config.json`: recording start, ASR and corrector chunk sizes, caption-name → speaker-label map.
- Summary title uses the meeting topic, the same as the folder name.

## Build order

1. Evals (public set).
2. Port scripts: asr, watchdog, build_segments, validate, assemble, keyframes, and add diarize, excalidraw, export, doctor.
3. `SKILL.md` + references (pipeline, corrector rules, checkpoint).
4. Templates in `assets/templates/{th,en}`.
5. Export script.
6. Run evals, then a private run on the real meeting.
7. Leak scan, then wait for the push order.
