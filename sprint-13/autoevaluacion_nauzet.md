# Autoevaluación y coevaluación · «Informe visual para dirección»

> **Hoja personal de Nauzet** · EQUIPO AZUL (Nauzet y Juanjo) · IFCD107 · Sprint 13. Rellenada sobre el trabajo de la carpeta de entrega (`informe_visual.md`, `informe_visual_panel.png`, `informe_visual.ipynb`, práctica `S13_01`).

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Nauzet

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿Es una sola página con titular-decisión, 3 o 4 gráficos, 3 viñetas y pie? | Sí: titular-decisión con la cifra en euros, los **cuatro** gráficos en el panel, tres viñetas (hecho / recomendamos / límites) y pie con datos, modelo, umbral, semilla y versiones |
| ¿Cada gráfico tiene título-conclusión y ejes con nombre? | Sí: los cuatro títulos afirman algo con su cifra y los **ocho ejes** tienen nombre (comprobado en la figura: ni el título ni `set_xlabel`/`set_ylabel` de los cuatro ejes están vacíos) |
| ¿Las barras empiezan en 0, sin 3D y con 3–4 colores con sentido? | Sí: el eje del ahorro va de 0 a 40.592 €, y los colores tienen significado (azul = modelo, gris = sin modelo, verde = con modelo); nada de 3D ni de tartas |
| ¿Las métricas están calculadas sobre el test? | Sí: matriz, ROC, precisión media, importancia y ahorro salen de las **1.500 reservas de prueba**; el modelo y el umbral se eligieron con las **900 de validación** y el test se abrió una sola vez |
| ¿Indicamos con cuántos datos, qué modelo y qué límites? | Sí: pie con n = 6.000, llegadas del 13/01/2024 al 04/12/2026, test = 1.500, regresión logística, umbral 0,40, semilla 42, costes supuestos y límites; la tercera viñeta declara los datos sintéticos y dónde falla más |
| ¿El cuaderno se ejecuta de arriba abajo con semillas fijas? | Sí: *Reiniciar y ejecutar todo* sin internet y sin errores en los dos cuadernos, con `SEMILLA = 42`, y se regenera **el mismo PNG** (idéntico byte a byte) |
| ¿Otro equipo entendió la decisión en 30 segundos? | Sí: un lector independiente que no había escrito la página dijo «que recepción e Ingresos llamen y pidan depósito, desde el lunes, a toda reserva con riesgo de cancelar del 40 % o más: como lista de prioridades, nunca para rechazar reservas»; también marcó dos cifras técnicas y se reescribieron |
| ¿Está guardado en el repositorio del equipo como semilla de la memoria? | Sí: en la carpeta de entrega están los tres ficheros del equipo, el `README.md`, la práctica y las dos autoevaluaciones, comprobados; el *commit* lo hace cada persona con su cuenta |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 4 | Cuatro gráficos sobre el test, con barras desde 0, sin 3D y tres colores con sentido; el ahorro del panel (15.690 €) coincide con la celda de cálculos; comparamos dos modelos y dos umbrales (18.710 € / 20.340 € / 19.010 € / 21.170 €) y el 0,40 se justifica por coste en validación. | Ya está en el máximo: lo siguiente sería calibrar las probabilidades y comprobar la estabilidad con validación cruzada de 5 grupos. |
| Reproducibilidad | 4 | Ejecuté los dos cuadernos de arriba abajo y sin internet: salieron el mismo PNG y las mismas cifras; el pie indica datos, modelo, umbral, semilla y versiones, y el PNG va junto al informe. | Ya está en el máximo: añadiría un `requirements.txt` con las versiones exactas de las librerías. |
| Análisis y comunicación al cliente | 4 | Titular-decisión con acción, a quién y cuánto se ahorra; los cuatro títulos son conclusiones; las tres viñetas van sin jerga; las cifras del texto coinciden con las del gráfico y un lector sin contexto entendió la misma decisión en 30 segundos. | Ya está en el máximo: cuantificaría el ahorro en euros por trimestre para todo el hotel, no solo por 1.500 reservas. |
| IA responsable | 4 | Riesgo medido por canal (85 % de detección en la web intermediaria frente al 50 % en el directo; 58 % de falsas alarmas frente al 26 %) y por país (74 %–87 %), con la medida de no usarlo para negar reservas y revisarlo cada trimestre, más qué se pidió a la IA y qué se revisó. | Ya está en el máximo: mediría también por tipo de tarifa y por tamaño de grupo. |

