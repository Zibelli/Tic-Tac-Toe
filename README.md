# Tic-Tac-Toe

A simple Flask-based Tic-Tac-Toe web application that lets two players play in the browser. The game uses server-side state to track moves and supports resetting the board.

## Features

- Browser-based Tic-Tac-Toe interface
- 3x3 grid with clickable cells
- Player turn tracking (X and O)
- Reset button to start a new game

## Project Structure

- `main.py` — Flask application and game logic
- `templates/index.html` — HTML template for the game board
- `static/css/style.css` — Styling for the interface

## Requirements

- Python 3.9 or newer
- Dependencies locked in `requirements.txt`

## Installation

1. Create and activate a virtual environment (recommended):

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install the locked dependencies:

```bash
pip install --require-hashes -r requirements.txt
```

## Run the App

From the project root directory:

```bash
python main.py
```

Open the browser at `http://127.0.0.1:5000/` to play.

The built-in server runs with debug mode disabled and is intended only for
local development. For a deployment, import `main:app` from a production WSGI
server instead of exposing the Flask development server.

## How to Play

- Click on an empty cell to place the current player's mark.
- The turn switches between `X` and `O` after each valid move.
- Use the **Reset Game** button to clear the board and start fresh.

## Notes

- This version does not include win detection or draw logic; it is a basic interactive board.
- The game state is shared in the server memory, so refreshing the page preserves the current game until reset.
- The in-memory state is synchronized between concurrent requests but is not persisted across server restarts.
