from __future__ import annotations

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.logging.config import configure_logging
from app.routers import preprocesamiento

settings = get_settings()
configure_logging(settings.log_level)

logger = logging.getLogger("uvicorn")

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Servicio de preprocesamiento de consultas médicas",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(preprocesamiento.router)


@app.get("/health")
async def healthcheck() -> dict[str, str]:
    return {"status": "ok"}

