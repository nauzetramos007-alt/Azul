# Tema 08 · Fuga de datos (*data leakage*)
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable:** `cuaderno_3niveles.ipynb`, apartado «Tema 08» (celdas 174 a 192).
> Todos los números salen de ahí, sobre `reservas_sucio.csv` ya limpio.

---

## 1 · Explicación teórica

**Qué es.** Hay **fuga de datos** (*data leakage*) cuando, al entrenar, el modelo recibe información
que **no tendrá disponible en el momento de predecir**. El resultado parece bueno y no sirve para
nada.

**Para qué sirve entenderlo.** La fuga es **silenciosa**: no da error, no da aviso, y el número que
produce es **creíble**. Es el error más caro de un proyecto de IA, porque se descubre cuando el
modelo ya está en producción y falla. **La única defensa es estructurar bien el código.**

**La analogía:** es un examen en el que el alumno ve las respuestas mientras estudia. Saca un 10…
pero no ha aprendido, y el día del examen de verdad suspende.

**Los tres tipos, con ejemplos de este fichero:**

| Tipo | Qué es | Ejemplo aquí |
|---|---|---|
| **Fuga de preprocesado** | Calcular medianas, medias o categorías con **todos** los datos | `StandardScaler().fit(X)` en vez de `.fit(X_train)` |
| **Fuga temporal** | Mezclar el futuro con el pasado | Partir las reservas al azar cuando tienen fecha |
| **Fuga de objetivo** | Usar una columna que contiene la respuesta | Usar una columna derivada de `cancelada` |

**La pregunta única que resuelve casi todo:**

> **¿Esto se conoce en el momento de predecir?**

| Se conoce al reservar | ¿Usarla? |
|---|---|
| Noches, adultos, canal, tarifa, antelación | ✅ Sí |
| `cancelada` | ❌ Es la respuesta |
| La mediana del precio calculada con *train* | ✅ Sí (dentro del `Pipeline`) |
| La mediana del precio calculada con **todo** | ❌ **Fuga** |
| Una media del **futuro** | ❌ **Fuga temporal** |

---

## 2 · 🟢 NIVEL BÁSICO

### 2.1 · La fuga en una línea de código

```python
escalador_malo  = StandardScaler().fit(X[["antelacion_dias"]])        # MAL: vio train + test
escalador_bueno = StandardScaler().fit(X_train[["antelacion_dias"]])  # BIEN: solo train
```

**Resultado real:**

```text
media que resta el MALO (vio train + test): 89.041333
media que resta el BUENO (solo train)     : 87.136667
diferencia: 1.904667
```

**Cómo se interpreta:** el escalador «malo» resta **89,04 días** y el «bueno» **87,14**. La
diferencia es de **1,9 días**: parece poca cosa, **y ese es exactamente el problema**.

> El escalador «malo» ha usado las reservas de *test* para decidir **cómo se escala el
> entrenamiento**. En producción, esa información no existirá (la reserva nueva no estaba en el
> fichero cuando se entrenó). **Eso es fuga.**

### 2.2 · Fuga temporal: el modelo que conoce el futuro

**Resultado real:**

```text
partición ALEATORIA -> las fechas de train y de test se MEZCLAN:
  train: (1200, 15) · test: (300, 15)
  la tabla NO está ordenada por fecha, así que train puede contener
  reservas de diciembre de 2025 y test de enero de 2024.

partición TEMPORAL -> train es siempre anterior a test:
  train: 2024-01-01 -> 2025-08-07
  test : 2025-08-08 -> 2025-12-30
```

**Cómo se interpreta:** con partición aleatoria, el modelo **puede entrenar con reservas posteriores
a las del examen**. En producción eso no ocurre: siempre se predice el futuro con datos del pasado.

### 2.3 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Imputar o escalar antes de partir | **Fuga de preprocesado** | Todo dentro del `Pipeline` |
| Partir al azar con fechas | **Fuga temporal** | Ordenar y cortar |
| Usar una columna derivada de la respuesta | **Fuga de objetivo** | Preguntar «¿se conoce al reservar?» |
| Creer que «si la diferencia es pequeña, no pasa nada» | 1,9 días de diferencia y sigue siendo un error | La prueba es **dónde** se ajusta, no cuánto cambia |

