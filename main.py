from threading import Lock

from flask import Flask, abort, render_template, request

app = Flask(__name__)

# Initialize the game state
game_state = [""] * 9
X = "X"
O = "O"
turn = X
game_state_lock = Lock()


def get_game_snapshot():
    with game_state_lock:
        return turn, game_state.copy()


@app.route("/")
def index():
    current_turn, current_game_state = get_game_snapshot()
    return render_template(
        "index.html", turn=current_turn, play=current_game_state
    )


@app.route("/game", methods=["POST"])
def game():
    global turn, game_state
    raw_index = request.form.get("cell_index")

    try:
        cell_index = int(raw_index)
    except (TypeError, ValueError):
        abort(400)

    if not 0 <= cell_index < len(game_state):
        abort(400)

    with game_state_lock:
        if game_state[cell_index] == "":
            game_state[cell_index] = turn
            turn = O if turn == X else X

        current_turn = turn
        current_game_state = game_state.copy()

    return render_template(
        "index.html", turn=current_turn, play=current_game_state
    )


@app.route("/reset", methods=["POST"])
def reset():
    global turn, game_state

    with game_state_lock:
        game_state = [""] * 9
        turn = X
        current_turn = turn
        current_game_state = game_state.copy()

    return render_template(
        "index.html", turn=current_turn, play=current_game_state
    )


if __name__ == "__main__":
    app.run(debug=False)
