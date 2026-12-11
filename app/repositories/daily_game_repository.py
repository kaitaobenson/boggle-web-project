from sqlalchemy.orm import Session
from models import GameSession, DailyGame
from repositories.user_repository import *
from datetime import datetime, date
from game_logic import Board
from copy import deepcopy

class DailyGameRepository:

    ## TODO: Move board generation to a Cron Job / separate script
    @staticmethod
    def get_or_create_daily_game(session: Session) -> DailyGame:
        today = date.today()

        daily_game = session.query(DailyGame).filter(DailyGame.date == today).first()

        if daily_game:
            return daily_game

        board = Board.generate_random_board(5, 6)
        daily_game = DailyGame(
            board_size=5,
            board=board.board,
            swap_pool=board.swap_pool,
            date=today
        )
        session.add(daily_game)
        session.commit()
        session.refresh(daily_game)
        return daily_game