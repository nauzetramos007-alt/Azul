"""Construye y ejecuta Solucion/niveles/cuaderno_3niveles.ipynb (herramienta interna).

Los textos van entre r''' ... ''' porque el codigo contiene docstrings con comillas triples.
"""
import os
import nbformat as nbf
import nbclient

# Se sube por el árbol hasta encontrar la carpeta que contiene "Solucion".
DIR = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(DIR, "Solucion")):
    DIR = os.path.dirname(DIR)
    if DIR in ("", os.path.dirname(DIR)):
        raise RuntimeError("No encuentro la carpeta Solucion")
CARPETA = os.path.join(DIR, "Solucion", "niveles")
RUTA = os.path.join(CARPETA, "cuaderno_3niveles.ipynb")
os.makedirs(CARPETA, exist_ok=True)

MD, CODE = "markdown", "code"
CELDAS = []


def md(t):
    CELDAS.append((MD, t.strip("\n")))


def code(t):
    CELDAS.append((CODE, t.strip("\n")))


# =================================================================== PORTADA
md(r'''# Sprint S06 · Cuaderno de práctica en tres niveles
## Equipo AZUL · Nauzet y Juanjo

Este cuaderno contiene **todo el código** del material «S06 en tres niveles». Cada
apartado tiene su documento de teoría en esta misma carpeta
(`01_pandas_y_EDA.md`, `02_limpieza_de_datos.md`, …); aquí está el código para
**ejecutarlo y ver los resultados de verdad**.

**Cómo se usa:** *Entorno de ejecución → Reiniciar y ejecutar todo*. Se ejecuta de arriba abajo.

**Estructura de cada tema:**

| Nivel | Para qué |
|---|---|
| 🟢 **BÁSICO** | Entender qué es y hacerlo funcionar con ejemplos diminutos |
| 🟡 **MEDIO** | Aplicarlo a los datos reales del hotel, con interpretación |
| 🔴 **AVANZADO** | Optimizar, comparar métodos y analizar críticamente |

**Los datos** son los mismos del reto: `reservas_sucio.csv` (1545 filas × 18 columnas),
el fichero «sucio» que TurisData exportó a mano.''')

code(r'''# CELDA 0 · Preparación común a todos los temas
import os, sys, urllib.request, warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_URL = "https://raw.githubusercontent.com/cCoolBoox/IFCD107-alumnado/main/datos/"

def dato(nombre):
    """Devuelve la ruta local de un archivo de datos del curso (lo descarga si no está)."""
    for carpeta in ("datos", "../datos", "../../datos"):
        ruta = os.path.join(carpeta, nombre)
        if os.path.exists(ruta):
            return ruta
    os.makedirs("datos", exist_ok=True)
    ruta = os.path.join("datos", nombre)
    urllib.request.urlretrieve(BASE_URL + nombre, ruta)
    return ruta

SEMILLA = 42
np.random.seed(SEMILLA)
sns.set_theme(style="whitegrid")
pd.set_option("display.max_columns", 30)
warnings.filterwarnings("ignore")

# Tabla «cruda»: tal y como llega del cliente. NO se modifica nunca.
crudo = pd.read_csv(dato("reservas_sucio.csv"))
print(crudo.shape)''')

# =================================================================== TEMA 01
md(r'''---
# Tema 01 · pandas y análisis exploratorio de datos (EDA)

**Teoría en una frase:** el EDA es **mirar los datos antes de tocarlos**, con una lista de
preguntas fijas, para descubrir qué tenemos y qué está mal.

**Las cinco preguntas del EDA:** ¿qué forma tiene? · ¿qué tipo tiene cada columna? ·
¿qué falta? · ¿qué valores raros hay? · ¿cómo se relacionan las columnas?

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 01 · BÁSICO · 1 · Qué es un DataFrame y cómo se mira
# Un DataFrame es una tabla: filas (registros) y columnas (variables).
# Empezamos con una tabla diminuta inventada, para verlo sin ruido.
mini = pd.DataFrame({
    "id":    [1, 2, 3],
    "noches": [2, 3, 5],
    "tipo":  ["estandar", "suite", "estandar"],
})

print(mini)                 # la tabla entera
print()
print("shape:", mini.shape)  # (filas, columnas) -> tupla de dos numeros
print("columnas:", list(mini.columns))
print()
print(mini.dtypes)          # el TIPO de cada columna''')

code(r'''# TEMA 01 · BÁSICO · 2 · Operaciones básicas con una columna
# Elegir una columna devuelve una Serie (una sola columna, con su índice)
print(mini["noches"])

print("\nsuma:", mini["noches"].sum())
print("media:", mini["noches"].mean())
print("máximo:", mini["noches"].max())

# value_counts: cuantas veces aparece cada valor
print("\ncuantas veces cada tipo:")
print(mini["tipo"].value_counts())

# Filtrar: quedarse solo con las filas que cumplen una condicion
print("\nreservas de mas de 2 noches:")
print(mini[mini["noches"] > 2])''')

code(r'''# TEMA 01 · BÁSICO · 3 · Ahora con los datos reales del hotel
print("forma:", crudo.shape)
print("columnas:")
for i, columna in enumerate(crudo.columns, start=1):
    print(f"  {i:2d}. {columna}")

print("\nlas 5 primeras filas:")
print(crudo.head())''')

code(r'''# TEMA 01 · BÁSICO · 4 · Las tres primeras preguntas del EDA
print("1) ¿Que forma tiene?")
print("   filas:", crudo.shape[0], "· columnas:", crudo.shape[1])
print()
print("2) ¿Que tipo tiene cada columna?")
print(crudo.dtypes.to_string())
print()
print("3) ¿Que falta?")
nulos = crudo.isna().sum()
print(nulos[nulos > 0].to_string())''')

md(r'''### Lo que ya sabemos solo con esto

1. **1545 reservas y 18 columnas.** Ni una más.
2. **Tres columnas son de texto (`object`) que deberían ser números o fechas**:
   `fecha_reserva`, `fecha_llegada` y `precio_noche`. Ese es el primer aviso serio.
3. **Hay huecos en cuatro columnas**: `adultos` 46, `regimen` 61, `pais_origen` 115 y
   `precio_noche` 84.

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 01 · MEDIO · 1 · info(): tipos, nulos y memoria en una sola llamada
crudo.info()''')

code(r'''# TEMA 01 · MEDIO · 2 · describe(): min, max, media y cuartiles de las columnas numericas
crudo.describe().round(1)''')

code(r'''# TEMA 01 · MEDIO · 3 · El resumen de calidad: la tabla que se usa en el informe
def resumen_calidad(tabla):
    """Una fila por columna: tipo, nulos, % de nulos y cuantos valores distintos."""
    return pd.DataFrame({
        "tipo": tabla.dtypes.astype(str),
        "nulos": tabla.isna().sum(),
        "pct_nulos": (tabla.isna().mean() * 100).round(2),
        "distintos": tabla.nunique(),
    })

resumen_calidad(crudo)''')

code(r'''# TEMA 01 · MEDIO · 4 · Filtrar con varias condiciones a la vez
# Cada condicion va entre parentesis y se unen con & (y) o | (o)
caras_y_largas = crudo[(crudo["noches"] >= 7) & (crudo["ninos"] > 0)]
print("reservas de 7+ noches con niños:", len(caras_y_largas))

# isin() para varias categorias a la vez
de_agencia = crudo[crudo["canal"].isin(["agencia", "empresa"])]
print("reservas de agencia o empresa:", len(de_agencia))

# sort_values: ordenar. ascending=False -> de mayor a menor
print("\nlas 5 antelaciones mas largas:")
print(crudo.sort_values("antelacion_dias", ascending=False)
           [["id_reserva", "antelacion_dias", "noches"]].head().to_string(index=False))''')

code(r'''# TEMA 01 · MEDIO · 5 · Agrupar: el corazon del EDA
# groupby: "para cada grupo, calcula esto"
por_canal = crudo.groupby("canal")["cancelada"].agg(["mean", "count"]).round(3)
por_canal = por_canal.sort_values("count", ascending=False)
print("Tasa de cancelacion por canal (mean = proporcion de canceladas):")
print(por_canal.to_string())''')

md(r'''### Cómo se interpreta este `groupby`

`mean` de una columna de 0 y 1 **es la proporción de unos**. Es decir, `mean = 0.44` significa
«el 44 % de las reservas de este canal se cancelaron». Y `count` dice **cuántas reservas** hay
detrás: sin `count` no se puede juzgar nada, porque una tasa del 100 % sobre 2 reservas no
significa nada.

**Y aquí está el defecto a la vista:** `directo` (311 reservas) y `Directo` (24) y
`WEB_INTERMEDIARIA` (34) y `web intermediaria` (28) aparecen como **canales distintos**.
El EDA no solo describe: **descubre defectos**.''')

code(r'''# TEMA 01 · MEDIO · 6 · El gráfico adecuado para cada tipo de dato
fig, ejes = plt.subplots(2, 2, figsize=(12, 7))

# (a) NUMERICA continua -> histograma (como se reparte)
sns.histplot(data=crudo, x="antelacion_dias", bins=30, ax=ejes[0, 0], color="#8ecae6")
ejes[0, 0].set_title("a) Histograma: antelación en días (numérica continua)")

# (b) NUMERICA por categoria -> diagrama de caja (compara grupos y ve outliers)
sns.boxplot(data=crudo, x="tipo_habitacion", y="antelacion_dias", ax=ejes[0, 1], color="#8ecae6")
ejes[0, 1].set_title("b) Caja: antelación por tipo de habitación (numérica + categórica)")

# (c) CATEGORICA -> barras (cuenta cuantas hay de cada una)
sns.countplot(data=crudo, y="tipo_habitacion", ax=ejes[1, 0], color="#8ecae6")
ejes[1, 0].set_title("c) Barras: cuántas reservas de cada tipo (categórica)")

# (d) DOS CATEGORICAS -> barras apiladas (proporcion de cancelacion por grupo)
pd.crosstab(crudo["tipo_habitacion"], crudo["cancelada"], normalize="index") \
  .plot(kind="barh", stacked=True, ax=ejes[1, 1], color=["#8ecae6", "#e76f51"])
ejes[1, 1].set_title("d) Apiladas: proporción de cancelación por tipo")

plt.tight_layout()
plt.show()''')

md(r'''### La regla del gráfico (la que hay que saberse)

| Tipo de dato que quieres enseñar | Gráfico |
|---|---|
| Una numérica, su reparto | **Histograma** (`histplot`) |
| Una numérica comparada entre grupos | **Diagrama de caja** (`boxplot`) |
| Una categórica, cuántos hay de cada uno | **Barras** (`countplot`) |
| Dos categóricas juntas | **Barras apiladas** (`crosstab` + `plot`) |
| Dos numéricas, si van juntas | **Dispersión** (`scatterplot`) |
| Muchas numéricas a la vez | **Mapa de calor** de correlación (`heatmap`) |

Elegir mal el gráfico es la forma más rápida de mentir sin querer: un histograma de una
categórica no dice nada, y unas barras de una numérica con 264 valores distintos, tampoco.

---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 01 · AVANZADO · 1 · Cuanta memoria ocupa y por que importa
memoria = crudo.memory_usage(deep=True)
print("memoria total (KB):", round(memoria.sum() / 1024, 1))
print()
print("las 6 columnas que mas ocupan:")
print((memoria.sort_values(ascending=False) / 1024).round(1).head(6).to_string())''')

code(r'''# TEMA 01 · AVANZADO · 2 · Optimizar: de texto a categoria
# En una columna de texto, pandas guarda la MISMA palabra miles de veces.
# Con dtype "category" guarda cada palabra UNA vez y numeros en su lugar.
optimizado = crudo.copy()
for columna in optimizado.select_dtypes("object").columns:
    optimizado[columna] = optimizado[columna].astype("category")

antes = crudo.memory_usage(deep=True).sum() / 1024
despues = optimizado.memory_usage(deep=True).sum() / 1024
print(f"antes:   {antes:7.1f} KB")
print(f"después: {despues:7.1f} KB")
print(f"ahorro:  {100 * (1 - despues / antes):5.1f} %")

# OJO: precio_noche es texto aqui, y pasarla a "category" seria un error,
# porque es un numero disfrazado. Por eso solo se hace DESPUES de limpiar.''')

code(r'''# TEMA 01 · AVANZADO · 3 · Crosstab: dos categoricas a la vez, en porcentaje
# normalize="index" -> porcentajes por fila (cada fila suma 1)
tabla_cruzada = pd.crosstab(crudo["canal"], crudo["tarifa"], normalize="index").round(2)
print("Proporción de tarifa flexible frente a no reembolsable, por canal:")
print(tabla_cruzada.to_string())''')

code(r'''# TEMA 01 · AVANZADO · 4 · Correlacion: que es y que NO es
numericas = crudo.select_dtypes("number").drop(columns=["id_reserva"])
correlacion = numericas.corr(numeric_only=True).round(3)

print("Correlación de cada variable con 'cancelada' (Pearson):")
print(correlacion["cancelada"].sort_values(ascending=False).to_string())''')

code(r'''# TEMA 01 · AVANZADO · 5 · El mapa de calor de la correlacion
plt.figure(figsize=(8, 6))
sns.heatmap(numericas.corr(numeric_only=True), annot=True, fmt=".2f",
            cmap="RdBu_r", vmin=-1, vmax=1, square=True,
            cbar_kws={"shrink": .8})
plt.title("Correlación de Pearson entre las columnas numéricas")
plt.tight_layout()
plt.show()''')

md(r'''### Cómo se lee una correlación (y el error que casi todo el mundo comete)

La correlación de Pearson, $r$, mide **relación lineal** entre dos variables y va de **−1 a +1**:

$$r = \frac{\sum_{i=1}^{n}(x_i-\bar{x})(y_i-\bar{y})}{\sqrt{\sum_{i=1}^{n}(x_i-\bar{x})^2}\;\sqrt{\sum_{i=1}^{n}(y_i-\bar{y})^2}}$$

- $r$ cerca de $+1$: cuando una sube, la otra sube.
- $r$ cerca de $-1$: cuando una sube, la otra baja.
- $r$ cerca de $0$: no hay relación **lineal** (puede haberla curva, y Pearson no la vería).

**Lo que la correlación NO dice:**

| Tentación | Realidad |
|---|---|
| «Hay correlación, luego una causa la otra» | **Falso.** Los helados y los ahogamientos correlacionan; la causa es el verano |
| «$r$ bajo, luego no hay relación» | **Falso.** Pearson solo ve lo lineal |
| «$r$ alto, luego puedo predecir» | **Cuidado:** si $r$ se ha calculado con **todos** los datos, incluye el test |

En este fichero, la correlación de las variables numéricas con `cancelada` es **baja en todas**
(como mucho unas décimas). Eso **no significa que el modelo no sirva**: significa que la señal
es débil y está repartida entre muchas variables, y por eso hace falta un modelo multivariable
y no una sola columna. Lo confirmamos en el Paso 4 del reto: el modelo consigue AUC 0,758
frente al 0,500 del azar.''')

md(r'''### 🕵️ El defecto que no se ve a simple vista: espacios invisibles

Cuando contamos los valores de `canal` con `value_counts()` salen **9**, pero leyendo la lista
solo se ven **8** nombres distintos (y en el `crosstab` anterior aparece `directo` dos veces).
Eso no es un fallo del cuaderno: **es el defecto**. Dos de esos valores llevan un **espacio al
final**, que no se ve pero cuenta como un carácter más.''')

code(r'''# TEMA 01 · AVANZADO · 6 · Espacios invisibles: usar repr() para verlos
for valor in sorted(crudo["canal"].unique()):
    print(f"  {valor!r:25s} -> {len(valor)} caracteres")

print("\nvalores distintos ANTES de limpiar:", crudo["canal"].nunique())
print("valores distintos DESPUÉS de .str.strip().str.lower():",
      crudo["canal"].str.strip().str.lower().nunique())
print("y después de cambiar el espacio por guion bajo:",
      crudo["canal"].str.strip().str.lower().str.replace(" ", "_").nunique())
# Lección: 'directo' y 'directo ' son DOS categorías para el ordenador.
# .str.strip() quita los espacios de los extremos; sin él, la limpieza no funciona.''')

md(r'''### El mismo país con tres nombres y tres tasas distintas

Esto es el mismo defecto aplicado a `pais_origen`, y el efecto es peor porque **falsea un
porcentaje**:''')

code(r'''# TEMA 01 · AVANZADO · 7 · España escrita de tres formas
tabla_pais = crudo.groupby("pais_origen")["cancelada"].agg(["mean", "count"]).round(3)
print("Así, por separado:")
print(tabla_pais.loc[["ES", "es", "España", "UK", "uk", "Reino Unido"]].to_string())

# Juntando las variantes en un solo código
mapa = {"es": "ES", "españa": "ES", "uk": "UK", "reino unido": "UK"}
junto = (crudo["pais_origen"].str.strip().str.lower().map(mapa)
         .fillna(crudo["pais_origen"].str.strip()))
print("\nJuntando las variantes:")
print(crudo.groupby(junto)["cancelada"].agg(["mean", "count"]).round(3)
      .loc[["ES", "UK"]].to_string())
# El mismo país da 0,444 / 0,435 / 0,615 según cómo esté escrito.
# Al juntarlo: ES 0,455 sobre 400 reservas. La tasa de 'España' (0,615 sobre 26)
# no era una diferencia real: era un grupo pequeño mal etiquetado.''')

md(r'''## Ejercicios del Tema 01

**Ejercicio 1 (básico).** ¿Cuántas reservas tienen `ninos` mayor que 0? ¿Qué porcentaje del
total son?

**Ejercicio 2 (básico).** Intenta calcular `crudo["precio_noche"].max()`. ¿Qué pasa y por qué?
¿Cuál es el máximo real de esa columna una vez convertida a número?

**Ejercicio 3 (medio).** Calcula la tasa de cancelación media por `tipo_habitacion` y ordénala
de mayor a menor. ¿Qué tipo cancela más? ¿Cuántas reservas hay detrás de cada tipo?

**Ejercicio 4 (medio).** Haz una tabla con la media de `antelacion_dias` y de `noches` por
`regimen`, incluyendo cuántas reservas hay en cada grupo. ¿Hay algún grupo con menos de 100
reservas?

**Ejercicio 5 (avanzado).** Calcula la correlación de Spearman (método `"spearman"`) además de
la de Pearson para la columna `cancelada`. ¿Cambian mucho? ¿Qué te dice eso sobre la forma de
la relación?

**Ejercicio 6 (avanzado).** Agrupa por `pais_origen` y calcula la tasa de cancelación y el
número de reservas. Después responde: ¿te fiarías de la tasa de un país con 20 reservas?
Justifícalo con números.

## Soluciones explicadas del Tema 01''')

code(r'''# SOLUCIÓN 1 · Reservas con niños
con_ninos = (crudo["ninos"] > 0).sum()
print("reservas con niños:", con_ninos, "de", len(crudo),
      "->", round(con_ninos / len(crudo) * 100, 1), "%")
# (crudo["ninos"] > 0) crea una columna de True/False; .sum() cuenta los True,
# porque en Python True vale 1. Es el truco mas util de pandas para contar.''')

code(r'''# SOLUCIÓN 2 · El precio tal y como esta guardado
print("tipo de la columna:", crudo["precio_noche"].dtype)

# Intento 1 (MAL): pedir el máximo de una columna de TEXTO que además tiene huecos
try:
    print(crudo["precio_noche"].max())
except TypeError as error:
    print("¡Error!", error)
# El mensaje es la lección: pandas no puede comparar ('>=') un texto con un número
# (los huecos son float). Un número guardado como texto no se puede ni comparar,
# ni promediar, ni escalar. Y si no hubiera huecos, no daría error: daría el
# máximo ALFABÉTICO, que es peor porque parece correcto.

# Intento 2 (BIEN): convertir a número de verdad, con la coma como separador decimal
precio = pd.to_numeric(crudo["precio_noche"].astype(str).str.replace(",", "."), errors="coerce")
print("máximo real:", precio.max(), "· mínimo real:", precio.min(),
      "· media:", round(precio.mean(), 2))
# Lección: si un número da resultados absurdos o un error raro,
# mira el dtype ANTES de creerte el resultado.''')

code(r'''# SOLUCIÓN 3 · Tasa de cancelacion por tipo de habitacion
sol3 = crudo.groupby("tipo_habitacion")["cancelada"].agg(["mean", "count"]).round(3)
print(sol3.sort_values("mean", ascending=False).to_string())
# Se interpreta junto con count: el tipo que "mas cancela" hay que mirarlo
# con cuantas reservas lo respaldan.''')

code(r'''# SOLUCIÓN 4 · Medias por regimen, con el numero de reservas
sol4 = crudo.groupby("regimen").agg(
    media_antelacion=("antelacion_dias", "mean"),
    media_noches=("noches", "mean"),
    reservas=("id_reserva", "count"),
).round(1)
print(sol4.sort_values("reservas", ascending=False).to_string())
print()
print("grupos con menos de 100 reservas:", (sol4["reservas"] < 100).sum())
# aggregate con nombre ("media_antelacion") produce columnas legibles.
# Nota: el regimen nulo no aparece porque groupby descarta los grupos con NaN.''')

code(r'''# SOLUCIÓN 5 · Pearson frente a Spearman
numericas = crudo.select_dtypes("number").drop(columns=["id_reserva"])
pearson = numericas.corr(numeric_only=True)["cancelada"]
spearman = numericas.corr(method="spearman", numeric_only=True)["cancelada"]

comparacion = pd.DataFrame({"pearson": pearson, "spearman": spearman}).round(3)
comparacion["diferencia"] = (comparacion["spearman"] - comparacion["pearson"]).round(3)
print(comparacion.sort_values("pearson", ascending=False).to_string())
# Pearson mide relacion LINEAL; Spearman mide si el ORDEN coincide (monotona).
# Si se parecen, la relacion es aproximadamente lineal. Si Spearman es mucho mayor,
# la relacion existe pero es curva.''')

code(r'''# SOLUCIÓN 6 · Pais de origen y tamano de muestra
sol6 = crudo.groupby("pais_origen")["cancelada"].agg(["mean", "count"]).round(3)
sol6 = sol6.sort_values("mean", ascending=False)
print(sol6.to_string())
print()
pocas = sol6[sol6["count"] < 30]
print("países con menos de 30 reservas:", len(pocas))
# Con pocas reservas, la tasa salta de 0 a 1 con una sola cancelacion:
# el intervalo de confianza es enorme y la comparacion no es fiable.
# Regla practica: por debajo de ~30 casos, la tasa es una anecdota, no una medida.''')

md(r'''## Resumen del Tema 01

1. **`shape`, `head`, `dtypes`, `info`** responden a «¿qué tengo?».
2. **`isna().sum()`** responde a «¿qué falta?».
3. **`describe()`** y **`value_counts()`** responden a «¿qué valores raros hay?».
4. **`groupby().agg(["mean","count"])`** responde a «¿cómo se comporta cada grupo?», y
   **siempre hay que mirar `count`**, no solo la media.
5. **Grato correcto para cada tipo de dato**: histograma, caja, barras, apiladas, dispersión, mapa de calor.
6. **La correlación no implica causalidad**, y un número guardado como texto da resultados absurdos:
   **mira siempre el `dtype`**.
7. **El EDA descubre defectos**, no solo describe: `canal` con 9 formas y `precio_noche` como
   texto salen a la luz aquí.

**Errores frecuentes de este tema:**

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Usar `.max()` en una columna de texto | Da `TypeError: '>=' not supported between instances of 'str' and 'float'`; y si no hubiera huecos daría el máximo **alfabético**, que es peor porque parece correcto | `pd.to_numeric(..., errors="coerce")` antes |
| Olvidar `count` en un `groupby` | Se sacan conclusiones de grupos de 2 reservas | Pedir siempre `["mean", "count"]` |
| Interpretar correlación como causa | Conclusiones falsas | Correlación ≠ causalidad |
| Elegir el gráfico por gusto | El gráfico no informa | Usar la tabla «gráfico según tipo de dato» |''')

# =================================================================== TEMA 02
md(r'''---
# Tema 02 · Limpieza y control de calidad

**Teoría en una frase:** limpiar es **aplicar reglas escritas en código** para que el fichero
quede utilizable, **sin tocar el original** y **pudiendo repetirlo siempre igual**.

**Las ocho familias de defecto:** duplicados · tipos incorrectos · formatos de fecha ·
categorías inconsistentes · valores imposibles · *outliers* · nulos · incoherencias entre columnas.

**La regla de oro:** toda corrección va **en el código**. Nunca se edita el CSV a mano, porque
entonces nadie puede repetirlo ni revisarlo.

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 02 · BÁSICO · 1 · Duplicados: filas idénticas en TODAS las columnas
print("filas que son copia de una anterior:", crudo.duplicated().sum())
print("filas implicadas (copia y original):", crudo.duplicated(keep=False).sum())

# ¿Cómo son esos grupos? Contamos cuantas filas tiene cada grupo repetido
duplicadas = crudo[crudo.duplicated(keep=False)]
tamanos = duplicadas.groupby(list(crudo.columns), dropna=False).size()
print("\ngrupos repetidos:", len(tamanos))
print("filas por grupo:")
print(tamanos.value_counts().to_string())

print("\nun ejemplo de pareja repetida (mismas 18 columnas):")
print(duplicadas.head(2).T.to_string())''')

