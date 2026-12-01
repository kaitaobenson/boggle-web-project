from sqlalchemy import Column, Integer, JSON, Date
from sqlalchemy.orm import relationship, Mapped
from datetime import date

from models.base import Base

class Game(Base):
    __tablename__ = "games"

    id: Mapped[int] = Column(Integer, primary_key=True)
    date: Mapped[date] = Column(
        Date,
        default=lambda: date.today(),
        nullable=False,
        unique=True
    )

    board_data: Mapped[list] = Column(JSON, nullable=False)
    swap_pool_data: Mapped[list] = Column(JSON, nullable=False)