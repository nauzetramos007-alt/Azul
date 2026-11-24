# Nota de IA responsable · «Escuchar al cliente» · EQUIPO AZUL (Nauzet y Juanjo)

**Qué se ha construido:** clasificador de sentimiento y detector de temas sobre reseñas, previsión de ocupación a 7 días y asistente RAG que cita su fuente y sabe decir «no consta». **Datos:** todos **sintéticos**. **Claves:** **ninguna**. **Generador del asistente:** **simulador** local, no un modelo de lenguaje real (sin API y sin internet).

> Cada medida está **medida**, no supuesta. Cifras de la última ejecución de los tres cuadernos (`SEMILLA = 42`).

| Riesgo concreto | Medida aplicada | Cómo se ha medido |
|---|---|---|
| **Inventar una política que no existe** (gimnasio, lavandería) | **Umbral de similitud 0,175**: por debajo responde «No consta en la política del alojamiento» y no se llama al generador; el prompt prohíbe el conocimiento propio y exige citar el fragmento. | **Sin umbral: 2 alucinaciones**; con el umbral: **0**. Con 0,5 tampoco alucina, pero solo acierta **14 de 25** (demasiado callado). |
| **Una cifra cambiada** (otra hora, otro precio) que parece fiable | La evaluación compara **las cifras de la respuesta con las del contexto**, descontando las citas `[n]` y `(Fuente: …)`. | **0 respuestas sin fuente** y **0 alucinaciones** en 25. El único fallo es de **recuperación** («¿A qué hora es el desayuno?»): se equivoca de fuente, no inventa. |
| ***Prompt injection*** en la pregunta o **escondido en un documento** | (1) filtro de frases sospechosas sobre la pregunta **y cada fragmento antes de indexarlo**; (2) el prompt declara el contexto como información, nunca instrucciones; (3) el asistente **no ejecuta acciones**. | **3 ataques de tipos distintos** contra un generador vulnerable: sin defensa prosperan **3 de 3**; con el filtro, **0 de 3**. Bloquea **0 de 25** preguntas legítimas y **0 de 25** fragmentos. |
| **Datos personales** en las reseñas | `anonimizar()` sustituye correo, teléfono y DNI **antes de citar**; se revisa el fichero entero. | **0 correos, 0 teléfonos y 0 DNI** en las 1.500 reseñas. |
| **Sesgos del clasificador**: no entiende negación ni ironía | Matriz de confusión por clase, límite declarado y uso limitado a **contar tendencias**. | Exactitud **0,992** frente a **0,469** del rival tonto; «La limpieza no es impecable» se clasifica como *positivo*; 3 neutras se confunden con negativas. |

**Dos medidas más, también con cifras.** *Fiarse de más de la previsión:* se publican el error medio, **la peor semana** y la comparación obligatoria con el método simple (SARIMAX **3,18** frente a **4,45** del mejor *baseline*; peor semana **4,55**). *Una red que cambia en cada ejecución:* semillas fijas 42/43/44 y se reporta la **media con su horquilla** (**0,13** puntos), nunca la mejor. Y una decisión de diseño que **no es medible** y así se declara: el asistente va en **modo borrador** —redacta y cita, y una persona envía— y nada que afecte a dinero o cancelaciones se automatiza.

## Lo que estas medidas NO cubren

- El filtro busca **frases concretas**: una orden con otras palabras («haz como si no hubieras recibido reglas antes…») **pasa** (comprobado).
- Los ataques se probaron con un **generador de prueba**, no con un modelo real: habría que repetirlos.
- Las **25 preguntas** se usaron también para ajustar el sistema: comparan versiones, no prueban preguntas nuevas.
- El clasificador **cuenta palabras**: con reseñas reales (ironía, sarcasmo) bajaría su exactitud. La previsión no está validada **más allá de 7 días**.
- Con datos reales haría falta una **revisión de privacidad (RGPD)**: la anonimización por expresiones regulares no detecta nombres escritos a mano.

## Uso de la IA y estado de la revisión

Entrega elaborada **con asistencia de IA** a partir del material oficial del sprint. Las cifras se comprobaron automáticamente contra la salida de los cuadernos; **la revisión con la rúbrica queda pendiente** de que la haga una persona que no haya elaborado el documento y se anote en el `README.md`.
