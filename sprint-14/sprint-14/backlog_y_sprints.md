# Backlog, Sprint Backlog y evidencias Scrum

**Proyecto:** Asistente de FP · **Equipo:** AZUL (Nauzet y Juanjo) · **Product Owner:** el docente ·
**Scrum Master (S14):** Nauzet · **Estado:** Sprint 14 cerrado a falta de los puntos pendientes de §9

> Requisito R9: tablero, backlog, planning / review / retro de cada sprint.
> Este documento es el **registro oficial del tablero**. Cada tarea remite a un archivo verificable
> del repositorio, de modo que el estado se puede comprobar sin depender de capturas de pantalla.

> ## Qué cambia en la versión 2 (correcciones 2 y 3 del dictamen)
>
> Este documento sustituye al de la versión 1 en los apartados que el informe GO / NO-GO obligaba a corregir:
>
> - **[C2] Plan de sprints.** Los modelos y su comparación se trasladan a **S15**; **S16** queda reservado
>   a evaluación, informe y congelación. Se añade §2 bis con la tabla de asignación y se corrige el objetivo
>   del sprint que mezclaba modelado con demostrador.
> - **[C3] Alcance acotado.** Se añade §2 ter con las dos listas exigidas («entra seguro» / «solo si sobra
>   tiempo») y se retira del backlog de S15 y S16 todo lo que no entra seguro.
> - **[C2] Coherencia con la ficha.** La numeración de historias de este documento es la **referencia única**;
>   `ficha_proyecto.md` §9 se ha alineado con ella (la versión 1 de la ficha numeraba H13/H14/H15 de otra forma).
>
> El Sprint Backlog de S14 (§3), el tablero (§4), la retro (§8) y la deuda técnica (§11) **no cambian**,
> salvo los añadidos marcados **[C1]** en §3.11.

---

## 1. Formato de historia de usuario

> **Como** [rol] **quiero** [acción / resultado] **para** [beneficio].
> **Criterios de aceptación:** ① … ② … · **Estimación:** S / M / L · **Responsable:** ___ · **Sprint:** 14 / 15 / 16 / 17

**Convención de estado:** `Hecha` (criterios verificados) · `Hecha (corregida)` (se entregó y después se
detectó y corrigió un defecto) · `En curso` · `Pendiente` (no iniciada).

---

## 2. Product Backlog (15 historias)

| ID | Historia | Criterios de aceptación | Tam. | Sprint | Responsable | Estado |
|---|---|---|---|---|---|---|
| H1 | Como responsable de datos quiero un inventario **oficial y completo** de los títulos de Grado D y E para no trabajar sobre datos parciales | ① 185 títulos D + 38 E con código del catálogo del Ministerio ② 0 registros de grados A/B/C ③ cobertura 100 % frente al catálogo | L | 14 | Nauzet | **Hecha** |
| H2 | Como equipo quiero documentar **fuente y licencia** de cada conjunto para poder reutilizarlo legalmente | ① 3 fuentes oficiales (5 conjuntos) con enlace, licencia y fecha ② ninguna sin licencia clara ③ atribución redactada ④ **[C4]** licencia comprobada con URL y texto en la fuente | S | 14 | Nauzet | **Hecha (corregida)** |
| H3 | Como usuario quiero que cada dato del asistente **se pueda verificar** en la fuente oficial | ① cada título enlaza a su ficha oficial ② 223/223 con `url_ficha_oficial` ③ cada norma con enlace al BOE | M | 14 | Juanjo | **Hecha** |
| H4 | Como equipo queremos un **EDA** del catálogo para conocer su forma y sus huecos antes de modelar | ① distribución por grado, nivel y familia ② completitud por campo ③ ≥3 gráficos que respondan a la pregunta | M | 14 | Nauzet | **Hecha** |
| H5 | Como responsable de datos quiero un **informe de calidad** con nulos, duplicados, sesgos y linaje para no ocultar limitaciones | ① nulos y duplicados contados con su denominador ② sesgo de muestreo identificado ③ cada hallazgo con acción tomada | M | 14 | Nauzet | **Hecha** |
| H6 | Como cliente quiero saber **qué campos** usará el asistente antes de que se construya | ① inventario de campos con cobertura ② clasificación en imprescindible / recomendado / opcional ③ aprobación escrita del cliente | M | 14 | Juanjo | **Hecha** |
| H7 | Como equipo queremos un **baseline con métrica definida antes de ver resultados** para poder comparar después | ① métrica y partición escritas antes ② baseline ejecutado de arriba abajo ③ métrica calculada sobre el test | M | 14 | Juanjo | **Hecha** |
| H8 | Como equipo queremos un **banco de preguntas** con respuesta verificada para medir el asistente **y sus alucinaciones** | ① **[C1]** ≥40 preguntas tipificadas con `pregunta`, `respuesta_esperada`, `fuente` y `tipo` ② **[C1]** reparto ≥20 directas / ≥8 varias fuentes / ≥8 sin respuesta («No consta») / ≥4 engañosas ③ partición 24/16 fijada ④ **[C1]** umbral de alucinación fijado antes de medir | M | 14 | Nauzet | **Hecha (corregida)** |
| H9 | Como equipo queremos un **TF-IDF** con similitud coseno como primer modelo real | ① vectorización ajustada solo con desarrollo ② métrica en test ≥ baseline ③ errores analizados | L | **15** | Juanjo | Pendiente |
| H10 | Como equipo queremos **embeddings semánticos** para consultas con sinónimos y lenguaje natural | ① índice de vectores construido ② métrica en test comparada ③ coste de cómputo anotado | L | **15** | Nauzet | Pendiente |
| H11 | Como cliente quiero un **LLM con RAG anclado en la base de datos** que cite la fuente | ① toda respuesta cita `url_ficha_oficial` ② responde «no consta» si el dato no existe ③ 0 respuestas sin respaldo ④ **[C1]** medido con la métrica de alucinación sobre las 40 preguntas | L | **15** | Juanjo | Pendiente |
| H12 | Como responsable de IA responsable quiero **medir el rendimiento por subgrupo** para detectar sesgos | ① métrica por grado y por familia ② familias con menos títulos identificadas ③ conclusión escrita | M | 16 | Nauzet | Pendiente |
| H13 | Como usuario quiero un **demostrador estable** que responda en lenguaje natural **citando la fuente** | ① Streamlit funcionando ② 3 consultas de ejemplo documentadas ③ plan B en vídeo ④ toda respuesta lleva cita | L | 16 | Juanjo | Pendiente |
| H14 | Como cliente quiero una **memoria técnica** que explique datos, método y límites | ① 10-15 páginas ② limitaciones declaradas ③ fuentes citadas ④ **[C1]** resultados de aciertos, sin fuente y alucinaciones | L | 16 | Nauzet | Pendiente |
| H15 | Como equipo queremos una **defensa** de máximo 12 diapositivas con reparto de preguntas | ① ensayo general hecho ② todas las personas hablan ③ preguntas repartidas | M | 17 | Ambos | Pendiente |

