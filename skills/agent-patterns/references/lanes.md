# Lanes

1. List the parts and the files each one edits. If two parts edit the same file or wait for each other, put them in one lane.
2. If only one lane is left, use one agent.
3. Write the interface between lanes first: types, API, column names, or file format. Commit it. No lane may change it alone.
4. Start one agent for each lane, each in its own worktree. Give it its files, the interface, and its check command.
5. When a lane needs to change the interface, it stops and reports. You decide, and you tell the other lanes.
6. Join the lanes one at a time. Run the tests after each one.
7. Run one check that crosses all lanes, such as one real request from the UI to the database.

For research or reading, a lane is a topic, not a file. Each agent writes its own output file.

Report what each lane did and the result of the last check.
