from sentence_transformers import SentenceTransformer

from ..core.database import SessionLocal

from ..models.chat_model import Chat
from ..models.user_model import User

model = SentenceTransformer("all-MiniLM-L6-v2")

db = SessionLocal()

rows = db.query(Chat).filter(Chat.embedding == None).all()

for row in rows:

    if row.comment:

        row.embedding = (
            model.encode(row.comment)
            .tolist()
        )

db.commit()
db.close()

print("All embeddings updated successfully")