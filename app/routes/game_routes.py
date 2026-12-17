from flask import Blueprint, render_template, request, jsonify, session

from app.database.connection import SessionLocal

from app.game_logic import Board, Dictionary, DictionaryQueryResult

from app.models import DailyGame, GameSession, GamePhase, GameError, GameSessionNotFoundError, InvalidGamePhaseError, WordSubmissionResult
from app.repositories import DailyGameRepository, GameSessionRepository


game_blueprint = Blueprint(
    "game_blueprint", 
    __name__, 
    static_folder="static", 
    template_folder="templates"
)

# --- Helper functions ---
def get_valid_game_session(db_session, game_session_id: int, required_game_phase: GamePhase | None):
    game_session: GameSession = GameSessionRepository.get_game_session(
        db_session, game_session_id
    )

    # Make sure session exists
    if not game_session:
        return None, (jsonify({"error" : "Game session not found"}), 404)

    # It must belong to the logged-in user
    if game_session.user_id != session["user_id"]:
        return None, (jsonify({"error" : "Unauthorized"}), 403)

    # Specific game phase
    if required_game_phase and game_session.phase != required_game_phase:
        return None, (jsonify({"error" : "Invalid game phase"}), 400)

    return game_session, (None)



@game_blueprint.route("/game", methods=["GET"])
def game():
    with SessionLocal() as db_session:
        daily_game: DailyGame = DailyGameRepository.get_or_create_daily_game(db_session)
        game_session: GameSession = GameSessionRepository.get_or_create_game_session(
            db_session, session["user_id"], daily_game
        )

        # Pass as a dict so javascript can use it
        game_session_data: dict = GameSessionRepository.to_dict(game_session)
        
    return render_template(
        "game.html",
        game_session=game_session_data
    )


@game_blueprint.route("/make-swap", methods=["POST"])
def make_swap():
    data = request.get_json()

    game_session_id = data.get("game_session_id")
    x = data.get("x")
    y = data.get("y")
    pool_index = data.get("pool_index")

    with SessionLocal() as db_session:
        game_session, error = get_valid_game_session(
            db_session, game_session_id, GamePhase.SWAP
        )

        if error:
            return error

        # Create board object and do the swap
        board: Board = Board.from_game_session(game_session)
        success: bool = board.make_swap(x, y, pool_index)

        if not success:
            return jsonify({"error" : "Invalid swap"}), 400

        # Save the new state
        game_session.update_board(board)
        game_session.add_to_swap_history(x, y, pool_index)

        # Start word phase if all swaps have been used
        if game_session.swaps_used >= 3:
            game_session.start_word_phase()

        db_session.commit()

        # Return new state
        return GameSessionRepository.to_dict(game_session)


@game_blueprint.route("/check-word", methods=["POST"])
def check_word():
    data = request.get_json()

    game_session_id: int = data.get("game_session_id")
    word: str = data.get("word")

    with SessionLocal() as db_session:
        game_session, error = get_valid_game_session(
            db_session, game_session_id, GamePhase.WORDS
        )

        if error:
            return error
        
        # Create board object and check the word
        board: Board = Board.from_game_session(game_session)

        path: list[tuple] = board.find_word_path(word)
        has_path: bool = path is not None
        
        return jsonify({"has_path" : has_path, "path" : path})


@game_blueprint.route("/submit-word", methods=["POST"])
def submit_word():
    data = request.get_json()

    game_session_id: int = data.get("game_session_id")
    word: str = data.get("word")

    with SessionLocal() as db_session:
        game_session, error = get_valid_game_session(
            db_session, game_session_id, GamePhase.WORDS
        )

        if error:
            return error

        try:
            result: WordSubmissionResult = game_session.submit_word(word)
        except GameError as e:
            return jsonify({"error":  str(e)}), 400

        db_session.commit()

        return jsonify({
            "valid": result.valid,
            "message": result.message,
            "word" : result.word, 
            "rarity": result.rarity, 
            "score" : result.score
        })


@game_blueprint.route("/finish_game")
def finish_game():
    pass