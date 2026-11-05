# Autoevaluación y coevaluación · «¿La ocupación depende de esto?»

**Nombre:** Nauzet
**Equipo:** AZUL · **Compañero de equipo:** Juanjo · **Sprint:** 05 · *Matemáticas y estadística en código*

> **Cómo está rellenada esta hoja.** Los hechos, las cifras y las comprobaciones son los que constan en el
> cuaderno `S05_07_reto_ocupacion.ipynb` y en el `README.md` del equipo (apartados 8 y 9): están verificados y se
> pueden repetir. Los apartados marcados con **⚠️** son **reflexión personal** y solo los puede escribir Nauzet:
> no se han rellenado desde fuera para no inventar opiniones. Las puntuaciones están **propuestas a partir de la
> evidencia comprobada**: confírmalas o corrígelas tú.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Nauzet

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿Todos los puntos de control (`assert`) del cuaderno pasan? | **Sí.** Los cuatro (`Punto de control 1, 2, 3 y 4 superado`) en una ejecución limpia de arriba abajo, sin errores. |
| ¿Existe `turisdata_reto.db` con la tabla `ocupacion_diaria` y 1096 filas? | **Sí.** Tabla `ocupacion_diaria`, índice `idx_ocupacion_fecha` y 1096 filas; se comprobó borrando el archivo y volviendo a ejecutar el cuaderno. |
| ¿La regresión desde cero coincide con `statsmodels` y hay curva de aprendizaje? | **Sí.** Diferencias menores de 1,2e-08 en los tres coeficientes; curva de aprendizaje con el MSE bajando de 3081 a 55,95 y aplanándose. |
| ¿Hay un p-valor, un intervalo y un tamaño de efecto **interpretados con palabras**? | **Sí.** p de la temperatura 0,4805 · IC del festivo (7,355 ; 10,867) · tamaño del efecto +9,11 puntos = +13,3 % sobre la media, explicados en la sección 5 del cuaderno. |
| ¿La respuesta al cliente tiene ≤ 150 palabras, con recomendación y límites? | **Sí.** 147 palabras, contadas con `len(texto.split())` y con `assert` en el cuaderno; lleva cifras con intervalo, recomendación, límites y cautela de IA. |
| ¿Los gráficos tienen título y ejes en español? | **Sí.** Los seis gráficos: título, ejes con unidades (°C y %) y leyenda donde hace falta. |
| ¿Funciona *Reiniciar y ejecutar todo* sin errores? | **Sí.** Verificado con una ejecución completa en kernel limpio (equivalente a *Reiniciar y ejecutar todo*). |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | Pasan los cuatro puntos de control, la regresión coincide con `statsmodels` y además comparé seis tasas de aprendizaje diciendo cuál converge (0,5 en 1 época; 0,1 en 21; 0,01 en 224) y cuál no (1,0 oscila; 1,1 se dispara). | Nada pendiente en este criterio; como mejora, añadiría el precio medio como variable de control y comprobaría si el efecto del festivo cambia. |
| Reproducibilidad | **3** | El cuaderno se ejecuta entero desde cero, con semilla fija y el CSV en `data/`, y la base se regenera sola; falta probarlo en una sesión nueva de Colab y anotar las versiones con `!pip freeze` para el 4. | Ejecutarlo en Colab desde cero y añadir la celda `!pip freeze` con las versiones ajenas a las de por defecto. |
| Análisis y comunicación al cliente | **4** | La respuesta contesta a las dos preguntas con cifra e incertidumbre, da recomendación concreta, dice qué no se puede afirmar y expliqué con el control por mes por qué la pendiente pasa de −1,86 a −0,09. | Ya está en el nivel alto; podría añadir una comparación con septiembre (el mes más flojo) para hacer la recomendación de personal más concreta. |
| IA responsable | **3** | La celda «Uso de IA» dice qué se pidió, qué se comprobó y qué se cambió, y cuenta un fallo detectado al comparar con el cuaderno (el +16 que era diferencia bruta frente al +9,11 del modelo con control). Para el 4 falta que Juanjo y yo expliquemos el gradiente de viva voz en la review. | Preparar la explicación de `gradiente_mse` y `entrenar` línea a línea para la review, sin mirar el cuaderno. |

