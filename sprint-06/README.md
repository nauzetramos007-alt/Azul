# Sprint 06 · Datos listos para modelar · **EQUIPO AZUL · Nauzet y Juanjo**

**Sprint:** S06 · Datos listos para modelar
**Reto:** «Datos sucios, cliente impaciente» (TurisData Canarias)
**Pregunta guía:** ¿están los datos en condiciones de entrenar un modelo fiable?
**Nivel al que hemos llegado:** 🟡 estándar + extras 🔴 (10 defectos, partición temporal y prueba de fuga de datos)

Todo el trabajo de este sprint —inventario, limpieza, *pipeline*, *baseline*, informe y README— lo
hemos hecho **conjuntamente** las dos personas del equipo: compartimos las tareas, las decisiones
y la responsabilidad de los resultados. Los dos roles del planning (Scrum Master y responsable
técnico) solo reparten **quién vigila qué**, no quién hace qué.

---

## Qué hay en esta carpeta

| Fichero | Qué es |
|---|---|
| `reto_S06.ipynb` | **El cuaderno del reto.** Análisis exploratorio con gráficos, inventario de defectos, copias sucesivas `d1`–`d6`, `limpiar_reservas`, partición *train*/*test*, `Pipeline`, *baseline*, validación cruzada, fuga, partición temporal e IA responsable. **73 celdas (46 de código) con 13 gráficos, ejecutado de principio a fin con 0 errores** |
| `informe_calidad.md` | **El informe para el gerente.** 10 defectos con causa, tratamiento y riesgo; medición de las filas afectadas; antes/después por etapas; *pipeline* y *baseline*; 7 preguntas al cliente; IA responsable; cómo reproducirlo; revisión con la rúbrica |
| `README.md` | Este fichero: cómo ejecutar, versiones, resultados, quién hizo qué y uso de la IA |
| `autoevaluacion_nauzet.md` | Autoevaluación y coevaluación de Nauzet |
| `autoevaluacion_juanjo.md` | Autoevaluación y coevaluación de Juanjo |
| `datos/reservas_sucio.csv` | Los datos del cliente, **sin modificar**. Toda corrección va escrita en el código |

## Cómo ejecutarlo

1. Abrir `reto_S06.ipynb` en **Google Colab** (o en local con Jupyter, Python 3.12).
2. **Entorno de ejecución → Reiniciar y ejecutar todo**.
3. Esperar a que termine. **No hace falta ejecutar celdas sueltas**: el cuaderno está pensado
   para ejecutarse **de arriba abajo**, en orden (cada celda usa nombres que crean las
   anteriores). Si se ejecuta en local, abrirlo desde esta carpeta para que encuentre `datos/`.

**Datos:** la primera celda usa la función `dato("reservas_sucio.csv")`, que:
- busca el fichero en `datos/`, `../datos/` o `../../datos/` y lo usa si ya está;
- si no está, **lo descarga** de
  `https://raw.githubusercontent.com/cCoolBoox/IFCD107-alumnado/main/datos/reservas_sucio.csv`
  y lo guarda en `datos/`.

Por eso el cuaderno funciona igual en Colab (descarga) que en local (usa
`datos/reservas_sucio.csv`). **El CSV nunca se edita a mano.**

## Versiones

Las de la ejecución de referencia (salen de la última celda del cuaderno):

```text
Python 3.12.4 · pandas 2.2.2 · scikit-learn 1.9.1 · numpy 2.0.0 · matplotlib 3.9.0 · seaborn 0.13.2
```

En Colab saldrán otras versiones y **eso es normal**: los números pueden variar en la tercera
cifra decimal. Todo el cuaderno fija `SEMILLA = 42`.

## Qué contiene el cuaderno

| Bloque | Celdas de código | Gráficos | Qué se hace |
|---|---|---|---|
| Preparación | 1–3 | — | Carga del CSV (sin modificarlo), `resumen_calidad` y `describe()` |
| Paso 2 · Análisis exploratorio | 4–8 | 5 | Valores ausentes por variable, distribución de precios, de noches, reservas por canal y balance de cancelaciones |
| Paso 2 · Defectos uno a uno | 9–15 | 1 | Duplicados, dos formatos de fecha, categorías inconsistentes, valores imposibles, *outliers* (diagrama de caja) y nulos |
| Paso 2b · Nunca limpiar a ciegas | 16–22 | — | Medición de las **filas afectadas** y las **copias sucesivas** `d1`–`d6`, cada una con MIDE → DECIDE → ESCRIBE → COMPRUEBA |
| Paso 3 · Limpieza y partición | 23–32 | 3 | `limpiar_reservas`, comprobación de que da **exactamente** lo mismo que `d6`, antes/después en gráficos y `train_test_split` estratificado |
| Paso 4 · *Pipeline* y evaluación | 33–40 | 3 | `ColumnTransformer` (imputar + escalar + codificar), `DummyClassifier` frente a regresión logística con validación cruzada, *test* una sola vez, AUC comparado, curva ROC y matriz de confusión |
| Paso 4 · Extras | 41–42 | — | Prueba de fuga de datos y partición temporal |
| Paso 5 · IA responsable | 43–46 | 1 | Tasa de cancelación por país, modelo **sin** `pais_origen` frente a con él, versión de librerías |

Cada gráfico está hecho con `matplotlib` y `seaborn`, con los datos reales de las copias que
compara (`crudo` antes de limpiar y `limpia` después), y lleva **debajo su interpretación** y los
mismos números que se imprimen en la celda, para poder cruzarlo con el informe.

## Resultados (reales, al ejecutar el cuaderno)

- **Calidad del dato:** **607 de 1545 filas (39,3 %)** necesitan al menos una corrección; sin
  contar el cambio de formato de fecha, **453 (29,3 %)**. Tras la limpieza quedan **1500
  reservas** (se quitan **45 duplicados exactos**, contados y justificados).
- **Baseline frente a modelo** (5 *folds* sobre `X_train`):

  | Modelo | AUC media ± desviación | F1 media ± desviación |
  |---|---|---|
  | `DummyClassifier(strategy="prior")` | 0,500 ± 0,000 | 0,000 ± 0,000 |
  | Regresión logística | **0,758 ± 0,025** | **0,660 ± 0,029** |

- **En *test*** (se toca una sola vez): `AUC = 0,752`, `F1 = 0,671`; acierta 98 de las 141
  cancelaciones (69,5 %).
- **Fuga de datos:** escalar con todos los datos da `0,75819` frente a `0,75815` correcto
  (diferencia 0,00004): la fuga es pequeña, pero **optimista**, y por eso la preparación va
  siempre dentro del `Pipeline`.
- **Partición temporal** (entrenar con el pasado, examinar con el futuro): `AUC = 0,737`, más
  realista que el 0,752 aleatorio.
- **IA responsable:** el modelo **sin `pais_origen`** obtiene `0,759 ± 0,026` frente a
  `0,758 ± 0,025` con él. No aporta precisión y sí aporta riesgo → **recomendamos la versión sin
  el país**.

**El resultado, en una frase:** «Nuestro modelo obtiene un **AUC medio de 0,758 ± 0,025** frente
a **0,500 ± 0,000** del modelo tonto; ordena las reservas mucho mejor que el azar, pero la
estimación realista es **0,74** (temporal): sirve para priorizar a quién llamar, no para cancelar
reservas automáticamente.»

**Límites que hay que decirle al cliente:** se le escapan 43 de las 141 cancelaciones del *test*;
las 112 reservas sin país (7,5 %) se imputan con `ES`, que es información inventada; y las 87
reservas sin precio reciben la mediana.

## Cómo se ha limpiado: nunca limpiar a ciegas

Cada defecto pasa por los cuatro pasos y **una copia nueva de los datos**:

1. **MIDE** cuántas filas lo tienen y se miran los valores originales (sin tocar nada).
2. **DECIDE** el tratamiento y se escribe por qué, con los datos delante.
3. **ESCRIBE** la corrección en Python sobre una copia nueva (`d1`, `d2`, …, `d6`).
4. **COMPRUEBA** volviendo a medir cuántas filas quedan afectadas.

El original `crudo` no se modifica nunca y **cada copia es una etapa identificable**: `d1`
duplicados · `d2` precio a número · `d3` las dos fechas · `d4` categorías · `d5` imposibles y
*outliers* · `d6` antelación y `mes_llegada`. Al final se comprueba que `limpiar_reservas(crudo)`
devuelve **la misma tabla** que `d6` (`d6.equals(limpia)` → `True`). El detalle, con el antes y el
después de cada etapa, está en el apartado 3 de `informe_calidad.md`.

## Quién hizo qué

Las dos personas hacemos **todo el trabajo conjuntamente**: las dos ejecutamos, discutimos y
comprobamos cada parte. Lo que recoge la tabla es solo **quién redactó primero cada parte y quién
la revisó** (la regla del reto es que quien revisa no es quien escribe):

| Parte | Redacta | Revisa |
|---|---|---|
| Inventario de defectos y tabla del informe (Paso 2) | Nauzet | Juanjo |
| Copias `d1`–`d6`, `limpiar_reservas` y partición *train*/*test* (Pasos 2b y 3) | Juanjo | Nauzet |
| `Pipeline`, *baseline* y validación cruzada (Paso 4) | Juanjo | Nauzet |
| Informe `informe_calidad.md` (Paso 5) | Nauzet | Juanjo |
| `README.md` y autoevaluaciones | Juanjo | Nauzet |

