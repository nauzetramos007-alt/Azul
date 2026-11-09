# Tema 05 · Separación *train* / *test*
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable:** `cuaderno_3niveles.ipynb`, apartado «Tema 05» (celdas 111 a 129).
> Todos los números salen de ahí, sobre `reservas_sucio.csv` ya limpio (1500 filas).

---

## 1 · Explicación teórica

**Qué es.** Se aparta una parte de los datos **antes de mirar nada** (*test*) y solo se usa **al
final**, para saber si el modelo sirve con reservas que **nunca ha visto**. El resto (*train*) es
con lo que el modelo aprende.

**Para qué sirve.** Es el examen. Si el profesor deja estudiar con las mismas preguntas que luego
pone, un alumno que solo memoriza saca un 10… y no ha aprendido nada. **Sin esta separación no hay
forma de saber si el modelo sirve**: cualquier nota calculada sobre los mismos datos con los que se
entrenó es, como mínimo, optimista.

**Cómo funciona.** `train_test_split` reparte **filas**: cada fila va a un lado o al otro, nunca a
los dos. Tres decisiones:

| Decisión | Valor habitual | Por qué |
|---|---|---|
| **`test_size`** | 0,2 (20 %) | Suficiente para medir (300 reservas) y deja 1200 para entrenar |
| **`random_state`** | una semilla fija (42) | Para que **cualquiera** obtenga la misma partición |
| **`stratify`** | `stratify=y` | Para que la proporción de canceladas sea igual en las dos partes |

---

## 2 · 🟢 NIVEL BÁSICO

### 2.1 · La separación en tres líneas

```python
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=SEMILLA, stratify=y)
```

**Resultado real:**

```text
la tabla completa : (1500, 15)
train (80 %)     : (1200, 15) · canceladas: 0.471
test  (20 %)     : (300, 15) · canceladas: 0.47

índices train: [1057, 975, 447] · índices test: [865, 1248, 361]
suma de las dos partes: 1500 = filas totales: 1500
```

**Cómo se interpreta:** **1200 + 300 = 1500**, ninguna fila se pierde y ninguna está en los dos
lados (los índices son distintos). Y las dos partes tienen casi la misma proporción de canceladas
(0,471 / 0,470) porque se pidió `stratify=y`.

### 2.2 · Por qué hay que separar: el modelo que memoriza

```python
memorion = Pipeline([("prep", preparador),
                     ("knn", KNeighborsClassifier(n_neighbors=1))])
memorion.fit(X_train, y_train)
print(memorion.score(X_train, y_train), memorion.score(X_test, y_test))
```

**Resultado real:**

```text
acierto en TRAIN (datos ya vistos): 1.0
acierto en TEST  (datos nuevos)   : 0.5367
```

**Cómo se interpreta — es el ejemplo perfecto de por qué existe este tema:** KNN con **1 vecino**
memoriza. Para una fila de *train*, el vecino más cercano **es ella misma**, así que acierta el
**100 %**. En *test*, con datos que no ha visto, acierta el **53,7 %**: apenas mejor que lanzar una
moneda.

| Si midiéramos con… | Diríamos | ¿Es verdad? |
|---|---|---|
| *train* | «acierta el 100 %» | **No**: solo ha memorizado |
| *test* | «acierta el 54 %» | **Sí**: eso es lo que hará en producción |

**Eso es el sobreajuste** (*overfitting*): aprender de memoria los datos de entrenamiento en lugar
de la regla general.

### 2.3 · `stratify`

```python
_, _, ya, yb = train_test_split(X, y, test_size=0.2, random_state=SEMILLA)          # sin
# con stratify=y: (arriba)
```

**Resultado real:**

```text
SIN stratify -> train: 0.4617 · test: 0.5067
CON stratify -> train: 0.4708 · test: 0.47
la proporción real de canceladas en todo el fichero: 0.4707
```

**Cómo se interpreta:** sin `stratify`, el azar dio un *test* con **50,67 %** de canceladas frente
a la proporción real del **47,07 %**: casi 4 puntos de desviación. Con `stratify`, *train* y *test*
tienen **casi exactamente** la proporción real.

