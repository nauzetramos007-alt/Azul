# Backlog, Sprint Backlog y evidencias Scrum

**Proyecto:** Asistente de FP · **Equipo:** AZUL (Nauzet, Juanjo) · **Product Owner:** el docente ·
**Scrum Master (S14):** Nauzet · **Estado:** Sprint 14 cerrado (pendiente el visto bueno del docente)

> Requisito R9: tablero, backlog, planning / review / retro de cada sprint.
> Este documento es el **registro oficial del tablero**. Cada tarea remite a un archivo verificable
> del repositorio, de modo que el estado se puede comprobar sin depender de capturas de pantalla.

## 1. Formato de historia de usuario

> **Como** [rol] **quiero** [acción / resultado] **para** [beneficio].
> **Criterios de aceptación:** ① … ② … · **Estimación:** S / M / L · **Responsable:** ___ · **Sprint:** 14 / 15 / 16 / 17

**Convención de estado:** `Hecha` (criterios verificados) · `Hecha (corregida)` (se entregó y después se
detectó y corrigió un defecto) · `En curso` · `Pendiente` (no iniciada).

## 2. Product Backlog (15 historias)

| ID | Historia | Criterios de aceptación | Tam. | Sprint | Responsable | Estado |
|---|---|---|---|---|---|---|
| H1 | Como responsable de datos quiero un inventario **oficial y completo** de los títulos de Grado D y E para no trabajar sobre datos parciales | ① 185 títulos D + 38 E con código del catálogo del Ministerio ② 0 registros de grados A/B/C ③ cobertura 100 % frente al catálogo | L | 14 | Nauzet | **Hecha** |
| H2 | Como equipo quiero documentar **fuente y licencia** de cada conjunto para poder reutilizarlo legalmente | ① 4 fuentes con enlace, licencia y fecha ② ninguna sin licencia clara ③ atribución redactada | S | 14 | Nauzet | **Hecha** |
| H3 | Como usuario quiero que cada dato del asistente **se pueda verificar** en la fuente oficial | ① cada título enlaza a su ficha oficial ② 223/223 con `url_ficha_oficial` ③ cada norma con enlace al BOE | M | 14 | Juanjo | **Hecha** |
| H4 | Como equipo queremos un **EDA** del catálogo para conocer su forma y sus huecos antes de modelar | ① distribución por grado, nivel y familia ② completitud por campo ③ ≥3 gráficos que respondan a la pregunta | M | 14 | Nauzet | **Hecha** |
| H5 | Como responsable de datos quiero un **informe de calidad** con nulos, duplicados, sesgos y linaje para no ocultar limitaciones | ① nulos y duplicados contados con su denominador ② sesgo de muestreo identificado ③ cada hallazgo con acción tomada | M | 14 | Nauzet | **Hecha** |
| H6 | Como cliente quiero saber **qué campos** usará el asistente antes de que se construya | ① inventario de campos con cobertura ② clasificación en imprescindible / recomendado / opcional ③ aprobación escrita del cliente | M | 14 | Juanjo | **Hecha** |
| H7 | Como equipo queremos un **baseline con métrica definida antes de ver resultados** para poder comparar después | ① métrica y partición escritas antes ② baseline ejecutado de arriba abajo ③ métrica calculada sobre el test | M | 14 | Juanjo | **Hecha** |
| H8 | Como equipo queremos un **banco de preguntas** con respuesta verificada para medir el asistente | ① 40 preguntas tipificadas ② respuesta esperada trazable a la base de datos ③ partición 24/16 fijada | M | 14 | Nauzet | **Hecha** |
| H9 | Como equipo queremos un **TF-IDF** con similitud coseno como primer modelo real | ① vectorización ajustada solo con desarrollo ② métrica en test ≥ baseline ③ errores analizados | L | 15 | Juanjo | Pendiente |
| H10 | Como equipo queremos **embeddings semánticos** para consultas con sinónimos y lenguaje natural | ① índice de vectores construido ② métrica en test comparada ③ coste de cómputo anotado | L | 15 | Nauzet | Pendiente |
| H11 | Como cliente quiero un **LLM con RAG anclado en la base de datos** que cite la fuente | ① toda respuesta cita `url_ficha_oficial` ② responde «no consta» si el dato no existe ③ 0 respuestas sin respaldo | L | 15 | Juanjo | Pendiente |
| H12 | Como responsable de IA responsable quiero **medir el rendimiento por subgrupo** para detectar sesgos | ① métrica por grado y por familia ② familias con menos títulos identificadas ③ conclusión escrita | M | 16 | Nauzet | Pendiente |
| H13 | Como usuario quiero un **demostrador estable** que responda en lenguaje natural | ① Streamlit funcionando ② 3 consultas de ejemplo documentadas ③ plan B en vídeo | L | 16 | Juanjo | Pendiente |
| H14 | Como cliente quiero una **memoria técnica** que explique datos, método y límites | ① 10-15 páginas ② limitaciones declaradas ③ fuentes citadas | L | 16 | Nauzet | Pendiente |
| H15 | Como equipo queremos una **defensa** de máximo 12 diapositivas con reparto de preguntas | ① ensayo general hecho ② todas las personas hablan ③ preguntas repartidas | M | 17 | Ambos | Pendiente |

