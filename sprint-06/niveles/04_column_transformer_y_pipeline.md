# Tema 04 · `ColumnTransformer` y `Pipeline`
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable:** `cuaderno_3niveles.ipynb`, apartado «Tema 04» (celdas 89 a 108).
> Todos los números salen de ahí, ejecutados sobre `reservas_sucio.csv` ya limpio (1500 filas).

---

## 1 · Explicación teórica

**Qué es.** Un **`Pipeline`** es una **cadena de montaje**: la tabla entra por un lado, pasa por
varias máquinas (imputar, escalar, codificar) y sale al modelo. Se monta **una vez** y se ejecuta
**siempre en el mismo orden**.

Un **`ColumnTransformer`** es la pieza de la cadena que trata **grupos de columnas de forma
distinta**: los números por una ventanilla y el texto por otra.

**Para qué sirve.** Tres razones, de menos a más importante:

1. **Comodidad:** preparar y modelar es **una sola llamada** (`modelo.fit(X_train, y_train)`), no
   cinco pasos que hay que recordar en orden.
2. **Reutilización:** el mismo objeto sirve para entrenar y para predecir reservas nuevas, aplicando
   **exactamente** lo que aprendió.
3. **La razón de verdad — evitar la fuga de datos:** como la imputación y el escalado son **pasos
   de la cadena**, en cada vuelta de la validación cruzada se ajustan **solos** con los datos de
   entrenamiento de esa vuelta. **Nadie tiene que acordarse de nada**: el error se vuelve difícil
   de cometer.

**Cómo funciona.** Cada paso es una pareja `("nombre", objeto)`:

```python
Pipeline([("imputar", SimpleImputer(strategy="median")),
          ("escalar", StandardScaler()),
          ("modelo",  LogisticRegression(max_iter=1000))])
```

| Método | Qué hace | Cuándo se usa |
|---|---|---|
| `.fit(X, y)` | **Aprende** | Con **train**, una vez |
| `.transform(X)` | **Aplica** lo aprendido | Con train y con test |
| `.fit_transform(X)` | Aprende y aplica | Solo en pasos intermedios |
| `.predict(X)` | Predice | Con test o datos nuevos |

**Lo que nunca se hace:** `.fit()` con el *test*. Ni una vez.

---

## 2 · 🟢 NIVEL BÁSICO

### 2.1 · Un `Pipeline` mínimo

```python
pasos = Pipeline([
    ("imputar", SimpleImputer(strategy="median")),
    ("escalar", StandardScaler()),
])
print(pasos)
```

**Resultado real:**

```text
Pipeline(steps=[('imputar', SimpleImputer(strategy='median')),
                ('escalar', StandardScaler())])
```

**Cómo se interpreta:** `print()` de un `Pipeline` enseña **toda la cadena con sus nombres**. Esa
es la primera ventaja de poner nombres: se puede leer la receta de un vistazo.

### 2.2 · Lo que un `Pipeline` **aprende**

```python
pasos.fit(numericas)
print(pasos.named_steps["imputar"].statistics_)
```

**Resultado real (medianas aprendidas):**

| columna | mediana |
|---|---|
| antelacion_dias | 76.00 |
| noches | 5.00 |
| adultos | 2.00 |
| ninos | 0.00 |
| precio_noche | 93.25 |
| peticiones_especiales | 0.00 |
| cliente_repetidor | 0.00 |
| cancelaciones_previas | 0.00 |
| mes_llegada | 6.00 |

**Y las medias que aprendió el escalador:** `antelacion_dias` 89.04 · `noches` 5.49 ·
`adultos` 2.23 · `ninos` 0.46

**Cómo se interpreta — esta es la clave de todo el tema:** el `Pipeline` **guarda lo que ha
aprendido** dentro de sí mismo (`statistics_`, `mean_`). Cuando después se le pasan datos nuevos,
**aplica esos números**, no los recalcula. Por eso:
- `.fit()` se llama **una sola vez**, con *train*.
- `.predict()` se puede llamar **un millón de veces**, con datos nuevos, sin volver a aprender.

### 2.3 · Los tres métodos

