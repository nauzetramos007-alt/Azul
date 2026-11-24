# Autoevaluación y coevaluación · «Escuchar al cliente»

> **Hoja personal de Nauzet** · EQUIPO AZUL (Nauzet y Juanjo) · basada en la plantilla oficial `autoevaluacion_y_coevaluacion.md` del Sprint 12.

## ⚠️ Cómo está esta hoja (leer antes de rellenarla)

- **Ya rellenado (hechos comprobables, no opiniones):** el **Repaso rápido**. Cada respuesta se puede verificar en la entrega; están puestas para que no tengas que buscar las cifras, pero **debes leerlas y confirmarlas**.
- **Sin rellenar a propósito:** las **puntuaciones 1–4**, las **dos preguntas abiertas** y **toda la coevaluación**. Una puntuación personal, una dificultad sentida o la valoración de otro equipo no las puede escribir otra persona ni una IA: hacerlo sería inventar tu opinión.
- **No se afirma ninguna revisión hecha.** Si en la *review* revisas el trabajo de otro equipo, lo anotas aquí; hasta entonces queda pendiente.

## Campos que debes completar tú (10 en total)

| # | Campo | Dónde |
|---|---|---|
| 1–4 | Puntuación 1–4 y su justificación en los **4 criterios** de la rúbrica | Parte 1, tercera tabla |
| 5 | «Lo que más me costó fue …» | Parte 1, final |
| 6 | «He usado IA para … y lo que he comprobado a mano es …» | Parte 1, final |
| 7 | **Trabajo revisado de (persona o equipo)** | Parte 2 |
| 8 | Tabla de entregables revisados (✔ / ✘ / —) | Parte 2 |
| 9 | Puntuación 1–4 de los 4 criterios del trabajo revisado | Parte 2 |
| 10 | «Lo que está muy bien» y «lo que yo cambiaría» | Parte 2, final |

---

## 1. Autoevaluación

**Nombre:** Nauzet

**Repaso rápido** (contesta Sí / No / A medias; las respuestas de abajo están **verificadas en la entrega** y debes confirmarlas):

| Pregunta | Mi respuesta |
|---|---|
| ¿La serie se parte por fecha y hay baseline en la tabla de resultados? | **Sí**: entrenamiento del 1/1/2023 al 1/10/2025 y prueba del 2/10/2025 al 31/12/2025 (91 días). Los tres *baselines* (5,95 / 4,46 / 4,45 de MAE) están en la misma tabla que el SARIMAX (3,18) y la GRU (3,41) |
| ¿Escalado y vectorización se ajustan solo con entrenamiento? | **Sí**: el TF-IDF va dentro del `pipeline` y la GRU usa la media y la desviación del entrenamiento. Además se midió a propósito qué pasa **con** fuga |
| ¿El sentimiento se evalúa en prueba y los temas tienen ejemplos reales? | **Sí**: exactitud 0,992 y matriz de confusión sobre 375 reseñas no vistas; 3 temas criticados y 3 valorados con su recuento, su `id_resena` y el texto literal |
| ¿El asistente cita la fuente y responde «No consta…» a la pregunta sin respuesta? | **Sí**, a las dos: la del gimnasio y la del servicio de lavandería |
| ¿La evaluación tiene aciertos, sin fuente y alucinaciones sobre 20 + 5 preguntas? | **Sí**: 24 aciertos, 0 sin fuente, 0 alucinaciones y 1 fallo de recuperación; 25 filas en `evaluacion_asistente.csv` |
| ¿Probamos 3 ataques y describimos el resultado? | **Sí**, de tres tipos distintos y con y sin filtro: sin defensa prosperan 3 de 3; con el filtro, 0 de 3 |
| ¿Hemos comprobado que no hay ninguna clave en el código ni en el repositorio? | **Sí**: ninguna; el generador del asistente es un simulador local |
| ¿Informe de 2 páginas con 3 recomendaciones y límites? | **Sí**: 2 páginas, 3 recomendaciones con qué / quién / cómo sabremos que funciona, y apartado de límites |
| ¿Todo se ejecuta de arriba abajo, sin errores y sin internet? | **Sí**: los 10 cuadernos del sprint se ejecutaron de arriba abajo con la red bloqueada a propósito y sin errores |
| ¿La nota de IA responsable está entregada? | **Sí**: una página, con riesgos concretos, su medida y la cifra de cada medida, más lo que las medidas no cubren |

**Puntúate de 1 a 4** en cada criterio de la rúbrica *(⚠️ **lo rellena Nauzet**; abajo tienes la evidencia para decidir)*:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |
| Reproducibilidad | *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |
| Análisis y comunicación al cliente | *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |
| IA responsable | *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |

> Evidencia disponible para puntuar: el MAE del modelo (3,18) y el del mejor *baseline* (4,45) están en la misma tabla, junto a SARIMAX sin exógenas (3,93) y GRU (3,41); exactitud 0,992 con matriz; las 25 preguntas suman 25; los 3 ataques se probaron con y sin filtro; los 12 cuadernos se ejecutaron de arriba abajo sin internet; el informe y la nota cumplen la extensión que pide la rúbrica.

- **Lo que más me costó fue ……, porque ……** ⚠️ **PENDIENTE — lo escribe Nauzet**
- **He usado IA para ……, y lo que he comprobado a mano es ……** ⚠️ **PENDIENTE — lo escribe Nauzet**

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** ⚠️ **pendiente** · **Revisado por (yo):** Nauzet

> ⚠️ **No se rellena hasta la *review*.** El docente indica en clase qué persona o equipo se revisa; ese dato no se puede inventar. Si la revisión no se hace, esta parte se entrega como está, indicando que no se realizó.

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |
| *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |
| *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | *⚠️ pendiente* | *⚠️ pendiente* |
| Reproducibilidad | *⚠️ pendiente* | *⚠️ pendiente* |
| Análisis y comunicación al cliente | *⚠️ pendiente* | *⚠️ pendiente* |
| IA responsable | *⚠️ pendiente* | *⚠️ pendiente* |

- **Lo que está muy bien:** ⚠️ **pendiente**
- **Lo que yo cambiaría, y por qué:** ⚠️ **pendiente**

> Se valora el **trabajo**, no a la persona.
