from __future__ import annotations

from contextlib import asynccontextmanager
from typing import AsyncIterator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import DateTime, String, Boolean, ForeignKey, Float, Integer
from sqlalchemy.sql import func

from app.config import get_settings

settings = get_settings()

engine = create_async_engine(settings.postgres_dsn, echo=False, pool_pre_ping=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class Consulta(Base):
    __tablename__ = "consultas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    request_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    texto_hash: Mapped[str] = mapped_column(String(64))
    idioma: Mapped[str] = mapped_column(String(8))
    fuente: Mapped[str | None] = mapped_column(String(64), nullable=True)
    cache_hit: Mapped[bool] = mapped_column(Boolean, default=False)
    procesamiento_ms: Mapped[float] = mapped_column(Float)
    memoria_mb: Mapped[float] = mapped_column(Float)
    advertencias: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at: Mapped["DateTime"] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Token(Base):
    __tablename__ = "tokens"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    consulta_id: Mapped[int] = mapped_column(ForeignKey("consultas.id", ondelete="CASCADE"))
    texto: Mapped[str] = mapped_column(String(64))
    lemma: Mapped[str] = mapped_column(String(64))
    pos: Mapped[str] = mapped_column(String(32))
    dep: Mapped[str] = mapped_column(String(32))
    inicio: Mapped[int] = mapped_column(Integer)
    fin: Mapped[int] = mapped_column(Integer)
    es_stopword: Mapped[bool] = mapped_column(Boolean)


class Metrica(Base):
    __tablename__ = "metricas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    consulta_id: Mapped[int] = mapped_column(ForeignKey("consultas.id", ondelete="CASCADE"))
    clave: Mapped[str] = mapped_column(String(64))
    valor: Mapped[float] = mapped_column(Float)
    created_at: Mapped["DateTime"] = mapped_column(DateTime(timezone=True), server_default=func.now())


@asynccontextmanager
async def get_session() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session

