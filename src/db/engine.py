from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from src.config import settings_db

engine = create_async_engine(url=settings_db.url, 
                             pool_size=5, 
                             max_overflow=10)
async_session = async_sessionmaker(bind=engine)


async def get_session():
    async with async_session() as session:
        try:
            yield session
        finally:
            await session.close()

