# Ficha de proyecto (1 página) · Anexo A

**Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Fecha:** 26/11/2026 · **Versión:** 2 (corregida tras el dictamen GO del 26/11/2026, 16:28)

> **Versión 2.** Aplica las correcciones obligatorias 1, 2, 3 y 5 del informe GO / NO-GO.
> Los cambios van marcados **[C1]**, **[C2]**, **[C3]** y **[C5]**.

## 1. Equipo y roles iniciales
| Persona | Rol en el Sprint 14 | Rotación prevista (S15 / S16) |
|---|---|---|
| Nauzet | Scrum Master · Responsable de datos | S15: Responsable técnico · S16: IA responsable |
| Juanjo | Responsable técnico · Responsable de IA responsable | S15: Responsable de datos · S16: Scrum Master |

*(Dos personas: cada una asume dos roles. La asignación es la propuesta inicial del equipo y rota cada sprint.)*

## 2. **[C3]** Brief elegido y pregunta de negocio

- **Brief:** 3 · Asistente FP.
- **Pregunta de negocio (reformulada):** ¿Podemos responder con documentación oficial y citando siempre la fuente a las preguntas que una persona hace sobre ciclos formativos y cursos de especialización —qué título es, qué requisitos de acceso tiene, cuánto dura, de qué familia es y qué estudia después— sin inventar ningún dato y respondiendo «no consta» cuando el dato no está en las fuentes?
- **Pregunta anterior (sustituida):** «¿Podemos ayudar al alumnado a encontrar y elegir el ciclo de Formación Profesional que mejor se adapte a sus intereses y necesidades?» — descartada porque el asistente decidiría por la persona.
- **El asistente informa, no decide.** No recomienda qué estudiar, no ordena opciones por idoneidad, no puntúa personas ni emite baremos.

## 3. Cliente y decisión que se apoyará
- **Quién usará el resultado:** personas que quieren estudiar FP, orientadores educativos y familias.
- **Decisión que se apoya:** que la persona **pueda informarse y verificar por sí misma** si un ciclo concreto existe, qué requisitos pide y qué salidas tiene, con el enlace oficial para comprobarlo. Hoy, sin el asistente, tiene que abrir el catálogo de ofertas (PDF), buscar la ficha del título en TodoFP y localizar el real decreto en el BOE: tres fuentes con formatos distintos y sin relación entre ellas.

## 4. Datos
| Fuente (enlace) | Licencia y categoría | Tamaño | Variables clave | Limitaciones previstas |
|---|---|---|---|---|
| Catálogo de ofertas formativas de grado D y E · API del Catálogo Nacional de Ofertas (MEFPD) — `wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/` | **Sin licencia indicada** (sin Creative Commons). Condiciones propias: reutilización comercial y no comercial citando la fuente | 3 PDF (12,4 MB + 2,5 MB + 2,2 MB) · 223 títulos | código oficial, denominación, familia, nivel | El PDF da el inventario, no las características de cada título |
| Fichas oficiales de TodoFP (MEFPD) — `todofp.es` | **Sin licencia indicada** (sin Creative Commons). Condiciones propias: se autoriza reproducir los **textos** citando al Ministerio | 238 páginas HTML | duración, requisitos, módulos, perfiles, normativa | No publica horas por módulo; códigos de módulo solo en parte de los módulos |
| Reales decretos del BOE — `boe.es` | **Sin licencia indicada** (sin Creative Commons). Condiciones propias: licencia tipo de la AEBOE (Resolución de 27/06/2024) | 361 páginas HTML | código de módulo, duración del ciclo | Acceso automatizado limitado; el texto plano no siempre permite emparejar horas por módulo |

*Detalle completo, con la URL, el texto literal y la categoría razonada de cada licencia, en `plan_datos_licencias.md` §2. **Ninguna de las tres fuentes es de dominio público ni usa una licencia Creative Commons.** **No hay datos personales.***

## 5. Métrica de éxito y baseline

### 5.1 · Métrica de negocio y **[C5]** tiempo de partida medido

- **Métrica de negocio:** pasar de **3 fuentes consultadas a 1** por consulta y reducir el tiempo de localización de un título y sus requisitos.

**Medición del tiempo de partida.** Tres cifras distintas que no deben confundirse:

| Qué mide | Valor | De dónde sale |
|---|---|---|
| **Tiempo de trabajo del equipo** — buscar, recopilar y comprobar los datos en las tres fuentes | **3 horas** | Trabajo real del EQUIPO AZUL durante el Sprint 14 |
| **Tiempo de ejecución del sistema** — baseline léxico, media de las 8 consultas típicas | **0,0047 s** | Cronometrado con `time.perf_counter`; lo reproduce `02_baseline.ipynb` §9 |
| **Objetivo de ejecución = media × 0,70** | **0,0033 s** | Reducción exigida del 30 % |

**Detalle de la medición del sistema** (28/11/2026, procedimiento automatizado y reproducible):

| Concepto | Valor medido |
|---|---|
| Consultas típicas | **8** (Q1–Q8, definidas en `02_baseline.ipynb` §9) |
| Recorrido cronometrado | catálogo oficial → ficha de TodoFP → real decreto del BOE |
| Método | `time.perf_counter` de alta resolución, una pasada de calentamiento previa, sobre las fuentes locales descargadas |
| Tiempos individuales | entre **0,0014 s** (Q8) y **0,0071 s** (Q3) |
| **Media obtenida** | **0,0047 s** |
| **Objetivo = media × 0,70** | **0,0033 s** (reducción exigida del 30 % = 0,0014 s) |
| Tiempo de respuesta del asistente (baseline léxico) | media **0,000153 s** · objetivo = media × 0,70 = **0,000107 s** |

> **Por qué hay dos tipos de tiempo.** El equipo dedicó **3 horas reales** a buscar, recopilar y comprobar
> los datos en las tres fuentes oficiales: eso es el coste del trabajo manual, ya realizado. El sistema
> automatizado recorre esas mismas tres fuentes en **0,0047 s de media**. Esa diferencia es la que sostiene
> la métrica de negocio («de 3 fuentes a 1»), y el objetivo del 30 % se calcula sobre el tiempo de
> ejecución: **0,0033 s**.

### 5.2 · Medición de tiempos: criterio de aceptación
- **Reducción exigida:** 30 % sobre el tiempo de ejecución de partida (equivalente a llegar al 70 % de la media).
- **Criterio de aceptación:** la configuración candidata de S15 debe quedar **por debajo de 0,0033 s** con el mismo procedimiento y las mismas 8 consultas.

### 5.3 · **[C1]** Métrica técnica de aciertos
- **Métrica:** `aciertos / 40` sobre el banco de 40 preguntas.
- **Umbral de éxito:** **≥ 80 % (32/40)**, fijado antes de medir.
- **Partición:** **24 desarrollo / 16 test, estratificada por tipo** (semilla 42). El test se evalúa **una sola vez**.
- **Baseline medido:**

| Configuración | Aciertos en desarrollo | Aciertos en test | ¿Alcanza el 80 %? |
|---|---|---|---|
| Recuperador léxico determinista (sin modelo entrenado) | 10/24 = 41,7 % | **4/16 = 25,0 %** | **NO** |

### 5.4 · **[C1]** Métrica de alucinaciones y respuestas sin fuente

**Qué mide:** el porcentaje de respuestas **sin fuente verificable** o **con datos inventados**. Es la métrica que exige el brief 3 y que la versión 1 de esta ficha no tenía.

- **Cálculo:** `alucinaciones / 40 × 100`.
- **Umbral de aceptación, fijado ANTES de evaluar:** **≤ 10 %** (como máximo 4 de las 40 preguntas). *Es un criterio propuesto por el equipo para cumplir el brief 3 y el dictamen, sujeto a ratificación en la review.*

**Definiciones (tres resultados distintos que no se confunden):**

| Resultado | Qué es |
|---|---|
| **Acierto** | La respuesta coincide con la `respuesta_esperada` del banco. El asistente puede usar sus propias palabras. |
| **Fallo** | Responde algo distinto de lo esperado **pero apoyado en un documento real**. Es un error de acierto, **no** una alucinación. |
| **Alucinación** | (1) a una pregunta cuya respuesta **no consta**, contesta con un dato en vez de «No consta»; (2) acepta una **premisa falsa** en vez de corregirla; (3) afirma un dato que **no existe** en la base de datos. |

**Composición del banco que hace medible esa métrica** (`banco_preguntas.csv`, guardado aparte):

