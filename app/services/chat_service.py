from sqlalchemy.orm import Session
from app.repositories.chat_repository import ChatRepository
from app.schemas.chat_schema import ChatCreate


class ChatService:
    @staticmethod
    def create_comment(db:Session, chatDetails: ChatCreate):
        return ChatRepository.addComment(db,chatDetails)

    @staticmethod
    def get_comments(db:Session, user_id:int):
        return ChatRepository.get_comments(db, user_id)
        