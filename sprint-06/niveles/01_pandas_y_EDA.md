# Tema 01 · pandas y análisis exploratorio de datos (EDA)
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable de este tema:** `cuaderno_3niveles.ipynb`, apartado «Tema 01».
> Todos los números de este documento salen de ese cuaderno, ejecutado sobre
> `reservas_sucio.csv` (1545 filas × 18 columnas).

---

## 1 · Explicación teórica

**Qué es.** El **EDA** (*Exploratory Data Analysis*, análisis exploratorio de datos) es la fase
en la que **miramos los datos antes de tocarlos**. No arreglamos nada todavía: describimos.

**Para qué sirve.** Por tres razones muy concretas:

1. **Para saber qué tenemos** antes de decidir nada (¿cuántas filas? ¿qué significa cada columna?).
2. **Para descubrir defectos** que luego habrá que limpiar. En este fichero, el EDA es lo que
   destapa que el precio está guardado como texto o que hay espacios invisibles en `canal`.
3. **Para no hacer el ridículo**: si no sabemos que un precio vale `9999`, una media nos hará
   decir que el hotel cobra 130 €/noche cuando la mediana es 93 €.

**Cómo funciona.** Siempre con las **mismas cinco preguntas**, en este orden:

| # | Pregunta | Herramientas |
|---|---|---|
| 1 | ¿Qué forma tiene? | `shape`, `head()` |
| 2 | ¿Qué tipo tiene cada columna? | `dtypes`, `info()` |
| 3 | ¿Qué falta? | `isna().sum()` |
| 4 | ¿Qué valores raros hay? | `describe()`, `value_counts()`, `nunique()` |
| 5 | ¿Cómo se relacionan las columnas? | `groupby()`, `crosstab()`, `corr()`, gráficos |

**El error conceptual más común:** creer que el EDA es «hacer gráficos bonitos». No lo es. El
EDA es **una lista de comprobaciones** que se recorre siempre igual; los gráficos son solo una
de las herramientas.

---

## 2 · 🟢 NIVEL BÁSICO — entenderlo desde cero

### 2.1 · Qué es un DataFrame

**Qué es:** una tabla. Filas = casos (aquí, reservas). Columnas = variables (aquí, 18).
**Cómo funciona:** pandas lo llama `DataFrame`; cada columna es una `Series` (una sola columna
con su índice).

Empezamos con una tabla diminuta **inventada**, para ver la mecánica sin ruido:

```python
import pandas as pd

mini = pd.DataFrame({
    "id":     [1, 2, 3],
    "noches": [2, 3, 5],
    "tipo":   ["estandar", "suite", "estandar"],
})

print(mini)
print("shape:", mini.shape)
print(mini.dtypes)
```

**Resultado real:**

```text
   id  noches      tipo
0   1       2  estandar
1   2       3     suite
2   3       5  estandar
shape: (3, 3)
id         int64
noches     int64
tipo      object
dtype: object
```

**Cómo se interpreta:** `shape` devuelve una tupla `(filas, columnas)` → **3 filas y 3
columnas**. `dtypes` dice el **tipo**: `int64` es número entero, `object` es texto.

> **Ojo al detalle:** el índice (`0, 1, 2`) **no** es una columna de datos; es la etiqueta de
> cada fila. Cuando se limpia un fichero y se quitan filas, el índice se queda con huecos; por
> eso después se usa `reset_index(drop=True)`.

### 2.2 · Las tres operaciones que más se usan

```python
print(mini["noches"])                 # elegir una columna
print(mini["noches"].sum())           # suma: 10
print(mini["noches"].mean())          # media: 3.33...
print(mini["tipo"].value_counts())    # cuántas veces cada valor
print(mini[mini["noches"] > 2])       # filtrar filas
```

**Resultado real:**

```text
suma: 10
media: 3.3333333333333335
cuantas veces cada tipo:
tipo
estandar    2
suite       1
```

**Cómo se interpreta:** filtrar con `mini["noches"] > 2` crea primero una columna de
`True`/`False` y luego se queda con las filas donde pone `True`. Ese patrón
`tabla[condición]` es el 80 % del trabajo con pandas.

### 2.3 · Ahora con los datos reales

