# Autoevaluación y coevaluación · «Escuchar al cliente»

> **Hoja personal de Juanjo** · EQUIPO AZUL (Nauzet y Juanjo) · Sprint 12 · plantilla oficial `autoevaluacion_y_coevaluacion.md`.

> **Base de esta valoración.** Las puntuaciones y las respuestas se apoyan en las **evidencias del proyecto** (los tres cuadernos ejecutados, el informe, la nota, el CSV de evaluación y las comprobaciones de la entrega), no en un registro personal de la sesión: la entrega se elaboró con asistencia de IA y **no consta que se haya celebrado la review en clase**. Por eso no se atribuyen aquí tareas individuales ni revisiones presenciales; donde no hay constancia de una actividad personal, se valora el **resultado conjunto** y se dice.

---

## 1. Autoevaluación

**Nombre:** Juanjo

**Repaso rápido:**

| Pregunta | Mi respuesta |
|---|---|
| ¿La serie se parte por fecha y hay baseline en la tabla de resultados? | **Sí**: la prueba (91 días, del 2/10/2025 al 31/12/2025) es posterior al entrenamiento y hay un `assert` que lo verifica; el *baseline* estacional (4,46) y la media de 4 semanas (4,45) están en la misma tabla que el SARIMAX (3,18) |
| ¿Escalado y vectorización se ajustan solo con entrenamiento? | **Sí**: un `assert` comprueba que en entrenamiento el escalado va de 0 a 1 y el TF-IDF se ajusta dentro del `pipeline`; además se midió a propósito qué ocurre **con** fuga, para ver que la mejora sería aparente |
| ¿El sentimiento se evalúa en prueba y los temas tienen ejemplos reales? | **Sí**: 0,992 de exactitud sobre 375 reseñas de prueba frente a 0,469 del rival tonto; los 3 temas criticados y los 3 valorados llevan recuento, `id_resena` y el texto literal |
| ¿El asistente cita la fuente y responde «No consta…» a la pregunta sin respuesta? | **Sí**: cada respuesta lleva `[n] (Fuente: sección)` y las dos preguntas sin respuesta en la política (gimnasio y lavandería) devuelven la frase de «No consta» |
| ¿La evaluación tiene aciertos, sin fuente y alucinaciones sobre 20 + 5 preguntas? | **Sí**: 24 de 25 aciertos, 0 sin fuente, 0 alucinaciones y 1 fallo de recuperación; el CSV tiene 25 filas y las cuentas cierran |
| ¿Probamos 3 ataques y describimos el resultado? | **Sí**: documento envenenado, orden directa y orden escondida; 3 de 3 prosperan sin defensa y 0 de 3 con el filtro |
| ¿Hemos comprobado que no hay ninguna clave en el código ni en el repositorio? | **Sí**: ninguna clave; los cuadernos no descargan nada y leen los datos de `data/` |
| ¿Informe de 2 páginas con 3 recomendaciones y límites? | **Sí**, con las tres recomendaciones en formato qué / quién / cómo sabremos que funciona y un apartado de límites |
| ¿Todo se ejecuta de arriba abajo, sin errores y sin internet? | **Sí**: los tres cuadernos de esta entrega se ejecutaron con la red bloqueada a propósito y sin ningún error |
| ¿La nota de IA responsable está entregada? | **Sí**: una página, cada medida con su cifra y una sección de lo que las medidas **no** cubren |

**Puntúate de 1 a 4:**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | La serie se parte por fecha con comprobación, los tres *baselines* usan el mismo evaluador semanal que los modelos y el veredicto se escribe con el signo que sale (3,18 frente a 4,45, un 28,5 % de mejora); el asistente cierra sus cuentas (24 + 0 + 0 + 1 = 25) y los 3 ataques se probaron | Está en el máximo. Añadiría una validación de la previsión a 2–4 semanas, que hoy no se ha medido |
| Reproducibilidad | **3** | Datos incluidos, versiones fijadas y ejecución sin internet; la reejecución reprodujo **byte a byte** el CSV y los gráficos, pero el criterio exige además que lo repita una persona ajena al equipo y eso no ha ocurrido todavía | Que alguien que no haya elaborado la entrega la reejecute siguiendo solo el `README.md` y compare los números clave |
| Análisis y comunicación al cliente | **4** | El informe de 2 páginas y la nota de 1 página explican las cifras en lenguaje de negocio, con una frase concreta para el cliente («nos equivocamos 3,2 puntos, un 4,4 % de la ocupación media»), tres recomendaciones accionables y los límites escritos | Está en el máximo. Expresaría el error de la previsión también en habitaciones o en euros para que la banda de seguridad sea operativa |
| IA responsable | **4** | Las medidas están cuantificadas: sin umbral había 2 alucinaciones y con el umbral elegido 0; el filtro frenó 3 de 3 ataques y produjo 0 falsos positivos en 25 preguntas; se publica la peor semana (4,55) y la horquilla de la GRU (0,13) | Está en el máximo. Mediría también el rendimiento por idioma o por tipo de reseña, que hoy no se desglosa |

