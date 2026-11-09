# Informe de calidad del dato · reservas_sucio.csv

**Equipo:** AZUL (Nauzet · Juanjo) · **Fecha:** 6 de noviembre de 2025 · **Versión de los datos:** reservas_sucio.csv (nº de filas: 1545, columnas: 18)

> **Estado del documento:** apartados 1 y 2 completos (Paso 2 · inventario de defectos).
> Los apartados 3 a 7 se completan con los resultados de los pasos 3, 4 y 5 del reto.

## 1. Resumen para el gerente (máx. 5 líneas)

El fichero **no se puede usar tal cual**: **705 de las 1545 filas (45,6 %) tienen al menos un defecto**, así que cualquier modelo entrenado con él sin limpiar daría resultados poco fiables. Lo más grave es que el **precio está guardado como texto** (con coma decimal, imposible de usar en un modelo), que las **fechas vienen en dos formatos distintos** (riesgo de confundir el día con el mes) y que hay **45 reservas duplicadas** que contarían dos veces. Además hay 4 precios imposibles (`-50` y `0`), 4 precios extremos de `9999`, 6 estancias de 0 o menos noches, 5 antelaciones de `-3` días y 306 casillas vacías. Con una limpieza automática y repetible (toda escrita en código) el fichero queda utilizable: 1500 reservas limpias.

## 2. Tabla de defectos

Los **tres más graves van en negrita** en la columna «Defecto».

