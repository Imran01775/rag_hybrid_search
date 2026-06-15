from fastapi import FastAPI

from app.core.database import engine
from app.models.user_model import Base

from app.routers.user_router import user_router
from app.routers.chat_router import chat_router
# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Imran Test API"
)

app.include_router(user_router)
app.include_router(chat_router)
@app.get("/")
def home():
    return {
        "message": "API Running"
    }