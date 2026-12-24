# Reviewers

1. Pick 2 to 4 angles that fit this change, such as security, edge cases, UX, simplicity, or data loss.
2. Start one read-only agent for each angle. Give it the user's request, the diff, and one clear question. Example: "What happens if the user sends this request twice?"
3. Each finding needs the file and line, the input that breaks it, and the wrong result. Leave out style.
4. "No findings" is a good answer. Say this in the brief.
5. Join findings with the same cause. Run or read the code to prove each one. Drop what you cannot prove.
6. Fix what is proven when the user asked for fixes. Then check only the changed parts again.

Report the proven findings, worst first, and the number you dropped.