**Reparto por sprint:** S14 → 8 historias (H1-H8), **todas cerradas** · S15 → 3 (H9-H11) · S16 → 3 (H12-H14) · S17 → 1 (H15).

## 3. Sprint 14 · Sprint Backlog: tareas y subtareas

Desglose real del trabajo ejecutado. Cada tarea indica el artefacto que la prueba.

### 3.1 · H1 · Inventario oficial completo (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-01 Auditoría de las soluciones anteriores | Auditar `S14`, `Solucion_S14_FP` y `Solucion_S14_FP_3`; comparar ambas soluciones; identificar errores | **Hecha** | Ambas soluciones resultaron **idénticas** (mismo SHA-256) y con **214 títulos** |
| T14-02 Localizar la fuente oficial | Probar TodoFP, BOE y la API del Catálogo Nacional de Ofertas | **Hecha** | API `wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/` · PDF de grados D y E (ed. 2026) |
| T14-03 Descarga reproducible | Escribir `descargar_datos.py` reanudable; conservar originales sin modificar | **Hecha** | `descargar_datos.py` · 238 fichas TodoFP · 361 reales decretos · 3 catálogos PDF |
| T14-04 Extracción del catálogo | Extraer 185 títulos D + 38 E con código, familia y nivel | **Hecha** | `scripts/01_extraer_catalogo.py` → `catalogo_oficial_registros.csv` |
| T14-05 Modelo relacional y carga | Diseñar 10 tablas con PK, FK, índices y trazabilidad; poblar la base | **Hecha** | `scripts/04_construir_db.py` → `asistente_fp.sqlite` |

### 3.2 · H2 · Fuentes y licencias (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-06 Documentar las 4 fuentes | Organismo, URL, formato, fecha de consulta, licencia, cobertura y limitaciones | **Hecha** | `plan_datos_licencias.md` §1 |
| T14-07 Redactar la atribución | Cita lista para la memoria | **Hecha** | `plan_datos_licencias.md` §7 |

### 3.3 · H3 · Trazabilidad (Juanjo)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-08 Enlace a la ficha oficial | Cada título con su `url_ficha_oficial` | **Hecha** | 223/223 títulos |
| T14-09 Normativa enlazada | Título, número y fecha desde el `<title>` del BOE | **Hecha** | 187/200 normas con título legible; 178 con fecha |
| T14-10 Regla de presentación | Nunca mostrar una URL como título de una disposición | **Hecha** | `scripts/08_control_calidad.py` comprueba que 0 de 200 lo harían |

### 3.4 · H4 · EDA (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-11 Cuaderno EDA | Distribución por grado, nivel y familia; duración; módulos; completitud; calidad; acceso a especializaciones; continuación | **Hecha** | `01_eda.ipynb` · 13 celdas · 5 gráficos · ejecuta sin errores |
| T14-12 Huella del conjunto | SHA-256 del conjunto de títulos para poder comparar ejecuciones | **Hecha** | Calculada en `01_eda.ipynb` §8 |

### 3.5 · H5 · Calidad del dato (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-13 Validación automática | Recuentos, duplicados, nulos, integridad, exclusiones y cobertura | **Hecha** | `scripts/05_validar_db.py` → `validacion_resultados.json` |
| T14-14 Informe de calidad | Redactar hallazgos y acciones por campo | **Hecha** | `informes/informe_calidad_datos.md` |
| T14-15 Control de calidad | 9 comprobaciones de cierre | **Hecha** | `scripts/08_control_calidad.py` → «TODAS LAS COMPROBACIONES SUPERADAS» |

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
| T14-20 Evaluar | Desarrollo y test, una sola vez | **Hecha** | **17/24 (70,8 %)** · **9/16 (56,2 %)** |

