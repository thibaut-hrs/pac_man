*This project has been created as part of the 42 curriculum by thours, ikryvenk.*

# Description

In this project, we created a complete and playable **Pac-Man** arcade game in Python using object-oriented programming and a modular, reusable architecture. To comply with the graphical library constraint (using only operations that have direct equivalents in MiniLibX), we built our rendering pipeline on top of Pygame while implementing our own low-level pixel drawing primitives, bitmap text renderer, and image scaler.

In addition to classic Pac-Man mechanics—maze navigation, pacgums, super-pacgums, and four distinct ghost behaviors—the game features multi-level progression, special collectible fruits, a final-level fleeing Bat bonus, persistent top-10 highscores, fault-tolerant JSON configuration with comments, and an integrated *Cheat Mode* to facilitate peer review.

---

# Instructions

### Prerequisites
* Python 3.10 or later
* `uv` and `make`

### Makefile Commands
A `Makefile` is provided at the root of the repository to automate common development and evaluation tasks:

* **`make install`**: Install all required project dependencies and the assigned `mazegenerator` package.
* **`make run`**: Launch the game using the default `config.json` file.
* **`make debug`**: Run the application in debug mode using Python's built-in debugger (`pdb`).
* **`make lint`**: Check code style and static types using `flake8` and `mypy`.
* **`make clean`**: Remove temporary build artifacts and Python cache directories (`__pycache__`, `.mypy_cache`).

### Running Manually
You can also launch the program directly from the command line by passing a configuration file path:

```bash
python3 pac-man.py config.json
```

Or with a custom configuration file:

```bash
python3 pac-man.py <your_config_file.json>
```

If you don't passe any configuration file path, it will just take *config.json* by default.

### Controls

* **Move Pac-Man**: `Arrow Keys` or `W / A / S / D`
* **Navigate Menus**: `Up / Down`
* **Approve Choice**: `Enter`
* **Exit**: `Esc`
* **Pause / Resume**: `P`
* **Skip Level**: `N` (when level skip is enabled in Cheat Mode)

---

# Configuration

All core game rules and file paths are stored in a JSON configuration file (supporting `#` and `//` comments). If any key is missing or contains an invalid value, the parser logs a clear warning, falls back to safe defaults, and continues execution without crashing.

### Example `config.json`

```json
{
    "highscore_filename": "high_score.json",
    "levels_filename": "levels.json",
    "lives": 3,
    "points_per_pacgum": 10,
    "points_per_super_pacgum": 50,
    "points_per_ghost": 200,
    "seed": 42,
    "player_speed": 2.6,
    "ghost_speed": 1.23,
    "ghost_speed_increase_ratio": 0.03,
    "level_time_ratio": 0.70
}
```

### Main Configuration Keys

| Key | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `highscore_filename` | `str` | `"high_score.json"` | Path to the JSON file storing persistent player highscores (`[name, score, level]`). |
| `levels_filename` | `str` | `"levels.json"` | Path to the JSON file defining level layouts, collectible spawn rates, and colors. |
| `lives` | `int` | `3` | Starting number of lives in normal mode. |
| `points_per_pacgum` | `int` | `10` | Points awarded for eating a standard pacgum. |
| `points_per_super_pacgum` | `int` | `50` | Points awarded for eating a corner super-pacgum (power pellet). |
| `points_per_ghost` | `int` | `200` | Points awarded for eating a frightened ghost. |
| `seed` | `int` | `42` | Seed used to generate the first level's maze (subsequent levels use random seeds). |
| `player_speed` | `float` | `4.0` | Base movement speed of Pac-Man. |
| `ghost_speed` | `float` | `3.0` | Base movement speed of the ghosts. |
| `ghost_speed_increase_ratio` | `float` | `0.05` | Rate at which ghost movement speed scales over time during a level. |
| `level_time_ratio` | `float` | `1.67` | Multiplier applied to maze dimensions and level index to compute each level's time limit. |

### Level Configuration (`levels.json`)

Each entry in `levels.json` defines the dimensions, active bonus collectibles, spawn ratios, time multiplier, and RGB wall color for a specific level:

