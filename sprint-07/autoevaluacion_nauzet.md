# Autoevaluación y coevaluación · «Precio y cancelación»

**Equipo:** AZUL · **Sprint:** S07 · **Persona:** Nauzet
**Rol en este sprint:** Scrum Master (tiempos, tablero y que el cuaderno se entregue completo) · **Nivel del equipo:** 🔴 extras

> Las respuestas del «Repaso rápido» son **hechos comprobables** del entregable: se ejecutó el cuaderno y se contrastaron las cifras con el informe. Las valoraciones son mías y las escribo yo.
> **Nota de contexto sobre la sesión del 12/11:** la *review* formal del jueves 12/11 **no se ha celebrado todavía**. Eso **no deja esta hoja a medias**: la coevaluación se hace aquí sobre el trabajo **ya cerrado y verificable** (revisión cruzada del equipo con la rúbrica delante), que es exactamente lo que exige la *Definition of Done* antes de subir. Si en la sesión del 12/11 aparece algún dato nuevo, se añadirá a esta misma hoja.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Nauzet

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿La regresión tiene baseline y métricas en euros (MAE, RMSE) y R²? | **Sí**: referencia con MAE 25,564 € y R² −0,002; regresión lineal con MAE 7,239 €, RMSE 9,704 € y R² 0,915; con interacciones, MAE 6,758 € y R² 0,928, todo medido en las mismas 1200 reservas de *test*. Ridge y Lasso quedan aparte, como ejercicio complementario, porque la comparación principal son tres modelos. |
| ¿La clasificación tiene baseline, matriz de confusión, AUC/AP y umbral justificado? | **Sí**: baseline «nunca cancela» (54,1 % de exactitud y 0 % de recall), logística con AUC 0,746 y AP 0,729, matriz de confusión con el umbral 0,25 (VN 204 · FP 445 · FN 44 · VP 507) y umbral justificado por coste, no por F1. |
| ¿Los costes de FN y FP son hipótesis explícitas con análisis de sensibilidad? | **Sí**: `COSTE_FN = 284 €` (0,5 × 5,52 noches × 102,87 €) y `COSTE_FP = 103 €` (una noche de realojo), cada uno con su frase de razón, más una tabla de sensibilidad de 6 hipótesis donde el umbral se mueve entre 0,15 y 0,50. |
| ¿La recomendación tiene cifras y límites? | **Sí**: aviso con umbral 0,25, ahorro de 98.153 € (62,7 %) en 1200 reservas y 6 límites escritos. El *overbooking* se presenta como **análisis orientativo**, no como instrucción: el colchón de +422 noches es agregado y falta la disponibilidad por fecha de llegada. |
| ¿No hay fuga de datos y el test se usó una sola vez? | **Sí**: solo variables conocidas al reservar; `cancelada` queda fuera del precio y lo demostramos con números (MAE 7,2388 € sin ella frente a 7,2448 € con ella). El umbral se elige en 3.7 con `cross_val_predict` sobre *train* y el test se abre una sola vez en 3.8. |
| ¿El cuaderno se ejecuta entero y el README tiene versiones y semilla? | **Sí**: 112 celdas (43 de código), *Restart & Run all* con **0 errores** y 12 gráficos; el README lleva `SEMILLA = 42`, las versiones (Python 3.12.4 · scikit-learn 1.9.1…), el orden de ejecución y de qué celda sale cada cifra del informe. |
| ¿Está subido a Git, con autoevaluación y coevaluación? | **La coevaluación sí está hecha** (parte 2 de esta hoja, con los cuatro criterios puntuados y justificados). **La subida a Git es lo único que falta**: los cinco ficheros están terminados y comprobados en local, pero el *commit* y el *push* los tengo que hacer yo con mi cuenta de GitHub. Por eso me puntúo Reproducibilidad en 3 y no en 4. |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | Precio y cancelación tienen *baseline*, métricas en euros, R², matriz, ROC/PR con AUC y AP y umbral elegido por coste con validación cruzada sobre *train*; además hay un segundo modelo (k-NN) comparado y el remuestreo hecho solo en *train*, y las cifras del informe coinciden con las del cuaderno. | Nada dentro de este sprint: el nivel 4 se cumple entero. La siguiente mejora real es una **partición temporal** (entrenar con 2024 y evaluar con 2025) y un **umbral por temporada**. |
| Reproducibilidad | **3** | Reejecuté el cuaderno en una sesión limpia con *Reiniciar y ejecutar todo* y salieron las mismas cifras siguiendo solo lo que dice el README, que indica semilla, versiones, orden de ejecución y de qué celda sale cada dato. | **Subir a GitHub el cuaderno y el informe con un commit mío** (eso es lo que exige el nivel 4, junto con el *commit* de Juanjo) y repetir la ejecución desde el repositorio, no desde local. |
| Análisis y comunicación al cliente | **4** | El resumen está en euros (6,76 €/noche de error, 284 € y 103 € por error, 98.153 € de ahorro), incluye la sensibilidad con 6 hipótesis, los límites, y dice **con qué costes cambiaría la recomendación** (umbral 0,15–0,40) y **qué datos del hotel** harían falta para afinarla. | Escribir una versión de **una página** para imprimir y llevar a la reunión, con el semáforo de umbrales en verde/ámbar/rojo. |
| IA responsable | **4** | Comprobamos un riesgo con los datos del *test*: el 84,7 % de las reservas de `web_intermediaria` que no cancelaron recibieron falsa alarma, frente al 48,8 % de las directas (1,7 veces más); por país no hay brecha significativa (59–71 %). Proponemos una medida concreta y recordamos que los datos son sintéticos. | Añadir una comprobación automática que avise si la tasa de falsa alarma de un canal o país se separa más de 15 puntos de la media, y ejecutarla en cada reentrenamiento. |

