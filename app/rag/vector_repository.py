from sqlalchemy.orm.session import Session

from app.models.chat_model import Chat
def search_similar(
        db:Session,
        vector_embedding,
        limit = 5
):
    return (db.query(Chat, Chat.embedding.cosine_distance(vector_embedding).label("distance")).order_by(
        Chat.embedding.cosine_distance(
            vector_embedding
        )
    ).limit(limit).all())