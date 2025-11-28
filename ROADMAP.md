# 🗺️ ROADMAP Completo - Proyecto SPHERE

## 📊 Vista General

**Total de Fases**: 5
**Total de Tareas**: 22+
**Estado General**: Foundation Ready → Full Visualization Ready

---

## 🚀 FASE 1: Setup & Core (FOUNDATIONAL)

### Objetivo
Crear la estructura base, documentación y gobernanza del proyecto.

### Tareas (8)

| # | Tarea | Descripción | Estado |
|---|-------|-------------|--------|
| 1 | **SETUP 01**: Estrategia Memento y Contexto | Crear `/Docs`, `00-START-HERE.md`, `01-PRD.md` para evitar amnesia de IA | 📋 Backlog |
| 2 | **SETUP 02**: Gobernanza (.windsurfrules) | Definir reglas de PascalCase, Type Hints, manejo de errores | 📋 Backlog |
| 3 | **INFRA 01**: Monorepo & Podman | Git monorepo, Podman rootless, docker-compose.yml | 📋 Backlog |
| 4 | **BACKEND 01**: FastAPI + Cloud Run | Skeleton FastAPI, Cloud Native Buildpacks, endpoint `/health` | 📋 Backlog |
| 5 | **ML 01**: Inferencia vLLM (Runpod) | Dockerfile con CUDA, vLLM setup, validación local | 📋 Backlog |
| 6 | **ARCH 01**: Orquestación LangGraph | Máquina de estado cíclica (CEO → CTO → CMO) | 📋 Backlog |
| 7 | **DB 01**: MongoDB Atlas Seguro | Cluster MongoDB, conexión segura, autenticación | 📋 Backlog |
| 8 | **FRONT 01**: React + SSE Streaming | Setup React, Server-Sent Events, streaming en tiempo real | 📋 Backlog |

### Entregables
- ✅ Estructura de monorepo (`/frontend`, `/backend`, `/ml_inference`)
- ✅ Documentación de memoria externa
- ✅ Gobernanza de código (.windsurfrules)
- ✅ API FastAPI funcional
- ✅ Motor vLLM operational
- ✅ Base de datos MongoDB
- ✅ Frontend con React + SSE

**Tecnologías**: FastAPI, Podman, vLLM, React, MongoDB, LangGraph

---

## 📊 FASE 2: Ingeniería de Datos

### Objetivo
Crear pipeline de datos, corpus de entrenamiento y validación de calidad.

### Tareas (4)

| # | Tarea | Descripción | Estado |
|---|-------|-------------|--------|
| 1 | **DATA 01**: Diseño del Corpus y Fuentes | Definir fuentes por rol (CEO, CTO, CMO, CFO), crear estructura JSONL | 📋 Backlog |
| 2 | **DATA 02**: Pipeline de Scraping y ETL | Scrapy/BeautifulSoup, Crawl → Parse → Clean → Enrich → JSONL | 📋 Backlog |
| 3 | **DATA 03**: Versionado y Storage | Bucket (S3/GCS/MinIO), versionado SHA256 de datasets | 📋 Backlog |
| 4 | **DATA 04**: EDA y Calidad | Notebook análisis: distribución tokens, diversidad léxica, limpieza | 📋 Backlog |

### Entregables
- ✅ Corpus JSONL organizado por rol
- ✅ Pipeline ETL automatizado
- ✅ Datasets versionados en bucket
- ✅ Reporte de análisis exploratorio

**Tecnologías**: Scrapy, BeautifulSoup, Pandas, S3/GCS/MinIO

---

## 🧪 FASE 3: Experimentación (Validación Científica) 🆕

### Objetivo
Validar científicamente que el modelo especializado + arquitectura híbrida es superior.

### Tareas (3)

| # | Tarea | Descripción | Estado |
|---|-------|-------------|--------|
| 1 | **DATA 01**: Dataset de Validación de Especialización | 50 preguntas técnicas + 50 financieras para medir especialización vs modelo genérico | 📋 Backlog |
| 2 | **ML 02**: Benchmark de Latencia (TTFT) | Script que mide Time-To-First-Token (<2s objetivo) | 📋 Backlog |
| 3 | **SCI 01**: Reporte Académico de Resultados | Documentación formal con métricas, gráficos, conclusiones | 📋 Backlog |

### Entregables
- ✅ Dataset de validación (JSON con 100 prompts)
- ✅ Script de benchmark TTFT
- ✅ Reporte académico con resultados
- ✅ Comprobación de hipótesis

**Tecnologías**: Pytest, Matplotlib, Pandas, Markdown/PDF

---

## 🔧 FASE 4: Backend & MCP (La Gran Expansión) 🆕

### Objetivo
Implementar Model Context Protocol para que agentes ejecuten herramientas reales (GitHub, PDF, FileSystem).

### Tareas (5)

