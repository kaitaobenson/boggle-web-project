from sqlalchemy import Column, Integer, String, ForeignKey, Boolean
from sqlalchemy.orm import relationship, Mapped

from app.models import Base

class WordSubmission(Base):
    __tablename__ = "word_submissions"

    id: Mapped[int] = Column(Integer, primary_key=True)

    game_session_id: Mapped[int] = Column(
        ForeignKey("game_sessions.id"),
        nullable=False
    )

    word: Mapped[str] = Column(String, nullable=False)
    rarity: Mapped[str] = Column(String, nullable=False)
    score: Mapped[int] = Column(Integer, default=0)
    is_valid: Mapped[bool] = Column(Boolean, nullable=False)

    game_session = relationship(
        "GameSession", 
        back_populates="word_submissions"
    )