### 3.8 · H8 · Banco de preguntas (Nauzet)

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-21 Redactar el banco | 40 preguntas de 6 tipos con respuesta única verificable | **Hecha** | `02_baseline.ipynb` §3 |
| T14-22 Partición | 24 desarrollo / 16 test, fijada antes de medir | **Hecha** | `02_baseline.ipynb` §3.2 |

### 3.9 · Correcciones posteriores a la primera entrega

Estas tareas **no estaban previstas** en el planning: nacen de la auditoría del cliente y se cerraron
dentro del Sprint 14.

| Tarea | Defecto detectado | Corrección aplicada | Estado | Evidencia |
|---|---|---|---|---|
| T14-23 | `12341601` (Carpintería y mueble, FP Básica) apuntaba a la ficha de Grado Medio | Emparejamiento entre catálogo y ficha consciente del nivel | **Hecha** | Diff: solo cambió ese registro |
| T14-24 | Faltaban módulos en **78 títulos** (~207 módulos): el parser descartaba los nombres sin punto final | Parser de TodoFP corregido | **Hecha** | Módulos 1 506 → 1 586 |
| T14-25 | La frase del sector se mezclaba con los puestos de trabajo en **202 títulos** | Campo nuevo `descripcion_sector`; ambos contenidos conservados | **Hecha** | 215 títulos con descripción de sector |
| T14-26 | Coletilla administrativa en la competencia general de **7 cursos de especialización** | Filtro en la extracción; competencia íntegra | **Hecha** | Texto idéntico al oficial en los 7 |
| T14-27 | **4 códigos de módulo duplicados** por diferencias de grafía | Unificación por código conservando ambas grafías | **Hecha** | 0 códigos repetidos; `denominaciones_alternativas` |
| T14-28 | `normativas.titulo` contenía una URL en **166 de 200** normas | Título, número y fecha recuperados del `<title>` del BOE | **Hecha** | 187/200 con título legible; 178 con fecha |
| T14-29 | `12240704` tenía 9 módulos de una ficha LOGSE que comparte slug con la LOE | Se impide enlazar fichas LOGSE por el respaldo de URL | **Hecha** | 25 → 16 módulos; solo cambió ese título |
| T14-30 | Los informes y cuadernos conservaban cifras anteriores a las correcciones | Regenerar informes y cuadernos con la base definitiva | **Hecha** | 0 cifras obsoletas en los entregables |

### 3.10 · Documentación y preparación de la entrega

| Tarea | Subtareas | Estado | Evidencia |
|---|---|---|---|
| T14-31 | Ficha de proyecto, plan de datos, registro de riesgos | **Hecha** | `ficha_proyecto.md` · `plan_datos_licencias.md` · `riesgos_eticos.md` |
| T14-32 | README y `requirements.txt` | **Hecha** | Raíz del repositorio |
| T14-33 | Autoevaluaciones individuales | **Hecha** | `autoevaluacion_nauzet.md` · `autoevaluacion_juanjo.md` |
| T14-34 | Documento de entrega del sprint | **Hecha** | `entrega_sprint14.md` |
| T14-35 | Preparación de Git y `.gitignore` | **Hecha** | `.gitignore` en la raíz; repositorio **no** inicializado (ver §9) |
| T14-36 | Paquete comprimido verificado | **Hecha** | `Solucion_S14_FP_OK_entrega.zip` |

## 4. Estado del tablero al cierre del Sprint 14

| Columna | Contenido |
|---|---|
| **Hecho / Done** | H1-H8 (8 historias) · T14-01 a T14-36 (36 tareas) |
| **En curso** | — (ninguna) |
| **Pendiente en S14** | — (ninguna tarea de documentación ni de seguimiento) |
| **Bloqueado externo** | Visto bueno del docente (GO / NO-GO) — única excepción que no depende del equipo |
| **Backlog S15** | H9, H10, H11 (+ deuda técnica D-01 a D-04) |

## 5. Seguimiento del Sprint 14 · registro de avance

El sprint se planificó en 3 jornadas (26, 27 y 30 de noviembre). El registro se hace por **bloque de
trabajo cerrado**, no por reunión diaria, porque el equipo ha trabajado por entregables verificables.