| # | Tarea | Descripción | Estado |
|---|-------|-------------|--------|
| 1 | **BACK 02**: Servidor MCP | Base JSON-RPC/stdio, interfaces resource/tool, logging | 📋 Backlog |
| 2 | **MCP-CTO 01**: Tool git.init (PyGithub) | Crear repo GitHub, rama, subir README.md | 📋 Backlog |
| 3 | **MCP-CFO 01**: Tool reporter.pdf (ReportLab) | Generar PDFs con presupuestos y reportes financieros | 📋 Backlog |
| 4 | **MCP-CMO 01**: Tool content.draft (FileSystem) | Guardar borradores markdown en `/public/drafts` | 📋 Backlog |
| 5 | **BACK 03**: Endpoint POST /api/v1/tools/execute | Ejecución segura, validación JSON Schema, rate limiting, auditoría | 📋 Backlog |

### Arquitectura MCP
```
React Frontend
      ↓ POST /api/v1/tools/execute
FastAPI Backend (Auth, Rate Limit, Validation)
      ↓ JSON-RPC
MCP Server
├─ git.init → GitHub (PyGithub)
├─ reporter.pdf → PDF (ReportLab)
└─ content.draft → FS (Markdown)
```

### Entregables
- ✅ Servidor MCP operational
- ✅ 3 herramientas implementadas (git, pdf, content)
- ✅ Endpoint seguro de ejecución
- ✅ Sistema de auditoría y logging

**Tecnologías**: MCP, PyGithub, ReportLab, FastAPI, JSON Schema

---

## 🎨 FASE 5: Frontend & UX (Visualización de Acciones) 🆕

### Objetivo
Mostrar qué están haciendo realmente los agentes en tiempo real + panel de artefactos.

### Tareas (3)

| # | Tarea | Descripción | Estado |
|---|-------|-------------|--------|
| 1 | **UX 01**: Indicadores de Estado (UI Optimista) | Componentes que muestran "CTO creando repo..." con spinner/resultado | 📋 Backlog |
| 2 | **FRONT 01**: Panel de Artefactos | Listado de PDFs, repos, borradores con links descargables | 📋 Backlog |
| 3 | **FRONT 02**: Chat UI Mejorada | Avatares, badges de rol, timeline de acciones, streaming visual | 📋 Backlog |

### Componentes React
```
┌─ Chat Principal ─────────────────────┐
│ CEO (8:30 AM)                        │
│ "Necesitamos un repo GitHub"         │
│                                      │
│ CTO (8:31 AM) [🔄 Creating repo...] │
│ "Creando repositorio sphere-config..." │
│                                      │
│ ✅ Repo creado! https://github...   │
│ Rama: feature/setup                  │
└──────────────────────────────────────┘

┌─ Panel de Artefactos ────────────────┐
│ 🔗 GitHub Repositories               │
│   • sphere-config (CTO) → GitHub     │
│   • ml-training (CTO) → GitHub       │
│                                      │
│ 📄 Reportes PDF                      │
│   • budget-q4.pdf (CFO) ↓            │
│   • forecast-2025.pdf (CFO) ↓        │
│                                      │
│ 📝 Borradores de Contenido           │
│   • product-launch.md (CMO)          │
│   • investor-update.md (CMO)         │
└──────────────────────────────────────┘
```

### Entregables
- ✅ Indicadores visuales de ejecución
- ✅ Panel de artefactos con descargas
- ✅ Chat mejorado con timeline
- ✅ Animaciones y UX pulida

**Tecnologías**: React, Framer Motion, React Testing Library, Storybook

---

## 📈 Resumen de Fases

| Fase | Nombre | Tareas | Estado | Bloquea | Bloqueado por |
|------|--------|--------|--------|---------|---------------|
| 1️⃣ | Setup & Core | 8 | 🔄 | 2,3,4,5 | ✅ Nada |
| 2️⃣ | Data Engineering | 4 | 🔄 | 3,4 | ✅ 1 |
| 3️⃣ | Experimentación | 3 | 🔄 | 4 | ✅ 2 |
| 4️⃣ | Backend & MCP | 5 | 🔄 | 5 | ✅ 1,3 |
| 5️⃣ | Frontend & UX | 3 | 🔄 | ✅ Nada | ✅ 1,4 |

---

## 🎯 Dependencias de Tareas

```
FASE 1 (Setup & Core)
  ├─→ FASE 2 (Data)
  │     └─→ FASE 3 (Experimentación)
  │           └─→ FASE 4 (Backend & MCP)
  │                 └─→ FASE 5 (Frontend & UX)
  │
  ├─→ FASE 4 (Backend & MCP) [paralelo con 2-3]
  │     └─→ FASE 5 (Frontend & UX)
  │
  └─→ FASE 5 (Frontend & UX) [paralelo con 4]
```

### Ejecución Recomendada
```
Secuencial: 1 → 2 → 3 → 4 → 5
Paralelo: 1 + (2||4) → 3 → 4||5
```

---

## 📋 Checklist Master

