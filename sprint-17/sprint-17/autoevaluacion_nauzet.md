# Autoevaluación y coevaluación · «La defensa» · **Nauzet**

**Nombre:** Nauzet · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo
**Curso:** IFCD107 · **Sprint:** 17 · **Fecha de este borrador:** 06/12/2026 *(se actualiza después del ensayo del 11/12 y de la defensa del 14/12)*
**Mi papel documentado en el Sprint 16:** **IA responsable** (README del Sprint 16 §10 y registro de riesgos)

> **Nota antes de empezar.** En este sprint se puntúan **dos rúbricas**: los cuatro criterios del reto (1–4), que dan
> la nota del sprint, y el **criterio I «Defensa» (15 puntos)** de la rúbrica del proyecto de 100 puntos. Dejo las dos.
> Y una cosa más: lo que valoro aquí es **el trabajo**, no a las personas.

---

## 1. Autoevaluación

**Repaso rápido** (las mismas preguntas de la «Definition of Done» del README del sprint):

| Pregunta | Mi respuesta |
|---|---|
| ¿Presentación de ≤ 12 diapositivas en PDF, con título-conclusión y una idea en cada una? | **Sí.** `presentacion_defensa.pdf` tiene exactamente **12** diapositivas en 16:9 (960 × 540 pt). Todas llevan un título que es una frase con verbo, no una etiqueta, y el cuerpo de cada una está entre 15 y 29 palabras. |
| ¿El mensaje único está en una frase, en la diapositiva 1 y en el cierre? | **Sí.** El mismo mensaje en la diapositiva 1, en la 12 y en el apartado 2 de la plantilla: la evidencia y la precaución, **palabra por palabra**. La 1 lo enuncia en primera persona («Recomendamos usar…») y la 12 en imperativo («Usad…»), porque el cierre es una petición; el verbo es lo único que cambia y así está dicho en la plantilla §4. |
| ¿La pirámide y el arco narrativo están completos y **todas** las personas tienen turno? | **Sí.** Pirámide (conclusión + 3 argumentos con su evidencia) y los **7 momentos** del arco, completos. Reparto: **7 diapositivas (Nauzet) y 5 (Juanjo)**, **4:20 y 5:10** de voz, y las dos personas en la demostración (Juanjo la maneja, yo la cierro). |
| ¿Demo probada el 11/12 y **plan B** en vídeo disponible? | **A medias.** El vídeo de reserva **está grabado y narrado** con la aplicación real (**143,13 s · 1920 × 1080 · 30 fps · audio AAC estéreo a 48 kHz**, 16 comprobaciones en vivo, verificado con `ffprobe`/`ffmpeg` el 07/12/2026) y se guarda fuera de `sprint-17/`. La prueba en el equipo y el proyector de la defensa **corresponde al 11/12** y todavía no ha tenido lugar. |
| ¿El ensayo general entra en el tiempo del turno? | **No comprobado.** El reparto suma **9:30** sobre 10 minutos (30 s de margen), pero **no se ha ensayado con cronómetro**: el ensayo es presencial y no se ha hecho. No lo doy por bueno hasta medirlo. |
| ¿Tenemos 10 preguntas probables con respuesta (con datos) y **quién responde**? | **Sí.** **10 preguntas** en `guion_defensa.md` §7, cada una con la respuesta, el dato que la sostiene, lo que **no** podemos afirmar y quién contesta (**Nauzet 5 · Juanjo 5**). |
| ¿Todas las cifras coinciden con la memoria congelada? | **Sí.** Las **29 cifras** de la defensa están numeradas y trazadas a su fichero y sección en la plantilla §9 bis. La comprobación se hizo contra `docs/memoria_tecnica.pdf`, `docs/model_card.md`, `docs/riesgos_eticos.md` y `modelo/metricas_s16.json`. |
| ¿La recomendación es accionable y explicamos límites y riesgos? | **Sí.** Diapositiva 11: tres acciones priorizadas para el lunes. Diapositiva 10: **tres riesgos abiertos** (R-08, R-09, R-16) con su medida y el uso prohibido por diseño. |