```python
print(pasos.fit(numericas) is pasos)              # True: fit devuelve el propio objeto
print(pasos.transform(numericas).shape)           # (1500, 9)
print(pipeline.fit_transform(numericas).shape)    # (1500, 9)
```

**Resultado real:**

```text
1) fit        -> aprende (no devuelve nada): True
2) transform  -> aplica lo aprendido, forma: (1500, 9)
3) fit_transform -> las dos cosas, forma: (1500, 9)
```

**Cómo se interpreta:** `.fit()` **devuelve el propio objeto** (por eso se pueden encadenar
llamadas como `.fit(...).predict(...)`). `.transform()` no aprende nada: solo aplica.

### 2.4 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| `.fit()` con el *test* | **Fuga de datos** | `.fit()` solo con `X_train` |
| Llamar `.fit_transform()` sobre el *test* | Se reaprende con el *test* | Sobre el *test*: `.transform()` o `.predict()` |
| Poner el modelo en medio de la cadena | `NotFittedError` o formas raras | El modelo va **siempre el último** |
| Nombres con espacios o mayúsculas | Rutas de parámetros incómodas (`prep__Cat`) | Minúsculas y guion bajo |

---

## 3 · 🟡 NIVEL MEDIO

### 3.1 · `ColumnTransformer`: una ventanilla por grupo

```python
preprocesado = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", StandardScaler())]), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])
```

**Cómo se lee:** cada ventanilla es una tupla de **tres** cosas:
`(nombre, qué hace, a qué columnas se aplica)`.

```text
ColumnTransformer
 ├── num → Pipeline(imp=SimpleImputer(median), esc=StandardScaler)
 │          sobre ['antelacion_dias', 'noches', …] (9 columnas)
 └── cat → Pipeline(imp=SimpleImputer(most_frequent), oh=OneHotEncoder)
            sobre ['tipo_habitacion', 'regimen', 'canal', …] (6 columnas)
```

### 3.2 · Las columnas que genera

```python
matriz = preprocesado.fit_transform(X)
nombres = list(preprocesado.get_feature_names_out())
```

**Resultado real:**

```text
forma de entrada: (1500, 15)
forma de salida : (1500, 34) = 9 numéricas + 25 de texto

primeras 6 columnas generadas: ['num__antelacion_dias', 'num__noches', 'num__adultos',
                                'num__ninos', 'num__precio_noche', 'num__peticiones_especiales']
últimas 4 columnas generadas : ['cat__tarifa_no_reembolsable', 'cat__deposito_parcial',
                                'cat__deposito_sin_deposito', 'cat__deposito_total']
```

**Cómo se interpreta:**

- **15 columnas de entrada → 34 de salida.** Cada nombre lleva el **prefijo de su rama**
  (`num__`, `cat__`): así se sabe de dónde viene cada columna del modelo.
- Este `34` es exactamente el número que aparece en el cuaderno del reto
  (`(1200, 15) → (1200, 34)`).

### 3.3 · 🕵️ 25 no es 27: el detalle del imputador

En el **Tema 03**, codificar las 6 categóricas solas daba **27** columnas. Aquí dan **25**.
**No es un error**, y la diferencia es importante:

| Montaje | Columnas | Por qué |
|---|---|---|
| `OneHotEncoder` **solo** | **27** | Ve nulos en `regimen` y `pais_origen` y crea `regimen_nan` y `pais_origen_nan` |
| `SimpleImputer` → `OneHotEncoder` | **25** | El imputador **rellena** los nulos con `desayuno` y `ES` **antes** de codificar, así que el codificador ya no ve ninguno |

**La consecuencia, que hay que saber explicar:** al poner el imputador delante, **se pierde la
categoría «no sabemos el régimen»**. Las 59 reservas sin régimen pasan a contar como `desayuno`,
y las 112 sin país como `ES`. El modelo **ya no puede distinguirlas**.

> **Decisión de diseño, no accidente:** si se quiere que «sin dato» sea una categoría propia, hay
> que **no imputar** esa columna antes de codificar, o imputar con una etiqueta explícita tipo
> `"desconocido"`. En este trabajo se mantiene el imputador (que es lo que pide el reto), pero se
> **documenta** la consecuencia en el informe (apartado 6, IA responsable).

