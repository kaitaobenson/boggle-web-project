from sqlalchemy.orm import Session
from repositories.user import *


@staticmethod
def apply_seed(session: Session) -> None:
    UserRepository.create(session, "Mike123", "mike@gmail.com")
    UserRepository.create(session, "Bob123", "bob@gmail.com")