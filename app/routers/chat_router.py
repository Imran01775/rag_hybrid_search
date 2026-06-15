from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.chat_schema import ChatResponse, ChatCreate
from app.services.chat_service import ChatService
from app.rag.rag_service import RagService
from app.services.llm_service import LLMService

chat_router = APIRouter(
    prefix = "/chat",
    tags = ["Chat"]
)

@chat_router.post("/", response_model= ChatResponse)
def create_chat(chat: ChatCreate, db:Session = Depends(get_db)):
    return ChatService.create_comment(db, chat)
    
@chat_router.get("/", response_model= list[ChatResponse])
def get_user_comments(user_id:int, db:Session = Depends(get_db)):
    return ChatService.get_comments(db, user_id)

@chat_router.post("/search",response_model=object)
def get_search_result(question:str, distance:float, db:Session = Depends(get_db)):
    context =  RagService.retrive_context(db, question,distance)
    if context.__len__() == 0:
        return {
            "No useful information available with this sentence."
        }

    contextResult = "\n".join(
        [r["comment"] for r in context]
    )
    
    return LLMService.retrive_llm_service_response(question,contextResult)