### 3.4 · La cadena completa: preparar + modelar en un objeto

```python
modelo = Pipeline([("prep", preprocesado),
                   ("clf", LogisticRegression(max_iter=1000))])
modelo.fit(X_train, y_train)
```

**Resultado real:**

```text
predicciones: [0 1 0 0 0 0 0 0 1 1]
probabilidades: [0.404 0.752 0.388 0.139 0.085]
clases que conoce: [0 1]
```

**Cómo se interpreta:** `predict` devuelve la clase (0 o 1) y `predict_proba` la probabilidad.
`modelo.classes_` dice en qué orden están las columnas de `predict_proba`:
`[:, 1]` es «probabilidad de cancelar».

### 3.5 · Predecir un caso nuevo

```python
caso_nuevo = pd.DataFrame([{ "antelacion_dias": 200, "noches": 5, …, "canal": "agencia", … }])
print(modelo.predict_proba(caso_nuevo)[0, 1])
```

**Resultado real:** `probabilidad de cancelación: 0.919` · `predicción: 1`

**Cómo se interpreta:** una reserva con **200 días de antelación**, 2 cancelaciones previas y
tarifa flexible sale con **91,9 % de probabilidad de cancelar**. Tiene sentido: son justo las tres
señales que el modelo había encontrado. Y funciona porque la fila se pasa **como DataFrame con los
mismos nombres de columna**.

### 3.6 · Errores frecuentes del nivel medio

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Pasar un `ndarray` en vez de un DataFrame | `ValueError: columnas no encontradas` | Mismos nombres de columna siempre |
| Nombres de columna distintos en `predict` | El `ColumnTransformer` no las encuentra | Guardar la lista de columnas usadas |
| `transformers` mal escritos | `ValueError` al ajustar | Tres elementos por tupla |
| Suponer que imputar y codificar da lo mismo con o sin imputador | Cambia el número de columnas (27 → 25) | Comprobar `get_feature_names_out()` |

---

## 4 · 🔴 NIVEL AVANZADO

### 4.1 · La prueba de que el `Pipeline` no tiene fuga

La pregunta del millón: *¿de verdad el preprocesado se reajusta en cada vuelta de la validación
cruzada?* Se puede **ver**:

```python
for numero, (idx_train, _) in enumerate(cv.split(X_train, y_train), start=1):
    copia = clone(preprocesado)
    copia.fit(X_train.iloc[idx_train])          # solo el trozo de train de esa vuelta
    rama_num = copia.named_transformers_["num"]
    print(copia... named_steps["imp"].statistics_[0])
```

**Resultado real (mediana y media de `antelacion_dias` en cada vuelta):**

| Vuelta | Mediana | Media |
|---|---|---|
| 1 | 69.000 | 84.787 |
| 2 | 73.000 | 87.515 |
| 3 | 75.000 | 87.979 |
| 4 | 72.500 | 86.855 |
| 5 | 74.500 | 88.547 |

**Cómo se interpreta — esta es la prueba:** **cada vuelta aprende una mediana distinta**. Son las
medianas de sus 960 filas de entrenamiento. Si el preprocesado estuviera ajustado **fuera** del
`Pipeline`, las cinco medianas serían **idénticas** (la de los 1200 de train) y además habrían
usado el *test* en algún momento.

> **Detalle técnico que cuesta:** `ColumnTransformer` **no** tiene `.named_steps` (eso es de
> `Pipeline`); tiene **`.named_transformers_`**, y solo **después** de ajustarlo. Es un error muy
> habitual la primera vez.

### 4.2 · La misma tarea hecha mal: fuera del `Pipeline`

```python
preprocesado_mal = clone(preprocesado).fit(X)     # <-- el test se cuela aquí
X_train_mal = preprocesado_mal.transform(X_train)
auc_mal = cross_val_score(LogisticRegression(), X_train_mal, y_train, cv=cv, scoring="roc_auc")
auc_bien = cross_val_score(modelo, X_train, y_train, cv=cv, scoring="roc_auc")
```

**Resultado real:**