```python
crudo = pd.read_csv("datos/reservas_sucio.csv")
print(crudo.shape)          # (1545, 18)
print(crudo.head())
```

**Resultado real (primeras filas):**

| id_reserva | fecha_reserva | fecha_llegada | antelacion_dias | noches | adultos | … | precio_noche | cancelada |
|---|---|---|---|---|---|---|---|---|
| 4088 | 2025-11-09 | 2026-08-27 | 291 | 4 | 4.0 | … | 84.36 | 1 |
| 935 | 19/11/2024 | 2025-04-04 | 136 | 4 | 2.0 | … | 74.14 | 0 |
| 4058 | 22/01/2025 | 2025-08-12 | 202 | 6 | 4.0 | … | NaN | 0 |
| 4005 | 2025-08-07 | 2025-09-07 | 31 | 6 | 4.0 | … | 93.82 | 0 |
| 3543 | 2024-03-03 | 2024-03-09 | 6 | 4 | 2.0 | … | NaN | 0 |

**Tres cosas saltan a la vista en cinco filas**, y las tres son defectos:

1. `fecha_reserva` aparece como `2025-11-09` en una fila y como `19/11/2024` en otra →
   **dos formatos de fecha mezclados**.
2. `precio_noche` tiene `NaN` (huecos) y está en formato de texto.
3. `adultos` vale `4.0` con decimal, cuando son personas (debería ser entero).

### 2.4 · Las tres primeras preguntas del EDA

```python
print("filas:", crudo.shape[0], "· columnas:", crudo.shape[1])
print(crudo.dtypes)
nulos = crudo.isna().sum()
print(nulos[nulos > 0])
```

**Resultado real:**

```text
filas: 1545 · columnas: 18

fecha_reserva    object
fecha_llegada    object
precio_noche     object     <- ¡un precio guardado como texto!
adultos          float64    <- personas con decimal
...

adultos          46
regimen          61
pais_origen     115
precio_noche     84
```

**Cómo se interpreta:** en **una sola pantalla** ya sabemos que el fichero tiene tres problemas
graves de tipos y cuatro columnas con huecos. Eso es el EDA: **información accionable en 4 líneas
de código**.

### 2.5 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Confundir `shape` con el número de valores | `shape` es `(filas, columnas)` | `crudo.shape[0]` son filas; `crudo.shape[1]`, columnas |
| Creer que el índice es un dato | Se cuela como columna al guardar | `reset_index(drop=True)` después de filtrar |
| Hacer `.max()` sobre texto | `TypeError: '>=' not supported between instances of 'str' and 'float'` | Convertir antes con `pd.to_numeric(..., errors="coerce")` |
| Mirar solo la media | La media la mueven los valores extremos | Mirar también mediana y `describe()` |

---

## 3 · 🟡 NIVEL MEDIO — aplicarlo a los datos reales

### 3.1 · `info()`: todo en una llamada

```python
crudo.info()
```

**Resultado real (resumido):**

```text
 #   Column                 Non-Null Count  Dtype
 0   id_reserva             1545 non-null   int64
 1   fecha_reserva          1545 non-null   object
 5   adultos                1499 non-null   float64   <- 46 huecos
 8   regimen                1484 non-null   object    <- 61 huecos
13   precio_noche             1461 non-null  object    <- 84 huecos y es TEXTO
```

**Cómo se interpreta:** `Non-Null Count` es cuántos valores **no** están vacíos. Si una columna
dice `1461 non-null` sobre 1545 filas, le faltan 84 valores. Y `Dtype` nos dice si el tipo es el
adecuado. Coste: una línea. Beneficio: el diagnóstico completo.

### 3.2 · `describe()`: los números de un vistazo

```python
crudo.describe().round(1)
```

**Resultado real (columnas numéricas):**

| | antelacion_dias | noches | adultos | ninos |
|---|---|---|---|---|
| count | 1545.0 | 1545.0 | 1499.0 | 1545.0 |
| mean | 88.8 | 5.5 | 2.2 | 0.5 |
| min | **−3.0** | **−2.0** | 1.0 | 0.0 |
| 50 % (mediana) | 76.0 | 5.0 | 2.0 | 0.0 |
| max | 400.0 | 15.0 | 4.0 | 3.0 |

