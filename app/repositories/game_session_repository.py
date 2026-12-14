from sqlalchemy.orm import Session
from app.models import DailyGame, GameSession
from copy import deepcopy

class GameSessionRepository:

    @staticmethod
    def get_or_create_game_session(session: Session, user_id: int, daily_game: DailyGame) -> GameSession:
        game_session = session.query(GameSession).filter(
            GameSession.user_id == user_id, 
            GameSession.game_id == daily_game.id
        ).first()

        if game_session:
            return game_session

        game_session = GameSession(
            user_id=user_id,
            game_id=daily_game.id,
            current_board=deepcopy(daily_game.board),
            current_swap_pool=deepcopy(daily_game.swap_pool)
        )
        session.add(game_session)
        session.commit()
        session.refresh(game_session)
        
        return game_session

    @staticmethod
    def get_game_session(session: Session, game_session_id: int) -> GameSession:
        return session.get(GameSession, game_session_id)

    @staticmethod
    def to_dict(game_session: GameSession):
        return {
            "id": game_session.id,
            "current_board": game_session.current_board,
            "current_swap_pool": game_session.current_swap_pool,
            "swaps_used": game_session.swaps_used,
            "phase": game_session.phase,
            "current_score": game_session.current_score
        }