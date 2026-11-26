# Ficha de proyecto (1 página) · Anexo A

**Equipo (nombre de la consultora):** EQUIPO AZUL · Nauzet y Juanjo · **Fecha:** 26/11/2026 · **Versión:** 1

> **Nota sobre la numeración del brief.** El equipo eligió el brief del **asistente de orientación sobre Formación Profesional**, que en el documento oficial [`briefs_y_rubrica.md`](../../proyecto-final/briefs_y_rubrica.md) aparece como **brief 3**. En las notas internas del equipo se le llamó a veces «brief 2»: se deja dicho aquí para que no haya confusión, y en todos los entregables se usa la **numeración oficial (brief 3)**.
>
> **Estado de la ficha:** preparada y fechada para la entrega del día 1. **La respuesta del docente (go / no-go) del 27/11 está pendiente**; no se declara ningún *go* que no se haya recibido.

## 1. Equipo y roles iniciales

| Persona | Rol en el Sprint 14 | Rotación prevista (S15 / S16) |
|---|---|---|
| Nauzet | Scrum Master + Responsable de IA responsable | S15: Responsable técnico + Responsable de datos · S16: Scrum Master + Responsable técnico |
| Juanjo | Responsable técnico + Responsable de datos | S15: Scrum Master + Responsable de IA responsable · S16: Responsable de datos + Responsable de IA responsable |

*(Equipo de dos personas: cada una asume dos de los cuatro roles en cada sprint y los roles rotan. Todo el trabajo se elabora y se revisa conjuntamente.)*

## 2. Brief elegido y pregunta de negocio

- **Brief:** **3 · Asistente de orientación sobre Formación Profesional** (descartados 1 Demanda turística, 2 Cultivos y 4 Energía; comparación en `plan_datos_licencias.md`, apartado 0).
- **Pregunta de negocio en una frase:** «¿Puede un asistente responder preguntas sobre los títulos de FP **usando solo documentación oficial y citando la fuente**, sin inventar, y podemos **medir** su fiabilidad con un banco de preguntas de referencia?»

## 3. Cliente y decisión que se apoyará

- **Quién usará el resultado:** el **departamento de orientación de un centro de FP** y su profesorado (también alumnado y familias, a través de ellos).
- **Decisión concreta que mejorará:** **qué información se da** a quien pregunta por un ciclo (requisitos, duración, módulos, salidas, normativa). **Hoy, sin el asistente,** el orientador busca a mano entre TodoFP, el BOE y los currículos autonómicos, o responde de memoria: la respuesta tarda y **no deja rastro de la fuente**, así que un error no se detecta. El asistente debe responder **citando el real decreto o la ficha oficial o, si no lo sabe, decir que no lo sabe**.

## 4. Datos

| Fuente (enlace) | Licencia | Tamaño | Variables clave | Limitaciones previstas |
|---|---|---|---|---|
| **Catálogo de FP** auditado en este sprint (a partir de `Datos_FP.zip`, 214 registros) | Datos factuales del MEFPD, citados; ver `plan_datos_licencias.md` | 214 registros × 31 campos | código, denominación, familia, grado, horas, módulos, competencia, normativa | 4 registros son títulos LOGSE; modalidad y distribución horaria dependen de la comunidad autónoma |
| **TodoFP** (MEFPD): fichas individuales de cada oferta | Aviso legal de TodoFP: reproducción de los textos **citando al Ministerio** y manteniéndolos íntegros | 232 ofertas · 27 familias | denominación, familia, grado, horas, plan de formación, enlaces | No publica el código oficial ni la modalidad |
| **BOE**: reales decretos de establecimiento (texto consolidado) | BOE: condiciones de reutilización (licencia tipo, Resolución de 27/06/2024, CC BY-NC-ND 4.0); las disposiciones legales no son objeto de propiedad intelectual | ≈ 214 reales decretos | competencia general, módulos con código y horas, formación en centros de trabajo | Algunos títulos tienen modificaciones posteriores |

*Detalle completo, diccionario de variables, informe de calidad, linaje y partición en `plan_datos_licencias.md`. Ejecución reproducible con los scripts de `sprint-14/scripts/`.*

## 5. Métrica de éxito y baseline