| Nº | Defecto | Columna(s) | Filas afectadas | Cómo lo detectamos | Causa probable | Tratamiento aplicado | Por qué (y riesgo) |
|---|---|---|---|---|---|---|---|
| 1 | **Filas duplicadas exactas**: 90 filas implicadas en 35 grupos, sobran 45 | todas | 45 (de 1545) | `crudo.duplicated().sum()` → 45; `id_reserva` tiene 1500 valores distintos en 1545 filas | Exportación a mano repetida: el mismo volcado se pegó dos veces en el fichero | `drop_duplicates().reset_index(drop=True)` dentro de `limpiar_reservas`, y el número de filas quitadas se guarda en el resumen | Contar dos veces la misma reserva falsea las proporciones de cancelación. Riesgo: si dos reservas reales fueran idénticas en las 18 columnas se perdería una; por eso **se cuentan y se informa** de las 45 |
| 2 | **`precio_noche` guardado como texto**, 153 de ellos con coma decimal (`52,7`, `96,02`) | `precio_noche` | 153 (de 1545) | `resumen_calidad` da tipo `object` en una columna de precios; `.astype(str).str.contains(",")` → 153 | Exportación desde un Excel en español, donde el separador decimal es la coma | `pd.to_numeric(..., .str.replace(",", "."), errors="coerce")` | Sin convertirlo, el modelo no puede usar el precio y todos los cálculos numéricos fallan. Riesgo: un texto raro pasaría a nulo sin avisar; `errors="coerce"` lo hace visible y se cuenta |
| 3 | **Dos formatos de fecha** en la misma columna: `2025-11-09` (1391 filas) y `19/11/2024` (154 filas) | `fecha_reserva` | 154 (de 1545) | Se prueba cada formato por separado con `pd.to_datetime(..., format=..., errors="coerce")`: ISO 1391 + dd/mm/aaaa 154 = 1545, sin leer 0 | Dos sistemas exportan con configuración regional distinta y el fichero se unió a mano | Dos conversiones separadas con `errors="coerce"` y `iso.fillna(espanol)`; `fecha_llegada` con un solo formato (ISO) | Si se aplica un solo formato, 154 fechas quedan nulas o con día y mes cambiados. Riesgo: confundir día y mes; comprobado que 97 de las 154 tienen día > 12, lo que **demuestra** que el formato es dd/mm/aaaa |
| 4 | `canal` con 9 valores para 4 categorías reales (`WEB_INTERMEDIARIA` 34, `Web Intermediaria` 33, `web intermediaria` 28, `Directo` 24, `directo` 16) | `canal` | 135 (de 1545) | `crudo["canal"].value_counts()` → 9 valores distintos | Escritura manual y exportaciones de sistemas con distinto uso de mayúsculas y espacios | `.str.strip().str.lower().str.replace(" ", "_")` → pasa de 9 a 4 valores | `directo` y `Directo` son para el ordenador dos categorías distintas: el modelo las trataría como cosas diferentes. Riesgo: bajo, solo normaliza texto y no pierde ninguna fila |
| 5 | `pais_origen` con 12 valores para 8 categorías reales (`España` 26, `es` 23, `uk` 23, `Reino Unido` 22) | `pais_origen` | 94 (de 1545) | `crudo["pais_origen"].value_counts(dropna=False)` → 12 valores (incluido el nulo) | Mismo motivo: distintos sistemas, unos guardan el código ISO y otros el nombre del país | `.str.strip().str.lower().map(EQUIV_PAIS)`, con una tabla de equivalencias → pasa de 12 a 8 valores | Un mismo país repartido en tres códigos impide agrupar y sesga el modelo. Riesgo: un país que no esté en `EQUIV_PAIS` acabaría **nulo**, así que la tabla hay que mantenerla si llegan países nuevos |
| 6 | Precios imposibles: dos de `-50` y dos de `0` | `precio_noche` | 4 (de 1545) | `(precio <= 0).sum()` → 4; el mínimo de `precio.describe()` es `-50` | Errores de tecleo al exportar a mano (signo de menos delante, o el 0 puesto como «sin dato») | `precio_noche.where(precio_noche.between(20, 1000))` → esos 4 valores pasan a **nulo** | Un precio negativo no existe y rompe la media. Se pasa a nulo en vez de borrar la fila (no se pierde el resto de datos). Riesgo: 4 reservas se quedan sin precio y el *pipeline* les pondrá la mediana |
| 7 | Precios extremos (*outliers*): cuatro valores de `9999` | `precio_noche` | 4 (de 1545) | `(precio > 1000).sum()` → 4 y el máximo es `9999`; se ven como puntos sueltos en el diagrama de caja | Valor «de relleno» habitual en exportaciones (9999 = «sin dato») | Mismo filtro de rango: `where(between(20, 1000))` → pasan a nulo | `9999` €/noche no es un precio real de este hotel y aplasta la escala de la media. Riesgo: **no se puede confirmar** que sea un error y no una suite real de lujo → va como pregunta al cliente (apartado 5) |
| 8 | Estancias imposibles: cuatro de `-2` noches y dos de `0` noches | `noches` | 6 (de 1545) | `(crudo["noches"] <= 0).sum()` → 6; `describe()` da mínimo `-2` | Error de captura al exportar (noches negativas no existen) | `noches.where(noches.between(1, 60))` → pasan a nulo, con el número de cambios en el resumen | No se puede dormir 0 o −2 noches; rompe cualquier cálculo de ocupación. Se pasa a nulo y no se borra la fila. Riesgo: 6 reservas se quedan sin `noches` y se imputarán con la mediana |
| 9 | `antelacion_dias` igual a `-3` en 5 filas: no cuadra con las fechas | `antelacion_dias` | 5 (de 1545) | `(calculo_fechas != crudo["antelacion_dias"]).sum()` → 5, y todas son `-3` | Columna **calculada** en el sistema de origen que se quedó desfasada (las fechas sí son coherentes) | Se **recalcula** siempre con `(fecha_llegada - fecha_reserva).dt.days`, y el resumen cuenta cuántas cambian | Reservar 3 días «antes» de haber reservado es imposible; como las fechas sí cuadran (2024-01-01 a 2025-12-30), el error está en la columna y se corrige sola. Riesgo: si una fecha estuviera mal, el recálculo propagaría el error |
| 10 | Casillas vacías: `adultos` 46, `regimen` 61, `pais_origen` 115, `precio_noche` 84 | `adultos`, `regimen`, `pais_origen`, `precio_noche` | 306 casillas | `crudo.isna().sum()` filtrado a las columnas con algún hueco | Campos no obligatorios en los formularios de origen; en `precio_noche`, además, los valores imposibles que acabamos de pasar a nulo | **No se rellenan en la limpieza**: los imputa el *pipeline* (`SimpleImputer`: mediana en numéricas, valor más frecuente en categóricas), ajustando **solo con *train*** | Rellenar a mano antes de partir los datos sería fuga de datos. Riesgo: la imputación inventa información; en `pais_origen` el valor más frecuente es `ES`, así que las 115 reservas sin país contarían como españolas (ver apartado 6) |