```json
[
    {
        "number": 1,
        "size": [15, 15],
        "cherries_enabled": true,
        "cherry_ratio": 0.7,
        "points_per_cherry": 100,
        "blueberries_enabled": true,
        "blueberry_ratio": 0.3,
        "level_time_ratio": 0.94,
        "watermelons_enabled": true,
        "watermelon_ratio": 0.5,
        "speed_increase_per_watermelon": 0.02,
        "maze_color": [255, 128, 0]
    }
]
```
**Here are the availible keys for this file. Some are mandatory, while others take on a default value if they are not provided :**
| Key | Type | Default | Description |
|---|---|---|---|
| `number` | `int` | Required | Level number. Must be positive and unique. |
| `size` | `tuple[int, int]` | Required | Maze dimensions `(width, height)`. Both dimensions must be positive. |
| `maze_color` | `tuple[int, int, int]` | `(0, 128, 0)` | Maze color in RGB format. Each channel must be between 0 and 255. |
| `time_limit` | `int \| None` | `None` | Time limit for completing the level, in seconds. |
| `pacgum_ratio` | `float` | `0.7` | Proportion of eligible cells containing pacgums. Must be between 0 and 1. |
| `player_speed` | `float \| None` | `None` | Player movement speed. |
| `ghost_speed` | `float \| None` | `None` | Initial ghost movement speed. |
| `ghost_speed_increase_ratio` | `float \| None` | `None` | Ghost speed increase ratio between levels. |
| `level_time_ratio` | `float \| None` | `None` | Ratio used to calculate the level time limit. |
| `cherries_enabled` | `bool` | `False` | Enable or disable cherries. |
| `cherry_ratio` | `float` | `0.1` | Proportion of eligible cells used for cherry spawning. Must be between 0 and 1. |
| `points_per_cherry` | `int` | `100` | Points awarded when collecting a cherry. |
| `apples_enabled` | `bool` | `False` | Enable or disable apples. |
| `apple_ratio` | `float` | `0.1` | Proportion of eligible cells used for apple spawning. Must be between 0 and 1. |
| `seconds_per_apple` | `int` | `15` | Additional time granted when collecting an apple. |
| `watermelons_enabled` | `bool` | `False` | Enable or disable watermelons. |
| `watermelon_ratio` | `float` | `0.1` | Proportion of eligible cells used for watermelon spawning. Must be between 0 and 1. |
| `speed_increase_per_watermelon` | `float` | `0.03` | Player speed increase granted when collecting a watermelon. |
| `blueberries_enabled` | `bool` | `False` | Enable or disable blueberries. |
| `blueberry_ratio` | `float` | `0.1` | Proportion of eligible cells used for blueberry spawning. Must be between 0 and 1. |
| `grapes_enabled` | `bool` | `False` | Enable or disable grapes. |
| `grape_ratio` | `float` | `0.1` | Proportion of eligible cells used for grape spawning. Must be between 0 and 1. |
| `bananas_enabled` | `bool` | `False` | Enable or disable bananas. |
| `banana_ratio` | `float` | `0.1` | Proportion of eligible cells used for banana spawning. Must be between 0 and 1. |
| `bat_enabled` | `bool` | `False` | Enable or disable the bat entity. |

If set to `None`, the values for `player_speed`, and `ghost_speed` are taken from the end of the previous level (or the main config file for the first level). `level_time_ratio` is calculated automatically, and `ghost_speed_increase_ratio` is taken from the main config file.

---

# Highscore

To keep score persistence clean and decoupled from gameplay logic:

1. **Loading at Startup**: `get_scores()` reads the configured `highscore_filename` once when the game launches. If the file is missing, unreadable, or malformed, the error is handled gracefully and an empty leaderboard is displayed without interrupting startup.
2. **In-Game Tracking**: During gameplay, `ScoreManager` tracks the active score and exposes dedicated methods (`collect_pacgum`, `collect_cherry`, `collect_ghost`, `add_points`) triggered on collision events.
3. **Saving at Game End**: Whether the player wins all levels or loses all lives, the end screen prompts for a player name (up to 10 alphanumeric/space characters). Once confirmed, `push_scores()` sorts the entries in descending order, keeps the top 10 records, and writes them back to disk in JSON format (resolving next to the executable when packaged).

