# Tetris (Python)

A small, local Tetris implementation written in Python using Pygame.

This repository provides a playable Tetris game with several tetromino types (normal, freeze, and bomb). It is intended for learning and experimentation.

## Features

- Standard Tetris gameplay (move, rotate, drop)
- Special tetromino types:
  - Freeze tetromino: pressing `Space` activates a slow-down effect
  - Bomb tetromino: clears surrounding blocks when locked
- Score tracking and next-piece preview

## Requirements

- Python 3.8+ (tested with 3.8/3.9/3.10)
- Pygame

## Install (recommended)

1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Upgrade pip and install dependencies:

```bash
python3 -m pip install --upgrade pip
pip install pygame
```

There is no `requirements.txt` in this repo; only `pygame` is required.

## Run

Run the game from the project root:

```bash
python3 main.py
```

The game window will open. Close the window or press the window close button to quit.

## Controls

- Left Arrow: move piece left
- Right Arrow: move piece right
- Up Arrow: rotate piece
- Down Arrow: soft drop (also gives +1 score per manual down)
- Space: activate freeze effect (only when the current piece is a Freeze Tetromino)
- Enter: restart the game when `Game Over` is shown

Notes:

- `Space` has an effect only for freeze tetromino pieces; for normal pieces it has no effect.
- The game automatically advances pieces downward every 200 ms by default (this may change during freeze effects).

## Scoring

- Soft drop (manual down): +1 per press
- Clear 1 line: +100
- Clear 2 lines: +300
- Clear 3 lines: +500

## Files (overview)

- `main.py` — program entry; calls `Game.run()`
- `game.py` — main game loop, event handling, score, and piece spawning
- `grid.py` — the playfield and line-clearing logic
- `normal_tetromino.py` — normal tetromino behaviors
- `freeze_tetromino.py` — freeze tetromino behaviors (space activates effect)
- `bomb_tetromino.py` — bomb tetromino behaviors (clears nearby blocks)
- `tetromino_factory.py` — factories that create tetrominoes
- `resources/` — UI and color constants

## Development notes

- The game uses `pygame` for rendering and input. If the window does not open, make sure your environment supports SDL (macOS should work out of the box).
- If you'd like a standalone executable, consider using `pyinstaller` to package `main.py`.
