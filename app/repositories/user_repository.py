from sqlalchemy.orm import Session
from app.models.user import User

class UserRepository:

    @staticmethod
    def create(session: Session, username: str, email: str) -> User:
        user = User(username=username, email=email)
        session.add(user)
        session.flush()
        return user

    @staticmethod
    def get_by_id(session: Session, user_id: int) -> User | None:
        return session.get(User, user_id)

    @staticmethod
    def has_user_with_id(session: Session, user_id: int) -> bool:
        return UserRepository.get_by_id(session, user_id) is not None

    @staticmethod
    def get_by_username(session: Session, username: str) -> User | None:
        return session.query(User).where(User.username == username).one_or_none()

    @staticmethod
    def edit_username(session: Session, user_id: int, new_username) -> bool:
        user = session.get(User, user_id)
        if user is None:
            return False

        session.query(User).where(User.id == user_id).update({User.username: new_username})
        session.flush()

    @staticmethod
    def delete(session: Session, user_id: int) -> bool:
        user = session.get(User, user_id)
        if user is None:
            return False
        
        session.delete(user)
        return True