**Cómo se interpreta:** el `min` de `noches` es **−2** y el de `antelacion_dias` es **−3**.
Ninguno de los dos puede ser negativo → **valores imposibles detectados sin escribir un solo
`if`**. Y `count` de `adultos` (1499) confirma los 46 huecos.

### 3.3 · El resumen de calidad

```python
def resumen_calidad(tabla):
    """Una fila por columna: tipo, nulos, % de nulos y cuántos valores distintos."""
    return pd.DataFrame({
        "tipo": tabla.dtypes.astype(str),
        "nulos": tabla.isna().sum(),
        "pct_nulos": (tabla.isna().mean() * 100).round(2),
        "distintos": tabla.nunique(),
    })
```

**Resultado real (extracto):**

| columna | tipo | nulos | pct_nulos | distintos |
|---|---|---|---|---|
| `id_reserva` | int64 | 0 | 0.00 | **1500** |
| `precio_noche` | object | **84** | 5.44 | 1342 |
| `canal` | object | 0 | 0.00 | **9** |
| `pais_origen` | object | **115** | 7.44 | **12** |
| `cancelada` | int64 | 0 | 0.00 | 2 |

**Cómo se interpreta:** esta tabla es el corazón del inventario de defectos:

- `id_reserva` tiene **1500 valores distintos en 1545 filas** → hay **45 identificadores
  repetidos** → sospecha de duplicados.
- `pct_nulos` de `pais_origen` es **7,44 %**: un hueco alto, hay que decidir qué hacer.
- `canal` con **9** valores y `pais_origen` con **12** → categorías inconsistentes.

### 3.4 · Agrupar: `groupby`

```python
por_canal = crudo.groupby("canal")["cancelada"].agg(["mean", "count"]).round(3)
```

**Resultado real:**

| canal | mean | count |
|---|---|---|
| web_intermediaria | 0.469 | 718 |
| directo | 0.476 | 311 |
| agencia | 0.452 | 297 |
| empresa | 0.437 | 84 |
| WEB_INTERMEDIARIA | 0.500 | 34 |
| Web Intermediaria | 0.424 | 33 |
| web intermediaria | 0.464 | 28 |
| Directo | 0.500 | 24 |
| directo | 0.563 | 16 |

**Cómo se interpreta (dos niveles de lectura):**

- **Lectura 1 (la estadística):** `mean` sobre una columna de 0 y 1 **es la proporción de
  unos**. `directo` cancela el 47,6 % de las 311 reservas; `empresa`, el 43,7 % de 84.
- **Lectura 2 (la de calidad):** **`directo` aparece dos veces**, con 311 y con 16 reservas, y
  `web_intermediaria` aparece tres veces (`web_intermediaria`, `WEB_INTERMEDIARIA`,
  `Web Intermediaria`, más `web intermediaria`). **El EDA acaba de encontrar un defecto.**

### 3.5 · El gráfico adecuado para cada tipo de dato

**Qué es:** cada tipo de variable tiene un gráfico natural; usar otro es como martillar con un
destornillador.

| Tipo de dato que quieres enseñar | Gráfico | Función |
|---|---|---|
| Una numérica, su reparto | **Histograma** | `sns.histplot` |
| Una numérica comparada entre grupos | **Diagrama de caja** | `sns.boxplot` |
| Una categórica, cuántos hay de cada uno | **Barras** | `sns.countplot` |
| Dos categóricas juntas | **Barras apiladas** | `pd.crosstab(...).plot(kind="barh", stacked=True)` |
| Dos numéricas, si van juntas | **Dispersión** | `sns.scatterplot` |
| Muchas numéricas a la vez | **Mapa de calor** de correlación | `sns.heatmap` |

```python
fig, ejes = plt.subplots(2, 2, figsize=(12, 7))
sns.histplot(data=crudo, x="antelacion_dias", bins=30, ax=ejes[0, 0], color="#8ecae6")
sns.boxplot(data=crudo, x="tipo_habitacion", y="antelacion_dias", ax=ejes[0, 1], color="#8ecae6")
sns.countplot(data=crudo, y="tipo_habitacion", ax=ejes[1, 0], color="#8ecae6")
pd.crosstab(crudo["tipo_habitacion"], crudo["cancelada"], normalize="index") \
  .plot(kind="barh", stacked=True, ax=ejes[1, 1], color=["#8ecae6", "#e76f51"])
plt.tight_layout(); plt.show()
```

