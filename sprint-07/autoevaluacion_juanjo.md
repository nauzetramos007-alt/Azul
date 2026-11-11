# Autoevaluación y coevaluación · «Precio y cancelación»

**Equipo:** AZUL · **Sprint:** S07 · **Persona:** Juanjo
**Rol en este sprint:** responsable técnico (corrección, reproducibilidad y que las cifras coincidan) · **Nivel del equipo:** 🔴 extras

> Las respuestas del «Repaso rápido» son **hechos comprobables** del entregable: se ejecutó el cuaderno y se contrastaron las cifras con el informe. Las valoraciones son mías y las escribo yo.
> **Nota de contexto sobre la sesión del 12/11:** la *review* formal del jueves 12/11 **no se ha celebrado todavía**. Eso **no deja esta hoja a medias**: la coevaluación se hace aquí sobre el trabajo **ya cerrado y verificable** (revisión cruzada del equipo con la rúbrica delante), que es lo que exige la *Definition of Done* antes de subir. Si en la sesión del 12/11 aparece algún dato nuevo, se añadirá a esta misma hoja.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Juanjo

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿La regresión tiene baseline y métricas en euros (MAE, RMSE) y R²? | **Sí**: referencia (precio medio) con MAE 25,564 € y R² −0,002; regresión lineal con MAE 7,239 €, RMSE 9,704 € y R² 0,915; interacciones con MAE 6,758 €, RMSE 8,936 € y R² 0,928. La comparación principal son **3 modelos**; Ridge y Lasso se hacen aparte (629 columnas) como ejercicio de `S07_02` para comprobar que no falta información. |
| ¿La clasificación tiene baseline, matriz de confusión, AUC/AP y umbral justificado? | **Sí**: baseline con 54,1 % de exactitud y 0 % de recall, logística con AUC 0,746 y AP 0,729, matriz de confusión en test con el umbral 0,25 y umbral justificado porque minimiza `FN × 284 € + FP × 103 €`, no porque maximice el F1 (el F1 máximo está en 0,30 y cuesta más). |
| ¿Los costes de FN y FP son hipótesis explícitas con análisis de sensibilidad? | **Sí**: `COSTE_FN = 284 €` y `COSTE_FP = 103 €`, con su razón al lado en el cuaderno y en el informe, y una tabla de sensibilidad con 6 combinaciones (FN el doble, FN la mitad, FP el doble, FP la mitad y errores iguales). |
| ¿La recomendación tiene cifras y límites? | **Sí**: umbral de aviso 0,25; ahorro de 98.153 € (62,7 %) en 1200 reservas y 20.108 € más que el umbral 0,5; y los límites escritos, empezando por «los datos son sintéticos». Del *overbooking* damos un **margen agregado orientativo**, no una orden de sobreventa: sin disponibilidad por fecha de llegada no se puede decidir. |
| ¿No hay fuga de datos y el test se usó una sola vez? | **Sí**: las 15 predictoras se conocen al reservar y `cancelada` está excluida del precio (entrenando con y sin ella: 7,2388 € frente a 7,2448 € de MAE). El umbral sale de `cross_val_predict` sobre *train* y el test se evalúa una sola vez en 3.8; la celda 5.4 ejecuta las comprobaciones automáticas. |
| ¿El cuaderno se ejecuta entero y el README tiene versiones y semilla? | **Sí**: 112 celdas (43 de código), ejecutadas de arriba abajo en una sesión limpia, 0 errores y 12 gráficos. El README incluye `SEMILLA = 42`, las versiones exactas y la tabla que dice de qué celda sale cada cifra del informe. |
| ¿Está subido a Git, con autoevaluación y coevaluación? | **La coevaluación sí está hecha** (parte 2 de esta hoja, con los cuatro criterios puntuados y justificados). **La subida a Git es lo único que falta**: los cinco ficheros están completos y comprobados en local, pero el *commit* y el *push* los tengo que hacer yo con mi cuenta. Por eso me puntúo Reproducibilidad en 3 y no en 4. |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | Además del mínimo y del estándar (baselines, MAE/RMSE en euros, R², matriz, ROC/PR con AUC y AP, umbral por coste con validación cruzada y test usado una sola vez), hay segundo modelo de clasificación comparado (k-NN) y remuestreo aplicado solo en *train*, sin fuga, y las cifras del informe coinciden celda a celda con las del cuaderno. | Nada dentro de este sprint: el nivel 4 se cumple entero. Lo siguiente sería entrenar con pasado y evaluar con futuro (partición temporal) para tener un número más realista que el 0,746 de AUC. |
| Reproducibilidad | **3** | Lo comprobé desde cero: sesión nueva, *Reiniciar y ejecutar todo* siguiendo solo el README, y salieron las mismas cifras; el README da la semilla, las versiones, el orden de ejecución y de qué celda sale cada dato del informe. | **Hacer mi commit y mi push a `sprint-07/`** (el nivel 4 pide commits de personas distintas) y volver a ejecutar el cuaderno desde el repositorio, no desde el portátil. |
| Análisis y comunicación al cliente | **4** | El informe da euros en todas las frases clave (7 € por noche de error, 284 € y 103 € por error, 98.153 € de ahorro), incluye la sensibilidad, los límites, y explica **con qué costes cambiaría la recomendación** y **qué datos del hotel** (disponibilidad por noche, coste real de realojar) harían falta para afinarla. | Preparar dos diapositivas: una con el semáforo de umbrales y otra con las tres palancas comerciales (depósito, tarifa no reembolsable, canal directo) que reducen el riesgo sin modelo. |
| IA responsable | **4** | Riesgo comprobado con datos: el 84,7 % de las reservas de `web_intermediaria` que no cancelaron recibieron falsa alarma, frente al 48,8 % de las directas (1,7×), mientras que por país las tasas están entre el 59 % y el 71 % (sin brecha clara con grupos pequeños). Proponemos medida y advertimos de que los datos son sintéticos. | Añadir una prueba automática de equidad en la celda 5.4: si la tasa de falsa alarma de un canal supera en 15 puntos la media, que el cuaderno avise y proponga quitar la variable. |

