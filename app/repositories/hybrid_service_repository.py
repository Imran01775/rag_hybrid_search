from app.models.chat_model import Chat
from sqlalchemy import func
from sqlalchemy.orm import Session
from sqlalchemy import desc
def get_vector_keyword_search_query_result(
        db: Session,
        vector_embedding,
        question: str,
        vector_weight: float = 0.7,
        keyword_weight: float = 0.3
):
    vector_score = (
            1 - Chat.embedding.cosine_distance(vector_embedding)
    )

    keyword_score = func.ts_rank(
        func.to_tsvector(
            "english",
            Chat.comment
        ),
        func.plainto_tsquery(
            "english",
            question
        )
    )

    score = (
            vector_score * vector_weight + keyword_score * keyword_weight
    ).label("score")

    return (
        db.query(
            Chat, score
        ).order_by(desc(score))
        .limit(20)
        .all()
    )