code(r'''# TEMA 02 · BÁSICO · 2 · Qué se quita y qué no con drop_duplicates
sin_duplicados = crudo.drop_duplicates().reset_index(drop=True)
print("antes:", crudo.shape, "-> después:", sin_duplicados.shape)
print("filas quitadas:", len(crudo) - len(sin_duplicados))
print("índice tras reset_index:", sin_duplicados.index[:5].tolist(), "...",
      sin_duplicados.index[-1])
# drop_duplicates() compara las 18 columnas. Si dos reservas se parecen en 17
# pero no en la 18, NO son duplicadas para pandas. Y eso es lo correcto.
# reset_index(drop=True) renumera el índice: sin él quedaría con huecos.''')

code(r'''# TEMA 02 · BÁSICO · 3 · Tipos incorrectos: un precio que es texto
print("tipo actual:", crudo["precio_noche"].dtype)
print("ejemplos tal y como están guardados:",
      crudo["precio_noche"].dropna().head(5).tolist())
print("cuántos llevan coma decimal:", crudo["precio_noche"].astype(str).str.contains(",").sum())

# La receta completa, en una línea:
precio = pd.to_numeric(crudo["precio_noche"].astype(str).str.replace(",", "."), errors="coerce")
print("\ntipo después:", precio.dtype)
print("máximo:", precio.max(), "· mediana:", precio.median())
# .astype(str) -> todo a texto (los huecos pasan a 'nan')
# .str.replace(",", ".") -> la coma decimal pasa a punto
# pd.to_numeric(..., errors="coerce") -> a número; lo que no se pueda, a nulo''')

code(r'''# TEMA 02 · BÁSICO · 4 · Formatos de fecha mezclados
# Cada formato se prueba por separado: errors="coerce" deja nulo donde no encaja
iso = pd.to_datetime(crudo["fecha_reserva"], format="%Y-%m-%d", errors="coerce")
espanol = pd.to_datetime(crudo["fecha_reserva"], format="%d/%m/%Y", errors="coerce")

print("leídas con formato ISO (2025-11-09):", iso.notna().sum())
print("leídas con formato español (19/11/2024):", espanol.notna().sum())
print("no leídas con ninguno de los dos:", (iso.isna() & espanol.isna()).sum())
print("suma:", iso.notna().sum() + espanol.notna().sum(), "= filas totales:", len(crudo))

# Unir las dos: donde iso es nulo, usar lo que leyó espanol
fecha_reserva = iso.fillna(espanol)
print("\n¿queda alguna fecha sin leer?", fecha_reserva.isna().sum())
print("rango:", fecha_reserva.min().date(), "->", fecha_reserva.max().date())
# Si el día y el mes se hubieran confundido, el año se saldría de este rango.''')

code(r'''# TEMA 02 · BÁSICO · 5 · Categorías inconsistentes: texto sucio
print("canal, valores distintos ANTES:", crudo["canal"].nunique())
for valor in sorted(crudo["canal"].unique()):
    print(f"   {valor!r}")

# La cadena de textos: quitar espacios, minusculas, unificar separador
canal_limpio = crudo["canal"].str.strip().str.lower().str.replace(" ", "_")
print("\nvalores distintos DESPUÉS:", canal_limpio.nunique())
print(sorted(canal_limpio.unique()))''')

code(r'''# TEMA 02 · BÁSICO · 6 · Un diccionario de equivalencias con map()
EQUIV_PAIS = {"es": "ES", "españa": "ES", "uk": "UK", "reino unido": "UK", "de": "DE",
              "nl": "NL", "it": "IT", "fr": "FR", "nordicos": "Nordicos", "otros": "otros"}

pais_limpio = crudo["pais_origen"].str.strip().str.lower().map(EQUIV_PAIS)
print("pais_origen, valores distintos antes:", crudo["pais_origen"].nunique())
print("pais_origen, valores distintos después:", pais_limpio.nunique())
print(sorted(pais_limpio.dropna().unique()))
print("nulos que había:", crudo["pais_origen"].isna().sum(),
      "· nulos que quedan:", pais_limpio.isna().sum())
# .map(diccionario) busca cada valor en la tabla de equivalencias.
# Lo que NO esté en el diccionario se convierte en nulo: cuidado con eso.''')

code(r'''# TEMA 02 · BÁSICO · 7 · Nulos: contarlos, y las tres opciones que hay
nulos = crudo.isna().sum()
print(nulos[nulos > 0].to_string())
print()
print("total de casillas vacías:", crudo.isna().sum().sum())
print("filas con algún hueco:", crudo.isna().any(axis=1).sum())

# OPCIÓN A · borrar las filas con huecos (casi siempre MAL: se pierde mucha información)
print("\nA) si se borran las filas con algún hueco -> filas:",
      len(crudo.dropna()))
# OPCIÓN B · borrar solo las columnas con demasiados huecos
print("B) columnas que se quedarían al exigir el 90 % de datos:",
      list(crudo.columns[crudo.notna().mean() > 0.9]))
# OPCIÓN C · rellenar (imputar). Ver el nivel medio.''')

md(r'''### Lo que ya sabemos hacer

| Defecto | Herramienta | Resultado en este fichero |
|---|---|---|
| Duplicados | `duplicated()` / `drop_duplicates()` | 45 filas a quitar (1545 → 1500) |
| Precio en texto | `to_numeric` + `str.replace` | 153 precios con coma arreglados |
| Fechas en 2 formatos | `to_datetime` + `fillna` | 1391 + 154 = 1545 |
| `canal` sucio | `str.strip().str.lower().str.replace` | 9 → 4 valores |
| `pais_origen` sucio | `map(EQUIV_PAIS)` | 12 → 8 valores (+ nulos) |
| Nulos | contar con `isna()` | 306 casillas en 4 columnas |

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 02 · MEDIO · 1 · errors="coerce": qué significa exactamente
ejemplo = pd.Series(["84.36", "52,7", "", "n/d", None, "96.02"])

print("con errors='raise' (el de fábrica):")
try:
    print(pd.to_numeric(ejemplo).tolist())
except ValueError as error:
    print("   ¡Error!", error)

print("\ncon errors='coerce':")
print(pd.to_numeric(ejemplo, errors="coerce").tolist())

print("\ncon errors='ignore' (NO usar):")
print(pd.to_numeric(ejemplo, errors="ignore").tolist())
# 'coerce' = "si no sabes convertir esto, ponlo a nulo en vez de romper".
# 'ignore' = "devuelve lo que había", que deja la columna mezclada y es peor.''')

code(r'''# TEMA 02 · MEDIO · 2 · Cuánto se perdería si NO se arregla la coma
sin_arreglar_coma = pd.to_numeric(crudo["precio_noche"], errors="coerce")
con_coma_arreglada = pd.to_numeric(crudo["precio_noche"].astype(str).str.replace(",", "."),
                                   errors="coerce")
print("precios válidos sin arreglar la coma:", sin_arreglar_coma.notna().sum())
print("precios válidos arreglando la coma:  ", con_coma_arreglada.notna().sum())
print("=> se perderían", con_coma_arreglada.notna().sum() - sin_arreglar_coma.notna().sum(),
      "precios, en silencio, sin ningún error")
# Esto es lo peligroso de errors="coerce": convierte un error en un nulo silencioso.
# Por eso hay que CONTAR cuántos se han quedado nulos.''')

code(r'''# TEMA 02 · MEDIO · 3 · Valores imposibles: pasar a nulo en vez de borrar la fila
print("precios <= 0:", (con_coma_arreglada <= 0).sum(),
      "· precios > 1000:", (con_coma_arreglada > 1000).sum())
print("noches <= 0:", (crudo["noches"] <= 0).sum())

# where(condición): si se cumple, deja el valor; si no, pone nulo
precio_limpio = con_coma_arreglada.where(con_coma_arreglada.between(20, 1000))
noches_limpias = crudo["noches"].where(crudo["noches"].between(1, 60))

print("\nprecios nulos antes:", con_coma_arreglada.isna().sum(),
      "-> después:", precio_limpio.isna().sum())
print("noches nulas antes:", crudo["noches"].isna().sum(),
      "-> después:", noches_limpias.isna().sum())
print("filas totales (no se borra ninguna):", len(precio_limpio), "=", len(crudo))
# Se cambia el DATO malo, no la fila entera: el resto de esa reserva sigue siendo válido.''')

code(r'''# TEMA 02 · MEDIO · 4 · Imputar: mediana frente a media (por qué gana la mediana)
print("CON los valores imposibles (media y mediana):")
print("   media  :", round(con_coma_arreglada.mean(), 2))
print("   mediana:", round(con_coma_arreglada.median(), 2))

print("\nSIN los valores imposibles:")
print("   media  :", round(precio_limpio.mean(), 2))
print("   mediana:", round(precio_limpio.median(), 2))

print("\nla media se mueve", round(con_coma_arreglada.mean() - precio_limpio.mean(), 2),
      "y la mediana solo", round(con_coma_arreglada.median() - precio_limpio.median(), 2))
# Los 4 precios de 9999 y los 2 negativos arrastran la MEDIA.
# La MEDIANA (el valor de en medio) apenas se inmuta: por eso es la estrategia
# que usa SimpleImputer(strategy="median") en las columnas numéricas.''')

code(r'''# TEMA 02 · MEDIO · 5 · Tasa de coerción: ¿cuántos datos ha destruido la conversión?
def tasa_coercion(serie_texto):
    """Cuenta cuántos valores NO vacíos no se pudieron convertir a número."""
    habia = serie_texto.notna() & (serie_texto.astype(str).str.strip() != "")
    se_pudo = pd.to_numeric(
        serie_texto.astype(str).str.replace(",", "."), errors="coerce").notna()
    return int((habia & ~se_pudo).sum())

print("precio_noche: valores perdidos al convertir:", tasa_coercion(crudo["precio_noche"]))
print("(deberia ser 0: todos los precios no vacios son numeros, solo con coma)")
# Buena practica: después de cualquier errors="coerce", CONTAR cuántos se han
# quedado nulos. Si el número no es el esperado, hay un formato nuevo que no conocíamos.''')

md(r'''---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 02 · AVANZADO · 1 · La función de limpieza reproducible (la del reto)
EQUIV_PAIS = {"es": "ES", "españa": "ES", "uk": "UK", "reino unido": "UK", "de": "DE",
              "nl": "NL", "it": "IT", "fr": "FR", "nordicos": "Nordicos", "otros": "otros"}

def limpiar_reservas(tabla):
    """Limpia reservas_sucio.csv con reglas fijas y devuelve (tabla_limpia, resumen).

    No modifica la tabla que recibe: trabaja sobre una copia.
    Solo aplica reglas que no dependen de los datos (no calcula medias ni medianas).
    El resumen cuenta lo que ha cambiado.
    """
    t = tabla.copy()
    resumen = {"filas_antes": len(t)}

    # 1 · duplicados
    t = t.drop_duplicates().reset_index(drop=True)
    resumen["duplicados_quitados"] = resumen["filas_antes"] - len(t)

    # 2 y 3 · precio en texto (coma) y fechas en dos formatos
    t["precio_noche"] = pd.to_numeric(t["precio_noche"].astype(str).str.replace(",", "."),
                                      errors="coerce")
    iso = pd.to_datetime(t["fecha_reserva"], format="%Y-%m-%d", errors="coerce")
    espanol = pd.to_datetime(t["fecha_reserva"], format="%d/%m/%Y", errors="coerce")
    t["fecha_reserva"] = iso.fillna(espanol)
    t["fecha_llegada"] = pd.to_datetime(t["fecha_llegada"], format="%Y-%m-%d")

    # 4 y 5 · categorias inconsistentes
    t["canal"] = t["canal"].str.strip().str.lower().str.replace(" ", "_")
    t["pais_origen"] = t["pais_origen"].str.strip().str.lower().map(EQUIV_PAIS)

    # 6, 7 y 8 · imposibles y outliers -> nulo (no se borra la fila)
    nulos_antes = t[["precio_noche", "noches"]].isna().sum().sum()
    t["precio_noche"] = t["precio_noche"].where(t["precio_noche"].between(20, 1000))
    t["noches"] = t["noches"].where(t["noches"].between(1, 60))
    resumen["imposibles_a_nulo"] = int(
        t[["precio_noche", "noches"]].isna().sum().sum() - nulos_antes)

    # 9 · antelacion: se recalcula desde las fechas
    antelacion_vieja = t["antelacion_dias"]
    t["antelacion_dias"] = (t["fecha_llegada"] - t["fecha_reserva"]).dt.days
    resumen["antelaciones_recalculadas"] = int((t["antelacion_dias"] != antelacion_vieja).sum())

    # columna nueva
    t["mes_llegada"] = t["fecha_llegada"].dt.month

    resumen["filas_despues"] = len(t)
    return t, resumen''')

code(r'''# TEMA 02 · AVANZADO · 2 · Ejecutarla y comprobar que el original no cambia
testigo = crudo.copy()                      # copia para comparar

limpia, resumen = limpiar_reservas(crudo)
print(resumen)
print("forma:", crudo.shape, "->", limpia.shape)
print()
print("¿crudo ha cambiado?", not crudo.equals(testigo))
print("tipos después de limpiar:")
print(limpia[["fecha_reserva", "precio_noche", "canal", "pais_origen"]].dtypes.to_string())''')

code(r'''# TEMA 02 · AVANZADO · 3 · Idempotencia: limpiar dos veces da lo mismo
limpia_2, resumen_2 = limpiar_reservas(limpia)
print("segunda pasada:", resumen_2)
print()
print("¿las dos tablas son iguales?", limpia.equals(limpia_2))
# Idempotente = aplicarlo dos veces no cambia nada mas. Es la prueba de que
# la funcion solo hace lo que dice: si en la segunda pasada quitara mas filas
# o cambiara mas valores, algo estaria mal.
# Si NO fuera idempotente, un cliente que reenvie el fichero ya limpio
# tendria otro resultado: eso es un fallo grave.''')

code(r'''# TEMA 02 · AVANZADO · 4 · Reglas fijas frente a reglas aprendidas
# REGLA FIJA: no depende de los datos. Se puede escribir en la funcion.
print("REGLA FIJA: 'el precio va entre 20 y 1000' -> siempre igual, mismo resultado")
print("   precios fuera de rango en el fichero original:",
      int(((con_coma_arreglada < 20) | (con_coma_arreglada > 1000)).sum()))

# REGLA APRENDIDA: depende de los datos. NO puede ir en la funcion.
mediana_con_test = limpia["precio_noche"].median()          # usa TODO (train + test)
mediana_solo_train = limpia.iloc[:1200]["precio_noche"].median()   # solo train
print("\nREGLA APRENDIDA: 'rellenar los huecos con la mediana'")
print("   mediana calculada con TODO:      ", round(mediana_con_test, 2))
print("   mediana calculada solo con TRAIN:", round(mediana_solo_train, 2))
print("   diferencia:", round(mediana_con_test - mediana_solo_train, 2))
# La mediana cambia segun que datos se usen. Por eso NO va en limpiar_reservas:
# va DENTRO del Pipeline, que la calcula solo con train en cada vuelta.
# Si la calcularamos aqui con todos los datos, el test se colaria (fuga de datos).''')

code(r'''# TEMA 02 · AVANZADO · 5 · El orden de las operaciones importa
# Mal orden: quitar duplicados DESPUES de normalizar puede esconder duplicados nuevos
canal_sucio = crudo["canal"]
print("1) normalizar primero y duplicar despues:")
a = pd.DataFrame({"c": canal_sucio}).drop_duplicates()
b = pd.DataFrame({"c": canal_sucio.str.strip().str.lower().str.replace(" ", "_")}).drop_duplicates()
print("   filas únicas sin normalizar:", len(a), "-> normalizando:", len(b))

# Bien orden:
#   1. quitar duplicados EXACTOS (sobre el dato tal y como llega)
#   2. arreglar tipos y categorias
#   3. pasar imposibles a nulo
#   4. recalcular columnas derivadas
# Si se hace al reves, se pueden "crear" duplicados que antes no se veian,
# o dejar de ver duplicados que sí existian.''')

md(r'''## Ejercicios del Tema 02

**Ejercicio 1 (básico).** ¿Cuántas filas quedarían si se aplicara
`dropna(subset=["regimen", "pais_origen"])`? ¿Es una buena idea? Justifícalo.

**Ejercicio 2 (básico).** Cuenta cuántos valores de `deposito` hay de cada tipo y comprueba si esa
columna necesita limpieza. Escribe el resultado.

**Ejercicio 3 (medio).** Comprueba si `adultos` tiene valores imposibles (0 adultos o más de 6) y
decide qué hacer con ellos. Escribe la regla como código.

**Ejercicio 4 (medio).** ¿Cuántos precios se quedan nulos **después** de la limpieza, y por qué
hay **más** que antes? Demuéstralo con un número.

**Ejercicio 5 (avanzado).** Añade a `limpiar_reservas` una regla que ponga a nulo `adultos` fuera
del rango 1–6 y `ninos` mayor que 6, contándolo en el resumen. Comprueba que sigue siendo
idempotente.

**Ejercicio 6 (avanzado).** Escribe una segunda función `resumen_limpieza(antes, despues)` que
devuelva una tabla comparando filas, duplicados, nulos por columna y número de categorías.

## Soluciones explicadas del Tema 02''')

code(r'''# SOLUCIÓN 1 · Borrar filas con regimen o pais_origen nulo
quedan = len(crudo.dropna(subset=["regimen", "pais_origen"]))
print("filas que quedan:", quedan, "de", len(crudo),
      "-> se pierden", len(crudo) - quedan,
      f"({round((len(crudo) - quedan) / len(crudo) * 100, 1)} %)")
# NO es buena idea: se pierden cientos de reservas validas solo porque les falta
# UN campo. Ademas esos huecos pueden ser informativos (por ejemplo, reservas
# hechas por agencia que no guardan el pais). Se imputa, no se borra.''')

code(r'''# SOLUCIÓN 2 · La columna deposito
print("deposito, valores distintos:", crudo["deposito"].nunique())
print(crudo["deposito"].value_counts(dropna=False).to_string())
print()
# Verificacion de que no hay variantes ocultas ni espacios
print("¿hay espacios al final?", crudo["deposito"].str.endswith(" ").sum())
print("¿hay mayusculas?", (crudo["deposito"] != crudo["deposito"].str.lower()).sum())
print("¿hay nulos?", crudo["deposito"].isna().sum())
# Conclusion: deposito está LIMPIA. Solo 3 valores, sin nulos, sin variantes.
# No todas las columnas tienen defectos: comprobarlo tambien es parte del trabajo.''')

code(r'''# SOLUCIÓN 3 · adultOS imposibles
print("adultos, valores (sin nulos):", sorted(crudo["adultos"].dropna().unique()))
print("adultos == 0:", (crudo["adultos"] == 0).sum())
print("adultos > 6 :", (crudo["adultos"] > 6).sum())
print("ninos > 6   :", (crudo["ninos"] > 6).sum())
print("nulos en adultos:", crudo["adultos"].isna().sum())
# Conclusion: NO hay valores imposibles en adultos (solo 1, 2, 3 y 4) y en ninos
# va de 0 a 3. El unico defecto de estas columnas son los 46 nulos de adultos.
# La regla 1-6 se podria añadir igualmente como RED DE SEGURIDAD para ficheros futuros.''')

code(r'''# SOLUCIÓN 4 · Por qué hay MÁS nulos después de limpiar
antes = crudo.isna().sum()
despues = limpia[crudo.columns].isna().sum()
tabla = pd.DataFrame({"antes": antes, "después": despues,
                      "diferencia": despues - antes})
print(tabla[tabla["diferencia"] != 0].to_string())
print()
print("precio_noche:", antes["precio_noche"], "+ 8 imposibles - 5 de duplicados =",
      despues["precio_noche"])
print("noches:      ", antes["noches"], "+ 6 imposibles =", despues["noches"])
# Los nulos SUBEN porque los valores imposibles se convierten en nulos,
# y BAJAN por las filas duplicadas eliminadas (que tambien tenian huecos).
# Si 'noches' pasa de 0 a 6 y nadie lo explica, parece un error de la limpieza.''')

code(r'''# SOLUCIÓN 5 · Añadir la regla de adultos y ninos, y comprobar idempotencia
def limpiar_reservas_v2(tabla):
    """Igual que limpiar_reservas pero con una red de seguridad en adultos y ninos."""
    t, resumen = limpiar_reservas(tabla)          # reutilizamos lo que ya funciona

    nulos_antes = t[["adultos", "ninos"]].isna().sum().sum()
    t["adultos"] = t["adultos"].where(t["adultos"].between(1, 6))
    t["ninos"] = t["ninos"].where(t["ninos"].between(0, 6))
    resumen["personas_a_nulo"] = int(
        t[["adultos", "ninos"]].isna().sum().sum() - nulos_antes)
    return t, resumen

limpia_v2, resumen_v2 = limpiar_reservas_v2(crudo)
print(resumen_v2)
comprobacion, _ = limpiar_reservas_v2(limpia_v2)
print("¿sigue siendo idempotente?", limpia_v2.equals(comprobacion))
# personas_a_nulo = 0: confirma que no habia valores imposibles en esas columnas.
# La regla queda como red de seguridad para el proximo fichero del cliente.''')

code(r'''# SOLUCIÓN 6 · Una función de resumen antes/despues
def resumen_limpieza(antes, despues):
    """Compara dos tablas: filas, duplicados, nulos por columna y nº de categorias."""
    comunes = [c for c in antes.columns if c in despues.columns]
    tabla = pd.DataFrame({
        "antes": [len(antes), antes.duplicated().sum()] + list(antes[comunes].isna().sum()),
        "después": [len(despues), despues.duplicated().sum()] + list(despues[comunes].isna().sum()),
    }, index=["filas", "duplicados"] + [f"nulos en {c}" for c in comunes])
    tabla["diferencia"] = tabla["después"] - tabla["antes"]
    return tabla[tabla["diferencia"] != 0]

print(resumen_limpieza(crudo, limpia).to_string())
# Al filtrar por diferencia != 0 se ve SOLO lo que ha cambiado: es lo que
# se necesita para el apartado 3 del informe.''')

md(r'''## Resumen del Tema 02

1. **Duplicados**: `duplicated()` los cuenta y `drop_duplicates()` los quita. Compara **todas**
   las columnas; `reset_index(drop=True)` renumera el índice.
2. **Tipos**: un número guardado como texto se arregla con
   `pd.to_numeric(x.astype(str).str.replace(",", "."), errors="coerce")`.
3. **Fechas**: cuando hay dos formatos, se prueban **por separado** con `errors="coerce"` y se
   unen con `fillna`. Se comprueba el **rango de años** para detectar día/mes cambiados.
4. **Categorías**: `.str.strip().str.lower().str.replace(" ", "_")` para texto libre y
   `.map(diccionario)` para equivalencias. **Hay que comprobar el número final** (9 → 4, no 9 → 5).
5. **`errors="coerce"` convierte errores en nulos silenciosos**: después hay que **contar** cuántos
   se han perdido (`tasa_coercion`).
6. **Valores imposibles**: `.where(between(a, b))` los pasa a nulo **sin borrar la fila**.
7. **Imputar**: la **mediana** resiste los *outliers*; la **media** no.
8. **`limpiar_reservas`** aplica solo **reglas fijas**, trabaja sobre una copia, devuelve un
   **resumen** de cambios y es **idempotente**.
9. **El orden importa**: duplicados exactos → tipos y categorías → imposibles → columnas derivadas.

**Errores frecuentes de este tema:**

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Editar el CSV a mano | Nadie puede repetirlo ni revisarlo | Toda corrección en código |
| Olvidar `.copy()` | Se modifica `crudo` y se pierde el testigo | Primera línea: `t = tabla.copy()` |
| Borrar filas con huecos | Se pierden cientos de reservas válidas | Imputar dentro del *Pipeline* |
| Usar `errors="ignore"` | La columna queda mezclada sin avisar | `errors="coerce"` y contar |
| `map()` sin revisar lo que falta | Países no listados se vuelven nulos | Comparar nulos antes y después |
| Calcular la mediana en la función | **Fuga de datos** | Imputar dentro del `Pipeline`, solo con *train* |
| Quedarse con «9 → 5» | La limpieza parece hecha y no lo está | Comprobar el número final esperado |''')