**Qué se ve:** `plt.subplots(2, 2, ...)` prepara una rejilla de 2×2 y `ax=ejes[fila, columna]`
dice en qué hueco se dibuja cada gráfico. `tight_layout()` evita que los títulos se solapen.

**Resultado real del gráfico (d) — proporción de cancelación por tipo:**

| tipo_habitacion | no cancela | cancela |
|---|---|---|
| estandar | 0.497 | 0.503 |
| superior | 0.531 | 0.469 |
| familiar | 0.548 | 0.452 |
| suite | 0.653 | 0.347 |

**Cómo se interpreta:** la `suite` cancela bastante menos (34,7 %) que la estándar (50,3 %). Es
la señal más clara del fichero entre las categóricas… y tiene sentido de negocio: quien paga una
suite cancela menos. **Pero no basta:** hay que comprobar cuántas suites hay (150) antes de
fiarse.

---

## 4 · 🔴 NIVEL AVANZADO — optimizar y analizar críticamente

### 4.1 · Memoria: lo que casi nunca se mira y siempre importa

```python
memoria = crudo.memory_usage(deep=True)
print(memoria.sort_values(ascending=False).head(6) / 1024)
```

**Resultado real:** el fichero ocupa **889,3 KB**, y las columnas que más pesan son de **texto**:
`canal` 92,5 KB, `tarifa` 90,2 KB, `regimen` 89,5 KB, `fecha_reserva` 89,0 KB.

**Por qué:** `deep=True` cuenta el tamaño **real** de los textos. En una columna de texto, pandas
guarda la misma palabra («web_intermediaria») **718 veces**.

### 4.2 · Optimizar: de `object` a `category`

```python
optimizado = crudo.copy()
for columna in optimizado.select_dtypes("object").columns:
    optimizado[columna] = optimizado[columna].astype("category")
```

**Resultado real:**

```text
antes:     889.3 KB
después:   348.1 KB
ahorro:    60.9 %
```

**Cómo se interpreta:** con `category`, pandas guarda **cada palabra una sola vez** y en su lugar
pone un número. **Ahorro del 61 %** sin perder ni un dato. En ficheros de millones de filas, esto
es la diferencia entre que el portátil aguante o no.

> **Trampa importante:** aquí se ha convertido *todo* el texto, y `precio_noche` es texto. Ese es
> un uso **incorrecto** de `category` para un número disfrazado. **Regla:** `category` se aplica
> a categorías de verdad; un número guardado como texto se convierte con
> `pd.to_numeric(..., errors="coerce")`, nunca con `category`.

### 4.3 · `crosstab`: dos categóricas a la vez, en proporción

```python
pd.crosstab(crudo["canal"], crudo["tarifa"], normalize="index").round(2)
```

**Resultado real (extracto):**

| canal | flexible | no_reembolsable |
|---|---|---|
| Directo | 0.62 | 0.38 |
| WEB_INTERMEDIARIA | 0.68 | 0.32 |
| Web Intermediaria | 0.52 | 0.48 |
| agencia | 0.62 | 0.38 |
| directo | 0.62 | 0.38 |
| directo | 0.56 | 0.44 |
| empresa | 0.54 | 0.46 |
| web intermediaria | 0.39 | 0.61 |
| web_intermediaria | 0.60 | 0.40 |

**Cómo se interpreta:** `normalize="index"` hace que **cada fila sume 1**. Se lee: «el 62 % de las
reservas por `Directo` son de tarifa flexible». Y se ve el mismo defecto otra vez: **`directo`
duplicado con dos proporciones distintas** (0,62 y 0,56) porque son dos etiquetas distintas.

### 4.4 · 🕵️ El defecto invisible: espacios al final

Este es el hallazgo más importante del tema. `nunique()` dice **9** valores, pero a la vista solo
hay **8**. La razón:

```python
for valor in sorted(crudo["canal"].unique()):
    print(f"  {valor!r:25s} -> {len(valor)} caracteres")
```

**Resultado real:**

