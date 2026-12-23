# SEGFAULT-GameMechanics--TESTING-
A simple puzzle-like game designed to run entirely on the console (Game mechanics in testing phase).

## SEGFAULT - Game Mechanics Engine (Testing Build)

A lightweight, data-driven 2D room grid engine built in modular Python with zero external dependencies. This repository serves as the architecture prototype testing spatial navigation, room matrix rendering, tile collision, interactable objects, and state-driven spatial lock validation.

## 🏗️ Project Architecture & Pipeline

The project uses a decoupled bottom-up dependency hierarchy. Data definitions are isolated from execution logic, keeping the engine lean and easy to maintain.

### Module Breakdown

| Module | Purpose |
| :--- | :--- |
| **`assets.py`** | **Pure Data Layer.** Contains static ANSI tile mappings (`TILES`), $14 \times 10$ numerical room matrices (`ROOM_MATRICES`), item definitions (`ITEMS`), and raw text constants (`HELP_TEXT`). Holds zero logic code. |
| **`GameEngine.py`** | **Terminal & Input Utilities.** Handles screen clearing, cursor toggling, and unbuffered cross-platform keypress detection (`msvcrt` / `termios`). |
| **`intro.py`** | **Title Screen.** Displays the `SEGFAULT` ASCII header with double-line wireframe drop shadows (plus a distorted/glitch variant) and handles the main menu input loop (`Start Game`, `Help & Controls`, `Notes`). |
| **`objects.py`** | **Entity Definitions.** Class blueprints for interactive entities (`Keycard`, `Terminal`, `StorageUnit`, `Door`). Tracks object IDs, item locations, inventory links, and state checks. |
| **`rooms.py`** | **Spatial Room Class.** Defines the `Room` object structure, handling directional exits (`N`, `S`, `E`, `W`), `doorCoords`, lock status flags (`is_Locked`), local interactables, and grid rendering with player position tracking (`Room.plr`). |
| **`world.py`** | **World Graph.** Assembles all spatial matrices and `Room` instances into a unified lookup dictionary (`WORLD`), wiring cardinal room links, locking criteria, and placed objects. |
| **`player.py`** | **State & Movement Tracker.** Manages player location, `roomCoords`, inventory, room inspection, and step-by-step `WASD` movement with collision and exit checks. |
| **`main.py`** | **Main Dispatch Loop.** Entry point tying together the title screen, unbuffered input loop, movement, inventory (`I`), room inspection (`L`), and quit (`Q`) controls. |

---

## 🎮 Engine Features

* **Grid-Walking Movement:** Step-by-step internal-room traversal using unbuffered single-keypress `WASD` controls, synced between `Player.roomCoords` and `Room.plr`.
* **Tile-Based Collision:** Blocks movement on walls (`1`) and interactable object tiles (`ST` / `5`, `TM` / `4`, and `??` / `6`), while keeping floor (`0`), grass (`7`), and water (`8`) walkable.
* **Matrix-Based Room Rendering:** Dynamic $14 \times 10$ spatial room grids rendered cleanly in standard terminal view using ANSI colors and Unicode blocks.
* **Graph-Based Room Transitions:** Seamless movement across paired doorway coordinates (`doorCoords`) via an isolated spatial lookup dictionary (`WORLD`).
* **Data-Driven Lock Validation:** Structural exit lock checking (`is_Locked`) blocking locked doors with feedback instead of crashing.
* **Granular Tile System:** Color-coded terminal display with distinct tile IDs for floors, walls, open doors, locked doors, terminals, storage units, grass, water, and anomaly/mystery blocks.
* **Stylized Title Screen:** Full terminal menu featuring a custom `SEGFAULT` logo with double-line wireframe drop shadows and a glitch/corrupted variant.

---

## 🕹️ Controls

* **`W` / `A` / `S` / `D`** — Move inside the room / transition through doorways
* **`L`** — Look / Inspect current room
* **`I`** — Open / Close Inventory
* **`Q`** — Quit to Title Screen

---

## Download

The **Executable** for Windows is in the **Assets** of Pre-Release Version **`v0.3.0-alpha.1`** in the Releases tab

For Linux, for now you'd just have to run main.py yourself, I will get an AppImage running as soon as possible.

---

## NOTE

Most of the README is written by Gemini (Turns out I absolutely suck at writing README files 😅😅). The code is all written by me though—might not be the best code out there, it is my first big project after a long break from coding. Hope you like it.