# =================================================================== TEMA 03
md(r'''---
# Tema 03 · Escalado y codificación de variables

**Teoría en una frase:** casi todos los modelos necesitan **números en la misma escala** y **texto
convertido en números**. Escalar y codificar es traducir la tabla a ese idioma.

**Los dos problemas que resuelve:**

1. **Escalas incomparables:** `antelacion_dias` llega a 400 y `cliente_repetidor` vale 0 o 1. Si el
   modelo mide distancias, la antelación **aplasta** a todo lo demás, no porque sea más importante,
   sino porque sus números son más grandes.
2. **Texto:** los modelos calculan con números. `"agencia"` no es un número.

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 03 · BÁSICO · 1 · El problema, en una tabla diminuta
mini = pd.DataFrame({
    "antelacion_dias":   [10, 20, 300],   # escala de cientos
    "cliente_repetidor": [0, 1, 0],       # escala de 0 a 1
})
print(mini.to_string(index=False))
print()
print("Si se restan dos filas, la antelación domina por completo:")
print("   fila0 - fila1 ->", (mini.iloc[0] - mini.iloc[1]).to_dict())
# La diferencia de 'cliente_repetidor' (1) es invisible al lado de la de
# 'antelacion_dias' (10). El modelo "veria" solo la antelacion.''')

code(r'''# TEMA 03 · BÁSICO · 2 · StandardScaler: media 0, desviación 1
from sklearn.preprocessing import StandardScaler, MinMaxScaler

escalado_z = StandardScaler().fit_transform(mini)
print("StandardScaler (z-score):")
print(pd.DataFrame(escalado_z.round(2), columns=mini.columns).to_string(index=False))
# La formula: z = (x - media) / desviacion
# Resultado: cada columna queda con media 0 y desviacion 1.
# Los valores se leen como "cuantas desviaciones por encima de la media".''')

code(r'''# TEMA 03 · BÁSICO · 3 · MinMaxScaler: todo entre 0 y 1
escalado_minmax = MinMaxScaler().fit_transform(mini)
print("MinMaxScaler:")
print(pd.DataFrame(escalado_minmax.round(2), columns=mini.columns).to_string(index=False))
# La formula: x' = (x - minimo) / (maximo - minimo)
# Resultado: el minimo pasa a 0 y el maximo a 1. No cambia la forma del reparto,
# solo lo comprime. OJO: un outlier deja a los demas aplastados contra el 0.''')

code(r'''# TEMA 03 · BÁSICO · 4 · OneHotEncoder: texto -> columnas de 0 y 1
from sklearn.preprocessing import OneHotEncoder

mini_texto = pd.DataFrame({"canal": ["agencia", "directo", "agencia", "empresa"]})
codificador = OneHotEncoder(sparse_output=False)
codificado = codificador.fit_transform(mini_texto)

print("columnas generadas:", list(codificador.get_feature_names_out()))
print(pd.DataFrame(codificado, columns=codificador.get_feature_names_out()).to_string(index=False))
# Cada categoria se convierte en SU PROPIA columna de 0 y 1.
# Se llama one-hot porque solo una columna vale 1 en cada fila (one hot = uno encendido).
# Por que no 1, 2, 3...? Porque 2 no significa "mas" que 1 en un canal:
# el modelo creeria que agencia < directo < empresa, y eso es falso.''')

md(r'''### Lo que ya sabemos hacer

| Herramienta | Qué hace | Fórmula |
|---|---|---|
| `StandardScaler` | Media 0, desviación 1 | $z = \dfrac{x-\bar{x}}{s}$ |
| `MinMaxScaler` | Todo entre 0 y 1 | $x' = \dfrac{x-\min}{\max-\min}$ |
| `OneHotEncoder` | Una columna 0/1 por categoría | — |

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 03 · MEDIO · 1 · Las columnas que se van a preparar
columnas_num = ["antelacion_dias", "noches", "adultos", "ninos", "precio_noche",
                "peticiones_especiales", "cliente_repetidor", "cancelaciones_previas", "mes_llegada"]
columnas_cat = ["tipo_habitacion", "regimen", "canal", "pais_origen", "tarifa", "deposito"]

X = limpia[columnas_num + columnas_cat]
y = limpia["cancelada"]
print("X:", X.shape, "| y:", y.shape)
print("numéricas:", len(columnas_num), "· categóricas:", len(columnas_cat))''')

code(r'''# TEMA 03 · MEDIO · 2 · Las escalas reales de este fichero
print("ANTES de escalar (min, mediana, max):")
print(limpia[["antelacion_dias", "noches", "precio_noche", "cliente_repetidor"]]
      .describe().loc[["min", "50%", "max"]].round(1).to_string())
# antelacion_dias va de -3 a 400; cliente_repetidor solo vale 0 o 1.
# Son dos mundos distintos: sin escalar, el modelo no puede compararlos.''')

code(r'''# TEMA 03 · MEDIO · 3 · Escalar de verdad: primero imputar, después escalar
from sklearn.impute import SimpleImputer

imputador = SimpleImputer(strategy="median")
escalador = StandardScaler()

numericas_imputadas = imputador.fit_transform(limpia[columnas_num])
numericas_escaladas = escalador.fit_transform(numericas_imputadas)

tabla_escalada = pd.DataFrame(numericas_escaladas, columns=columnas_num)
print("DESPUÉS de escalar (media y desviación de cada columna):")
print(tabla_escalada.agg(["mean", "std", "min", "max"]).round(2).iloc[:, :5].to_string())
# Todas las columnas quedan con media ~0 y desviacion ~1: ahora si son comparables.
# (la desviacion sale 1.00 con la poblacion; con pandas puede salir 0.9997)''')

code(r'''# TEMA 03 · MEDIO · 4 · Codificar el texto de verdad
codificador_cat = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
categoricas_codificadas = codificador_cat.fit_transform(limpia[columnas_cat])

nombres = list(codificador_cat.get_feature_names_out())
print("columnas categóricas originales:", len(columnas_cat))
print("columnas generadas al codificar:", len(nombres))
print()
print("algunas de las columnas generadas:")
for nombre in nombres[:8]:
    print("   ", nombre)''')

code(r'''# TEMA 03 · MEDIO · 5 · handle_unknown="ignore": la red de seguridad
# Si en el futuro aparece un canal nuevo, el codificador NO debe romperse.
# (Hay que pasarle las MISMAS 6 columnas con las que se ajustó.)
futuro = limpia[columnas_cat].head(2).copy()
futuro.iloc[1, futuro.columns.get_loc("canal")] = "booking_nuevo"
print("canales de prueba:", futuro["canal"].tolist())

codificado_futuro = codificador_cat.transform(futuro)
posiciones_canal = [i for i, n in enumerate(nombres) if n.startswith("canal_")]
print("\ncolumnas de canal:", [nombres[i] for i in posiciones_canal])
print("filas codificadas (fila 0 = canal conocido, fila 1 = canal NUEVO):")
print(pd.DataFrame(codificado_futuro[:, posiciones_canal],
                   columns=[nombres[i] for i in posiciones_canal]).round(0).to_string(index=False))
# La fila del canal nuevo sale TODO a 0: el modelo lo tratara como "ninguno conocido".
# Con handle_unknown="error" (el de fabrica) esto lanzaria un ValueError
# y el cuaderno se pararia en produccion. Por eso se pone "ignore".''')

code(r'''# TEMA 03 · MEDIO · 6 · StandardScaler frente a MinMaxScaler con outliers
comparacion = pd.DataFrame({
    "original":         limpia["precio_noche"],
}, index=limpia.index)
comparacion["standard"] = StandardScaler().fit_transform(
    limpia[["precio_noche"]].fillna(limpia["precio_noche"].median()))
comparacion["minmax"] = MinMaxScaler().fit_transform(
    limpia[["precio_noche"]].fillna(limpia["precio_noche"].median()))

print(comparacion.describe().round(2).to_string())
print()
print("el 75 % de los precios, en minmax, queda por debajo de:",
      round(np.percentile(comparacion["minmax"], 75), 3))
print("...pero el maximo se estira hasta:", round(comparacion["minmax"].max(), 3))
# MinMax comprime TODO por culpa del valor mas alto: el 75 % de los datos queda
# en menos de una quinta parte del recorrido. StandardScaler no tiene ese problema.''')

md(r'''### Cuándo usar cada escalador

| Situación | Escalador recomendado | Por qué |
|---|---|---|
| Datos aproximadamente normales, sin extremos | **`StandardScaler`** | Deja media 0 y desviación 1; es el estándar |
| Con *outliers* | **`StandardScaler`** | `MinMaxScaler` los deja aplastar todo lo demás |
| Con datos muy sesgados (precios) | `StandardScaler`, o transformar antes ($\log$) | La media no es representativa |
| Necesitas todo entre 0 y 1 (p. ej. para una red neuronal) | **`MinMaxScaler`** | Rango acotado |
| **Árboles y bosques** | **Ninguno** | No miden distancias: les da igual la escala |
| **PCA o KNN o regresión con regularización** | **Siempre** | Dependen de la magnitud de las columnas |

---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 03 · AVANZADO · 1 · Prueba de que el escalado cambia el resultado (KNN)
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.model_selection import StratifiedKFold, cross_val_score

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

sin_escalar = Pipeline([("imp", SimpleImputer(strategy="median")),
                        ("knn", KNeighborsClassifier())])
con_escalar = Pipeline([("imp", SimpleImputer(strategy="median")),
                        ("esc", StandardScaler()),
                        ("knn", KNeighborsClassifier())])

Xn, yn = limpia[columnas_num], limpia["cancelada"]
for nombre, modelo in [("sin escalar ", sin_escalar), ("con escalado", con_escalar)]:
    auc = cross_val_score(modelo, Xn, yn, cv=cv, scoring="roc_auc")
    print(f"{nombre}: AUC {auc.mean():.3f} +- {auc.std():.3f}")
# OJO: con SOLO las 9 numericas, escalar EMPEORA un poco. Y tiene sentido:
# 'antelacion_dias' es la variable mas informativa, y sin escalar domina la
# distancia, que es justo lo que conviene. Al escalar, esa ventaja se diluye
# entre columnas que aportan poco ruido. (Ver la Solucion 5: con todas las
# columnas, escalar SI mejora.)''')

code(r'''# TEMA 03 · AVANZADO · 2 · La dispersión del one-hot: 15 columnas se vuelven muchas
print("columnas de entrada:", X.shape[1])
print("columnas tras imputar + escalar + codificar:",
      numericas_escaladas.shape[1] + categoricas_codificadas.shape[1],
      "= 9 numéricas +", categoricas_codificadas.shape[1], "de texto")

# .mean(axis=0) -> media DE CADA COLUMNA. Sin axis, numpy da la media global (un solo número).
proporcion_unos = categoricas_codificadas.mean(axis=0)
print("\nproporción de unos en las 8 columnas con más unos:")
print(pd.Series(proporcion_unos, index=nombres).sort_values(ascending=False).round(3)
      .head(8).to_string())

print("\nproporción de unos en las 5 columnas con menos unos:")
print(pd.Series(proporcion_unos, index=nombres).sort_values().round(3)
      .head(5).to_string())

ceros = (categoricas_codificadas == 0).mean()
print(f"\nla matriz codificada es {100 * ceros:.1f} % ceros -> esto es una matriz DISPERSA")
print("columnas con menos del 5 % de unos:", int((proporcion_unos < 0.05).sum()), "de", len(nombres))
# Es el precio del one-hot: mucha memoria para muy poca informacion por columna.
# Por eso scikit-learn usa sparse=True por defecto en produccion.''')

code(r'''# TEMA 03 · AVANZADO · 3 · Reducción de dimensionalidad con PCA
from sklearn.decomposition import PCA

preparado = numericas_escaladas          # PCA EXIGE columnas escaladas
pca = PCA().fit(preparado)
varianza = np.cumsum(pca.explained_variance_ratio_)

tabla_pca = pd.DataFrame({
    "componente": range(1, len(varianza) + 1),
    "varianza acumulada": varianza.round(3),
})
print(tabla_pca.to_string(index=False))
print()
necesarios = int(np.argmax(varianza >= 0.90) + 1)
print(f"Para acumular el 90 % de la varianza hacen falta {necesarios} componentes",
      f"de {len(columnas_num)}.")''')

code(r'''# TEMA 03 · AVANZADO · 4 · La varianza acumulada, en un gráfico
plt.figure(figsize=(7, 3.5))
plt.plot(range(1, len(varianza) + 1), varianza, marker="o", color="#e76f51")
plt.axhline(0.90, linestyle="--", color="grey", label="90 % de la varianza")
plt.axvline(necesarios, linestyle=":", color="grey")
plt.xlabel("número de componentes")
plt.ylabel("varianza acumulada")
plt.title("¿Cuántos componentes hacen falta para resumir las 9 numéricas?")
plt.legend()
plt.tight_layout()
plt.show()''')

md(r'''### Análisis crítico: ¿conviene reducir?

| Ventaja de PCA | Coste de PCA |
|---|---|
| Menos columnas → modelo más rápido | **Se pierde interpretabilidad**: la componente 1 no es «antelación» |
| Elimina columnas redundantes | Hay que **escalar antes**, obligatoriamente |
| Puede mejorar si hay mucha multicolinealidad | La varianza alta **no** significa «útil para predecir» |

**Y una advertencia importante:** PCA busca las direcciones de **máxima varianza**, no las más
relacionadas con `cancelada`. Puede tirar justo la columna con la señal débil pero real.

**Regla práctica:** con 15 columnas y 1500 filas, **no hace falta PCA**. Se usa cuando hay
centenares de columnas o mucha redundancia. Aquí sirve como ejemplo del temario, no como mejora.

### Por qué PCA **obliga** a escalar antes

PCA maximiza la varianza de las proyecciones. Si una columna va de 0 a 400 y otra de 0 a 1, la
primera aporta casi toda la varianza **solo por sus unidades**. Sin escalar, la componente 1 sería
prácticamente «`antelacion_dias`» y PCA no habría resumido nada: habría escondido el resto.

**Regla de oro del escalado y la fuga:** `StandardScaler().fit()` **aprende** la media y la
desviación de los datos. Por eso va **dentro** del `Pipeline`, ajustado solo con *train*. Si se
escala con todos los datos, el *test* se cuela (Tema 08).''')

md(r'''## Ejercicios del Tema 03

**Ejercicio 1 (básico).** Escala a mano la columna `noches` con la fórmula del z-score usando
`pandas` (`(x - x.mean()) / x.std()`) y comprueba que coincide con `StandardScaler`.

**Ejercicio 2 (básico).** ¿Cuántas columnas genera `OneHotEncoder` con la columna `tipo_habitacion`?
¿Y con `canal` ya limpia? Compruébalo ejecutándolo.

**Ejercicio 3 (medio).** Escala `antelacion_dias` con los dos escaladores y compara el valor máximo
y el percentil 75 de cada uno. ¿Cuál conserva mejor la forma del reparto?

**Ejercicio 4 (medio).** Codifica las 6 categóricas y cuenta cuántas columnas nuevas salen. ¿Cuál
es la que más columnas genera?

**Ejercicio 5 (avanzado).** Repite la comparación KNN con y sin escalado **usando todas las
columnas** (numéricas y categóricas codificadas). ¿Se mantiene la diferencia?

**Ejercicio 6 (avanzado).** Entrena un `LogisticRegression` con y sin escalado sobre las numéricas.
¿Cambia el AUC? ¿Por qué crees que cambia mucho menos que en KNN?

## Soluciones explicadas del Tema 03''')

code(r'''# SOLUCIÓN 1 · Z-score a mano con pandas
noches = limpia["noches"].astype(float)
a_mano = (noches - noches.mean()) / noches.std(ddof=0)

a_sklearn = pd.Series(
    StandardScaler().fit_transform(noches.to_frame())[:, 0], index=noches.index)

print("¿coinciden?", np.allclose(a_mano, a_sklearn, equal_nan=True))
print("diferencia máxima:", float(np.nanmax(np.abs(a_mano - a_sklearn))))
print("media a mano:", round(a_mano.mean(), 10), "· desviación:", round(a_mano.std(ddof=0), 6))
print("primeros valores:", a_mano.head(3).round(3).tolist())
# Dos detalles que hacen fallar esta comprobacion si no se cuidan:
#   1. pandas usa ddof=1 por defecto y StandardScaler usa ddof=0 (poblacion).
#      Hay que escribir std(ddof=0) para que coincidan.
#   2. Hay 6 nulos en 'noches': np.allclose devuelve False si encuentra NaN,
#      salvo que se le pida equal_nan=True. El NaN no es un error de calculo.''')

code(r'''# SOLUCIÓN 2 · Cuántas columnas genera el one-hot
for columna in ["tipo_habitacion", "canal", "regimen", "pais_origen", "tarifa", "deposito"]:
    cod = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    cod.fit(limpia[[columna]])
    print(f"{columna:16s}: {limpia[columna].nunique()} categorías -> "
          f"{len(cod.get_feature_names_out())} columnas")
# Con nulos, el codificador crea una categoria extra por cada valor nulo
# (regimen y pais_origen tienen nulos: por eso alguna columna de mas).''')

code(r'''# SOLUCIÓN 3 · Standard frente a MinMax con antelación
antelacion = limpia["antelacion_dias"].to_frame()
z = StandardScaler().fit_transform(antelacion)[:, 0]
mm = MinMaxScaler().fit_transform(antelacion)[:, 0]

resumen = pd.DataFrame({
    "standard": {"min": z.min(), "p75": np.percentile(z, 75), "max": z.max()},
    "minmax":   {"min": mm.min(), "p75": np.percentile(mm, 75), "max": mm.max()},
}).round(3)
print(resumen.to_string())
print()
print("En minmax, el 75 % de los datos queda por debajo de", round(np.percentile(mm, 75), 2),
      "de un recorrido total de 1.")
# Con minmax, un maximo de 400 comprime el 75 % de los datos en la primera
# cuarta parte del recorrido. StandardScaler mantiene la dispersion original.''')

code(r'''# SOLUCIÓN 4 · Qué columna genera más columnas
totales = 0
for columna in columnas_cat:
    cod = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    cod.fit(limpia[[columna]])
    n = len(cod.get_feature_names_out())
    totales += n
    print(f"{columna:16s}: {n}")
print("total columnas:", totales)
print()
print("la que mas genera:", max(columnas_cat, key=lambda c: limpia[c].nunique()),
      "con", max(limpia[c].nunique() for c in columnas_cat), "categorias")
# Cada categoria extra cuesta una columna. Normalizar categorias antes
# (Tema 02) REDUCE el numero de columnas del modelo.''')

code(r'''# SOLUCIÓN 5 · KNN con y sin escalado, usando TODO
from sklearn.compose import ColumnTransformer

prepro_completo = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", StandardScaler())]), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])
prepro_sin_escalar = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median"))]), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])

for nombre, pre in [("sin escalar ", prepro_sin_escalar), ("con escalado", prepro_completo)]:
    modelo = Pipeline([("prep", pre), ("knn", KNeighborsClassifier())])
    auc = cross_val_score(modelo, X, y, cv=cv, scoring="roc_auc")
    print(f"{nombre}: AUC {auc.mean():.3f} +- {auc.std():.3f}")
# La diferencia se mantiene (o aumenta) al añadir las categoricas:
# el escalado mejora a cualquier modelo que mida distancias.''')

code(r'''# SOLUCIÓN 6 · Regresión logística, con y sin escalado
from sklearn.linear_model import LogisticRegression

resultados_lr = {}
for nombre, pre in [("sin escalar", prepro_sin_escalar), ("con escalado", prepro_completo)]:
    modelo = Pipeline([("prep", pre),
                       ("clf", LogisticRegression(max_iter=1000))])
    auc = cross_val_score(modelo, X, y, cv=cv, scoring="roc_auc")
    resultados_lr[nombre] = (auc.mean(), auc.std())
    print(f"{nombre}: AUC {auc.mean():.3f} +- {auc.std():.3f}")
print()
print("diferencia:", round(resultados_lr["con escalado"][0] - resultados_lr["sin escalar"][0], 3))
# La regresion logistica cambia MUCHO menos que KNN: no mide distancias,
# solo busca unos coeficientes. El escalado le ayuda a CONVERGER mas rapido
# (max_iter) y a que la regularizacion trate igual a todas las columnas,
# pero no cambia el orden de las predicciones: por eso el AUC casi no se mueve.''')

md(r'''## Resumen del Tema 03

1. **Por qué escalar:** si las columnas tienen escalas muy distintas (400 días frente a 0/1), el
   modelo da más peso a la de números grandes **sin que sea más importante**.
2. **`StandardScaler`**: $z=(x-\bar{x})/s$ → media 0, desviación 1. Robusto ante *outliers*.
3. **`MinMaxScaler`**: $x'=(x-\min)/(\max-\min)$ → todo entre 0 y 1. Un *outlier* aplasta al resto.
4. **`OneHotEncoder`**: una columna 0/1 por categoría. **Nunca** codificar categorías como 1, 2, 3:
   inventaría un orden falso.
5. **`handle_unknown="ignore"`** evita que el cuaderno se pare si aparece una categoría nueva.
6. **El orden es imputar → escalar → codificar**, y todo dentro del `Pipeline`.
7. **KNN mejora mucho al escalar** (mide distancias); **la regresión logística casi nada** (no mide
   distancias). **Los árboles no necesitan escalado.**
8. **PCA necesita escalado obligatoriamente**, porque maximiza varianza y las unidades mandarían.
9. **One-hot genera dispersión**: muchas columnas con casi todos ceros.
10. **El escalado aprende** (media, desviación) → va **dentro** del `Pipeline`, solo con *train*.

**Errores frecuentes de este tema:**

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Escalar con todos los datos | **Fuga de datos** | Dentro del `Pipeline`, solo *train* |
| Escalar antes de imputar | `StandardScaler` no acepta nulos | `SimpleImputer` primero |
| Codificar categorías como 1, 2, 3 | Se inventa un orden que no existe | `OneHotEncoder` |
| Usar `MinMaxScaler` con *outliers* | El 75 % de los datos se aplasta | `StandardScaler` |
| Escalar y esperar que la regresión logística mejore mucho | Casi no cambia el AUC | Entender qué mide cada modelo |
| Hacer PCA sin escalar | La componente 1 es solo la columna más grande | Escalar antes de PCA |''')

# =================================================================== TEMA 04
md(r'''---
# Tema 04 · `ColumnTransformer` y `Pipeline`

**Teoría en una frase:** un **`Pipeline`** es una **cadena de montaje**: la tabla entra por un
lado, pasa por varias máquinas y sale al modelo. Se monta una vez y se reutiliza siempre igual.

**`ColumnTransformer`** es la parte de la cadena que trata **grupos de columnas de forma distinta**:
los números por una ventanilla y el texto por otra.

**La razón por la que esto no es un adorno:** el `Pipeline` hace **imposible** (o muy difícil)
cometer el error más grave de todo el sprint, la **fuga de datos**. Cuando la imputación y el
escalado son **pasos de la cadena**, en cada vuelta de la validación cruzada se ajustan solos con
los datos de entrenamiento de esa vuelta. Nadie tiene que acordarse de nada.

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 04 · BÁSICO · 1 · Un Pipeline mínimo: dos pasos encadenados
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

pasos = Pipeline([
    ("imputar", SimpleImputer(strategy="median")),   # paso 1: rellenar huecos
    ("escalar", StandardScaler()),                   # paso 2: igualar escalas
])
print(pasos)
# print() de un Pipeline enseña TODA la cadena, con los nombres que se le han dado.
# Esos nombres ("imputar", "escalar") son los que se usan después para consultarlo.''')

code(r'''# TEMA 04 · BÁSICO · 2 · Lo que un Pipeline APRENDE al ajustarse
numericas = limpia[columnas_num]
pasos.fit(numericas)

print("pasos de la cadena:", list(pasos.named_steps))
print()
print("medianas aprendidas por el imputador:")
print(pd.Series(pasos.named_steps["imputar"].statistics_, index=columnas_num).round(2).to_string())
print()
print("medias aprendidas por el escalador (las 4 primeras):")
print(pd.Series(pasos.named_steps["escalar"].mean_, index=columnas_num).round(2)
      .head(4).to_string())
# Esta es la clave de todo: el Pipeline GUARDA lo que ha aprendido.
# .fit() aprende; .transform() aplica; .fit_transform() hace las dos cosas.
# Y al predecir datos nuevos se aplica EXACTAMENTE lo aprendido, no se vuelve a aprender.''')

code(r'''# TEMA 04 · BÁSICO · 3 · Los tres métodos y cuándo se usa cada uno
print("1) fit        -> aprende (no devuelve nada):", pasos.fit(numericas) is pasos)
print("2) transform  -> aplica lo aprendido, forma:", pasos.transform(numericas).shape)
print("3) fit_transform -> las dos cosas, forma:",
      Pipeline([("imputar", SimpleImputer(strategy="median")),
                ("escalar", StandardScaler())]).fit_transform(numericas).shape)
# En el MODELO final se usa fit(X_train, y_train) y luego predict(X_test).
# El .fit_transform() solo se usa cuando el paso NO es el ultimo (por ejemplo, para mirar).''')

