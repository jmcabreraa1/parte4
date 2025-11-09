# Proyecto – Preprocesamiento de Consultas Médicas

Este repositorio contiene la arquitectura de referencia para el módulo de preprocesamiento descrito en el ticket `TECH-001`.

## Estructura

- `backend/`: Servicio FastAPI + spaCy con Redis y PostgreSQL.  
- `frontend/`: Panel React para QA y monitoreo ligero.  
- `docs/arquitectura/`: Artefactos para Confluence (componentes, secuencia, decisiones).

## Requisitos Clave

- Endpoint unificado: `POST /api/v1/consultas/preprocesar`.  
- Validación con Pydantic y especificación OpenAPI 3.1.  
- Logging estructurado y métricas (<500 ms p95, <50 MB).  
- Single spaCy instance, caching Redis, persistencia PostgreSQL.

## Puesta en Marcha Rápida

```bash
# Backend
cd backend
poetry install
poetry run python -m spacy download es_core_news_md
poetry run uvicorn app.main:app --reload --port 8000

# Frontend
cd ../frontend
npm install
npm run dev
```

## Diagramas

Los diagramas de arquitectura y secuencia están disponibles en `docs/arquitectura/` listos para su publicación en Confluence.

