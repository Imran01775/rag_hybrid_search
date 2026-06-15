from sqlalchemy.orm.session import Session

from app.rag.embedding_service import create_embedding

from app.rag.vector_repository import search_similar

class RagService:
    def retrive_context(
            db: Session,
            question:str,
            distance_input:float
    ):
        vector = create_embedding(question)
        results = search_similar(db,vector)
        filtered = []
        for chat, distance in results:
            if distance < distance_input:
                filtered.append({
                    "comment": chat.comment,
                    "distance": distance
                })
                
        return filtered