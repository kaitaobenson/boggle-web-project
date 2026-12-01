from sqlalchemy.orm import Session
from models import Game, GameSession
from repositories.user import *
from datetime import datetime, date
from game_logic import Board
from copy import deepcopy

class GameRepository:

    @staticmethod
    def get_or_create_daily_game(session: Session) -> Game:
        today = date.today()

        daily_game = session.query(Game).filter(Game.date == today).first()

        if daily_game:
            return daily_game

        board = Board.generate_random_board()
        daily_game = Game(
            board_data=board.board_data,
            swap_pool_data=board.swap_pool,
            date=today
        )
        session.add(daily_game)
        session.commit()
        session.refresh(daily_game)
        return daily_game

    @staticmethod
    def get_or_create_game_session(session: Session, user_id: int, daily_game: Game) -> GameSession:
        game_session = session.query(GameSession).filter(
            GameSession.user_id == user_id, 
            GameSession.game_id == daily_game.id
        ).first()

        if game_session:
            return game_session

        game_session = GameSession(
            user_id=user_id,
            game_id=daily_game.id,
            current_board_data=deepcopy(daily_game.board_data),
            current_swap_pool_data=deepcopy(daily_game.swap_pool_data)
        )
        session.add(game_session)
        session.commit()
        session.refresh(game_session)
        
        return game_session

    @staticmethod
    def get_game_session(session: Session, game_session_id: int) -> GameSession:
        return session.get(GameSession, game_session_id)