```text
  'Directo'                 -> 7 caracteres
  'WEB_INTERMEDIARIA'       -> 17 caracteres
  'Web Intermediaria'       -> 17 caracteres
  'agencia'                 -> 7 caracteres
  'directo'                 -> 7 caracteres
  'directo '                -> 8 caracteres     <- ¡espacio al final!
  'empresa'                 -> 7 caracteres
  'web intermediaria '      -> 18 caracteres    <- ¡espacio al final!
  'web_intermediaria'       -> 17 caracteres
```

**Cómo se interpreta:** `'directo'` y `'directo '` son **dos categorías distintas** para el
ordenador. El espacio no se ve, pero cuenta. Por eso `.str.strip()` no es un adorno: es
obligatorio.

Y hay un segundo nivel, más sutil:

```python
print(crudo["canal"].nunique())                                            # 9
print(crudo["canal"].str.strip().str.lower().nunique())                    # 5
print(crudo["canal"].str.strip().str.lower().str.replace(" ", "_").nunique())  # 4
```

**Resultado real: 9 → 5 → 4.**

**Interpretación, paso a paso:**

1. **9** valores distintos en el fichero original.
2. `.str.strip().str.lower()` → **5**: quita espacios y unifica mayúsculas, pero queda
   `'web intermediaria'` (con espacio) frente a `'web_intermediaria'` (con guion bajo).
3. `.str.replace(" ", "_")` → **4**: ahora sí son las cuatro categorías reales
   (`agencia`, `directo`, `empresa`, `web_intermediaria`).

> **Lección de nivel avanzado:** una limpieza «a medias» **parece** que funciona (9 → 5) y sin
> embargo sigue dejando el defecto. Hay que **comprobar el número final** que se espera, no
> quedarse tranquilo con la primera mejora.

### 4.5 · El mismo país con tres nombres… y tres tasas distintas

```python
tabla_pais = crudo.groupby("pais_origen")["cancelada"].agg(["mean", "count"]).round(3)
```

**Resultado real:**

| pais_origen | mean | count |
|---|---|---|
| España | **0.615** | 26 |
| IT | 0.603 | 78 |
| Reino Unido | 0.500 | 22 |
| DE | 0.493 | 223 |
| UK | 0.484 | 316 |
| uk | 0.478 | 23 |
| FR | 0.474 | 57 |
| Nordicos | 0.466 | 88 |
| ES | 0.444 | 351 |
| es | 0.435 | 23 |
| otros | 0.434 | 145 |
| NL | 0.372 | 78 |

**Cómo se interpreta:** «España» aparece como el país que **más** cancela (61,5 %)… pero son solo
**26 reservas** y es la variante escrita a mano de `ES`, que tiene **351 reservas y cancela el
44,4 %**. Al unificar:

```python
mapa = {"es": "ES", "españa": "ES", "uk": "UK", "reino unido": "UK"}
```

**Resultado real:** `ES 0.455` sobre **400 reservas** · `UK 0.485` sobre **361**.

**Interpretación (la conclusión que hay que llevarse):** la «diferencia» de 17 puntos entre
España y ES **no existía**: era un grupo pequeño mal etiquetado. Si hubiéramos hecho el informe
sin limpiar, habríamos escrito una conclusión falsa sobre un país entero. Aquí se ve por qué el
EDA y la limpieza no se pueden separar.

### 4.6 · Correlación: qué mide y qué no

```python
numericas = crudo.select_dtypes("number").drop(columns=["id_reserva"])
print(numericas.corr(numeric_only=True)["cancelada"].sort_values(ascending=False))
```

**Resultado real (Pearson):**

| variable | r con `cancelada` |
|---|---|
| `antelacion_dias` | **0.307** |
| `cancelaciones_previas` | 0.023 |
| `noches` | 0.004 |
| `adultos` | 0.001 |
| `cliente_repetidor` | −0.015 |
| `ninos` | −0.038 |
| `peticiones_especiales` | −0.058 |

**La fórmula (Explicación previa a aplicarla).** El coeficiente de Pearson entre $x$ e $y$ con
$n$ observaciones es:

$$r=\frac{\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})}
{\sqrt{\sum_{i=1}^{n}(x_i-\bar{x})^{2}}\;\sqrt{\sum_{i=1}^{n}(y_i-\bar{y})^{2}}}$$

