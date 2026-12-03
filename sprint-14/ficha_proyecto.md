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

### 5.1 · Métrica de negocio y **[C5]** tiempo de partida

- **Métrica de negocio:** pasar de **3 fuentes consultadas a 1** por consulta y reducir el tiempo que tarda **una persona** en localizar un título y sus requisitos.

#### A · Prueba cronometrada del tiempo de partida humano — el que mide el objetivo del 30 %

**Estado: prueba ejecutada con cronómetro.** Los tiempos de la tabla son los que se registraron en la prueba, consulta a consulta, y están identificados el participante y el momento de la prueba.

**Qué se mide.** El tiempo desde que se lee la pregunta hasta que se ha localizado y verificado la respuesta en las fuentes oficiales, **sin usar el asistente**: catálogo oficial en PDF → ficha de TodoFP → real decreto del BOE, igual que hoy lo hace una persona.

**Reglas de la prueba**

1. Las 7 consultas se hacen **en el orden de la tabla**, sin ayuda del asistente ni de la base de datos.
2. **Un cronómetro por consulta:** arranca al terminar de leer la pregunta y para cuando la persona ha localizado la respuesta, la ha verificado en la fuente y la ha dicho en voz alta.
3. Se anota el **tiempo de cada consulta en minutos** (se recomienda anotar también los segundos) y, en el registro de resultados, **quién** hizo la prueba y la **fecha y hora**.
4. Se marca si la respuesta obtenida **coincide** con la esperada; la columna «Respuesta esperada» es la referencia y sale de la base de datos oficial.
5. Si una consulta se abandona, se anotan los minutos empleados igualmente y se marca «no encontrada».

**Las 7 consultas y sus fuentes exactas**

| Nº | Pregunta (como la haría una persona) | Banco | Dónde se busca | Respuesta esperada |
|---|---|---|---|---|
| 1 | ¿Cuál es el código oficial del ciclo de **Jardinería y floristería**? | P03 | Catálogo oficial de grados D (PDF de la API del MEFPD) | `12140103` |
| 2 | ¿Cuántas horas dura el ciclo de **Estética y belleza**? | P06 | Ficha de TodoFP · `todofp.es/que-estudiar/familias-profesionales/imagen-personal/estetica-belleza.html` | **2 000 h** |
| 3 | ¿A qué familia profesional pertenece el título de **Joyería**? | P13 | Catálogo oficial de grados D (columna de familia) | **Fabricación Mecánica** |
| 4 | ¿Qué nivel del catálogo tiene **Redes y estaciones de tratamiento de aguas**? | P17 | Catálogo oficial de grados D | **Nivel 2 (Medio)** |
| 5 | ¿Cuál es el rótulo oficial del título de **Integración social**? | P18 | Ficha de TodoFP · `todofp.es/que-estudiar/familias-profesionales/servicios-socioculturales-comunidad/integracion-social.html` | **Técnico Superior en Integración Social** |
| 6 | ¿Qué real decreto regula **Integración social** y cuántos registros de requisitos de acceso publica su ficha? | P28 | Ficha de TodoFP + real decreto en el BOE · `boe.es/buscar/doc.php?id=BOE-A-2012-10866` | **RD 1074/2012** y **14 registros** |
| 7 | ¿Cuántos módulos tiene el título de **Actividades ecuestres**? | P21 | Ficha de TodoFP · `todofp.es/que-estudiar/familias-profesionales/actividades-fisicas-deportivas/actividades-ecuestres.html` | **19 módulos** |

*Las tres fuentes del proyecto están cubiertas: 3 consultas se resuelven en el catálogo, 3 en la ficha de TodoFP y 1 exige cruzar la ficha con el real decreto del BOE. Dos de las siete son preguntas que el docente señaló para corregir (P03 y P28).*

**Registro de resultados**

| Campo | Valor |
|---|---|
| **Participante** | **Nauzet y Juanjo** |
| **Fecha y hora** | **30/11/2026, 23:06** |
| **Tiempos individuales** | 2:10 · 1:35 · 0:50 · 1:05 · 1:20 · 3:40 · 1:15 (7 valores) |
| **Respuestas correctas** | **7 de 7** |

*Las búsquedas se hicieron entre las dos personas del equipo. El registro no desglosa qué consulta hizo cada una, así que no se atribuye ninguna a título individual.*

**Tabla de toma de datos**

| N.º | Código | Consulta | Tiempo | ¿Respuesta correcta? |
|---|---|---|---|---|
| 1 | P03 | Código oficial de Jardinería y floristería | 2:10 | Sí (`12140103`) |
| 2 | P06 | Horas de Estética y belleza | 1:35 | Sí (2 000 h) |
| 3 | P13 | Familia profesional de Joyería | 0:50 | Sí (Fabricación Mecánica) |
| 4 | P17 | Nivel de Redes y estaciones de tratamiento de aguas | 1:05 | Sí (Nivel 2, Medio) |
| 5 | P18 | Rótulo oficial de Integración social | 1:20 | Sí (Técnico Superior en Integración Social) |
| 6 | P28 | Real decreto y nº de registros de requisitos de Integración social | 3:40 | Sí (RD 1074/2012 · 14 registros) |
| 7 | P21 | Nº de módulos de Actividades ecuestres | 1:15 | Sí (19 módulos) |

**Resultado de la prueba**

