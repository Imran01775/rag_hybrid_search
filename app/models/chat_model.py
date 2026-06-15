from sqlalchemy import Integer, Column, String, ForeignKey
from pgvector.sqlalchemy import Vector

from app.core.database import Base


class Chat(Base):
    __tablename__ = "chat"

    id = Column(Integer,
                primary_key=True,
                index=True)
    
    user_id = Column(Integer, 
                     ForeignKey("users.id"),
                     nullable = False)
    
    comment = Column(String,
                     nullable=False)
    
    embedding = Column(
        Vector(384)
    )

