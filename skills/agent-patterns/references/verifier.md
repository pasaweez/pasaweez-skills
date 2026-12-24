# Builder and verifier

1. Build the change and run its tests yourself.
2. Start one new read-only agent. Do not use the one that built it.
3. Give it the user's exact request, the diff, and the command that runs the check. Do not give it your opinion of the result.
4. Ask it two things: does the change do everything in the request, and what breaks it? It must run the check, not only read.
5. Prove each problem it reports, then fix it. Use a new verifier after a large fix.

Skip the verifier when the change is small and a test already proves it.
