# Best of N

1. Write the score script before any attempt. It gives a pass or fail for "correct", then a number for "better".
2. Run it on the current code. Save that number as the baseline.
3. Start 3 agents. Use more only when all 3 fail or the scores are still far apart.
4. Give each agent the same brief, the same start commit, and its own worktree. Ask each for a different approach. No agent may edit the score script.
5. Run the script yourself on every result, one at a time, on the same machine. Timing runs at the same time give wrong numbers.
6. Drop every result that is not correct. Keep the best of the rest. If none beats the baseline, keep the old code.
7. Look at the losers for one good idea to add. Run the script again after you add it.

Report a table: attempt, approach, correct, score. Include the baseline and the failed attempts.
