# Writing the summary and minutes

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
