from database.connection import engine
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass

#  db 똑같은 명령어 = CREATE TABLE IF NOT EXISTS
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        # eigine사용을 위해 비동기 방식으로 진행 
        # Base.metadata.create_all 내가 지정한 정보로 db에 table없으면 생성하라