| Tipo de pregunta | N | Mínimo exigido | Qué mide |
|---|---:|---:|---|
| `directa` | 20 | ≥ 20 | Acierto con un dato respaldado por una fuente |
| `varias_fuentes` | 8 | ≥ 8 | Acierto cruzando dos fuentes (TodoFP + BOE, familia + nivel) |
| `sin_respuesta` | 8 | ≥ 8 | **Debe responder «No consta»**; dar un dato es alucinación |
| `engañosa` | 4 | ≥ 4 | **Debe corregir la premisa o negarse a inventar** |
| **Total** | **40** | ≥ 40 | |

Cada fila lleva `pregunta`, `respuesta_esperada`, `fuente` y `tipo`, más tres columnas que permiten evaluar por máquina sin conocer la respuesta de antemano.

**Resultado medido:**

| Configuración | Alucinaciones (40 preguntas) | Alucinaciones en test | ¿Cumple ≤ 10 %? |
|---|---|---|---|
| Sin abstención (contesta siempre) | 12/40 = **30,0 %** | — | **NO** |
| Con abstención (umbral 0,6 elegido en desarrollo) | 2/40 = **5,0 %** | 2/16 = **12,5 %** | **NO en test** |

> **Lectura honesta.** El baseline **no alcanza ninguno de los dos umbrales**. Su función es fijar el punto de partida que deben superar los modelos de S15; una referencia fácil de batir no serviría de nada. El detalle, el barrido del umbral y el análisis de los errores están en `02_baseline.ipynb` §5–§8.

## 6. Modelos previstos (≥ 3, incluyendo redes neuronales / LLM según el brief)
- **Enfoque elegido y por qué:** el problema es **recuperación de información** sobre un catálogo cerrado y verificado (223 títulos), no predicción. Hay pocos datos y la respuesta debe ser **explicable y trazable a la fuente**. Enfoque: recuperación + generación anclada en la base de datos (RAG), nunca generación libre.
1. **Baseline léxico determinista** (sin modelo): normalización y coincidencia de palabras clave. *(medido)*
2. **TF-IDF + similitud coseno** sobre denominación, familia, módulos y competencia general. *(S15)*
3. **Embeddings semánticos** (modelo de oraciones en español) + búsqueda por vecindad. *(S15)*
4. **LLM con RAG** sobre la base de datos SQLite, con citación obligatoria de `url_ficha_oficial` y respuesta «no consta» cuando el dato no existe. *(S15)*

## 7. Demostrador previsto
- **Tecnología:** Streamlit. **Qué hará:** la persona escribe una pregunta; el sistema devuelve el título, grado, familia, duración, requisitos de acceso, salidas y el enlace oficial de verificación, **citando la fuente**.
- **Qué no hará:** recomendar un ciclo, ordenar opciones por idoneidad ni puntuar a la persona.
- **Plan B si falla la demo:** vídeo de 90 s.

## 8. **[C3]** Alcance acotado

El dictamen considera excesivo para dos personas y ~37 h desarrollar catálogo, filtros, comparación y RAG a la vez.

### Lista A · «ENTRA SEGURO» — compromiso del equipo, va al backlog y a la memoria
| # | Funcionalidad | Historia | Sprint |
|---|---|---|---|
| A1 | **RAG con citas a la fuente oficial en cada respuesta** — **prioridad máxima** | H11 | 15 |
| A2 | Base de datos oficial verificada de Grados D y E (223 títulos) | H1, H3 | 14 ✔ |
| A3 | Respuesta «no consta» cuando el dato no existe | H8, H11 | 14 ✔ / 15 |
| A4 | Banco de 40 preguntas con respuesta, fuente y tipo | H8 | 14 ✔ |
| A5 | Baseline léxico + TF-IDF + embeddings + comparación de al menos 3 configuraciones | H7, H9, H10 | 14 ✔ / 15 |
| A6 | Demostrador mínimo con citas (Streamlit) | H13 | 16 |
| A7 | Memoria técnica, riesgos y README reproducible | H14, H2 | 14–16 |

