# Writing the article, summary, and minutes

Read the project's CLAUDE.md and `.debrief/debrief.md` → `project_rules` first. They win over this file.

## Shared rules
- **Use the template:** `.debrief/templates/<name>.md` if it exists, else `assets/templates/<lang>/<name>.md`. Keep its section order. Remove `{...}` placeholders. Write "ไม่มี" / "None" for an empty section instead of deleting it.
- **Dates:** Thai output uses Buddhist-era (พ.ศ.) dates (10 พ.ย. 2569) and น. for times.
- **Never invent:** use only what is in the transcript, notes or images. Unsure → mark it and ask, or list it as an open question.
- **Plain words:** short sentences in the language the team uses, with English loanwords as spoken. No coined formal words.
- **Diagrams:**
  - `diagrams: auto` → if the `diagram-design` skill is available, use it for redrawn flows (HTML/SVG/PNG into `diagrams/`, embed the PNG). Otherwise use a Mermaid block.
  - Redraw a flow only when the meeting changed it.
  - Name files `<topic-slug>-<DDMM>.<ext>`.

## Article (`_article.md`, default output)
An essay version of the meeting for the team: a story a reader can follow, with pictures and diagrams, that ends on what to do next. It does not replace the summary or the minutes; make those too when the user or `outputs` asks.

- **Shape:** headline that states the main conclusion, a 1–2 sentence dek, one meta line, then 4–8 topic sections. Each `##` heading states the point ("Creditors count by amount, not by heads"), not a label ("Creditors").
- **End:** "คำถามที่ยังค้าง" / "Open questions", then "สิ่งที่ต้องทำต่อ" / "Action items" last, as a table of task, owner, due, and `[HH:MM]`. An owner or due date the meeting did not state is "ไม่ระบุ" / "not stated". Never infer one.
- **Length:** one column, up to 10 A4 pages. A 1-page version loses too much.
- **Pictures:** at least one screenshot, photo, or diagram where the meeting showed or changed something. Put each one under the paragraph it supports, with a caption and a time ref.
- **Facts:** every fact ends with a time ref. Name who said it ("ท่านว่า", "X อธิบายว่า"). One person speaking is not agreement in the room.
- **Writer's view:** only inside `<div class="view">` boxes. The body has no advice, no "the real lesson is", and no through-line that no speaker said.
- **Keep the uncertainty:** carry every `[?]` and `[ไม่ชัด]` into the prose ("บางช่วงฟังไม่ชัด"). Do not smooth it away.
- **Errors that appear when bullets become prose** (from a 25-finding first review):
  - a "เพราะ / จึง" / "because / so" link no speaker made
  - an opinion written as law or fact
  - a quote moved out of its context
  - a made-up example called real
  - draft rules (from a draft document or flowchart) written as current rules
  - a term that is only in a teammate's notes and not in the audio. `grep` the transcript for it; if it is not there, drop it.
- **Tone:** internal document, not a blog post. Plain words, short sentences.
- **Verify:** run the verifier loop (`references/verifier.md`) before export.
- **Export:** `export.py <article.md> --pdf`. Then check the PDF (see "PDF checks" below).

## PDF checks
- Count pages with `pdfinfo` and look at every page (`pdftoppm -r 40 -png`).
- No page more than about 30% blank at the bottom. A tall figure that does not fit jumps to the next page and leaves a gap: lower `figure img { max-height }` (66mm worked for a 6-page article) or move the figure.
- No table header, last row, or single list item alone on a page.

## Summary (`_summary.md`, internal)
- Topics follow the agenda if one was given (notes or invite), else the order discussed. Merge small detours into the topic they belong to.
- Each point ends with `[HH:MM]` (or `[โน้ต]` / `[ภาพที่ n]` with no audio).
- Quote short phrases that carry a decision or a reason.
- Put a screenshot next to the text it supports. Images used nowhere go under "ภาพเพิ่มเติม".
- "ประเด็นหลัก" = the 1–3 conclusions that change scope or plan.
- Attendees use the names called in the meeting. "บุคคลที่ถูกพูดถึง" lists people mentioned who were not present.

## Minutes (`_minutes.md`, sent to attendees): ISO/IEC 29110 Meeting Record
- **Title:** "รายงานการประชุม: <what the meeting was for>", not the topic of the folder.
- **Attendees:** formal first name, position, side, and who can approve requirements (from people.md).
- **Agreements (A):** only what was actually agreed in the meeting. Figures still waiting for confirmation go to "ประเด็นที่ยกขึ้น" + an open issue (O), never to A.
- **Action items (T):** owner + due date, or "—" if none was set. Status "เปิด".
- **Open issues (O):** questions with an owner who will answer.
- **Follow-up:** list the previous meeting's open T items and their status now. Also include any correction note left for this meeting.
- **Change Requests:** list only a change to something already agreed (signed scope, plan or contract). Otherwise write "ไม่มี".
- **Figures:** at the end under "เอกสารแนบ", as **ภาพที่ n** + caption + image. The header row "เอกสารแนบ" refers to them.
- **Number:** `MR-<YYYYMMDD>-<nn>`. Version and status follow `project_rules`.
  - Default: v0.1 "ร่าง" while internal.
  - Many projects send v1.0 with no "ร่าง".
- **When the user confirms:** they report that attendees accepted. Set the status to "ยืนยันแล้ว <date>". Do not add a confirmation section; the email or chat reply is the proof.
- **Closing an open issue later:** remove the O row and fold the answer into an agreement. Do not renumber the rest.
- **Once signed:** never edit a signed minutes file. Store the signed copy as `<code>_<topic>_minutes_signed.pdf`. Corrections go in a separate note that feeds the next meeting's "ติดตามจากครั้งก่อน".

## Checks before handing back
- Every A, T and O traces back to the transcript or notes.
- Names in the minutes match people.md formal names. Names in the summary match what people were called.
- No `{` placeholders are left.
- File names are `<code>_<topic>_<type>`, and the folder is `<code> <topic>`.
