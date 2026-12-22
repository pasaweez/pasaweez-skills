# Project config: `.debrief/`

These files live at the root of the project repo, never in this plugin. On the first run in a project, if `.debrief/debrief.md` is missing, ask the user these questions, one at a time and each with a recommended answer: the output folder, the inbox folder, the language, the font, and whether it is fine to add the `.gitignore` lines. Then write the files below.

## `.debrief/debrief.md`

```markdown
# debrief settings
- output_dir: Meeting            # meeting folders are created here
- inbox_dir: Inbox               # where /pasaweez-skills:debrief with no path looks for the newest input
- language: th                   # th | en | auto (= language of the meeting)
- whisper_lang: th               # whisper -l code; auto to detect
- font: TH Sarabun New           # PDF and .docx export
- font_size: 16
- note_taker: <formal first name>
- internal_note: ใช้ภายในทีม       # note in the article meta line and at the top of the summary
- outputs: article                # any of: article, summary, minutes (comma separated)
- diagrams: auto                 # auto | diagram-design | mermaid
- asr_chunk_s: 1800
- corrector_chunk_s: 600
- max_parallel_correctors: 6
- project_rules: |
    <free text the writer must follow, e.g. "minutes sent to the customer start at v1.0, no ร่าง">
```

Missing keys use the defaults shown. Read `project_rules` and the project's CLAUDE.md, and obey both: they override this skill's defaults.

## `.debrief/people.md`

One table. It grows with every meeting; add new people after the checkpoint.

```markdown
| formal first name | called in meetings | meeting account / caption name | position | side | can approve requirements | notes |
|---|---|---|---|---|---|---|
| Somchai | พี่ชาย | Somchai J. | Project Manager | development team | | |
```

- **Minutes** use the `formal first name` of attendees.
- **Transcript and summary** use `called in meetings`.
- People who did not attend keep the name they were called by.

## `.debrief/glossary.md`

```markdown
| term | means | heard as (ASR errors) |
|---|---|---|
```

Correctors grep this file. It grows after each checkpoint. Keep it as a table; it can get large (50K+), which is fine.

## `.debrief/templates/` (optional)

Any of `article.md`, `minutes.md`, `summary.md` or `transcript_header.md` placed here replaces the bundled template.

## `.gitignore` lines (add once, with the user's OK)

```
*.wav
*.m4a
*.mp3
*.mp4
**/_work/asr/
**/_work/audio/
**/_work/frames/
```
