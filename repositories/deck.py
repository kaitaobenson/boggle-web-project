from sqlalchemy.orm import Session
from models.deck import Deck
from repositories.user import *

class DeckRepository:

    @staticmethod
    def create(session: Session, name: str, description: str) -> Deck:
        user_id: int = session["user_id"]
        if not UserRepository.has_user_with_id(session, user_id):
            return None

        deck = Deck(name=name, description=description, user_id=user_id)
        session.add(deck)
        session.flush()
        return deck

    @staticmethod
    def get_by_id(session: Session, deck_id: int) -> Deck | None:
        return session.get(Deck, deck_id)