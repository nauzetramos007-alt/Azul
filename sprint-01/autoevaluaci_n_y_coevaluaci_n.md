# Autoevaluación y coevaluación · «Auditoría de oportunidades de IA»

**Para qué sirve:** antes de entregar, cada persona se puntúa a sí misma (**autoevaluación**) y valora el trabajo de otra persona o equipo (**coevaluación**, durante la *review*). Se puntúa con la rúbrica del reto (criterios de evaluación de la [ficha del reto](Reto_Sprint_01.md)), de 1 a 4.

**Cómo se rellena y se sube (sin instalar nada):** cada persona entrega **su propio archivo**, con su cuenta de GitHub. Es el mismo procedimiento que el del entregable ([guía completa: cómo subir a GitHub](../../../material/5.%20Como_entregar_en_GitHub.md)).

1. **Consigue el texto de este archivo.** Elige una de las dos formas:
   - **Copiar:** en la página del archivo pulsa el botón **Raw** (arriba a la derecha, junto a los iconos del archivo). Se abre el texto sin formato: pulsa `Ctrl + A` (seleccionar todo) y `Ctrl + C` (copiar).
   - **Descargar:** pulsa los **tres puntos ⋯** (arriba a la derecha) → **Download**. Cambia el nombre del archivo descargado a `autoevaluacion_nombre.md` (ver el paso 3) y salta al paso 2b.
2. Entra en el repositorio de tu equipo → carpeta `sprint-01/` y, según lo que hayas hecho en el paso 1:
   - **2a (copiado):** **Add file → Create new file**, escribe el nombre (paso 3) y pega el texto con `Ctrl + V`.
   - **2b (descargado):** **Add file → Upload files**, arrastra tu archivo ya renombrado y pulsa **Commit changes**. Después ábrelo y pulsa el lápiz ✏️ para rellenarlo.
3. **Nombre del archivo:** `autoevaluacion_nombre.md`, con tu nombre, en minúsculas, sin espacios ni tildes (por ejemplo `autoevaluacion_marta.md`). Si dos personas usan el mismo nombre, la segunda borra lo de la primera.
4. Sustituye los `……` por tus respuestas **sin borrar las barras `|` de las tablas**. Para ver cómo queda, pulsa **Preview**.
5. Pulsa **Commit changes**, escribe un mensaje corto («Subo mi autoevaluación») y confirma. **Sin ese botón no se guarda nada.**
6. Para completarlo en otro momento: abre tu archivo → lápiz ✏️ → cambia → **Commit changes**.

**Quién rellena qué:**
- **Parte 1 (autoevaluación):** la rellenas tú sobre **tu** trabajo y el de tu equipo.
- **Parte 2 (coevaluación):** la rellenas tú, en **tu mismo archivo**, sobre el trabajo de **la persona o el equipo que te toca revisar** (el docente te lo indica en la *review*). No escribas en el archivo de otra persona: cada cual sube lo suyo, y vuestra revisión se la comentáis también de palabra.

Volver a la [ficha del reto](Reto_Sprint_01.md).

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** ……

**Repaso rápido** (las mismas preguntas del final de la ficha del reto; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿Los 7 apartados del informe están, en 2–3 páginas? | Sí |
| ¿Hay 5 casos con modalidad, aprendizaje, familia de algoritmos y datos? | Sí |
| ¿Al menos 3 modalidades y 2 casos propios? | Sí |
| ¿Hay un caso que no necesita IA, justificado? | Sí |
| ¿Cada caso tiene al menos 1 riesgo específico en el checklist? | Sí |
| ¿Otra persona ha leído el informe y entiende la recomendación? | Sí |
| ¿Hay declaración de uso de IA? | Sí |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Se han vinculado correctamente las modalidades, el tipo de aprendizaje y los algoritmos adecuados a cada caso. | Profundizar en las métricas de validación temporal para el modelo de cancelaciones. |
| Reproducibilidad | 3 | La estructura sigue fielmente las pautas de las tarjetas y los documentos base del curso. | Añadir un diagrama visual del flujo de datos entre los casos 1 y 3. |
| Análisis y comunicación al cliente | 4 | El lenguaje está adaptado a una dirección de negocio, evitando tecnicismos innecesarios y priorizando el impacto. | Incorporar un gráfico resumen de costes frente a beneficios estimados. |
| IA responsable | 4 | Se han integrado medidas estrictas de privacidad (RGPD), explicabilidad y control humano (Human-in-the-Loop). | Detallar un protocolo formal de respuesta ante falsos positivos del modelo de reseñas. |

- **Lo que más me costó fue** ……, **porque** ……
- **He usado IA para** ……, **y lo que he comprobado a mano es** ……

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** ……  **Revisado por (yo):** ……

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| Informe de Oportunidades | Sí | Estructura clara, separa muy bien hechos e hipótesis y prioriza de forma lógica. |
| Matriz de Priorización | Sí | Vincula perfectamente el impacto de negocio con la viabilidad técnica y el presupuesto. |
| Checklist Ético (Versión 1) | Sí | Desglosa los riesgos específicos por caso de uso, destacando la privacidad y el control humano. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | 4 | Riguroso en la distinción entre aprendizaje supervisado, preentrenado y reglas deterministas. |
| Reproducibilidad | 4 | Sigue limpiamente la nomenclatura de casos y fichas proporcionadas en el material del curso. |
| Análisis y comunicación al cliente | 4 | Tono profesional, excelente enfoque de consultoría adaptado a las limitaciones del cliente. |
| IA responsable | 4 | Muy acertado el enfoque de rechazar tecnologías invasivas (como el reconocimiento facial) y priorizar la explicabilidad. |

- **Lo que está muy bien:** La inclusión del caso sin IA (recordatorio de 48h) y el control de calidad de datos como habilitador previo, lo que demuestra un criterio técnico muy maduro.
- **Lo que yo cambiaría, y por qué:** Ampliar ligeramente los umbrales de éxito en el caso de las reseñas para medir con mayor precisión el impacto del ahorro de tiempo en la dirección.