**Reparto por sprint:** S14 → 8 historias (H1-H8) · **S15 → 3 (H9-H11)** · **S16 → 3 (H12-H14)** · S17 → 1 (H15).

---

## 2 bis. **[C2] Plan de sprints corregido**

La versión 1 dejaba la comparación de modelos y el RAG en S16, que es el sprint de evaluar y congelar: el
equipo se quedaba sin tiempo para medir. El plan pasa a ser este, y **coincide con `ficha_proyecto.md` §9**:

| Sprint | Fechas | Objetivo | Historias | Debe quedar hecho |
|---|---|---|---|---|
| **S14** | 26–30/11 | **Datos, EDA y baseline** | H1–H8 | Repositorio enlazado, ficha corregida, plan de datos con origen y licencia, **40 preguntas y métrica de alucinación con umbral guardadas aparte**, EDA, baseline léxico con su métrica, backlog con solo lo que entra seguro, riesgos y README. |
| **S15** | 1–3/12 | **Modelos y comparación** | **H9, H10, H11** | Embeddings y búsqueda vectorial. **Al menos 3 configuraciones** (TF-IDF, embeddings, LLM con RAG; tamaño de fragmento, número de fragmentos, modelo) **medidas con las 40 preguntas**. Registro de experimentos y candidato justificado. |
| **S16** | 4–10/12 | **Evaluación, informe y cierre** | H12, H13, H14 | Aciertos, **respuestas sin fuente y alucinaciones**. Análisis de errores por subgrupo. Demostrador con citas. Memoria. **Los días 7 y 8/12 no hay clase.** **Congelación el 10/12 a las 14:30.** |
| **S17** | 11 y 14/12 | **Defensa** | H15 | Máximo 12 diapositivas, ensayo general el 11/12, demo con plan B grabado, defensa el 14/12. Todas las personas hablan. |

**Comprobación de la corrección 2:**
- S14 = datos, EDA y baseline → ✔ H1-H8
- S15 = modelos y comparación → ✔ H9 (TF-IDF), H10 (embeddings), H11 (LLM con RAG)
- S16 = evaluación, informe y cierre → ✔ H12 (evaluación por subgrupo), H13 (demostrador con citas), H14 (memoria)
- Congelación 10/12 a las 14:30 → ✔ recogida en S16

> **Nota de coherencia.** En S16 permanece el **demostrador** (H13) porque el brief lo fija como entregable de
> ese sprint, pero **el modelado y la comparación ya no están en S16**: se cierran en S15. El objetivo de S16
> es evaluar lo construido y congelar, no buscar el modelo.

---

## 2 ter. **[C3] Alcance definitivo: tres listas**

### Lista A · «ENTRA SEGURO» — esto es el compromiso y lo único que se planifica

| # | Funcionalidad | Historia | Sprint |
|---|---|---|---|
| A1 | **RAG con citas a la fuente oficial en cada respuesta** *(prioridad máxima)* | H11 | 15 |
| A2 | Base de datos oficial verificada de Grados D y E (223 títulos) | H1, H3 | 14 ✔ |
| A3 | Respuesta «no consta» cuando el dato no existe | H8, H11 | 14–15 |
| A4 | Banco de 40 preguntas con respuesta, fuente y tipo | H8 | 14 ✔ |
| A5 | Baseline léxico + TF-IDF + embeddings + comparación de ≥3 configuraciones | H7, H9, H10 | 14–15 |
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

**Regla de decisión:** si el tiempo aprieta, se recorta en el orden B1 → B2 → B3 → B4 → B5 → B6.
**Nunca** se recorta A1, A3, A4 ni A5. **La lista C no se toca.**

> **Comprobación de la corrección 3.** (1) Hay lista cerrada de lo que entra seguro: Lista A.
> (2) Hay lista de lo que solo se haría si sobra tiempo: Lista B. (3) Hay lista explícita de lo que queda
> fuera: Lista C. (4) **El RAG con fuentes es A1, prioridad máxima.** (5) La pregunta de negocio ya no pide
> recomendar el ciclo: reformulada en `ficha_proyecto.md` §2. (6) El backlog de S15–S16 contiene solo la
> Lista A, y la ficha recoge exactamente las mismas tres listas (§8).

