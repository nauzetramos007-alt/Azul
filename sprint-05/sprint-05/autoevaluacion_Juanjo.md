# Autoevaluación y coevaluación · «¿La ocupación depende de esto?»

**Nombre:** Juanjo
**Equipo:** AZUL · **Compañero de equipo:** Nauzet · **Sprint:** 05 · *Matemáticas y estadística en código*

> **Cómo está rellenada esta hoja.** Los hechos, las cifras y las comprobaciones son los que constan en el
> cuaderno `S05_07_reto_ocupacion.ipynb` y en el `README.md` del equipo (apartados 8 y 9): están verificados y se
> pueden repetir. Los apartados marcados con **⚠️** son **reflexión personal** y solo los puede escribir Juanjo:
> no se han rellenado desde fuera para no inventar opiniones. Las puntuaciones están **propuestas a partir de la
> evidencia comprobada**: confírmalas o corrígelas tú.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Juanjo

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿Todos los puntos de control (`assert`) del cuaderno pasan? | **Sí.** Los cuatro, seguidos y sin errores en una ejecución limpia del cuaderno. |
| ¿Existe `turisdata_reto.db` con la tabla `ocupacion_diaria` y 1096 filas? | **Sí.** 1096 filas, índice `idx_ocupacion_fecha`, y la primera fila (`2023-01-01 · 89.0 · 18.1 · 1 · 97.43`) coincide con el CSV oficial. |
| ¿La regresión desde cero coincide con `statsmodels` y hay curva de aprendizaje? | **Sí.** La tabla `comparacion` da las tres filas iguales hasta la tercera cifra decimal; el MSE baja de 3081,26 a 55,95 y se aplana en las primeras ~50 épocas. |
| ¿Hay un p-valor, un intervalo y un tamaño de efecto **interpretados con palabras**? | **Sí.** Temperatura con control: p = 0,4805. Festivo: +9,11 puntos, IC 95 % (7,355 ; 10,867), un +13,3 % sobre la media. Están explicados en la sección 5 y en el extra de causalidad. |
| ¿La respuesta al cliente tiene ≤ 150 palabras, con recomendación y límites? | **Sí.** 147 palabras, con cifra e intervalo de cada efecto, recomendación por calendario, límites y aviso de IA responsable. |
| ¿Los gráficos tienen título y ejes en español? | **Sí.** Cajas por mes, dispersión temperatura-ocupación por tipo de día y evolución mensual de ocupación y temperatura, todos con título, ejes con unidades y comentario. |
| ¿Funciona *Reiniciar y ejecutar todo* sin errores? | **Sí.** Comprobado con una ejecución completa desde cero, borrando antes la base de datos para verificar que se regenera. |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | Pasan los cuatro puntos de control y la implementación propia del descenso del gradiente coincide con `statsmodels` (diferencias de 1e-08), con el p-valor, el intervalo y el R² = 0,5793 bien calculados. | Comprobaría el modelo con más épocas y una tasa intermedia (0,2) para ver cuánto se gana, aunque ya converge con 0,1. |
| Reproducibilidad | **3** | Se ejecuta entero sin errores y con semilla fija, y la base se regenera sola; para el 4 falta probarlo en una sesión nueva de Colab y anotar las versiones. | Ejecutarlo en Colab desde cero y guardar la salida de `!pip freeze`. |
| Análisis y comunicación al cliente | **4** | La respuesta responde a las dos preguntas con cifra e incertidumbre, da una recomendación concreta, dice qué no se puede afirmar y el p-valor y el tamaño del efecto se explican con palabras. | Añadiría una frase con el efecto de los festivos en términos de personal (por ejemplo, refuerzo en los 61 días festivos del año). |
| IA responsable | **3** | La celda «Uso de IA» dice qué se pidió, qué se comprobó a mano y qué se cambió, y reconoce un fallo detectado al comparar con el cuaderno; para el 4 falta que expliquemos el gradiente de viva voz en la review. | Preparar la explicación de por qué el gradiente es `(2/n)Xᵀ(Xw−y)` y qué hace cada símbolo. |