### 2.4 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Medir con *train* | Nota inflada (KNN k=1: **1,0000**) | Medir siempre con datos no vistos |
| No fijar `random_state` | Cada ejecución da cifras distintas | `random_state=SEMILLA` |
| No estratificar | El *test* puede desviarse varios puntos | `stratify=y` |
| Calcular la mediana **antes** de partir | **Fuga de datos** | Partir primero; imputar en el `Pipeline` |

---

## 3 · 🟡 NIVEL MEDIO

### 3.1 · Cuánto varía la proporción según la semilla

```python
for semilla in range(10):
    _, _, _, yb_ = train_test_split(X, y, test_size=0.2, random_state=semilla)
    _, _, _, yd_ = train_test_split(X, y, test_size=0.2, random_state=semilla, stratify=y)
```

**Resultado real:**

| semilla | test SIN stratify | test CON stratify |
|---|---|---|
| 0 | 0,5133 | 0,47 |
| 1 | 0,4700 | 0,47 |
| 2 | **0,4467** | 0,47 |
| 3 | 0,4600 | 0,47 |
| 4 | 0,4933 | 0,47 |
| 5 | 0,4600 | 0,47 |
| 6 | 0,4633 | 0,47 |
| 7 | 0,4567 | 0,47 |
| 8 | 0,4433 | 0,47 |
| 9 | 0,4567 | 0,47 |
| **desviación** | **0,02144** | **0,00000** |

**Cómo se interpreta:** sin `stratify`, la proporción del *test* baila entre **0,4433** y
**0,5133**: una desviación de **2,1 puntos**. Con `stratify`, es **0,47 siempre**, las diez veces
(desviación **0**). Es una garantía, no una probabilidad.

### 3.2 · Qué pasa al cambiar el tamaño del test

**Resultado real:**

| test_size | filas train | filas test | canceladas en test |
|---|---|---|---|
| 0,1 | 1350 | 150 | 0,473 |
| 0,2 | 1200 | 300 | 0,470 |
| 0,3 | 1050 | 450 | 0,471 |
| 0,5 | 750 | 750 | 0,471 |

**Cómo se interpreta:** es un **compromiso**:

- Con `test_size=0,1` se entrena con **1350** filas (bien) pero se mide con solo **150** (medida
  poco fiable: cada reserva mueve el resultado 0,0067).
- Con `test_size=0,5` se mide con **750** (muy fiable) pero se entrena con solo **750** (el modelo
  aprende peor).

El 80/20 es el compromiso habitual cuando hay pocos datos.

### 3.3 · Cuánto cambia el resultado según qué filas caigan en el test

```python
for semilla in range(10):
    ...  # misma regresión logística, distinta partición
    auc_por_semilla.append(roc_auc_score(yb_, mod_.predict_proba(Xb_)[:, 1]))
```

**Resultado real:**

```text
AUC en test para 10 particiones distintas:
[0.729 0.744 0.749 0.719 0.811 0.710 0.748 0.715 0.738 0.706]

media: 0.737 · desviación: 0.029
mínimo: 0.706 · máximo: 0.811
```

**Cómo se interpreta — esta es la conclusión más importante del tema:** **el mismo modelo**, con los
mismos datos, da notas que van de **0,706 a 0,811** solo por cambiar qué filas cayeron en el
*test*. Es un rango de **más de 10 puntos de AUC**.

> **Consecuencia práctica:** una sola partición **no basta** para comparar dos modelos. Si uno da
> 0,75 y otro 0,74 con una sola partición, **no se puede afirmar que el primero sea mejor**: la
> diferencia está dentro del ruido. Por eso existe la **validación cruzada** (Tema 07), que da
> **media ± desviación**.

---

## 4 · 🔴 NIVEL AVANZADO

### 4.1 · Partición temporal

```python
ordenado = limpia.sort_values("fecha_reserva").reset_index(drop=True)
corte = int(len(ordenado) * 0.8)
train_t, test_t = ordenado.iloc[:corte], ordenado.iloc[corte:]
```

