from database.orm import Base
from datetime import datetime
from sqlalchemy import Integer, String, DateTime, func
from sqlalchemy.orm import Mapped, MappedColumn, mapped_column

class User(Base):
    __tablename__ = "user"

    id: MappedColumn[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    email: MappedColumn[str] = mapped_column(String(256), unique=True) # 중복값 주지 않는다 
    password_hash: MappedColumn[str] = mapped_column(String(256)) # password_hash 비밀번호 노출을 막기 위해
    created_at: MappedColumn[datetime] = mapped_column(
        DateTime,  server_default=func.now()
    )
    