---

## 3 · 🟡 NIVEL MEDIO

### 3.1 · Medir la fuga de preprocesado

```python
# BIEN: el preprocesado dentro del Pipeline (se ajusta en cada vuelta, solo con train)
bien = nuevo_pipeline(LogisticRegression(max_iter=1000))

# MAL: el preprocesado ajustado FUERA, con todos los datos
prep_malo = ColumnTransformer([...]).fit(X)      # <-- aquí se cuela el test
```

**Resultado real:**

```text
BIEN (pipeline dentro)   : AUC 0.75815 +- 0.02495
MAL  (preprocesado fuera): AUC 0.75819 +- 0.02515
diferencia               : +0.00004
```

**Cómo se interpreta — la lección más importante del tema:**

> La diferencia es **0,00004**. Es decir: **la fuga no da un número escandaloso.** Y **eso es
> precisamente lo peligroso**: un resultado *ligeramente* optimista que **nadie detecta** mirando la
> tabla.
>
> **El problema no es cuánto cambia el número. El problema es que ese número ya no es una medida
> honesta**: el preprocesado ha visto datos que no debería.

Por eso la defensa no es «comprobar si mejora mucho», sino **estructurar el código para que la fuga
sea imposible**: la preparación **dentro** del `Pipeline`.

### 3.2 · Medir la fuga temporal

**Resultado real:**

```text
AUC con partición ALEATORIA (fuga temporal): 0.7525
AUC con partición TEMPORAL (correcta)      : 0.7365
diferencia                                  : -0.0160
```

**Cómo se interpreta:** la partición aleatoria da **0,7525** y la temporal **0,7365**. La aleatoria es
**1,6 puntos más alta** porque el modelo ha podido entrenar con reservas **posteriores** a las del
*test*. **Le ha soplado el futuro.**

> **La estimación honesta para el cliente es 0,7365, no 0,7525.**

### 3.3 · Tres comprobaciones rápidas

**Resultado real (extracto):**

```text
COMPROBACIÓN 1 · ¿Dónde se hace el .fit()?
   busca en el código:  .fit(X)   -> si X es la tabla COMPLETA, hay fuga
   correcto:            .fit(X_train)

COMPROBACIÓN 2 · ¿El resultado es demasiado bueno?
   un AUC de 0,99 en un problema de negocio casi nunca es buena noticia.

COMPROBACIÓN 3 · ¿Alguna columna se conoce al reservar?
   antelacion_dias / noches / adultos / ... / deposito  (15 columnas a revisar)
```

**Cómo se interpreta:** la comprobación 1 es **mecánica** (buscar `.fit(` en el código); la 2 es una
**alarma**; la 3 es la que exige **conocimiento del negocio**.

---

## 4 · 🔴 NIVEL AVANZADO

### 4.1 · Fuga de objetivo: la demostración que se ve a simple vista

> **⚠️ Experimento artificial, hecho a propósito.** Añadimos una columna que **copia la respuesta**,
> como si el sistema del hotel hubiera guardado un «riesgo calculado» usando el dato que queremos
> predecir.

```python
X_fuga = X_train.copy()
X_fuga["riesgo_calculado"] = y_train.values
```

**Resultado real:**

```text
CON la columna de fuga : AUC 1.0000
SIN la columna de fuga : AUC 0.7581
salto                   : +0.2419
```

**Cómo se interpreta:** un **AUC perfecto de 1,0000**. Si esto se presentara como «modelo excelente»,
en producción **fracasaría estrepitosamente**: esa columna no existirá cuando llegue una reserva
nueva.

