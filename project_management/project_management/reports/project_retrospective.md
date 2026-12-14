# Project retrospective

[Back to Project Management home](../README.md)

This document summarizes what worked well during the development of **Pac-Man**, the main challenges encountered, and how the final game evolved compared to our initial plan.

## What went well

* **Teamwork & communication:** We maintained smooth, consistent communication both on Slack and in person on campus. Working on separate Git branches and reviewing each other's code before merging into `main` allowed us to move quickly without blocking one another.
* **Core gameplay mechanics:** Implementing Pac-Man's grid movement, wall collisions, and controls worked cleanly early on, giving us a playable base to build upon.
* **Ghost pathfinding & behaviors:** Using Breadth-First Search (BFS) with distinct targeting rules for each ghost gave them believable, classic Pac-Man behaviors while staying modular and easy to tune.
* **Collectibles & progression:** Adding special collectible fruits (cherries, apples, watermelons, blueberries, grapes, and bananas) along with progressive unlocks across levels went smoothly and made the gameplay much more dynamic.

## What did not go as planned

* **MLX-equivalent rendering functions:** Checking every Pygame function to ensure it had a direct equivalent in MiniLibX—and implementing our own low-level replacements (`draw_pixel`, `draw_line`, `draw_circle`, `draw_rectangle`, bitmap text, and image scaling)—took significantly more research and optimization time than initially expected, especially to achieve smooth 60 FPS performance.
* **Visual & UI design:** Designing cohesive sprites, menus, HUD elements, and transition screens required more iteration and polish than we first estimated.
* **Ghost collision edge cases:** Fine-tuning collision detection between Pac-Man and ghosts—such as handling continuous movement between grid cells, frightened/edible states, respawning ghosts returning to their corners, and avoiding double-hit bugs—required several debugging passes before feeling fair and responsive.

## Main deviations from the initial plan

* **Adding the final-level fleeing Bat:** Beyond the standard collectibles, we decided to introduce a special Bat entity on the final level that uses BFS to actively flee from Pac-Man, creating a fun and challenging high-score climax.
* **Extra collectibles & gameplay variety:** We expanded the originally planned bonus items into six distinct collectibles with temporary buffs, permanent speed upgrades, life recovery, and ghost-freezing effects, accompanied by dedicated pop-up introduction screens.
* **Switching to a black background:** We changed the game's background to black to improve visual contrast against the colored maze walls, pacgums, sprites, and HUD elements, giving the game a cleaner, classic arcade look.
* **Migrating project management to Markdown:** After hitting Notion's free block limit near the end of the project, we exported and completed our project-management documentation directly inside the repository as Markdown files.

[Back to Project Management home](../README.md)