| | media | desviación |
|---|---|---|
| **MAL** · preprocesado fuera | 0,75819 | 0,02515 |
| **BIEN** · dentro del `Pipeline` | 0,75815 | 0,02495 |
| **diferencia** | **0,00004** | |

**Cómo se interpreta (y esto es lo más importante de todo el tema):**

> La diferencia es **0,00004**. Es decir, **la fuga no da un número escandaloso**. Y **eso es
> precisamente lo peligroso**: un resultado ligeramente optimista **que nadie detecta** mirando la
> tabla. La nota «mala» es un poco mejor porque el preprocesado ha visto el *test*. El problema no
> es *cuánto* cambia, es que **ya no es una medida honesta**.

Por eso la regla no es «comprobar si mejora mucho», sino **estructurar el código para que la fuga
sea imposible**: preparación **dentro** del `Pipeline`.

### 4.3 · Inspeccionar y modificar la cadena por su nombre

```python
print(list(modelo.named_steps))                  # ['prep', 'clf']
for clave, valor in modelo.get_params().items():
    if clave.startswith("clf__"):
        print(clave, valor)
```

**Resultado real (extracto):**

```text
clf__C                   = 1.0
clf__class_weight        = None
clf__fit_intercept       = True
clf__max_iter            = 1000
clf__solver              = lbfgs
clf__tol                 = 0.0001
```

**Cómo se interpreta:** `get_params()` da **todas las perillas de toda la cadena** con la ruta
completa `paso__parametro`. Ese formato es exactamente lo que come `GridSearchCV` (Tema 07):

```python
modelo_ajustado = clone(modelo).set_params(clf__C=0.5)
```

Y se puede cambiar un parámetro **sin reescribir el código**. Por eso los nombres importan.

### 4.4 · ⚠️ El peligro del que casi nadie habla: el `Pipeline` guarda **referencias**, no copias

Este es un fallo que encontramos **de verdad** al construir este cuaderno, y merece contarse.

```python
print(modelo.named_steps["prep"] is preprocesado)    # True
```

**Resultado real:**

```text
¿modelo.named_steps['prep'] ES el mismo objeto que preprocesado? True
¿y clone(preprocesado)? objeto NUEVO (esto es lo que hace clone)

antes   -> probabilidad 0.4041 · mediana de antelación 72.50
después -> probabilidad 0.3985 · mediana de antelación 76.00
¿han cambiado? True
```

**Qué ha pasado:** alguien llamó a `preprocesado.fit_transform(X)` (con **todos** los datos, por
ejemplo solo para mirar la forma de la matriz). Como `modelo` **no guarda una copia** de
`preprocesado` sino **una referencia al mismo objeto**, el modelo entrenado **cambió sin que nadie
lo tocara**: su imputador pasó a usar la mediana de todos los datos (76,00 en vez de 72,50) y sus
predicciones cambiaron (0,4041 → 0,3985). **Fuga de datos silenciosa, por un `fit` de más en otra
celda.**

| Herramienta | Qué hace | Cuándo |
|---|---|---|
| `modelo = Pipeline([("prep", pre), …])` | Guarda **la referencia** | Normal, mientras no se reajuste `pre` por separado |
| **`clone(pre)`** | Crea un objeto **nuevo** y sin entrenar | **Siempre** que se vaya a ajustar una copia |
| `modelo.fit(...)` | Reajusta **todo** el `Pipeline` | Cuando se quiere reentrenar de verdad |

**La regla práctica:** si se va a **volver a ajustar** algo que ya forma parte de un modelo
entrenado, se usa **`clone()`**. Y si se quiere "solo mirar" cómo queda la matriz, se usa una copia.

### 4.5 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Reajustar un paso compartido con todos los datos | **El modelo cambia sin tocarlo** (fuga silenciosa) | `clone()` antes de ajustar copias |
| Usar `.named_steps` en un `ColumnTransformer` | `AttributeError` | `.named_transformers_` (tras ajustar) |
| Creer que «si la diferencia es pequeña no hay fuga» | La fuga puede ser de 0,00004 y ser grave | La prueba es **dónde** se ajusta |
| Imputar antes de codificar sin pensarlo | Se pierde la categoría «sin dato» (27 → 25 columnas) | Decidirlo y documentarlo |

