# Sprint S06 · Material en tres niveles · Índice
## Equipo AZUL · Nauzet y Juanjo

Aquí está **todo el contenido del Sprint S06 desarrollado en tres niveles** —BÁSICO, MEDIO y
AVANZADO— con teoría, código ejecutable, resultados reales, ejercicios con soluciones, errores
frecuentes y resumen de conceptos.

> **Todo lo que hay aquí está verificado.** Cada número de cada documento sale de ejecutar el código
> sobre `datos/reservas_sucio.csv`. No hay ni una cifra estimada ni inventada.

---

## Cómo se usa este material

1. **Abre primero** `cuaderno_3niveles.ipynb` y ejecútalo entero
   (*Entorno de ejecución → Reiniciar y ejecutar todo*).
2. **Lee después** el documento del tema que estés trabajando. Cada documento tiene su código
   correspondiente en el cuaderno, en el mismo orden.
3. **Haz los ejercicios** sin mirar las soluciones. Las soluciones están al final de cada documento
   **y ejecutadas** en el cuaderno, así que puedes comprobar tu resultado.

**Orden recomendado:** 01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09. Es el orden del sprint y cada
tema usa lo aprendido en el anterior.

---

## Los nueve temas

| # | Tema | Documento | Celdas del cuaderno |
|---|---|---|---|
| 01 | pandas y análisis exploratorio (EDA) | [`01_pandas_y_EDA.md`](01_pandas_y_EDA.md) | 3–32 |
| 02 | Limpieza y control de calidad | [`02_limpieza_de_datos.md`](02_limpieza_de_datos.md) | 35–60 |
| 03 | Escalado y codificación | [`03_escalado_y_codificacion.md`](03_escalado_y_codificacion.md) | 63–86 |
| 04 | `ColumnTransformer` y `Pipeline` | [`04_column_transformer_y_pipeline.md`](04_column_transformer_y_pipeline.md) | 89–108 |
| 05 | Separación *train* / *test* | [`05_separacion_train_test.md`](05_separacion_train_test.md) | 111–129 |
| 06 | *Baseline* y modelos | [`06_baseline_y_modelos.md`](06_baseline_y_modelos.md) | 132–149 |
| 07 | Métricas y validación cruzada | [`07_metricas_y_validacion_cruzada.md`](07_metricas_y_validacion_cruzada.md) | 152–171 |
| 08 | Fuga de datos (*data leakage*) | [`08_fuga_de_datos.md`](08_fuga_de_datos.md) | 174–192 |
| 09 | Informe y documentación | [`09_informe_y_documentacion.md`](09_informe_y_documentacion.md) | 195–210 |

**Cuaderno de práctica:** [`cuaderno_3niveles.ipynb`](cuaderno_3niveles.ipynb) — **212 celdas, 158 de
código, todas ejecutadas, 0 errores.**

---

## Qué contiene cada documento

Todos los documentos tienen **exactamente la misma estructura**, para que se puedan estudiar igual:

| Apartado | Contenido |
|---|---|
| **1 · Explicación teórica** | Qué es, para qué sirve, cómo funciona y las fórmulas explicadas antes de usarlas |
| **2 · 🟢 NIVEL BÁSICO** | Definiciones, ejemplos diminutos y el código comentado línea a línea |
| **3 · 🟡 NIVEL MEDIO** | Aplicación a los datos reales del hotel, con interpretación de resultados |
| **4 · 🔴 NIVEL AVANZADO** | Optimización, comparación de métodos y análisis crítico |
| **5 · Ejemplos prácticos ejecutados** | Tabla resumen con el resultado real de cada ejemplo |
| **6 · Ejercicios** | 6 ejercicios por tema (2 por nivel), 54 en total |
| **7 · Soluciones explicadas** | Todas ejecutadas, con el resultado numérico y el razonamiento |
| **8 · Resumen de conceptos** | Las ideas clave + tabla de errores frecuentes |

---

## Los tres niveles, en una frase

| Nivel | Para qué sirve | Qué encontrarás |
|---|---|---|
| 🟢 **BÁSICO** | Entender desde cero | Tablas de 3 filas, fórmulas sin misterio, código comentado |
| 🟡 **MEDIO** | Aplicar con criterio | Los 1500 registros reales, tablas de resultados, interpretación de negocio |
| 🔴 **AVANZADO** | Trabajar como un profesional | Comparaciones medidas, análisis crítico, errores propios documentados |