| Concepto | Valor |
|---|---|
| Suma de los siete tiempos | **715 s** = 11,92 min en total |
| **Media humana** = 715 / 7 | **102,1 s = 1,70 min** (1 min 42 s) |
| **Objetivo de mejora del 30 %** = media × 0,70 | **71,5 s = 1,19 min** (1 min 11 s) |
| **Respuestas correctas** | **7 de 7 (100 %)** |
| Consulta más rápida · más lenta | **50 s** (nº 3) · **220 s** (nº 6, la única que exige cruzar ficha y BOE) |
| Tiempo del sistema (§5.1 B) | **0,0047 s** |
| Comparación | la media humana es ≈ **21 700 veces** el tiempo del sistema: **99,995 %** menos en la parte de localización (condiciones distintas: ver §5.2) |

**Resultado: de 1,70 a 1,19 minutos.** Ese **1,19 min** (media × 0,70) es el objetivo de la reducción del 30 % que debe batir la configuración candidata del S15.

**Lectura.** La media real (1,70 min) ha quedado **por debajo** de la referencia previa estimada (3,37 min): la estimación era conservadora. La consulta más lenta es la nº 6, la única que obliga a cruzar la ficha de TodoFP con el real decreto del BOE, y la más rápida es la nº 3, resuelta en el catálogo.

**Referencia previa (estimación, NO medición).** Antes de diseñar esta prueba se hizo una estimación con un modelo de lectura (200 palabras/min y tiempos fijos por fuente): media **3,37 min** y objetivo **2,36 min**, con rango 2,94–3,80 min según la velocidad de lectura. Se conserva **solo como referencia** para comparar con el resultado de la prueba; **no es un cronometraje y no se usa como dato de partida**.

#### B · Datos aparte, con su nombre — **no** son el tiempo de partida humano

| Qué mide | Valor | De dónde sale |
|---|---|---|
| **Tiempo de trabajo del equipo** — buscar, recopilar y comprobar los datos en las tres fuentes | **3 horas** | Trabajo real del EQUIPO AZUL durante el Sprint 14: es el coste del trabajo ya hecho, **no** el tiempo de una consulta |
| **Tiempo de ejecución del sistema** — baseline léxico, media de las 8 consultas típicas, sobre ficheros **ya descargados** | **0,0047 s** | Cronometrado con `time.perf_counter`; lo reproduce `02_baseline.ipynb` §9. Es **tiempo de máquina** |

**Detalle de la medición del sistema** (28/11/2026, procedimiento automatizado y reproducible):

| Concepto | Valor medido |
|---|---|
| Consultas típicas | **8** (Q1–Q8, definidas en `02_baseline.ipynb` §9) |
| Recorrido cronometrado | catálogo oficial → ficha de TodoFP → real decreto del BOE |
| Método | `time.perf_counter` de alta resolución, una pasada de calentamiento previa, sobre las fuentes locales descargadas |
| Tiempos individuales | entre **0,0014 s** (Q8) y **0,0071 s** (Q3) |
| **Media obtenida** | **0,0047 s** |
| **Objetivo de ejecución = media × 0,70** | **0,0033 s** — dato de apoyo del sistema, no el criterio de la métrica de negocio (ver §5.2) |
| Tiempo de respuesta del asistente (baseline léxico) | media **0,000153 s** · objetivo = media × 0,70 = **0,000107 s** |

> **Por qué el tiempo de ejecución no sirve como objetivo de negocio.** Recorrer en 0,0047 s unos ficheros
> ya descargados no es lo que hace una persona al buscar en tres portales. El objetivo del 30 % se calcula
> sobre el **tiempo humano medido a mano** (§5.1 A); el tiempo de ejecución y las 3 horas de trabajo del
> equipo se conservan como **datos aparte y con su nombre** (§5.1 B).

### 5.2 · Medición de tiempos: criterio de aceptación
- **Reducción exigida:** **30 %** sobre el **tiempo de partida humano** medido en la prueba de §5.1 A, es decir, llegar al 70 % de esa media.
- **Línea de partida medida:** **media 1,70 min** por consulta (102,1 s) → **objetivo 1,19 min** (71,5 s). Se escribe, como pedía la corrección 5: «**de 1,70 a 1,19 minutos**».
- **Criterio de aceptación:** ese **1,19 min** es la referencia que debe batir la configuración candidata de S15, medida con el mismo procedimiento sobre las mismas consultas.
- **Comparación con el tiempo del sistema (0,0047 s) y sus condiciones.** Los **0,0047 s** son una **búsqueda local automatizada**: el programa recorre las fuentes **ya descargadas en el disco** y cronometra solo la lectura de ficheros (`time.perf_counter`, `02_baseline.ipynb` §9). El tiempo humano de §5.1 A se midió **en red, en tres portales públicos, con lectura y verificación de la respuesta**. **Las condiciones no son idénticas**: el sistema no descarga, no lee ni comprueba, y la persona sí. La media humana (102,1 s) es ≈ **21 700 veces** el tiempo del sistema (**99,995 %** menos), y esa diferencia sirve para mostrar el orden de magnitud del ahorro en la localización, no como medida del trabajo completo.
- **Dato de apoyo del sistema:** el tiempo de ejecución del baseline (0,0047 s de media sobre 8 consultas) se registra aparte en §5.1 B y se vuelve a medir con el candidato de S15 con el mismo procedimiento.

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
