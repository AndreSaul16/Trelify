# ✅ CHECKLIST INTERACTIVO - Proyecto SPHERE

## 🎯 Cómo usar este checklist

Marca las tareas con `[x]` conforme las completes. Este archivo es tu tracker de progreso.

---

## 🚀 FASE 1: Setup & Core (2-3 semanas)

### SETUP
- [ ] SETUP 01: Crear `/Docs` con `00-START-HERE.md` y `01-PRD.md`
- [ ] SETUP 02: Crear `.windsurfrules` con gobernanza de código

### INFRAESTRUCTURA
- [ ] INFRA 01: Inicializar Git monorepo
  - [ ] Crear `/frontend`
  - [ ] Crear `/backend`
  - [ ] Crear `/ml_inference`
- [ ] INFRA 01: Instalar Podman y docker-compose
- [ ] INFRA 01: Crear `docker-compose.yml`

### BACKEND
- [ ] BACKEND 01: Setup FastAPI inicial
  - [ ] Proyecto Python con venv/conda
  - [ ] Instalar FastAPI, uvicorn, pydantic
  - [ ] Crear endpoint `/health`
  - [ ] Crear endpoint `/api/v1/chat`

### MACHINE LEARNING
- [ ] ML 01: Setup vLLM localmente
  - [ ] Instalar vLLM
  - [ ] Descargar modelo base (Mistral-7B o Llama-3)
  - [ ] Validar que funciona en modo inference

### ARQUITECTURA
- [ ] ARCH 01: Implementar LangGraph
  - [ ] Definir nodos (CEO, CTO, CMO, CFO)
  - [ ] Crear máquina de estado cíclica
  - [ ] Integrar con FastAPI

### BASE DE DATOS
- [ ] DB 01: Setup MongoDB
  - [ ] Crear cluster MongoDB Atlas
  - [ ] Configurar usuario y contraseña segura
  - [ ] Crear colecciones iniciales
  - [ ] Validar conexión desde FastAPI

### FRONTEND
- [ ] FRONT 01: Setup React + SSE
  - [ ] Crear proyecto React (Vite o CRA)
  - [ ] Instalar dependencias
  - [ ] Componente Chat básico
  - [ ] Integración SSE con backend

### VALIDACIÓN FASE 1
- [ ] API respondiendo en `http://localhost:8000`
- [ ] Frontend en `http://localhost:5173` (o similar)
- [ ] MongoDB conectado y funcionando
- [ ] Primer mensaje de prueba en chat
- [ ] Todos los servicios en docker-compose.yml

---

## 📊 FASE 2: Ingeniería de Datos (2-3 semanas)

### DISEÑO DE CORPUS
- [ ] DATA 01: Identificar fuentes de datos
  - [ ] Fuentes CEO (estrategia, visión)
  - [ ] Fuentes CTO (arquitectura, tech)
  - [ ] Fuentes CMO (marketing, comunicación)
  - [ ] Fuentes CFO (finanzas, presupuesto)
- [ ] DATA 01: Crear estructura JSONL inicial
  - [ ] Script de conversión a JSONL
  - [ ] Validación de estructura

### ETL PIPELINE
- [ ] DATA 02: Implementar scraper con Scrapy
  - [ ] Crawl de fuentes
  - [ ] Parsing y limpieza de contenido
  - [ ] Enriquecimiento con metadatos (rol, fecha, source)
- [ ] DATA 02: Crear pipeline ETL
  - [ ] Raw → Parsed → Cleaned → Enriched
  - [ ] Logs de ejecución
  - [ ] Manejo de errores

### VERSIONADO Y STORAGE
- [ ] DATA 03: Configurar bucket (S3/GCS/MinIO)
  - [ ] Crear estructura de carpetas
  - [ ] Implementar versionado con SHA256
  - [ ] Acceso desde Python
- [ ] DATA 03: Crear sistema de versiones
  - [ ] Registro de versiones (v1, v2, etc.)
  - [ ] Tracking de cambios

### ANÁLISIS DE CALIDAD
- [ ] DATA 04: Crear notebook EDA
  - [ ] Distribución de tokens por rol
  - [ ] Análisis de diversidad léxica
  - [ ] Detección de duplicados
  - [ ] Estadísticas generales
- [ ] DATA 04: Validación de calidad
  - [ ] Remover ruido
  - [ ] Validar integridad de datos
  - [ ] Generar reporte

### VALIDACIÓN FASE 2
- [ ] Corpus de 50k documentos ingestionado
- [ ] Pipeline ETL automatizado y funcionando
- [ ] Datasets versionados en bucket
- [ ] Reporte EDA generado
- [ ] Código limpio y documentado

---

## 🧪 FASE 3: Experimentación (1 semana)

### DATASET DE VALIDACIÓN
- [ ] DATA 01: Crear 50 preguntas técnicas
  - [ ] Preguntas sobre arquitectura
  - [ ] Preguntas sobre código
  - [ ] Preguntas sobre infraestructura