- **Lo que más me costó fue** dejar el umbral *fuera* de la mirada del test, **porque** la tentación de probar umbrales «a ver cuál queda mejor» es continua: la solución fue montar el barrido completo con `cross_val_predict` sobre *train* en 3.7 y no escribir ni una línea que use `X_test` hasta 3.8, con una comprobación automática que lo verifica.
- **He usado IA para** montar la estructura del cuaderno por bloques, revisar el código del `ColumnTransformer` y redactar explicaciones didácticas de los *odds ratios*, **y lo que he comprobado a mano es** que el preprocesado se ajusta solo con *train* (va dentro del `Pipeline`, y el remuestreo se aplica únicamente a `X_train`), que las particiones son disjuntas y que las cifras cuadran con el material del curso. También corregí dos afirmaciones del borrador que no se sostenían al ejecutar: el error del precio no es igual en todos los tipos de habitación (5,40 € en estándar frente a 14,58 € en suite) y k-NN resultó ser k = 101, no k ≈ 61.

---

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** Nauzet — su parte del sprint: datos y variables (bloque 0), regresión del precio (bloque 2), análisis económico e IA responsable (bloque 4) e `informe_modelado.md`
**Revisado por (yo):** Juanjo · **Base de la revisión:** los cinco entregables ya cerrados, la rúbrica delante y el cuaderno reejecutado por mí de principio a fin.

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_S07.ipynb` · bloque 0 (datos y variables) | ✔ | La tabla de variables decide columna a columna si el dato existe al reservar, y la comprobación de fuga del 2.9 está hecha **con números** (7,2388 € sin `cancelada` frente a 7,2448 € con ella), no con una frase. |
| `reto_S07.ipynb` · bloque 2 (precio) | ✔ | La comparación se queda en **tres modelos** como máximo y el anexo de Ridge/Lasso está separado y justificado: no compite, pero demuestra que no falta información. La polinómica se prueba con grados 1, 2 y 3 y se explica por qué el 3 sobra. |
| `reto_S07.ipynb` · bloque 4 (economía e IA responsable) | ✔ | El desglose en euros de los errores (12.496 € de FN y 45.835 € de FP) cuadra con el total y con la matriz; la tabla de falsas alarmas por canal permitió señalar un riesgo con datos en lugar de con generalidades. |
| `informe_modelado.md` | ✔ | Cabe en 2–3 páginas y no esconde lo incómodo: avisamos de 952 de 1200 reservas y acertamos el 53 %. Los límites están escritos y el apartado 5 explica de dónde sale cada coste. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | El bloque de precio está limpio: sin `cancelada` en `Xp`, métricas en euros, coeficientes interpretados y residuos analizados por tipo de habitación en lugar de dar por bueno el MAE global. |
| Reproducibilidad | **3** | Ejecuté el cuaderno entero siguiendo el README y obtuve las mismas cifras que el informe, incluido el 6,758 € de MAE y el 58.331 € de coste. Le doy 3 y no 4 porque el nivel 4 exige *commits* de personas distintas y la subida a GitHub aún no se ha hecho; el contenido ya cumple. |
| Análisis y comunicación al cliente | **4** | El análisis económico es lo mejor del entregable: separa temporada alta y baja, calcula el colchón neto de noches, avisa de que es agregado y da una cifra anual marcada como orden de magnitud, no como presupuesto. |
| IA responsable | **4** | Distingue el riesgo real (usar el aviso para denegar o cobrar distinto) del inocuo (priorizar una llamada) y comprueba la tasa de falsa alarma por canal y por país con los datos del *test*. |

- **Lo que está muy bien:** la frase que compara un FN con un FP (284 € frente a 103 €, «un FN cuesta 2,76 veces más»), porque convierte una tabla de métricas en una decisión de negocio que el gerente puede repetir sin ayuda.
- **Lo que yo cambiaría, y por qué:** en el apartado de precio añadiría una **tabla de error por tipo de habitación en porcentaje** y no solo en euros: en euros el error de las suites asusta (14,58 €) y en porcentaje es igual que el de las estándar (≈8 %), así el cliente no se lleva una impresión peor de la real. También acortaría un poco más el apartado 2 del informe, que es el más técnico.

> Se valora el **trabajo**, no a la persona. Esta coevaluación se apoya en evidencias que cualquiera puede repetir: la ejecución del cuaderno, la tabla de costes por temporada, las tasas de falsa alarma por canal y el propio informe.
