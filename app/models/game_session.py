from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, JSON, UniqueConstraint
from sqlalchemy.orm import relationship, Mapped
from datetime import datetime, timezone
from copy import deepcopy

from models.base import Base

class GameSession(Base):

    __tablename__ = "game_sessions"

    __table_args__ = (
        UniqueConstraint("user_id", "game_id", name="unique_user_game"),
    )

    id: Mapped[int] = Column(Integer, primary_key=True)

    user_id: Mapped[int] = Column(ForeignKey("users.id"))
    game_id: Mapped[int] = Column(ForeignKey("daily_games.id"))
    created_at: Mapped[datetime] = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    current_board: Mapped[list] = Column(JSON, nullable=False)
    current_swap_pool: Mapped[list] = Column(JSON, nullable=False)

    # "swap_phase" or "words_phase" or "finished"
    status: Mapped[str] = Column(String, nullable=False, default="swap_phase") 

    swaps_used: Mapped[int] = Column(Integer, nullable=False, default=0)
    swap_history: Mapped[list] = Column(JSON, nullable=False, default=[])

    current_score: Mapped[int] = Column(Integer, nullable=False, default=0)

    word_submissions = relationship(
        "WordSubmission", 
        back_populates="game_session",
        cascade="all, delete-orphan"
    )

    daily_game = relationship(
        "DailyGame",
        back_populates="game_sessions"
    )

    def update_board(self, board) -> None:
        self.current_board = deepcopy(board.board_data)
        self.current_swap_pool = deepcopy(board.swap_pool)
        self.swaps_used = board.swaps_used