| Fase | Qué se hizo | Resultado verificable |
|---|---|---|
| 1 · Auditoría | Revisar las dos soluciones anteriores y localizar la fuente oficial | Se detectó que eran idénticas y que faltaban 9 cursos de especialización |
| 2 · Fuentes | Descargar y conservar catálogo, fichas y reales decretos | 238 fichas + 361 decretos + 3 catálogos |
| 3 · Base de datos | Extraer, construir y validar | 223 títulos · cobertura 100 % frente al catálogo |
| 4 · Campos | Inventariar campos y obtener la aprobación del cliente | 65 campos clasificados en grupos A / B / C |
| 5 · EDA y baseline | Analizar los datos y medir el punto de partida | 17/24 desarrollo · 9/16 test |
| 6 · Auditoría del cliente | Revisar campos y relaciones | 5 defectos identificados y corregidos (T14-23 a T14-30) |
| 7 · Cierre documental | Informes, autoevaluaciones, entrega y paquete | Todos los entregables presentes |

## 6. Objetivo de cada sprint (Sprint Goal)

| Sprint | Duración | Objetivo (una frase medible) | Hito | Resultado |
|---|---|---|---|---|
| 14 | 3 días | Tener la base de datos oficial de grados D y E (223 títulos, 100 % del catálogo) verificada, con inventario de campos aprobado y un baseline con métrica medida sobre 16 preguntas de test | día 1 brief y ficha · día 2 go / no-go | **Cumplido** (el GO del docente queda pendiente) |
| 15 | 3 días | Un modelo candidato (TF-IDF o embeddings) que **supere el baseline** en el conjunto de test con la métrica congelada en S14 | último día: modelo candidato | Por iniciar |
| 16 | 3 días | Demostrador con RAG que cite siempre la fuente y responda «no consta» cuando no haya dato, más evaluación por subgrupos | último día, 14:30: congelación | Por iniciar |
| 17 | 2 días | Defensa ensayada con reparto de preguntas y memoria cerrada | día 1 ensayo · día 2 defensa | Por iniciar |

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

**Resultado del baseline:** 17/24 (70,8 %) en desarrollo · **9/16 (56,2 %) en test**, por debajo del
umbral del 80 % fijado en la ficha. Es el punto de partida que deben batir los modelos de S15.

**Cumplimiento de los criterios de la entrega:**

| Requisito | Estado |
|---|---|
| Brief y pregunta de negocio | ✅ `ficha_proyecto.md` §2-3 |
| Ficha del proyecto | ✅ Entregada (GO del docente **pendiente**) |
| Equipo y roles | ✅ `ficha_proyecto.md` §1 |
| Datos con fuente y licencia | ✅ `plan_datos_licencias.md` |
| Métrica de éxito | ✅ Ficha §5 |
| EDA básico | ✅ `01_eda.ipynb` |
| Baseline con su métrica | ✅ `02_baseline.ipynb` |
| Riesgos en la ficha | ✅ Ficha §8 |
| Informe de calidad del dato | ✅ `01_eda.ipynb` §11 y plan de datos §3 |
| Métrica y partición antes de resultados | ✅ Congeladas en `02_baseline.ipynb` §1 |
| Backlog y objetivos | ✅ Este documento |
| Plan ético (≥ 5 riesgos) | ✅ `riesgos_eticos.md` (7 riesgos) |
| Repositorio con README y `requirements.txt` | ✅ Presentes · commits **pendientes** (ver §9) |
| Uso de IA documentado | ✅ README §7 |
| Autoevaluaciones | ✅ Una por persona |

## 8. Retrospectiva del Sprint 14

> Registro basado en hechos documentados durante el sprint. Se confirma en la review.

| Qué fue bien | Qué mejorar | Acción concreta acordada |
|---|---|---|
| Encontrar la API del Catálogo Nacional de Ofertas permitió pasar de 214 a 223 títulos y detectar los 9 cursos de especialización que faltaban | Se dieron por buenas cifras con denominadores distintos (campos de 223 títulos frente a 1 586 módulos) | **Toda cifra del proyecto lleva su denominador explícito** (nº de títulos, de módulos, de normas o de relaciones); revisarlo antes de cada entrega |
| La base de datos quedó con trazabilidad completa: cada título apunta a su ficha oficial y cada norma a su documento del BOE | El parser de módulos descartaba en silencio los nombres sin punto final, y se detectó **después** de la primera entrega | **Comparar cada extracción contra la fuente en la misma iteración**, no en una auditoría posterior |
| El control automático (`08_control_calidad.py`) permitió corregir sin romper nada: cada cambio se verificó con un diff contra la copia de seguridad | Se aceptaron cifras de cobertura sin comprobar el contenido real (el campo `titulo` de normativa tenía URLs) | **Comprobar el contenido, no solo que el campo esté relleno**, antes de publicar una cobertura |
| El baseline se midió con métrica y partición congeladas antes de ver resultados | El reparto aleatorio dejó un test más difícil que el desarrollo (50 % frente a 67 % en la primera medición) | **Estratificar la partición por tipo de pregunta** en S15 |

