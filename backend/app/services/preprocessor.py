from __future__ import annotations

import time
import uuid
import tracemalloc
from typing import Any

import structlog

from app.config import get_settings
from app.infra.redis import cache_get, cache_set, make_cache_key
from app.infra import postgres
from app.processors.spacy_pipeline import process_text

settings = get_settings()
logger = structlog.get_logger("preprocessor")


async def preprocess(payload: dict[str, Any]) -> dict[str, Any]:
    request_id = str(uuid.uuid4())

    tracemalloc.start()
    start_time = time.perf_counter()

    cache_key = make_cache_key({"texto": payload["texto"], "idioma": payload.get("idioma", "es")})
    cache_hit = False
    respuesta: dict[str, Any] | None = await cache_get(cache_key)
    if respuesta:
        cache_hit = True
    else:
        respuesta = await process_text(payload["texto"])
        await cache_set(cache_key, respuesta)

    end_time = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    procesamiento_ms = (end_time - start_time) * 1000
    memoria_mb = peak / (1024 * 1024)

    response = {
        "request_id": request_id,
        "cache_hit": cache_hit,
        "procesamiento_ms": procesamiento_ms,
        "memoria_mb": memoria_mb,
        **respuesta,
    }

    await persist_result(
        request_id=request_id,
        payload=payload,
        response=response,
    )

    logger.info(
        "consulta_procesada",
        request_id=request_id,
        cache_hit=cache_hit,
        procesamiento_ms=procesamiento_ms,
        memoria_mb=memoria_mb,
        idioma=payload.get("idioma", "es"),
        fuente=payload.get("fuente"),
        warnings=len(response.get("advertencias", [])),
    )

    return response


async def persist_result(request_id: str, payload: dict[str, Any], response: dict[str, Any]) -> None:
    async with postgres.get_session() as session:
        consulta = postgres.Consulta(
            request_id=request_id,
            texto_hash=make_cache_key({"texto": payload["texto"]}),
            idioma=payload.get("idioma", "es"),
            fuente=payload.get("fuente"),
            cache_hit=response["cache_hit"],
            procesamiento_ms=response["procesamiento_ms"],
            memoria_mb=response["memoria_mb"],
            advertencias=",".join(response.get("advertencias", [])) or None,
        )
        session.add(consulta)
        await session.flush()

        tokens = [
            postgres.Token(
                consulta_id=consulta.id,
                texto=item["texto"],
                lemma=item["lemma"],
                pos=item["pos"],
                dep=item["dep"],
                inicio=item["inicio"],
                fin=item["fin"],
                es_stopword=item["es_stopword"],
            )
            for item in response.get("tokens", [])
        ]
        session.add_all(tokens)

        metricas = [
            postgres.Metrica(consulta_id=consulta.id, clave="procesamiento_ms", valor=response["procesamiento_ms"]),
            postgres.Metrica(consulta_id=consulta.id, clave="memoria_mb", valor=response["memoria_mb"]),
        ]
        session.add_all(metricas)

        await session.commit()

