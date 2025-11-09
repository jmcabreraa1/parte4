from __future__ import annotations

import asyncio
from functools import lru_cache
from typing import Any

import spacy
import unicodedata
import re
from spacy.language import Language

from app.config import get_settings

settings = get_settings()
_model_lock = asyncio.Lock()


@lru_cache
def load_model() -> Language:
    return spacy.load(settings.spacy_model)


async def ensure_model_loaded() -> Language:
    if load_model.cache_info().currsize > 0:
        return load_model()

    async with _model_lock:
        if load_model.cache_info().currsize == 0:
            return load_model()
    return load_model()


async def process_text(texto: str) -> dict[str, Any]:
    nlp = await ensure_model_loaded()
    doc = nlp(texto)

    lowercased = texto.lower()
    sin_tildes = unicodedata.normalize("NFD", lowercased).encode("ascii", "ignore").decode("utf-8")
    sin_puntuacion = re.sub(r"[^\w\s]", "", sin_tildes)

    normalizacion = {
        "lowercased": texto.lower(),
        "sin_tildes": sin_tildes,
        "sin_puntuacion": sin_puntuacion,
    }

    tokens = [
        {
            "texto": token.text,
            "lemma": token.lemma_,
            "pos": token.pos_,
            "dep": token.dep_,
            "inicio": token.idx,
            "fin": token.idx + len(token.text),
            "es_stopword": bool(token.is_stop),
        }
        for token in doc
    ]

    advertencias = []
    if len(tokens) == 0:
        advertencias.append("sin_tokens")
    if any(token.is_punct for token in doc):
        advertencias.append("contiene_puntuacion")

    return {
        "normalizacion": normalizacion,
        "tokens": tokens,
        "advertencias": advertencias,
    }