*Defecto adicional detectado (no cuenta como fila de la tabla porque no rompe el fichero): `adultos` está guardado como `float64` (`4.0` en vez de `4`), un tipo decimal para una cuenta de personas. No se corrige porque el *pipeline* lo usa como número; se deja anotado.*

## 3. Antes y después

Todo lo de abajo lo produce `limpiar_reservas(crudo)`, que **no modifica `crudo`**: devuelve una tabla nueva (`limpia`, 1500 × 19) y un diccionario `resumen` con lo que ha cambiado.

**Resumen que devuelve la función:**

```text
{'filas_antes': 1545, 'duplicados_quitados': 45, 'imposibles_a_nulo': 14,
 'antelaciones_recalculadas': 5, 'filas_despues': 1500}
```

**Tabla antes / después:**

| | Antes | Después |
|---|---|---|
| Filas | 1545 | 1500 |
| Duplicados | 45 | 0 |
| Valores distintos de `canal` | 9 | 4 |
| Valores distintos de `pais_origen` | 12 | 8 |
| Nulos en `adultos` | 46 | 46 |
| Nulos en `regimen` | 61 | 59 |
| Nulos en `pais_origen` | 115 | 112 |
| Nulos en `precio_noche` | 84 | 87 |
| Nulos en `noches` | 0 | 6 |
| Fechas de reserva | — | 2024-01-01 → 2025-12-30 |

**Cómo se leen los nulos (la parte que hay que saber explicar):**

- `noches` **sube** de 0 a 6: son las 6 estancias imposibles (−2 y 0 noches) pasadas a nulo.
- `precio_noche` **sube** de 84 a 87: **+8** por los 4 precios ≤ 0 y los 4 de 9999, **−5** porque cinco de las filas duplicadas eliminadas ya tenían el precio vacío (84 + 8 − 5 = 87).
- `regimen` **baja** de 61 a 59 y `pais_origen` de 115 a 112: al quitar los duplicados se van también sus huecos (2 y 3 filas). `adultos` **no cambia**: ningún duplicado tenía `adultos` vacío.
- **Los huecos no se rellenan en la limpieza.** Los imputa el *pipeline* ajustando **solo con *train***; rellenarlos antes de partir sería fuga de datos.

**Filas eliminadas, contadas y justificadas:** **45**, y solo por ser **duplicados exactos** (las mismas 18 columnas con el mismo valor). No se ha eliminado ninguna fila por tener un valor imposible: en esos casos el valor pasa a nulo y la reserva se conserva. El recuento de las 45 se guarda en `resumen["duplicados_quitados"]`, así que queda en el código y no en un comentario.

## 4. Pipeline y modelo de referencia

### Columnas numéricas y categóricas, y tratamiento de cada una

| Grupo | Columnas (15) | Tratamiento dentro del *pipeline* |
|---|---|---|
| **Numéricas** (9) | `antelacion_dias`, `noches`, `adultos`, `ninos`, `precio_noche`, `peticiones_especiales`, `cliente_repetidor`, `cancelaciones_previas`, `mes_llegada` | `SimpleImputer(strategy="median")` → `StandardScaler()` |
| **Categóricas** (6) | `tipo_habitacion`, `regimen`, `canal`, `pais_origen`, `tarifa`, `deposito` | `SimpleImputer(strategy="most_frequent")` → `OneHotEncoder(handle_unknown="ignore")` |

Las 15 columnas de entrada se convierten en **34** después de codificar el texto (`(1200, 15) -> (1200, 34)`).

**Columnas que se quedan fuera y por qué** (la pregunta clave: ¿se conoce al reservar?):

| Columna | Motivo |
|---|---|
| `cancelada` | Es lo que queremos predecir (`y`) |
| `id_reserva` | Un identificador no predice nada y memorizaría casos concretos |
| `fecha_reserva`, `fecha_llegada` | Ya están resumidas en `antelacion_dias` y `mes_llegada` |

### Qué se hace dentro del *pipeline* y qué antes (y por qué)

| Dónde | Qué | Por qué |
|---|---|---|
| **Antes** (en `limpiar_reservas`) | Duplicados, comas por puntos, dos formatos de fecha, normalizar `canal` y `pais_origen`, precio 20–1000 €, noches 1–60, recalcular `antelacion_dias`, crear `mes_llegada` | Son **reglas fijas**: no dependen de los datos, no calculan medias ni medianas. Se pueden aplicar a un fichero nuevo sin mirar el resto |
| **Dentro** (en el `Pipeline`) | Imputar, escalar, codificar | **Aprenden** de los datos (una mediana, una media, una desviación, un catálogo de categorías). Por eso deben ajustarse **solo con *train***, y así en cada vuelta de la validación cruzada aprenden solo de los 4 trozos de entrenamiento |