- **Lo que más me costó fue** separar la validación del test y aceptar el resultado honesto, **porque** la plantilla del curso elige el umbral barriendo el test y así sale un ahorro de 16.590 € con umbral 0,35, mientras que eligiéndolo sin mirar el test (0,40, en validación) el ahorro que se puede anunciar es 15.690 €. Publicar el número bonito era tentador y habría sido engañarnos a nosotros mismos: el informe lo dice con el umbral elegido y, además, enseña las dos cifras comparadas.
- **He usado IA para** explicar la importancia por permutación, revisar la redacción de los títulos y hacer de lector no técnico en la prueba de los 30 segundos, **y lo que he comprobado a mano es** que cada cifra sale de la ejecución del cuaderno (15.690 € de ahorro, 76 % de cancelaciones detectadas, 43 % de falsas alarmas entre quien no cancela, AUC 0,74), que los ocho ejes del panel tienen nombre, que el PNG que se entrega es el que genera el cuaderno y que un borrador de la IA («el depósito evita las cancelaciones») afirmaba una causa que el gráfico no demuestra, así que se descartó.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** equipo de referencia del curso «Las Palmeras» (`4_Referencia/entrega_de_referencia`), al no tener otro equipo asignado en la franja de *review*. Ejecuté su cuaderno para comprobar sus cifras. **Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `informe_visual.md` (su página) | ✔ | Titular-decisión con acción y euros, cuatro títulos-conclusión, tres viñetas sin jerga, IA responsable y pie con datos, modelo, umbral, semilla y versiones: se lee en menos de un minuto |
| `informe_visual_panel.png` | ✔ | Cuatro gráficos calculados sobre el test, con barras desde 0 y títulos-conclusión; pero el eje Y del gráfico 3 y el eje X del gráfico 4 están **sin nombre** |
| `informe_visual.ipynb` | ✔ | Lo reinicié y ejecuté: salen AUC 0,744, 34.400 € → 17.810 € y 16.590 € de ahorro, **las mismas cifras de su informe**; el umbral 0,35 está justificado barriendo los costes, aunque ese barrido se hace **sobre el test**, sin validación aparte |
| `README.md` y `autoevaluacion_marta.md` | ✔ | El README explica qué se entrega, el reparto, cómo repetirlo y el uso de IA; la autoevaluación está completa y se pone un 3 en comunicación con un motivo concreto |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | 3 | Cuatro gráficos sobre el test, barras desde 0, sin 3D, y compara dos umbrales y dos modelos con los costes; pero dos ejes no tienen nombre y el umbral se elige mirando el test, así que el ahorro publicado es algo optimista |
| Reproducibilidad | 4 | Reinicié y ejecuté su cuaderno y salieron las mismas cifras y el mismo panel; el pie indica datos, modelo, umbral, semilla y versiones, y el README explica cómo repetirlo |
| Análisis y comunicación al cliente | 4 | Titular con acción, a quién y cuánto; títulos que concluyen y viñetas sin jerga; las cifras del texto coinciden con las del cuaderno |
| IA responsable | 4 | Riesgo por canal con cifras (65 % de falsas alarmas en la web intermediaria frente al 29 % en el directo) y medida concreta; dice qué se pidió a la IA y que los datos son sintéticos |

- **Lo que está muy bien:** me ha ayudado que el titular diga «pedir depósito **y** avisar» con la cifra de ahorro al lado, y que la matriz de confusión esté en porcentajes: se entiende sin saber estadística.
- **Lo que yo cambiaría, y por qué:** pondría nombre al eje Y del gráfico 3 y al eje X del gráfico 4, porque es una de las reglas del sprint y sin el nombre no se sabe qué mide la barra; y separaría una validación para elegir el 0,35, porque elegirlo con el test infla el ahorro que se anuncia a dirección.

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».