> **🕵️ Un detalle técnico que nos pasó de verdad construyendo este cuaderno:** el primer intento dio
> **0,7581 con y sin la columna** — el AUC **no se movió**. El motivo: el `ColumnTransformer`
> **selecciona las columnas por nombre**, así que **añadir una columna al DataFrame no basta**; hay
> que incluirla también en la lista (`columnas_num + ["riesgo_calculado"]`).
>
> **Y esto es una lección doble:** (1) si el resultado no cambia al añadir una columna, sospecha que
> la columna no está entrando en el modelo; (2) los `ColumnTransformer` **bloquean** columnas nuevas
> sin avisar, lo cual es una red de seguridad… y también una fuente de confusión.

### 4.2 · El caso real: el AUC 0,994 del Tema 07

**Resultado real:**

```text
La etiqueta contiene la regla: 'cancelada Y antelacion_dias >= 200'
Y 'antelacion_dias' ES UNA COLUMNA DEL MODELO.

AUC al predecir esa etiqueta: 0.9932
```

**Cómo se interpreta:** el modelo **no predice: recupera** la regla con la que fabricamos la etiqueta.
Su AUC de **0,9932** no mide capacidad predictiva, mide **memoria**.

> **Regla práctica:** un AUC por encima de **0,95** en un problema de comportamiento humano casi
> siempre es **fuga**, no excelencia. Hay que investigarlo **antes** de celebrar.

### 4.3 · Fuga temporal en la validación cruzada: `TimeSeriesSplit`

```python
cross_val_score(modelo, X_ord, y_ord, cv=TimeSeriesSplit(n_splits=5), scoring="roc_auc")
```

**Resultado real:**

```text
CV aleatoria (mezcla pasado y futuro): AUC 0.7578 +- 0.0146
CV temporal  (TimeSeriesSplit)       : AUC 0.7506 +- 0.0110

tamaño de los trozos con TimeSeriesSplit:
   vuelta 1: entrena con  250 filas, valida con  250
   vuelta 2: entrena con  500 filas, valida con  250
   vuelta 3: entrena con  750 filas, valida con  250
   vuelta 4: entrena con 1000 filas, valida con  250
   vuelta 5: entrena con 1250 filas, valida con  250
```

**Cómo se interpreta:**

- `StratifiedKFold` (aleatoria) da **0,7578**: más optimista, porque sus trozos de entrenamiento
  contienen reservas **posteriores** a las de validación.
- `TimeSeriesSplit` da **0,7506**: el entrenamiento **crece** en cada vuelta (250 → 1250) y **siempre
  valida con datos posteriores**. Es la versión **honesta**.

### 4.4 · El antídoto, todo junto

**Resultado real:**

```text
AUC honesto (temporal + pipeline + test una vez): 0.7365

filas de train: 1200 · filas de test: 300 · solapamiento: 0
```

**Las tres piezas del antídoto:**

| Pieza | Qué evita |
|---|---|
| **Partición temporal** (ordenar por fecha y cortar) | Fuga temporal |
| **Preprocesado dentro del `Pipeline`** | Fuga de preprocesado |
| **El *test* se toca una sola vez** | Fuga humana (elegir con el examen) |

Y la comprobación final: **solapamiento 0** entre *train* y *test*.

### 4.5 · El *checklist* de la fuga (para cualquier proyecto)

| ✓ | Comprobación | Cómo |
|---|---|---|
| ☐ | ¿Ningún `.fit()` recibe la tabla completa? | Buscar `.fit(X)`; debe ser `.fit(X_train)` |
| ☐ | ¿Toda la preparación está **dentro** del `Pipeline`? | Imputar, escalar y codificar como pasos |
| ☐ | ¿La partición respeta el tiempo si hay fechas? | Ordenar y cortar, o `TimeSeriesSplit` |
| ☐ | ¿Alguna columna se conoce **solo después** del evento? | Preguntar por cada una |
| ☐ | ¿El AUC es sospechosamente alto (> 0,95)? | Investigar antes de celebrar |
| ☐ | ¿El *test* se ha mirado una sola vez? | Contar las veces |
| ☐ | ¿Hay filas del mismo cliente en *train* y *test*? | `GroupKFold` |
| ☐ | ¿Se reajustó algún paso compartido? | `clone()` (Tema 04) |

