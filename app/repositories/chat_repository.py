from sqlalchemy.orm import Session

from app.models.chat_model import Chat
from app.rag.embedding_service import create_embedding
from app.schemas.chat_schema import ChatCreate


class ChatRepository:
        @staticmethod
        def addComment(db:Session, chatDetail: ChatCreate):
            chat_msg = Chat(user_id = chatDetail.user_id, comment = chatDetail.comment, embedding= create_embedding(chatDetail.comment))
            db.add(chat_msg)
            db.commit()
            db.refresh(chat_msg)
            return chat_msg

        @staticmethod
        def get_comments(db:Session, user_id:int):
            return db.query(Chat).filter(Chat.user_id == user_id).all()