---

# Maze Generation

Rather than writing our own maze generator, we integrate the assigned external `mazegenerator` package installed via `uv` and wrap it in `get_maze.py` (`init_maze()`).

* We pass `perfect=False` so the generated grid contains loops and interconnected corridors suitable for Pac-Man gameplay, using the configured `seed` on Level 1 and randomized seeds on subsequent levels.
* The generator returns a 2D matrix of integers where each cell encodes its walls as a 4-bit bitmask:

```python
def _has_N_wall(cell: int) -> bool:
    """Return True if the cell has a North wall (bit 0)."""
    return bool(cell & 1)


def _has_E_wall(cell: int) -> bool:
    """Return True if the cell has an East wall (bit 1)."""
    return bool(cell & 2)


def _has_S_wall(cell: int) -> bool:
    """Return True if the cell has a South wall (bit 2)."""
    return bool(cell & 4)


def _has_W_wall(cell: int) -> bool:
    """Return True if the cell has a West wall (bit 3)."""
    return bool(cell & 8)
```

---

# Implementation

### Ghost & Pathfinding
Four ghosts spawn in the four corners of the maze and navigate autonomously using **Breadth-First Search (BFS)** to compute shortest paths to their target cells while preventing instant 180-degree reversals:

* **Red Ghost**: Targets Pac-Man's current cell directly.
* **Pink Ghost**: Ambushes by targeting 4 cells ahead of Pac-Man's current movement direction.
* **Blue Ghost**: Takes the vector from the Red ghost to Pac-Man and doubles its distance to set a flank target on the opposite side of the player, frequently pinching Pac-Man between both ghosts.
* **Orange Ghost**: Chases Pac-Man directly when outside a 4-tile radius, and retreats toward a random maze corner when closer than 4 tiles.

When Pac-Man eats a corner **Super-Pacgum**, ghosts enter a frightened state for some seconds, flee from the player, blink before recovering, and can be eaten for bonus points (respawning in their corner afterward).

### Collectibles & Special Entities
Alongside standard pacgums and super-pacgums, levels progressively unlock six bonus fruits (introduced via dedicated pop-up screens when unlocked) plus a special final-level entity:

* **Cherry**: Awards bonus points when collected.
* **Apple**: Adds precious extra seconds to the level countdown timer.
* **Watermelon**: Permanently increases Pac-Man's movement speed for the rest of the run.
* **Blueberry**: Restores `0.5` HP (half a heart).
* **Grape**: Freezes all ghosts in place for 3 seconds.
* **Banana**: Grants a temporary burst of speed for 4 seconds.
* **The Bat (Final Level)**: Appears on the final level and actively uses BFS to flee from Pac-Man. Catching it awards `5000` points and immediately clears the level.

### Cheat Mode
Accessible from both the Main Menu and the Pause Menu, Cheat Mode allows reviewers to toggle:
* **Invincibility** (ghost collisions deal no damage)
* **Ghost Freeze** (halts ghost movement)
* **Extra Lives** (`+3` lives)
* **Increased Speed** (`+3` player speed)
* **Level Skip** (instant level completion)

---

# General Software Architecture

The codebase is organized into clear, decoupled modules separating configuration parsing, game simulation, and rendering:

### Core Flow & Module Responsibilities

1. **Entry & Parsing (`pac-man.py`, `get_data/`)**:
   Validates command-line arguments, parses `config.json` and `levels.json` into validated `BasicData` structures, and loads existing highscores via `get_scores()`.
2. **Main Loop & State Machine (`visualization/visualization.py`, `visualization/visual_data.py`)**:
   `main_visual()` initializes the window, `GameAssets`, `ScoreManager`, `LevelManager`, and `States`. At ~60 FPS, it computes `delta_time`, routes input through `visualization/handle_events.py`, updates the active state (`menu`, `game`, `pause`, `cheat`, `pause_cheat`, `next_level`, `new_collectible`, `win`, `lose`), and renders the corresponding screen.
