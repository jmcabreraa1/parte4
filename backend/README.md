## Servicio de Preprocesamiento – Backend

### Requisitos

- Python 3.11+
- Poetry
- spaCy model `es_core_news_md`
- Redis y PostgreSQL disponibles (pueden iniciarse con Docker Compose).

### Configuración

```bash
cd backend
poetry install
poetry run python -m spacy download es_core_news_md
```

Variables de entorno (`.env`):

- `PREPROC_REDIS_URL` – URL de Redis.  
- `PREPROC_POSTGRES_DSN` – cadena DSN de PostgreSQL (async).  
- `PREPROC_CACHE_TTL_SECONDS` – TTL del caché (segundos).  

### Ejecución

```bash
poetry run uvicorn app.main:app --reload --port 8000
```

### Pruebas

```bash
poetry run pytest
```

### OpenAPI

La especificación del endpoint se encuentra en `app/openapi/preprocesamiento.yaml`.

