# 📋 ROADMAP RESUMEN RÁPIDO - Proyecto SPHERE

## 🎯 Overview en 30 segundos

```
PROYECTO: Sistema de Debate Multi-Agente con IA
FASES: 5 (Setup → Data → Validación → Backend MCP → UI)
TAREAS: 23 totales
TIEMPO: 12-16 semanas
EQUIPO: 2 personas (1 Backend, 1 Frontend)
ESTADO: 🟢 Listo para iniciar
```

---

## 📊 Las 5 Fases

### ⬜ FASE 1: Setup & Core (BLOQUEANTE)
**8 tareas | 2-3 semanas | Necesario para todas las demás**

```
SETUP 01 → Documentación y memoria externa
SETUP 02 → Gobernanza de código (.windsurfrules)
INFRA 01 → Monorepo + Podman
BACKEND 01 → FastAPI skeleton
ML 01 → vLLM configurado
ARCH 01 → LangGraph orchestration
DB 01 → MongoDB Atlas
FRONT 01 → React + SSE
```

**Entrega**: Estructura base funcionando, API + DB + Frontend básico

---

### 📊 FASE 2: Data Engineering
**4 tareas | 2-3 semanas | Depende de Fase 1**

```
DATA 01 → Diseño de corpus (50k docs por rol)
DATA 02 → ETL pipeline (Scrapy → JSON)
DATA 03 → Storage versionado (S3/GCS/MinIO)
DATA 04 → Análisis de calidad (EDA notebook)
```

**Entrega**: Datasets listos para entrenamiento

---

### 🧪 FASE 3: Experimentación (NUEVO)
**3 tareas | 1 semana | Depende de Fase 2**

```
DATA 01 → Dataset validación (100 preguntas)
ML 02 → Benchmark TTFT (<2s)
SCI 01 → Reporte académico con resultados
```

**Entrega**: Comprobación científica de hipótesis

---

### 🔧 FASE 4: Backend & MCP (NUEVO)
**5 tareas | 3-4 semanas | Depende de Fase 1 + 3**

```
BACK 02 → Servidor MCP (JSON-RPC)
MCP-CTO 01 → Tool git.init (crear repos GitHub)
MCP-CFO 01 → Tool reporter.pdf (generar PDFs)
MCP-CMO 01 → Tool content.draft (guardar markdown)
BACK 03 → Endpoint seguro /api/v1/tools/execute
```

**Entrega**: Agentes pueden ejecutar acciones reales

---

### 🎨 FASE 5: Frontend & UX (NUEVO)
**3 tareas | 2-3 semanas | Depende de Fase 1 + 4**

```
UX 01 → Indicadores de ejecución en tiempo real
FRONT 01 → Panel de artefactos (descargas)
FRONT 02 → Chat mejorado (avatares, timeline)
```

**Entrega**: UI mostrando qué hacen realmente los agentes

---

## 🔗 Dependencias Visuales

```
      FASE 1 (Setup)
          ↓
    ┌─────┴─────┐
    ↓           ↓
FASE 2 (Data)  FASE 4 (MCP)
    ↓           ↓
FASE 3 (Test)   ↓
    ↓           ↓
    └─────┬─────┘
          ↓
    FASE 5 (UI)
```

**Ejecución óptima**: 
- Secuencial: 1 → 2 → 3 → 4 → 5
- Paralelo: 1 + (2||4) → 3 → 4||5

---

## 📌 Hitos Clave

| Hito | Cuándo | Qué |
|------|--------|-----|
| 🏁 Foundation Ready | Fin Fase 1 | API, DB, Frontend funcionando |
| 🏁 Data Ready | Fin Fase 2 | 50k documentos ingestionados |
| 🏁 Science Ready | Fin Fase 3 | Validación científica completada |
| 🏁 Agent Ready | Fin Fase 4 | MCP + 3 tools operacionales |
| 🏁 Production Ready | Fin Fase 5 | UI mostrando todas las acciones |

