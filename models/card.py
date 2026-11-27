from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

from models.base import Base

class Card(Base):
    __tablename__ = "cards"

    id = Column(Integer, primary_key=True)

    english = Column(String)
    mandarin = Column(String)
    pinyin = Column(String)

    deck_id = Column(Integer, ForeignKey('decks.id'))
    
    deck = relationship("Deck", back_populates="cards")