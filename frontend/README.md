## Panel Técnico – Frontend

### Requisitos

- Node.js 20+

### Setup

```bash
cd frontend
npm install
```

### Scripts

- `npm run dev` – servidor de desarrollo con proxy hacia `http://localhost:8000`.  
- `npm run build` – compila la aplicación.  
- `npm run preview` – vista previa de build.  
- `npm run lint` – ejecuta ESLint + TypeScript.  

### Funcionalidades

- Formulario para enviar consultas al endpoint `/api/v1/consultas/preprocesar`.  
- Visualización de normalización, tokens, métricas y logs.  
- Historial de los últimos 10 requests con gráficas.