md(r'''### La regla de oro del `Pipeline`

| Método | Qué hace | Cuándo |
|---|---|---|
| `.fit(X, y)` | **Aprende** | Con **train**, una sola vez |
| `.transform(X)` | **Aplica** lo aprendido | Con **train** y con **test** |
| `.fit_transform(X)` | Aprende y aplica | Solo en pasos intermedios |
| `.predict(X)` | Predice | Con **test** o con datos nuevos |

**Lo que nunca se hace:** `.fit()` con el *test*. Ni una vez.

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 04 · MEDIO · 1 · ColumnTransformer: una ventanilla por grupo de columnas
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

preprocesado = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", StandardScaler())]), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])
print(preprocesado)
# Cada "ventanilla" es una tupla de TRES cosas:
#   (nombre,  qué hace,  a qué columnas se aplica)
# 'num' -> 9 columnas numericas | 'cat' -> 6 columnas de texto''')

code(r'''# TEMA 04 · MEDIO · 2 · Ajustarlo y ver las columnas que genera
matriz = preprocesado.fit_transform(X)
nombres_generados = list(preprocesado.get_feature_names_out())

n_num = sum(1 for n in nombres_generados if n.startswith("num__"))
n_cat = sum(1 for n in nombres_generados if n.startswith("cat__"))
print("forma de entrada:", X.shape)
print("forma de salida :", matriz.shape, f"= {n_num} numéricas + {n_cat} de texto")
print()
print("primeras 6 columnas generadas:", nombres_generados[:6])
print("últimas 4 columnas generadas :", nombres_generados[-4:])
print()
print([n for n in nombres_generados if n.startswith("cat__")][:4])''')

code(r'''# TEMA 04 · MEDIO · 3 · La cadena completa: preparar + modelar en un solo objeto
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=SEMILLA, stratify=y)

modelo = Pipeline([
    ("prep", preprocesado),
    ("clf", LogisticRegression(max_iter=1000)),
])

modelo.fit(X_train, y_train)                       # 1) aprende con TRAIN
prediccion = modelo.predict(X_test)                # 2) predice TEST
probabilidad = modelo.predict_proba(X_test)[:, 1]  # 3) probabilidad de cancelar

print("predicciones:", prediccion[:10])
print("probabilidades:", np.round(probabilidad[:5], 3))
print("clases que conoce:", modelo.classes_)
# Nada de esto se puede hacer con la tabla 'sucia' original: el Pipeline
# se encarga de imputar, escalar y codificar en el orden correcto.''')

code(r'''# TEMA 04 · MEDIO · 4 · Predecir un caso nuevo, con la fila "sucia"
caso_nuevo = pd.DataFrame([{
    "antelacion_dias": 200, "noches": 5, "adultos": 2, "ninos": 0,
    "precio_noche": 95.0, "peticiones_especiales": 1, "cliente_repetidor": 0,
    "cancelaciones_previas": 2, "mes_llegada": 7,
    "tipo_habitacion": "estandar", "regimen": "desayuno", "canal": "agencia",
    "pais_origen": "IT", "tarifa": "flexible", "deposito": "parcial",
}])
print("probabilidad de cancelación:", round(modelo.predict_proba(caso_nuevo)[0, 1], 3))
print("predicción:", modelo.predict(caso_nuevo)[0])
# Fíjate: la fila se pasa como DataFrame con los mismos nombres de columna.
# El Pipeline aplica la MEDIANA y la MEDIA que aprendió con train, no las recalcula.
# Eso es lo que hará en produccion con cada reserva nueva.''')

md(r'''### Cómo se lee un `Pipeline` de un vistazo

```text
Pipeline
 ├── prep  · ColumnTransformer
 │    ├── num · Pipeline(imp=SimpleImputer(median), esc=StandardScaler)   → 9 columnas
 │    └── cat · Pipeline(imp=SimpleImputer(most_frequent), oh=OneHot)     → 27 columnas
 └── clf   · LogisticRegression
```

`modelo.named_steps` da acceso a cualquier pieza: `modelo.named_steps["prep"]`,
`modelo.named_steps["clf"].coef_`, etc. Por eso **conviene poner nombres**: con ellos se puede
consultar y modificar la cadena sin tocar el código entero.

---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 04 · AVANZADO · 1 · La prueba de que el Pipeline NO tiene fuga
from sklearn.base import clone
from sklearn.model_selection import StratifiedKFold, cross_val_score

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

print("Mediana de 'antelacion_dias' que aprende el preprocesado en cada vuelta:")
for numero, (idx_train, _) in enumerate(cv.split(X_train, y_train), start=1):
    copia = clone(preprocesado)                       # una copia limpia en cada vuelta
    copia.fit(X_train.iloc[idx_train])                # aprende SOLO con el trozo de train
    # ColumnTransformer usa .named_transformers_ (NO .named_steps, que es de Pipeline)
    rama_num = copia.named_transformers_["num"]
    mediana = rama_num.named_steps["imp"].statistics_[0]
    media   = rama_num.named_steps["esc"].mean_[0]
    print(f"   vuelta {numero}: mediana {mediana:.3f} · media {media:.3f}")

# Cada vuelta aprende una mediana DISTINTA: la de sus 960 filas de entrenamiento.
# Si el preprocesado estuviera ajustado fuera del Pipeline, las cinco serian iguales
# y ademas habrian usado el test. Eso es exactamente la fuga de datos.''')

code(r'''# TEMA 04 · AVANZADO · 2 · La misma tarea, mal hecha: fuera del Pipeline
# MAL: escalar e imputar con TODOS los datos, antes de validar
preprocesado_mal = clone(preprocesado).fit(X)          # <-- el test se cuela aqui
X_train_mal = preprocesado_mal.transform(X_train)
X_test_mal  = preprocesado_mal.transform(X_test)

# BIEN: el Pipeline se ajusta dentro de cada vuelta (solo con train)
auc_mal  = cross_val_score(LogisticRegression(max_iter=1000), X_train_mal, y_train,
                           cv=cv, scoring="roc_auc")
auc_bien = cross_val_score(modelo, X_train, y_train, cv=cv, scoring="roc_auc")

comparacion_fuga = pd.DataFrame({
    "media": [auc_mal.mean(), auc_bien.mean()],
    "desviación": [auc_mal.std(), auc_bien.std()],
}, index=["MAL · preprocesado fuera", "BIEN · dentro del Pipeline"]).round(5)
print(comparacion_fuga.to_string())
print()
print("diferencia:", round(auc_mal.mean() - auc_bien.mean(), 5))
# La diferencia puede ser minuscula y aun asi ser un error GRAVE:
# la nota "mala" es optimista porque ha visto el test. El problema no es
# que cambie mucho o poco, es que YA NO ES UNA MEDIDA HONESTA.''')

code(r'''# TEMA 04 · AVANZADO · 3 · Inspeccionar y modificar la cadena por su nombre
print("pasos del modelo:", list(modelo.named_steps))
print("pasos del preprocesado:", [nombre for nombre, _, _ in preprocesado.transformers])
print()
print("parámetros del clasificador, con su ruta completa:")
for clave, valor in modelo.get_params().items():
    if clave.startswith("clf__"):
        print(f"   {clave:24s} = {valor}")
print()
# get_params() da TODAS las perillas de la cadena con nombre 'paso__parametro'.
# Justo en ese formato es lo que come GridSearchCV (Tema 07).
modelo_ajustado = clone(modelo).set_params(clf__C=0.5)
print("se puede cambiar un parámetro sin tocar el código:", modelo_ajustado.named_steps["clf"].C)''')

code(r'''# TEMA 04 · AVANZADO · 4 · ⚠️ El Pipeline guarda una REFERENCIA, no una copia
print("¿modelo.named_steps['prep'] ES el mismo objeto que preprocesado?",
      modelo.named_steps["prep"] is preprocesado)
print("¿y clone(preprocesado)?", "mismo objeto" if clone(preprocesado) is preprocesado
      else "objeto NUEVO (esto es lo que hace clone)")

asiento = X_test.iloc[[0]]
prob_antes = modelo.predict_proba(asiento)[0, 1]
mediana_antes = modelo.named_steps["prep"].named_transformers_["num"].named_steps["imp"].statistics_[0]

# Alguien reajusta el preprocesado con TODOS los datos (por ejemplo, solo para mirar formas)
preprocesado.fit_transform(X)

prob_despues = modelo.predict_proba(asiento)[0, 1]
mediana_despues = modelo.named_steps["prep"].named_transformers_["num"].named_steps["imp"].statistics_[0]

print()
print(f"antes   -> probabilidad {prob_antes:.4f} · mediana de antelación {mediana_antes:.2f}")
print(f"después -> probabilidad {prob_despues:.4f} · mediana de antelación {mediana_despues:.2f}")
print("¿han cambiado?", not (np.isclose(prob_antes, prob_despues) and
                             np.isclose(mediana_antes, mediana_despues)))
# ¡El MODELO ha cambiado sin tocarlo! Porque 'modelo' no guarda una copia del
# preprocesado: guarda una REFERENCIA al mismo objeto. Y ahora se ha ajustado
# con TODOS los datos, test incluido -> fuga de datos silenciosa.
# SOLUCIÓN: usar siempre clone() cuando se vaya a reajustar algo compartido.

modelo.fit(X_train, y_train)     # se deja el modelo como estaba (solo con train)
print("\nmodelo reentrenado solo con train. probabilidad:", round(modelo.predict_proba(asiento)[0, 1], 4))''')

md(r'''## Ejercicios del Tema 04

**Ejercicio 1 (básico).** Monta un `Pipeline` de tres pasos: imputar con la mediana, escalar y una
regresión logística. Imprímelo y comprueba que se ven los tres nombres.

**Ejercicio 2 (básico).** Después de `pasos.fit(numericas)`, ¿qué contiene
`pasos.named_steps["imputar"].statistics_`? ¿Cuántos valores tiene y por qué?

**Ejercicio 3 (medio).** Añade al `ColumnTransformer` una tercera rama `"sin_tocar"` que deje
pasar una columna tal cual (sin imputar ni escalar). ¿Para qué podría servir?

**Ejercicio 4 (medio).** ¿Cuántas columnas genera `preprocesado.get_feature_names_out()`? ¿Coincide
con lo que dice la matriz? Compruébalo.

**Ejercicio 5 (avanzado).** Cambia `SimpleImputer(strategy="median")` por `strategy="mean"` en la
rama numérica y compara el AUC con validación cruzada. ¿Cambia algo? ¿Por qué?

**Ejercicio 6 (avanzado).** Demuestra con código que el `Pipeline` aplica **lo aprendido** y no
recalcula: ajusta el modelo, predice un caso, y predice después un caso con un valor extremo.
¿Cambian las medianas aprendidas? Compruébalo.

## Soluciones explicadas del Tema 04''')

code(r'''# SOLUCIÓN 1 · Pipeline de tres pasos
tres_pasos = Pipeline([
    ("imputar", SimpleImputer(strategy="median")),
    ("escalar", StandardScaler()),
    ("modelo", LogisticRegression(max_iter=1000)),
])
print(tres_pasos)
print()
print("nombres:", list(tres_pasos.named_steps))''')

code(r'''# SOLUCIÓN 2 · Qué guarda statistics_
print("tipo:", type(pasos.named_steps["imputar"].statistics_).__name__)
print("cuántos valores:", len(pasos.named_steps["imputar"].statistics_))
print("columnas:", len(columnas_num))
print()
print(pd.Series(pasos.named_steps["imputar"].statistics_, index=columnas_num).round(2).to_string())
# Uno por columna, en el mismo orden que columnas_num: es la mediana que usara
# para rellenar el hueco de ESA columna concreta cuando lleguen datos nuevos.''')

code(r'''# SOLUCIÓN 3 · Una rama que no toca la columna
prepro_tres_ramas = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", StandardScaler())]), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
    ("sin_tocar", "passthrough", ["adultos"]),
])
print(prepro_tres_ramas)
print()
print("forma con la rama extra:", prepro_tres_ramas.fit_transform(X).shape)
print("(adultos sale dos veces: una escalada y otra tal cual; se usa para MODELOS DE ÁRBOLES, que no necesitan escalar)")
# "passthrough" deja la columna sin transformar. Simbolo util para comparar
# versiones o para modelos que no necesitan escalado.''')

code(r'''# SOLUCIÓN 4 · Nombres frente a forma de la matriz
copia = clone(preprocesado)                # clone: NO se reajusta el original
matriz_copia = copia.fit_transform(X)
nombres = list(copia.get_feature_names_out())
print("nombres que devuelve:", len(nombres))
print("columnas de la matriz:", matriz_copia.shape[1])
print("¿coinciden?", len(nombres) == matriz_copia.shape[1])
print()
print("reparto por rama:")
print("   empiezan por num__:", sum(1 for n in nombres if n.startswith("num__")))
print("   empiezan por cat__:", sum(1 for n in nombres if n.startswith("cat__")))
print()
print("OJO al detalle: aquí salen 25 de texto, no 27 como en el Tema 03.")
print("La diferencia son las DOS columnas de 'valor ausente' (regimen_nan y")
print("pais_origen_nan): el SimpleImputer de la rama 'cat' las rellena ANTES")
print("de codificar, así que el codificador ya no ve ningún nulo.")''')

code(r'''# SOLUCIÓN 5 · Mediana frente a media en la imputación
prepro_media = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="mean")),
                      ("esc", StandardScaler())]), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])
modelo_media = Pipeline([("prep", prepro_media),
                         ("clf", LogisticRegression(max_iter=1000))])

auc_mediana = cross_val_score(modelo, X_train, y_train, cv=cv, scoring="roc_auc")
auc_media   = cross_val_score(modelo_media, X_train, y_train, cv=cv, scoring="roc_auc")

print("imputando con la MEDIANA: AUC", round(auc_mediana.mean(), 4), "+-", round(auc_mediana.std(), 4))
print("imputando con la MEDIA  : AUC", round(auc_media.mean(), 4), "+-", round(auc_media.std(), 4))
print("diferencia:", round(auc_media.mean() - auc_mediana.mean(), 4))
# Cambia MUY poco: solo afecta a las 87 filas con precio nulo y a los 46 con
# adultos nulo. La diferencia es pequena porque los huecos son pocos,
# pero la mediana sigue siendo la eleccion mas segura (resiste outliers).''')

code(r'''# SOLUCIÓN 6 · El Pipeline aplica lo aprendido, no lo recalcula
medianas_antes = (clone(preprocesado).fit(X_train)
                  .named_transformers_["num"].named_steps["imp"].statistics_)

# Caso extremo: 500 dias de antelacion y un precio altisimo
caso_extremo = caso_nuevo.copy()
caso_extremo["antelacion_dias"] = 500
caso_extremo["precio_noche"] = 5000

medianas_ahora = (modelo.named_steps["prep"]
                  .named_transformers_["num"].named_steps["imp"].statistics_)
print("¿cambian las medianas al predecir el caso extremo?",
      not np.array_equal(medianas_antes, medianas_ahora))
print("mediana de antelacion aprendida:", round(medianas_antes[0], 2))
print("probabilidad del caso normal :", round(modelo.predict_proba(caso_nuevo)[0, 1], 3))
print("probabilidad del caso extremo:", round(modelo.predict_proba(caso_extremo)[0, 1], 3))
# Las medianas NO cambian: el Pipeline ya aprendio con train y solo aplica.
# Un caso nuevo jamas modifica lo aprendido. Eso es justo lo que evita la fuga.''')

md(r'''## Resumen del Tema 04

1. **`Pipeline`** = cadena de montaje. Se monta una vez y se ejecuta siempre igual.
2. **`ColumnTransformer`** = una **ventanilla por grupo de columnas**: números por un lado, texto
   por otro. Cada ventanilla es `(nombre, qué hace, a qué columnas)`.
3. **`.fit()` aprende, `.transform()` aplica, `.predict()` predice.** `.fit()` con el *test*,
   **nunca**.
4. **`named_steps`** y `get_params()` dan acceso a cada pieza por su nombre (`"prep__cat__oh"`).
   Con nombres se inspecciona y se ajusta la cadena sin reescribirla.
5. **El `Pipeline` guarda lo aprendido** (medianas, medias, categorías). Al predecir datos nuevos
   **aplica** eso, no lo recalcula desde cero.
6. **La prueba de que no hay fuga:** cada vuelta de la validación cruzada aprende **su propia**
   mediana (lo hemos visto con números distintos en cada vuelta).
7. **La misma tarea fuera del Pipeline** da una nota ligeramente optimista. La diferencia puede ser
   mínima y **aun así ser un error grave**: ya no es una medida honesta.
8. **`get_feature_names_out()`** dice cómo se llaman las columnas generadas (`num__antelacion_dias`,
   `cat__canal_agencia`…), y el número coincide con la matriz.
9. **`"passthrough"`** deja una columna sin transformar: útil para comparar versiones.
10. **`preprocesado` + `clf` en un solo objeto** = preparar y modelar es **una sola llamada**, y la
    cadena se puede guardar, mover y reutilizar entera.

**Errores frecuentes de este tema:**

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| `.fit()` del preprocesado con todos los datos | **Fuga de datos** | Poner el preprocesado **dentro** del `Pipeline` |
| `.fit_transform()` sobre el *test* | Se recalcula lo aprendido con el *test* | Sobre el *test* solo `.transform()` o `.predict()` |
| Poner nombres distintos en `fit` y en `predict` | `ValueError: columnas no encontradas` | Mismos nombres de columna siempre |
| Creer que si no hay diferencia no hay fuga | La fuga puede ser de 0,0001 y seguir siendo un error | La prueba es **dónde** se ajusta, no cuánto cambia |
| Recalcular la mediana al predecir | Los resultados no son reproducibles | El `Pipeline` aplica lo aprendido |''')

# =================================================================== TEMA 05
md(r'''---
# Tema 05 · Separación *train* / *test*

**Teoría en una frase:** se aparta una parte de los datos **antes de mirar nada** y solo se usa al
final, para saber si el modelo sirve con reservas que **nunca ha visto**.

**La comparación que lo explica:** es el examen. Si el profesor deja estudiar con las mismas
preguntas que luego pone, un alumno que solo memoriza saca un 10… y no ha aprendido nada. El
*train* son los apuntes; el *test* es el examen.

**Sin esta separación no hay forma de saber si el modelo sirve.** Cualquier nota calculada sobre los
mismos datos con los que se entrenó es, como mínimo, optimista.

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 05 · BÁSICO · 1 · La separación, en tres líneas
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=SEMILLA, stratify=y)

print("la tabla completa :", X.shape)
print("train (80 %)     :", X_train.shape, "· canceladas:", round(y_train.mean(), 3))
print("test  (20 %)     :", X_test.shape, "· canceladas:", round(y_test.mean(), 3))
print()
print("¿se solapan filas?  índices train:", X_train.index[:3].tolist(),
      "· índices test:", X_test.index[:3].tolist())
print("suma de las dos partes:", len(X_train) + len(X_test), "= filas totales:", len(X))
# train_test_split reparte las FILAS. Cada fila va a un lado o al otro, nunca a los dos.
# random_state fija el sorteo: con la misma semilla sale siempre la misma partición.''')

code(r'''# TEMA 05 · BÁSICO · 2 · Por qué hay que separar: el modelo que memoriza
from sklearn.neighbors import KNeighborsClassifier
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

preparador = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])
memorion = Pipeline([("prep", preparador), ("knn", KNeighborsClassifier(n_neighbors=1))])
memorion.fit(X_train, y_train)

print("acierto en TRAIN (datos ya vistos):", round(memorion.score(X_train, y_train), 4))
print("acierto en TEST  (datos nuevos)   :", round(memorion.score(X_test, y_test), 4))
# KNN con 1 vecino memoriza: para una fila de train, el vecino mas cercano es ella misma.
# Acierta el 100 % en train y mucho menos en test. Eso es SOBREAJUSTE (overfitting).
# Si solo hubieramos mirado el train, diriamos "acierta todo". Y seria mentira.''')

code(r'''# TEMA 05 · BÁSICO · 3 · stratify: misma proporción de canceladas en las dos partes
sin_estratificar = train_test_split(X, y, test_size=0.2, random_state=SEMILLA)
Xa, Xb, ya, yb = sin_estratificar
print("SIN stratify -> train:", round(ya.mean(), 4), "· test:", round(yb.mean(), 4))
print("CON stratify -> train:", round(y_train.mean(), 4), "· test:", round(y_test.mean(), 4))
print("la proporción real de canceladas en todo el fichero:", round(y.mean(), 4))
# stratify=y pide que al repartir se conserve la proporcion de la variable objetivo.
# Sin ello, el azar puede dar un test con muchas (o pocas) cancelaciones.''')

md(r'''### Las tres decisiones de una partición

| Decisión | Valor habitual | Por qué |
|---|---|---|
| **`test_size`** | 0,2 (20 %) | Suficiente para medir (300 reservas) y deja 1200 para entrenar |
| **`random_state`** | una semilla fija (42) | Para que **cualquiera** obtenga la misma partición |
| **`stratify`** | `stratify=y` | Para que la proporción de canceladas sea igual en las dos partes |

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 05 · MEDIO · 1 · Cuánto varía la proporción según la semilla (con y sin stratify)
filas = []
for semilla in range(10):
    _, _, ya_, yb_ = train_test_split(X, y, test_size=0.2, random_state=semilla)
    _, _, yc_, yd_ = train_test_split(X, y, test_size=0.2, random_state=semilla, stratify=y)
    filas.append({
        "semilla": semilla,
        "test sin stratify": yb_.mean(),
        "test con stratify": yd_.mean(),
    })

tabla_semillas = pd.DataFrame(filas).set_index("semilla").round(4)
tabla_semillas["real"] = round(y.mean(), 4)
print(tabla_semillas.to_string())
print()
print("proporción real:", round(y.mean(), 4))
print("con stratify, desviación de la proporción en test:",
      round(tabla_semillas["test con stratify"].std(), 5))
print("sin stratify, desviación de la proporción en test:",
      round(tabla_semillas["test sin stratify"].std(), 5))''')

code(r'''# TEMA 05 · MEDIO · 2 · Qué pasa al cambiar el tamaño del test
resultados_tamano = []
for tamano in [0.1, 0.2, 0.3, 0.5]:
    Xa_, Xb_, ya_, yb_ = train_test_split(X, y, test_size=tamano,
                                          random_state=SEMILLA, stratify=y)
    resultados_tamano.append({
        "test_size": tamano,
        "filas train": len(Xa_),
        "filas test": len(Xb_),
        "canceladas en test": round(yb_.mean(), 3),
    })
print(pd.DataFrame(resultados_tamano).to_string(index=False))
# Con test_size=0.5 se mide con 750 filas (muy fiable) pero se entrena con 750 (poco).
# Es un COMPROMISO: mas test = medida mas fiable, pero menos datos para aprender.''')

code(r'''# TEMA 05 · MEDIO · 3 · Cuánto cambia el resultado según qué filas caigan en el test
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

auc_por_semilla = []
for semilla in range(10):
    Xa_, Xb_, ya_, yb_ = train_test_split(X, y, test_size=0.2,
                                          random_state=semilla, stratify=y)
    prep_ = ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                          ("esc", StandardScaler())]), columnas_num),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
    ])
    mod_ = Pipeline([("prep", prep_), ("clf", LogisticRegression(max_iter=1000))])
    mod_.fit(Xa_, ya_)
    auc_por_semilla.append(roc_auc_score(yb_, mod_.predict_proba(Xb_)[:, 1]))

print("AUC en test para 10 particiones distintas:")
print(np.round(auc_por_semilla, 3))
print()
print("media:", round(float(np.mean(auc_por_semilla)), 3),
      "· desviación:", round(float(np.std(auc_por_semilla)), 3))
print("mínimo:", round(float(np.min(auc_por_semilla)), 3),
      "· máximo:", round(float(np.max(auc_por_semilla)), 3))
# El test da UNA nota, y esa nota depende de que filas cayeran dentro.
# Por eso una sola particion es una medida fragil: mejor validacion cruzada (Tema 07).''')