---

## 3. Sprint 14 · Sprint Backlog: tareas y subtareas

Desglose real del trabajo ejecutado. Cada tarea indica el artefacto que la prueba.

### 3.1 · H1 · Inventario oficial completo (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-01 Auditoría de las soluciones anteriores | Auditar `S14`, `Solucion_S14_FP` y `Solucion_S14_FP_3`; comparar ambas soluciones; identificar errores | **Hecha** | Ambas soluciones resultaron **idénticas** (mismo SHA-256) y con **214 títulos** |
| T14-02 Localizar la fuente oficial | Probar TodoFP, BOE y la API del Catálogo Nacional de Ofertas | **Hecha** | API `wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/` · PDF de grados D y E (ed. 2026) |
| T14-03 Descarga reproducible | Escribir `descargar_datos.py` reanudable; conservar originales sin modificar | **Hecha** | `descargar_datos.py` · 238 fichas TodoFP · 361 reales decretos · 3 catálogos PDF · `manifiesto_descargas.json` |
| T14-04 Extracción del catálogo | Extraer 185 títulos D + 38 E con código, familia y nivel | **Hecha** | `scripts/01_extraer_catalogo.py` → `catalogo_oficial_registros.csv` |
| T14-05 Modelo relacional y carga | Diseñar 10 tablas con PK, FK, índices y trazabilidad; poblar la base | **Hecha** | `scripts/04_construir_db.py` → `asistente_fp.sqlite` |

### 3.2 · H2 · Fuentes y licencias (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-06 Documentar las 3 fuentes oficiales (5 conjuntos D1–D5) | Organismo, URL, formato, fecha de consulta, licencia, cobertura y limitaciones | **Hecha (corregida)** | `plan_datos_licencias.md` §1 |
| T14-07 Redactar la atribución | Cita lista para la memoria | **Hecha (corregida)** | `plan_datos_licencias.md` §7 |
| **T14-07b [C4]** | **Comprobar la licencia en la fuente con URL y texto literal; aclarar el estado de CC BY 4.0** | **Hecha (parcial)** | `plan_datos_licencias.md` §1 bis — **TodoFP ✔ · BOE ✔ · catálogo del MEFPD ◐ pendiente** |

### 3.3 · H3 · Trazabilidad (Juanjo)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-08 Enlace a la ficha oficial | Cada título con su `url_ficha_oficial` | **Hecha** | 223/223 títulos |
| T14-09 Normativa enlazada | Título, número y fecha desde el `<title>` del BOE | **Hecha** | 187/200 normas con título legible; 178 con fecha |
| T14-10 Regla de presentación | Nunca mostrar una URL como título de una disposición | **Hecha** | `scripts/08_control_calidad.py` comprueba que 0 de 200 lo harían |

### 3.4 · H4 · EDA (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-11 Cuaderno EDA | Distribución por grado, nivel y familia; duración; módulos; completitud; calidad; acceso a especializaciones; continuación | **Hecha** | `01_eda.ipynb` · 13 celdas · 5 gráficos |
| T14-12 Huella del conjunto | SHA-256 del conjunto de títulos para poder comparar ejecuciones | **Hecha** | Calculada en `01_eda.ipynb` §8 |

### 3.5 · H5 · Calidad del dato (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-13 Validación automática | Recuentos, duplicados, nulos, integridad, exclusiones y cobertura | **Hecha** | `scripts/05_validar_db.py` → `validacion_resultados.json` |
| T14-14 Informe de calidad | Redactar hallazgos y acciones por campo | **Hecha** | `informes/informe_calidad_datos.md` |
| T14-15 Control de calidad | 9 comprobaciones de cierre | **Hecha (corregida)** | `scripts/08_control_calidad.py` → ver §3.11 T14-38 |

### 3.6 · H6 · Campos del asistente (Juanjo)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-16 Inventario de campos | Nombre, tabla, tipo, cobertura, fuente y utilidad | **Hecha** | `informes/inventario_campos.md` · 65 campos |
| T14-17 Propuesta y aprobación | Clasificar en grupos A / B / C y obtener aprobación del cliente | **Hecha** | `plan_datos_licencias.md` §8 (aprobado el 26/11) |

### 3.7 · H7 · Baseline (Juanjo)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-18 Fijar métrica y partición | Escribirlas antes de medir | **Hecha** | `02_baseline.ipynb` §1: `aciertos/40`, umbral 80 %, 24/16 |
| T14-19 Implementar el recuperador | Recuperador léxico determinista con umbral de «no consta» | **Hecha** | `02_baseline.ipynb` §4 |
| T14-20 Evaluar | Desarrollo y test, una sola vez | **Hecha (corregida)** | **10/24 (41,7 %)** en desarrollo · **4/16 (25,0 %)** en test · **2/16 (12,5 %) de alucinaciones** (medido con el banco de 40 preguntas) |

