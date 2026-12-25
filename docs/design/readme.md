# `/pasaweez:readme` design

Added in 0.5.0. It turns the way we wrote the READMEs of [Inlay](https://github.com/pasaweez/inlay) and [Secretfill](https://github.com/pasaweez/secretfill) into a skill.

## Decisions

| Topic | Decision | Why |
|---|---|---|
| One skill for create and update | Yes | Both use the same claim check and writing check. |
| Order of the parts | One line, facts, link, picture, features, clip, known problems, run, files, license | Both READMEs have this shape. The skill leaves out a part when the project has nothing true to put there. |
| Claim check | Every claim gets "true", "false", or "not checked" | The first Inlay README said that the margin buttons "are wrong on sheets that are not 4×6". It did not say what goes wrong, and the buttons also stick on 4×6 landscape. |
| New claims | Never add one that is not checked | In our first test the skill added up to 7 known problems that nobody had made happen. |
| Clip | A GIF, from a script that stays in the project | The user asked for a clip. A committed MP4 did not play on GitHub in our test. |
| Clock | The script stops the page's clock between pictures | A live recording can drop frames on a busy computer. |
| Style and language | From the user's `CLAUDE.md` | The skill stays the same for everyone. |

## Evidence for pictures and clips

We looked at 28 READMEs of visual web apps, picked by hand or by search. 5 of them use a clip. In a set of 10 of them, 8 have a picture and 8 link the app before the first heading. So the picture and the link have more support than the clip.

## Tests, 2026-12-25

Claude Code 2.1.354, Sonnet at medium effort, in new sessions. This is a small sample. The sessions did not load the user's own `CLAUDE.md` or other plugins.

### Does it start?

We stopped each of these sessions after 3 turns.

| Prompt | Expected | Result |
|---|---|---|
| "Write a new README for this project, with a clip of how to use it." | starts | 2 of 2 |
| "อัปเดต readme ให้ตรงกับ code ตอนนี้" | starts | 2 of 2 |
| "Fix the typo in README.md." | does not start | 0 of 2 started |

### Does it help?

The task was "Update the README so that it matches the project", on a copy of Inlay at `a34c7eb`.

| | Without the skill, 2 runs | First version, 2 runs | Final version, 2 runs |
|---|---|---|---|
| Found that the margin claim was wrong | 2 of 2 | 2 of 2 | 2 of 2 |
| Ran the button code on every paper to prove it | 0 of 2 reported it | 2 of 2 | 2 of 2 |
| Known problems in the new README (the old one had 3) | 8 and 6 | 7 and 10 | 3 and 3 |
| Added long sections for contributors | 2 of 2 | 0 of 2 | 0 of 2 |
| Cost for each run | $0.71 and $0.80 | $1.33 and $1.48 | $0.97 and $1.09 |

So Claude finds this wrong claim without the skill. The skill adds the proof and keeps the page short, and it costs more.

### Can it make a README from nothing?

One run, on a copy of Secretfill at `846f5af` without its README and pictures. It took 4 minutes and $0.70.

- It wrote the README, a light and dark pair, and an 11.7 second GIF of 1.1 MB. We opened all of them. The clip shows the sample, new values, and the copy.
- It filled in only `SCREEN`, `FLOW`, `prepare`, and `play` in the script, and moved the temporary files.
- It ran the build and the tests in a fresh clone.
- It reported that it could not open the live link and did not run a writing check.

In an earlier run the session had no permission to read `showcase.md`. It wrote the text and said that the pictures and the clip were missing.

### The script

`assets/record.mjs` made light and dark pictures and a GIF of the Secretfill page with two taps. On a small test page it dragged a slider and moved a CSS animation.

### Not tested

- The commands and the live link in the update runs. Those sessions could not install packages or open the network.
- The writing checks from a user's `CLAUDE.md`.
- The final wording of the writing check and the Playwright install step in the update runs. We changed both after those runs.
- The way to record video, WebGL, and apps that wait for a server.
- Other models.
