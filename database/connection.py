from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

# 비동기 함께 사용

#DATABASE_URL = "sqlite:///./db.sqlite"
DATABASE_URL = "sqlite+aiosqlite:///./db.sqlite"

engine = create_async_engine(DATABASE_URL)

AsyncSessionFactory = async_sessionmaker(
    bind=engine,
    autocommit=False,
    autoflush=False,
    expire_on_commit=False,
)

async def get_session():
    session = AsyncSessionFactory()
    try:
        yield session
    finally:
        await session.close()