# Autoevaluación y coevaluación · «Proyecto final: definir, tener datos y un punto de partida»

**Nombre:** Nauzet · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Proyecto:** Asistente de orientación sobre Formación Profesional · **Sprint:** 14 · **Fecha:** 26/11/2026
**Rúbrica usada:** [`entrega_y_rubrica.md`](https://github.com/cCoolBoox/IFCD107-alumnado/blob/main/sprints/S14/3_Reto/2_Entregar/entrega_y_rubrica.md), apartado 3.

> **Cómo está rellenada esta hoja.** El equipo ha elaborado y revisado todo el trabajo **conjuntamente**, así que la parte de **hechos** (qué se ha entregado y con qué evidencia) es la misma en las dos hojas y está completa. La **puntuación personal** y las **reflexiones** solo las puede escribir quien firma: aparecen marcadas como **PENDIENTE — [Nauzet]** para completarlas a mano antes de subir el fichero. No se rellenan con una opinión inventada.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

### 1.1 · Repaso rápido (hechos comprobables del sprint)

| Pregunta | Mi respuesta | Dónde se comprueba |
|---|---|---|
| ¿La ficha se entregó antes de las 14:30 del día 1 y tiene el **go** del docente? | **A medias.** La ficha está terminada y fechada el 26/11/2026 (`Versión: 1`). **La respuesta del docente del 27/11 está pendiente**: no se declara ningún *go* que no se haya recibido. | `ficha_proyecto.md` |
| ¿Los datos son reales, con **fuente y licencia**, y el script o enlace de descarga funciona? | **Sí.** Tres fuentes oficiales verificadas (TodoFP, BOE y catálogos del MEFPD), con las condiciones de reutilización **leídas en la web** y citadas; los scripts `00`-`03` descargan y verifican con caché y manifiesto de hashes. | `plan_datos_licencias.md` (apartados 1 y 7) · `sprint-14/scripts/` |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | **Sí.** EDA del catálogo con cobertura de campos, duplicados, horas atípicas, sesgos (LOGSE, títulos nuevos, información autonómica ausente) y linaje. | `01_eda.ipynb` · `plan_datos_licencias.md` (apartados 3 y 4) |
| ¿El baseline usa una métrica técnica definida **antes** de mirar resultados? | **Sí.** Métrica (respuestas correctas sobre 40) y umbral de abstención escritos **antes** de evaluar. | `02_baseline.ipynb` (apartado 0) |
| ¿La partición evita fugas? | **Sí.** El banco de 40 preguntas se escribe **antes** del baseline y no se modifica; se documenta qué preguntas se usaron para depurar y cuáles quedan vírgenes. | `02_baseline.ipynb` · `banco_preguntas_40.csv` |
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? | **Sí en el fichero** (15 historias con criterios, tamaño, sprint y responsable). **Pendiente:** cargar las tarjetas en el tablero y enseñarlo en la *review*. | `backlog_y_sprints.md` |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | **Sí: 8 riesgos** con probabilidad, impacto, medida, responsable y enlace a las historias. | `riesgos_eticos.md` (parte C) |
| ¿El repositorio tiene README, `requirements.txt` y commits de todas las personas? | **README y `requirements.txt`: sí.** **Commits: pendiente**, porque la subida a GitHub es una actuación del equipo que aún no se ha hecho. | `README.md` · `requirements.txt` |
| ¿Hemos hecho coevaluación breve y retro? | **La retro del S14 está escrita con hechos y dos acciones.** **La coevaluación está pendiente**: se hace en la *review*, cuando el docente asigna a quién se revisa. | `backlog_y_sprints.md` (apartado 5) |

### 1.2 · Puntúate de 1 a 4 en cada criterio

> **PENDIENTE — [Nauzet].** Estas cuatro filas las completa Nauzet: la puntuación es una valoración personal. Debajo quedan las **pruebas objetivas** para que la puntuación se apoye en algo comprobable.

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | *PENDIENTE* | *PENDIENTE* | *PENDIENTE* |
| Reproducibilidad | *PENDIENTE* | *PENDIENTE* | *PENDIENTE* |
| Análisis y comunicación al cliente | *PENDIENTE* | *PENDIENTE* | *PENDIENTE* |
| IA responsable | *PENDIENTE* | *PENDIENTE* | *PENDIENTE* |

**Pruebas objetivas disponibles:**

- **Corrección técnica:** los 214 registros se cruzaron con **dos fuentes oficiales independientes** (catálogo del MEFPD y TodoFP) y con el **real decreto de cada título**; los campos que no se pudieron confirmar quedaron **vacíos** en lugar de rellenarse. Los cuadernos se ejecutan de arriba abajo sin errores.
- **Reproducibilidad:** scripts numerados con caché y manifiesto de hashes; `requirements.txt` con versiones exactas; versión de Python y comandos en el README; el catálogo auditado se regenera desde el ZIP original sin tocar los ficheros de partida.
- **Análisis y comunicación al cliente:** la ficha dice qué decisión mejora (qué información se da al alumnado) y qué pasa hoy sin el asistente; la métrica se expresa en preguntas acertadas sobre 40 y el umbral es explícito.
- **IA responsable:** 8 riesgos específicos del dominio (invención, mezcla LOE/LOGSE, confusión estatal/autonómica, uso indebido en admisión); clasificación AI Act razonada sobre el uso previsto; banco con 12 preguntas que **no se pueden responder**, para medir la abstención.

### 1.3 · Reflexión personal

- **Lo que más me costó fue** ……, **porque** …… — *PENDIENTE — [Nauzet]*
- **He usado IA para** ……, **y lo que he comprobado a mano es** …… — *PENDIENTE — [Nauzet]* (el detalle de lo pedido y lo verificado está en `README.md`, apartado 7).

---

## 2. Coevaluación (durante la review, unos 10 minutos)

> **PENDIENTE — [Nauzet].** El docente indica en la *review* qué persona o equipo se revisa.

**Trabajo revisado de (persona o equipo):** … … **Revisado por (yo):** Nauzet

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| … | … | … |
| … | … | … |
| … | … | … |

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | … | … |
| Reproducibilidad | … | … |
| Análisis y comunicación al cliente | … | … |
| IA responsable | … | … |

- **Lo que está muy bien:** …
- **Lo que yo cambiaría, y por qué:** …

> Se valora el **trabajo**, no a la persona.
