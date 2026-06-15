from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.schemas.user_schema import UserCreate

class UserService:

    @staticmethod
    def create_user(
            db: Session,
            user: UserCreate
    ):
        return UserRepository.create_user(
            db,
            user
        )

    @staticmethod
    def get_users(db: Session):
        return UserRepository.get_users(db)

    @staticmethod
    def get_user(
            db: Session,
            user_id: int
    ):
        return UserRepository.get_user_by_id(
            db,
            user_id
        )

    @staticmethod
    def update_user(
            db: Session,
            user_id: int,
            user: UserCreate
    ):
        return UserRepository.update_user(
            db,
            user_id,
            user
        )

    @staticmethod
    def delete_user(
            db: Session,
            user_id: int
    ):
        return UserRepository.delete_user(
            db,
            user_id
        )