**Roles del sprint:** **Nauzet** = Scrum Master (tiempos y tablero) · **Juanjo** = responsable
técnico (corrección y que se pueda repetir).

## Uso de la IA (declaración)

- **Qué le pedimos:** explicar `fillna`, `drop_duplicates`, `to_datetime`, `SimpleImputer`,
  `ColumnTransformer` y `cross_val_score`; montar la estructura del cuaderno; y redactar el
  informe a partir de cifras ya calculadas.
- **Qué revisamos:** **todas** las cifras se ejecutaron en el cuaderno (46 celdas de código,
  13 gráficos, 0 errores) y se volvieron a comprobar por separado sobre el CSV. Las que no
  coincidían no se daban por buenas.
- **Qué cambiamos y qué fallos detectamos:**
  1. Descartamos calcular medianas **antes** de partir los datos: eso es **fuga de datos**. Todo
     el aprendizaje quedó **dentro** del `Pipeline`.
  2. Comprobamos que el rango de precio 20–1000 € **no anula precios válidos**: el total de
     imposibles salió exactamente **14** (8 precios + 6 noches).
  3. Un `SyntaxError` al generar el cuaderno (*docstring* de `dato()` con comillas triples) que se
     corrigió y se volvió a ejecutar entero.
  4. **Una cifra mal calculada:** el primer resumen decía «705 de 1545 filas (45,6 %) con algún
     defecto». Al recalcularlo uniendo las familias sin repetir fila el número real es **607
     (39,3 %)**. El error estaba en el cálculo, no en los datos, y se corrigió en el informe y en
     el cuaderno.