- El **numerador** suma, para cada fila, el producto de «cuánto se desvía $x$ de su media» por
  «cuánto se desvía $y$ de la suya».
- El **denominador** normaliza, para que el resultado quede **entre −1 y +1** y no dependa de las
  unidades (días, euros, personas).
- $r>0$: cuando una sube, la otra tiende a subir. $r<0$: al contrario. $r\approx 0$: sin relación
  **lineal**.

**Comparación Pearson frente a Spearman** (Spearman correlaciona los **rangos**, así que detecta
relaciones monótonas aunque no sean rectas):

| variable | Pearson | Spearman | diferencia |
|---|---|---|---|
| `antelacion_dias` | 0.307 | 0.304 | −0.003 |
| `cancelaciones_previas` | 0.023 | 0.028 | +0.005 |
| `peticiones_especiales` | −0.058 | −0.070 | −0.012 |

**Cómo se interpreta:**

- Las dos correlaciones son **casi idénticas** (diferencias ≤ 0,012) → la relación es
  aproximadamente **lineal**, no hace falta transformar nada.
- **Todas las correlaciones son bajas.** `antelacion_dias` es la única con señal apreciable
  (0,307): **cuanto antes se reserva, más se cancela**. Las demás están prácticamente en cero.
- **Y esto NO significa que el modelo no sirva.** Significa que la señal está **repartida** entre
  muchas variables y hay que combinarlas. Confirmación: con las 15 columnas juntas, el modelo del
  reto consigue un **AUC de 0,758** frente al 0,500 del azar. Una correlación de 0,30 no lo
  habría predicho.

### 4.7 · Los tres errores de interpretación de la correlación

| Tentación | Por qué es falsa |
|---|---|
| «$r$ alto ⇒ una variable causa la otra» | Correlación ≠ causalidad. Los helados y los ahogamientos correlacionan; la causa es el verano |
| «$r$ bajo ⇒ no hay relación» | Pearson solo mide lo **lineal**; una relación en U da $r\approx0$ |
| «$r$ alto ⇒ puedo predecir» | Si $r$ se calculó con **todos** los datos (incluido el *test*), hay **fuga de datos** |

### 4.8 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Convertir un número disfrazado a `category` | Se rompe la aritmética y el escalado | `to_numeric` para números, `category` para categorías |
| Optimizar la memoria **antes** de limpiar | Se convierten a `category` columnas que hay que reparar | Primero limpiar, después optimizar |
| Fiarse de `nunique()` sin mirar los valores | Espacios invisibles pasan desapercibidos | Imprimir con `repr()` y comprobar `len()` |
| Sacar conclusiones de grupos pequeños | 26 reservas → tasa del 61,5 % que no significa nada | Mirar siempre `count`, y desconfiar de menos de ~30 |
| Confundir «9 → 5» con «ya está limpio» | Queda `web intermediaria` frente a `web_intermediaria` | Comprobar el **número final esperado** (4) |

---

## 5 · Ejemplos prácticos (resumen de lo ejecutado)

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| Tabla `mini` de 3 filas | La mecánica de pandas sin ruido | `(3, 3)`, `int64` + `object` |
| `crudo.head()` | Los defectos se ven en 5 filas | fechas en 2 formatos, precio `NaN` y en texto |
| `resumen_calidad(crudo)` | Diagnóstico completo en una tabla | `precio_noche` `object` con 84 nulos; `canal` 9 valores |
| `groupby("canal")` | Tasa de cancelación por canal | `directo` 0,476 (311) y `directo ` 0,563 (16) |
| `repr()` de `unique()` | Espacios invisibles | `'directo '` tiene **8** caracteres |
| `strip().lower()` | Limpieza parcial | 9 → **5** valores (¡no 4!) |
| `astype("category")` | Optimización de memoria | 889,3 KB → 348,1 KB (**−61 %**) |
| `groupby("pais_origen")` | Categorías inconsistentes | `España` 0,615 (26) frente a `ES` 0,444 (351) |
| `corr()` | Señal débil pero real | `antelacion_dias` 0,307; las demás ≈ 0 |

---

## 6 · Ejercicios para practicar

**Ejercicio 1 (básico).** ¿Cuántas reservas tienen `ninos` mayor que 0? ¿Qué porcentaje del total
son?

