from pydantic import BaseModel


class Hybrid_Search_Response(BaseModel):
    comment:str
    score:float
    
    