**Resultado real:**

```text
train temporal: (1200, 19) · test temporal: (300, 19)
fechas train: 2024-01-01 -> 2025-08-07
fechas test : 2025-08-08 -> 2025-12-30

canceladas: train 0.463 · test 0.5
```

**Cómo se interpreta:** el corte cae el **7 de agosto de 2025**. El modelo entrena con todo lo
anterior y examina con lo posterior: **nunca ve el futuro**. Y hay un detalle revelador: el *test*
tiene **50,0 %** de canceladas frente al **46,3 %** del *train* — el reparto **no es estable en el
tiempo**, cosa que la partición aleatoria oculta.

### 4.2 · Aleatorio frente a temporal, con el mismo modelo

**Resultado real:**

| Partición | AUC |
|---|---|
| Aleatoria | **0,752** |
| Temporal | **0,737** |
| diferencia | **−0,016** |

**Cómo se interpreta:** la temporal da **peor** nota… y es la **más honesta**. Motivos:

1. En la aleatoria, el modelo puede **entrenar con diciembre de 2025** y examinarse con **enero de
   2024**: está usando información del futuro. En producción eso no existe.
2. En la temporal se enfrenta a un periodo nuevo, con **más cancelaciones** (50 % frente a 46,3 %).
3. Por tanto, **la estimación realista es 0,737, no 0,752.**

> **El error clásico con datos con fecha:** partir al azar «porque es más fácil». Con reservas,
> ventas, visitas o cualquier serie temporal, la partición **debe** ser temporal.

### 4.3 · Tres conjuntos: train, validación y test

```python
X_train_val, X_test_final, y_train_val, y_test_final = train_test_split(
    X, y, test_size=0.2, random_state=SEMILLA, stratify=y)
X_tr, X_val, y_tr, y_val = train_test_split(
    X_train_val, y_train_val, test_size=0.25, random_state=SEMILLA, stratify=y_train_val)
```

**Resultado real:**

```text
train      : (900, 15) · canceladas: 0.471
validación : (300, 15) · canceladas: 0.47
test final : (300, 15) · canceladas: 0.47
suma: 1500 = 1500
```

**Cómo se interpreta:** `test_size=0,25` **del 80 %** restante es el 20 % del total, así que salen
**900 / 300 / 300**. Cada conjunto tiene su papel:

| Conjunto | Para qué | Cuántas veces se mira |
|---|---|---|
| **train** | El modelo aprende | Muchas |
| **validación** | Elegir modelo e hiperparámetros | Muchas |
| **test** | Informar del resultado final | **Una** |

> **Por qué hacen falta tres:** si se usa el *test* para elegir entre 20 configuraciones, se está
> **estudiando con las respuestas**. La nota final sería optimista otra vez. El *test* es un examen
> que se abre **una vez**.

### 4.4 · Cuándo usar cada tipo de partición

| Situación | Partición | Por qué |
|---|---|---|
| Datos sin orden temporal | **Aleatoria estratificada** | Es la más justa y estable |
| **Reservas, ventas, cualquier serie temporal** | **Temporal** | En producción se predice el **futuro** |
| Vas a comparar muchos modelos o hiperparámetros | **Tres conjuntos** | Si eliges con el *test*, el *test* deja de valer |
| Varias filas del mismo cliente | **Por grupo** (`GroupKFold`) | Si no, el mismo cliente está en *train* y en *test* |
| Clases muy desbalanceadas | **Estratificada** (obligatorio) | Sin ella, el *test* puede no tener casos de la clase rara |

### 4.5 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Partición aleatoria con fechas | El modelo «conoce el futuro» (0,752 frente a 0,737) | Ordenar por fecha y cortar |
| Elegir el modelo mirando el *test* | El *test* deja de ser un examen | Tres conjuntos |
| Comparar dos modelos con una sola partición | La diferencia puede ser puro ruido (rango 0,706–0,811) | Validación cruzada con media ± desviación |
| Comparar dos particiones temporales de distinto corte | No son comparables: cambia el periodo examinado | Fijar el corte antes de comparar |
| Repartir filas de un mismo cliente entre *train* y *test* | Se filtra información del cliente | `GroupKFold` |