---

## 5 · Ejemplos prácticos ejecutados

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| `print(pasos)` | La cadena se lee entera | 2 pasos con nombre |
| `statistics_` | El `Pipeline` **aprende** y **guarda** | 9 medianas (76,00 / 5,00 / 93,25…) |
| `ColumnTransformer` | Una ventanilla por grupo | 9 numéricas + 6 de texto |
| `get_feature_names_out()` | 15 → 34 columnas con prefijo | `num__antelacion_dias`, `cat__canal_agencia`… |
| Imputador + codificador | 27 → **25** columnas | Se pierde la categoría «sin dato» |
| `predict_proba` | Probabilidad de cancelar | Reserva con 200 días de antelación → **0,919** |
| Medianas por vuelta de CV | **No hay fuga** | 69,0 / 73,0 / 75,0 / 72,5 / 74,5 |
| Preprocesado fuera del Pipeline | La nota se infla | 0,75819 frente a 0,75815 (**0,00004**) |
| `get_params()` | Perillas con ruta `clf__C` | `clf__C = 1.0` |
| Reajustar un paso compartido | **El modelo cambia solo** | 0,4041 → 0,3985 |

---

## 6 · Ejercicios

**Ejercicio 1 (básico).** Monta un `Pipeline` de tres pasos: imputar con la mediana, escalar y una
regresión logística. Imprímelo y comprueba que se ven los tres nombres.

**Ejercicio 2 (básico).** Después de `pasos.fit(numericas)`, ¿qué contiene
`pasos.named_steps["imputar"].statistics_`? ¿Cuántos valores tiene y por qué?

**Ejercicio 3 (medio).** Añade al `ColumnTransformer` una tercera rama `"sin_tocar"` que deje pasar
una columna tal cual. ¿Cuántas columnas salen ahora?

**Ejercicio 4 (medio).** ¿Cuántas columnas genera `get_feature_names_out()`? ¿Coincide con la
matriz? ¿Por qué son 25 de texto y no 27?

**Ejercicio 5 (avanzado).** Cambia `SimpleImputer(strategy="median")` por `strategy="mean"` en la
rama numérica y compara el AUC con validación cruzada. ¿Cambia algo?

**Ejercicio 6 (avanzado).** Demuestra con código que el `Pipeline` **aplica** lo aprendido y **no**
lo recalcula: ajusta, predice un caso extremo y comprueba que las medianas no cambian.

---

## 7 · Soluciones explicadas

### Solución 1

```python
tres_pasos = Pipeline([
    ("imputar", SimpleImputer(strategy="median")),
    ("escalar", StandardScaler()),
    ("modelo",  LogisticRegression(max_iter=1000)),
])
print(tres_pasos)
```

**Resultado real:** se ven los tres pasos · `nombres: ['imputar', 'escalar', 'modelo']`

**Explicación:** el modelo va **el último**, siempre. Los pasos anteriores transforman y el último
aprende.

### Solución 2

**Resultado real:** `tipo: ndarray` · `cuántos valores: 9` (igual que `len(columnas_num)`)

| columna | mediana |
|---|---|
| antelacion_dias | 76.00 |
| noches | 5.00 |
| adultos | 2.00 |
| ninos | 0.00 |
| precio_noche | 93.25 |
| peticiones_especiales | 0.00 |
| cliente_repetidor | 0.00 |
| cancelaciones_previas | 0.00 |
| mes_llegada | 6.00 |

**Explicación:** **un valor por columna**, en el mismo orden que `columnas_num`. Es la mediana que
usará para rellenar el hueco de **esa** columna cuando lleguen datos nuevos. Si el orden de las
columnas cambiara, el imputador rellenaría con la mediana equivocada.

### Solución 3

```python
("sin_tocar", "passthrough", ["adultos"])
```

**Resultado real:** `forma con la rama extra: (1500, 35)` (34 + 1)

**Explicación:** `"passthrough"` deja la columna **sin transformar**. Sirve para comparar versiones
o para modelos de árboles, que no necesitan escalado. `adultos` sale **dos veces** (una escalada y
otra tal cual) porque está en `columnas_num` y también en la rama nueva.

