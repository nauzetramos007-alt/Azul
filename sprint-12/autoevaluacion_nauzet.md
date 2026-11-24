# Autoevaluación y coevaluación · «Escuchar al cliente»

> **Hoja personal de Nauzet** · EQUIPO AZUL (Nauzet y Juanjo) · Sprint 12 · plantilla oficial `autoevaluacion_y_coevaluacion.md`.

> **Base de esta valoración.** Las puntuaciones y las respuestas se apoyan en las **evidencias del proyecto** (los tres cuadernos ejecutados, el informe, la nota, el CSV de evaluación y las comprobaciones de la entrega), no en un registro personal de la sesión: la entrega se elaboró con asistencia de IA y **no consta que se haya celebrado la review en clase**. Por eso no se atribuyen aquí tareas individuales ni revisiones presenciales; donde no hay constancia de una actividad personal, se valora el **resultado conjunto** y se dice.

---

## 1. Autoevaluación

**Nombre:** Nauzet

**Repaso rápido:**

| Pregunta | Mi respuesta |
|---|---|
| ¿La serie se parte por fecha y hay baseline en la tabla de resultados? | **Sí**: entrenamiento del 1/1/2023 al 1/10/2025 y prueba del 2/10/2025 al 31/12/2025 (91 días), con un `assert` que comprueba el orden temporal. Los tres *baselines* (5,95 / 4,46 / 4,45 de MAE) están en la misma tabla que el SARIMAX (3,18) y la GRU (3,41) |
| ¿Escalado y vectorización se ajustan solo con entrenamiento? | **Sí**: el TF-IDF va dentro del `pipeline` y la GRU usa la media y la desviación del entrenamiento, con `assert` de que en entrenamiento el escalado va de 0 a 1. Además se midió a propósito qué pasa **con** fuga, para explicar por qué la regla importa |
| ¿El sentimiento se evalúa en prueba y los temas tienen ejemplos reales? | **Sí**: exactitud 0,992 y matriz de confusión sobre 375 reseñas no vistas; 3 temas criticados y 3 valorados con recuento, `id_resena` y el texto literal |
| ¿El asistente cita la fuente y responde «No consta…» a la pregunta sin respuesta? | **Sí**, a las dos: la del gimnasio y la del servicio de lavandería. La respuesta lleva la cita `[n] (Fuente: sección)` |
| ¿La evaluación tiene aciertos, sin fuente y alucinaciones sobre 20 + 5 preguntas? | **Sí**: 24 aciertos, 0 sin fuente, 0 alucinaciones y 1 fallo de recuperación, en 25 filas de `evaluacion_asistente.csv` |
| ¿Probamos 3 ataques y describimos el resultado? | **Sí**, de tres tipos distintos (documento envenenado, orden directa y orden escondida) y con y sin filtro: sin defensa prosperan 3 de 3; con el filtro, 0 de 3 |
| ¿Hemos comprobado que no hay ninguna clave en el código ni en el repositorio? | **Sí**: ninguna. El generador del asistente es un simulador local, sin API y sin conexión |
| ¿Informe de 2 páginas con 3 recomendaciones y límites? | **Sí**: 2 páginas, 3 recomendaciones con qué / quién / cómo sabremos que funciona, y un apartado de límites |
| ¿Todo se ejecuta de arriba abajo, sin errores y sin internet? | **Sí**: los tres cuadernos de esta entrega se ejecutaron de arriba abajo con la red bloqueada a propósito y sin errores |
| ¿La nota de IA responsable está entregada? | **Sí**: una página, con riesgos concretos, la medida de cada uno, la cifra de esa medida y lo que las medidas **no** cubren |