- **Lo que más me costó fue** ⚠️ *(a completar por Nauzet)* **, porque** ⚠️ *(a completar por Nauzet)*.
  *Pista para rellenarlo con algo real de este sprint (documentado en el README, apartado 9): (a) entender por qué
  nuestro intercepto salía 68,49 y el de `statsmodels` 107,73 y descubrir que era un problema de unidades y no un
  error; (b) distinguir la diferencia bruta de medias (+16 puntos) del efecto con control (+9,11); (c) elegir la
  tasa de aprendizaje y entender por qué 1,0 ya no converge. Elige el que más te costó a ti y explica por qué.*

- **He usado IA para** estudiar el material del sprint, contrastar los requisitos de la rúbrica antes de programar y
  revisar la redacción de la respuesta al cliente sin cambiar las cifras, **y lo que he comprobado a mano es**
  *(⚠️ confirma tú mismo estas comprobaciones antes de darlo por bueno)*: que la derivación de la función de coste
  lleva al gradiente `(2/n)Xᵀ(Xw−y)`, que cada cifra de los textos coincide con la salida real de las celdas
  (−1,86 · −0,09 · +9,11 · (7,355 ; 10,867) · p = 0,4805 · R² = 0,5793), que la base tiene 1096 filas con el
  índice `idx_ocupacion_fecha` y que el CSV es el oficial sin modificar.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** Juanjo (equipo AZUL) — **Revisado por (yo):** Nauzet

> **Estado:** la revisión **técnica** de los entregables está hecha y es la que se refleja abajo (hechos
> comprobables). La **valoración personal** de esta sección es la que se escribe **durante la review**: no se
> rellena desde fuera.

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `S05_07_reto_ocupacion.ipynb` (§3 · regresión desde cero) | **✔** | `gradiente_mse` y `entrenar` escritos sin `scikit-learn`; el modelo simple da −1,860 puntos/°C y el de control −0,089 y +9,111. La curva de aprendizaje baja y se aplana. |
| `S05_07_reto_ocupacion.ipynb` (§5 · seguridad estadística) | **✔** | p-valor, intervalo y tamaño del efecto, los tres explicados con palabras y con las cifras del cuaderno; distingue significación de relevancia. |
| `S05_07_reto_ocupacion.ipynb` (§6 · respuesta al cliente) | **✔** | 147 palabras, con cifra e intervalo para la temperatura y para los festivos, recomendación, límites y frase de IA responsable. Se entiende sin saber estadística. |
| `sprint-05/turisdata_reto.db` | **✔** | Tabla `ocupacion_diaria` con 1096 filas e índice `idx_ocupacion_fecha`. |
| `sprint-05/autoevaluacion_Juanjo.md` | **✔** | Sigue la plantilla oficial, con la autoevaluación y la coevaluación en el mismo archivo. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Los cuatro puntos de control pasan y los tres coeficientes coinciden con `statsmodels` con diferencias menores de 1,2e-08. |
| Reproducibilidad | **3** | Ejecución limpia sin errores y base regenerable; falta la prueba en Colab y las versiones con `!pip freeze`. |
| Análisis y comunicación al cliente | **4** | Responde a las dos preguntas con incertidumbre, recomienda por calendario y no por el termómetro, y explica por qué correlación no es causalidad. |
| IA responsable | **3** | Declara el uso de IA y cuenta un fallo detectado; falta la explicación verbal del gradiente en la review. |

- **Lo que está muy bien:** ⚠️ *(a completar por Nauzet en la review)*
  *Pista: la parte de interpretación estadística está muy trabajada — el p-valor alto de la temperatura se explica
  como «estos datos no bastan para afirmarlo» y no como «no hay efecto», que es el error típico.*

- **Lo que yo cambiaría, y por qué:** ⚠️ *(a completar por Nauzet en la review)*
  *Pista: el modelo no usa `precio_medio` aunque está en los datos y correlaciona +0,60 con la ocupación; incluirlo
  como control sería la mejora más rentable del análisis.*

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».