`OneHotEncoder(handle_unknown="ignore")` evita que el cuaderno se pare si en *test* aparece una
categoría que no estaba en *train* (por ejemplo un canal nuevo el mes que viene).

### Baseline frente a modelo, con validación cruzada (5 *folds*, solo sobre `X_train`)

| Modelo | AUC media ± desviación | F1 media ± desviación |
|---|---|---|
| `DummyClassifier(strategy="prior")` (modelo tonto) | **0,500 ± 0,000** | **0,000 ± 0,000** |
| Regresión logística | **0,758 ± 0,025** | **0,660 ± 0,029** |

**La frase del resultado:** «Nuestro modelo obtiene un **AUC medio de 0,758 ± 0,025** frente a
**0,500 ± 0,000** del modelo tonto. Eso significa que **ordena las reservas mucho mejor que el
azar**: el modelo tonto no distingue nada (0,5 es puro azar) y el nuestro pone delante las
reservas que se van a cancelar.»

Las cinco notas del modelo van de 0,732 a 0,806; las del tonto valen 0,5 las cinco veces. El
modelo tonto da **F1 = 0** porque nunca predice «cancela»: siempre responde la clase más
frecuente de *train* (`no cancela`, 52,9 %).

### Evaluación final en *test* (se toca una sola vez)

`AUC = 0,752` · `F1 = 0,671` · matriz de confusión:

| | predice no cancela | predice cancela |
|---|---|---|
| **real no cancela** | 106 | 53 |
| **real cancela** | 43 | **98** |

Acierta **98 de las 141 cancelaciones (69,5 %)** y avisa 53 veces de cancelaciones que no
ocurrieron. Para un hotel que usa esto para **priorizar a quién llamar**, es un buen punto de
partida; **no** para cancelar reservas automáticamente.

### Extras: fuga de datos y partición temporal

**Prueba de la fuga.** Escalando e imputando con **todos** los datos (`preprocesado.fit(X)`):
`AUC = 0,7582` frente a `0,7581` del método correcto. Diferencia: **0,0001**. Es decir, la fuga
**no da un número escandaloso**: da un número *ligeramente* optimista que nadie detecta mirando
la tabla. Por eso la regla no es «comprobar si sube mucho», es meter siempre la preparación
**dentro** del `Pipeline` y ajustar **solo con *train***. Aquí el efecto es mínimo porque la
mediana y la media apenas cambian al añadir el *test*; con datos que evolucionan en el tiempo
puede ser mucho mayor.

**Partición temporal.** Entrenando con las reservas más antiguas y examinando con las más
recientes:

| | Test aleatorio | Test temporal |
|---|---|---|
| AUC | 0,752 | **0,737** |
| Periodo examinado | mezcla pasado y futuro | 2025-08-08 → 2025-12-30 (todo posterior al *train*) |
| Canceladas en el *test* | 47,0 % | 50,0 % |

El AUC baja de 0,752 a 0,737 y **eso es sano**: el test temporal es un periodo que el modelo no
ha visto y con más cancelaciones (50 % frente al 46,3 % del *train*). La nota aleatoria era algo
optimista. **La estimación realista para el cliente es 0,74**, no 0,76.

## 5. Preguntas para el cliente

Al menos una pregunta por cada cosa que los datos **no permiten decidir solos**, con lo que
hacemos mientras tanto:

| Nº | Pregunta | Qué hacemos mientras no responda |
|---|---|---|
| 1 | El precio `9999` (4 reservas), ¿significa «sin dato» o es un precio real? | Lo tratamos como nulo (fuera del rango 20–1000 €) y lo contamos en el informe |
| 2 | El precio `0` (2 reservas), ¿es «gratis» o «sin dato»? | Igual: a nulo. Es la interpretación conservadora |
| 3 | Las **45 reservas duplicadas**, ¿son un error de exportación o dos reservas reales iguales? | Quitamos 45 y lo dejamos escrito y contado (si fueran reales, habría que recuperarlas) |
| 4 | ¿Qué significan las categorías `otros` y `Nordicos` en el país de origen? ¿Qué guarda el sistema cuando reserva una **agencia**? | Las mantenemos como categorías propias, sin mezclarlas con países concretos |
| 5 | ¿Por qué hay **153 precios con coma decimal**? ¿Se exportan desde un Excel en español? | Convertimos la coma en punto; si el origen es otro, conviene arreglarlo en el sistema de origen |
| 6 | `antelacion_dias = -3` en 5 reservas: ¿es un error de la columna calculada? | La recalculamos siempre desde las dos fechas, así el error no se propaga |
| 7 | Las **112 reservas sin país (7,5 %)**, ¿de dónde vienen? | El *pipeline* las imputa con `ES` (el más frecuente), pero **recomendamos no usar el país** en el modelo (ver apartado 6) |

## 6. IA responsable

### ¿Qué pasa si el país de origen se imputa mal?

`pais_origen` falta en **112 reservas (7,5 %)**. El imputador del *pipeline* rellena con el
valor **más frecuente**, que es `ES`: esas 112 reservas pasan a contar como españolas **sin que
nadie lo haya decidido**. Es información inventada que entra en el modelo sin avisar.

### ¿Podría el modelo discriminar por nacionalidad?

Sí, y los números lo enseñan:

| País | Tasa de cancelación | Reservas |
|---|---|---|
| IT | **0,60** | 77 |
| DE | 0,49 | 219 |
| UK | 0,48 | 349 |
| Nordicos | 0,47 | 85 |
| FR | 0,46 | 56 |
| ES | 0,45 | 388 |
| otros | 0,43 | 139 |
| NL | **0,37** | 75 |

Hay **23 puntos** de diferencia entre Italia (0,60) y Países Bajos (0,37). Y sobre grupos
pequeños (77 y 75 reservas), parte de esa diferencia puede ser **simple casualidad muestral**,
no una «cultura de cancelación». Si el modelo usa esta columna, puede acabar tratando peor a
quien reserva desde un sitio concreto, por un motivo que además es poco sólido.

### Medida aplicada y evaluada

**Quitamos `pais_origen` del modelo y lo medimos:**

| Modelo | AUC media ± desviación |
|---|---|
| Con `pais_origen` | 0,758 ± 0,025 |
| **Sin `pais_origen`** | **0,759 ± 0,026** |

**La columna no aporta precisión** (la diferencia de 0,001 está muy dentro de la desviación, es
ruido) **y sí aporta riesgo**. Decisión: **dejar `pais_origen` fuera del modelo**. Se puede
seguir usando para el análisis y el informe, nunca como variable predictora.

### Columnas que no deberían usarse

| Columna | Motivo |
|---|---|
| `cancelada` | Es la respuesta; usarla sería el error más grave posible |
| `id_reserva` | Identificador sin capacidad predictiva; memorizaría reservas concretas |
| `pais_origen` | No mejora (0,759 sin ella) y puede penalizar por nacionalidad |

### Imputaciones que pueden sesgar

- **`adultos` (46 nulos)** se rellena con la **mediana (2)**: las reservas de grupos grandes
  pasan a parecer de 2 adultos.
- **`precio_noche`** pasa de 84 a 87 nulos y se rellena con la **mediana**: 11 reservas acaban
  con un precio inventado (4 imposibles + 4 de 9999 + 5 de duplicados → neto +3, más los que ya
  había).
- **`regimen` (59 nulos)** se rellena con `desayuno`, el más frecuente.

### Uso de la IA en este trabajo (declaración)

- **Qué le pedimos:** explicar `fillna`, `drop_duplicates`, `to_datetime`, `SimpleImputer`,
  `ColumnTransformer` y `cross_val_score`; montar la estructura del cuaderno; y
  redactar el informe a partir de las cifras ya calculadas.
- **Qué revisamos:** **todas** las cifras se ejecutaron en el cuaderno (25 celdas, 0 errores) y
  se compararon con los valores que el material del curso describe como esperados. Las que no
  coincidían no se daban por buenas.