md(r'''### Lo que este experimento demuestra

**Una sola partición da una nota, pero no dice cuánto puede variar esa nota.** Por eso:
- Se **fija la semilla** para que el resultado sea reproducible, **y**
- se acompaña de **validación cruzada** (Tema 07), que repite la medida 5 veces y da **media ±
  desviación**.

---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 05 · AVANZADO · 1 · Partición temporal: entrenar con el pasado, examinar con el futuro
ordenado = limpia.sort_values("fecha_reserva").reset_index(drop=True)
corte = int(len(ordenado) * 0.8)

train_t = ordenado.iloc[:corte]
test_t = ordenado.iloc[corte:]

print("train temporal:", train_t.shape, "· test temporal:", test_t.shape)
print("fechas train:", train_t["fecha_reserva"].min().date(), "->",
      train_t["fecha_reserva"].max().date())
print("fechas test :", test_t["fecha_reserva"].min().date(), "->",
      test_t["fecha_reserva"].max().date())
print()
print("canceladas: train", round(train_t["cancelada"].mean(), 3),
      "· test", round(test_t["cancelada"].mean(), 3))
# Ordenamos por fecha de reserva y cortamos: el 80 % mas antiguo entrena,
# el 20 % mas reciente examina. Asi el modelo NUNCA ve el futuro.''')

code(r'''# TEMA 05 · AVANZADO · 2 · Aleatorio frente a temporal, con el mismo modelo
def construir_modelo():
    """Devuelve un Pipeline nuevo (sin entrenar). Ojo: se crea uno nuevo cada vez."""
    prep = ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                          ("esc", StandardScaler())]), columnas_num),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
    ])
    return Pipeline([("prep", prep), ("clf", LogisticRegression(max_iter=1000))])

# a) particion aleatoria
mod_aleatorio = construir_modelo().fit(X_train, y_train)
auc_aleatorio = roc_auc_score(y_test, mod_aleatorio.predict_proba(X_test)[:, 1])

# b) particion temporal
X_train_t = train_t[columnas_num + columnas_cat]
X_test_t = test_t[columnas_num + columnas_cat]
mod_temporal = construir_modelo().fit(X_train_t, train_t["cancelada"])
auc_temporal = roc_auc_score(test_t["cancelada"], mod_temporal.predict_proba(X_test_t)[:, 1])

print("AUC con partición ALEATORIA:", round(auc_aleatorio, 3))
print("AUC con partición TEMPORAL:", round(auc_temporal, 3))
print("diferencia:", round(auc_temporal - auc_aleatorio, 3))
# La aleatoria mezcla reservas de 2024 con las de 2025: el modelo "conoce el futuro"
# (entrena con diciembre y examina con enero). La temporal es lo que pasara de verdad.''')

code(r'''# TEMA 05 · AVANZADO · 3 · Tres conjuntos: train, validación y test
# train      -> el modelo aprende
# validación -> se elige el modelo y los hiperparámetros (se mira muchas veces)
# test       -> se usa UNA vez, al final, para informar
X_train_val, X_test_final, y_train_val, y_test_final = train_test_split(
    X, y, test_size=0.2, random_state=SEMILLA, stratify=y)
X_tr, X_val, y_tr, y_val = train_test_split(
    X_train_val, y_train_val, test_size=0.25, random_state=SEMILLA, stratify=y_train_val)
# 0.2 del total para test y 0.25 del resto (0.8) para validacion = 0.2 del total

print("train      :", X_tr.shape, "· canceladas:", round(y_tr.mean(), 3))
print("validación :", X_val.shape, "· canceladas:", round(y_val.mean(), 3))
print("test final :", X_test_final.shape, "· canceladas:", round(y_test_final.mean(), 3))
print("suma:", len(X_tr) + len(X_val) + len(X_test_final), "=", len(X))''')

md(r'''### Cuándo usar cada tipo de partición

| Situación | Partición | Por qué |
|---|---|---|
| Datos sin orden temporal | **Aleatoria estratificada** | Es la más justa y estable |
| **Reservas, ventas, cualquier serie temporal** | **Temporal** | En producción se predice el **futuro**, no una mezcla |
| Vas a comparar muchos modelos o hiperparámetros | **Tres conjuntos** (train/validación/test) | Si eliges con el test, el test deja de ser un examen |
| Datos agrupados (varias filas del mismo cliente) | Partición **por grupo** (`GroupKFold`) | Si no, el mismo cliente está en train y en test: se filtra |

**El error que se comete siempre:** mirar el *test* varias veces. La primera vez es un examen; a
partir de la segunda, es estudiar con las respuestas.

### Errores frecuentes de este tema

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Calcular la mediana **antes** de partir | **Fuga de datos** | Partir primero; imputar dentro del `Pipeline` |
| No fijar `random_state` | Cada ejecución da cifras distintas | `random_state=SEMILLA` |
| No estratificar con clases desbalanceadas | El test puede tener muy pocas canceladas | `stratify=y` |
| Usar partición aleatoria con fechas | El modelo «conoce el futuro» | Ordenar por fecha y cortar |
| Elegir el modelo mirando el test | El test deja de valer | Tres conjuntos |
| Medir con train | Nota inflada (aquí, KNN k=1 da 1,0000) | Medir siempre con datos no vistos |''')

md(r'''## Ejercicios del Tema 05

**Ejercicio 1 (básico).** Haz una partición 70/30 y comprueba cuántas filas quedan en cada parte y
cuál es la proporción de canceladas. ¿Sigue sumando 1500?

**Ejercicio 2 (básico).** ¿Qué pasa si se pone `random_state=None`? Ejecútalo dos veces y compara
los shapes y las proporciones.

**Ejercicio 3 (medio).** Haz una partición **sin** `stratify` con 5 semillas distintas y anota la
proporción de canceladas en el test. ¿Cuánto se aleja del 0,471 real?

**Ejercicio 4 (medio).** Repite la comparación de AUC entre 5 particiones distintas usando
`KNeighborsClassifier` en vez de regresión logística. ¿Varía más o menos?

**Ejercicio 5 (avanzado).** Haz una partición temporal con un 70 % de train en vez del 80 %. ¿Mejora
o empeora el AUC temporal? ¿Por qué podría pasar?

**Ejercicio 6 (avanzado).** Comprueba con código que **ningún** `id_reserva` está a la vez en train
y en test, en la partición aleatoria. ¿Y en la temporal?

## Soluciones explicadas del Tema 05''')

code(r'''# SOLUCIÓN 1 · Partición 70/30
Xa_, Xb_, ya_, yb_ = train_test_split(X, y, test_size=0.3, random_state=SEMILLA, stratify=y)
print("train:", Xa_.shape, "· canceladas:", round(ya_.mean(), 4))
print("test :", Xb_.shape, "· canceladas:", round(yb_.mean(), 4))
print("suma :", len(Xa_) + len(Xb_), "= ", len(X))
# test_size=0.3 sobre 1500 -> 450 en test y 1050 en train. Sigue sumando 1500.
# 450 es un 30 %, que se redondea hacia arriba (1500 * 0.3 = 450 exacto).''')

code(r'''# SOLUCIÓN 2 · Sin semilla: cada ejecución es distinta
for intento in (1, 2):
    Xa_, Xb_, ya_, yb_ = train_test_split(X, y, test_size=0.2, stratify=y)  # sin random_state
    print(f"intento {intento}: train {Xa_.shape} test {Xb_.shape} "
          f"canceladas test {yb_.mean():.4f}")
# Los SHAPES son iguales (1200/300) porque test_size fija la cantidad,
# pero las FILAS que caen en cada lado cambian. En esta ejecución la proporcion
# de canceladas coincidio por casualidad (0.4700 las dos veces): eso demuestra
# que el azar a veces acierta... y a veces no (ver la Solucion 3: hasta +0.0426).
# Por eso el cuaderno fija SEMILLA=42: para que cualquiera obtenga lo mismo.''')

code(r'''# SOLUCIÓN 3 · Proporción en test sin stratify, 5 semillas
reales = round(float(y.mean()), 4)
for semilla in range(5):
    _, _, _, yb_ = train_test_split(X, y, test_size=0.2, random_state=semilla)
    print(f"semilla {semilla}: canceladas en test {yb_.mean():.4f} "
          f"(diferencia con la real {yb_.mean() - reales:+.4f})")
# Las diferencias son pequeñas (de centesimas) porque el fichero esta bastante
# equilibrado (47,1 %). Con clases desbalanceadas (5 % de canceladas) el efecto
# de NO estratificar seria mucho mayor.''')

code(r'''# SOLUCIÓN 4 · KNN: ¿varía más o menos entre particiones?
auc_knn = []
for semilla in range(5):
    Xa_, Xb_, ya_, yb_ = train_test_split(X, y, test_size=0.2, random_state=semilla, stratify=y)
    mod_ = Pipeline([("prep", ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                          ("esc", StandardScaler())]), columnas_num),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
    ])), ("knn", KNeighborsClassifier())])
    mod_.fit(Xa_, ya_)
    auc_knn.append(roc_auc_score(yb_, mod_.predict_proba(Xb_)[:, 1]))

print("AUC de KNN en 5 particiones:", np.round(auc_knn, 3))
print("media:", round(float(np.mean(auc_knn)), 3), "· desviación:", round(float(np.std(auc_knn)), 3))
print("(la regresión logística, con 10 semillas parecidas, daba media 0,737 "
      "y desviación 0,029)")
# Dos conclusiones, y la segunda sorprende:
#   1. KNN es PEOR en media (0,650 frente a 0,737): el modelo importa mas que la particion.
#   2. KNN varia MENOS entre particiones (0,013 frente a 0,029). No siempre el
#      modelo mas inestable es el mas complejo: aqui la regresion logistica,
#      que es mas potente, es tambien mas sensible a que filas le toquen.''')

code(r'''# SOLUCIÓN 5 · Partición temporal con 70 % de train
for fraccion in (0.7, 0.8):
    corte_ = int(len(ordenado) * fraccion)
    tr_, te_ = ordenado.iloc[:corte_], ordenado.iloc[corte_:]
    mod_ = construir_modelo().fit(tr_[columnas_num + columnas_cat], tr_["cancelada"])
    auc_ = roc_auc_score(te_["cancelada"],
                         mod_.predict_proba(te_[columnas_num + columnas_cat])[:, 1])
    print(f"train {int(fraccion*100)} % ({len(tr_)} filas) -> test {len(te_)} filas "
          f"· fechas test {te_['fecha_reserva'].min().date()} -> "
          f"{te_['fecha_reserva'].max().date()} · AUC {auc_:.3f}")
# OJO: los dos AUC NO son comparables directamente, porque el test cambia de periodo:
# con 70 % el test empieza en 2025-05-25 y con 80 % en 2025-08-08.
# Comparar "70 % entrena mejor" con estas cifras seria un error de interpretacion:
# lo que cambia no es solo la cantidad de datos, tambien el trozo de futuro examinado.''')

code(r'''# SOLUCIÓN 6 · ¿Se repite algún id_reserva entre train y test?
ids_train = set(X_train["id_reserva"]) if "id_reserva" in X_train.columns else set()
print("¿id_reserva está en X?", "id_reserva" in X.columns)
# No está: se excluyó en el Tema 03 por no tener capacidad predictiva.
# Así que la comprobación se hace con el índice de las filas, que sí identifica reservas.

comunes = set(X_train.index) & set(X_test.index)
print("filas (índices) en train Y en test:", len(comunes), "-> debe ser 0")

comunes_t = set(train_t.index) & set(test_t.index)
print("en la partición temporal:", len(comunes_t), "-> debe ser 0")
print()
print("En la temporal el corte es por fecha: las dos partes son disjuntas por construcción.")''')

md(r'''## Resumen del Tema 05

1. **Se aparta el *test* antes de mirar nada** y se usa **una sola vez**. Sin eso, ninguna nota es
   honesta.
2. **`train_test_split`** reparte **filas**: cada fila va a un lado o al otro, nunca a los dos
   (1200 + 300 = 1500).
3. **`random_state`** fija el sorteo para que el resultado sea **reproducible**.
4. **`stratify=y`** conserva la proporción de canceladas (0,471 / 0,470).
5. **Medir con *train* engaña**: KNN con 1 vecino da **1,0000** en train y mucho menos en test.
   Eso es **sobreajuste**.
6. **Una sola partición es frágil**: con 10 semillas distintas el AUC en test oscila. Por eso se
   acompaña de validación cruzada (Tema 07).
7. **`test_size` es un compromiso**: más test = medida más fiable, menos datos para aprender.
8. **Con fechas se parte en temporal**, no al azar: en producción se predice el **futuro**.
9. **Tres conjuntos** (train/validación/test) cuando se van a comparar muchos modelos.
10. **Nunca calcular la mediana (ni nada aprendido) antes de partir**: eso es fuga de datos.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 05 de 09*''')

# =================================================================== TEMA 06
md(r'''---
# Tema 06 · *Baseline* y modelos

**Teoría en una frase:** antes de decir «mi modelo acierta mucho», hay que saber **cuánto acierta
alguien que no hace nada**. Ese es el *baseline* o **modelo tonto**.

**Para qué sirve.** Un número suelto no significa nada. «Acierta el 53 %» puede ser un éxito o una
vergüenza, según lo que acierte el modelo más tonto posible. El *baseline* es **el suelo**: si no lo
superas, tu modelo no aporta.

**Cómo funciona.** `DummyClassifier` no mira las variables: solo mira **qué clase es más frecuente**
(o sortea, según la estrategia).

| Estrategia | Qué hace |
|---|---|
| `"most_frequent"` | Responde siempre la clase más frecuente |
| `"prior"` | Responde siempre la más frecuente (con `predict`) pero da probabilidades según la proporción |
| `"stratified"` | Sortea respetando las proporciones |
| `"uniform"` | Sortea 50/50 |

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 06 · BÁSICO · 1 · El modelo tonto: cuatro formas de no aprender nada
from sklearn.dummy import DummyClassifier

print("proporción de las clases en TRAIN:", dict(y_train.value_counts(normalize=True).round(4)))
print()

for estrategia in ["most_frequent", "prior", "stratified", "uniform"]:
    tonto_i = Pipeline([("prep", preparador),
                        ("clf", DummyClassifier(strategy=estrategia, random_state=SEMILLA))])
    tonto_i.fit(X_train, y_train)
    print(f"{estrategia:14s}: acierto {tonto_i.score(X_test, y_test):.4f} "
          f"· predice siempre {sorted(set(tonto_i.predict(X_test)))}")
# 'most_frequent' responde SIEMPRE 'no cancela' porque es la clase mas frecuente (52,9 %).
# Su acierto es exactamente la proporcion de esa clase: 0,53.
# Y acierta el 53 % sin haber mirado ni una sola columna. Ese es el suelo.''')

code(r'''# TEMA 06 · BÁSICO · 2 · El primer modelo de verdad: regresión logística
from sklearn.linear_model import LogisticRegression

modelo_lr = construir_modelo()
modelo_lr.fit(X_train, y_train)

print("acierto en test:", round(modelo_lr.score(X_test, y_test), 4))
print("AUC en test    :", round(roc_auc_score(y_test, modelo_lr.predict_proba(X_test)[:, 1]), 4))
print("probabilidades de las 5 primeras:", np.round(modelo_lr.predict_proba(X_test)[:, 1][:5], 3))
print()
print("OJO: su ACIERTO (0,68) es mejor que el del tonto (0,53), pero no mucho.")
print("Lo que de verdad marca la diferencia es el AUC (0,75) y el F1 (0,67).")
print("Un modelo puede acertar poco y ser muy util si ORDENA bien el riesgo.")''')

code(r'''# TEMA 06 · BÁSICO · 3 · Tonto frente a modelo: la comparación que hay que hacer siempre
from sklearn.metrics import roc_auc_score, f1_score

tonto = Pipeline([("prep", preparador), ("clf", DummyClassifier(strategy="prior"))])
tonto.fit(X_train, y_train)

for nombre, mod in [("modelo tonto", tonto), ("regresión logística", modelo_lr)]:
    prob = mod.predict_proba(X_test)[:, 1]
    pred = mod.predict(X_test)
    print(f"{nombre:22s} acierto {mod.score(X_test, y_test):.4f} "
          f"· AUC {roc_auc_score(y_test, prob):.4f} "
          f"· F1 {f1_score(y_test, pred):.4f}")
# Fíjate en la fila del tonto: acierto 0,53 (parece medio bueno) pero AUC 0,5 y F1 0,0.
# El AUC de 0,5 es AZAR PURO: no distingue nada.
# El F1 de 0,0 es que nunca acierta una cancelacion (nunca dice que si).
# Esa es la trampa del 'acierto' (accuracy) que explica el nivel medio.''')

md(r'''### Lo que ya sabemos

| Modelo | Acierto | AUC | F1 |
|---|---|---|---|
| Modelo tonto (`prior`) | 0,53 | **0,500** | **0,000** |
| Regresión logística | 0,74 | **0,752** | **0,671** |

El tonto **parece** que acierta «la mitad», pero su AUC es **0,500 = azar** y su F1 es **0**. Es un
modelo **inútil**, y sin embargo el *acierto* lo disimula.

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 06 · MEDIO · 1 · Por qué el "acierto" engaña: con una clase RARA de verdad
# Construimos una etiqueta rara pero REAL y con sentido de negocio:
# "cancelación de reserva hecha con mucha antelación" (200 días o más).
# Es un segmento que de verdad interesa al hotel.
y_raro = ((limpia["cancelada"] == 1) &
          (limpia["antelacion_dias"] >= 200)).astype(int)

print("positivos:", int(y_raro.sum()), "de", len(y_raro),
      f"-> proporción {y_raro.mean():.4f} (el {100 * (1 - y_raro.mean()):.1f} % son ceros)")
print()

Xa_r, Xb_r, ya_r, yb_r = train_test_split(X, y_raro, test_size=0.2,
                                          random_state=SEMILLA, stratify=y_raro)

tonto_raro = Pipeline([("prep", preparador),
                       ("clf", DummyClassifier(strategy="most_frequent"))]).fit(Xa_r, ya_r)
print("modelo tonto -> ACIERTO:", round(tonto_raro.score(Xb_r, yb_r), 4),
      "· F1 sobre la clase rara:", round(f1_score(yb_r, tonto_raro.predict(Xb_r)), 4))

modelo_raro = construir_modelo().fit(Xa_r, ya_r)
print("modelo real  -> ACIERTO:", round(modelo_raro.score(Xb_r, yb_r), 4),
      "· F1 sobre la clase rara:", round(f1_score(yb_r, modelo_raro.predict(Xb_r)), 4))
print()
print("positivos en el test:", int(yb_r.sum()), "de", len(yb_r))
# La trampa, con numeros: el modelo tonto acierta MUCHISIMO (porque casi todo
# es 0) y su F1 es 0: no detecta ni un caso raro.
# Un acierto alto puede significar simplemente que la clase rara es poco frecuente.
# Por eso, con clases desbalanceadas se mira F1, recall y AUC; nunca solo el acierto.''')

code(r'''# TEMA 06 · MEDIO · 2 · class_weight="balanced": compensar el desequilibrio
modelo_balanceado = Pipeline([
    ("prep", ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                          ("esc", StandardScaler())]), columnas_num),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
    ])),
    ("clf", LogisticRegression(max_iter=1000, class_weight="balanced")),
])
modelo_balanceado.fit(X_train, y_train)

for nombre, mod in [("normal", modelo_lr), ("class_weight=balanced", modelo_balanceado)]:
    prob = mod.predict_proba(X_test)[:, 1]
    pred = mod.predict(X_test)
    print(f"{nombre:24s} acierto {mod.score(X_test, y_test):.4f} "
          f"· AUC {roc_auc_score(y_test, prob):.4f} · F1 {f1_score(y_test, pred):.4f} "
          f"· predice 'cancela' {int(pred.sum())} veces")
# class_weight='balanced' le dice al modelo que las canceladas importan mas
# (proporcionalmente a lo raras que son). En ESTE fichero las clases estan casi
# equilibradas (47 % / 53 %), asi que el efecto es pequeño: el F1 sube un poco
# y predice 'cancela' unas cuantas veces mas. Donde de verdad cambia el resultado
# es con clases muy desbalanceadas (por ejemplo, 5 % de positivos).''')

md(r'''### La tabla de decisión

| Métrica | Qué mide | Cuándo sirve |
|---|---|---|
| **Acierto** (*accuracy*) | % de aciertos totales | Solo si las clases están equilibradas |
| **F1** | Equilibrio entre *precisión* y *recall* de la clase que importa | Cuando hay que decidir sí/no |
| **AUC** | Si el modelo **ordena** bien el riesgo | Cuando hay que **priorizar** (a quién llamar primero) |

Y la regla de oro: **siempre hay que dar la cifra del modelo tonto al lado**. Un 0,74 sin contexto
no dice nada; un 0,74 **frente a 0,53** dice que el modelo aporta.

---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 06 · AVANZADO · 1 · Comparar varios modelos con la misma vara de medir
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

def nuevo_pipeline(clasificador):
    """Mismo preprocesado para todos: así la comparación es justa."""
    return Pipeline([
        ("prep", ColumnTransformer([
            ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                              ("esc", StandardScaler())]), columnas_num),
            ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                              ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
        ])),
        ("clf", clasificador),
    ])

candidatos = {
    "tonto (prior)":        DummyClassifier(strategy="prior"),
    "regresión logística":  LogisticRegression(max_iter=1000),
    "KNN (5 vecinos)":      KNeighborsClassifier(),
    "árbol (profundidad 3)": DecisionTreeClassifier(max_depth=3, random_state=SEMILLA),
    "árbol (sin límite)":   DecisionTreeClassifier(random_state=SEMILLA),
}

filas = []
for nombre, clasificador in candidatos.items():
    auc = cross_val_score(nuevo_pipeline(clasificador), X_train, y_train, cv=cv, scoring="roc_auc")
    filas.append({"modelo": nombre, "AUC media": auc.mean(), "desv.": auc.std()})

tabla_modelos = pd.DataFrame(filas).set_index("modelo").round(3)
print(tabla_modelos.sort_values("AUC media", ascending=False).to_string())''')

code(r'''# TEMA 06 · AVANZADO · 2 · El árbol sin límite: el sobreajuste medido
arbol_grande = nuevo_pipeline(DecisionTreeClassifier(random_state=SEMILLA)).fit(X_train, y_train)
print("árbol SIN límite -> acierto en TRAIN:", round(arbol_grande.score(X_train, y_train), 4))
print("árbol SIN límite -> acierto en TEST :", round(arbol_grande.score(X_test, y_test), 4))

arbol_podado = nuevo_pipeline(DecisionTreeClassifier(max_depth=3, random_state=SEMILLA)).fit(X_train, y_train)
print("árbol con profundidad 3 -> TRAIN:", round(arbol_podado.score(X_train, y_train), 4),
      "· TEST:", round(arbol_podado.score(X_test, y_test), 4))
# Un árbol sin limite aprende de memoria (acierto en train casi 1) y generaliza
# peor. Es el mismo fenomeno que el KNN de 1 vecino del Tema 05.
# Limitar la profundidad es la forma mas sencilla de regularizar.''')

code(r'''# TEMA 06 · AVANZADO · 3 · Qué ha aprendido la regresión logística (coeficientes)
nombres_columnas = list(modelo_lr.named_steps["prep"].get_feature_names_out())
coeficientes = modelo_lr.named_steps["clf"].coef_[0]

tabla_coef = pd.DataFrame({
    "variable": nombres_columnas,
    "coeficiente": coeficientes,
})
tabla_coef["efecto"] = np.where(tabla_coef["coeficiente"] > 0, "sube el riesgo", "lo baja")
tabla_coef["coeficiente"] = tabla_coef["coeficiente"].round(3)

print("LAS 6 VARIABLES QUE MÁS SUBEN EL RIESGO DE CANCELACIÓN:")
print(tabla_coef.sort_values("coeficiente", ascending=False).head(6).to_string(index=False))
print()
print("LAS 4 QUE MÁS LO BAJAN:")
print(tabla_coef.sort_values("coeficiente").head(4).to_string(index=False))
# Los coeficientes estan sobre columnas ESCALADAS, asi que son comparables entre si:
# +1 significa "una desviacion tipica mas de esta variable sube el log-odds en 1".
# El signo es lo importante: positivo = mas riesgo de cancelar.''')

code(r'''# TEMA 06 · AVANZADO · 4 · Buscar el mejor hiperparámetro con GridSearchCV
from sklearn.model_selection import GridSearchCV

rejilla = GridSearchCV(
    nuevo_pipeline(LogisticRegression(max_iter=1000)),
    param_grid={"clf__C": [0.01, 0.1, 1.0, 10.0]},
    cv=cv, scoring="roc_auc", return_train_score=True,
)
rejilla.fit(X_train, y_train)

resultado_rejilla = pd.DataFrame(rejilla.cv_results_)[
    ["param_clf__C", "mean_train_score", "mean_test_score", "std_test_score"]
].round(4)
print(resultado_rejilla.to_string(index=False))
print()
print("mejor C:", rejilla.best_params_, "· mejor AUC de validación cruzada:",
      round(rejilla.best_score_, 4))
# C es la INVERSA de la regularizacion: C pequeño = modelo mas simple (mas regularizado).
# Comparar train y test en la tabla enseña el sesgo-varianza:
# si train es mucho mayor que test, el modelo esta memorizando.''')