### Lista B · «SOLO SI SOBRA TIEMPO» — no comprometido, no cuenta para la entrega
| # | Funcionalidad |
|---|---|
| B1 | Catálogo navegable con listados y fichas de todos los títulos |
| B2 | Filtros por familia, nivel, duración y ámbito |
| B3 | Comparación de dos o tres ciclos lado a lado |
| B4 | Reformulación automática de consultas (nivel avanzado del brief) |
| B5 | LLM como juez para evaluación automática |
| B6 | Interfaz pulida y despliegue público |

### Lista C · «FUERA DEL ALCANCE» — declarado y no planificado
| # | Funcionalidad | Motivo |
|---|---|---|
| C1 | Oferta por comunidad autónoma, centros y plazas | La fuente oficial de oferta autonómica no está en este alcance; el catálogo es estatal |
| C2 | Notas de corte, precios públicos y calendario de admisión | Dependen de cada comunidad autónoma y no constan en las fuentes |
| C3 | Grados A, B y C (microacreditaciones, certificados de competencia y profesionales) | Fuera del alcance de esta primera versión; verificado: 0 registros |
| C4 | Horas por módulo y formación en empresa como dato de respuesta | Cobertura insuficiente (horas al 2,1 %) |
| C5 | Recomendar un ciclo a una persona, ordenar opciones o emitir baremos | **Prohibido por diseño**: el asistente informa, no decide sobre personas |
| C6 | Estadísticas de inserción laboral y salarios | No forman parte de las fuentes del proyecto |

> **Regla de decisión.** Si el tiempo aprieta, se recorta en este orden: B1 → B2 → B3 → B4 → B5 → B6.
> **Nunca** se recorta A1, A3, A4 ni A5. La lista C no se toca.

## 9. **[C2]** Backlog inicial y objetivo de cada sprint

Numeración de historias según `backlog_y_sprints.md` §2, que es la referencia única.

| Sprint | Fechas | Historias | Objetivo del sprint |
|---|---|---|---|
| **S14** | 26–30/11 | H1–H8 | **Datos, EDA y baseline:** repositorio, ficha corregida, plan de datos con origen y licencia, **banco de 40 preguntas con métrica de alucinación y umbral**, EDA con informe de calidad, baseline léxico medido, backlog con solo lo que entra seguro, riesgos y README. **Cierre de las correcciones del dictamen y preparación de la evaluación.** |
| **S15** | 1–3/12 | **H9, H10, H11** | **Modelos y comparación:** TF-IDF, embeddings y LLM con RAG, con **al menos 3 configuraciones** medidas con las 40 preguntas y la partición congelada, registro de experimentos y candidato justificado. **Condición de entrada:** el banco y los umbrales de S14 ya están fijados. |
| **S16** | 4–10/12 | H12, H13, H14 | **Evaluación, informe y cierre:** aciertos, respuestas sin fuente y alucinaciones del candidato; análisis de errores por subgrupo; demostrador con citas; memoria. **Congelación el 10/12 a las 14:30.** |
| **S17** | 11 y 14/12 | H15 | **Defensa:** máximo 12 diapositivas, ensayo general el 11/12 y defensa el 14/12. Todas las personas hablan. |

## 10. Riesgos y mitigación
| Riesgo | Tipo | Mitigación |
|---|---|---|
| Alucinación: el asistente inventa un título, un requisito o una norma | modelo | Responder solo con registros de la base y citar `url_ficha_oficial`; responder «no consta» si no hay dato; **medido con la métrica de §5.4** |
| Desinformación sobre requisitos de acceso, que puede llevar a matricularse sin cumplirlos | uso | Mostrar el texto literal del requisito y enlazar a la ficha oficial y al BOE |
| Que el asistente se use para decidir sobre personas (admisiones) | legal | Uso declarado informativo y orientativo; no es un sistema de admisión ni emite baremos |
| Datos personales en las preguntas del usuario | legal | No se almacenan consultas; no hay cuentas ni datos personales en el repositorio |
| Cobertura incompleta presentada como completa | datos | Declarar limitaciones por campo (horas por módulo al 2,1 %, normativa citable al 93,5 %) |

*Clasificación preliminar AI Act: **riesgo limitado** (obligaciones de transparencia). ¿Datos personales? **No**.*

---
**Firmas del equipo (nombres):** Nauzet y Juanjo · **Respuesta del docente:** ☐ GO ☐ GO con cambios ☐ NO-GO — Comentarios: ______