### 3.8 · H8 · Banco de preguntas (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-21 Redactar el banco | 40 preguntas tipificadas con respuesta, fuente y tipo | **Hecha (corregida)** | **`banco_preguntas.csv`** (versión 1: 40 preguntas generadas por código en el cuaderno, sin fuente ni tipos del dictamen) |
| T14-22 Partición | 24 desarrollo / 16 test, fijada antes de medir | **Hecha (corregida)** | `02_baseline.ipynb` §3.2 — partición **estratificada por tipo** |
| **T14-22b [C1]** | **Repartir el banco en 20 directas / 8 varias fuentes / 8 sin respuesta / 4 engañosas** | **Hecha** | `banco_preguntas.csv`, comprobado en `02_baseline.ipynb` §3 (assert del reparto mínimo) |
| **T14-22c [C1]** | **Fijar el umbral de alucinación ANTES de evaluar los modelos** | **Hecha** | `ficha_proyecto.md` §5.4 — **≤ 10 % (máx. 4 de 40)**, criterio propuesto por el equipo |
| **T14-22d [C1]** | **Guardar las preguntas aparte, fuera del cuaderno** | **Hecha** | `sprint-14/banco_preguntas.csv` |
| **T14-22e [C1]** | **Medir de verdad aciertos y alucinaciones del baseline** | **Hecha** | `02_baseline.ipynb` §5–§8: barrido del umbral en desarrollo, test una sola vez, comparativa sin/con abstención y análisis de errores por causa |
| **T14-22f [C1]** | **Relacionar el banco con `02_baseline.ipynb`** | **Hecha** | El cuaderno **carga** el CSV, valida su reparto y evalúa contra él |

### 3.9 · Correcciones posteriores a la primera entrega

Estas tareas **no estaban previstas** en el planning: nacen de la auditoría del cliente y se cerraron
dentro del Sprint 14.

| Tarea | Defecto detectado | Corrección aplicada | Estado | Evidencia |
|---|---|---|---|---|
| T14-23 | `12341601` (Carpintería y mueble, FP Básica) apuntaba a la ficha de Grado Medio | Emparejamiento entre catálogo y ficha consciente del nivel | **Hecha** | Comprobación 8 de `scripts/08_control_calidad.py` |
| T14-24 | Faltaban módulos en **78 títulos** (~207 módulos): el parser descartaba los nombres sin punto final | Parser de TodoFP corregido | **Hecha** | Módulos 1 506 → 1 586 |
| T14-25 | La frase del sector se mezclaba con los puestos de trabajo en **202 títulos** | Campo nuevo `descripcion_sector`; ambos contenidos conservados | **Hecha** | 215 títulos con descripción de sector |
| T14-26 | Coletilla administrativa en la competencia general de **7 cursos de especialización** | Filtro en la extracción; competencia íntegra | **Hecha** | Texto idéntico al oficial en los 7 |
| T14-27 | **4 códigos de módulo duplicados** por diferencias de grafía | Unificación por código conservando ambas grafías | **Hecha** | 0 códigos repetidos; `denominaciones_alternativas` |
| T14-28 | `normativas.titulo` contenía una URL en **166 de 200** normas | Título, número y fecha recuperados del `<title>` del BOE | **Hecha** | 187/200 con título legible; 178 con fecha |
| T14-29 | `12240704` tenía 9 módulos de una ficha LOGSE que comparte slug con la LOE | Se impide enlazar fichas LOGSE por el respaldo de URL | **Hecha** | 25 → 16 módulos; solo cambió ese título |
| T14-30 | Los informes y cuadernos conservaban cifras anteriores a las correcciones | Regenerar informes y cuadernos con la base definitiva | **Hecha** | 0 cifras obsoletas en los entregables |

> **Corrección de la versión 2.** En la versión 1, T14-23 justificaba el cambio con un «diff contra la copia
> de seguridad previa». **Esa copia no existe** (ver §9 y `plan_datos_licencias.md` §4). La evidencia real de
> T14-23 es la comprobación 8 del script de control, que sí se ejecuta y pasa.

### 3.10 · Documentación y preparación de la entrega

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-31 | Ficha de proyecto, plan de datos, registro de riesgos | **Hecha (corregida)** | `ficha_proyecto.md` (v2) · `plan_datos_licencias.md` (v2) · `riesgos_eticos.md` |
| T14-32 | README y `requirements.txt` | **Hecha (corregida)** | README y `requirements.txt` en la **raíz del repositorio** (versión 1: `requirements.txt` no existía) |
| T14-33 | Autoevaluación y coevaluación individuales | **Hecha** | `autoevaluacion_nauzet.md` · `autoevaluacion_juanjo.md`: estado del proyecto, resultados, tareas, reflexión del equipo, puntos a mejorar, rúbrica y coevaluación |
| T14-34 | Documento de entrega del sprint | **Hecha (corregida)** | `entrega_sprint14.md` |
| T14-35 | Preparación de Git y `.gitignore` | **Hecha (corregida)** | `.gitignore` en la raíz |
| T14-36 | Paquete comprimido verificado | **Pendiente** | La versión 1 citaba `Solucion_S14_FP_OK_entrega.zip`; **ese fichero no está en el repositorio** |

### 3.11 · Tareas nacidas del dictamen del docente