- **Lo que más me costó fue** escribir los costes de forma que se puedan defender delante del cliente, **porque** una cifra inventada hunde todo el análisis: tuve que justificar el 284 € con la cuenta de la reserva media y comprobar después que la recomendación aguanta aunque solo se revenda el 30 % de las noches.
- **He usado IA para** entender cómo leer una curva precisión–recall frente a una ROC con clases desbalanceadas y para ordenar la redacción del informe, **y lo que he comprobado a mano es** todas las cifras: reejecuté el cuaderno entero y contrasté los valores con los esperados del material del curso (102,87 €/noche, 5,52 noches, tabla 25,564 / 7,239 / 6,758 €, umbral 0,25, 156.484 / 78.439 / 58.331 €, AUC 0,746, AP 0,729). También comprobé a mano la aritmética del coste: 44 FN × 284 € + 445 FP × 103 € = 58.331 €.

---

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** Juanjo — su parte del sprint: hipótesis de coste (bloque 1), clasificación (bloque 3), `README.md`, versiones y reproducibilidad
**Revisado por (yo):** Nauzet · **Base de la revisión:** los cinco entregables ya cerrados, con la rúbrica de `entrega_y_rubrica.md` delante y el cuaderno reejecutado por mí de principio a fin.

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_S07.ipynb` · bloque 1 (hipótesis de coste) | ✔ | Los dos costes son variables del cuaderno (`COSTE_FN`, `COSTE_FP`) y cada una lleva su razón en el comentario. Hay además una celda que prueba qué pasa si solo se revende el 30 % o el 70 % de las noches: eso es lo que impide que las cifras parezcan inventadas. |
| `reto_S07.ipynb` · bloque 3 (clasificación) | ✔ | Orden impecable: el umbral se elige en 3.7 con `cross_val_predict` sobre *train* y el test se abre después, en 3.8. La matriz de confusión y las curvas ROC/PR tienen título y ejes en español, así que se leen sin saber inglés. |
| `reto_S07.ipynb` · ejecución completa | ✔ | Lo ejecuté en sesión limpia: 112 celdas (43 de código), 0 errores y 12 gráficos. Las cifras coinciden con las del informe. |
| `README.md` | ✔ | Trae semilla, versiones, orden de ejecución y la tabla de «de qué celda sale cada cifra del informe», que es lo que me permitió comprobar el trabajo sin preguntarle nada. La declaración de uso de la IA incluye los fallos concretos que corregimos. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | La clasificación está completa y bien ordenada: *baseline*, logística, k-NN comparado, desbalanceo probado en lugar de supuesto y umbral atado a los costes. No encontré ninguna variable que no se conozca al reservar. |
| Reproducibilidad | **3** | Seguí el README y obtuve las mismas cifras (0,746 · 0,729 · 58.331 €), con semilla y versiones indicadas. Le doy 3 y no 4 porque el nivel 4 exige *commits* de personas distintas en `sprint-07/` y la subida a GitHub aún no se ha hecho; en cuanto esté, sube a 4 sin cambiar nada del contenido. |
| Análisis y comunicación al cliente | **4** | La explicación de los *odds ratios* en lenguaje de hotel («el depósito y la tarifa no reembolsable son la mejor vacuna») es lo que más ayuda a que el gerente decida sin saber qué es un AUC. |
| IA responsable | **4** | Además de nombrar los riesgos, comprobó la tasa de falsa alarma por canal y por país con números del *test* (84,7 % frente a 48,8 %), propuso una medida concreta y avisó de que los datos son sintéticos. |

- **Lo que está muy bien:** la tabla de umbrales calculada solo con *train*, que enseña que el **F1 máximo está en 0,30 y el coste mínimo en 0,25**. Es la mejor prueba de que el umbral se elige con euros y no con una métrica de manual, y es el argumento que llevaremos a la reunión con el gerente.
- **Lo que yo cambiaría, y por qué:** añadiría al cuaderno una **gráfica única de coste por reserva** (48,61 € con el modelo frente a 130,40 € sin modelo), porque es la cifra que el gerente repite en la reunión y en una tabla numérica se pierde. Y pondría en el `README` una línea con el comando exacto para volver a lanzar la ejecución completa, para que otra persona no tenga que buscarlo.

> Se valora el **trabajo**, no a la persona. Esta coevaluación se apoya en evidencias que cualquiera puede repetir: la ejecución del cuaderno, la matriz de confusión, la tabla de costes y el propio `README`.
