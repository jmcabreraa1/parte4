from __future__ import annotations

from fastapi import APIRouter
from fastapi.responses import JSONResponse

from app.models.pydantic import ConsultaRequest, ConsultaResponse
from app.services.preprocessor import preprocess

router = APIRouter(prefix="/api/v1/consultas", tags=["Preprocesamiento"])


@router.post("/preprocesar", response_model=ConsultaResponse)
async def preprocesar_consulta(payload: ConsultaRequest) -> JSONResponse:
    result = await preprocess(
        {
            "texto": payload.texto,
            "idioma": payload.idioma,
            "fuente": payload.fuente,
            "metadata": payload.metadata or {},
        }
    )
    return JSONResponse(status_code=200, content=ConsultaResponse(**result).model_dump())

