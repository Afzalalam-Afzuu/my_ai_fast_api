from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# PostgreSQL_URL
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+asyncpg://neondb_owner:npg_IPK9EWMOh3uR@"
    "ep-young-breeze-af7n0oyq-pooler.c-2.us-west-2.aws.neon.tech/"
    "neondb"
)

# Engine
engine = create_async_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    echo=True
)

# Session
SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
    autocommit=False,
)

# Base
Base = declarative_base()