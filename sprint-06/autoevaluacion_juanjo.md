# Autoevaluación y coevaluación · «Datos sucios, cliente impaciente»

**Equipo:** AZUL · **Sprint:** S06 · **Persona:** Juanjo
**Rol en este sprint:** Responsable técnico (corrección y que se pueda repetir) · **Nivel del equipo:** 🟡 estándar + extras 🔴

> Las actividades del sprint (inventario, limpieza, *pipeline*, *baseline*, informe y README) las
> hemos hecho **conjuntamente** Nauzet y Juanjo: las respuestas de abajo son sobre el trabajo del
> equipo, no sobre una parte aislada de una persona.

---

## 1. Autoevaluación

**Nombre:** Juanjo

### Repaso rápido (Sí / No / A medias)

| Pregunta | Mi respuesta | Prueba |
|---|---|---|
| ¿El informe recoge todos los defectos con causa probable y tratamiento? | **Sí** | 10 defectos con las 8 columnas de la plantilla, los 3 más graves destacados y 7 preguntas al cliente con lo que se hace mientras tanto |
| ¿El cuaderno se ejecuta de principio a fin sin errores? | **Sí** | *Reiniciar y ejecutar todo*: 73 celdas, 46 de código, **13 gráficos** y 0 errores |
| ¿Imputación, escalado y codificación se ajustan **solo con train**? | **Sí** | `SimpleImputer`, `StandardScaler` y `OneHotEncoder` van dentro del `Pipeline`; en cada *fold* aprenden solo de los 4 trozos de entrenamiento |
| ¿Hay un baseline (`DummyClassifier`) y un modelo comparados con validación cruzada? | **Sí** | AUC 0,500 ± 0,000 del modelo tonto frente a 0,758 ± 0,025 de la regresión logística (5 *folds*); en F1, 0,000 frente a 0,660 ± 0,029 |
| ¿El README tiene instrucciones y versiones de librerías? | **Sí** | Cómo ejecutar y en qué orden, Python 3.12.4 · pandas 2.2.2 · scikit-learn 1.9.1, semilla 42 y de dónde sale el CSV |
| ¿Hemos respondido a la pregunta de IA responsable (país de origen, discriminación)? | **Sí** | IT 0,60 sobre 77 reservas frente a NL 0,37 sobre 75; 112 sin país (7,5 %); y medimos el modelo sin `pais_origen` (0,759 ± 0,026) antes de decidir |
| ¿Está subido a Git, con autoevaluación y coevaluación? | **A medias** | Los ficheros están preparados en `Solucion`; falta el *commit* en `sprint-06/` con cada autoevaluación |

### Puntúate de 1 a 4 en cada criterio de la rúbrica

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | Una sola función `limpiar_reservas` con *docstring* y resumen, que no toca `crudo` y reproduce exactamente las copias `d1`–`d6`; *pipeline* ajustado solo con *train*, *baseline* frente a modelo con validación cruzada, prueba de fuga, partición temporal, y los 13 gráficos se generan al ejecutar el cuaderno | Está en el máximo con esta rúbrica; lo siguiente sería guardar el *pipeline* ya entrenado con `joblib` para que el cliente lo use con ficheros nuevos |
| Reproducibilidad | **3** | *Reiniciar y ejecutar todo* funciona y el README trae versiones, semilla, ficheros necesarios y el origen del CSV, pero no lo hemos ejecutado en un cuaderno nuevo de Colab, que es lo que pide el nivel 4 | Abrirlo en un Colab nuevo, seguirlo solo con el README y anotar si las cifras y los gráficos salen iguales |
| Análisis y comunicación al cliente | **4** | 10 defectos con dónde, cuántas filas, causa, tratamiento y riesgo; resumen para el gerente en lenguaje llano; la medición de las filas afectadas (607 de 1545, 39,3 %) y el antes/después de cada etapa, con sus gráficos; 7 preguntas al cliente | Está en el máximo; añadiríamos una frase de coste/beneficio para el gerente (cuántas llamadas ahorra el modelo) |
| IA responsable | **4** | Responde con números (tasas por país, 112 reservas sin país) y **aplica y evalúa** la medida de quitar `pais_origen`; además declaramos fallos concretos de la IA que detectamos y corregimos | Está en el máximo; probaría el modelo sin `pais_origen` también en la partición temporal, para ver si la decisión se mantiene con datos del futuro |

- **Lo que más me costó fue** la prueba de la fuga de datos, **porque** el resultado correcto
  (0,75815) y el de la fuga (0,75819) se parecen tanto que la diferencia no se ve mirando la tabla:
  hubo que imprimir cinco decimales para entender que la fuga no siempre «hincha» la métrica de
  forma escandalosa, y que por eso la regla es meter siempre la preparación dentro del `Pipeline`.
- **He usado IA para** entender por qué `errors="coerce"` deja las fechas imposibles como nulas en
  vez de romper la celda, repasar el código del *pipeline* buscando algún `fit` que usara el *test*
  y escribir el código de los gráficos de evaluación (barras con desviación, curva ROC y matriz de
  confusión), **y lo que he comprobado a mano es** el cuaderno entero ejecutándolo de cero y
  comparando cada cifra con la del material del curso y con lo que dibujan los gráficos (1545
  filas, 45 duplicados, 153 precios con coma, 1391 + 154 fechas, 12 → 8 países, 0,758 ± 0,025 de
  AUC, 98 de 141 cancelaciones detectadas).

---

## 2. Coevaluación (durante la review)

**Trabajo revisado de (persona o equipo):** Nauzet, compañero del EQUIPO AZUL — revisión cruzada de las partes que redactó él (inventario de defectos y `informe_calidad.md`) · **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** ✔ sí · ✘ no · — no procede

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `informe_calidad.md` | ✔ | Tiene los 7 apartados, los 10 defectos con causa y riesgo, y el resumen para el gerente se lee sin saber programar |
| `reto_S06.ipynb` | ✔ | Recorre los 5 pasos del reto en orden, genera los 13 gráficos y se puede seguir la limpieza defecto a defecto |
| `README.md` | ✔ | Explica cómo ejecutar, con qué versiones y qué resultado se obtiene. Pendiente la prueba en un Colab limpio |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | La limpieza es una sola función, el *pipeline* no usa el *test* para aprender y los extras están probados con cifras |
| Reproducibilidad | **3** | Semilla fijada y versiones escritas, pero falta la comprobación en un cuaderno nuevo de Colab |
| Análisis y comunicación al cliente | **4** | Cada tratamiento dice también **el riesgo** que tiene, y los nulos están explicados con la cuenta hecha (84 + 8 − 5 = 87) |
| IA responsable | **4** | El apartado del país usa ejemplos del propio dataset y termina con una decisión medida, no con una opinión |

- **Lo que está muy bien:** que el informe no se quede en «hay nulos», sino que diga cuántas filas,
  de qué columna, de dónde vienen y qué hacemos con ellas mientras el cliente no responde.
- **Lo que yo cambiaría, y por qué:** repetir la partición temporal con más de un corte; con un solo
  corte el AUC baja de 0,752 a 0,737 y conviene saber si ese 0,74 es estable antes de prometerle una
  cifra al cliente.

> Se valora el **trabajo**, no a la persona.
