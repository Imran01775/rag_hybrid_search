from app.schemas.hybrid_search_response import Hybrid_Search_Response
from sentence_transformers import CrossEncoder
from torch.special import round

class HybridSearchService:
    def hybrid_search(vector_keyword_response: List[Hybrid_Search_Response], question: string, limit: int = 5):
        reranked = []
        pairs = [
            [question, result['comment']]
            for result in vector_keyword_response
        ]

        reranker = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

        scores = reranker.predict(pairs)

        for vec_key_res, score in zip(vector_keyword_response, scores):
            reranked.append(
                {
                    "comment": vec_key_res["comment"],
                    "score": float(f"{float(score):.4f}")
                }
            )
            
        reranked.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        top_docs = reranked[:limit]
        
        return top_docs