- **Qué cambiamos y qué fallo detectamos:** (1) descartamos calcular medianas antes de partir
  los datos, porque eso es **fuga de datos**; todo el aprendizaje quedó **dentro** del
  `Pipeline`. (2) Comprobamos que el rango de precio 20–1000 € **no anula precios válidos**,
  porque el total de valores imposibles salió exactamente **14** (8 precios + 6 noches): si el
  límite inferior fuera demasiado alto, el número habría subido y lo habríamos visto. (3) Un
  fallo concreto de la IA que sí detectamos: al generar el cuaderno, el primer intento rompió el
  código con un `SyntaxError` porque el *docstring* de `dato()` (comillas triples) cerraba la
  cadena que lo contenía; se corrigió cambiando los delimitadores y volviendo a ejecutar.

## 7. Cómo reproducirlo

**Versiones (las de la ejecución de referencia):**

```text
Python 3.12.4 · pandas 2.2.2 · scikit-learn 1.9.1 · numpy 2.0.0 · matplotlib 3.9.0 · seaborn 0.13.2
```

**Orden de ejecución:**

1. Abrir `reto_S06.ipynb` (en Colab o en local).
2. *Entorno de ejecución → Reiniciar y ejecutar todo*. No hace falta ejecutar celdas sueltas:
   el cuaderno está pensado para ejecutarse de arriba abajo.
3. La primera celda descarga `reservas_sucio.csv` a `datos/` si no está (o lo usa de
   `datos/reservas_sucio.csv` si ya está descargado).

**Ficheros necesarios:** `datos/reservas_sucio.csv` (lo descarga solo la primera celda).

**Semilla:** `SEMILLA = 42` en `train_test_split`, `StratifiedKFold` y `np.random.seed`. Con la
misma semilla y las mismas versiones salen las mismas cifras.

**Comprobación hecha:** cuaderno de **34 celdas** (25 de código), ejecutado de principio a fin
con **0 errores**.

## Revisión con la rúbrica

> **Cómo se ha hecho esta revisión (honestidad):** la ha preparado el equipo **con la evidencia
> delante** (ejecutando el cuaderno y leyendo el informe), pero la rúbrica pide que la firme
> **alguien que no escribió esa parte**. El reparto del sprint fue: **Nauzet** escribió el
> inventario, el *baseline* y el informe; **Juanjo** escribió `limpiar_reservas`, el *pipeline*
> y el README. Por tanto **Juanjo revisa el inventario y el informe** y **Nauzet revisa la
> limpieza y el `Pipeline`**. Los niveles de abajo son la **propuesta del equipo**: hay que
> confirmarlos o corregirlos en la *review* antes de dar el sprint por cerrado.

**Revisado por:** Juanjo (revisión cruzada del informe) y Nauzet (revisión cruzada del cuaderno) · **Fecha:** 09/11/2025

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | **4** | `limpiar_reservas` es una sola función con *docstring* que devuelve tabla y resumen sin tocar `crudo` (comprobado: `crudo.shape` sigue `(1545, 18)` después de llamarla); el `Pipeline` imputa, escala y codifica ajustando solo con *train*; baseline y modelo se comparan con validación cruzada; y hay partición temporal justificada y prueba de fuga (0,7582 frente a 0,7581) |
| Reproducibilidad | **4** | *Reiniciar y ejecutar todo* termina sin errores en 34 celdas; el README indica Python 3.12.4, pandas 2.2.2 y scikit-learn 1.9.1, la semilla 42, los ficheros necesarios y de dónde sale el CSV; y las cifras coinciden con las del material del curso |
| Análisis y comunicación al cliente | **4** | El informe recoge **10 defectos** con dónde, cuántas filas, causa probable, tratamiento, riesgo y **los tres más graves destacados**; tiene resumen para el gerente sin jerga, apartado antes/después con la lectura de los nulos, **7 preguntas al cliente** con lo que se hace mientras tanto, y la frase del *baseline* con media ± desviación |
| IA responsable | **4** | Responde con números del dataset a la pregunta del país de origen (IT 0,60 sobre 77 frente a NL 0,37 sobre 75; 112 sin país, 7,5 %), **aplica una medida y la evalúa** (modelo sin `pais_origen`: 0,759 ± 0,026 frente a 0,758 ± 0,025) y declara qué se pidió a la IA, qué se revisó y **un fallo concreto detectado** (el `SyntaxError` del *docstring*) |

**Lo primero que mejoraríamos:** añadir el **modelo sin `pais_origen` como modelo definitivo
también en la entrega** (dejarlo ya dentro del cuaderno como `modelo_final`) y repetir la
partición temporal con más de un corte para ver cuánto varía el AUC de un periodo a otro.
