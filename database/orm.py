from database.connection import engine
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

# db초기화
async def init_db(): 
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all) # eigine사용을 위해 비동기 방식으로 진행 
