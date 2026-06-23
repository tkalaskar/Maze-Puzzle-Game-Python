# Maze Puzzle Game

A Python-based puzzle game where you navigate through mazes, collect potions, and move crates to reach goals.

## Overview

This is a turn-based maze game featuring multiple levels with increasing difficulty. Your objective is to move crates to goal positions while managing your strength and movement abilities.

## Game Elements

- **Player (P)**: The character you control
- **Crates (0-9)**: Objects with different weights that must be pushed to goal positions
- **Goals (G)**: Destination tiles where crates must be placed
- **Filled Goals (X)**: Goals with crates successfully placed on them
- **Walls (W)**: Impassable obstacles
- **Floors ( )**: Walkable spaces
- **Potions**:
  - Strength Potion (S): Increases carrying capacity
  - Move Potion (M): Increases available moves
  - Fancy Potion (F): Combination effect

## How to Play

### Running the Game

```bash
python a2.py
```

### Controls

- **W**: Move up
- **S**: Move down
- **A**: Move left
- **D**: Move right
- **Q**: Quit game

### Game Mechanics

- You start with limited strength and movement points
- Push crates to goal positions to solve the puzzle
- Collect potions to gain more strength or movement
- Complete all levels to win

## Project Structure

```
├── a2.py              # Main game file with Tile and Entity classes
├── support.py         # Game constants and utility functions
├── levels/            # Game level definitions
│   ├── level1.txt     # First level
│   ├── level2.txt     # Second level
│   └── level3.txt     # Third level
└── gameplay/          # Test files showing example game plays
```

## File Descriptions

- **a2.py**: Contains core game classes including `Tile`, `Floor`, `Wall`, `Goal`, `Entity`, `Player`, and `Crate`
- **support.py**: Defines game constants, types, and helper functions like `display_game()`
- **levels/**: Text files containing maze layouts and initial entity positions

## Level Format

Each level file contains:
- First line: `<num_crates> <num_goals>`
- Maze layout using the following symbols:
  - `W`: Wall
  - ` ` (space): Floor
  - `P`: Player starting position
  - `G`: Goal position
  - `0-9`: Crate with weight value

## Example

```
1 12
WWWWWWWW
WP  W  W
W   W  G
W 1 WG W
W      W
W      W
WWWWWWWW
```

In this example:
- 1 crate and 1 goal
- Player starts at marked position
- Crate labeled "1" must be moved to the goal position

## Objective

Complete all three levels by moving all crates to their corresponding goal positions.