- [ ] DATA 01: Crear 50 preguntas financieras
  - [ ] Preguntas sobre presupuesto
  - [ ] Preguntas sobre ROI
  - [ ] Preguntas sobre forecast
- [ ] DATA 01: Guardar en JSON/JSONL
  - [ ] Incluir respuestas esperadas
  - [ ] Incluir criterios de éxito

### BENCHMARK TTFT
- [ ] ML 02: Implementar cliente de test
  - [ ] Enviar prompts a modelo
  - [ ] Medir tiempo a primer token
  - [ ] Registrar en CSV
- [ ] ML 02: Analizar resultados
  - [ ] Calcular promedio, mediana, percentiles
  - [ ] Generar gráficos
  - [ ] Validar <2s objetivo
- [ ] ML 02: Comparación baseline
  - [ ] Test con modelo genérico
  - [ ] Test con modelo fine-tuned
  - [ ] Documentar diferencias

### REPORTE ACADÉMICO
- [ ] SCI 01: Compilar resultados
  - [ ] Métricas de especialización (accuracy)
  - [ ] Métricas de latencia (TTFT)
  - [ ] Comparativa fine-tuned vs genérico
- [ ] SCI 01: Generar gráficos
  - [ ] Histograma de latencias
  - [ ] Tabla de accuracy por rol
  - [ ] Gráfico comparativo
- [ ] SCI 01: Escribir conclusiones
  - [ ] Hipótesis validada / rechazada
  - [ ] Recomendaciones
  - [ ] Trabajo futuro

### VALIDACIÓN FASE 3
- [ ] Dataset de validación completado
- [ ] Benchmark TTFT ejecutado exitosamente
- [ ] TTFT <2s comprobado ✅
- [ ] Reporte académico en PDF/Markdown
- [ ] Resultados listos para presentación

---

## 🔧 FASE 4: Backend & MCP (3-4 semanas)

### SERVIDOR MCP
- [ ] BACK 02: Implementar servidor MCP base
  - [ ] Setup JSON-RPC 2.0
  - [ ] Transport stdio
  - [ ] Manejo de requests/responses
- [ ] BACK 02: Definir interfaces
  - [ ] Resource interface
  - [ ] Tool interface
  - [ ] Initialization
- [ ] BACK 02: Setup logging y monitoring
  - [ ] Logs de operaciones
  - [ ] Métricas de performance
  - [ ] Alertas de error

### HERRAMIENTA CTO: Git
- [ ] MCP-CTO 01: Implementar git.init tool
  - [ ] Autenticación GitHub (PAT token)
  - [ ] Crear repositorio
  - [ ] Crear rama feature
  - [ ] Subir README.md
  - [ ] Manejo de errores
- [ ] MCP-CTO 01: Testing
  - [ ] Test unitarios
  - [ ] Test E2E con repo real
  - [ ] Validar cleanup

### HERRAMIENTA CFO: PDF
- [ ] MCP-CFO 01: Implementar reporter.pdf tool
  - [ ] Parser de datos numéricos
  - [ ] Template de presupuesto
  - [ ] Generador de tablas (ReportLab)
  - [ ] Generador de gráficos
  - [ ] Upload a bucket
- [ ] MCP-CFO 01: Manejo de archivos
  - [ ] URLs presignadas descargables
  - [ ] Almacenamiento de PDFs
  - [ ] Limpieza de archivos antiguos
- [ ] MCP-CFO 01: Testing
  - [ ] Test con datos de ejemplo
  - [ ] Validar formato PDF
  - [ ] Validar descargas

### HERRAMIENTA CMO: Content
- [ ] MCP-CMO 01: Implementar content.draft tool
  - [ ] Validación de markdown
  - [ ] Parser de metadatos
  - [ ] Guardado en `/public/drafts`
  - [ ] Sistema de versiones (v1, v2, v3)
- [ ] MCP-CMO 01: Índice de borradores
  - [ ] Generar índice automático
  - [ ] Links públicos
  - [ ] URLs compartibles
- [ ] MCP-CMO 01: Testing
  - [ ] Test con posts de ejemplo
  - [ ] Validar versionado
  - [ ] Validar acceso público

### ENDPOINT SEGURO
- [ ] BACK 03: Implementar `/api/v1/tools/execute`
  - [ ] Autenticación bearer token
  - [ ] Validación JSON Schema
  - [ ] Whitelist de herramientas
  - [ ] Rate limiting
  - [ ] Timeouts
  - [ ] Manejo de excepciones
- [ ] BACK 03: Seguridad
  - [ ] Sandbox de ejecución
  - [ ] Logs de auditoría
  - [ ] Validación de parámetros
  - [ ] Protección contra inyecciones
- [ ] BACK 03: Testing completo
  - [ ] Test git.init
  - [ ] Test reporter.pdf
  - [ ] Test content.draft
  - [ ] Test error handling
  - [ ] Test rate limiting

### VALIDACIÓN FASE 4
- [ ] Servidor MCP operacional
- [ ] 3 herramientas implementadas y testeadas
- [ ] Endpoint `/api/v1/tools/execute` seguro
- [ ] Agentes pueden ejecutar acciones reales
- [ ] Auditoría y logging funcionando