### Solución 4

**Resultado real:**

```text
nombres que devuelve: 34
columnas de la matriz: 34
¿coinciden? True

reparto por rama:
   empiezan por num__: 9
   empiezan por cat__: 25
```

**Explicación:** coinciden, y son **25 de texto, no 27**, porque el `SimpleImputer` de la rama
`cat` **rellena los nulos antes** de codificar. Las dos columnas que faltan son las «de valor
ausente» (`regimen_nan`, `pais_origen_nan`) que sí aparecían en el Tema 03, donde se codificaba
**sin** imputar antes. **Imputar antes de codificar elimina la categoría «no sabemos».**

### Solución 5

```python
resultado = cross_val_score(modelo_media, X_train, y_train, cv=cv, scoring="roc_auc")
```

**Resultado real:**

| Imputación | AUC media ± desv. |
|---|---|
| Mediana | 0,7581 ± 0,025 |
| Media | 0,7585 ± 0,025 |
| **diferencia** | **0,0003** |

**Explicación:** cambia **muy poco**, porque solo afecta a las **87 filas** con `precio_noche` nulo
y a las **46** con `adultos` nulo — pocas filas como para mover el AUC. Aun así, **la mediana sigue
siendo la elección más segura**: con la media, cada hueco de precio se rellenaría con **102,86 €**
en lugar de **93,25 €** (Tema 02), es decir, se inventaría un precio más alto.

### Solución 6

**Resultado real:**

```text
¿cambian las medianas al predecir el caso extremo? False
mediana de antelacion aprendida: 72.5
probabilidad del caso normal : 0.919
probabilidad del caso extremo: 0.0
```

**Explicación:** las medianas **no cambian** (`False` significa «no han cambiado»): el `Pipeline`
ya aprendió con *train* y solo **aplica**. Un caso nuevo **jamás** modifica lo aprendido. Esa es
exactamente la propiedad que evita la fuga.

Y el contraste de probabilidades es muy didáctico: la reserva normal (200 días de antelación) da
**0,919**, y la misma reserva con **500 días** y **5000 €/noche** da **0,000**. El escalado deja
esos valores muy lejos del centro, y la regresión logística los empuja hacia «no cancela».

> **Contraste con 4.4:** ahí las medianas **sí** cambiaron, y fue porque alguien **reajustó** el
> paso. Predecir no reajusta; `.fit()` sí. Esa es toda la diferencia.

---

## 8 · Resumen de los conceptos fundamentales

1. **`Pipeline`** = cadena de montaje. **`ColumnTransformer`** = una ventanilla por grupo de
   columnas, con la forma `(nombre, qué hace, a qué columnas)`.
2. **`.fit()` aprende, `.transform()` aplica, `.predict()` predice.** `.fit()` devuelve el propio
   objeto; `.fit()` con el *test*, **nunca**.
3. **El `Pipeline` guarda lo aprendido** (`statistics_`, `mean_`) y lo **aplica** a datos nuevos,
   sin recalcular.
4. **15 columnas → 34** (9 numéricas + 25 de texto), con prefijos `num__` y `cat__`.
5. **Imputar antes de codificar elimina la categoría «sin dato»**: 27 → 25 columnas. Es una
   decisión de diseño, y hay que documentarla.
6. **La prueba de que no hay fuga:** cada vuelta de la validación cruzada aprende **su propia**
   mediana (69,0 / 73,0 / 75,0 / 72,5 / 74,5).
7. **La fuga puede ser invisible:** preprocesar fuera del `Pipeline` da 0,75819 frente a 0,75815,
   **0,00004 de diferencia**. Hay que evitar la fuga **por diseño**, no por olfato.
8. **`ColumnTransformer` usa `.named_transformers_`**, no `.named_steps` (eso es de `Pipeline`).
9. **`get_params()`** da las perillas con ruta `paso__parametro` (`clf__C`), que es el formato de
   `GridSearchCV`.
10. **⚠️ El `Pipeline` guarda referencias, no copias:** reajustar un paso compartido con todos los
    datos **cambia el modelo entrenado sin tocarlo** (0,4041 → 0,3985). Usar **`clone()`**.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 04 de 09*