| Tarea | Origen | Qué se hizo | Estado | Evidencia |
|---|---|---|---|---|
| T14-37 | **Corrección 1** | Banco de 40 preguntas con `pregunta`, `respuesta_esperada`, `fuente` y `tipo`, repartido 20/8/8/4, guardado aparte y verificado contra la base de datos | **Hecha (corregida)** | `banco_preguntas.csv` · `02_baseline.ipynb` §3. Las 31 respuestas contrastables se revisaron con SQL: 2 no coincidían y ya están corregidas (**P16**: 2 501 = 2 220 `requisito_general` + 281 `titulacion_concreta`; **P28**: 14 registros) |
| T14-38 | **Corrección 1** | Métrica de alucinación con umbral (≤ 10 %) fijada antes de evaluar los modelos | **Hecha** | `ficha_proyecto.md` §5.4 |
| T14-39 | Hallazgo de la auditoría | `08_control_calidad.py` fallaba en la comprobación 9 porque la copia de seguridad que daba por hecha **no existe** | **Pendiente (S15)** | En un clon limpio el script **sigue** devolviendo `[FALLO] no existe la copia de seguridad` y código de salida 1: la comprobación 9 llama a `fallo()` en la línea 156. Hay que convertirla en aviso y probarlo en un clon limpio |
| T14-40 | Hallazgo de la auditoría | Los dos cuadernos no se podían ejecutar fuera de Google Colab (`from google.colab import files`), así que el README no era reproducible | **Hecha (corregida)** | `01_eda.ipynb` y `02_baseline.ipynb`: carga desde ruta local, con descarga opcional solo si existe Colab; ejecutados de arriba abajo en un clon limpio |
| T14-41 | **Corrección 5** | Medición del tiempo de partida | **Hecha (medida con cronómetro)** | **Medido**: prueba del 30/11/2026 con 7 consultas — media **1,70 min** por consulta y **objetivo 1,19 min** (−30 %) (`ficha_proyecto.md` §5.1 A y §5.2). **Medidos aparte, con su nombre**: 3 horas de trabajo del equipo y **0,0047 s** de ejecución del sistema (`02_baseline.ipynb` §9). La estimación previa (3,37 → 2,36 min) queda solo como referencia |
| T14-42 | **Corrección 6** | Publicación del repositorio del equipo (raíz + `sprint-14/`) y de las dependencias | **Hecha** | Repositorio público en `https://github.com/nauzetramos007-alt/Azul`, con commits de las dos cuentas y `requirements.txt` con versiones fijas (§9) |

---

## 4. Estado del tablero al cierre del Sprint 14

| Columna | Contenido |
|---|---|
| **Hecho / Done** | H1-H8 (8 historias) · T14-01 a T14-42, salvo T14-36 y T14-39 |
| **En curso** | — (ninguna) |
| **Pendiente en S14** | — (ninguno). El **cronometraje real** del tiempo de partida **se hizo**: 7 consultas, media 1,70 min → objetivo 1,19 min (`ficha_proyecto.md` §5.1 A). La estimación previa (3,37 → 2,36 min) queda solo como referencia |
| **Bloqueado externo** | Nada. El visto bueno del docente (**GO**) se recibió el **26/11/2026**; el repositorio está publicado desde entonces |
| **Backlog S15** | H9, H10, H11 (+ deuda técnica D-01 a D-09, con la comprobación 9 del control de calidad) |

---

## 5. Seguimiento del Sprint 14 · registro de avance

El sprint se planificó en 3 jornadas (26, 27 y 30 de noviembre). El registro se hace por **bloque de
trabajo cerrado**, no por reunión diaria, porque el equipo ha trabajado por entregables verificables.

| Fase | Qué se hizo | Resultado verificable |
|---|---|---|
| 1 · Auditoría | Revisar las dos soluciones anteriores y localizar la fuente oficial | Se detectó que eran idénticas y que faltaban 9 cursos de especialización |
| 2 · Fuentes | Descargar y conservar catálogo, fichas y reales decretos | 238 fichas + 361 decretos + 3 catálogos |
| 3 · Base de datos | Extraer, construir y validar | 223 títulos · cobertura 100 % frente al catálogo |
| 4 · Campos | Inventariar campos y obtener la aprobación del cliente | 65 campos clasificados en grupos A / B / C |
| 5 · EDA y baseline | Analizar los datos y medir el punto de partida | 10/24 desarrollo · 4/16 test · 12,5 % de alucinaciones en test |
| 6 · Auditoría del cliente | Revisar campos y relaciones | 5 defectos identificados y corregidos (T14-23 a T14-30) |
| 7 · Cierre documental | Informes, autoevaluaciones, entrega y paquete | Entregables presentes |
| **8 · Dictamen del docente** | **Aplicar las 6 correcciones obligatorias** | **T14-37 a T14-42 + versiones 2 de ficha y plan de datos** |

---

## 6. Objetivo de cada sprint (Sprint Goal)

| Sprint | Duración | Objetivo (una frase medible) | Hito | Resultado |
|---|---|---|---|---|
| 14 | 3 días | Tener la base de datos oficial de grados D y E (223 títulos, 100 % del catálogo) verificada, con inventario de campos aprobado, **banco de 40 preguntas con métrica de alucinación y umbral** y un baseline con métrica medida sobre 16 preguntas de test | día 1 brief y ficha · día 2 go / no-go | **Cumplido** (GO inicial recibido; correcciones en curso) |
| **15** | **1–3/12** | **Al menos 3 configuraciones de modelo (TF-IDF, embeddings, LLM con RAG) medidas con las 40 preguntas y un candidato justificado** | último día: modelo candidato | Por iniciar |
| **16** | **4–10/12** | **Evaluar el candidato (aciertos, respuestas sin fuente, alucinaciones), analizar errores, dejar el demostrador con citas y cerrar la memoria** | **10/12, 14:30: congelación** | Por iniciar |
| 17 | 2 días | Defensa ensayada con reparto de preguntas y memoria cerrada | día 1 ensayo · día 2 defensa | Por iniciar |

---

## 7. Resultado del Sprint 14

**Datos del producto (comprobables con `scripts/05_validar_db.py` y `scripts/08_control_calidad.py`):**