**Me puntúo de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| **Corrección técnica** | **3** | «12 diapositivas exactas, las 29 cifras trazadas a la memoria, la demo con 29 pruebas en verde y el plan B grabado; pero la demo no está probada en el equipo de la defensa ni el ensayo medido con reloj.» | Probar la demo y el proyector el 11/12 y **cronometrar el ensayo**; y que un revisor ajeno compruebe cifra a cifra contra la memoria. |
| **Reproducibilidad** | **3** | «El reparto de voces está escrito para las dos personas, el mensaje único y la pirámide están completos, y el guion subido tiene las 10 respuestas con su dato y quién contesta.» | Que **Juanjo** (o alguien que no preparó mi parte) dé mi bloque solo con el guion, y que **yo** lance la demo siguiendo los pasos escritos: el 4 exige que pase de verdad. |
| **Análisis y comunicación al cliente** | **3** | «La conclusión va primero, el mensaje único está en la 1 y en la 12, los 12 títulos son conclusiones, hay 8 términos técnicos traducidos y tres acciones priorizadas.» | El **4** pide que **alguien ajeno repita el mensaje con sus palabras** (el test del ascensor). Lo haremos con el otro equipo el 11/12. |
| **IA responsable** | **4** | «Digo dónde falla y para quién, con los tres riesgos abiertos y su medida, los 13 cerrados con evidencia, qué se pidió a la IA y qué se revisó a mano, un fallo propio con lo aprendido y qué **no** hacer con el modelo.» | — (aquí no veo qué me falta; si el tribunal opina otra cosa, lo acepto). |

**Rúbrica del proyecto · criterio I, «Defensa»** (15 de los 100 puntos; marco el nivel que creo que alcanza **mi equipo**):

| Nivel | Qué se ve | Mi equipo |
|---|---|---|
| Insuficiente | No presenta todo el equipo o no responde | — |
| Suficiente | Discurso correcto, demo con fallos | — |
| Bueno | Relato claro, demo estable, respuestas sólidas | — |
| **Excelente** | Además relato memorable para público no técnico, gestiona el tiempo y responde con datos | **✔ (objetivo)** |

**Por qué (una frase):** «Aspiramos a Excelente porque el relato está construido para alguien que no programa —gancho,
una analogía, una cifra grande por diapositiva—, el reparto de voces está cerrado y las diez preguntas tienen respuesta
con dato. **Pero lo de «gestiona el tiempo» está sin demostrar hasta que nos cronometren el 11/12**, así que lo digo
como objetivo, no como hecho.»

- **Lo que más me costó fue** explicar el **62,5 %** sin que pareciera una mejora validada, **porque** la corrección
  M-4 se diseñó mirando los fallos del mismo test con el que se mide. Cada vez que recortaba texto para que cupiera en
  una diapositiva, el matiz se caía y había que volver a dejarlo claro: el **43,8 %** sigue siendo la referencia sin
  sesgo y los intervalos se solapan. Lo resolví poniendo la advertencia **en la propia diapositiva 7**, no solo en el
  guion del orador, y repitiéndola en la 10 y en la 11.
- **He usado IA para** ordenar el relato con la pirámide de la comunicación, proponer títulos-conclusión, redactar
  borradores de la plantilla, del guion y de las diapositivas a partir de los documentos del Sprint 16, y generar los
  diagramas. **Y lo que he comprobado a mano es** las **29 cifras** una a una contra `memoria_tecnica.pdf`,
  `model_card.md`, `riesgos_eticos.md` y `metricas_s16.json`; que el 62,5 % va siempre con la advertencia; que el
  «cero invenciones» se atribuye solo a las **16 preguntas del test**; que el **80 %** no aparece nunca como resultado
  conseguido; y que no se ha añadido ningún dato, usuario ni comparación que no estuviera ya en el Sprint 16.
  También ejecuté las **29 pruebas** del demostrador y las cinco escenas de la demo contra `logica.py`, para ver con
  mis ojos que las salidas que enseño son las reales.

---

## 2. Coevaluación

> **Esta parte se rellena el día de las defensas (14/12)**, sobre el trabajo de la persona o el equipo que asigne el
> docente. **Todavía no está asignado**, así que la dejo preparada y **en blanco a propósito**: rellenarla antes sería
> inventarme una observación que no he hecho.

**Trabajo revisado de (persona o equipo):** ⏳ por asignar el 14/12 · **Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?** Marco ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nombrarlo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `presentacion_defensa.pdf` (≤ 12 diapositivas) | ⏳ | |
| `plantilla_storytelling.md` (mensaje único, pirámide, arco) | ⏳ | |
| Defensa en directo (relato, demo y preguntas) | ⏳ | |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | ⏳ | |
| Reproducibilidad | ⏳ | |
| Análisis y comunicación al cliente | ⏳ | |
| IA responsable | ⏳ | |

**Rúbrica del proyecto · criterio I, «Defensa»** (marco el nivel de la defensa que he visto):

| Nivel | Qué se ve | Lo que he visto |
|---|---|---|
| Insuficiente | No presenta todo el equipo o no responde | ⏳ |
| Suficiente | Discurso correcto, demo con fallos | ⏳ |
| Bueno | Relato claro, demo estable, respuestas sólidas | ⏳ |
| Excelente | Además relato memorable, gestiona el tiempo y responde con datos | ⏳ |

- **Lo que está muy bien:** ⏳
- **Lo que yo cambiaría, y por qué:** ⏳
