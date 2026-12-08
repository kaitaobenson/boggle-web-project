from flask import Flask, render_template, request, jsonify, session, redirect, url_for

from database.connection import engine, SessionLocal

from game_logic import Board, Dictionary, DictionaryQueryResult

from models import *
from models.base import Base

from copy import deepcopy
from repositories import UserRepository, DailyGameRepository, GameSessionRepository

def create_app():
    app = Flask(__name__)
    app.secret_key = "development-secret-key"

    #Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    # Could put this somewhere else?
    Dictionary.load()

    @app.before_request
    def set_test_user():
        if "user_id" not in session:
            session["user_id"] = 1

    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/game")
    def game():
        with SessionLocal() as db_session:
            daily_game: DailyGame = DailyGameRepository.get_or_create_daily_game(db_session)
            game_session: GameSession = GameSessionRepository.get_or_create_game_session(
                db_session, session["user_id"], daily_game
            )

            # Pass as a dict so json can use it
            game_session_data: dict = GameSessionRepository.to_dict(game_session)
        
        return render_template(
            "game.html",
            game_session=game_session_data
        )

    @app.route("/make-swap", methods=["POST"])
    def make_swap():
        data = request.get_json()

        game_session_id = data.get("game_session_id")
        x = data.get("x")
        y = data.get("y")
        pool_index = data.get("pool_index")

        with SessionLocal() as db_session:
            game_session: GameSession = GameSessionRepository.get_game_session(
                db_session, game_session_id
            )

            if not game_session:
                return jsonify({"error" : "Game session not found"}), 404

            # Make sure it belongs to the logged-in user
            if game_session.user_id != session["user_id"]:
                return jsonify({"error" : "Unauthorized"}), 403

            if game_session.status != "swap_phase":
                return jsonify({"error" : "Swapping is no longer allowed"}), 400

            board: Board = Board.from_game_session(game_session)

            success: bool = board.make_swap(x, y, pool_index)

            if not success:
                return jsonify({"error" : "Invalid swap"}), 400

            # Save the new state
            game_session.update_board(board)
            db_session.commit()

            # Do this so that SQLAlchemy detects the change
            history = game_session.swap_history.copy()
            history.append({
                "from" : pool_index,
                "to_x" : x,
                "to_y" : y
            })
            game_session.swap_history = history

            db_session.commit()

            return jsonify({
                "board": board.board_data,
                "swap_pool": board.swap_pool,
                "swaps_used": board.swaps_used,
                "swaps_remaining": Board.SWAP_AMOUNT - board.swaps_used
            })

    @app.route("/check-word", methods=["POST"])
    def check_word():
        data = request.get_json()

        game_session_id: int = data["game_session_id"]
        word: str = data["word"]

        with SessionLocal() as db_session:
            game_session: GameSession = GameSessionRepository.get_game_session(
                db_session, game_session_id
            )

            if game_session is None:
                print("SESSION NOT FOUND")
                return jsonify({"error" : "Game session not found"}), 404

            board: Board = Board.from_game_session(game_session)

            dict_query_result: DictionaryQueryResult = Dictionary.query_word(word)
            path: list[tuple] = board.find_word_path(word)

            return jsonify({"valid" : dict_query_result.valid, "path" : path})

    return app


app = create_app()

print(app.url_map)

# Special python nickname for the specific file you are executing
if __name__ == "__main__":
	app.run(debug=True);