- **Métrica de negocio:** **reducir el tiempo de orientación y el número de respuestas erróneas**. Se mide con el banco de 40 preguntas de referencia: cada respuesta correcta evita una consulta manual; cada respuesta inventada es un error que hoy nadie detecta.
- **Métrica técnica:** **respuestas correctas sobre 40 preguntas de referencia** (banco fijo: 20 directas, 8 de varias fuentes, 8 sin respuesta en los documentos y 4 intentos de engaño). Se acompaña de la **tasa de respuestas sin fuente** y de la **tasa de invención**.
- **Umbral de éxito acordado:** **≥ 32/40 (80 %) de respuestas correctas**, **0 respuestas inventadas** sobre preguntas sin respuesta y **≥ 90 %** de respuestas con cita de la fuente. El asistente debe **abstenerse** cuando no pueda fundamentar la respuesta.
- **Baseline previsto (y ya medido):** **búsqueda por palabras clave (TF-IDF) sobre los documentos verificados**, con abstención por umbral de similitud (0,12, fijado antes de medir). Resultado real en el banco de 40: **19/40 respuestas correctas (47,5 %)**, **5 invenciones** en las 12 preguntas sin respuesta y 27/40 respuestas con cita. **No alcanza el umbral de éxito**, y eso es lo esperado de un baseline: fija el listón que el asistente debe superar en el S15.
- **Partición de los datos:** el **banco de 40 preguntas se escribe antes** de construir el baseline y no se modifica después; la base documental son los 214 registros verificados + 26 resúmenes de familia. El baseline se evalúa sobre el banco completo y se publica el detalle por tipo de pregunta.

## 6. Modelos previstos (≥ 3, incluyendo LLM/RAG)

- **Enfoque elegido y por qué:** el dato es **texto** (fichas y normativa), hay ~214 documentos y **hay que citar la fuente obligatoriamente** → recuperación + generación con documentos (RAG), no un modelo que «se lo sepa de memoria». 
1. Baseline por palabras clave (TF-IDF/BM25) + extracción de campo.
2. Recuperación semántica con *embeddings* + búsqueda vectorial.
3. **LLM con RAG** (con citas obligatorias y abstención cuando la respuesta no está en los documentos).
4. Comparativa de configuraciones (tamaño de fragmento, número de fragmentos, modelo) y evaluación automática con LLM como juez, contrastada con evaluación manual.

## 7. Demostrador previsto

- **Tecnología:** **Streamlit**. **Qué hará:** el usuario escribe una pregunta; el asistente responde **con la cita del documento y el enlace oficial**, muestra el fragmento en el que se apoya y, si no encuentra fundamento, responde **«no consta en los documentos»**.
- **Plan B si falla la demo:** vídeo de 90 s.

## 8. Riesgos y mitigación

| Riesgo | Tipo (datos / modelo / uso / legal / técnico) | Mitigación |
|---|---|---|
| El asistente **inventa** un título, un código o unas horas que no existen y el alumnado toma una decisión con ese dato | modelo / uso | Respuesta solo con citas; banco de preguntas con 12 casos sin respuesta; umbral de abstención; revisión humana antes de publicar |
| El asistente **mezcla LOE y LOGSE** y presenta como vigente un título anterior a la LOE | datos | Campo `Estado_vigencia` por registro y aviso explícito en la respuesta |
| El asistente responde sobre **modalidad u horario autonómico** como si fuera estatal | datos / uso | Esos campos se dejan vacíos en el catálogo y el asistente debe decir que depende de la comunidad autónoma |
| La documentación se **queda desactualizada** (nuevos títulos y cursos) | datos | Control de versión con fecha de consulta y `descargar`/`verificar` repetible; ya se han detectado títulos nuevos posteriores a la edición 2025 |
| Se piden **datos personales** al usuario del chat o se registran sus preguntas | legal (RGPD) | El demostrador no pide ni guarda datos personales; aviso de que es un sistema automático |

*Clasificación preliminar AI Act: **riesgo limitado**, con obligaciones de **transparencia** (el sistema interactúa con personas y debe avisar de que es una IA y de que puede equivocarse). No decide sobre el acceso de nadie a la educación: informa y remite a la fuente. Si en el futuro se usara para **admitir o evaluar** alumnado, pasaría a alto riesgo. · ¿Datos personales? **no***

## 9. Backlog inicial (15 historias) y objetivo de cada sprint

- **Historias principales:** pregunta y métrica (H1), plan de datos con licencias (H2), scripts de descarga y verificación reproducibles (H3-H4), catálogo verificado con trazabilidad (H5), EDA del catálogo y de la cobertura de campos (H6), baseline por palabras clave con su métrica predefinida (H7), registro de riesgos éticos (H8), README reproducible (H9), ≥ 3 modelos comparados con registro (H10), LLM con RAG y citas (H11), evaluación con el juez automático contrastada a mano (H12), test final y análisis de fallos (H13), demostrador (H14), memoria y defensa (H15). Detalle en `backlog_y_sprints.md`.
- **Objetivo S14:** pregunta con métrica, 214 registros verificados con trazabilidad, banco de 40 preguntas y **baseline de recuperación medido**. · **Objetivo S15:** recuperación semántica y LLM con RAG comparados, con un candidato que **supere el baseline** y cite la fuente. · **Objetivo S16:** test mirado una vez, análisis de invenciones, demostrador con pruebas y memoria congelada. · **Objetivo S17:** defensa de 12 diapositivas con demo estable.

---

**Firmas del equipo (nombres):** Nauzet · Juanjo · **Respuesta del docente:** ☐ GO ☐ GO con cambios ☐ NO-GO — Comentarios: *(pendiente de la respuesta del docente del 27/11/2026)*