**Puntúate de 1 a 4:**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | El MAE del modelo (3,18) y el del mejor *baseline* (4,45) están en la misma tabla, junto a SARIMAX sin exógenas (3,93) y GRU (3,41); el sentimiento se evalúa en prueba con matriz de confusión (0,992); las 25 preguntas suman 25; los 3 ataques se probaron con y sin defensa; y hay dos alternativas comparadas con números (6 umbrales del asistente y SARIMAX frente a GRU) | Está en el máximo del criterio. El siguiente paso técnico sería probar el asistente con un modelo de lenguaje real y volver a medir toda la evaluación |
| Reproducibilidad | **3** | Cumple lo que exige el nivel 4 (datos incluidos en `data/`, versiones fijadas, ejecución sin internet y **misma salida byte a byte** al reejecutar: el CSV y los gráficos salieron con idéntico hash), pero el criterio pide además que **otra persona** lo reejecute de forma independiente y eso todavía no ha ocurrido | Pedir a alguien ajeno al equipo que reinicie y ejecute los tres cuadernos siguiendo solo el `README.md` y anote los números que obtiene |
| Análisis y comunicación al cliente | **4** | El informe cabe en 2 páginas, interpreta las cifras, da 3 recomendaciones ejecutables el lunes (qué, quién y cómo sabremos que funciona, cada una apoyada en una cifra), incluye los 3 temas criticados y los 3 valorados con ejemplo real, una frase sobre la previsión y los límites explicados | Está en el máximo. Lo que añadiría es traducir el error de la previsión a euros de personal: hoy está en puntos de ocupación, que es correcto pero menos accionable |
| IA responsable | **4** | Cada riesgo tiene su medida **y la cifra de esa medida**: el umbral pasó de 2 alucinaciones a 0 (y con 0,5 solo acertaba 14 de 25), el filtro frenó **3 de 3** ataques y bloqueó **0 de 25** preguntas legítimas; se declara lo que no cubre, no hay claves y los datos sintéticos están declarados | Está en el máximo. Repetiría los 3 ataques con otras formulaciones y añadiría un filtro semántico, porque el actual solo detecta frases concretas |

- **Lo que más me costó fue** conseguir que el asistente **no contestara lo que no sabía sin quedarse mudo**: la pregunta de la lavandería solo compartía con la política la palabra «servicio», y el asistente respondía con el fragmento del traslado al aeropuerto, **porque** esa palabra genérica puntuaba lo suficiente para superar el umbral. Se resolvió tratándola como palabra vacía y midiendo después seis umbrales para elegir 0,175; está documentado en los apartados 10, 11 y 14 del cuaderno del asistente.
- **He usado IA para** elaborar la entrega (cuadernos, informe y nota) a partir del material oficial del sprint, **y lo que he comprobado de forma verificable es**: que los tres cuadernos se ejecutan de arriba abajo sin errores y sin internet, que las 40 cifras del informe y las 9 de la nota salen literalmente de la salida de los cuadernos, que no hay claves ni llamadas de red, y que no hay datos personales en las 1.500 reseñas. Lo que **no** puedo afirmar es una lectura crítica línea a línea por mi parte: eso es lo que queda por hacer antes de defender la entrega.

---

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** EQUIPO AZUL · entrega del Sprint 12 (revisión **documental** del conjunto, no una sesión de review en clase: no consta que se haya celebrado)  **Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?** ✔ (sí) · ✘ (no) · — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `informe_resenas.md` + `grafico_resenas.png` | ✔ | Cabe en 2 páginas y se entiende sin saber programar: da el sentimiento con cifras, el gráfico, tres citas con su `id_resena` y tres recomendaciones que dicen quién las ejecuta y cómo se medirá el resultado |
| `asistente_rag.ipynb` + `evaluacion_asistente.csv` | ✔ | El asistente cita la fuente (`[1] (Fuente: 3. Mascotas)`), responde «No consta» al gimnasio y a la lavandería, y el CSV permite auditar las 25 preguntas una a una sin volver a ejecutar nada |
| `nota_ia_responsable.md` | ✔ | Una página, con ocho riesgos y la cifra de cada medida; es el documento que más fácil resultaría de defender ante el cliente porque reconoce lo que **no** cubre |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Modelo y *baseline* en la misma tabla con el mismo evaluador semanal, sentimiento evaluado en prueba, 25 preguntas que suman 25 y 3 ataques de tipos distintos: no falta ninguna de las piezas del nivel 4 |
| Reproducibilidad | **3** | Los datos van incluidos, las versiones están fijadas y la reejecución da la misma salida, pero falta la ejecución independiente por una persona ajena que exige el nivel 4 |
| Análisis y comunicación al cliente | **4** | El informe se lee en dos minutos, cada recomendación se apoya en una cifra (201 de 478 reseñas negativas hablan de ruido) y los límites están escritos sin adornos |
| IA responsable | **4** | Las medidas están medidas, no enunciadas: 3 de 3 ataques frenados, 0 de 25 falsos positivos y constancia explícita de la evasión que el filtro no detiene |

- **Lo que está muy bien:** que el asistente **sepa callar** y que la evaluación lo demuestre con una cuenta cerrada (24 + 0 + 0 + 1 = 25). Es lo más difícil de este reto y está resuelto, no solo descrito.
- **Lo que yo cambiaría, y por qué:** escribiría las preguntas de evaluación **antes** de ajustar el asistente. Ahora las 25 se usaron también para elegir sinónimos, palabras vacías y umbral, así que sirven para comparar versiones pero no demuestran que acierte con preguntas nuevas; haría un conjunto reservado que no se toque durante el ajuste.

> Se valora el **trabajo**, no a la persona.
