# Pipeline

`S` = `${CLAUDE_SKILL_DIR}/scripts` (the folder that holds this skill's scripts). `M` = the meeting folder, `W` = `M/_work`, `P` = `M/<code>_<topic>`.

Never run ASR, diarization or other long jobs through a `!` command. Run them as background Bash commands (`run_in_background`) and wait for completion; ASR of a 2-hour meeting takes about 30–60 min on Apple Silicon.

## Stages and `_work/state.json`

```json
{"stage": "asr", "inputs": ["record/x.mp4"], "has_audio": true, "speaker_source": "captions",
 "asr_chunks": {"main_00": "done", "main_01": "running"},
 "correct_chunks": {"00": "ok", "01": "fail"},
 "checkpoint": {"done": false, "answers": {}},
 "outputs": {"transcript": false, "article": false, "summary": false, "minutes": false, "pdf": false, "docx": false}}
```

Stages run in this order: `intake`, `asr`, `speakers`, `segments`, `correct`, `assemble`, `checkpoint`, `write`, `verify`, `export`, `done`. `write` makes each file in `outputs` (default: article).

Update `state.json` after every step. On re-run, read it and continue from the first stage that is not done. Re-check the files a "running" stage produced; a chunk whose `.json` is empty or missing is not done.

## 1. intake

- **Meeting code:** `DDMMYYYYNN`. Take the date from the recording file name, file metadata or notes. `NN` = next free sequence for that date in `output_dir`.
- **Topic:** propose it from the content after the transcript, confirm it at the checkpoint, then rename. Until then use a working title from the file name.
- **Folders:** `mkdir -p M/{record,attachment,diagrams,_work}`. Copy inputs into `record/` (copy, never move).
- **`W/config.json`:**
  `{"start": <recording start, seconds since local midnight>, "asr_chunk_s": 1800, "corrector_chunk_s": 600, "speakers": {}}`.
  - Take the start time from the file name (Meet: `... 2026_11_10 16_01 GMT+07_00 - Recording.mp4`), else from `ffprobe` creation_time, else ask at the checkpoint and use 0 until then.
- **Excalidraw:** `python3 $S/excalidraw.py file.excalidraw > W/excalidraw_notes.md`.
- **Read** every note and image now. They are context for correction and summary.

## 2. asr (skip if no audio, or if a transcript was supplied)

```bash
mkdir -p W/audio
ffmpeg -nostdin -v error -i record/<file> -vn -ac 1 -ar 16000 -c:a pcm_s16le W/audio/main.wav
LANG_CODE=<whisper_lang> $S/asr_all.sh W 1800        # background; resumable
```

If the user supplied a transcript (`.vtt`, `.srt`, `.txt`, `.docx`), convert it to segments and skip to `correct`, or straight to `checkpoint` if it is already clean.

## 3. speakers

1. **Captions first.** A Meet recording has a subtitle track: `ffmpeg -i record/x.mp4 -map 0:s:0 W/captions.srt`. If the track exists:
   - run `python3 $S/cues.py W W/captions.srt`
   - set `"speaker_source": "captions"`
   - Zoom and Teams `.vtt` work after converting to srt with ffmpeg.
2. **No captions:** `uv run $S/diarize.py W` (background). It needs `bash $S/doctor.sh --diarize` to pass. Set `"speaker_source": "pyannote"`. If config has a head count, set `"num_speakers"`.
3. **Neither available:** no cues. Correctors infer speakers from content and mark `P?`.

## 4. segments

`python3 $S/build_segments.py W` writes `W/segments.json` and `W/chunks/chunk_NN.json`.

## 5. correct

One subagent per chunk, at most `max_parallel_correctors` at a time. Brief each one with `references/corrector.md`, the chunk number, and paths to:
- `.debrief/people.md`
- `.debrief/glossary.md`
- `W/excalidraw_notes.md`
- any agenda or notes.

Each subagent writes `W/corrected/chunk_NN.json` and `.notes.md`, then must pass `python3 $S/validate.py W NN`. A chunk that fails is re-run alone. Afterwards, read every `.notes.md`. They feed the checkpoint.

## 6. assemble

1. Write `W/speakers.json` (`{"P1": {"label": "<called in meetings>", "name": "<caption account, side>"}}`, shown as "label (name)"; unknown → `{"label": "ผู้พูด 1"}`) from the best current mapping.
2. Fill `W/transcript_header.md` from the template.
3. Run `python3 $S/assemble.py W P`.

## 7. checkpoint

See `references/checkpoint.md`. After the answers:
- update `speakers.json`, `.debrief/people.md` and `.debrief/glossary.md`
- apply word fixes to `W/corrected/*.json`
- re-run `assemble`
- rename the folder and files to the confirmed topic.

## 8. write

Write each file in `outputs` per `references/writing.md`.

## 9. verify

Article: run `references/verifier.md` until `VERDICT: PASS`. Summary and minutes: the checks at the end of `references/writing.md`.

## 10. export

```bash
python3 $S/export.py P_article.md --pdf --font "<font>" --size <font_size>
python3 $S/export.py P_minutes.md --pdf --docx --font "<font>" --size <font_size>
python3 $S/export.py P_summary.md --pdf ...        # only when the user asks
```

Look at every page of each PDF: font, tables, headings kept with their content, and the PDF checks in `references/writing.md`.

## Screenshots (video with screen share)

```bash
mkdir -p W/frames && ffmpeg -nostdin -v error -i record/x.mp4 -vf fps=1/5 -q:v 3 W/frames/%04d.jpg
uv run $S/keyframes.py W/frames 5 8 > W/frames/keep.tsv
```

1. Look at the kept frames.
2. Pick the ones a reader needs, such as boards, slides or screens that were discussed.
3. Save them as `attachment/NN <short description> HH.MM.png`, using the wall-clock time.

## No audio

- Skip `asr` through `assemble`.
- Build the summary and minutes from notes, images and excalidraw text.
- Cite `[โน้ต]` or `[ภาพที่ n]` instead of `[HH:MM]`.
- The summary header row "เอกสารประกอบ" says "สรุปจากโน้ตและภาพ ไม่มีบันทึกเสียง".
- The checkpoint still runs and asks what the notes can't answer: attendees, and which items were actually agreed.
