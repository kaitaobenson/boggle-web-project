# Should be all the information needed to start a game 
# and create a GameSession

from sqlalchemy import Column, Integer, JSON, Date
from sqlalchemy.orm import relationship, Mapped
from datetime import date

from app.models import Base

class DailyGame(Base):
    __tablename__ = "daily_games"

    id: Mapped[int] = Column(Integer, primary_key=True)
    game_date: Mapped[date] = Column(
        Date,
        default=lambda: date.today(),
        nullable=False,
        unique=True
    )

    board_size: Mapped[int] = Column(Integer, nullable=False)
    board: Mapped[list] = Column(JSON, nullable=False)

    swap_pool: Mapped[list] = Column(JSON, nullable=False)
    swaps_allowed: Mapped[int] = Column(Integer, nullable=False)

    game_sessions = relationship(
        "GameSession",
        back_populates="daily_game"
    )