- **Lo que más me costó fue** ⚠️ *(a completar por Juanjo)* **, porque** ⚠️ *(a completar por Juanjo)*.
  *Pista para rellenarlo con algo real de este sprint (documentado en el README, apartado 9): (a) entender por qué
  al controlar el mes la pendiente de la temperatura cae de −1,86 a −0,09 y cómo explicarlo sin hablar de
  causalidad; (b) explicar la diferencia entre significación estadística y relevancia práctica; (c) redactar la
  respuesta al cliente en 150 palabras sin perder las cifras ni la incertidumbre. Elige el que más te costó a ti.*

- **He usado IA para** repasar la interpretación estadística (p-valor, intervalo y tamaño del efecto) y ajustar la
  redacción de la respuesta al cliente al límite de 150 palabras sin tocar ninguna cifra, **y lo que he comprobado
  a mano es** *(⚠️ confirma tú mismo estas comprobaciones antes de darlo por bueno)*: que cada cifra de la
  respuesta sale de la salida del cuaderno (1,86 · −0,09 · 9,1 · −2,00 a −1,72 · −0,34 a +0,16 · 7,4 a 10,9 ·
  p = 0,48 · R² = 0,58) y que las medias por tipo de día son 83,9 % frente a 67,6 % sobre los 61 días festivos
  de los 1096.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Nauzet (equipo AZUL) — **Revisado por (yo):** Juanjo

> **Estado:** la revisión **técnica** de los entregables está hecha y es la que se refleja abajo (hechos
> comprobables). La **valoración personal** de esta sección es la que se escribe **durante la review**: no se
> rellena desde fuera.

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `S05_07_reto_ocupacion.ipynb` (§1 · base de datos) | **✔** | `to_sql` con `replace`, índice `idx_ocupacion_fecha`, lectura con SQL y columna `mes` calculada con `CAST(SUBSTR(fecha, 6, 2) AS INTEGER)`. El punto de control 1 pasa. |
| `sprint-05/turisdata_reto.db` | **✔** | 1096 filas, 5 columnas y el índice; la primera fila coincide con el CSV oficial. |
| `S05_07_reto_ocupacion.ipynb` (§4 · contraste con la librería) | **✔** | Tabla `comparacion` de 3 × 2 con las dos columnas prácticamente idénticas, y el intercepto comparado correctamente en unidades originales (107,7337 las dos veces). |
| `S05_07_reto_ocupacion.ipynb` (extra · tasas de aprendizaje) | **✔** | Tabla con seis tasas y la época en la que converge cada una; se ve que 0,5 converge en 1 época, 0,1 en 21, 0,01 en 224, y que 1,0 y 1,1 no convergen. |
| `sprint-05/autoevaluacion_Nauzet.md` | **✔** | Sigue la plantilla oficial, con la autoevaluación y la coevaluación en el mismo archivo. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Los cuatro puntos de control pasan y la base de datos se regenera correctamente al ejecutar el cuaderno desde cero. |
| Reproducibilidad | **3** | Ejecución limpia sin errores, semilla fija y CSV en `data/`; falta la prueba en Colab y las versiones de las librerías copiadas de la sesión real. |
| Análisis y comunicación al cliente | **4** | La explicación del control por mes es la pieza que evita una recomendación equivocada al cliente: se entiende por qué la pendiente simple engaña. |
| IA responsable | **3** | Declara el uso de IA y describe fallos concretos detectados; falta la explicación verbal del gradiente en la review. |

- **Lo que está muy bien:** ⚠️ *(a completar por Juanjo en la review)*
  *Pista: la base de datos y la comparación con `statsmodels` están muy cuidadas — incluso se corrigió la
  comparación del intercepto, que a primera vista parecía un error y era un problema de unidades.*

- **Lo que yo cambiaría, y por qué:** ⚠️ *(a completar por Juanjo en la review)*
  *Pista: añadiría el `precio_medio` como variable de control, porque correlaciona +0,60 con la ocupación y podría
  estar recogiendo parte del efecto que ahora atribuimos al mes.*

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».
