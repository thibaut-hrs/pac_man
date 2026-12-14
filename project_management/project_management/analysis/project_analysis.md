# Project analysis and associated choices

[Back to Project Management home](../README.md)

This document summarizes the main technical constraints identified at the start of the project, the alternatives evaluated by the team, and the architectural decisions made during development.

## 1. Graphical Library & MLX-Equivalence Constraint

* **Context & Constraint:** The project requires a graphical library whose operations strictly match functions available in MiniLibX (MLX).
* **Alternatives Considered:** Using MiniLibX directly (already used extensively in *A-Maze-ing*) versus using **Pygame** while restricting calls to MLX-equivalent operations.
* **Decision & Rationale:** We chose **Pygame** because it offered a cleaner cross-platform Python workflow and a more interesting technical challenge, while remaining strictly compliant with the subject rules. To avoid relying on high-level Pygame helpers that have no MLX equivalent, we built our own low-level rendering primitives (`draw_pixel`, `draw_line`, `draw_circle`, `draw_rectangle`, `scale_image`) and custom bitmap text renderer (`draw_text`).

## 2. Software Architecture & Modularity

* **Context & Constraint:** Managing multiple levels, entity movements, rendering, and UI states without creating a monolithic script.
* **Alternatives Considered:** Procedural game loop handling level setup and drawing inline versus an object-oriented, state-driven architecture.
* **Decision & Rationale:** We structured the codebase around a main loop (`main_visual()`), delegating responsibilities to dedicated classes:
  * **Entities (`Player`, `Ghost` subclasses,):** Separated simulation (`update()`) from rendering (`draw()`), making movement, collision, and visual updates independent.
  * **Level Management (`LevelManager`, `Level`):** Encapsulated maze generation, entity initialization, timers, and progression into dedicated classes so adding or configuring new levels requires no changes to the core loop.
  * **Animation (`Animation`):** Built a dedicated animation controller class to manage frame cycling across sprites cleanly, avoiding duplicated timer logic in every entity.

## 3. State Management & Pause Flow

* **Context & Constraint:** Supporting seamless transitions between menus, active gameplay, pause/cheat overlays, level transitions, and end screens.
* **Alternatives Considered:** Separate nested event loops for each screen versus a single unified loop driven by explicit screen states.
* **Decision & Rationale:** We used a single event/render loop governed by `States`. For the **Pause Menu**, instead of tearing down or duplicating game state, we simply freeze entity and timer updates while keeping the current frame rendered underneath and drawing the pause overlay on top.

## 4. Ghost Pathfinding & Targeting Behavior

* **Context & Constraint:** Ghosts need autonomous navigation through non-perfect mazes with distinct, recognizable behaviors.
* **Alternatives Considered:** Purely random movement, simple greedy distance checks, or classic arcade Pac-Man targeting combined with shortest-path search.
* **Decision & Rationale:** We implemented **Breadth-First Search (BFS)** pathfinding (preventing immediate 180-degree reversals) paired with classic arcade Pac-Man target personalities: direct chase (Red), 4-tile ambush ahead of Pac-Man (Pink), vector-doubled flanking based on Red's position (Blue), and proximity-based scatter/chase (Orange). This keeps movement deterministic, fair, and faithful to the original game.

## 5. Collectibles & Extensible Object Hierarchy

* **Context & Constraint:** Supporting multiple bonus fruits with distinct effects (extra points, extra time, permanent speed boost, HP recovery, ghost freeze, temporary speed boost) without duplicating spawn and collision logic.
* **Alternatives Considered:** Hardcoding each collectible type in the level loop versus an inheritance hierarchy.
* **Decision & Rationale:** We created a shared base collectible class handling spawning, timers, collision detection, and rendering, with dedicated subclasses for each fruit. Even when individual fruits share standard spawning behavior, having separate classes makes it straightforward to customize or extend any single collectible's mechanics independently.

[Back to Project Management home](../README.md)