3. **Simulation & Level Progression (`game/`)**:
   `LevelManager` builds each `Level` using `init_maze()`, places pacgums, collectibles, the player, and ghosts, and tracks unlocked fruits across levels. During `states.game`, `Level` updates timers, entity positions, BFS pathfinding, collectible pickups, and collision checks.
4. **MLX-Compatible Graphics Layer (`visualization/primitives.py`, `visualization/bitmap_font.py`)**:
   To ensure every graphical operation has an equivalent in MiniLibX, rendering relies on custom software primitives rather than high-level Pygame shape/font helpers:
   * **`draw_pixel(surface, x, y, color)`**: Sets a single RGB pixel via `surface.set_at((x, y), color)` (equivalent to `mlx_pixel_put`).
   * **`draw_line(surface, x0, y0, x1, y1, color, thickness)`**: Locks the surface and rasterizes horizontal, vertical, and arbitrary diagonal lines of any thickness using **Bresenham's line algorithm** built directly on `set_at`.
   * **`draw_circle(surface, center_x, center_y, radius, color)`**: Draws filled circles using the circle equation ($dx = \lfloor\sqrt{r^2 - dy^2}\rfloor$) with bounds clipping and surface locking.
   * **`draw_rectangle(screen, layout, ...)`**: Composes filled UI panels and borders out of `draw_line` calls.
   * **`scale_image(source, target_width, target_height)`**: Resizes 24-bit and 32-bit surfaces (preserving alpha channels or colorkeys) using **nearest-neighbor interpolation** over NumPy pixel buffer views (`get_buffer()`), avoiding `pygame.transform`.
   * **`draw_text(surface, text, x, y, color, scale, ...)`**: Renders multi-line strings character-by-character from a custom `5x7` binary bitmap dictionary (`GLYPHS`) using `draw_pixel`, removing any dependency on `pygame.font`.

---

# Project Management

We structured our development workflow using Notion to organize tasks, track milestones, and document project decisions across dedicated sections:
* **Home & Team Organization**: Role distribution between `thours` and `ikryvenk`, workflow conventions, and decision tracking.
* **Timeline & Progress Tracking**: Sprint milestones from maze integration and core movement to ghost AI, bonus collectibles, UI polish, and packaging.
* **Analysis & Associated Choices**: Architectural decisions (MLX-compatible primitives, BFS pathfinding, JSON comment parsing, PyInstaller bundling).
* **Risk Analysis & Acceptance Test Plan**: Edge-case verification for faulty configs, missing highscore files, level transitions, and cheat mode behavior.

* **Notion Workspace**: [Pac-Man Project Management Board](https://app.notion.com/p/414738d9f76980e3924ed7a5f691bd94?v=414738d9f76980e3924ed7a5f691bac5&source=copy_link) *(Note: Due to free-tier Notion block limits, detailed documentation was kept concise within the workspace.)*

---

# Resources

### References
* [MiniLibX Documentation (42 Docs)](https://harm-smits.github.io/42docs/libs/minilibx) — Reference for pixel-level rendering equivalents (`mlx_pixel_put`, image buffers).
* [Pygame Documentation](https://www.pygame.org/docs/) — Window management, event loop, surface buffers, and timing.
* [The Pac-Man Dossier (Jamey Pittman)](https://www.gamedeveloper.com/design/the-pac-man-dossier) — Reference for classic Blinky, Pinky, Inky, and Clyde targeting personalities.
* [Bresenham's Line Algorithm](https://en.wikipedia.org/wiki/Bresenham%27s_line_algorithm) — Rasterization algorithm used in `draw_line`.
* [PyInstaller Manual](https://pyinstaller.org/en/stable/) — Spec file configuration and standalone executable bundling.

### AI Usage
AI tools were used responsibly during development as an assistant for:
* Clarifying specific constraints of the project subject (such as MLX-equivalent rendering rules and packaging requirements).
* Discussing modular software architecture and state-machine organization.
* Debugging edge cases in pathfinding, collision timers, and packaging path resolution.
* Generating initial visual assets/sprites for the game.
* Proofreading, structuring, and correcting spelling/grammar in this `README.md`.