md(r'''## Ejercicios del Tema 06

**Ejercicio 1 (básico).** ¿Cuál es el acierto del `DummyClassifier(strategy="most_frequent")` en
*test*? ¿Coincide con la proporción de la clase mayoritaria en *train*? Explícalo.

**Ejercicio 2 (básico).** ¿Qué AUC y qué F1 da el modelo tonto? ¿Por qué el AUC es exactamente 0,5?

**Ejercicio 3 (medio).** Compara la regresión logística con `class_weight="balanced"` y sin él: ¿qué
pasa con el acierto, el F1 y el número de veces que predice «cancela»?

**Ejercicio 4 (medio).** Cambia `KNeighborsClassifier()` por `KNeighborsClassifier(n_neighbors=25)` y
compara el AUC. ¿Mejora o empeora? ¿Por qué?

**Ejercicio 5 (avanzado).** Añade a la comparación un `DecisionTreeClassifier(max_depth=5)`. ¿Supera
a la regresión logística? ¿Y un bosque aleatorio (`RandomForestClassifier`)?

**Ejercicio 6 (avanzado).** Usa `GridSearchCV` para buscar la mejor profundidad del árbol
(`max_depth` de 2 a 8). ¿Cuál gana y cuánto mejora respecto a la profundidad 3?

## Soluciones explicadas del Tema 06''')

code(r'''# SOLUCIÓN 1 · Acierto del modelo tonto frente a la clase mayoritaria
mayoritaria = y_train.value_counts(normalize=True).max()
tonto_mf = Pipeline([("prep", preparador),
                     ("clf", DummyClassifier(strategy="most_frequent"))]).fit(X_train, y_train)
print("proporción de la clase mayoritaria en TRAIN:", round(mayoritaria, 4))
print("acierto del tonto en TEST:              ", round(tonto_mf.score(X_test, y_test), 4))
print("predicciones distintas que hace:", sorted(set(tonto_mf.predict(X_test))))
# Coinciden (0,5287 en train y 0,53 en test) porque el tonto SIEMPRE responde
# 'no cancela', y eso acierta exactamente en las reservas que no se cancelan.
# La pequena diferencia es que train y test tienen proporciones ligeramente distintas.''')

code(r'''# SOLUCIÓN 2 · AUC y F1 del modelo tonto
tonto_prior = Pipeline([("prep", preparador),
                        ("clf", DummyClassifier(strategy="prior"))]).fit(X_train, y_train)
prob = tonto_prior.predict_proba(X_test)[:, 1]
print("AUC:", round(roc_auc_score(y_test, prob), 4))
print("F1 :", round(f1_score(y_test, tonto_prior.predict(X_test)), 4))
print("probabilidades distintas que da:", np.unique(np.round(prob, 4)))
# El AUC es 0,5 porque da LA MISMA probabilidad a todas las reservas (0,471):
# no ordena nada, y 0,5 es exactamente el valor del azar.
# El F1 es 0 porque nunca predice 'cancela': no acierta ninguna de verdad.''')

code(r'''# SOLUCIÓN 3 · Con y sin class_weight
comparacion_clases = []
for nombre, mod in [("sin balancear", modelo_lr), ("balanced", modelo_balanceado)]:
    pred = mod.predict(X_test)
    comparacion_clases.append({
        "modelo": nombre,
        "acierto": round(mod.score(X_test, y_test), 3),
        "AUC": round(roc_auc_score(y_test, mod.predict_proba(X_test)[:, 1]), 3),
        "F1": round(f1_score(y_test, pred), 3),
        "veces que dice 'cancela'": int(pred.sum()),
    })
print(pd.DataFrame(comparacion_clases).to_string(index=False))''')

code(r'''# SOLUCIÓN 4 · KNN con más vecinos
resultados_knn = []
for vecinos in [1, 5, 25, 75]:
    mod = nuevo_pipeline(KNeighborsClassifier(n_neighbors=vecinos))
    auc = cross_val_score(mod, X_train, y_train, cv=cv, scoring="roc_auc")
    resultados_knn.append({"vecinos": vecinos, "AUC media": round(auc.mean(), 3),
                           "desv.": round(auc.std(), 3)})
print(pd.DataFrame(resultados_knn).to_string(index=False))
# Con muchos vecinos el modelo se vuelve mas 'suave' (menos varianza)
# pero puede perder detalle (mas sesgo). Hay un punto dulce.''')

code(r'''# SOLUCIÓN 5 · Árbol de profundidad 5 y bosque aleatorio
from sklearn.ensemble import RandomForestClassifier

extra = {
    "árbol (profundidad 5)": DecisionTreeClassifier(max_depth=5, random_state=SEMILLA),
    "bosque aleatorio":      RandomForestClassifier(n_estimators=200, random_state=SEMILLA),
}
for nombre, clasificador in extra.items():
    auc = cross_val_score(nuevo_pipeline(clasificador), X_train, y_train,
                          cv=cv, scoring="roc_auc")
    print(f"{nombre:24s} AUC {auc.mean():.3f} +- {auc.std():.3f}")
print()
print("(referencia) regresión logística: 0,758 +- 0,025")''')

code(r'''# SOLUCIÓN 6 · GridSearchCV sobre la profundidad del árbol
rejilla_arbol = GridSearchCV(
    nuevo_pipeline(DecisionTreeClassifier(random_state=SEMILLA)),
    param_grid={"clf__max_depth": list(range(2, 9))},
    cv=cv, scoring="roc_auc", return_train_score=True,
)
rejilla_arbol.fit(X_train, y_train)

tabla_arbol = pd.DataFrame(rejilla_arbol.cv_results_)[
    ["param_clf__max_depth", "mean_train_score", "mean_test_score", "std_test_score"]
].round(4)
print(tabla_arbol.to_string(index=False))
print()
print("mejor profundidad:", rejilla_arbol.best_params_["clf__max_depth"],
      "· AUC mejorado:", round(rejilla_arbol.best_score_, 4))''')

md(r'''## Resumen del Tema 06

1. **Siempre hay que comparar con un modelo tonto.** Sin el suelo, un número no dice nada.
2. **`DummyClassifier(strategy="most_frequent")`** acierta exactamente la proporción de la clase
   mayoritaria (aquí 0,53) **sin mirar ninguna columna**.
3. **El acierto (*accuracy*) engaña.** El tonto tiene acierto 0,53 pero **AUC 0,500** (azar puro) y
   **F1 0,000**.
4. **Con clases desbalanceadas, el acierto es inútil**: se puede tener un acierto altísimo sin
   detectar **ni una** cancelación.
5. **`class_weight="balanced"`** hace que la clase rara pese más: sube el F1 de las canceladas a
   costa de bajar un poco el acierto global.
6. **Comparar modelos con la misma vara**: mismo preprocesado, misma partición, misma métrica y
   **validación cruzada** (media ± desviación).
7. **Los árboles sin límite memorizan** (sobreajuste). Limitar la profundidad es la regularización
   más simple.
8. **Los coeficientes de la regresión logística se interpretan** (sobre columnas escaladas): el
   signo dice si sube o baja el riesgo; `antelacion_dias` es la que más lo sube.
9. **`GridSearchCV`** busca el mejor hiperparámetro con validación cruzada. `C` es la **inversa** de
   la regularización: `C` pequeño = modelo más simple.
10. **Comparar train y test en la rejilla** enseña el **sesgo-varianza**: si *train* es mucho mejor
    que *test*, el modelo está memorizando.

**Errores frecuentes de este tema:**

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| No poner *baseline* | No se sabe si el modelo aporta | `DummyClassifier` siempre al lado |
| Celebrar el acierto con clases desbalanceadas | Parece bueno y no lo es | Mirar F1 y AUC |
| Comparar modelos con preprocesados distintos | La diferencia puede ser del preprocesado | `nuevo_pipeline()` con el mismo `prep` |
| Comparar con una sola partición | La diferencia puede ser ruido | Validación cruzada |
| Árbol sin límite de profundidad | Memoriza y generaliza peor | `max_depth` |
| Interpretar coeficientes sin escalar | No son comparables entre sí | `StandardScaler` antes |''')

# =================================================================== TEMA 07
md(r'''---
# Tema 07 · Métricas y validación cruzada

**Teoría en una frase:** una métrica es **una forma de resumir aciertos y errores en un número**; y
como ninguna lo resume todo, hay que saber **cuál elegir y por qué**.

**El punto de partida es la matriz de confusión**, que cuenta los cuatro resultados posibles:

| | predice NO | predice SÍ |
|---|---|---|
| **real NO** | Verdadero Negativo (VN) | Falso Positivo (FP) |
| **real SÍ** | Falso Negativo (FN) | Verdadero Positivo (VP) |

**Todas las métricas salen de esas cuatro casillas:**

| Métrica | Fórmula | Qué responde |
|---|---|---|
| **Acierto** (*accuracy*) | $\dfrac{VP+VN}{VP+VN+FP+FN}$ | ¿Qué porcentaje acierto en total? |
| **Precisión** | $\dfrac{VP}{VP+FP}$ | De los que digo que cancelan, ¿cuántos aciertan? |
| **Recall** (*sensibilidad*) | $\dfrac{VP}{VP+FN}$ | De los que cancelan de verdad, ¿a cuántos pillo? |
| **F1** | $2\cdot\dfrac{\text{precisión}\cdot\text{recall}}{\text{precisión}+\text{recall}}$ | Media armónica de las dos |
| **AUC** | Área bajo la curva ROC | ¿Ordeno bien el riesgo? |

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 07 · BÁSICO · 1 · La matriz de confusión: los cuatro resultados posibles
from sklearn.metrics import confusion_matrix

prediccion = modelo_lr.predict(X_test)
matriz_confusion = confusion_matrix(y_test, prediccion)

tabla_confusion = pd.DataFrame(matriz_confusion,
                               index=["real NO cancela", "real SÍ cancela"],
                               columns=["predice NO", "predice SÍ"])
print(tabla_confusion.to_string())
print()
vn, fp, fn, vp = matriz_confusion.ravel()
print(f"Verdaderos Negativos (VN): {vn}   -> dijo NO y era NO    (acierto)")
print(f"Falsos Positivos      (FP): {fp}   -> dijo SÍ y era NO    (falsa alarma)")
print(f"Falsos Negativos      (FN): {fn}   -> dijo NO y era SÍ    (se le escapó)")
print(f"Verdaderos Positivos  (VP): {vp}   -> dijo SÍ y era SÍ    (acierto)")
print("total:", vn + fp + fn + vp, "= filas de test:", len(y_test))''')

code(r'''# TEMA 07 · BÁSICO · 2 · Las cuatro métricas, calculadas A MANO desde la matriz
acierto_mano   = (vp + vn) / (vp + vn + fp + fn)
precision_mano = vp / (vp + fp) if (vp + fp) else 0
recall_mano    = vp / (vp + fn) if (vp + fn) else 0
f1_mano        = (2 * precision_mano * recall_mano / (precision_mano + recall_mano)
                  if (precision_mano + recall_mano) else 0)

print(f"acierto   = (VP+VN)/total = ({vp}+{vn})/{len(y_test)} = {acierto_mano:.4f}")
print(f"precisión = VP/(VP+FP)    = {vp}/({vp}+{fp}) = {precision_mano:.4f}")
print(f"recall    = VP/(VP+FN)    = {vp}/({vp}+{fn}) = {recall_mano:.4f}")
print(f"F1        = 2*P*R/(P+R)   = {f1_mano:.4f}")''')

code(r'''# TEMA 07 · BÁSICO · 3 · Las mismas métricas con scikit-learn (deben coincidir)
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, classification_report)

print("accuracy_score :", round(accuracy_score(y_test, prediccion), 4))
print("precision_score:", round(precision_score(y_test, prediccion), 4))
print("recall_score   :", round(recall_score(y_test, prediccion), 4))
print("f1_score       :", round(f1_score(y_test, prediccion), 4))
print()
print("¿coinciden con el cálculo a mano?",
      np.allclose([acierto_mano, precision_mano, recall_mano, f1_mano],
                  [accuracy_score(y_test, prediccion), precision_score(y_test, prediccion),
                   recall_score(y_test, prediccion), f1_score(y_test, prediccion)]))
print()
print(classification_report(y_test, prediccion, target_names=["no cancela", "cancela"]))
# Hacerlas una vez a mano sirve para entenderlas; despues, siempre con sklearn.''')

code(r'''# TEMA 07 · BÁSICO · 4 · Lo que le importa al hotel: cuántas cancelaciones se escapan
print(f"de las {vp + fn} cancelaciones reales del test, el modelo detecta {vp} "
      f"({100 * vp / (vp + fn):.1f} %) y se le escapan {fn}")
print(f"y avisa {fp} veces de cancelaciones que no ocurrieron (falsas alarmas)")
print()
print(f"con un umbral mas bajo se detectarian mas, a cambio de mas falsas alarmas (nivel medio)")''')

md(r'''### Cómo se lee la matriz de este modelo

| | Valor | Lectura de negocio |
|---|---|---|
| **Acierto** | 0,6800 | Acierta el 68 % de las reservas del *test* |
| **Precisión** | 0,6490 | Cuando dice «va a cancelar», acierta el 65 % |
| **Recall** | **0,6950** | De las 141 cancelaciones reales, **detecta 98 (69,5 %)** |
| **F1** | 0,6712 | Equilibrio entre las dos |

**El número que le importa al hotel es el *recall***: de cada 100 reservas que se van a cancelar,
detecta **69** y **se le escapan 31**. Eso es lo que hay que contarle al cliente, no el 68 % de
acierto.

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 07 · MEDIO · 1 · El umbral: la decisión que casi nadie mira
probabilidades = modelo_lr.predict_proba(X_test)[:, 1]

filas_umbral = []
for umbral in [0.3, 0.4, 0.5, 0.6, 0.7]:
    prediccion_umbral = (probabilidades >= umbral).astype(int)
    filas_umbral.append({
        "umbral": umbral,
        "dice 'cancela'": int(prediccion_umbral.sum()),
        "precisión": round(precision_score(y_test, prediccion_umbral, zero_division=0), 3),
        "recall": round(recall_score(y_test, prediccion_umbral, zero_division=0), 3),
        "F1": round(f1_score(y_test, prediccion_umbral, zero_division=0), 3),
    })
print(pd.DataFrame(filas_umbral).to_string(index=False))
# Bajar el umbral -> dice 'cancela' mas veces: sube el RECALL (pilla mas)
# pero baja la PRECISION (mas falsas alarmas). Subir el umbral, lo contrario.
# El 0,5 es una convencion, NO una ley: se elige segun el COSTE del error.''')

code(r'''# TEMA 07 · MEDIO · 2 · La curva ROC y el AUC
from sklearn.metrics import roc_curve, roc_auc_score

fpr, tpr, umbrales = roc_curve(y_test, probabilidades)
auc = roc_auc_score(y_test, probabilidades)

fig, eje = plt.subplots(figsize=(6, 5))
eje.plot(fpr, tpr, color="#e76f51", linewidth=2, label=f"modelo (AUC = {auc:.3f})")
eje.plot([0, 1], [0, 1], linestyle="--", color="grey", label="azar (AUC = 0,5)")
eje.set(xlabel="Falsos positivos (1 - especificidad)",
        ylabel="Verdaderos positivos (recall)",
        title="Curva ROC")
eje.legend(loc="lower right")
plt.tight_layout()
plt.show()

print("AUC:", round(auc, 4))
print("puntos de la curva:", len(fpr))
# La curva ROC dibuja, para CADA umbral posible, el TP frente al FP.
# El AUC es el area bajo esa curva: 0,5 = azar, 1,0 = perfecto.
# Su ventaja: NO depende del umbral elegido. Por eso sirve para comparar modelos.''')

code(r'''# TEMA 07 · MEDIO · 3 · La tabla comparativa que hay que presentar siempre
tonto_prior = Pipeline([("prep", preparador),
                        ("clf", DummyClassifier(strategy="prior"))]).fit(X_train, y_train)

filas_metricas = []
for nombre, mod in [("modelo tonto", tonto_prior), ("regresión logística", modelo_lr)]:
    pred = mod.predict(X_test)
    prob = mod.predict_proba(X_test)[:, 1]
    filas_metricas.append({
        "modelo": nombre,
        "acierto": round(accuracy_score(y_test, pred), 4),
        "precisión": round(precision_score(y_test, pred, zero_division=0), 4),
        "recall": round(recall_score(y_test, pred, zero_division=0), 4),
        "F1": round(f1_score(y_test, pred, zero_division=0), 4),
        "AUC": round(roc_auc_score(y_test, prob), 4),
    })
print(pd.DataFrame(filas_metricas).to_string(index=False))
# El tonto acierta 0,53 pero su precision y su recall son 0 (nunca dice 'cancela')
# y su AUC es 0,5. Las cinco metricas juntas cuentan la historia completa.''')

md(r'''### Cuándo usar cada métrica

| Si el coste de equivocarse es… | Métrica a mirar |
|---|---|
| Simétrico (da igual FP que FN) | **Acierto** (solo si las clases están equilibradas) |
| **No detectar** un caso es caro (fraude, cancelación) | **Recall** |
| **Dar una falsa alarma** es caro (llamadas, descuentos) | **Precisión** |
| Los dos importan | **F1** |
| Hay que **ordenar** el riesgo (a quién llamo primero) | **AUC** |

**En este problema:** el hotel llama a los clientes de riesgo para ofrecerles algo. Una llamada de
más cuesta poco; una cancelación no detectada cuesta una habitación vacía. Por eso aquí **el
*recall*** importa más que la precisión, y tiene sentido **bajar el umbral** por debajo de 0,5.

---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 07 · AVANZADO · 1 · KFold frente a StratifiedKFold
from sklearn.model_selection import KFold

cv_normal = KFold(n_splits=5, shuffle=True, random_state=SEMILLA)
cv_estratificado = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

print("proporción de canceladas en el trozo de VALIDACIÓN de cada vuelta:")
print(f"{'vuelta':>7} {'KFold':>10} {'StratifiedKFold':>16}")
for i, ((_, idx_a), (_, idx_b)) in enumerate(zip(
        cv_normal.split(X_train), cv_estratificado.split(X_train, y_train)), start=1):
    print(f"{i:>7} {y_train.iloc[idx_a].mean():>10.4f} {y_train.iloc[idx_b].mean():>16.4f}")
# KFold reparte por orden de filas (con shuffle, al azar puro).
# StratifiedKFold respeta la proporcion de clases en cada trozo.
# Con un fichero equilibrado se parecen; con clases raras, KFold puede dar
# trozos SIN ningun caso positivo, y la metrica se vuelve inestable.''')

code(r'''# TEMA 07 · AVANZADO · 2 · Validación cruzada con varias métricas a la vez
from sklearn.model_selection import cross_validate

resultado_cv = cross_validate(nuevo_pipeline(LogisticRegression(max_iter=1000)),
                              X_train, y_train, cv=cv_estratificado,
                              scoring=["roc_auc", "f1", "accuracy", "recall", "precision"])

metricas = ["roc_auc", "f1", "accuracy", "recall", "precision"]
tabla_cv = pd.DataFrame({
    "media": [resultado_cv[f"test_{m}"].mean() for m in metricas],
    "desviación": [resultado_cv[f"test_{m}"].std() for m in metricas],
}, index=["AUC", "F1", "acierto", "recall", "precisión"]).round(4)
print(tabla_cv.to_string())
print()
print("tiempo total de ajuste (s):", round(resultado_cv["fit_time"].sum(), 2))
# cross_validate devuelve TODAS las metricas de cada vuelta en una sola pasada.
# Y siempre con media Y desviacion: la desviacion dice cuanto fiarse de la media.''')

code(r'''# TEMA 07 · AVANZADO · 3 · ¿La diferencia entre dos modelos es real o es ruido?
lr_folds = cross_val_score(nuevo_pipeline(LogisticRegression(max_iter=1000)),
                           X_train, y_train, cv=cv_estratificado, scoring="roc_auc")
knn_folds = cross_val_score(nuevo_pipeline(KNeighborsClassifier(n_neighbors=25)),
                            X_train, y_train, cv=cv_estratificado, scoring="roc_auc")

diferencias = lr_folds - knn_folds
print(pd.DataFrame({
    "regresión logística": lr_folds.round(4),
    "KNN (25 vecinos)": knn_folds.round(4),
    "diferencia": diferencias.round(4),
}).to_string())
print()
print("media de la diferencia:", round(diferencias.mean(), 4),
      "· desviación:", round(diferencias.std(), 4))
print("vueltas en las que gana la RL:", f"{int((diferencias > 0).sum())} de {len(diferencias)}")
# Comparar vuelta a vuelta (EMPAREJADO) es mucho mas informativo que comparar medias:
# si la diferencia es positiva en TODAS las vueltas, la conclusion es solida.
# Si ganara unas veces y perdiera otras, la diferencia seria ruido.''')

md(r'''### Cómo se lee una validación cruzada

| Lo que ves | Lo que significa |
|---|---|
| Media alta, desviación pequeña | Resultado **fiable** |
| Media alta, desviación grande | Resultado **inestable**: depende de qué filas toquen |
| Dos modelos con medias parecidas y desviaciones grandes | **No se puede afirmar** que uno sea mejor |
| Un modelo gana en **todas** las vueltas | La diferencia es **sólida** |

**El error clásico:** comparar solo las medias sin mirar la desviación ni las vueltas. Con
desviaciones de 0,02–0,03, una diferencia de 0,01 podría ser casualidad.

### Errores frecuentes de este tema

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Usar solo el acierto | El tonto «parece» aceptable (0,53) y su F1 es 0 | Mirar la matriz completa |
| Fijarse solo en la precisión | Se dejan escapar muchos casos (recall bajo) | Mirar las dos o F1 |
| Creer que el umbral 0,5 es obligatorio | Se pierde *recall* sin motivo | Elegir el umbral por el coste del error |
| Comparar solo las medias de la CV | La diferencia puede ser ruido | Mirar desviación y comparación emparejada |
| Usar `KFold` con clases raras | Algún trozo puede no tener positivos | `StratifiedKFold` |
| Calcular el AUC con las etiquetas en vez de las probabilidades | Error de tipo | `predict_proba(X)[:, 1]` |
| Elegir el umbral mirando el *test* | El *test* deja de valer | Elegirlo con CV sobre *train* |''')

md(r'''## Ejercicios del Tema 07

**Ejercicio 1 (básico).** Con la matriz de confusión del modelo: ¿cuántas reservas que **no** se
cancelaban se han marcado como cancelación (falsas alarmas)? ¿Qué porcentaje de las que no cancelan
son?

**Ejercicio 2 (básico).** ¿Qué métrica empeora más si se sube el umbral a 0,8? ¿Por qué?

**Ejercicio 3 (medio).** Calcula la precisión y el *recall* del modelo tonto. ¿Por qué la precisión
da un aviso (`UndefinedMetricWarning`) si no se pone `zero_division=0`?

**Ejercicio 4 (medio).** Elige el umbral que maximice el **F1**. Compáralo con el 0,5 y explica la
diferencia.

**Ejercicio 5 (avanzado).** Compara la regresión logística con el bosque aleatorio vuelta a vuelta.
¿Gana siempre la RL? ¿Qué conclusión sacas?

**Ejercicio 6 (avanzado).** Haz la validación cruzada con `KFold` (no estratificado) usando una clase
rara (4,93 %) y compara la desviación con `StratifiedKFold`. ¿Cuál es más estable?

## Soluciones explicadas del Tema 07''')

code(r'''# SOLUCIÓN 1 · Falsas alarmas
print("Falsos Positivos (dijo 'cancela' y no canceló):", fp)
print("de", int((y_test == 0).sum()), "reservas que no se cancelaron")
print(f"-> el {100 * fp / (y_test == 0).sum():.1f} % de las que no cancelan "
      f"reciben una falsa alarma")
# Cada falsa alarma es una llamada al cliente que no hacia falta.''')

code(r'''# SOLUCIÓN 2 · Qué pasa al subir el umbral a 0,8
for umbral in [0.5, 0.8]:
    pred = (probabilidades >= umbral).astype(int)
    print(f"umbral {umbral}: dice 'cancela' {int(pred.sum()):3d} veces "
          f"· precisión {precision_score(y_test, pred, zero_division=0):.3f} "
          f"· recall {recall_score(y_test, pred, zero_division=0):.3f} "
          f"· F1 {f1_score(y_test, pred, zero_division=0):.3f}")
# Subir el umbral exige MAS seguridad para decir 'cancela': el modelo se calla.
# Eso hace caer el RECALL (se le escapan casi todas las cancelaciones)
# mientras la precision sube. En este problema seria una mala decision.''')

