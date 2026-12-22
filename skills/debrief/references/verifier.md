# Verifier loop (article)

The main session builds the article. A separate verifier subagent checks it against the sources. Repeat until a round has no findings. Five rounds took one real article from 25 findings to 0 (25, 3, 2, 1, 0).

## Each round
1. Start a **new** verifier subagent (a strong model; judgment work). Give it:
   - the article file and, for round 2 on, the previous round's review file
   - the transcript (`P_transcript.md`), `W/corrected/*.notes.md`, notes, and image notes
   - this brief.
2. It writes `W/article-review/review-rN.md` and replies with the count and the path.
3. Fix every finding, rebuild the PDF, and go to the next round.
4. Stop after 6 rounds even without a PASS. Hand back the open findings to the user instead of looping.

## Verifier brief
Check every sentence of the article against the sources. Report each problem with the article text, the source text and time, and a fix.
1. **Facts:** numbers, names, dates, and time refs match the transcript.
2. **Causality:** every "เพราะ / จึง / because / so" link was made by a speaker.
3. **Who said it:** each claim names the right speaker. One person speaking is not agreement.
4. **Uncertainty:** every `[?]` / `[ไม่ชัด]` near a used fact is still flagged.
5. **Opinion as fact:** a speaker's view is written as their view, not as law or fact.
6. **Writer's view:** advice or interpretation in the body moves to a view box or goes.
7. **Draft vs current:** facts from a draft document are marked as draft.
8. **Outside terms:** a term not in the audio or notes is a finding.
9. **Ending:** open questions, then action items last; owners and dates "ไม่ระบุ" when not stated.
10. **PDF:** blank areas over about 30% of a page, lone rows, lone items, broken words.

For round 2 on, first give the status (FIXED / NOT FIXED) of every earlier finding, then do a fresh full check. End with `VERDICT: PASS` only when nothing needs a change.
