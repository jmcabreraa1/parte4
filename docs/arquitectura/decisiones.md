# Registro de Decisiones de Diseño (ADR)

## ADR-001 – Motor de Procesamiento de Lenguaje
- **Decisión**: Usar `spaCy es_core_news_md` con instancia única en memoria.  
- **Motivación**: equilibrio entre calidad semántica y footprint (< 50 MB).  
- **Implicaciones**: se requiere job de despliegue que asegure la descarga del modelo antes de levantar el servicio.

## ADR-002 – Estrategia de Caché
- **Decisión**: Redis como almacenamiento de respuestas JSON con TTL 10 minutos.  
- **Motivación**: reducir latencia y carga en spaCy para entradas repetidas; permite invalidación manual desde panel.  
- **Implicaciones**: se debe monitorear tasa de hit/miss y disponibilidad de Redis.

## ADR-003 – Persistencia y Auditoría
- **Decisión**: PostgreSQL con tablas `consultas`, `tokens`, `metricas`.  
- **Motivación**: garantizar auditoría y análisis histórico, además de soportar reporting.  
- **Implicaciones**: se configurará `alembic` para migraciones y vistas agregadas para BI.

## ADR-004 – Observabilidad
- **Decisión**: Logging estructurado (`structlog`) + OpenTelemetry para métricas y trazas.  
- **Motivación**: facilitar cumplimiento de SLA (<500 ms p95) y debugging con correlación por `request_id`.  
- **Implicaciones**: se requiere configurar exportadores OTLP en entornos superiores.

## ADR-005 – Contrato API
- **Decisión**: Endpoint único `POST /api/v1/consultas/preprocesar`, esquemas validados con Pydantic y documentados en OpenAPI 3.1.  
- **Motivación**: mantener consistencia con Épica 1 y simplificar integración.  
- **Implicaciones**: cualquier cambio en contrato debe reflejarse en el frontend y la especificación OpenAPI.

## ADR-006 – UI Técnica
- **Decisión**: Panel React (Vite + TypeScript) para QA y monitoreo ligero.  
- **Motivación**: proveer feedback inmediato a stakeholders, validar caché y latencias.  
- **Implicaciones**: se integra con el backend vía proxy local y se debe proteger con autenticación básica en producción.

