from pydantic import BaseModel
from datetime import datetime

# 회원가입 응답의 데이터구조 

class UserResponse(BaseModel):
    id: int
    email: str
    created_at: datetime