---
name: agent-patterns
description: Pick how many agents a task needs and how they work together. Use before you start 2 or more subagents, run several attempts and keep the best, ask several models for a design or idea and let them vote, or review one change from several angles.
when_to_use: The user says "use many agents", "try several versions", "best of N", "ask several models", "let them vote", "council", "team of reviewers", "agent pattern", or gives a large task with parts. Skip it for a small task or one lookup.
---

# Agent patterns

1. Pick the first row that fits. Start small.
2. Read the file in that row before you start, and only that file.
3. Tell the user the pattern and the number of agents, then start.

| Task | Pattern | Read |
|---|---|---|
| Small, or each step needs the last one | One agent | Nothing. Do it yourself. |
| Several attempts, and a script can score them | Best of N | [best-of-n.md](references/best-of-n.md) |
| A design or idea, and no script can score it | Council | [council.md](references/council.md) |
| A finished change with several kinds of risk, or the user asks for several reviewers | Reviewers | [reviewers.md](references/reviewers.md) |
| Parts that do not depend on each other | Lanes | [lanes.md](references/lanes.md) |
| Any other change that is large, risky, or hard to undo | Builder and verifier | [verifier.md](references/verifier.md) |

A big task can use several patterns in turn: council, then lanes, then reviewers. Read each file at its step.

## Rules for every pattern

- Follow the model, effort, and agent limits in `CLAUDE.md`. If it has none, run at most 10 agents at once, and use the cheapest model that can do each part.
- Each brief stands alone: the goal, the user's exact words, the scope, how to check, and what to report.
- Start agents with the `Agent` tool, unless the pattern file names another. Start parallel ones in one message. Use a workflow script only when the user asks for one.
- If an agent fails, go on without it and say so. In Lanes, run that lane again with a stronger model.
- Check each result yourself before you use it.
- Run another round only for a named problem that is still open. After 2 rounds, stop and report what is open.