---

## Los datos

`datos/reservas_sucio.csv` — **1545 filas × 18 columnas**. Es el fichero «sucio» que TurisData
exportó a mano desde varios sistemas. **Nunca se modifica**: toda corrección va en código.

Se descarga automáticamente si no está (función `dato()` de la primera celda del cuaderno).

---

## Los hallazgos que más enseñan (resumen de los nueve temas)

| Tema | Hallazgo verificado |
|---|---|
| 01 | `canal` tiene **9** valores que a la vista parecen 8: `'directo '` tiene un **espacio invisible** (8 caracteres frente a 7) |
| 01 | `España` (26 reservas, 61,5 % de cancelación) y `ES` (351, 44,4 %) son **el mismo país**: la diferencia era un grupo pequeño mal etiquetado |
| 02 | Una limpieza a medias **engaña**: `canal` pasa de 9 a **5** valores tras `strip()+lower()`, y solo llega a **4** al unificar el separador |
| 02 | `precio_noche` pasa de 84 a **87** nulos al limpiar, y hay que saber explicar por qué (**+8 imposibles −5 duplicados**) |
| 03 | **Escalar no siempre mejora**: KNN con solo las numéricas pasa de 0,614 a **0,601**; con todas, de 0,609 a **0,646** |
| 03 | PCA **no merece la pena** aquí: hacen falta **8 de 9** componentes para el 90 % de la varianza |
| 04 | **27 ≠ 25 columnas**: imputar antes de codificar elimina la categoría «sin dato» |
| 04 | El `Pipeline` guarda **referencias, no copias**: reajustar un paso compartido cambia el modelo entrenado **sin tocarlo** |
| 05 | El mismo modelo da AUC de **0,706 a 0,811** solo cambiando la semilla de la partición |
| 06 | Un modelo que **no detecta nada** acierta el **95 %** con F1 = 0 (clase rara al 4,93 %) |
| 06 | El bosque aleatorio (0,740) **no supera** a la regresión logística (0,758) |
| 07 | El umbral 0,5 no es sagrado: de 0,3 a 0,7 el *recall* cae de **0,872 a 0,426** |
| 07 | Un AUC de **0,994** es una **alarma de fuga**, no una buena noticia |
| 08 | La fuga puede ser de **0,00004** y seguir siendo un error grave; y con `MinMaxScaler` incluso **empeora** la nota |
| 09 | Nuestro «871 filas defectuosas» era **falso**: el código demostró que son **705**. El error estaba en el filtro, no en los datos |

---

## Errores propios que dejamos escritos

Creemos que los errores **enseñan más que los aciertos**, así que los dejamos documentados en lugar
de esconderlos:

| Error que cometimos | Qué aprendimos | Dónde está |
|---|---|---|
| Contamos `directo` (311 filas legítimas) como defecto | Comprobar lo que **no** está en el conjunto bueno, en vez de listar lo malo | Tema 09 |
| Un `.mean()` sin `axis` daba la media global | `axis=0` para la media **por columna** | Tema 03 |
| `np.allclose` con `NaN` devolvía `False` | `equal_nan=True`: un `False` no siempre es un error de cálculo | Tema 03 |
| `ColumnTransformer.named_steps` no existe | Es `.named_transformers_`, y solo tras ajustar | Tema 04 |
| Reajustamos un paso compartido y cambió el modelo | `clone()` antes de ajustar copias | Tema 04 |
| Añadimos una columna de fuga y el AUC no se movió | El `ColumnTransformer` **selecciona por nombre**: hay que incluirla en la lista | Tema 08 |
| Un docstring con `"""` rompió el generador del cuaderno | Los delimitadores importan | Tema 09 (README) |

---

## Entregables oficiales del sprint

Estos cinco ficheros están **en la raíz de `Solucion/`**, junto a este material:

`reto_S06.ipynb` · `informe_calidad.md` · `README.md` · `autoevaluacion_nauzet.md` ·
`autoevaluacion_juanjo.md`

## Herramientas de generación (no son entregables)

En [`_herramientas/`](_herramientas/) están los scripts con los que se **generan y ejecutan**
los dos cuadernos, y el que hace la **verificación final** de todo el sprint. Existen para que las
212 celdas del cuaderno de niveles y las 34 del reto se mantengan coherentes y **siempre
comprobadas** antes de entregar. Empieza por
[`_herramientas/README.md`](_herramientas/README.md).

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Datos listos para modelar*