### 4.6 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Suponer que la fuga siempre sube la nota | Con `MinMaxScaler` salió **−0,00013** (¡bajó!) | La prueba es **dónde** se ajusta, no cuánto cambia |
| Añadir una columna sin incluirla en el `ColumnTransformer` | La columna **no entra** y todo parece igual | Comprobar `get_feature_names_out()` |
| Usar CV aleatoria con datos ordenados | Mezcla pasado y futuro | `TimeSeriesSplit` |
| Investigar el AUC alto «probando cosas» con el *test* | Se contamina el examen | Investigar sobre *train* |
| Confundir correlación con capacidad predictiva | Se acepta una columna derivada | Preguntar «¿se conoce al reservar?» |

---

## 5 · Ejemplos prácticos ejecutados

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| Media con todo vs solo train | La fuga de preprocesado más simple | **89,04** frente a **87,14** (1,9 días) |
| Preprocesado fuera del `Pipeline` | La fuga medida | **0,75819** frente a **0,75815** (**0,00004**) |
| Partición temporal | La fuga del futuro | **0,7525** frente a **0,7365** |
| Columna = respuesta | Fuga de objetivo | **AUC 1,0000** (+0,2419) |
| Columna = respuesta con 25 % de ruido | Fuga parcial | **AUC 0,8394** (+0,0812) |
| Etiqueta fabricada con una columna | El caso real | **AUC 0,9932** |
| `TimeSeriesSplit` | CV honesta con fechas | **0,7506** frente a 0,7578 |
| Antídoto completo | Todo junto | **0,7365** y **solapamiento 0** |

---

## 6 · Ejercicios

**Ejercicio 1 (básico).** ¿Qué diferencia hay entre `StandardScaler().fit(X)` y
`StandardScaler().fit(X_train)`? ¿Cuál es la correcta y por qué?

**Ejercicio 2 (básico).** Enumera los tres tipos de fuga y pon un ejemplo de cada uno **con columnas
de este fichero**.

**Ejercicio 3 (medio).** Mide la fuga de preprocesado usando `MinMaxScaler` en lugar de
`StandardScaler`. ¿La diferencia es mayor o menor? ¿Qué conclusión sacas?

**Ejercicio 4 (medio).** Repite la comparación aleatoria/temporal usando **solo** las 9 columnas
numéricas. ¿Se mantiene la diferencia?

**Ejercicio 5 (avanzado).** Añade a `X_train` una columna con `y_train` **más ruido** (25 %) y mide el
AUC. ¿Sigue siendo sospechosamente alto?

**Ejercicio 6 (avanzado).** Compara `TimeSeriesSplit` con `StratifiedKFold` en la validación cruzada
del modelo temporal. ¿Cuál es más optimista? ¿Por qué?

---

## 7 · Soluciones explicadas

### Solución 1

**Resultado real:**

```text
media con TODO (fuga): 89.041333
media con TRAIN      : 87.136667
diferencia           : 1.904667
```

**Explicación: la correcta es `fit(X_train)`.** En producción, cuando llegue una reserva nueva, solo
se tendrá el modelo entrenado con los datos que existían. **La media de «todo el fichero» no es un
dato disponible en ese momento**: incluye la propia reserva que hay que predecir.

### Solución 2

**Resultado real:**

```text
1) FUGA DE PREPROCESADO
   mediana de 'precio_noche' con todo: 93.2500 · con train: 93.6500

2) FUGA TEMPORAL
   partir al azar 'fecha_reserva': el modelo entrena con 2025-12 y se evalúa con 2024-01

3) FUGA DE OBJETIVO
   usar 'cancelada' o cualquier columna calculada a partir de ella
```

**Explicación:** las tres son **del mismo fichero** y las tres se cometen con facilidad. La mediana
cambia **0,4 €** entre «todo» y «train»: otra vez una diferencia pequeña que hace la medida
deshonesta. Y `cancelaciones_previas` **sí es legítima** (es historial del cliente, conocido al
reservar): distinguir eso exige **conocer el negocio**.