**Ejercicio 2 (básico).** Intenta calcular `crudo["precio_noche"].max()`. ¿Qué pasa y por qué?
¿Cuál es el máximo real una vez convertida a número?

**Ejercicio 3 (medio).** Calcula la tasa de cancelación media por `tipo_habitacion` y ordénala de
mayor a menor. ¿Qué tipo cancela más? ¿Cuántas reservas hay detrás de cada tipo?

**Ejercicio 4 (medio).** Haz una tabla con la media de `antelacion_dias` y de `noches` por
`regimen`, incluyendo cuántas reservas hay en cada grupo. ¿Hay algún grupo con menos de 100
reservas?

**Ejercicio 5 (avanzado).** Calcula la correlación de Spearman además de la de Pearson para
`cancelada`. ¿Cambian mucho? ¿Qué te dice eso sobre la forma de la relación?

**Ejercicio 6 (avanzado).** Agrupa por `pais_origen` y calcula la tasa de cancelación y el número
de reservas. ¿Te fiarías de la tasa de un país con 20 reservas? Justifícalo con números.

---

## 7 · Soluciones explicadas

### Solución 1

```python
con_ninos = (crudo["ninos"] > 0).sum()
print("reservas con niños:", con_ninos, "de", len(crudo),
      "->", round(con_ninos / len(crudo) * 100, 1), "%")
```

**Resultado real:** `reservas con niños: 436 de 1545 -> 28.2 %`

**Explicación:** `crudo["ninos"] > 0` crea una columna de `True`/`False`. En Python `True` vale 1,
así que **`.sum()` cuenta los `True`**. Es el truco más útil de pandas para contar condiciones, y
no hace falta ningún bucle.

### Solución 2

```python
print("tipo de la columna:", crudo["precio_noche"].dtype)      # object

try:
    print(crudo["precio_noche"].max())
except TypeError as error:
    print("¡Error!", error)

precio = pd.to_numeric(crudo["precio_noche"].astype(str).str.replace(",", "."), errors="coerce")
print("máximo real:", precio.max(), "· mínimo real:", precio.min(), "· media:", round(precio.mean(), 2))
```

**Resultado real:**

```text
tipo de la columna: object
¡Error! '>=' not supported between instances of 'str' and 'float'
máximo real: 9999.0 · mínimo real: -50.0 · media: 129.6
```

**Explicación:** la columna es **texto** (`object`) y además contiene huecos (que son `float`).
pandas no puede comparar un texto con un número (`'>=' not supported`), y por eso el `.max()`
revienta. **Es el mejor error posible**: avisa fuerte.

> **El caso peligroso es el contrario:** si no hubiera huecos, `.max()` **no** daría error y
> devolvería el máximo **alfabético** (`'9999'` sale antes que `'84.36'` porque se compara
> carácter a carácter). Un resultado que **parece** correcto y es falso es mucho peor que un
> error. **Moraleja: mira el `dtype` antes de creerte un número.**

### Solución 3

```python
sol3 = crudo.groupby("tipo_habitacion")["cancelada"].agg(["mean", "count"]).round(3)
print(sol3.sort_values("mean", ascending=False))
```

**Resultado real:**

| tipo_habitacion | mean | count |
|---|---|---|
| estandar | 0.503 | 764 |
| superior | 0.469 | 414 |
| familiar | 0.452 | 217 |
| suite | 0.347 | 150 |

**Explicación:** cancela más el **estándar (50,3 %)**, con 764 reservas detrás — un grupo grande y
por tanto una estimación fiable. La **suite** es la que menos (34,7 %) y también tiene un tamaño
razonable (150). La diferencia estándar−suite es de **15,6 puntos** con grupos grandes: es una
señal real, no casualidad.

### Solución 4

```python
sol4 = crudo.groupby("regimen").agg(
    media_antelacion=("antelacion_dias", "mean"),
    media_noches=("noches", "mean"),
    reservas=("id_reserva", "count"),
).round(1)
```

**Resultado real:**

| regimen | media_antelacion | media_noches | reservas |
|---|---|---|---|
| desayuno | 88.9 | 5.6 | 602 |
| todo_incluido | 88.5 | 5.4 | 349 |
| media_pension | 93.0 | 5.4 | 315 |
| solo_alojamiento | 85.0 | 5.5 | 218 |

