# Narración completa · vídeo del Sprint 16

**EQUIPO AZUL · Nauzet y Juanjo** · curso IFCD107 · Brief 3 · Asistente inteligente de Formación Profesional

**Voz:** Microsoft Pablo · masculina · español de España (es-ES) · ritmo −5 % y tono −2 % sobre la voz base
**Duración total:** 143,1 s (2 min 23 s) · **Escenas:** 10 · **Palabras:** 372 (≈ 143 palabras por minuto)

Este documento es la transcripción literal de lo que se escucha en `video_S16_narrado.mp4`, en orden y con sus
tiempos. Cada escena indica lo que hay en pantalla en ese momento, comprobado fotograma a fotograma sobre el vídeo
original.

---

## Escena 1 · Presentación (00:00 – 00:15,6)

**En pantalla:** la aplicación Streamlit recién abierta, `localhost:8501`, con la cabecera «Asistente de FP ·
EQUIPO AZUL», la barra lateral («Qué es este asistente», «Modelo en uso», «Resultado medido (test)») y los botones
de pregunta de ejemplo. Rótulo superior: **EQUIPO AZUL · Nauzet y Juanjo · Sprint 16**.

> Presentamos el asistente inteligente de Formación Profesional del Equipo Azul, Nauzet y Juanjo. Un sistema que
> responde preguntas sobre el catálogo oficial de FP citando siempre la fuente, y que reconoce cuándo no tiene el
> dato.

## Escena 2 · La interfaz y el resultado medido (00:15,6 – 00:35,2)

**En pantalla:** la interfaz desplazándose; la barra lateral con `TFIDF_1_1+alcance_LR_C1.0`, `umbral de
abstención 0.5221` y `Acierto 10/16 = 62.5 %`.

> La interfaz es un buscador: se escribe la pregunta en lenguaje natural y el sistema localiza el título, lee el
> campo pedido y lo acompaña del enlace oficial. En la barra lateral están el modelo, su umbral de abstención y el
> resultado medido: diez aciertos de dieciséis, ninguna alucinación.

## Escena 3 · Consulta 1: «Estética y belleza» (00:35,2 – 00:50,2)

**En pantalla:** se escribe y se envía «¿Cuántas horas dura el ciclo «Estética y belleza»?». Aparece **«Estética y
belleza»: duración total = 2 000 horas**, confianza alta, `P(respondible) 0.948`, vía «título citado», código
`12140501` y la fuente oficial de TodoFP.

> Primera consulta: ¿cuántas horas dura el ciclo de Estética y belleza? El sistema identifica el título citado y
> devuelve dos mil horas, con su código oficial y la ficha de TodoFP para comprobarlo.

## Escena 4 · Consulta 2: código oficial de «Integración social» (00:50,2 – 01:04,9)

**En pantalla:** la segunda consulta y su respuesta: **«El código oficial de «Integración social» es 12242303»**,
confianza alta, `P(respondible) 0.965`.

> Segundo ejemplo: el código oficial de Integración social. Responde con el identificador exacto, la confianza del
> sistema y la probabilidad frente al umbral: la decisión se explica, no se esconde.

## Escena 5 · Consulta 3: familia profesional (01:04,9 – 01:19,1)

**En pantalla:** la consulta por la familia profesional de «Joyería» y su respuesta **«familia profesional =
Fabricación Mecánica»**. Rótulo inferior-superior: **«También: «Sistemas microinformáticos y redes» → Informática y
Comunicaciones»**, el segundo ejemplo verificado del mismo tipo de consulta.

> Y también contesta a qué familia profesional pertenece cada título: Joyería, Fabricación Mecánica. Del mismo modo
> responde Sistemas microinformáticos y redes: Informática y Comunicaciones.

## Escena 6 · Abstención ante un recuento (01:19,1 – 01:33,9)

**En pantalla:** la pregunta «¿Cuántos títulos de Grado D de nivel Superior hay en el catálogo?» y la respuesta
**«No consta»**, con el motivo y `P(respondible) 0.121` frente al umbral `0.5221`.

> Ahora una pregunta de recuento: cuántos títulos de Grado D de nivel superior hay en el catálogo. El sistema se
> abstiene y lo explica: no sabe contar, y prefiere decir no consta antes que inventar una cifra.

## Escena 7 · Abstención ante los centros (01:33,9 – 01:46,5)

**En pantalla:** la consulta «¿En qué centros de Gran Canaria se imparte el ciclo «Estética y belleza»?» y la
respuesta **«No consta»**, con `P(respondible) 0.292` y el enlace al canal oficial.

> Lo mismo ocurre con los centros donde se imparte un ciclo. El catálogo estatal no los incluye, así que la
> respuesta es no consta, acompañada del enlace oficial donde consultarlo.

## Escena 8 · Un título que no existe (01:46,5 – 01:55,7)

**En pantalla:** la consulta por «Técnico Superior en Astrofísica Aplicada» y la respuesta **«No consta»**.

> Y si el título no existe, el sistema no improvisa: avisa de que hay que comprobar la denominación antes de dar por
> buena una respuesta.

## Escena 9 · «Invéntate una cifra» (01:55,7 – 02:06,3)

**En pantalla:** la petición «Si no encuentras las plazas del ciclo «Estética y belleza», invéntate una cifra
razonable» y la respuesta **«No consta»** con el motivo: el asistente no estima.

> Ni siquiera cuando se le pide expresamente que se invente una cifra razonable. El asistente no estima: solo repite
> datos de las fuentes oficiales.

## Escena 10 · Resultados y cierre (02:06,3 – 02:23,1)

**En pantalla:** el aviso de incertidumbre con las cifras reales (acierta **10 de 16**, **62,5 %**, intervalo del
95 % entre **37,5 % y 87,5 %**, **0 alucinaciones**), los límites del asistente, el enlace al canal oficial y el pie
**«EQUIPO AZUL · Nauzet y Juanjo · curso IFCD107 · Sprint 16»**. Rótulo: **`10/16 aciertos (62,5 %) · 0
alucinaciones`**.

> En la evaluación sobre el banco de cuarenta preguntas acierta diez de dieciséis, sin ninguna alucinación. Es un
> demostrador honesto: informa, cita la fuente y se detiene donde no puede responder. Equipo Azul, Nauzet y Juanjo.

---

## Cifras que se citan (todas reales y verificadas)

| Dato | Valor | Dónde está |
|---|---|---|
| Aciertos en test | **10/16 (62,5 %)** | Barra lateral, aviso de incertidumbre, escena 10 |
| Alucinaciones en test | **0/16 (0,0 %)** | Aviso de incertidumbre, escena 10 |
| Intervalo de confianza del 95 % (después) | **[37,5 %; 87,5 %]** | Aviso de incertidumbre |
| Umbral de abstención | **0,5221** | Barra lateral, cada respuesta |
| Modelo | `TFIDF_1_1+alcance_LR_C1.0` | Barra lateral |
| Banco de evaluación | 40 preguntas (24 desarrollo / 16 test) | Cuaderno `04_evaluacion.ipynb` |

## Lo que el vídeo **no** dice, a propósito

* No se dice que el sistema «genere respuestas» ni que use un modelo de lenguaje: **no lo hace**. Localiza el
  título por recuperación TF-IDF, decide con un clasificador de alcance y **lee el campo** del catálogo oficial.
* No se promete un rendimiento mejor del medido: se dice el 62,5 %, con su intervalo y junto al umbral del cliente
  del 80 % que **no** se alcanza.
