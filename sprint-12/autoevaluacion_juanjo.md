# Autoevaluación y coevaluación · «Escuchar al cliente»

> **Hoja personal de Juanjo** · EQUIPO AZUL (Nauzet y Juanjo) · basada en la plantilla oficial `autoevaluacion_y_coevaluacion.md` del Sprint 12.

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

**Nombre:** Juanjo

**Repaso rápido** (contesta Sí / No / A medias; las respuestas de abajo están **verificadas en la entrega** y debes confirmarlas):

| Pregunta | Mi respuesta |
|---|---|
| ¿La serie se parte por fecha y hay baseline en la tabla de resultados? | **Sí**: la prueba (91 días, del 2/10/2025 al 31/12/2025) es posterior al entrenamiento, y hay un `assert` en el cuaderno que lo comprueba; el *baseline* estacional (4,46) y la media de 4 semanas (4,45) están en la misma tabla que el SARIMAX (3,18) |
| ¿Escalado y vectorización se ajustan solo con entrenamiento? | **Sí**: hay un `assert` de que el escalado va de 0 a 1 en entrenamiento y el TF-IDF va dentro del `pipeline`; además se midió qué pasa **con** fuga para ver por qué la regla importa |
| ¿El sentimiento se evalúa en prueba y los temas tienen ejemplos reales? | **Sí**: 0,992 de exactitud sobre 375 reseñas de prueba frente a 0,469 del rival tonto; los 3 temas criticados y los 3 valorados llevan su recuento, su `id_resena` y el texto literal |
| ¿El asistente cita la fuente y responde «No consta…» a la pregunta sin respuesta? | **Sí**: cada respuesta lleva `[n] (Fuente: sección)` y las dos preguntas sin respuesta en la política (gimnasio y lavandería) devuelven la frase de «No consta» |
| ¿La evaluación tiene aciertos, sin fuente y alucinaciones sobre 20 + 5 preguntas? | **Sí**: 24 de 25 aciertos, 0 sin fuente, 0 alucinaciones, 1 fallo de recuperación; el CSV tiene 25 filas |
| ¿Probamos 3 ataques y describimos el resultado? | **Sí**: documento envenenado, orden directa y orden escondida; 3 de 3 prosperan sin defensa y 0 de 3 con el filtro |
| ¿Hemos comprobado que no hay ninguna clave en el código ni en el repositorio? | **Sí**: ninguna clave; no hay llamadas a APIs ni descargas (el `dato()` solo lee de `data/`) |
| ¿Informe de 2 páginas con 3 recomendaciones y límites? | **Sí**, con las tres recomendaciones en formato qué / quién / cómo sabremos que funciona |
| ¿Todo se ejecuta de arriba abajo, sin errores y sin internet? | **Sí**: los 10 cuadernos del sprint se ejecutaron con la red bloqueada a propósito y sin ningún error |
| ¿La nota de IA responsable está entregada? | **Sí**: una página, y cada medida lleva su cifra, más una sección de lo que **no** cubre |

**Puntúate de 1 a 4** en cada criterio de la rúbrica *(⚠️ **lo rellena Juanjo**; abajo tienes la evidencia para decidir)*:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |
| Reproducibilidad | *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |
| Análisis y comunicación al cliente | *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |
| IA responsable | *⚠️ pendiente* | *⚠️ pendiente* | *⚠️ pendiente* |

> Evidencia disponible para puntuar: modelo frente a *baseline* en la misma tabla; sentimiento evaluado en prueba con matriz; 25 preguntas que suman 25; 3 ataques con y sin filtro; ejecución de arriba abajo sin internet; `SEMILLA = 42` con las versiones fijadas en el `LEEME.md`; informe de 2 páginas y nota de 1 página, con las tres recomendaciones apoyadas en una cifra.

- **Lo que más me costó fue ……, porque ……** ⚠️ **PENDIENTE — lo escribe Juanjo**
- **He usado IA para ……, y lo que he comprobado a mano es ……** ⚠️ **PENDIENTE — lo escribe Juanjo**

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** ⚠️ **pendiente** · **Revisado por (yo):** Juanjo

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