---

## 5 · Ejemplos prácticos ejecutados

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| `train_test_split` 80/20 | La separación básica | 1200 + 300 = **1500** |
| KNN con 1 vecino | **Sobreajuste** | train **1,0000** · test **0,5367** |
| Sin `stratify` | El azar desequilibra | test 0,5067 frente a 0,4707 real |
| Con `stratify` | Proporción garantizada | 0,4708 / 0,470 |
| 10 semillas | Estabilidad de la proporción | desviación **0,021** sin · **0** con |
| Cambiar `test_size` | El compromiso | 150 ↔ 750 filas de test |
| 10 particiones × mismo modelo | **Fragilidad de una sola nota** | AUC **0,706 – 0,811** |
| Partición temporal | Entrenar con el pasado | train hasta 2025-08-07, test desde 2025-08-08 |
| Aleatoria vs temporal | La honesta da menos | **0,752** frente a **0,737** |
| Tres conjuntos | Elegir sin tocar el *test* | 900 / 300 / 300 |

---

## 6 · Ejercicios

**Ejercicio 1 (básico).** Haz una partición 70/30 y comprueba cuántas filas quedan en cada parte y
cuál es la proporción de canceladas. ¿Sigue sumando 1500?

**Ejercicio 2 (básico).** ¿Qué pasa si no se pone `random_state`? Ejecútalo dos veces y compara los
shapes y las proporciones.

**Ejercicio 3 (medio).** Haz una partición **sin** `stratify` con 5 semillas distintas y anota la
proporción de canceladas en el test. ¿Cuánto se aleja del 0,4707 real?

**Ejercicio 4 (medio).** Repite la comparación de AUC entre particiones usando
`KNeighborsClassifier` en vez de regresión logística. ¿Varía más o menos?

**Ejercicio 5 (avanzado).** Haz una partición temporal con un 70 % de train en vez del 80 %. ¿Se
pueden comparar los dos AUC? ¿Por qué?

**Ejercicio 6 (avanzado).** Comprueba con código que **ninguna** fila está a la vez en *train* y en
*test*, tanto en la partición aleatoria como en la temporal.

---

## 7 · Soluciones explicadas

### Solución 1

```python
Xa_, Xb_, ya_, yb_ = train_test_split(X, y, test_size=0.3, random_state=SEMILLA, stratify=y)
```

**Resultado real:** `train: (1050, 15) · canceladas: 0.4705` · `test: (450, 15) · canceladas:
0.4711` · `suma : 1500 = 1500`

**Explicación:** 30 % de 1500 = **450** en *test* y **1050** en *train*. Sigue sumando 1500 y la
proporción se mantiene en las dos partes gracias a `stratify`.

### Solución 2

**Resultado real:**

```text
intento 1: train (1200, 15) test (300, 15) canceladas test 0.4700
intento 2: train (1200, 15) test (300, 15) canceladas test 0.4700
```

**Explicación:** los **shapes** son iguales porque `test_size` fija la cantidad; lo que cambia son
**las filas** que caen en cada lado. Y aquí aparece una lección importante sobre el azar: en esta
ejecución la proporción **coincidió** las dos veces (0,4700). **Que coincida dos veces no garantiza
nada** — en la Solución 3, con otras semillas, la desviación llega a **+0,0426**. Por eso el
cuaderno fija `SEMILLA = 42`: para que **cualquiera obtenga exactamente lo mismo** y las cifras del
informe sean reproducibles.

### Solución 3

**Resultado real:**

| semilla | canceladas en test | diferencia con la real (0,4707) |
|---|---|---|
| 0 | 0,5133 | **+0,0426** |
| 1 | 0,4700 | −0,0007 |
| 2 | 0,4467 | −0,0240 |
| 3 | 0,4600 | −0,0107 |
| 4 | 0,4933 | +0,0226 |