### Solución 3

**Resultado real:**

```text
MinMax BIEN (dentro) : AUC 0.75572
MinMax MAL  (fuera)  : AUC 0.75560
diferencia           : -0.00013
```

**Explicación — y esta es la respuesta importante:** con `MinMaxScaler` la fuga hace que el AUC salga
**un poco peor** (−0,00013), no mejor.

> **La fuga no garantiza una nota mejor.** Y ese es justo el motivo por el que es peligrosa: **no se
> detecta mirando si el número sube**. El problema no es el tamaño ni el signo de la diferencia; es
> que **la medida ya no es honesta**, porque el preprocesado aprendió de datos que no debería haber
> visto.

### Solución 4

**Resultado real:**

```text
solo numéricas · ALEATORIA: AUC 0.6518
solo numéricas · TEMPORAL : AUC 0.6249
diferencia                : -0.0269
```

**Explicación:** **sí se mantiene**, y además **la brecha es mayor** (2,7 puntos frente a 1,6 con
todas las columnas). La fuga temporal no depende de qué columnas se usen: es una propiedad de la
partición.

### Solución 5

**Resultado real:**

```text
con columna derivada de la respuesta (75 % de acierto): AUC 0.8394
sin ella:                                              AUC 0.7581
salto:                                                 +0.0812
```

**Explicación:** incluso con un **25 % de ruido**, el AUC sube **+0,0812** y se va a **0,8394**. Una
columna que es «casi» la respuesta **ya es fuga**: el modelo aprende a fiarse de ella y en producción
no la tendrá.

### Solución 6

**Resultado real:**

```text
StratifiedKFold (mezcla pasado y futuro): AUC 0.7578 +- 0.0146
TimeSeriesSplit  (respeta el orden)     : AUC 0.7506 +- 0.0110
diferencia                              : -0.0073
```

**Explicación:** **`StratifiedKFold` es más optimista** (0,7578 frente a 0,7506) porque sus trozos de
entrenamiento contienen reservas **posteriores** a las de validación: el modelo ve el futuro.
`TimeSeriesSplit` entrena siempre con lo anterior y valida con lo posterior: es la versión **honesta**,
y la que se debe usar con datos que tienen fecha.

---

## 8 · Resumen de los conceptos fundamentales

1. **Fuga de datos** = el modelo usa al entrenar información que **no tendrá al predecir**. Es
   **silenciosa**: no da error y produce números creíbles.
2. **Fuga de preprocesado**: `fit()` con todos los datos. Medido aquí: **0,75819 frente a 0,75815**
   (**0,00004**). Pequeñísima… y aun así inaceptable, porque **la medida deja de ser honesta**.
3. **Fuga temporal**: partir al azar con fechas. Aquí **0,7525** frente a **0,7365**.
4. **Fuga de objetivo**: una columna derivada de la respuesta. Con una copia de `y`: **AUC 1,0000**;
   con un 25 % de ruido: **0,8394**.
5. **Un AUC altísimo es una señal de alarma, no un premio.** El caso real del Tema 07 (**0,9932**) era
   fuga por construcción.
6. **La fuga no siempre sube la nota**: con `MinMaxScaler` salió **−0,00013**. Por eso no se detecta
   mirando el número; se evita **por diseño**.
7. **El antídoto principal es el `Pipeline`**: si imputar y escalar son **pasos de la cadena**, la
   fuga de preprocesado se vuelve **imposible por diseño**.
8. **`TimeSeriesSplit`** es la validación cruzada correcta con fechas: entrena con lo anterior y
   valida con lo posterior (trozos de 250 → 1250 filas entrenando).
9. **El *test* se toca una sola vez.** Mirarlo varias veces es fuga de información humana.
10. **El *checklist* de ocho preguntas** sirve para cualquier proyecto: `.fit(X)`, `Pipeline`, tiempo,
    columnas, AUC sospechoso, número de miradas al *test*, grupos repetidos y `clone()`.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 08 de 09*