---

## 🎨 FASE 5: Frontend & UX (2-3 semanas)

### INDICADORES DE ESTADO
- [ ] UX 01: Crear componentes React
  - [ ] ToolExecutionIndicator component
  - [ ] Estados: pending, executing, success, error
  - [ ] Spinner animado
  - [ ] Mensajes de estado
- [ ] UX 01: Integración SSE
  - [ ] Recibir updates en tiempo real
  - [ ] Actualizar UI sin refresco
  - [ ] Manejo de desconexiones
- [ ] UX 01: Estilos y animaciones
  - [ ] Iconos por tipo de herramienta
  - [ ] Colores por estado
  - [ ] Transiciones suaves
  - [ ] Accesibilidad (ARIA labels)
- [ ] UX 01: Testing
  - [ ] Tests con Jest + React Testing Library
  - [ ] Snapshot tests
  - [ ] Tests de animaciones

### PANEL DE ARTEFACTOS
- [ ] FRONT 01: Componente ArtifactsPanel
  - [ ] Listado de repositorios
  - [ ] Listado de PDFs
  - [ ] Listado de borradores
  - [ ] Filtros por tipo/agente/fecha
- [ ] FRONT 01: Links y descargas
  - [ ] Links a GitHub repos
  - [ ] Descargas de PDFs
  - [ ] Links a borradores
  - [ ] Previsualizaciones
- [ ] FRONT 01: Responsiveness
  - [ ] Mobile-first design
  - [ ] Tablet layout
  - [ ] Desktop layout
- [ ] FRONT 01: Testing
  - [ ] Tests de componentes
  - [ ] Tests E2E
  - [ ] Tests de responsiveness

### CHAT UI MEJORADA
- [ ] FRONT 02: Actualizar MessageComponent
  - [ ] Avatar de agente
  - [ ] Badge de rol (CEO, CTO, CMO, CFO)
  - [ ] Timestamp
  - [ ] Identificador de agente
- [ ] FRONT 02: Streaming visual
  - [ ] Efecto "typewriter"
  - [ ] Animación de cursor
  - [ ] Buffer de caracteres
  - [ ] Soporte Markdown rich text
- [ ] FRONT 02: Timeline de acciones
  - [ ] Sidebar con historial de acciones
  - [ ] Links a artefactos generados
  - [ ] Colores por agente
  - [ ] Timeline interactiva
- [ ] FRONT 02: Tema visual
  - [ ] Colores por agente (CEO verde, CTO azul, etc.)
  - [ ] Consistencia de diseño
  - [ ] Dark mode (opcional)
- [ ] FRONT 02: Testing
  - [ ] Storybook documentation
  - [ ] Visual regression tests
  - [ ] Performance tests
  - [ ] Accessibility tests

### VALIDACIÓN FASE 5
- [ ] Indicadores de estado funcionando
- [ ] Panel de artefactos con descargas reales
- [ ] Chat mejorado con avatares y timeline
- [ ] UI responsiva en mobile/tablet/desktop
- [ ] Todos los tests pasando
- [ ] Documentación completa

---

## 🎉 POST-FASES: QA y Deployment

### QA COMPLETO
- [ ] Testing E2E end-to-end
- [ ] Performance testing
- [ ] Load testing
- [ ] Security testing
- [ ] Accesibilidad (WCAG)

### DOCUMENTACIÓN
- [ ] API docs (Swagger/OpenAPI)
- [ ] README completo
- [ ] Guía de instalación
- [ ] Guía de uso
- [ ] Ejemplos de código

### DEPLOYMENT
- [ ] Setup CI/CD (GitHub Actions)
- [ ] Docker images
- [ ] Production checklist
- [ ] Monitoring y alertas
- [ ] Backup strategy

### PRESENTACIÓN ACADÉMICA
- [ ] Slides de presentación
- [ ] Demo script
- [ ] Resultados científicos
- [ ] Comparativas y benchmarks
- [ ] Conclusiones

---

## 📊 Progreso General

```
Fase 1: ░░░░░░░░░░ 0%
Fase 2: ░░░░░░░░░░ 0%
Fase 3: ░░░░░░░░░░ 0%
Fase 4: ░░░░░░░░░░ 0%
Fase 5: ░░░░░░░░░░ 0%
────────────────────────────
TOTAL:  ░░░░░░░░░░ 0%
```

**Actualización**: Actualiza este archivo mientras avanzas

---

## 🎯 Notas y Bloqueos

### Blockers Conocidos
- [ ] (Añade aquí problemas que bloquean progreso)

### En Progreso
- [ ] (Tareas que estás haciendo ahora)

### Completado
- [ ] (Lo que ya está hecho)

### Preguntas
- [ ] (Cosas que necesitas aclarar)

---

## 📞 Contacto y Soporte

Si encuentras problemas:
1. Revisa README.md para instrucciones detalladas
2. Revisa ROADMAP.md para contexto de la tarea
3. Revisa los scripts en la carpeta TrelloScripting

**Última actualización del checklist**: 27 Nov 2025