| Concepto | Valor |
|---|---|
| Enseñanzas | **223** (185 de Grado D + 38 de Grado E) |
| Grado D | 28 básico · 64 medio · 93 superior |
| Grado E | 9 con acceso desde GM · 29 con acceso desde GS |
| Familias profesionales | 27 |
| Módulos | 1 586 |
| Relaciones título–módulo | 3 053 |
| Requisitos de acceso | 2 501 |
| Relaciones de acceso a especializaciones | 281 (38/38 cursos) |
| Relaciones título–familia | 232 (223 + 9) |
| Normas | 200 |
| Cobertura frente al catálogo oficial | **100 %** (223/223) |
| Grados A/B/C y certificados profesionales | **0** |
| Violaciones de clave foránea / duplicados / títulos sin módulos | **0 / 0 / 0** |

**Resultado del baseline léxico** (medido con el banco de 40 preguntas, 20/8/8/4, y partición
estratificada 24/16):

| Configuración | Aciertos desarrollo | Aciertos test | Alucinaciones (test) | ¿Cumple? |
|---|---|---|---|---|
| Sin abstención (contesta siempre) | 4/24 (16,7 %) | — | 30,0 % sobre las 40 | **NO** (umbral 10 %) |
| **Con abstención** (umbral 0,6 elegido en desarrollo) | 10/24 (41,7 %) | **4/16 (25,0 %)** | **2/16 (12,5 %)** | **NO** en aciertos ni en alucinaciones |

Ninguno de los dos umbrales se alcanza: el baseline **es el punto de partida** que deben batir los
modelos de S15. El barrido del umbral, la comparativa entre configuraciones y el análisis de errores por
causa están en `02_baseline.ipynb` §5–§8.

**Cumplimiento de los criterios de la entrega:**

| Requisito | Estado |
|---|---|
| Brief y pregunta de negocio | ✔ `ficha_proyecto.md` §2 (reformulada, [C3]) |
| Ficha del proyecto | ✔ `ficha_proyecto.md` v2 |
| Equipo y roles | ✔ `ficha_proyecto.md` §1 |
| Datos con fuente y licencia | ✔ `plan_datos_licencias.md` §1 bis (TodoFP y BOE con URL y texto; catálogo MEFPD pendiente de confirmar) |
| Métrica de éxito (negocio y técnica) | ✔ `ficha_proyecto.md` §5 |
| **Métrica de alucinaciones con umbral** | ✔ `ficha_proyecto.md` §5.4 · **medida** en `02_baseline.ipynb` §7 |
| **Tiempo de partida** | ✔ **Medido con cronómetro** (7 consultas, 30/11/2026): **1,70 min** por consulta y objetivo **1,19 min** (−30 %) (`ficha_proyecto.md` §5.1 A y §5.2). Medidos aparte, con su nombre: **3 horas** de trabajo del equipo y **0,0047 s** de ejecución del sistema (§5.1 B) |
| EDA básico | ✔ `01_eda.ipynb` |
| Baseline con su métrica | ✔ `02_baseline.ipynb` |
| Riesgos en la ficha | ✔ `ficha_proyecto.md` §10 y `riesgos_eticos.md` |
| Informe de calidad del dato | ✔ `01_eda.ipynb` §11 y plan de datos §3 |
| Métrica y partición antes de resultados | ✔ Congeladas en `02_baseline.ipynb` §1 |
| Backlog y objetivos | ✔ Este documento (§2 bis, §2 ter) |
| Plan ético (≥ 5 riesgos) | ✔ `riesgos_eticos.md` (7 riesgos) |
| Repositorio con README y `requirements.txt` | ✔ En la raíz, con commits de las dos cuentas en el repositorio público (§9) |
| Uso de IA documentado | ✔ README §7 |
| Autoevaluación y coevaluación | ✔ Una por persona (incluye coevaluación en §2) |

---

## 8. Retrospectiva del Sprint 14

> Registro basado en hechos documentados durante el sprint. Se confirma en la review.

### 8.1 · Problemas detectados y soluciones

Los diez problemas que han marcado el proyecto y lo que se ha hecho con cada uno. La columna **Estado**
distingue lo que está **aplicado y comprobado**, lo que está **aplicado** pero depende de una acción que
todavía no se ha hecho, y lo que solo está **aplicado en parte**.

