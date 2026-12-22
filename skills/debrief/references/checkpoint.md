# Checkpoint: the one stop

Run once, after the transcript is assembled and before the summary is written. The approach is adapted from Matt Pocock's grilling skill (MIT).

## Before asking
1. Collect from `corrected/*.notes.md`, `segments.json` flags, captions and `.debrief/people.md`:
   - who each P label is
   - unsure names and terms
   - glossary candidates
   - the proposed topic
   - attendees
   - start time (if unknown).
2. Look up every fact you can (workspace files, earlier meetings, people.md, glossary). Ask only what you can't settle.

## Tier 1: one question at a time
Ask about the items that would spread errors into every file:
- who each speaker is
- personal names
- the meeting topic (it becomes the folder and file names)
- money amounts and dates that come up in decisions
- the recording start time, if unknown.

Each question:
- states your recommended answer and the evidence (timestamps, caption names, what they said)
- can be answered with "ใช่" / "yes"
- is asked alone; wait for the answer before the next one.

Example: "P3 น่าจะเป็นพี่บี เพราะชื่อบัญชีใน caption ตรงกัน และเป็นคนเสนองบประมาณ [14:12] ใช่ไหม"

## Tier 2: one table
Unclear words, `[?]` guesses and glossary candidates go in one numbered table:

| # | time | heard | proposed | glossary? |
|---|---|---|---|---|

Ask: "รับทั้งหมด หรือบอกเลขข้อที่ต้องแก้" / "accept all, or give the numbers to change".

## After
- Save answers in `state.json` → `checkpoint.answers` so a re-run never asks again.
- Apply them (see pipeline step 7).
- Add new people and terms to `.debrief/people.md` and `.debrief/glossary.md`.