**¿Se cumplió la acción del sprint anterior?** — (Sprint 14 es el primero; no hay acción previa)

## 9. Estado de Git y publicación

- **Repositorio local:** **no inicializado**. `git` está disponible en la máquina, pero **no hay
  identidad configurada** (`user.name` y `user.email` vacíos).
- **Decisión tomada:** no crear commits. Un historial con autores o fechas inventadas sería una
  evidencia falsa. El procedimiento exacto para publicar está en `entrega_sprint14.md` §12 y en el
  README §4.
- **`.gitignore`** preparado en la raíz para excluir entornos virtuales, cachés, temporales y las
  copias de seguridad de la base de datos.

## 10. Sprint 15 · trabajo previsto (no iniciado)

Nada de esto se ha empezado. Se traslada al Sprint 15 tal cual.

| ID | Historia / tarea | Criterio de éxito | Responsable |
|---|---|---|---|
| H9 | TF-IDF + similitud coseno | Métrica en test **> 9/16 (56,2 %)** con la partición congelada | Juanjo |
| H10 | Embeddings semánticos | Métrica comparada con H9 y coste de cómputo anotado | Nauzet |
| H11 | LLM con RAG anidado en la base de datos | Toda respuesta cita `url_ficha_oficial`; responde «no consta» sin dato | Juanjo |
| T15-01 | Estratificar la partición del banco de preguntas por tipo | Test con la misma composición que desarrollo | Nauzet |
| T15-02 | Analizar los errores del baseline por tipo de pregunta | Informe con las 3 causas ya identificadas y su mitigación | Ambos |
| T15-03 | Ampliar el banco de preguntas si se necesita más potencia estadística | ≥ 60 preguntas con la partición recalculada **antes** de medir | Nauzet |

**Métrica de referencia que hay que batir:** 9/16 en test (56,2 %), con la misma partición y la misma métrica.

## 11. Deuda técnica y decisiones registradas (S14)

| ID | Decisión / deuda | Motivo | Estado |
|---|---|---|---|
| D-01 | `modulos.horas` no se usa en la primera versión | Cobertura del **2,1 %**: el BOE no permite emparejar horas por módulo con garantías | Aceptada |
| D-02 | El título de normativa se filtra en la consulta, no se anula en la base de datos | Decisión del cliente: conservar los valores originales | Aceptada |
| D-03 | El asistente responde sobre el catálogo **estatal**, no sobre la oferta autonómica | La fuente oficial de oferta por CCAA no está en este alcance | Aceptada |
| D-04 | `incluye_fct`, `es_fct` y `es_optativo` no se interpretan como ausencia real | TodoFP no publica la FCT como módulo en la mayoría de los títulos | Aceptada |
| D-05 | 4 títulos sin listado de puestos de trabajo | Su ficha oficial solo publica el párrafo del sector; el texto se conserva en `descripcion_sector` | Aceptada |
| D-06 | 13 normas sin título legible | No están entre los documentos del BOE descargados; se muestran como «Norma oficial» con enlace | Aceptada |

## 12. Ceremonias

| Ceremonia | Cuándo | Qué se anota | Estado en S14 |
|---|---|---|---|
| Planning | Primeros 30 min | Objetivo del sprint, historias elegidas, capacidad | Registrado en §2 y §6 |
| Daily (10 min) | Inicio de cada sesión | ¿Qué hice? ¿Qué haré? ¿Qué me bloquea? | Sustituido por el registro por bloques de §5 |
| Review | Última hora | Qué se enseñó, feedback del cliente, cambios al backlog | Se celebra con el docente; el feedback generó T14-23 a T14-30 |
| Retrospectiva (15 min) | Tras la review | 1 cosa que seguir haciendo, 1 que cambiar, 1 acción concreta | Registrada en §8 |
