from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, Field, constr


class ConsultaRequest(BaseModel):
    texto: constr(min_length=1, max_length=4000)
    idioma: Literal["es", "en"] = "es"
    fuente: Optional[str] = Field(default=None, max_length=64)
    metadata: Optional[dict[str, str]] = Field(default=None, description="Metadatos adicionales")


class Token(BaseModel):
    texto: str
    lemma: str
    pos: str
    dep: str
    inicio: int
    fin: int
    es_stopword: bool


class Normalizacion(BaseModel):
    lowercased: str
    sin_tildes: str
    sin_puntuacion: str


class ConsultaResponse(BaseModel):
    request_id: str
    cache_hit: bool
    procesamiento_ms: float
    memoria_mb: float
    normalizacion: Normalizacion
    tokens: list[Token]
    advertencias: list[str] = Field(default_factory=list)

