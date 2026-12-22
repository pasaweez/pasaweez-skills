# Corrector brief (one subagent per chunk)

Hand this to each correction subagent, with the chunk number NN and the paths listed in the pipeline.

## Input: `W/chunks/chunk_NN.json`
- `id`, `start`, `end`: seconds since local midnight. **Never change them.**
- `text_main`: whisper output.
- `cues`: speaker evidence `[[seconds from segment start, "P1"], ...]` from captions or diarization. `[]` = none.
- `p`: mean ASR confidence. `flags`: `dup_prev` (repeat of the previous segment, often hallucination), `loop` (repeating phrase), `lowconf`.

## Task
1. Rewrite each segment as what was **actually said**, clean verbatim:
   - Fix words ASR misheard, using context: terms, names, item numbers, amounts. Check names against `.debrief/people.md` and terms against `.debrief/glossary.md`.
   - Write English loanwords in English (scope, Phase, flow, module).
   - Keep sentence-final particles (Thai ครับ/ค่ะ/นะ). Drop stutters and accidental repeats. Drop hallucinations such as long loops and "ขอบคุณที่รับชม" / "Thanks for watching".
   - **Never summarise, rephrase or add content.**
   - Unsure of a word: write the likeliest word + `[?]`.
   - Can't hear it: write `[ไม่ชัด]` (Thai) or `[inaudible]`. There is no quota; do not guess to reduce the count.
   - A segment that is pure hallucination becomes `{"id": n, "drop": true}`.
   - Mask personal ID and account numbers: `[เลขบัตร]` / `[เลขบัญชี]` (`[ID no.]` / `[account no.]`).
2. Speakers, in order of evidence:
   1. `cues`
   2. Thai particles (ครับ = male, ค่ะ/คะ = female) and the positions in `people.md`
   3. question/answer flow and people addressing each other by name.

   If still unsure, use `P?`. If one segment has several speakers, split it into `turns` in spoken order.

## Output: `W/corrected/chunk_NN.json`. Every id, in the original order.
```json
[{"id": 12, "spk": "P1", "text": "..."},
 {"id": 13, "turns": [{"spk": "P1", "text": "..."}, {"spk": "P2", "text": "..."}]},
 {"id": 14, "drop": true}]
```
`note` (optional) on any item where you changed a lot, or where the speaker contradicts the cues.

Also write `W/corrected/chunk_NN.notes.md` (3–8 lines):
- evidence for who each P is, with HH:MM:SS
- names and terms you are unsure of
- new terms for the glossary
- topics discussed in this chunk
- the unclear ratio.

Write JSON with Python (`json.dump(..., ensure_ascii=False)`). Then run `python3 <S>/validate.py W NN`; it must print OK. On FAIL, fix and re-run.
