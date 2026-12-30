"""
    Component	            Responsibility
    AsyncSession	            Represents an asynchronous database session
    async_sessionmaker	        Creates a reusable session factory
    create_async_engine	        Creates the asynchronous database engine
"""

from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import settings


# Create the asynchronous database engine.
"""
    - settings.DATABASE_URL supplies the connection information.
    - echo=False prevents SQL statements from being printed during normal operation.
    - pool_pre_ping=True checks pooled connections before using them, helping detect stale connections.
"""

engine = create_async_engine(
    settings.DATABASE_URL,
    echo=False,
    pool_pre_ping=True,
)


# Create a factory for database sessions.

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)