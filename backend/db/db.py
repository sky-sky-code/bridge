import uuid
from typing import Annotated
from collections.abc import AsyncGenerator

from fastapi import Depends

from config import DATABASE_URL
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


engine = create_async_engine(DATABASE_URL)

DBSession = async_sessionmaker(autoflush=False, autocommit=False, bind=engine)


class Base(DeclarativeBase):
    uid: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)


async def db_session() -> AsyncGenerator[AsyncSession, None]:
    db = DBSession()
    try:
        yield db
    finally:
        await db.commit()
        await db.close()

DBSessionDep = Annotated[AsyncSession, Depends(db_session)]