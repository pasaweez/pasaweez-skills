---
name: readme
description: Write or update the README of a project, with real pictures and a short clip of the app, and check every claim against the code.
when_to_use: The user asks to write, create, rewrite, improve, or update a README, to add a screenshot, clip, or GIF to it, or to check that it still matches the project after a change or release ("เขียน readme", "อัปเดต readme"). Skip it for a typo or a one-line fix, and for other docs such as architecture or API pages.
---

# README

A good README lets a stranger see what the project does, try it, and trust what it says. Follow the user's `CLAUDE.md` for language, style, and git.

## Pick the job

- No README, only a stub, or the user asks for a rewrite: **create**.
- A README that works but may be old: **update**.

## Create

1. Read the code, the package files, the CI, and the license. Run the project. Do not write from the old README or the spec, because both can be wrong.
2. Write down the facts: what it does, for whom, the live link, how to run it, and what does not work.
3. Write the parts below, in this order. Leave out a part when there is nothing true to put in it.
4. For a project with a screen, make the pictures and the clip. Open [references/showcase.md](references/showcase.md) when you reach this step, not before.
5. Do the claim check, then the writing check.

| Part | What goes in it |
|---|---|
| Title and one line | What the user can do with it. Not the tech stack. |
| Facts | Two or three short sentences: price, account, where the data goes |
| Link | `**[Open Name](url)**`, only if the link works today |
| Picture | The real app with sample content, as a light and dark pair. It links to the app. |
| What you can do | One bullet for each real feature: what the user does, then what happens |
| Clip | One main flow, 10 to 15 seconds, on a phone-size screen if the app works there |
| Questions a careful user asks | Only when the project needs it. A tool that takes secrets needs "Is it safe to paste a secret here?". |
| Known problems | The few that a normal user will meet, and a way around each. The rest belong in the issue tracker. |
| Run it | The fewest commands that work from a fresh clone, and what must be installed first |
| Files | A table of the paths a new reader needs, not every folder |
| License | The license, and the source and license of each photo, font, and word list |

Name a heading after the task when that is clearer, such as "Fill a `.env` file" instead of "What you can do".

A command-line tool, library, or plugin has no app picture. Put the install command and one short real example with its real output in that place.

## Update

1. Find the last change to the README: `git log -1 --format=%h -- README.md`. Read what changed in the project since then: `git log --stat <hash>..HEAD`.
2. Do the claim check on the whole README, not only on the parts that changed. A claim can be wrong from its first day.
3. Add only what changes whether or how a visitor uses the project. A README is not a list of every feature, bug, and document. Remove what is gone. A fixed bug leaves "Known problems".
4. Keep the words that are still right. Do not rewrite the page or change its order unless the user asks.
5. Look at each picture and the clip next to the running app. Make them again only when the look or the flow changed, with the project's own script if it has one. Then fix the alt text.
6. Do the writing check on the lines you changed.

If nothing is wrong or missing, say so and change nothing.

## Claim check

List every claim: features, numbers, sizes, names, limits, privacy, known problems, commands, paths, and links. For each one, find the proof.

- **Feature, number, or limit:** read the code that does it, or use the app. A label in the interface is not proof.
- **Known problem:** make it happen again. Write exactly when it happens. "Wrong on other sheets" is too wide if only the large sheets fail.
- **Privacy or safety:** read every place that sends or stores data. Say what stops it, and what is not covered.
- **Command:** run it in a fresh clone.
- **Path or link:** open it.

Each claim gets one result: **true**, **false**, or **not checked**. Fix or cut a false claim. If you could not check a claim that was already there, keep it and tell the user. "Not checked" is never "true".

Never add a claim you did not check. A bug you found only by reading code, or a license you know from memory, goes in your report and not in the README.

If the code is wrong and the README is right, do not hide it in the README. Tell the user.

## Writing check

- Write whole sentences that say who does what. "Inlay shrinks the sheet to fit" is clearer than "Margins stay even".
- Say what it does or give the number. Cut a sentence that could be in the README of another project.
- Use no "powerful", "seamless", "simple", or "blazing fast". Use no emoji headings.
- Use a badge only when a reader acts on it.
- The alt text says what the picture shows, and for a clip, each step.
- Write no private paths, names, keys, or customer data, in the text or in the pictures.
- Then run the writing checks that the user's `CLAUDE.md` names. If you cannot start one, read its file and apply its rules. If you cannot do that, report it as not run.

## Finish

Look at the page as GitHub shows it, on the branch, in light and dark. Then report:

- what you changed and why
- each false claim you found, with its proof
- what you did not check, and each writing check you did not run
- problems in the code that you found on the way
