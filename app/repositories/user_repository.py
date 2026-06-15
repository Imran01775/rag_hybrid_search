from sqlalchemy.orm import Session
from app.models.user_model import  User
from app.schemas.user_schema import UserCreate


class UserRepository:
    @staticmethod
    def create_user(
           db:Session,
           user:UserCreate
    ):
        db_user = User(name = user.name,email = user.email)
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
        
    @staticmethod
    def get_users(db:Session):
        return db.query(User).all()
    
    @staticmethod
    def get_user_by_id(db:Session, user_id:int):
        return db.query(User).filter(User.id == user_id).first()

    @staticmethod
    def update_user(
            db: Session,
            user_id: int,
            user: UserCreate
    ):
        db_user = db.query(User) \
            .filter(User.id == user_id) \
            .first()

        if db_user:
            db_user.name = user.name
            db_user.email = user.email

            db.commit()

            db.refresh(db_user)

        return db_user

    @staticmethod
    def delete_user(
            db: Session,
            user_id: int
    ):
        db_user = db.query(User) \
            .filter(User.id == user_id) \
            .first()

        if db_user:
            db.delete(db_user)

            db.commit()

        return db_user