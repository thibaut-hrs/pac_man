# Acceptance test plan

[Back to Project Management home](../README.md)

This plan lists the main areas to validate, the checks to perform and the expected results.

| Area | Check | Expected result |
|---|---|---|
| Launch/config | Run with no argument, extra arguments, missing file, malformed config, missing keys, invalid values, and `#` comments. | Clear message or safe defaults; no traceback. |
| Maze integration | Load the assigned package using its interface and `PERFECT=False`. | Package remains unchanged; maze loads or failure is handled cleanly. |
| Movement | Try four directions, wall collisions, and supported controls. | Player moves only through corridors and controls match the README. |
| Game rules | Eat pacgums/super-pacgums; collide with ghosts; lose a life and respawn. | Score, edible state, lives, and respawn follow the documented rules. |
| Progression | Complete a level, reach the time limit, pause/resume, and complete the final level. | Agreed time-limit behavior works; score/lives persist as specified; game ends correctly. |
| Highscores | Save valid names/scores; test invalid names, invalid score data, and a missing or malformed file. | Names are at most 15 characters and alphanumeric/spaces only; scores are non-negative integers; top 10 is displayed and persisted. |
| UI/cheat | Test main menu, instructions, highscores, game-over, victory, and each cheat feature. | Required screens work; cheats help peer reviewers test the game. |
| Quality/release | Run tests, flake8, required mypy command, and a clean package install/launch. | Checks pass or remaining issues are documented; package works on a clean setup. |
