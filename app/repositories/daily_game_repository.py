from sqlalchemy.orm import Session
from app.models import GameSession, DailyGame
from app.game_logic import Board

from datetime import datetime, date
from copy import deepcopy

class DailyGameRepository:

    ## TODO: Move board generation to a Cron Job / separate script
    @staticmethod
    def get_or_create_daily_game(session: Session) -> DailyGame:
        today = date.today()

        daily_game = session.query(DailyGame).filter(DailyGame.game_date == today).first()

        if daily_game:
            return daily_game

        board = Board.generate_random_board(5, 6)
        daily_game = DailyGame(
            board_size=5,
            board=board.board,
            swaps_allowed=3,
            swap_pool=board.swap_pool,
            game_date=today
        )
        session.add(daily_game)
        session.commit()
        session.refresh(daily_game)
        return daily_game