### Fase 1: Setup & Core
- [ ] SETUP 01: Documentación y memoria externa
- [ ] SETUP 02: .windsurfrules gobernanza
- [ ] INFRA 01: Monorepo + Podman
- [ ] BACKEND 01: FastAPI skeleton
- [ ] ML 01: vLLM operational
- [ ] ARCH 01: LangGraph state machine
- [ ] DB 01: MongoDB Atlas
- [ ] FRONT 01: React + SSE

### Fase 2: Data Engineering
- [ ] DATA 01: Corpus design (50k documentos)
- [ ] DATA 02: ETL pipeline automatizado
- [ ] DATA 03: Versionado en bucket (S3/GCS/MinIO)
- [ ] DATA 04: EDA notebook + validación

### Fase 3: Experimentación
- [ ] DATA 01: Dataset validación (100 prompts)
- [ ] ML 02: Benchmark TTFT (<2s)
- [ ] SCI 01: Reporte académico

### Fase 4: Backend & MCP
- [ ] BACK 02: Servidor MCP JSON-RPC
- [ ] MCP-CTO 01: git.init tool (GitHub)
- [ ] MCP-CFO 01: reporter.pdf tool (ReportLab)
- [ ] MCP-CMO 01: content.draft tool (Markdown)
- [ ] BACK 03: /api/v1/tools/execute endpoint

### Fase 5: Frontend & UX
- [ ] UX 01: Tool execution indicators (loading/success/error)
- [ ] FRONT 01: Artifacts panel (repos, PDFs, drafts)
- [ ] FRONT 02: Enhanced chat UI (avatares, timeline, streaming)

---

## 🔑 Tecnologías por Fase

### Fase 1
- FastAPI, Podman, Python, React, MongoDB, LangGraph

### Fase 2
- Scrapy, BeautifulSoup, Pandas, S3/GCS/MinIO

### Fase 3
- Pytest, Matplotlib, Pandas, markdown/PDF reporting

### Fase 4
- MCP (Model Context Protocol), PyGithub, ReportLab, JSON Schema, Pydantic

### Fase 5
- React, Framer Motion, React Testing Library, Storybook, Tailwind CSS

---

## 📊 Estadísticas

- **Total de Tareas**: 23
- **Total de Líneas de Código (estimado)**: 5,000+
- **Tiempo Estimado**: 12-16 semanas
- **Equipo Mínimo**: 2 personas (1 Backend, 1 Frontend)

### Desglose por Fase
- Fase 1: 2-3 semanas (bloqueante)
- Fase 2: 2-3 semanas (datos)
- Fase 3: 1 semana (validación)
- Fase 4: 3-4 semanas (MCP + tools)
- Fase 5: 2-3 semanas (UI)

---

## 🎯 Hitos Principales

### ✅ Hito 1: Foundation (Fin Fase 1)
- Estructura de proyecto lista
- API operacional
- Frontend básico con React
- BD Mongo funcionando

### ✅ Hito 2: Data Ready (Fin Fase 2)
- Corpus de 50k documentos ingestionado
- Pipeline ETL automatizado
- Datasets versionados

### ✅ Hito 3: Science Ready (Fin Fase 3)
- Validación científica completada
- TTFT < 2s comprobado
- Reporte académico

### ✅ Hito 4: Agent Execution Ready (Fin Fase 4)
- MCP operacional
- 3 herramientas implementadas (git, pdf, content)
- Agents pueden ejecutar acciones reales

### ✅ Hito 5: Full Production (Fin Fase 5)
- UI mostrando ejecuciones en tiempo real
- Panel de artefactos funcional
- Sistema listo para demostración

---

## 🚀 Próximos Pasos

### INMEDIATO (Hoy)
1. ✅ Ejecutar `python setup_sphere.py` en Trello
2. ✅ Ejecutar `python update_roadmap.py` en Trello
3. ✅ Ejecutar `python add_expanded_phases.py` en Trello

### CORTO PLAZO (Esta semana)
1. Inicializar estructura de carpetas
2. Setup de Podman y docker-compose.yml
3. Skeleton FastAPI funcionando
4. Primeros componentes React

### MEDIO PLAZO (Próximas 2-3 semanas)
1. Completar Fase 1
2. Comenzar ingesta de datos (Fase 2)
3. Setup de vLLM en Runpod

### LARGO PLAZO (Mes 2-4)
1. Completar Fases 2-3
2. Implementar MCP + tools (Fase 4)
3. Mejorar UI (Fase 5)
4. Demostración y validación académica

---

## 📞 Contacto & Soporte

**Proyecto**: SPHERE - Sistema de Debate Multi-Agente con IA
**Propósito**: Demostración académica de arquitectura híbrida con agentes especializados
**Documentación**: Ver `/Docs` en el repositorio
**Issues**: Reportar en Trello board

---

**Última Actualización**: 27 Nov 2025
**Versión Roadmap**: 1.1 (Expandido)
**Estado**: 🟢 Listo para iniciar Fase 1
