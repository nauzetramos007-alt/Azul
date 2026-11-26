# Backlog, objetivos por sprint y evidencias Scrum

**Proyecto:** Asistente de orientación sobre Formación Profesional (base documental oficial) · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Product Owner:** el docente · **Scrum Master (S14):** Nauzet (rota cada sprint)

> Requisito R9: tablero, backlog, planning / review / retro de cada sprint. El tablero se carga con **una tarjeta por historia** y se mantiene al día; se enseña en la *review*. La *review* y la *retro* no se suben.

## 1. Formato de historia de usuario

> **Como** [rol] **quiero** [acción / resultado] **para** [beneficio].
> **Criterios de aceptación:** ① … ② … ③ … · **Estimación:** S / M / L · **Responsable:** ___ · **Sprint:** 14 / 15 / 16 / 17

**Convención del equipo.** Las dos personas participan en **todas** las historias; la columna «Responsable» indica **quién lidera** cada historia, no quién la hace solo. De cada entrega, una parte la revisa **quien no la escribió**.

**Estimación:** S ≈ media jornada · M ≈ una jornada · L ≈ dos jornadas o más.

## 2. Backlog inicial (15 historias)

| ID | Historia | Criterios de aceptación | Tam. | Sprint | Responsable (lidera) | Estado |
|---|---|---|---|---|---|---|
| **H1** | Como **cliente** quiero una pregunta de negocio con decisión y métrica claras para saber qué tiene que hacer el asistente y cómo lo evaluaremos | ① La pregunta cabe en una frase y fija que el asistente **cita la fuente o dice que no lo sabe** ② La ficha incluye decisión, «qué pasa hoy sin el asistente» y las dos métricas ③ Un compañero que no la escribió la lee como cliente | S | 14 | Ambos (Scrum Master) | **Hecho** |
| **H2** | Como **responsable de datos** quiero un plan de datos con las licencias de TodoFP, BOE y del catálogo ministerial para poder usar la documentación sin riesgo legal | ① Cada fuente con enlace, condiciones de reutilización **leídas en la web** y transcripción literal del texto legal ② Diccionario de los 31 campos ③ Linaje completo con hashes y fecha de consulta | S | 14 | Ambos (responsable de datos) | **Hecho** |
| **H3** | Como **equipo** quiero scripts que descarguen el catálogo oficial y las fichas de TodoFP de forma repetible para que otra persona obtenga los mismos datos | ① `scripts/00`…`02` funcionan desde cero con tres órdenes ② Usan caché local y respetan `robots.txt` ③ Guardan un manifiesto con URL, bytes y SHA-256 de cada documento | M | 14 | Ambos (responsable técnico) | **Hecho** |
| **H4** | Como **responsable de datos** quiero verificar cada título contra su real decreto en el BOE para dejar de fiarme de una sola fuente | ① Cada registro con `URL_normativa` y referencia BOE-A ② Extracción por **título concreto** aunque el real decreto regule varios ③ Los títulos no localizados quedan como incidencia, **no se rellenan con otro** | L | 14 | Ambos (responsable de datos) | **Hecho** |
| **H5** | Como **equipo** quiero un catálogo auditado con trazabilidad campo a campo para que el asistente pueda citar de dónde sale cada dato | ① Campos `Estado_verificacion`, `Campos_verificados`, `Fuente_por_campo`, `Estado_vigencia` y `Fecha_consulta` ② El catálogo en CSV con el mismo contenido que las exportaciones que genera el script ③ Los campos no confirmados quedan **vacíos** y explicados en el informe de auditoría | M | 14 | Ambos (responsable técnico) | **Hecho** |
| **H6** | Como **cliente** quiero saber qué información **falta** en el catálogo para no prometer lo que no puedo responder | ① EDA con cobertura de campos por grado y familia ② Sesgos declarados (LOGSE, títulos nuevos, información autonómica ausente) ③ Informe de calidad con la acción tomada en cada hallazgo | M | 14 | Ambos (responsable de datos) | **Hecho** |
| **H7** | Como **equipo** quiero un baseline de búsqueda por palabras clave medido con el banco de 40 preguntas para tener un suelo con el que comparar al asistente | ① Banco de 40 preguntas escrito **antes** (20 directas, 8 de varias fuentes, 8 sin respuesta, 4 de engaño) ② Métrica y umbral de abstención fijados antes de medir ③ Resultados por tipo de pregunta y lista de fallos | M | 14 | Ambos (responsable técnico) | **Hecho** |
| **H8** | Como **responsable de IA responsable** quiero un registro de riesgos y la clasificación RGPD / AI Act para no cruzar la frontera de la alta regulación sin darme cuenta | ① Checklist A1-A6 con evidencia ② Clasificación justificada sobre el uso previsto ③ **≥ 5 riesgos específicos** con medida y responsable, y los altos enlazados a historias | M | 14 | Ambos (IA responsable) | **Hecho** |
| **H9** | Como **equipo** quiero un README que permita reproducir la base documental y el baseline para cumplir el criterio de reproducibilidad | ① Otra persona llega al mismo resultado siguiendo solo el README ② Versión de Python, semilla y tiempos ③ `requirements.txt` con versiones exactas | S | 14 | Ambos (Scrum Master) | **Hecho** |
| **H10** | Como **equipo** quiero comparar al menos tres enfoques de recuperación/generación para elegir con datos y no por moda | ① Registro con configuración, prompt y métricas de cada prueba ② Mismo banco de 40 preguntas y mismo umbral de abstención ③ Un candidato elegido con justificación de coste, latencia y fiabilidad | L | 15 | Ambos (responsable técnico) | Por hacer |
| **H11** | Como **cliente** quiero un asistente con RAG que responda **citando el documento** y se calle cuando no lo sabe | ① Cada respuesta con cita verificable a la ficha o al real decreto ② Respuesta «no consta» cuando el fragmento no contiene la respuesta ③ Cero respuestas inventadas en el banco de preguntas sin respuesta | L | 15 | Ambos (responsable técnico) | Por hacer |
| **H12** | Como **equipo** quiero una evaluación automática con LLM como juez **contrastada a mano** para no fiarme del juez sin comprobarlo | ① Juez automático con la misma rúbrica que la revisión manual ② Acuerdo juez-persona medido sobre una muestra del 25 % ③ Informe de desacuerdos con ejemplos | M | 15 | Ambos (IA responsable) | Por hacer |
| **H13** | Como **responsable de IA responsable** quiero medir aciertos **por familia y por tipo de pregunta** y analizar los fallos para saber dónde no fiarme | ① Tabla de aciertos por familia, grado y tipo ② Análisis de los fallos con el fragmento recuperado ③ Medida de mitigación aplicada y **evaluada** | M | 16 | Ambos (IA responsable) | Por hacer |
| **H14** | Como **orientador** quiero probar el asistente en un demostrador con aviso de IA y citas visibles para decidir si me sirve | ① Streamlit estable con pregunta libre ② Cita y enlace en todas las respuestas y aviso de que es una IA ③ Pruebas automáticas y plan B en vídeo de 90 s | L | 16 | Ambos (responsable técnico) | Por hacer |
| **H15** | Como **cliente** quiero una memoria técnica, una *model card* y una defensa de 12 diapositivas para poder evaluar y replicar el trabajo | ① Memoria de 10-15 páginas autocontenida ② *Model card* con usos previstos, límites y métricas ③ Ensayo general hecho y **las dos personas** presentan y responden | M | 17 | Ambos (Scrum Master) | Por hacer |