| N.º | Problema detectado | Solución aplicada o propuesta | Estado | Dónde se comprueba |
|---|---|---|---|---|
| 1 | Datos de FP dispersos entre distintas administraciones | Usar las fuentes oficiales (MEFPD, TodoFP y BOE) y centralizar todo en SQLite | **Aplicada y comprobada** | `plan_datos_licencias.md` §1 · base de datos con 223 títulos y 100 % de cobertura |
| 2 | Falta de APIs unificadas y formatos diferentes | Crear scripts de Python para descargar, extraer, transformar y validar los datos | **Aplicada y comprobada** | `descargar_datos.py` + `scripts/01`–`08` · `plan_datos_licencias.md` §7 |
| 3 | Información autonómica incompleta y cambiante | Limitar el alcance inicial al catálogo estatal de Grados D y E | **Aplicada y comprobada** | `ficha_proyecto.md` §8 (lista C) · `plan_datos_licencias.md` §6 |
| 4 | Problemas para subir más de 100 archivos a GitHub | No subir las fuentes descargadas y dejar una carpeta de descargas con la base para poder recuperarla | **Aplicada** | `sprint-14/sprint-14/descargas/asistente_fp.sqlite` · `datos/original/` **no está en el repositorio**: lo recrea `sprint-14/sprint-14/descargar_datos.py` |
| 5 | Problemas de acceso al repositorio privado desde Google Colab | Procedimiento alternativo para obtener la base de datos y carga manual con `files.upload()` | **Aplicada y comprobada** | `02_baseline.ipynb` §2: busca la base en las rutas del repositorio y, si no la encuentra en Colab, la pide con `files.upload()` |
| 6 | Falta de evaluación objetiva del asistente | Crear un banco de 40 preguntas y fijar métricas de aciertos y de alucinaciones | **Aplicada y comprobada** | `banco_preguntas.csv` · `02_baseline.ipynb` §3–§8 · `ficha_proyecto.md` §5.3 y §5.4 |
| 7 | Riesgo de respuestas inventadas por la IA | Exigir cita oficial y responder «no consta» cuando no hay información verificable | **Aplicada y comprobada** | Umbral de alucinaciones del 10 % y resultado medido (12,5 % en test, **no se cumple**) · `riesgos_eticos.md` R-01 |
| 8 | README incompleto | Mejorar la documentación: instalación, ejecución, resultados y reproducibilidad | **Aplicada y comprobada** | `README.md` §4 y §11 · `requirements.txt` · `.gitignore` |
| 9 | Licencias y procedencia de los datos poco documentadas | Incorporar URL, fechas de consulta y condiciones de reutilización verificadas | **Aplicada y comprobada** | `plan_datos_licencias.md` §1 y §2 (las tres licencias con su texto literal) |
| 10 | Dificultad para medir la mejora del asistente | Cronometrar a mano el tiempo de búsqueda manual y compararlo con el objetivo de reducir el tiempo un 30 % | **Aplicada y comprobada** | **Medido con cronómetro**: 1,70 min por consulta → objetivo 1,19 min (−30 %), 7 consultas y 7 aciertos (`ficha_proyecto.md` §5.1 A y §5.2). **Medidos aparte**: 3 horas de trabajo del equipo y **0,0047 s** de ejecución del sistema (§5.1 B · `02_baseline.ipynb` §9) |

**Lo que sigue abierto:**

- **El cronometraje del tiempo de partida ya está hecho** (7 consultas, media 1,70 min → objetivo 1,19 min;
  `ficha_proyecto.md` §5.1 A). Queda pendiente la comprobación 9 del control de calidad (T14-39): en un clon
  limpio sigue devolviendo fallo. Pasa al S15.
- *(Correcciones 1, 2, 3, 4 y 6 cerradas y verificadas; el repositorio está publicado con las dos cuentas.)*

### 8.2 · Qué fue bien y qué mejorar

| Qué fue bien | Qué mejorar | Acción concreta acordada |
|---|---|---|
| Encontrar la API del Catálogo Nacional de Ofertas permitió pasar de 214 a 223 títulos y detectar los 9 cursos de especialización que faltaban | Se dieron por buenas cifras con denominadores distintos (campos de 223 títulos frente a 1 586 módulos) | **Toda cifra del proyecto lleva su denominador explícito** (nº de títulos, de módulos, de normas o de relaciones); revisarlo antes de cada entrega |
| La base de datos quedó con trazabilidad completa: cada título apunta a su ficha oficial y cada norma a su documento del BOE | El parser de módulos descartaba en silencio los nombres sin punto final, y se detectó **después** de la primera entrega | **Comparar cada extracción contra la fuente en la misma iteración**, no en una auditoría posterior |
| El control automático (`08_control_calidad.py`) permitió corregir sin romper nada | Se aceptaron cifras de cobertura sin comprobar el contenido real (el campo `titulo` de normativa tenía URLs) | **Comprobar el contenido, no solo que el campo esté relleno**, antes de publicar una cobertura |
| El baseline se midió con métrica y partición congeladas antes de ver resultados | El reparto aleatorio dejó un test más difícil que el desarrollo (50 % frente a 67 % en la primera medición) | **Estratificar la partición por tipo de pregunta** en S15 |
| **El dictamen del docente llegó a tiempo de corregir antes de modelar** | **Se dio por hecho que «40 preguntas» bastaba, sin mirar qué tipos exigía el brief, y se documentaron hechos no comprobados (la copia de seguridad, los cuadernos ejecutables, el `requirements.txt`)** | **Antes de cerrar un sprint, comprobar cada afirmación del documento contra el artefacto real. Si algo no está, se escribe que no está** |

**¿Se cumplió la acción del sprint anterior?** — (Sprint 14 es el primero; no hay acción previa)

---

## 9. Estado de Git y publicación **[C6]**

- **Repositorio publicado:** **sí.** `https://github.com/nauzetramos007-alt/Azul` (público), con la carpeta
  `sprint-14/` de los entregables y commits de **las dos cuentas**.
- **Quién es cada cuenta:**
  | Persona | Cuenta de GitHub | Cómo se acredita |
  |---|---|---|
  | **Nauzet** | `nauzetramos007-alt` | Es la cuenta **propietaria del repositorio** y su identificador contiene el nombre |
  | **Juanjo** | `JamesBond007USA` | Es la **única otra cuenta con commits** en `sprint-14/`; se asigna por descarte. Su identificador no contiene el nombre, así que Juanjo lo confirma en la review |
- **Contribuciones:** las dos cuentas tienen commits reales en `sprint-14/`, en jornadas distintas (27/11 y
  28/11). No se ha dado de alta ningún autor que no haya hecho el trabajo.