- **Lo que más me costó fue** aceptar que **un método simple es un rival difícil de batir**: el *baseline* de «igual que la semana pasada» se equivoca 4,46 puntos y la media de 4 semanas 4,45, así que el margen real estaba en la estacionalidad **anual** y en los festivos, **porque** la estacionalidad semanal ya la capturaba el *baseline*. De ahí que el SARIMAX necesite los términos de Fourier y la variable festivo para bajar a 3,18, y que el coeficiente de festivo (+9,21 puntos) sea una de las piezas que más se nota.
- **He usado IA para** elaborar la entrega (cuadernos, informe y nota) a partir del material oficial del sprint, **y lo que he comprobado de forma verificable es**: que la partición temporal y la ausencia de fuga están garantizadas por `assert` y no por una frase, que la reejecución da exactamente los mismos ficheros de salida, que las cifras de los documentos se corresponden una a una con la salida de los cuadernos y que no hay claves ni datos personales. Lo que **no** puedo afirmar es haber revisado el contenido línea a línea: esa lectura crítica sigue siendo el paso que falta.

---

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** EQUIPO AZUL · entrega del Sprint 12 (revisión **documental** del conjunto, no una sesión de review en clase: no consta que se haya celebrado)  **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** ✔ (sí) · ✘ (no) · — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `ocupacion.ipynb` + `previsión` del informe | ✔ | La comparación es honesta: modelo, alternativas y *baselines* comparten tabla y evaluador, y el cuaderno publica la peor semana en lugar de esconderla tras la media |
| `resenas.ipynb` + `informe_resenas.md` | ✔ | El reparto del sentimiento, la matriz de confusión y los temas se pueden comprobar con los `id_resena` citados; el límite de la negación está medido, no supuesto |
| `README.md` (instrucciones de ejecución) | ✔ | Permite repetir la entrega sin explicaciones externas: dice el orden, los tiempos, las versiones y los números que deben salir, y distingue lo ya verificado de lo que corresponde confirmar al equipo |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | La partición por fecha, el evaluador semanal compartido y las alternativas comparadas (SARIMAX con y sin exógenas, GRU con tres semillas) cubren el nivel 4 sin depender de una sola cifra |
| Reproducibilidad | **3** | Semilla fija, datos incluidos y versiones escritas; falta la reejecución independiente por una persona ajena que pide el nivel 4 |
| Análisis y comunicación al cliente | **4** | Las tres recomendaciones se entienden sin saber programar, cada una con responsable y con un criterio de éxito medible en el mismo cuaderno |
| IA responsable | **4** | Riesgos concretos de este reto (inventar una política, cifra cambiada, inyección de instrucciones, datos personales, sesgos) con medida y cifra para cada uno, y un apartado explícito de lo que no cubre |

- **Lo que está muy bien:** la disciplina metodológica. Que el *baseline* esté en la misma tabla y que el cuaderno diga sin adornos «el modelo gana un 28,5 %», junto con la peor semana, es exactamente lo que un cliente necesita para decidir si se fía.
- **Lo que yo cambiaría, y por qué:** pondría un **conjunto de preguntas reservado** para el asistente, separado del que se usa para ajustar el umbral, porque ahora las 25 preguntas influyen en el ajuste y eso hace que la cifra de aciertos sea optimista. Y repetiría los tres ataques con un modelo de lenguaje real, donde las evasiones son mucho más fáciles.

> Se valora el **trabajo**, no a la persona.