## Antes de entregar (comprobado)

- [x] El cuaderno corre con *Reiniciar y ejecutar todo*: **73 celdas, 46 de código, 0 errores**
- [x] Se generan los **13 gráficos** al ejecutar desde el principio, cada uno con título, ejes y unidades, y con su interpretación debajo
- [x] Los gráficos usan los datos reales de cada copia (`crudo`, `d1`…`d6`, `limpia`) y sus cifras coinciden con las tablas del informe
- [x] `limpiar_reservas` es una sola función con *docstring* que devuelve tabla y resumen
- [x] `crudo` no se modifica: `(1545, 18)` antes y después; y `d6.equals(limpia)` → `True`
- [x] Cada defecto se **mide antes** y se **comprueba después**, en su propia copia `d1`–`d6`
- [x] El `Pipeline` imputa, escala y codifica ajustándose **solo con *train***
- [x] Hay `DummyClassifier` y regresión logística comparados con validación cruzada, con media ± desviación
- [x] El informe recoge **10 defectos** con causa probable, tratamiento y riesgo, y los 3 más graves destacados
- [x] Hay **7 preguntas** al cliente con lo que se hace mientras tanto
- [x] IA responsable respondida con números del dataset y con una medida aplicada y evaluada
- [x] Sección «Revisión con la rúbrica» rellena en el informe
- [x] Una autoevaluación **por persona** (con su coevaluación dentro del mismo fichero)
- [ ] Subido a `sprint-06/` del repositorio del equipo (pendiente del *commit* de cada persona)
- [ ] Review y retro hechas en clase