Grupos con menos de 100 reservas: **0**.

**Explicación:** el `regimen` apenas discrimina: la antelación media va de 85,0 a 93,0 días y las
noches de 5,4 a 5,6. **No es una variable prometedora**, y eso también es un resultado útil
(ahorra trabajo). Detalle técnico: `groupby` **descarta** los grupos con `NaN`, así que las 61
reservas sin régimen no aparecen en la tabla; si se quieren contar, hay que usar
`dropna=False`.

### Solución 5

```python
pearson  = numericas.corr(numeric_only=True)["cancelada"]
spearman = numericas.corr(method="spearman", numeric_only=True)["cancelada"]
```

**Resultado real:**

| variable | pearson | spearman | diferencia |
|---|---|---|---|
| antelacion_dias | 0.307 | 0.304 | −0.003 |
| cancelaciones_previas | 0.023 | 0.028 | +0.005 |
| noches | 0.004 | 0.008 | +0.004 |
| adultos | 0.001 | 0.010 | +0.009 |
| cliente_repetidor | −0.015 | −0.015 | 0.000 |
| ninos | −0.038 | −0.032 | +0.006 |
| peticiones_especiales | −0.058 | −0.070 | −0.012 |

**Explicación:** las diferencias son **menores que 0,012 en todos los casos**, así que las dos
medidas coinciden: la relación es **aproximadamente lineal**. Si Spearman hubiera sido mucho
mayor que Pearson (por ejemplo 0,45 frente a 0,10), sabríamos que hay relación **monótona pero no
recta** y que conviene transformar la variable.

### Solución 6

```python
sol6 = crudo.groupby("pais_origen")["cancelada"].agg(["mean", "count"]).round(3)
pocas = sol6[sol6["count"] < 30]
```

**Resultado real:** 4 países con menos de 30 reservas (`España` 26, `uk` 23, `es` 23,
`Reino Unido` 22).

**Explicación:** **no, no me fiaría.** Con 22 reservas, cada cancelación mueve la tasa 4,5 puntos.
Con 20 reservas, la diferencia entre «cancela el 0 %» y «cancela el 100 %» son **dos
cancelaciones**. Además, esos cuatro «países» pequeños son en realidad **dos países** (`ES` y
`UK`) escritos de otra forma: era un artefacto del etiquetado, no un hallazgo. **Regla práctica:
por debajo de ~30 casos, una tasa es una anécdota, no una medida.**

---

## 8 · Resumen de los conceptos fundamentales

1. **El EDA son cinco preguntas fijas**, no gráficos bonitos: forma, tipos, huecos, valores raros,
   relaciones.
2. **`shape`, `head`, `dtypes`, `info`** → «¿qué tengo?». **`isna().sum()`** → «¿qué falta?».
   **`describe()`, `value_counts()`, `nunique()`** → «¿qué es raro?».
3. **`groupby(...).agg(["mean", "count"])`** responde «¿cómo se comporta cada grupo?», y **siempre
   hay que mirar `count`**, porque una media sin tamaño de muestra no es una medida.
4. **`mean` de una columna de 0 y 1 es la proporción de unos**: así se lee la tasa de cancelación.
5. **Gráfico correcto según el tipo de dato**: histograma, caja, barras, apiladas, dispersión,
   mapa de calor.
6. **La correlación de Pearson mide solo lo lineal, va de −1 a +1, y no implica causalidad.**
   Aquí todas son bajas (máximo 0,307) y el modelo **aun así** llega a AUC 0,758: la señal está
   repartida, no ausente.
7. **Un número guardado como texto da error o, peor, un resultado falso que parece correcto.**
   Mira el `dtype` antes de creerte un número.
8. **Los defectos invisibles existen**: `'directo'` y `'directo '` son distintos. Se ven con
   `repr()` y `len()`.
9. **Una limpieza a medias engaña**: `canal` pasa de 9 a 5 valores y **sigue mal**; solo al
   unificar el espacio con el guion bajo llega a las **4** categorías reales.
10. **`astype("category")` ahorra un 61 % de memoria** en este fichero… pero **solo** en
    verdaderas categóricas, y **después** de limpiar.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 01 de 09*