---

## 🛠️ Tecnologías por Fase

| Fase | Stack |
|------|-------|
| 1 | Python, FastAPI, React, Podman, MongoDB, LangGraph |
| 2 | Scrapy, BeautifulSoup, Pandas, S3/GCS/MinIO |
| 3 | Pytest, Matplotlib, CSV, Markdown |
| 4 | MCP, PyGithub, ReportLab, JSON Schema, FastAPI |
| 5 | React, Framer Motion, Tailwind CSS, Testing Library |

---

## 📈 Estadísticas

- **Total Tareas**: 23
- **Líneas de Código (est.)**: 5,000+
- **Documentos Corpus**: 50,000+
- **Componentes React**: 10+
- **Endpoints API**: 15+
- **Herramientas MCP**: 3

---

## ✅ Checklist Rápido

### Para Hoy
- [ ] Ejecutar `setup_sphere.py`
- [ ] Ejecutar `update_roadmap.py`
- [ ] Ejecutar `add_expanded_phases.py`
- [ ] Revisar Trello board

### Para Esta Semana
- [ ] Inicializar git monorepo
- [ ] Setup Podman
- [ ] Crear estructura de carpetas
- [ ] Primer endpoint FastAPI

### Para Este Mes
- [ ] Completar Fase 1
- [ ] Comenzar ingesta de datos
- [ ] Setup vLLM en Runpod

### Para Este Trimestre
- [ ] Completar Fases 2-3
- [ ] Implementar MCP + tools
- [ ] Versión beta funcional

---

## 🚀 Próximas Acciones

```
1. AHORA
   python add_expanded_phases.py
   → Crea Fases 3-5 en Trello

2. MAÑANA
   Inicializar repositorio
   git init
   mkdir /frontend /backend /ml_inference

3. ESTA SEMANA
   Primer commit con estructura
   FastAPI hello world
   React app básica

4. PRÓXIMAS SEMANAS
   Completar Fase 1
   Comenzar Fase 2
   Setup MCP server
```

---

## 📚 Documentación

| Documento | Propósito |
|-----------|-----------|
| README.md | Guía completa de scripts |
| ROADMAP.md | Este documento (roadmap detallado) |
| ROADMAP-RESUMEN.md | Este archivo (overview rápido) |
| 00-START-HERE.md | A crear en `/Docs` (memoria IA) |
| 01-PRD.md | A crear en `/Docs` (visión del producto) |

---

## 💡 Notas Importantes

### ⚠️ Bloqueantes
- **Fase 1 debe completarse ANTES de las demás**
- Sin estructura base, no hay dónde montar las siguientes fases

### 🎯 Críticas para Académico
- **Fase 3 (Experimentación)** valida científicamente la hipótesis
- Benchmark TTFT <2s es el objetivo principal
- Reporte académico debe ser riguroso

### 🚀 Diferenciador de SPHERE
- **Fase 4 (MCP)** permite que agentes ejecuten herramientas reales
- No es solo texto: generan repos, PDFs, documentos reales
- **Fase 5** visualiza todo lo que está pasando

---

## 🎬 Estado Inicial

```
Archivo: setup_sphere.py (8 tareas Fase 1)
Archivo: update_roadmap.py (4+3 tareas Fases 2-3 originales)
Archivo: add_expanded_phases.py (3+5+3 tareas Fases 3-5 expandidas) ← NUEVO

Resultado: Tablero Trello con 23 tareas organizadas
Estatus: 🟢 Listo para comenzar desarrollo
```

---

## 📞 Resumen Una Línea

**SPHERE es un sistema de debate multi-agente que genera artefactos reales (repos, PDFs, contenido) mientras los agentes debaten, con validación científica de especialización.**

---

**Última actualización**: 27 Nov 2025  
**Versión**: 1.1  
**Autor**: TrelloScripting Automation  
**Estado**: ✅ Production Ready
