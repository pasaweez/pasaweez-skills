# `/pasaweez:readme` design

Added in 0.5.0. It turns the way we wrote the READMEs of [Inlay](https://github.com/pasaweez/inlay) and [Secretfill](https://github.com/pasaweez/secretfill) into a skill.

## Decisions

| Topic | Decision | Why |
|---|---|---|
| One skill for create and update | Yes | Both use the same claim check and writing check. |
| Order of the parts | One line, facts, link, picture, features, clip, known problems, run, files, license | Both READMEs have this shape. A part with nothing true to say is left out. |
| Claim check | Every claim gets "true", "false", or "not checked" | The first Inlay README said that the margin buttons were "wrong on sheets that are not 4×6". The cause and the limit were different. |
| New claims | Never add one that is not checked | In our first test the skill added up to 7 known problems that nobody had made happen. |
| Clip | A GIF, from a script that stays in the project | The user asked for a clip. A committed MP4 did not play on GitHub in our test. |
| Clock | The script stops the page's clock between pictures | A live recording can drop frames on a busy computer. |
| Style and language | From the user's `CLAUDE.md` | The skill stays the same for everyone. |

## Evidence for pictures and clips

We looked at 28 READMEs of visual web apps, picked by hand or by search. 5 of them use a clip. In a set of 10 of them, 8 have a picture and 8 link the app before the first heading. So the picture and the link have more support than the clip.

## Tests, 2026-12-25

Claude Code 2.1.354, Sonnet at medium effort, in fresh sessions. This is a small sample.

### Does it start?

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

### The script

`assets/record.mjs` made light and dark pictures and a GIF of the Secretfill page with two taps. On a small test page it dragged a slider and moved a CSS animation.

### Not tested

- A full "create" run, from no README to a finished page with a clip.
- The commands and the live link in the update runs. The test sessions could not install packages or open the network.
- The way to record video, WebGL, and apps that wait for a server.
- Other models.