**Explicación:** se aleja hasta **4,3 puntos** de la proporción real. Es poco **porque este fichero
está equilibrado** (47,1 % de canceladas). Con clases desbalanceadas (por ejemplo 5 % de
canceladas), **no estratificar** podría dejar el *test* con muy pocos casos de la clase rara, y la
medida de F1 o *recall* sería un desastre.

### Solución 4

**Resultado real:**

```text
AUC de KNN en 5 particiones: [0.639 0.639 0.654 0.646 0.674]
media: 0.650 · desviación: 0.013
```

**Explicación — dos conclusiones, y la segunda sorprende:**

1. **KNN es peor en media** (0,650 frente a 0,737 de la regresión logística). **El modelo importa
   más que la partición.**
2. **KNN varía menos entre particiones** (desviación 0,013 frente a 0,029). Es decir, **el modelo
   más potente es también el más sensible** a qué filas le toquen en el *test*.

Esto refuerza la conclusión del 3.3: **una sola partición es una medida frágil**, y hay que
acompañarla siempre de su desviación.

### Solución 5

**Resultado real:**

```text
train 70 % (1050 filas) -> test 450 filas · fechas test 2025-05-25 -> 2025-12-30 · AUC 0.759
train 80 % (1200 filas) -> test 300 filas · fechas test 2025-08-08 -> 2025-12-30 · AUC 0.737
```

**Explicación: los dos AUC NO son comparables.** No solo cambia la cantidad de datos: **cambia el
periodo examinado**. Con 70 % el *test* empieza el **2025-05-25**; con 80 %, el **2025-08-08**.
Decir «con 70 % entrena mejor» a partir de estas cifras sería un **error de interpretación**: los
0,759 y 0,737 se refieren a futuros distintos.

> **Regla:** para comparar dos configuraciones con partición temporal, **el corte debe ser el
> mismo**. Si no, se están comparando dos experimentos distintos.

### Solución 6

**Resultado real:**

```text
¿id_reserva está en X? False
filas (índices) en train Y en test: 0 -> debe ser 0
en la partición temporal: 0 -> debe ser 0
```

**Explicación:** `id_reserva` se excluyó en el Tema 03 por no tener capacidad predictiva, así que la
comprobación se hace con el **índice de las filas**, que sí identifica cada reserva. El cruce da
**0 filas en común** en las dos particiones:

- En la **aleatoria**, porque `train_test_split` reparte filas sin repetir.
- En la **temporal**, por construcción: es un corte por fecha, las dos partes son disjuntas.

> **Por qué esta comprobación importa:** si una misma reserva estuviera en las dos partes, el modelo
> la habría visto en el entrenamiento y el examen estaría «hecho con las respuestas». Se comprueba
> **una vez** y se deja escrito.

---

## 8 · Resumen de los conceptos fundamentales

1. **Se aparta el *test* antes de mirar nada** y se usa **una sola vez**. Sin eso, ninguna nota es
   honesta.
2. **`train_test_split` reparte filas**: 1200 + 300 = **1500**, ninguna en los dos lados.
3. **Medir con *train* engaña**: KNN con 1 vecino da **1,0000** en *train* y **0,5367** en *test*.
   Eso es **sobreajuste**.
4. **`stratify=y`** garantiza la proporción: desviación **0,00000** frente a **0,02144** sin él.
5. **`random_state`** fija el sorteo para que el resultado sea **reproducible**.
6. **`test_size` es un compromiso**: más *test* = medida más fiable, menos datos para aprender.
7. **Una sola partición es frágil**: el mismo modelo da AUC de **0,706 a 0,811** según la semilla.
   Por eso hace falta **validación cruzada** con media ± desviación.
8. **Con fechas se parte en temporal**: 0,752 (aleatoria) frente a **0,737** (temporal). La segunda
   es la estimación realista.
9. **Tres conjuntos** (900/300/300) cuando se comparan muchos modelos: el *test* se abre una vez.
10. **Nunca calcular la mediana (ni nada aprendido) antes de partir**: eso es fuga de datos.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 05 de 09*
