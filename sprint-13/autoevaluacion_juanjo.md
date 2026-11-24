# Autoevaluación y coevaluación · «Informe visual para dirección»

> **Hoja personal de Juanjo** · EQUIPO AZUL (Nauzet y Juanjo) · IFCD107 · Sprint 13. Rellenada sobre el trabajo de la carpeta de entrega (`informe_visual.md`, `informe_visual_panel.png`, `informe_visual.ipynb`, práctica `S13_01`).

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Juanjo

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿Es una sola página con titular-decisión, 3 o 4 gráficos, 3 viñetas y pie? | Sí: la página lleva titular-decisión, panel de cuatro gráficos, las tres viñetas (qué hemos hecho / qué recomendamos / qué límites) y el pie completo, sin casillas sin rellenar |
| ¿Cada gráfico tiene título-conclusión y ejes con nombre? | Sí: ningún título describe el gráfico; los cuatro dicen una conclusión con su cifra, y los ocho ejes tienen nombre y unidades (el del ahorro, en €) |
| ¿Las barras empiezan en 0, sin 3D y con 3–4 colores con sentido? | Sí: las barras del ahorro arrancan en 0, hay tres colores con significado y no se usa ni 3D ni tarta |
| ¿Las métricas están calculadas sobre el test? | Sí: todas las cifras del informe salen de las 1.500 reservas de prueba; el modelo y el umbral se decidieron en validación, así que el test solo se usó para medir |
| ¿Indicamos con cuántos datos, qué modelo y qué límites? | Sí: el pie dice n = 6.000, periodo, test = 1.500, regresión logística, umbral 0,40, semilla 42 y costes supuestos; los límites están en la tercera viñeta y en «IA responsable» |
| ¿El cuaderno se ejecuta de arriba abajo con semillas fijas? | Sí: *Reiniciar y ejecutar todo* sin errores y sin internet, con `SEMILLA = 42`; el panel se regenera igual |
| ¿Otro equipo entendió la decisión en 30 segundos? | Sí: un lector independiente que no había escrito la página entendió la misma decisión del titular (avisar y pedir depósito a las reservas con 40 % o más de riesgo, para priorizar y nunca para rechazar) y avisó de dos cifras técnicas que reescribimos |
| ¿Está guardado en el repositorio del equipo como semilla de la memoria? | Sí: la carpeta de entrega tiene los tres ficheros del equipo, el `README.md`, la práctica con los ejercicios y las dos hojas de autoevaluación, todas revisadas |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Los cuatro gráficos están calculados sobre el test, con barras desde 0, sin 3D y tres colores con sentido; el ahorro del gráfico coincide con el del cuaderno (15.690 €) y comparamos dos modelos y dos umbrales justificando el 0,40 con los costes de validación. | Ya está en el máximo: repetiría el cálculo con una validación cruzada para ver cuánto baila el umbral. |
| Reproducibilidad | 4 | Otra persona puede hacer *Reiniciar y ejecutar todo* y obtiene el mismo PNG y las mismas cifras; el pie indica datos, modelo, umbral, semilla y versiones, y el README explica cómo repetirlo. | Ya está en el máximo: añadiría el `requirements.txt` con las versiones exactas. |
| Análisis y comunicación al cliente | 4 | El titular dice qué hacer, a quién y con qué efecto en euros; todos los títulos concluyen; las cifras del texto son las del gráfico y el ahorro va cuantificado con recomendación accionable (quién, cuándo, con qué umbral) y sus límites. | Ya está en el máximo: traduciría también el nombre técnico de los canales a como los llama el hotel. |
| IA responsable | 4 | Hay un riesgo específico con cifras (detección del 85 % en la web intermediaria frente al 50 % en el directo; 58 % de falsas alarmas frente al 26 %), su medida, qué se pidió a la IA, qué se revisó y que los datos son sintéticos. | Ya está en el máximo: mediríamos también por tipo de tarifa para ver si hay otro grupo peor atendido. |

- **Lo que más me costó fue** escribir títulos que fueran **conclusiones** y no descripciones, **porque** «Curva ROC» o «importancia de variables» no le dicen nada a Marcos y había que decidir qué conclusión se ve de verdad en cada gráfico; además, cada vez que cambiábamos un título había que volver a ejecutar la celda del panel para que el PNG dijera lo mismo que el texto, y al final el lector de la prueba de los 30 segundos nos marcó el «AP 0,72» y los «0,099 puntos de AUC», que quitamos o explicamos en la misma frase.
- **He usado IA para** quitar jerga de las viñetas, probar titulares y simular al director antes de la *review*, **y lo que he comprobado a mano es** que no cambiaba ninguna cifra al reescribir (15.690 € de ahorro, 34.400 € → 18.710 €, 76 % de detección, 43 % de falsas alarmas, 0,74 de AUC), que esos números son los que imprime el cuaderno y los que enseña el panel, y que el titular elegido seguía siendo verdad y no prometía una causalidad que el modelo no demuestra.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** equipo de referencia del curso «Las Palmeras» (`4_Referencia/entrega_de_referencia`), al no tener otro equipo asignado en la franja de *review*. Leí su informe y ejecuté su cuaderno para comprobar las cifras. **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `informe_visual.md` (su página) | ✔ | El titular se entiende a la primera: qué hacer, a quién y cuánto se ahorra; las tres viñetas son cortas y con cifras, y el pie permite repetirlo |
| `informe_visual_panel.png` | ✔ | Cuatro gráficos con título-conclusión y barras desde 0; el eje Y del gráfico 3 y el eje X del gráfico 4 no tienen nombre, así que una barra queda sin unidad a la vista |
| `informe_visual.ipynb` | ✔ | Ejecutado de nuevo: AUC 0,744 y 16.590 € de ahorro, igual que su informe; el umbral 0,35 está justificado con los costes, pero el barrido se hace sobre el test y sin validación aparte |
| `README.md` y `autoevaluacion_marta.md` | ✔ | Su README cuenta qué entrega, el reparto, cómo repetirlo y el uso de IA; su autoevaluación está rellena y razona un 3 con una prueba, no pone todo en 4 |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | 3 | Cuatro gráficos sobre el test, barras desde 0 y comparación de dos umbrales y dos modelos con los costes; le falta nombre en dos ejes y elegir el umbral sin mirar el test |
| Reproducibilidad | 4 | Su cuaderno se reinicia y ejecuta entero dando las mismas cifras y el mismo panel; el pie lleva datos, modelo, umbral, semilla y versiones |
| Análisis y comunicación al cliente | 4 | Titular-decisión claro, cuatro títulos que concluyen, viñetas sin jerga y cifras coherentes entre texto y gráfico |
| IA responsable | 4 | Riesgo concreto con cifras por canal y medida, uso de la IA declarado y datos sintéticos indicados |

- **Lo que está muy bien:** me ha ayudado que cada viñeta lleve una sola cifra y una acción («de cada 10 avisos, 4 son falsas alarmas»), porque así se lee sin parar; y que la recomendación diga el umbral en porcentaje y no en decimales.
- **Lo que yo cambiaría, y por qué:** pondría nombre al eje Y del gráfico 3 y al eje X del gráfico 4, porque sin nombre no se sabe qué mide la barra ni en qué unidades; y elegiría el umbral en una validación aparte, porque así el ahorro que se cuenta a dirección no queda inflado por haber mirado el test.

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».
