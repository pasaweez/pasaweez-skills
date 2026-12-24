# `/pasaweez:agent-patterns` and `/pasaweez:prior-art` design

Added in 0.4.0. Both skills were first written for one person's private setup. This version has no private names or paths.

## Decisions

| Topic | Decision | Why |
|---|---|---|
| Plugin name | `pasaweez` (was `pasaweez-skills`) | The old command names were too long. The repo was later renamed from `pasaweez/pasaweez-skills` to `pasaweez/skills`. GitHub redirects the old links. |
| Personal settings | Model, effort, agent limits, and the knowledge base come from the user's `CLAUDE.md` | The skill stays the same for everyone. |
| Size of `agent-patterns` | `SKILL.md` picks a pattern. The steps are in `references/`, one file for each pattern. | Claude loads only the steps it needs. |
| Default check | One verifier. Several reviewers only for several kinds of risk, or when the user asks. | One checker costs less. |
| Not included | A long loop of many agents that uses every pattern | We found evidence for the parts, not for the whole loop. |
| `prior-art` starts with "do we need it?" | Yes | The cheapest feature is one you do not build. |

## Evidence for `agent-patterns`

We read the abstracts of the papers, not the full papers.

- [CooperBench](https://arxiv.org/abs/2601.13295): "agents achieve on average 30% lower success rates when working together compared to performing both tasks individually". So the skill starts small, and lanes agree on an interface first.
- [Towards a Science of Scaling Agent Systems](https://arxiv.org/abs/2512.08296): results go "from +80.8% on decomposable financial reasoning to -70.0% on sequential planning". So steps that need each other stay with one agent.
- [Google Codelab on orchestration patterns](https://codelabs.developers.google.com/agent-orchestration-patterns-antigravity): "Start with a single thread for simple tasks".
- [YK Sugi's talk on agent patterns](https://www.youtube.com/watch?v=IA6tr2Vq-3s): the source for most of the pattern names.

## Trigger tests, 2026-12-24

Each test was one fresh `claude -p` session on Opus at medium effort. This is a small sample.

| Prompt | Expected | Result |
|---|---|---|
| "Try several versions of slugify in slug.js..." | `agent-patterns` | Called in the first run. Not called in a second run in the same repo, where a memory plugin may have shown the first result. |
| "Try several versions of dedupe in index.js..." (new repo) | `agent-patterns` | Called. It did the small task alone and did not read `best-of-n.md`. |
| "Do a best of N on parseThaiDate in index.js..." (new repo) | `agent-patterns` | Called, and read `best-of-n.md` |
| "Get a team of reviewers to check pay.js..." | `agent-patterns` | Called in both runs, and read `reviewers.md` |
| "Design a database schema for a small habit tracker app." | `prior-art` | Called in both runs |
| "Fix the typo in README.md." | none | None called |

Limits of these tests:

- The first run of the slugify, pay.js, and habit tracker prompts, and the typo test, used the old plugin name. After them, one line in `SKILL.md` changed: "Read the file in that row before you start, and only that file."
- The test user's `CLAUDE.md` also tells Claude to run these skills. Without those lines, Claude may call them less often.
- Most runs had the `Agent` tool turned off to save cost, so they do not test real teams of agents.
- The council, lanes, and verifier steps were not tested in this version.
