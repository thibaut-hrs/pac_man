# Blocking points and conflicts

[Back to Project Management home](../README.md)

This document records the main technical blocking points encountered during the development of **Pac-Man**, how they were resolved, and how the team handled potential conflicts.

## Technical blocking points

| Blocking point | Impact | Resolution |
|---|---|---|
| **MLX-equivalence rendering constraint** | Standard Pygame drawing helpers (`pygame.draw.*`, `pygame.font`, `pygame.transform.scale`) could not be used directly because they have no direct equivalent in MiniLibX. | Implemented custom pixel-level primitives in `visualization/primitives.py` (`draw_pixel`, Bresenham `draw_line`, `draw_circle`, `draw_rectangle`, NumPy nearest-neighbor `scale_image`) and a custom `5x7` bitmap text renderer in `visualization/bitmap_font.py`. |
| **Slow performance of initial MLX-equivalent functions** | Early versions of the custom pixel-drawing and image-scaling functions were too slow when rendering every frame at 60 FPS, causing noticeable lag and frame drops. | Optimized the rendering pipeline by locking surfaces (`surface.lock()`) during pixel loops, fast-pathing horizontal/vertical lines, vectorizing `scale_image()` with NumPy array slicing instead of nested Python loops, and pre-rendering static maze surfaces once per level. |
| **External `mazegenerator` integration & RNG side effects** | The assigned maze package had to be used unmodified with `perfect=False`, and calling it altered Python's global `random` state, affecting collectible spawns and ghost behavior. | Wrapped the external package inside an adapter (`get_data/get_maze.py`) that saves `random.getstate()` before generating the grid and restores it immediately afterward, while catching generator errors cleanly. |
| **Tight coupling between gameplay logic and rendering** | Early prototypes mixed movement, collision detection, and drawing logic, making animations and multi-level resets harder to maintain. | Separated simulation (`update()`) from rendering (`draw()`) across entities (`Player`, `Ghost`, `Bat`, collectibles) and centralized level initialization inside `LevelManager` and `Level`. |
| **Faulty configuration & highscore edge cases** | Missing files, `#`/`//` comments, invalid types, or corrupted score entries risked crashing the program. | Added comment-stripping pre-parsers, strict type/range validation with safe fallback defaults in `get_data/parsing_config.py`. |
| **Packaging & cross-platform distribution** | PyInstaller builds native binaries per OS (dist/ vs build/), meaning Windows .exe packages cannot be compiled directly from Linux. | Decided that when no CLI argument is provided, the program automatically falls back to config.json by default. |

## Team conflicts & collaboration

* **No major interpersonal or workflow conflicts occurred** during the project.
* **Branch & merge coordination:** Whenever both teammates worked close to shared modules (such as `visualization.py` or `LevelManager`), potential merge conflicts were avoided by splitting tasks onto separate feature branches, communicating updates on Slack or on campus, and reviewing changes together before merging into `main`.
* **Scope vs. deadline trade-offs:** When Notion reached its free block limit late in the project, the team quickly agreed to migrate and complete the project-management documentation directly in version-controlled Markdown files inside the repository so nothing was lost.

[Back to Project Management home](../README.md)