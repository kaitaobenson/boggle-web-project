from flask import Blueprint, render_template
from database.connection import SessionLocal
from flask import Flask, render_template, request, jsonify, session, redirect, url_for

from database.connection import engine, SessionLocal

from game_logic import Board, Dictionary, DictionaryQueryResult

from models import *
from models.base import Base

from copy import deepcopy
from repositories import UserRepository, DailyGameRepository, GameSessionRepository


game_blueprint = Blueprint(
    "game_blueprint", 
    __name__, 
    static_folder="static", 
    template_folder="templates"
)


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
        game_session: GameSession = GameSessionRepository.get_game_session(
            db_session, game_session_id
        )

        # Make sure session exists, it belongs to the logged-in user, and in the right game phase
        if not game_session:
            return jsonify({"error" : "Game session not found"}), 404
        
        if game_session.user_id != session["user_id"]:
            return jsonify({"error" : "Unauthorized"}), 403

        if game_session.status != "swap_phase":
            return jsonify({"error" : "Swapping is not allowed in this phase"}), 400

        # Create board object and do the swap
        board: Board = Board.from_game_session(game_session)
        success: bool = board.make_swap(x, y, pool_index)

        if not success:
            return jsonify({"error" : "Invalid swap"}), 400

        # Save the new state
        game_session.update_board(board)

        # (Weird thing so that SQLAlchemy detects the change)
        history = game_session.swap_history.copy()
        history.append({
            "from" : pool_index,
            "to_x" : x,
            "to_y" : y
        })
        game_session.swap_history = history

        db_session.commit()

        # Return new state
        return GameSessionRepository.to_dict(game_session)


@game_blueprint.route("/check-word", methods=["POST"])
def check_word():
    data = request.get_json()

    game_session_id: int = data.get("game_session_id")
    word: str = data.get("word")

    with SessionLocal() as db_session:
        game_session: GameSession = GameSessionRepository.get_game_session(
            db_session, game_session_id
        )

        # Make sure session exists, it belongs to the logged-in user, and in the right game phase
        if not game_session:
            return jsonify({"error" : "Game session not found"}), 404
        
        if game_session.user_id != session["user_id"]:
            return jsonify({"error" : "Unauthorized"}), 403

        if game_session.status != "word_phase":
            return jsonify({"error" : "Entering words is not allowed in this phase"}), 400
        
        # Create board object and check the word
        board: Board = Board.from_game_session(game_session)

        path: list[tuple] = board.find_word_path(word)
        
        return jsonify({"valid" : dict_query_result.valid, "path" : path})


@game_blueprint.route("/submit-word", methods=["POST"])
def submit_word():
    pass