**Enlaces entre riesgos y mitigaciones:** R-01 → H7, H11, H12, H13 · R-02 → H4, H5, H13 · R-03 → H6, H13 · R-04 → H8, H14 · R-05 → H9, H14 · R-06 → H7, H13 · R-07 → H3, H4, H5 · R-08 → H14. Detalle en `riesgos_eticos.md`.

## 3. Objetivo de cada sprint (Sprint Goal)

| Sprint | Duración | Objetivo (una frase medible) | Hito |
|---|---|---|---|
| **14** | 3 días | Pregunta con métrica, base documental de **214 registros verificados con trazabilidad**, banco de **40 preguntas** y **baseline de recuperación medido**, con ≥ 5 riesgos y repositorio reproducible | día 1 brief y ficha · día 2 go / no-go · día 3 entrega |
| **15** | 3 días | **Al menos tres enfoques comparados** (palabras clave, *embeddings* y LLM con RAG) con el mismo banco de preguntas, y **un candidato que supere el baseline** citando siempre la fuente | último día: modelo candidato |
| **16** | 3 días | Banco de preguntas mirado **una sola vez**, análisis de invenciones y de fallos por familia, demostrador con pruebas y memoria congelada | último día, 14:30: congelación |
| **17** | 2 días | Defensa de **12 diapositivas** con demo estable (o vídeo de plan B), ensayo general hecho y **las dos personas** presentando y respondiendo | día 1 ensayo · día 2 defensa |

## 4. Ceremonias (dentro de las horas del sprint)

| Ceremonia | Cuándo | Qué se anota |
|---|---|---|
| **Planning** | Primeros 30 min | Objetivo del sprint, historias elegidas, capacidad (2 personas × 3 jornadas) y quién lidera cada historia |
| **Daily (10 min)** | Inicio de cada sesión | ¿Qué hice? ¿Qué haré? ¿Qué me bloquea? |
| **Review** | Última hora | Qué se enseña (script y cuadernos ejecutados, no capturas), *feedback* del cliente y cambios al backlog |
| **Retrospectiva (15 min)** | Tras la review | 1 cosa que seguir haciendo, 1 que cambiar y 1 acción concreta con responsable |

## 5. Retrospectivas (una fila por sprint)

| Sprint | Qué fue bien | Qué mejorar | **Acción concreta acordada** | ¿Se cumplió la anterior? |
|---|---|---|---|---|
| **14** | Cruzar el catálogo con **dos fuentes oficiales distintas** (catálogo del MEFPD y TodoFP) destapó 15 títulos que faltaban y 4 que no son LOE. Los scripts con caché permitieron repetir la verificación sin volver a descargar 200 documentos. Dejar los campos vacíos en vez de rellenarlos evitó inventar modalidades y horarios autonómicos. | Se perdió tiempo al principio intentando extraer datos del PDF del catálogo ministerial, que es una imagen con poco texto. Y el primer intento de lectura del BOE cogía el **primer** título del real decreto en vez del que tocaba: un fallo que habría metido datos equivocados con aspecto de verificados. | **Acción 1:** antes de extraer datos de un documento, comprobar **de qué título** es la sección, con una prueba sobre un real decreto que regule varios títulos. **Acción 2:** ninguna cifra entra en el catálogo sin una comprobación automática que la compare con una segunda fuente. Responsable: ambos. | — |
| 15 | | | | *(se comprueba en la retro del S15)* |
| 16 | | | | *(se comprueba en la retro del S16)* |

> **Nota de honestidad:** la retro recoge hechos del sprint, no impresiones personales. Las valoraciones individuales están en `autoevaluacion_nauzet.md` y `autoevaluacion_juanjo.md`, donde las puntuaciones que solo puede poner cada persona quedan marcadas como pendientes.
