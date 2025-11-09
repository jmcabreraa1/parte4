# Arquitectura de Componentes – Servicio de Preprocesamiento

## Contexto General

- **Objetivo**: Implementar el módulo de preprocesamiento para la Épica 1, garantizando latencia `< 500 ms (p95)` y memoria `< 50 MB`.  
- **Stack**: FastAPI, spaCy, Redis, PostgreSQL, OpenTelemetry, React.

## Componentes Principales

1. **API Gateway / Cliente**  
   - Origen de las solicitudes HTTP `POST /api/v1/consultas/preprocesar`.

2. **FastAPI Service (`backend/app`)**  
   - `main.py`: inicializa FastAPI, CORS y logging estructurado.  
   - `routers/preprocesamiento.py`: expone el endpoint unificado.  
   - `services/preprocessor.py`: coordina validación, caché, procesamiento spaCy, persistencia y métricas.  
   - `processors/spacy_pipeline.py`: mantiene una instancia única de spaCy y aplica el pipeline de normalización/tokenización.  
   - `infra/redis.py` y `infra/postgres.py`: conectan con Redis y PostgreSQL mediante factories reutilizables.  
   - `models/pydantic.py`: define contratos de entrada/salida.

3. **Redis Cache**  
   - TTL configurable (`600s`).  
   - Clave hash (`sha256`) del texto + idioma.  
   - Respuesta serializada para reducir la carga en spaCy.

4. **PostgreSQL**  
   - Esquema mínimo: `consultas`, `tokens`, `metricas`.  
   - Registra auditoría, resultados tokenizados y métricas para análisis posterior.

5. **Observabilidad**  
   - `structlog` + JSON: campos `request_id`, `cache_hit`, `duration_ms`, `memory_mb`, `idioma`, `fuente`.  
   - OpenTelemetry: exporta histogramas y contadores (`preprocess.duration_ms`, `preprocess.cache.hit`, etc.).  
   - Tags estándar: `service=preprocessor`, `env`, `idioma`, `fuente`.

6. **Frontend React (`frontend/`)**  
   - Permite QA manual, visualización de tokens, advertencias y métricas en tiempo real.  
   - Consume el endpoint del backend y muestra historial de los últimos 10 requests.

## Diagrama de Componentes (Mermaid)

```mermaid
C4Context
    Person(cliente, "Cliente / QA")
    System_Boundary(service, "Preprocesamiento") {
        Container(api, "FastAPI", "Python", "API / Orquestador")
        Container(spacy, "spaCy Pipeline", "Python", "Normalización & Tokenización")
        Container(redis, "Redis", "In-memory", "Cache de resultados")
        Container(pg, "PostgreSQL", "DB", "Auditoría y métricas históricas")
        Container(front, "React Panel", "TypeScript", "UI técnica y QA")
    }

    cliente --> front : POST /api/v1/consultas/preprocesar
    front --> api : HTTP JSON
    api --> redis : Lookup / Set
    api --> spacy : Procesamiento texto
    api --> pg : Persistencia
```

## Consideraciones de Rendimiento

- **spaCy** cargado una sola vez en memoria.  
- **Caché Redis** para evitar trabajo repetido.  
- **Persistencia asíncrona** para no bloquear la respuesta.  
- **Logging** con filtrado de PII y métricas disponibles para dashboards.  
- **Frontend** ayuda a validar métricas en QA y detectar regresiones tempranas.