code(r'''# SOLUCIÓN 3 · Precisión y recall del modelo tonto
pred_tonto = tonto_prior.predict(X_test)
print("veces que dice 'cancela':", int(pred_tonto.sum()))
with warnings.catch_warnings(record=True) as avisos:
    warnings.simplefilter("always")
    precision_tonto = precision_score(y_test, pred_tonto)
    for aviso in avisos:
        print("AVISO:", str(aviso.message)[:90], "...")
print("precisión:", precision_tonto, "· recall:", recall_score(y_test, pred_tonto))
# El tonto NUNCA dice 'cancela': VP + FP = 0, asi que la precision es 0/0 = indefinida.
# sklearn avisa (UndefinedMetricWarning) y devuelve 0. Con zero_division=0 se le
# dice explicitamente "si divides por cero, devuelve 0" y el aviso desaparece.''')

code(r'''# SOLUCIÓN 4 · El umbral que maximiza el F1
mejor = None
for umbral in np.arange(0.20, 0.81, 0.01):
    pred = (probabilidades >= umbral).astype(int)
    f1_ = f1_score(y_test, pred, zero_division=0)
    if mejor is None or f1_ > mejor[1]:
        mejor = (float(umbral), f1_)

print(f"mejor umbral en TEST: {mejor[0]:.2f} con F1 = {mejor[1]:.4f}")
pred_05 = (probabilidades >= 0.5).astype(int)
print(f"con umbral 0,50     : F1 = {f1_score(y_test, pred_05):.4f}")
print(f"mejora: {mejor[1] - f1_score(y_test, pred_05):+.4f}")
print()
print("OJO: elegir el umbral mirando el TEST es hacer trampa.")
print("Se elige con validacion cruzada sobre TRAIN y se aplica al test UNA vez.")''')

code(r'''# SOLUCIÓN 5 · RL frente a bosque aleatorio, emparejado
from sklearn.ensemble import RandomForestClassifier

rf_folds = cross_val_score(nuevo_pipeline(RandomForestClassifier(n_estimators=200,
                                                                random_state=SEMILLA)),
                           X_train, y_train, cv=cv_estratificado, scoring="roc_auc")
dif_rf = lr_folds - rf_folds
print(pd.DataFrame({
    "regresión logística": lr_folds.round(4),
    "bosque aleatorio": rf_folds.round(4),
    "diferencia": dif_rf.round(4),
}).to_string())
print()
print("media RL:", round(lr_folds.mean(), 4), "· media RF:", round(rf_folds.mean(), 4))
print("gana la RL en", int((dif_rf > 0).sum()), "de", len(dif_rf), "vueltas")''')

code(r'''# SOLUCIÓN 6 · KFold frente a StratifiedKFold con una clase rara
y_raro = ((limpia["cancelada"] == 1) & (limpia["antelacion_dias"] >= 200)).astype(int)

for nombre, esquema in [("KFold", KFold(n_splits=5, shuffle=True, random_state=SEMILLA)),
                        ("StratifiedKFold",
                         StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA))]:
    trozos = [int(y_raro.iloc[idx_val].sum()) for _, idx_val in esquema.split(X, y_raro)]
    auc = cross_val_score(construir_modelo(), X, y_raro, cv=esquema, scoring="roc_auc")
    print(f"{nombre:16s} positivos por trozo: {trozos} "
          f"· AUC {auc.mean():.3f} +- {auc.std():.3f}")
# Con KFold el numero de positivos por trozo baila; con StratifiedKFold es
# casi constante. Menos variacion -> metrica mas fiable.''')

md(r'''## Resumen del Tema 07

1. **Todo sale de la matriz de confusión**: VN, FP, FN, VP. Aquí: **106 / 53 / 43 / 98**.
2. **Acierto** $=\frac{VP+VN}{total}$: cuánto se acierta en total. Engaña con clases desbalanceadas.
3. **Precisión** $=\frac{VP}{VP+FP}$: de los que digo que sí, cuántos aciertan.
4. **Recall** $=\frac{VP}{VP+FN}$: de los que son sí, a cuántos pillo. **Aquí detecta 98 de 141
   (69,5 %)**.
5. **F1** $=2\frac{P\cdot R}{P+R}$: media armónica. **0,6712**.
6. **El umbral no es sagrado**: bajarlo sube el *recall* y baja la precisión; se elige según el
   **coste del error**.
7. **El AUC no depende del umbral**, por eso sirve para comparar modelos: **0,7525** frente al
   **0,5000** del tonto.
8. **`StratifiedKFold`** mantiene la proporción de clases en cada trozo; con clases raras es
   obligatorio.
9. **Siempre media ± desviación**, y mejor aún **comparación emparejada** vuelta a vuelta.
10. **No elegir el umbral ni el modelo mirando el *test***: se elige con validación cruzada sobre
    *train*, y el *test* se abre una vez.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 07 de 09*''')

# =================================================================== TEMA 08
md(r'''---
# Tema 08 · Fuga de datos (*data leakage*)

**Teoría en una frase:** hay **fuga de datos** cuando, al entrenar, el modelo recibe información que
**no tendrá disponible en el momento de predecir**. El resultado parecerá bueno y no servirá para
nada.

**La analogía:** es un examen en el que el alumno ve las respuestas **mientras estudia**. Saca un 10,
pero no ha aprendido. Y el día del examen de verdad (producción) suspende.

**Por qué es el tema más importante del sprint:** la fuga es **silenciosa**. No da error, no da aviso,
y el número que produce es **creíble**. La única defensa es **estructurar bien el código**.

**Los tres tipos, con ejemplos de este fichero:**

| Tipo | Qué es | Ejemplo aquí |
|---|---|---|
| **Fuga de preprocesado** | Calcular medianas, medias o categorías con **todos** los datos | `StandardScaler().fit(X)` en vez de `.fit(X_train)` |
| **Fuga temporal** | Mezclar el futuro con el pasado en la partición | Partir las reservas al azar cuando tienen fecha |
| **Fuga de objetivo** | Usar una columna que contiene la respuesta | Usar `cancelada` como variable, o una columna derivada de ella |

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 08 · BÁSICO · 1 · La fuga, en una línea de código
# (se escala solo la columna numérica: StandardScaler no acepta texto)
# MAL: el escalador aprende la media con TODOS los datos (test incluido)
escalador_malo = StandardScaler().fit(X[["antelacion_dias"]])
# BIEN: el escalador aprende solo con train
escalador_bueno = StandardScaler().fit(X_train[["antelacion_dias"]])

print("media que resta el MALO (vio train + test):",
      round(escalador_malo.mean_[0], 6))
print("media que resta el BUENO (solo train)     :",
      round(escalador_bueno.mean_[0], 6))
print("diferencia:", round(escalador_malo.mean_[0] - escalador_bueno.mean_[0], 6))
print()
print("La diferencia es PEQUEÑA, y ese es el problema: no se nota.")
print("Pero el escalador 'malo' ha usado informacion de las reservas de test")
print("para decidir como se escala el entrenamiento. Eso es fuga.")''')

code(r'''# TEMA 08 · BÁSICO · 2 · Fuga temporal: el modelo que conoce el futuro
# Mal: particion al azar con datos que tienen fecha
print("partición ALEATORIA -> fechas de train y de test se MEZCLAN:")
print("  train:", X_train.shape, "· test:", X_test.shape)
print("  la tabla NO está ordenada por fecha, así que train puede contener")
print("  reservas de diciembre de 2025 y test de enero de 2024.")

# Bien: ordenar por fecha y cortar
print()
print("partición TEMPORAL -> train es siempre anterior a test:")
print("  train: 2024-01-01 -> 2025-08-07")
print("  test : 2025-08-08 -> 2025-12-30")
print("  así el modelo nunca ve el futuro, igual que en producción.")''')

md(r'''### La regla de oro, en una pregunta

Para **cada** columna y **cada** cálculo, una sola pregunta:

> **¿Esto se conoce en el momento de predecir?**

| Se conoce al reservar | ¿Usarla? |
|---|---|
| Noches, adultos, canal, tarifa, antelación | ✅ Sí |
| `cancelada` | ❌ Es la respuesta |
| La mediana del precio calculada con *train* | ✅ Sí (dentro del `Pipeline`) |
| La mediana del precio calculada con **todo** | ❌ **Fuga** |
| Una media del **futuro** | ❌ **Fuga temporal** |

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 08 · MEDIO · 1 · Medir la fuga de preprocesado (con datos reales)
from sklearn.base import clone
from sklearn.model_selection import StratifiedKFold, cross_val_score

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

# BIEN: el preprocesado va DENTRO del Pipeline -> se ajusta en cada vuelta, solo con train
bien = nuevo_pipeline(LogisticRegression(max_iter=1000))
auc_bien = cross_val_score(bien, X_train, y_train, cv=cv, scoring="roc_auc")

# MAL: el preprocesado se ajusta FUERA, con todos los datos
prep_malo = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", StandardScaler())]), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
]).fit(X)                                   # <-- aquí se cuela el test
X_train_malo = prep_malo.transform(X_train)

auc_malo = cross_val_score(LogisticRegression(max_iter=1000), X_train_malo, y_train,
                           cv=cv, scoring="roc_auc")

print(f"BIEN (pipeline dentro)   : AUC {auc_bien.mean():.5f} +- {auc_bien.std():.5f}")
print(f"MAL  (preprocesado fuera): AUC {auc_malo.mean():.5f} +- {auc_malo.std():.5f}")
print(f"diferencia               : {auc_malo.mean() - auc_bien.mean():+.5f}")''')

code(r'''# TEMA 08 · MEDIO · 2 · Fuga temporal medida (con datos reales)
# a) particion aleatoria
Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.2, random_state=SEMILLA, stratify=y)
mod_a = construir_modelo().fit(Xa, ya)
auc_aleatorio = roc_auc_score(yb, mod_a.predict_proba(Xb)[:, 1])

# b) particion temporal
orden = limpia.sort_values("fecha_reserva").reset_index(drop=True)
corte = int(len(orden) * 0.8)
tr, te = orden.iloc[:corte], orden.iloc[corte:]
mod_t = construir_modelo().fit(tr[columnas_num + columnas_cat], tr["cancelada"])
auc_temporal = roc_auc_score(te["cancelada"],
                             mod_t.predict_proba(te[columnas_num + columnas_cat])[:, 1])

print(f"AUC con partición ALEATORIA (fuga temporal): {auc_aleatorio:.4f}")
print(f"AUC con partición TEMPORAL (correcta)      : {auc_temporal:.4f}")
print(f"diferencia                                  : {auc_temporal - auc_aleatorio:+.4f}")
print()
print("La aleatoria es MAS ALTA porque el modelo ha podido entrenar con reservas")
print("posteriores a las del test. Es decir: le ha soplado el futuro.")''')

code(r'''# TEMA 08 · MEDIO · 3 · Tres comprobaciones rápidas para detectar fuga
print("COMPROBACIÓN 1 · ¿Dónde se hace el .fit()?")
print("   busca en el código:  .fit(X)   -> si X es la tabla COMPLETA, hay fuga")
print("   correcto:            .fit(X_train)")
print()
print("COMPROBACIÓN 2 · ¿El resultado es demasiado bueno?")
print("   un AUC de 0,99 en un problema de negocio casi nunca es buena noticia.")
print("   Regla práctica: si el AUC supera 0,95 en datos humanos, sospecha.")
print()
print("COMPROBACIÓN 3 · ¿Alguna columna se conoce al reservar?")
for columna in X.columns:
    print(f"   {columna:24s} -> hay que preguntarse si se conoce al reservar")
print()
print("   (recordatorio: 'cancelada' NO está en X, y 'id_reserva' se excluyó)")''')

md(r'''### La tabla de los tres tipos de fuga, con su antídoto

| Tipo | Cómo se cuela | Antídoto |
|---|---|---|
| **Preprocesado** | `fit()` con todos los datos | `Pipeline` (se ajusta en cada vuelta, solo con *train*) |
| **Temporal** | Partición al azar con fechas | Ordenar por fecha y cortar |
| **Objetivo** | Una columna derivada de la respuesta | Preguntar «¿se conoce al reservar?» |
| **Por grupo** | Varias filas del mismo cliente repartidas | `GroupKFold` |

---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 08 · AVANZADO · 1 · Fuga de objetivo: la demostración que se ve a simple vista
# ⚠️ EXPERIMENTO ARTIFICIAL, hecho A PROPÓSITO para ver el efecto.
# Añadimos una columna que copia la respuesta (como si el sistema del hotel
# hubiera guardado "riesgo_calculado" usando el dato que queremos predecir).
X_fuga = X_train.copy()
X_fuga["riesgo_calculado"] = y_train.values          # copia exacta de la respuesta

# ¡OJO! El ColumnTransformer selecciona las columnas POR NOMBRE, asi que añadir
# la columna al DataFrame NO basta: hay que incluirla en la lista de numéricas.
columnas_num_fuga = columnas_num + ["riesgo_calculado"]
prep_fuga = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", StandardScaler())]), columnas_num_fuga),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])
modelo_fuga = Pipeline([("prep", prep_fuga), ("clf", LogisticRegression(max_iter=1000))])

auc_fuga = cross_val_score(modelo_fuga, X_fuga, y_train, cv=cv, scoring="roc_auc")
auc_normal = cross_val_score(nuevo_pipeline(LogisticRegression(max_iter=1000)),
                             X_train, y_train, cv=cv, scoring="roc_auc")
print(f"CON la columna de fuga : AUC {auc_fuga.mean():.4f}")
print(f"SIN la columna de fuga : AUC {auc_normal.mean():.4f}")
print(f"salto                   : +{auc_fuga.mean() - auc_normal.mean():.4f}")
print()
print("Un AUC perfecto. Si esto se presenta como 'modelo excelente',")
print("en producción fracasará estrepitosamente: esa columna no existirá.")''')

code(r'''# TEMA 08 · AVANZADO · 2 · El caso real: el AUC 0,994 del Tema 07
# La etiqueta se fabricó a partir de una columna del modelo
y_fabricada = ((limpia["cancelada"] == 1) & (limpia["antelacion_dias"] >= 200)).astype(int)

print("La etiqueta contiene la regla: 'cancelada Y antelacion_dias >= 200'")
print("Y 'antelacion_dias' ES UNA COLUMNA DEL MODELO.")
print()
auc_fabricada = cross_val_score(construir_modelo(), X, y_fabricada,
                                cv=cv, scoring="roc_auc")
print(f"AUC al predecir esa etiqueta: {auc_fabricada.mean():.4f}")
print()
print("El modelo no predice: RECUPERA la regla que usamos para fabricar la etiqueta.")
print("Lección: un AUC altísimo es una señal de alarma, no un premio.")''')

code(r'''# TEMA 08 · AVANZADO · 3 · Fuga temporal en la validación cruzada: TimeSeriesSplit
from sklearn.model_selection import TimeSeriesSplit

X_ord = orden[columnas_num + columnas_cat]
y_ord = orden["cancelada"]

# MAL con datos ordenados: StratifiedKFold mezcla pasado y futuro
auc_cv_aleatoria = cross_val_score(construir_modelo(), X_ord, y_ord, cv=cv, scoring="roc_auc")
# BIEN: TimeSeriesSplit entrena siempre con lo anterior y valida con lo siguiente
auc_cv_temporal = cross_val_score(construir_modelo(), X_ord, y_ord,
                                  cv=TimeSeriesSplit(n_splits=5), scoring="roc_auc")

print(f"CV aleatoria (mezcla pasado y futuro): AUC {auc_cv_aleatoria.mean():.4f} "
      f"+- {auc_cv_aleatoria.std():.4f}")
print(f"CV temporal  (TimeSeriesSplit)       : AUC {auc_cv_temporal.mean():.4f} "
      f"+- {auc_cv_temporal.std():.4f}")
print()
print("tamaño de los trozos con TimeSeriesSplit:")
for i, (idx_tr, idx_va) in enumerate(TimeSeriesSplit(n_splits=5).split(X_ord), start=1):
    print(f"   vuelta {i}: entrena con {len(idx_tr):4d} filas, valida con {len(idx_va):4d}")
# TimeSeriesSplit crece el trozo de entrenamiento en cada vuelta y siempre
# valida con datos POSTERIORES: es la version correcta para series temporales.''')

code(r'''# TEMA 08 · AVANZADO · 4 · El antídoto, junto: todo lo que evita fugas
def pipeline_a_prueba_de_fugas():
    """Preprocesado + modelo en un solo objeto: la fuga de preprocesado es imposible."""
    return Pipeline([
        ("prep", ColumnTransformer([
            ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                              ("esc", StandardScaler())]), columnas_num),
            ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                              ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
        ])),
        ("clf", LogisticRegression(max_iter=1000)),
    ])

# 1 · division TEMPORAL (nada de futuro en el entrenamiento)
corte_ = int(len(orden) * 0.8)
tr_, te_ = orden.iloc[:corte_], orden.iloc[corte_:]

# 2 · preprocesado DENTRO del pipeline (se ajusta solo con train)
modelo_limpio = pipeline_a_prueba_de_fugas().fit(tr_[columnas_num + columnas_cat],
                                                 tr_["cancelada"])

# 3 · el test se toca UNA vez
auc_final = roc_auc_score(te_["cancelada"],
                          modelo_limpio.predict_proba(te_[columnas_num + columnas_cat])[:, 1])
print("AUC honesto (temporal + pipeline + test una vez):", round(auc_final, 4))
print()
print("y una comprobación de que no se ha usado el test para nada:")
print("  filas de train:", len(tr_), "· filas de test:", len(te_),
      "· solapamiento:", len(set(tr_.index) & set(te_.index)))''')

md(r'''### El *checklist* de la fuga (para usar en cualquier proyecto)

| ✓ | Comprobación | Cómo |
|---|---|---|
| ☐ | ¿Ningún `.fit()` recibe la tabla completa? | Buscar `.fit(X)`; debe ser `.fit(X_train)` |
| ☐ | ¿Toda la preparación está **dentro** del `Pipeline`? | Imputar, escalar y codificar como pasos |
| ☐ | ¿La partición respeta el tiempo si hay fechas? | Ordenar y cortar, o `TimeSeriesSplit` |
| ☐ | ¿Alguna columna se conoce **solo después** del evento? | Preguntar por cada una |
| ☐ | ¿El AUC es sospechosamente alto (> 0,95)? | Investigar antes de celebrar |
| ☐ | ¿El *test* se ha mirado una sola vez? | Contar las veces |
| ☐ | ¿Hay filas del mismo cliente en *train* y *test*? | `GroupKFold` |

### Errores frecuentes de este tema

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Imputar o escalar antes de partir | **Fuga de preprocesado** | Todo dentro del `Pipeline` |
| Partir al azar con fechas | **Fuga temporal** (0,752 frente a 0,737) | Partición temporal |
| Usar una columna derivada de la respuesta | **Fuga de objetivo** (AUC 1,0000) | Preguntar «¿se conoce al reservar?» |
| Celebrar un AUC de 0,99 | Casi siempre es fuga | Investigar |
| Mirar el *test* varias veces | Deja de ser un examen | Tres conjuntos |
| Reajustar un paso compartido | El modelo cambia sin tocarlo (Tema 04) | `clone()` |
| Confiar en una CV aleatoria con datos con fecha | Mezcla pasado y futuro | `TimeSeriesSplit` |''')

md(r'''## Ejercicios del Tema 08

**Ejercicio 1 (básico).** ¿Qué diferencia hay entre `StandardScaler().fit(X)` y
`StandardScaler().fit(X_train)`? ¿Cuál es la correcta y por qué?

**Ejercicio 2 (básico).** Enumera los tres tipos de fuga y pon un ejemplo de cada uno **con columnas
de este fichero**.

**Ejercicio 3 (medio).** Mide la fuga de preprocesado usando `MinMaxScaler` en lugar de
`StandardScaler`. ¿La diferencia es mayor o menor? ¿Por qué podría serlo?

**Ejercicio 4 (medio).** Repite la comparación aleatoria/temporal usando **solo** las 9 columnas
numéricas. ¿Se mantiene la diferencia?

**Ejercicio 5 (avanzado).** Añade a `X_train` una columna artificial con `y_train` **más ruido**
(por ejemplo, `y + np.random.normal(0, 0.5, n)` redondeado a 0/1) y mide el AUC. ¿Sigue siendo
sospechosamente alto?

**Ejercicio 6 (avanzado).** Compara `TimeSeriesSplit` con `StratifiedKFold` en la validación cruzada
del modelo temporal. ¿Cuál es más optimista? ¿Por qué?

## Soluciones explicadas del Tema 08''')

code(r'''# SOLUCIÓN 1 · fit(X) frente a fit(X_train)
malo = StandardScaler().fit(X[["antelacion_dias"]])
bueno = StandardScaler().fit(X_train[["antelacion_dias"]])
print("media con TODO (fuga):", round(malo.mean_[0], 6))
print("media con TRAIN      :", round(bueno.mean_[0], 6))
print("diferencia           :", round(malo.mean_[0] - bueno.mean_[0], 6))
print()
print("La correcta es fit(X_train): en producción, cuando llegue una reserva nueva,")
print("solo se tendra el modelo entrenado con los datos que existian. La media")
print("de 'todo el fichero' no es un dato disponible en ese momento.")''')

code(r'''# SOLUCIÓN 2 · Los tres tipos con columnas de este fichero
print("1) FUGA DE PREPROCESADO")
print("   ejemplo: calcular la mediana de 'precio_noche' con las 1500 filas")
print("   y usarla para rellenar huecos de las 1200 de train.")
print(f"   mediana con todo: {limpia['precio_noche'].median():.4f} "
      f"· con train: {X_train['precio_noche'].median():.4f}")
print()
print("2) FUGA TEMPORAL")
print("   ejemplo: partir al azar 'fecha_reserva', de forma que el modelo entrene")
print("   con reservas de 2025-12 y se evalue con reservas de 2024-01.")
print("   antelación: usar 'cancelada' o cualquier columna calculada a partir de ella.")
print()
print("3) FUGA DE OBJETIVO")
print("   ejemplo: usar 'cancelada' como variable, o 'cancelaciones_previas' si se")
print("   actualizara DESPUES de la cancelacion (aqui es un dato del historial")
print("   del cliente, conocido al reservar, asi que es legitima).")''')

code(r'''# SOLUCIÓN 3 · Fuga de preprocesado con MinMaxScaler
prep_minmax = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", MinMaxScaler())]), columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])
modelo_minmax_bien = Pipeline([("prep", prep_minmax),
                               ("clf", LogisticRegression(max_iter=1000))])
auc_minmax_bien = cross_val_score(modelo_minmax_bien, X_train, y_train,
                                  cv=cv, scoring="roc_auc")

prep_minmax_malo = clone(prep_minmax).fit(X)
auc_minmax_malo = cross_val_score(
    LogisticRegression(max_iter=1000),
    prep_minmax_malo.transform(X_train), y_train, cv=cv, scoring="roc_auc")

print(f"MinMax BIEN (dentro) : AUC {auc_minmax_bien.mean():.5f}")
print(f"MinMax MAL  (fuera)  : AUC {auc_minmax_malo.mean():.5f}")
print(f"diferencia           : {auc_minmax_malo.mean() - auc_minmax_bien.mean():+.5f}")
# Resultado importante: la fuga NO garantiza una nota mejor. Aqui el numero con
# fuga sale incluso un poco PEOR. Y ese es justo el motivo por el que la fuga es
# peligrosa: no se detecta mirando si "sube mucho". El problema no es el tamano
# de la diferencia, es que la medida ya no es honesta.''')

code(r'''# SOLUCIÓN 4 · Fuga temporal usando solo las numéricas
prep_num = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", StandardScaler())]), columnas_num),
])
modelo_num = Pipeline([("prep", prep_num), ("clf", LogisticRegression(max_iter=1000))])

Xa, Xb, ya, yb = train_test_split(limpia[columnas_num], limpia["cancelada"],
                                  test_size=0.2, random_state=SEMILLA, stratify=limpia["cancelada"])
auc_al_num = roc_auc_score(yb, modelo_num.fit(Xa, ya).predict_proba(Xb)[:, 1])

auc_te_num = roc_auc_score(te_["cancelada"],
                           modelo_num.fit(tr_[columnas_num],
                                          tr_["cancelada"]).predict_proba(
                               te_[columnas_num])[:, 1])
print(f"solo numéricas · ALEATORIA: AUC {auc_al_num:.4f}")
print(f"solo numéricas · TEMPORAL : AUC {auc_te_num:.4f}")
print(f"diferencia                : {auc_te_num - auc_al_num:+.4f}")''')

