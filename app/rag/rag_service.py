from app.rag.hybrid_service.hybrid_search_service import HybridSearchService
from sqlalchemy.orm.session import Session
from fastapi import HTTPException
from app.rag.embedding_service import create_embedding

from app.rag.vector_repository import search_similar
from app.repositories.hybrid_service_repository import get_vector_keyword_search_query_result


class RagService:
    def retrive_context(
            db: Session,
            question: str,
            distance_input: float
    ):
        vector = create_embedding(question)
        results = search_similar(db, vector)
        filtered = []
        for chat, distance in results:
            if distance < distance_input:
                filtered.append({
                    "comment": chat.comment,
                    "distance": distance
                })

        return filtered

    def retrive_hybrid_search(
            db: Session,
            question: str,
            vector_weight: float,
            keyword_weight: float,
            vector_keyword_threshold_limit: float,
            cross_encoder_limit: int
    ):
        vector = create_embedding(question)
        results = get_vector_keyword_search_query_result(db, vector, question, vector_weight, keyword_weight)
        prepareDataForCrossEncoding = [
            {
                "comment": chat.comment,
                "score": float(score_value)
            }
            for chat, score_value in results
            if float(score_value) > vector_keyword_threshold_limit
        ]
 
        if prepareDataForCrossEncoding.__len__() == 0:
            raise HTTPException(
                status_code=400,
                detail="Invalid request"
            )
        
        res = HybridSearchService.hybrid_search(prepareDataForCrossEncoding, question, cross_encoder_limit)
        
        return res
