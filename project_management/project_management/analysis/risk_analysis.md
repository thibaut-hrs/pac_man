# Risk analysis and possible mitigation

[Back to Project Management home](../README.md)

Review these risks regularly and adjust likelihood, impact, status and mitigation actions as the project progresses.

| Risk | Impact | Mitigation / next action | Owner |
|---|---|---|---|
| Assigned maze package interface is unclear or changes | High | Inspect it early; keep integration in an adapter; test with the package reinstalled as in peer review. | Illia |
| Chosen graphics library does not meet the MLX-equivalence rule | High | Verify allowed functions before building major features; record the decision and evidence. | Thibaut |
| The logic for movement within the labyrinth and the logic for rendering entities are interconnected, which limits flexibility when it comes to making modifications or adjusting animations. | Medium | Separate the two types of logic into two methods, `update()` and `draw()`, for each entity present in the maze, and ensure they are independent of one another. | Both |
| The architecture is not modular enough, which makes creating different levels difficult. | High | Create a class that will handle the entire level creation process (maze generation, gameplay elements, loading of entities, etc.), rather than managing levels within a single function. | Thibaut |
| Scope is large for the available time | High | Confirm the deadline, prioritize mandatory features, and review progress regularly. | Both |
| Integration happens too late | High | Integrate small working pieces throughout the project; run an end-to-end game early. | Both |
| Invalid files or unexpected input crash the game | High | Test missing/invalid config and highscore files; use clear user-facing errors and safe defaults. | Both |
| Packaging works only on one teammate's machine | Medium | Build and test on a clean environment before submission; keep packaging instructions current. | Illia |
| Work or knowledge becomes concentrated with one teammate | Medium | Pair-review critical areas and rotate explanations; ensure both can describe the architecture. | Both |