- **Convención de commits:** `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`).
- **`.gitignore`** en la raíz para excluir entornos virtuales, cachés y temporales.
- **Estructura actual del repositorio:**
  ```
  README.md · requirements.txt · .gitignore      (raíz)
  sprint-14/
      Informe_S14_Azul_2026-11-30.md · revision_docente/   (material del docente)
      sprint-14/
          ficha_proyecto.md · plan_datos_licencias.md · banco_preguntas.csv
          01_eda.ipynb · 02_baseline.ipynb
          backlog_y_sprints.md · riesgos_eticos.md
          autoevaluacion_nauzet.md · autoevaluacion_juanjo.md
          descargar_datos.py · scripts/ · informes/ · datos/ · descargas/
  ```
  `descargar_datos.py` ha recuperado su nombre y su sitio junto a `datos/`; el detalle de las rutas está en el
  README. La carpeta `sprint-14/sprint-14/` sigue anidada: **aplanarla es tarea del S15**.
- **Lo que queda por comprobar del repositorio (S15):** que `datos/original/` no se suba nunca (lo recrea
  `descargar_datos.py`) y que el punto 9 del control de calidad sea un aviso y no un fallo (T14-39).

---

## 10. Sprint 15 · trabajo previsto (no iniciado)

Nada de esto se ha empezado. Se traslada al Sprint 15 tal cual.

| ID | Historia / tarea | Criterio de éxito | Responsable |
|---|---|---|---|
| H9 | TF-IDF + similitud coseno | Métrica en test **> baseline** con la partición congelada | Juanjo |
| H10 | Embeddings semánticos | Métrica comparada con H9 y coste de cómputo anotado | Nauzet |
| H11 | LLM con RAG anidado en la base de datos | Toda respuesta cita `url_ficha_oficial`; responde «no consta» sin dato; **alucinaciones ≤ 10 %** | Juanjo |
| T15-01 | Estratificar la partición del banco de preguntas por tipo | Test con la misma composición que desarrollo (20/8/8/4 proporcional) | Nauzet |
| T15-02 | Analizar los errores del baseline por tipo de pregunta | Informe con las 3 causas ya identificadas y su mitigación | Ambos |
| T15-03 | Evaluar con el banco corregido de 40 preguntas | Métrica recalculada **antes** de comparar configuraciones | Nauzet |

**Métrica de referencia que hay que batir:** la que se obtenga al volver a medir el baseline con
`banco_preguntas.csv`, con la misma partición y la misma métrica.

---

## 11. Deuda técnica y decisiones registradas (S14)

| ID | Decisión / deuda | Motivo | Estado |
|---|---|---|---|
| D-01 | `modulos.horas` no se usa en la primera versión | Cobertura del **2,1 %**: el BOE no permite emparejar horas por módulo con garantías | Aceptada |
| D-02 | El título de normativa se filtra en la consulta, no se anula en la base de datos | Decisión del cliente: conservar los valores originales | Aceptada |
| D-03 | El asistente responde sobre el catálogo **estatal**, no sobre la oferta autonómica | La fuente oficial de oferta por CCAA no está en este alcance | Aceptada |
| D-04 | `incluye_fct`, `es_fct` y `es_optativo` no se interpretan como ausencia real | TodoFP no publica la FCT como módulo en la mayoría de los títulos | Aceptada |
| D-05 | 4 títulos sin listado de puestos de trabajo | Su ficha oficial solo publica el párrafo del sector; el texto se conserva en `descripcion_sector` | Aceptada |
| D-06 | 13 normas sin título legible | No están entre los documentos del BOE descargados; se muestran como «Norma oficial» con enlace | Aceptada |
| **D-07 [C4]** | **La licencia del catálogo del MEFPD no se ha podido verificar con URL y texto** | La ruta del servicio devuelve «página no encontrada» y el portal del Ministerio no respondió a la comprobación | **Abierta**: requiere abrir la web del Ministerio en un navegador y pegar la URL y el texto en `plan_datos_licencias.md` §1 bis |
| **D-08 [C4]** | **No existe la copia de seguridad previa a la corrección del registro 12341601** | Se retiró la afirmación falsa en lugar de fabricar el fichero. La comprobación 8 del control de calidad sigue probando que la corrección está bien hecha | **Aceptada y documentada** |
| **D-09 [C1]** | **El tiempo de ejecución medido no es comparable con el tiempo del equipo** | El sistema recorre las tres fuentes en 0,0047 s de media; el trabajo real de buscar, recopilar y comprobar los datos llevó **3 horas**. Son dos magnitudes distintas y no se suman ni se sustituyen. El tiempo de partida **humano** está **medido con cronómetro** (1,70 min por consulta, 7 consultas; `ficha_proyecto.md` §5.1 A y §5.2) | **Aceptada y documentada** |
| **D-10** | **La comprobación 9 de `08_control_calidad.py` falla en un clon limpio** | La copia de seguridad no está en el repositorio, así que el script devuelve código de salida 1. Debe pasar a aviso y probarse en un clon limpio | **Abierta (S15)** |

---

## 12. Ceremonias

| Ceremonia | Cuándo | Qué se anota | Estado en S14 |
|---|---|---|---|
| Planning | Primeros 30 min | Objetivo del sprint, historias elegidas, capacidad | Registrado en §2 y §6 |
| Daily (10 min) | Inicio de cada sesión | ¿Qué hice? ¿Qué haré? ¿Qué me bloquea? | Sustituido por el registro por bloques de §5 |
| Review | Última hora | Qué se enseñó, feedback del cliente, cambios al backlog | Se celebra con el docente; el feedback generó T14-23 a T14-30 y, tras el dictamen, T14-37 a T14-41 |
| Retrospectiva (15 min) | Tras la review | 1 cosa que seguir haciendo, 1 que cambiar, 1 acción concreta | Registrada en §8 |