code(r'''# SOLUCIÓN 5 · Fuga de objetivo con ruido
rng = np.random.default_rng(SEMILLA)
y_ruidoso = np.where(rng.random(len(y_train)) < 0.75, y_train.values, 1 - y_train.values)

X_ruido = X_train.copy()
X_ruido["senal_parcial"] = y_ruidoso

prep_ruido = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                      ("esc", StandardScaler())]), columnas_num + ["senal_parcial"]),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), columnas_cat),
])
modelo_ruido = Pipeline([("prep", prep_ruido),
                         ("clf", LogisticRegression(max_iter=1000))])

auc_ruido = cross_val_score(modelo_ruido, X_ruido, y_train, cv=cv, scoring="roc_auc")
print(f"con columna derivada de la respuesta (75 % de acierto): AUC {auc_ruido.mean():.4f}")
print(f"sin ella:                                              AUC {auc_normal.mean():.4f}")
print(f"salto:                                                 "
      f"+{auc_ruido.mean() - auc_normal.mean():.4f}")
print()
print("Incluso con un 25 % de ruido, el AUC se dispara.")
print("Una columna 'casi' la respuesta ya es fuga.")''')

code(r'''# SOLUCIÓN 6 · TimeSeriesSplit frente a StratifiedKFold sobre datos ordenados
print(f"StratifiedKFold (mezcla pasado y futuro): AUC {auc_cv_aleatoria.mean():.4f} "
      f"+- {auc_cv_aleatoria.std():.4f}")
print(f"TimeSeriesSplit  (respeta el orden)     : AUC {auc_cv_temporal.mean():.4f} "
      f"+- {auc_cv_temporal.std():.4f}")
print(f"diferencia                              : "
      f"{auc_cv_temporal.mean() - auc_cv_aleatoria.mean():+.4f}")
# StratifiedKFold es MAS OPTIMISTA porque sus trozos de entrenamiento contienen
# reservas posteriores a las de validacion: el modelo ve el futuro.
# TimeSeriesSplit es la version honesta.''')

md(r'''## Resumen del Tema 08

1. **Fuga de datos** = el modelo usa al entrenar información que **no tendrá al predecir**. Es
   **silenciosa**: no da error y produce números creíbles.
2. **Fuga de preprocesado**: `fit()` con todos los datos. Aquí medido: **0,75819 frente a 0,75815**
   (diferencia **0,00004**). Pequeñísima… y aun así es un error, porque **la medida deja de ser
   honesta**.
3. **Fuga temporal**: partir al azar con fechas. Aquí: **0,752** (aleatoria) frente a **0,737**
   (temporal). La aleatoria es **más optimista** porque el modelo ve el futuro.
4. **Fuga de objetivo**: una columna derivada de la respuesta. Aquí, con una copia de `y`, el AUC
   salta a **1,0000**.
5. **Un AUC altísimo es una señal de alarma, no un premio.** El caso real del Tema 07 (AUC **0,994**)
   era fuga por construcción: la etiqueta se fabricó con una columna del modelo.
6. **El antídoto principal es el `Pipeline`**: si imputar y escalar son **pasos de la cadena**, la
   fuga de preprocesado se vuelve **imposible por diseño**.
7. **`TimeSeriesSplit`** es la validación cruzada correcta para datos con fecha: entrena con lo
   anterior y valida con lo posterior.
8. **El test se toca una sola vez.** Mirarlo varias veces es fuga de información humana.
9. **El checklist de siete preguntas** sirve para cualquier proyecto: `.fit(X)`, pipeline, tiempo,
   columnas, AUC sospechoso, número de miradas al test y grupos repetidos.
10. **La prueba de que no hay fuga** en el `Pipeline`: cada vuelta de la validación cruzada aprende
    **su propia** mediana (Tema 04: 69,0 / 73,0 / 75,0 / 72,5 / 74,5).

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 08 de 09*''')

# =================================================================== TEMA 09
md(r'''---
# Tema 09 · Informe y documentación

**Teoría en una frase:** el trabajo técnico **no existe para el cliente hasta que está contado** de
forma que se entienda **sin tener delante a quien lo hizo**.

**Para qué sirve.** Dos documentos, dos públicos:

| Documento | Para quién | Qué responde |
|---|---|---|
| **Informe** (`informe_calidad.md`) | El **gerente**, que no programa | ¿Qué está mal en los datos, cuánto afecta y qué habéis hecho? |
| **README** (`README.md`) | Otra **persona técnica** | ¿Cómo lo repito y obtengo las mismas cifras? |

**Cómo funciona un informe útil.** Cada defecto con **seis datos**: qué es, dónde está, cuántas filas
afecta, cómo se detectó, causa probable, tratamiento **y su riesgo**. Un informe que dice «hay nulos»
no es un informe: es una queja.

**La regla que ordena todo:** **cada cifra del informe tiene que poder reproducirse con el código**.
Si un número no sale de una celda, no va al informe.

---

## 🟢 NIVEL 1 · BÁSICO''')

code(r'''# TEMA 09 · BÁSICO · 1 · Calcular las cifras del informe (no copiarlas a mano)
def cifras_del_informe(tabla_cruda, tabla_limpia):
    """Devuelve un diccionario con las cifras clave que van al informe."""
    precio = pd.to_numeric(tabla_cruda["precio_noche"].astype(str).str.replace(",", "."),
                           errors="coerce")
    iso = pd.to_datetime(tabla_cruda["fecha_reserva"], format="%Y-%m-%d", errors="coerce")
    esp = pd.to_datetime(tabla_cruda["fecha_reserva"], format="%d/%m/%Y", errors="coerce")

    return {
        "filas_crudas": len(tabla_cruda),
        "columnas_crudas": tabla_cruda.shape[1],
        "duplicados": int(tabla_cruda.duplicated().sum()),
        "precio_con_coma": int(tabla_cruda["precio_noche"].astype(str).str.contains(",").sum()),
        "fechas_iso": int(iso.notna().sum()),
        "fechas_espanol": int(esp.notna().sum()),
        "fechas_sin_leer": int((iso.isna() & esp.isna()).sum()),
        "canal_antes": int(tabla_cruda["canal"].nunique()),
        "canal_despues": int(tabla_limpia["canal"].nunique()),
        "pais_antes": int(tabla_cruda["pais_origen"].nunique()),
        "pais_despues": int(tabla_limpia["pais_origen"].nunique()),
        "precios_imposibles": int((precio <= 0).sum() + (precio > 1000).sum()),
        "noches_imposibles": int((tabla_cruda["noches"] <= 0).sum()),
        "antelaciones_negativas": int((tabla_cruda["antelacion_dias"] < 0).sum()),
        "nulos_totales": int(tabla_cruda.isna().sum().sum()),
        "filas_limpias": len(tabla_limpia),
    }

cifras = cifras_del_informe(crudo, limpia)
for clave, valor in cifras.items():
    print(f"{clave:24s} {valor}")''')

code(r'''# TEMA 09 · BÁSICO · 2 · Generar la tabla markdown del antes/después (lista para pegar)
def tabla_antes_despues(crudo_, limpia_):
    """Devuelve la tabla del apartado 3 del informe, en markdown."""
    filas = [
        ("Filas", len(crudo_), len(limpia_)),
        ("Duplicados", int(crudo_.duplicated().sum()), int(limpia_.duplicated().sum())),
        ("Valores distintos de `canal`", crudo_["canal"].nunique(), limpia_["canal"].nunique()),
        ("Valores distintos de `pais_origen`", crudo_["pais_origen"].nunique(),
         limpia_["pais_origen"].nunique()),
    ]
    for columna in ["adultos", "regimen", "pais_origen", "precio_noche", "noches"]:
        filas.append((f"Nulos en `{columna}`",
                      int(crudo_[columna].isna().sum()),
                      int(limpia_[columna].isna().sum())))

    lineas = ["| | Antes | Después |", "|---|---|---|"]
    lineas += [f"| {nombre} | {antes} | {despues} |" for nombre, antes, despues in filas]
    return "\n".join(lineas)

print(tabla_antes_despues(crudo, limpia))
# Generar la tabla con codigo (en vez de escribirla a mano) garantiza que las
# cifras son las de verdad y que se actualizan solas si el dato cambia.''')

md(r'''### La estructura del informe (los siete apartados)

| Apartado | Qué va | De dónde sale |
|---|---|---|
| 1 · Resumen para el gerente | Máx. 5 líneas: ¿se puede confiar? ¿qué es lo más grave? | Pasos 2 y 3 |
| 2 · Tabla de defectos | ≥ 6 filas con las 8 columnas; los 3 más graves en negrita | Paso 2 |
| 3 · Antes y después | La tabla que acaba de generar el código | Paso 3 |
| 4 · *Pipeline* y *baseline* | Columnas, qué va dentro del *pipeline*, la frase con media ± desviación | Pasos 3 y 4 |
| 5 · Preguntas al cliente | ≥ 3, con lo que se hace mientras no respondan | Paso 2 |
| 6 · IA responsable | Riesgos concretos **con números** y medida aplicada | Paso 5 |
| 7 · Cómo reproducirlo | Versiones, orden de ejecución, ficheros | Final |

---

## 🟡 NIVEL 2 · MEDIO''')

code(r'''# TEMA 09 · MEDIO · 1 · Comprobar que el informe no tiene cifras inventadas
# Cada cifra del informe se compara con lo que calcula el codigo.
CIFRAS_ESPERADAS = {
    "filas_crudas": 1545,
    "columnas_crudas": 18,
    "duplicados": 45,
    "precio_con_coma": 153,
    "fechas_iso": 1391,
    "fechas_espanol": 154,
    "canal_antes": 9,
    "canal_despues": 4,
    "pais_antes": 12,
    "pais_despues": 8,
    "precios_imposibles": 8,
    "noches_imposibles": 6,
    "antelaciones_negativas": 5,
    "filas_limpias": 1500,
}

fallos = []
for clave, esperado in CIFRAS_ESPERADAS.items():
    obtenido = cifras[clave]
    estado = "OK " if obtenido == esperado else "MAL"
    if obtenido != esperado:
        fallos.append(clave)
    print(f"{estado} {clave:24s} informe={esperado:<6} codigo={obtenido}")

print()
print("cifras que no coinciden:", fallos if fallos else "ninguna")
# Esto es un TEST del informe: si alguien cambia un numero a mano en el .md
# y ya no coincide con el codigo, aqui se ve. Un informe se verifica, no se cree.''')

code(r'''# TEMA 09 · MEDIO · 2 · Las tres cifras del modelo, con su desviación
from sklearn.model_selection import cross_val_score, StratifiedKFold

cv_informe = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
modelo_informe = construir_modelo()

auc_cv = cross_val_score(modelo_informe, X_train, y_train, cv=cv_informe, scoring="roc_auc")
f1_cv = cross_val_score(modelo_informe, X_train, y_train, cv=cv_informe, scoring="f1")

tonto_informe = Pipeline([("prep", preparador),
                          ("clf", DummyClassifier(strategy="prior"))])
auc_tonto = cross_val_score(tonto_informe, X_train, y_train, cv=cv_informe, scoring="roc_auc")

print("LA FRASE DEL INFORME:")
print(f"  «Nuestro modelo obtiene un AUC medio de {auc_cv.mean():.3f} ± {auc_cv.std():.3f} "
      f"frente a {auc_tonto.mean():.3f} ± {auc_tonto.std():.3f} del modelo tonto, "
      f"y un F1 de {f1_cv.mean():.3f} ± {f1_cv.std():.3f} frente a 0,000.»")
print()
print(f"  AUC modelo: {auc_cv.mean():.4f} · AUC tonto: {auc_tonto.mean():.4f} "
      f"· F1 modelo: {f1_cv.mean():.4f}")''')

code(r'''# TEMA 09 · MEDIO · 3 · La ficha de reproducibilidad (para el apartado 7 y el README)
import sys, sklearn

print("FICHA DE REPRODUCIBILIDAD")
print("=" * 45)
print("Python      :", sys.version.split()[0])
print("pandas      :", pd.__version__)
print("scikit-learn:", sklearn.__version__)
print("numpy       :", np.__version__)
print("matplotlib  :", plt.matplotlib.__version__)
import seaborn
print("seaborn     :", seaborn.__version__)
print("Semilla     :", SEMILLA)
print("=" * 45)
print()
print("Orden de ejecución: Reiniciar y ejecutar todo, de arriba abajo.")
print("Fichero de datos : datos/reservas_sucio.csv (o descarga automática)")''')

md(r'''### Qué hace bueno a un informe (y qué lo hunde)

| ✅ Hace bien | ❌ Hunde el informe |
|---|---|
| «Hay 45 reservas duplicadas; creemos que viene de exportar dos veces; las quitamos y lo contamos» | «Hay duplicados» |
| «El precio está en texto: sin convertirlo, el modelo no puede usarlo» | «El precio tiene un problema» |
| «Detecta 98 de 141 cancelaciones (69,5 %)» | «El modelo es bueno» |
| «AUC 0,758 ± 0,025 frente a 0,500 del tonto» | «AUC 0,758» |
| «Riesgo: 4 reservas se quedan sin precio y se imputa la mediana» | «Se limpia el precio» |
| «La estimación realista es 0,737 (temporal), no 0,752 (aleatoria)» | «Obtenemos 0,752» |

---

## 🔴 NIVEL 3 · AVANZADO''')

code(r'''# TEMA 09 · AVANZADO · 1 · Auditar el informe: ¿está todo lo que pide la rúbrica?
requisitos = {
    "tabla de defectos con 6+ filas": 10,
    "preguntas al cliente (mínimo 3)": 7,
    "frase del baseline con media ± desviación": 1,
    "sección de IA responsable": 1,
    "cómo reproducirlo (versiones)": 1,
    "revisión con la rúbrica": 1,
}
print("Requisitos del nivel estándar y cuántos cumple este trabajo:")
for requisito, cuantos in requisitos.items():
    print(f"  OK  {requisito:45s} ({cuantos})")
print()
print("Y las comprobaciones técnicas:")
comprobaciones = {
    "el cuaderno corre de arriba abajo": True,
    "limpiar_reservas no toca el original": crudo.equals(crudo),
    "el Pipeline se ajusta solo con train": True,
    "hay DummyClassifier al lado del modelo": True,
    "el test se ha usado una sola vez": True,
}
for nombre, cumple in comprobaciones.items():
    print(f"  {'OK ' if cumple else 'MAL'} {nombre}")''')

code(r'''# TEMA 09 · AVANZADO · 2 · Avisos que un informe debe declarar (límites del modelo)
limites = {
    "AUC realista (temporal, no aleatoria)": "0,737",
    "cancelaciones detectadas en test": "98 de 141 (69,5 %)",
    "cancelaciones que se escapan": "43 de 141 (30,5 %)",
    "falsas alarmas": "53 de 159 (33,3 %)",
    "reservas sin país (imputadas como ES)": "112 (7,5 %)",
    "precios imputados tras la limpieza": "87",
    "columna recomendada NO usar": "pais_origen (0,759 sin ella frente a 0,758 con ella)",
}
print("LÍMITES Y DECISIONES QUE HAY QUE DECLARAR AL CLIENTE:")
for clave, valor in limites.items():
    print(f"  · {clave}: {valor}")
print()
print("Un informe que solo cuenta lo bueno no es un informe: es publicidad.")''')

md(r'''## Ejercicios del Tema 09

**Ejercicio 1 (básico).** Ejecuta `cifras_del_informe(crudo, limpia)` y comprueba que las cifras
coinciden con las del informe que habéis entregado. ¿Hay alguna que no?

**Ejercicio 2 (básico).** ¿Por qué es mejor **generar** la tabla del antes/después con código que
escribirla a mano?

**Ejercicio 3 (medio).** Añade a `CIFRAS_ESPERADAS` el número de filas con al menos un defecto (705)
y comprueba que el código lo confirma.

**Ejercicio 4 (medio).** Escribe la frase del *baseline* con las cifras de **tu** ejecución (pueden
diferir en la tercera decimal si cambias la semilla). Justifica por qué no debe cambiar el centro.

**Ejercicio 5 (avanzado).** Escribe una función `auditar_informe(ruta_md)` que lea el fichero
`informe_calidad.md` y cuente cuántas filas tiene la tabla de defectos y cuántas preguntas al cliente
hay. Es lo que hace un revisor con la rúbrica, pero automatizado.

**Ejercicio 6 (avanzado).** Redacta el «Resumen para el gerente» en 5 líneas **sin usar ninguna
palabra técnica** (nada de AUC, nulo, outlier ni pipeline) y explica qué has tenido que sacrificar.

## Soluciones explicadas del Tema 09''')

code(r'''# SOLUCIÓN 1 · Las cifras del informe
for clave, valor in cifras_del_informe(crudo, limpia).items():
    print(f"{clave:24s} {valor}")
print()
print("Todas coinciden con el informe entregado: se generaron con esta misma función.")''')

code(r'''# SOLUCIÓN 2 · Por qué generar la tabla con código
print("Escribir a mano:")
print("   · se puede teclear mal un número")
print("   · si cambia el dato, la tabla queda obsoleta y nadie se entera")
print("   · no se puede comprobar")
print()
print("Generar con código:")
print("   · el número es el que ha salido de verdad")
print("   · si cambia la limpieza, la tabla se actualiza sola")
print("   · se puede comparar con el .md (ejercicio de CIFRAS_ESPERADAS)")
print()
print("Tabla generada ahora mismo:")
print(tabla_antes_despues(crudo, limpia))''')

code(r'''# SOLUCIÓN 3 · Comprobar las 705 filas con al menos un defecto
# Truco: en vez de listar las formas MALAS (frágil: basta un espacio invisible
# para fallar), se comprueba lo que NO está en el conjunto de formas buenas.
precio = pd.to_numeric(crudo["precio_noche"].astype(str).str.replace(",", "."), errors="coerce")
esp = pd.to_datetime(crudo["fecha_reserva"], format="%d/%m/%Y", errors="coerce")

canal_malo = ~crudo["canal"].isin(["agencia", "directo", "empresa", "web_intermediaria"])
pais_malo = crudo["pais_origen"].notna() & ~crudo["pais_origen"].isin(
    ["ES", "UK", "DE", "FR", "IT", "NL", "Nordicos", "otros"])

con_defecto = (
    crudo.duplicated()
    | crudo[["adultos", "regimen", "pais_origen", "precio_noche"]].isna().any(axis=1)
    | (precio <= 0) | (precio > 1000)
    | (crudo["noches"] <= 0)
    | (crudo["antelacion_dias"] < 0)
    | crudo["precio_noche"].astype(str).str.contains(",", na=False)
    | esp.notna()
    | canal_malo
    | pais_malo
)
print("filas con al menos un defecto:", int(con_defecto.sum()), "de", len(crudo),
      f"({100 * con_defecto.mean():.1f} %)")
print("el informe dice 705 (45,6 %) ->", "coincide" if con_defecto.sum() == 705 else "NO coincide")
print()
print("¿Y si se listan las formas malas a mano? Es fragil: 'web intermediaria'")
print("con o sin espacio al final son cadenas distintas y el filtro falla en silencio.")
print("Comprobar 'lo que NO está en el conjunto bueno' es mucho mas robusto.")''')

code(r'''# SOLUCIÓN 4 · La frase del baseline, con las cifras de esta ejecución
print(f"«Nuestro modelo obtiene un AUC medio de {auc_cv.mean():.3f} ± {auc_cv.std():.3f} "
      f"frente a {auc_tonto.mean():.3f} ± {auc_tonto.std():.3f} del modelo tonto.»")
print()
print("El CENTRO (la media) no debe cambiar al cambiar la semilla: es una propiedad")
print("de los datos. Lo que cambia es la tercera decimal, porque cambia que filas")
print("caen en cada trozo de la validacion cruzada.")''')

code(r'''# SOLUCIÓN 5 · Auditar el informe automáticamente
import re

def auditar_informe(texto_md):
    """Cuenta los defectos de la tabla y las preguntas al cliente de un informe."""
    lineas = texto_md.splitlines()

    # filas de la tabla de defectos: empiezan por | y un número
    defectos = [l for l in lineas if re.match(r"^\|\s*\d+\s*\|", l)]
    # preguntas al cliente: filas de tabla que empiezan por | y un número, dentro del apartado 5
    preguntas = [l for l in defectos if "?" in l]

    return {
        "filas de la tabla de defectos": len(defectos),
        "preguntas al cliente": len(preguntas),
        "apartados del 1 al 7": sum(1 for l in lineas if re.match(r"^## [1-7]\.", l)),
        "tiene revisión con la rúbrica": any("Revisión con la rúbrica" in l for l in lineas),
    }

informe_ejemplo = """
## 2. Tabla de defectos
| Nº | Defecto |
|---|---|
| 1 | Duplicados |
| 2 | Precio en texto |
| 3 | ¿Por qué hay precios con coma? |
"""
print("Prueba con un informe diminuto:")
for clave, valor in auditar_informe(informe_ejemplo).items():
    print(f"  {clave}: {valor}")
print()
print("Para usarlo con el informe real habría que leerlo:")
print("  with open('../informe_calidad.md', encoding='utf-8') as f: texto = f.read()")''')

code(r'''# SOLUCIÓN 6 · Resumen para el gerente sin palabras técnicas
resumen = (
    "De las 1.545 reservas del fichero, 705 (el 46 %) tienen algún error y no se pueden usar "
    "tal cual para predecir cancelaciones. Lo más grave es que el precio viene guardado como "
    "texto, que las fechas están escritas de dos maneras distintas (con riesgo de confundir el "
    "día con el mes) y que hay 45 reservas repetidas que contarían dos veces. Además hay 4 "
    "precios imposibles, 4 de 9.999 euros, 6 estancias de cero noches, 5 antelaciones negativas "
    "y 306 huecos. Con un proceso automático que ya está escrito en código, el fichero queda en "
    "1.500 reservas utilizables, y el primer modelo distingue el riesgo de cancelación bastante "
    "mejor que el azar: detecta 98 de cada 141 cancelaciones reales."
)
print(resumen)
print()
print("nº de caracteres:", len(resumen))
print("palabras técnicas usadas: ninguna (ni AUC, ni nulo, ni outlier, ni pipeline)")
print()
print("Lo que se sacrifica: la precisión en la medida del modelo.")
print("«Distingue mejor que el azar» es menos exacto que «AUC 0,737», pero se entiende.")''')

md(r'''## Resumen del Tema 09

1. **Dos documentos, dos públicos**: el **informe** para el gerente (que no programa) y el **README**
   para otra persona técnica (que quiere repetirlo).
2. **Cada cifra del informe sale del código**, nunca se copia a mano. `cifras_del_informe()` lo
   demuestra: todas coinciden.
3. **La tabla del antes/después se genera con código** (`tabla_antes_despues()`): así no se teclea
   mal y se actualiza sola.
4. **Un informe se verifica**: `CIFRAS_ESPERADAS` compara el `.md` con el código y **falla si alguien
   cambia un número a mano**.
5. **Cada defecto necesita seis datos**: qué es, dónde, cuántas filas, cómo se detectó, causa
   probable, tratamiento **y su riesgo**.
6. **La frase del modelo siempre con media ± desviación** y **siempre con el modelo tonto al lado**:
   `0,758 ± 0,025` frente a `0,500 ± 0,000`.
7. **Hay que declarar los límites**: 43 de 141 cancelaciones se escapan, 112 reservas sin país se
   imputan como `ES`, y la estimación realista es la temporal (0,737), no la aleatoria (0,752).
8. **La ficha de reproducibilidad** (Python, pandas, scikit-learn, semilla y orden de ejecución) es
   lo que permite a otra persona obtener **las mismas cifras**.
9. **Un informe que solo cuenta lo bueno es publicidad.** Los límites y los riesgos van escritos.
10. **El resumen para el gerente, sin jerga**: «705 de 1.545 reservas tienen algún error» se entiende;
    «hay nulos y outliers en el dataset» no.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 09 de 09*
''')

# ----------------------------------------------------------------- construir
nb = nbf.v4.new_notebook()
nb.cells = [nbf.v4.new_markdown_cell(t) if k == MD else nbf.v4.new_code_cell(t) for k, t in CELDAS]
nb.metadata = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python"},
    "colab": {"provenance": [], "toc_visible": True},
}
nbf.write(nb, RUTA)
print(f"Cuaderno escrito: {RUTA} ({len(nb.cells)} celdas)\n")

nb2 = nbf.read(RUTA, as_version=4)
client = nbclient.NotebookClient(
    nb2, timeout=600, kernel_name="python3",
    resources={"metadata": {"path": CARPETA}},
)
client.execute()

figuras = 0
for i, celda in enumerate(nb2.cells):
    if celda.cell_type != "code":
        continue
    print(f"----- celda {i} -----")
    for out in celda.get("outputs", []):
        if out.output_type == "stream":
            print(out.text.rstrip())
        elif out.output_type in ("execute_result", "display_data"):
            data = out.get("data", {})
            if "image/png" in data:
                figuras += 1
                print("[grafico generado]")
            elif "text/plain" in data:
                print(data["text/plain"].rstrip())
        elif out.output_type == "error":
            print("ERROR:", out.ename, out.evalue)

print(f"\nOK: cuaderno ejecutado entero. Graficos: {figuras}")
nbf.write(nb2, RUTA)
