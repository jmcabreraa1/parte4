# Diagrama de Secuencia – Preprocesamiento de Consulta

```mermaid
sequenceDiagram
    participant C as Cliente
    participant F as FastAPI
    participant R as Redis
    participant S as spaCy
    participant P as PostgreSQL

    C->>F: POST /api/v1/consultas/preprocesar (JSON)
    F->>F: Validar Pydantic & generar request_id
    F->>R: GET cache(hash(texto, idioma))
    alt Cache HIT
        R-->>F: Respuesta procesada
    else Cache MISS
        R-->>F: null
        F->>S: Normalizar y tokenizar texto
        S-->>F: Tokens y advertencias
        F->>R: SET cache(hash, respuesta)
    end
    F->>P: INSERT consultas, tokens, métricas
    P-->>F: OK
    F-->>C: 200 OK (ConsultaResponse)
```

## Paso a Paso

1. **Solicitud**: el cliente envía el texto y metadatos.  
2. **Validación**: FastAPI/Pydantic asegura el contrato.  
3. **Caché**: se calcula hash SHA-256 del texto + idioma y se consulta Redis.  
4. **Procesamiento spaCy**: solo ocurre si no hay hit en caché.  
5. **Persistencia**: se guardan request, tokens y métricas para auditoría.  
6. **Respuesta**: se devuelve el payload estándar incluyendo métricas y advertencias.

