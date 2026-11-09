"""Construye y ejecuta Solucion/reto_S06.ipynb (herramienta interna del harness, no es entregable).

Nota de mantenimiento: los textos de las celdas se escriben entre r''' ... ''' porque el codigo
del cuaderno contiene docstrings con comillas triples.
"""
import os
import nbformat as nbf
import nbclient

# Se sube por el árbol hasta encontrar la carpeta que contiene "Solucion",
# así el script funciona esté donde esté.
DIR = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(DIR, "Solucion")):
    DIR = os.path.dirname(DIR)
    if DIR in ("", os.path.dirname(DIR)):
        raise RuntimeError("No encuentro la carpeta Solucion")
RUTA = os.path.join(DIR, "Solucion", "reto_S06.ipynb")

MD, CODE = "markdown", "code"
CELDAS = []


def md(t):
    CELDAS.append((MD, t.strip("\n")))


def code(t):
    CELDAS.append((CODE, t.strip("\n")))


# ----------------------------------------------------------------- PASO 0
md(r'''# Reto S06 · Datos sucios, cliente impaciente

**Equipo AZUL** · Nauzet y Juanjo
**Sprint:** S06 · Datos listos para modelar · **Nivel:** extra
**Pregunta guía:** ¿están los datos en condiciones de entrenar un modelo fiable?

**Cliente:** TurisData Canarias nos manda `reservas_sucio.csv`, un fichero de reservas
exportado **a mano desde varios sistemas**. Nos pide dos cosas:

1. Un **informe corto** de qué está mal en los datos y por qué (`informe_calidad.md`).
2. Un **proceso automático** que limpie el fichero siempre igual y entrene un primer
   modelo de referencia (`limpiar_reservas` + `Pipeline` + `baseline`).

Este cuaderno sigue los 5 pasos oficiales del reto:

| Paso | Qué se hace | Celdas |
|---|---|---|
| 1 | Planning y roles (fuera del cuaderno) | — |
| 2 | Inventario de defectos: mirar antes de tocar | 1–10 |
| 3 | `limpiar_reservas` y partición *train*/*test* | 11–15 |
| 4 | `Pipeline`, *baseline*, validación cruzada y extras | 16–22 |
| 5 | IA responsable y versiones | 23–25 |

> **Cómo se ejecuta:** *Entorno de ejecución → Reiniciar y ejecutar todo*.
> Se ejecuta **de arriba abajo**: cada celda usa nombres que crean las anteriores.
> Regla de oro: **toda corrección va escrita en código**, nunca editando el CSV a mano.''')

code(r'''# CELDA 1 · Preparación. Ejecuta esta celda siempre la primera.
import os, sys, urllib.request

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

# crudo = la tabla TAL Y COMO LLEGA del cliente. No se modifica nunca.
crudo = pd.read_csv(dato("reservas_sucio.csv"))
print(crudo.shape)''')

# ----------------------------------------------------------------- PASO 2
md(r'''---
# Paso 2 · Inventario de defectos

**Qué hacemos:** mirar los datos con una lista de comprobación, **sin arreglar nada todavía**.
**Para qué sirve:** es como revisar un coche usado antes de comprarlo: primero se anota cada
fallo (qué es, dónde está, cuántas filas afecta y cómo se ha visto) y solo después se repara.

Las ocho familias de defecto que hay que revisar son: **duplicados · tipos incorrectos ·
formatos de fecha · categorías inconsistentes · valores imposibles · outliers · nulos ·
incoherencias entre columnas**.
''')

code(r'''# CELDA 2 · Estado de cada columna: tipo, huecos y valores distintos
def resumen_calidad(tabla):
    """Una fila por columna: tipo de dato, nulos, % de nulos y cuántos valores distintos."""
    return pd.DataFrame({
        "tipo": tabla.dtypes.astype(str),
        "nulos": tabla.isna().sum(),
        "pct_nulos": (tabla.isna().mean() * 100).round(2),
        "distintos": tabla.nunique(),
    })

resumen_calidad(crudo)''')

code(r'''# CELDA 3 · Mínimo, máximo y media de las columnas numéricas
crudo.describe().round(1)''')

code(r'''# CELDA 4 · Duplicados, precios en texto y formatos de fecha
print("Filas duplicadas exactas:", crudo.duplicated().sum())
print("Precios escritos con coma:", crudo["precio_noche"].astype(str).str.contains(",").sum())

# Los DOS formatos de fecha, cada uno probado por separado (errors="coerce" no rompe la celda)
iso = pd.to_datetime(crudo["fecha_reserva"], format="%Y-%m-%d", errors="coerce")
espanol = pd.to_datetime(crudo["fecha_reserva"], format="%d/%m/%Y", errors="coerce")
print("Fechas ISO:", iso.notna().sum(),
      "· dd/mm/aaaa:", espanol.notna().sum(),
      "· sin leer:", (iso.isna() & espanol.isna()).sum())

crudo[["fecha_reserva", "precio_noche"]].head(8)''')

code(r'''# CELDA 5 · Categorías inconsistentes: lo mismo escrito de varias formas
print(crudo["canal"].value_counts().to_string())
print()
print(crudo["pais_origen"].value_counts(dropna=False).to_string())''')

code(r'''# CELDA 6 · El resto de columnas de texto
for columna in ["tipo_habitacion", "regimen", "tarifa", "deposito"]:
    print(f"-- {columna} ({crudo[columna].nunique()} distintos) --")
    print(crudo[columna].value_counts(dropna=False).to_string())
    print()''')

code(r'''# CELDA 7 · Valores imposibles
precio = pd.to_numeric(crudo["precio_noche"].astype(str).str.replace(",", "."), errors="coerce")
print(precio.describe().round(1).to_string())
print("Precios <= 0:", (precio <= 0).sum(), "· precios > 1000:", (precio > 1000).sum())
print("Noches <= 0:", (crudo["noches"] <= 0).sum())
print("Antelaciones negativas:", (crudo["antelacion_dias"] < 0).sum())''')

code(r'''# CELDA 8 · Outliers: el diagrama de caja. Los puntos sueltos son los valores extremos.
precio_ok = precio[precio.between(1, 1000)]
fig, ejes = plt.subplots(1, 2, figsize=(11, 3.5))
sns.boxplot(x=precio_ok, ax=ejes[0], color="#8ecae6")
ejes[0].set(title="Precio de todas las reservas", xlabel="Precio por noche (€)")
sns.boxplot(x=precio_ok, y=crudo.loc[precio_ok.index, "tipo_habitacion"], ax=ejes[1], color="#8ecae6")
ejes[1].set(title="Precio por tipo de habitación", xlabel="Precio por noche (€)",
            ylabel="Tipo de habitación")
plt.tight_layout()
plt.show()''')

code(r'''# CELDA 9 · Nulos e incoherencias entre columnas
nulos = crudo.isna().sum()
print(nulos[nulos > 0])

fecha_reserva = iso.fillna(espanol)                      # una fecha de reserva para cada fila
fecha_llegada = pd.to_datetime(crudo["fecha_llegada"], format="%Y-%m-%d")
antelacion_calculada = (fecha_llegada - fecha_reserva).dt.days
print("Antelaciones que no cuadran con las fechas:",
      (antelacion_calculada != crudo["antelacion_dias"]).sum())''')

code(r'''# CELDA 10 · Comprobaciones extra (nivel extra): tipos y huecos que no se ven a simple vista
print("adultos: tipo", crudo["adultos"].dtype, "· nulos", crudo["adultos"].isna().sum(),
      "· valores", sorted(crudo["adultos"].dropna().unique()))

print("id_reserva distintos:", crudo["id_reserva"].nunique(), "de", len(crudo),
      "filas ->", crudo["id_reserva"].duplicated().sum(), "identificadores repetidos")

print("precio_noche es de tipo", crudo["precio_noche"].dtype, "(un precio deberia ser numerico)")

print("peticiones_especiales:", sorted(crudo["peticiones_especiales"].unique()),
      "· cliente_repetidor:", sorted(crudo["cliente_repetidor"].unique()),
      "· cancelaciones_previas:", sorted(crudo["cancelaciones_previas"].unique()))
print("proporcion de canceladas:", round(crudo["cancelada"].mean(), 3))''')

md(r'''## Inventario de defectos encontrados

Diez defectos, uno por cada familia de la plantilla:

| Nº | Defecto | Columna(s) | Filas afectadas | Familia |
|---|---|---|---|---|
| 1 | **Filas duplicadas exactas** (90 filas implicadas en 35 grupos; sobran 45) | todas | 45 | duplicados |
| 2 | **`precio_noche` guardado como texto**, 153 de ellos con coma decimal (`52,7`) | `precio_noche` | 153 | tipos incorrectos |
| 3 | **Dos formatos de fecha** en la misma columna (`2025-11-09` y `19/11/2024`) | `fecha_reserva` | 154 | formatos de fecha |
| 4 | `canal` con 9 formas de escribir 4 valores (mayúsculas y espacios) | `canal` | 135 | categorías inconsistentes |
| 5 | `pais_origen` con 12 formas de escribir 8 valores (`España`/`es`/`ES`) | `pais_origen` | 94 | categorías inconsistentes |
| 6 | Precios imposibles: dos de `-50` y dos de `0` | `precio_noche` | 4 | valores imposibles |
| 7 | Precios extremos (*outliers*): cuatro de `9999` | `precio_noche` | 4 | outliers |
| 8 | Estancias imposibles: cuatro de `-2` noches y dos de `0` | `noches` | 6 | valores imposibles |
| 9 | `antelacion_dias` igual a `-3` en 5 filas; no cuadra con las fechas | `antelacion_dias` | 5 | incoherencias entre columnas |
| 10 | Casillas vacías: `adultos` 46, `regimen` 61, `pais_origen` 115, `precio_noche` 84 | 4 columnas | 306 casillas | nulos |

**Lo más grave** (los tres que se destacan en el informe): **el precio guardado como texto**
(sin convertirlo, el modelo no puede usarlo), **las fechas en dos formatos** (se pueden leer
mal y cambiar día por mes) y **los duplicados** (cuentan dos veces la misma reserva).

**Cuánto está afectado:** 705 de las 1545 filas (**45,6 %**) tienen al menos un defecto.
Es decir, el fichero **no se puede usar tal cual**: más de la mitad de las filas necesita corrección.

*(La tabla completa con causa probable, tratamiento y riesgo está en `informe_calidad.md`.)*''')

# ----------------------------------------------------------------- PASO 3
md(r'''---
# Paso 3 · Función de limpieza y partición *train* / *test*

**Qué hacemos:** escribir `limpiar_reservas`, una **sola** función que aplica todos los
tratamientos del Paso 2 y devuelve la tabla limpia **más un resumen** de lo que ha cambiado.
Después partimos los datos en *train* (entrenar) y *test* (examinar al final).

**Para qué sirve:** una función de limpieza es como un programa de lavado: metéis la ropa
sucia, lo ponéis en marcha y sale limpia **siempre igual**, y la prenda original no se
estropea porque se lava una copia. Así, cada vez que el cliente mande un fichero igual de
sucio, no hay que repetir el trabajo a mano.

**La regla que hace que esto sea honesto:** la función solo aplica **reglas fijas**
(«el precio va entre 20 y 1000 €»), nunca cosas aprendidas de los datos como una media o
una mediana. Lo que se aprende de los datos se hace después, **dentro del *pipeline***, y
solo con *train*. Si calculáramos aquí la mediana con **todos** los datos, ya habría
**fuga de datos** (*data leakage*) antes de empezar.
''')

code(r'''# CELDA 11 · La función de limpieza: una sola, con docstring, sobre una copia
EQUIV_PAIS = {"es": "ES", "españa": "ES", "uk": "UK", "reino unido": "UK", "de": "DE",
              "nl": "NL", "it": "IT", "fr": "FR", "nordicos": "Nordicos", "otros": "otros"}

def limpiar_reservas(tabla):
    """Limpia reservas_sucio.csv con reglas fijas y devuelve (tabla_limpia, resumen).

    No modifica la tabla que recibe: trabaja sobre una copia.
    Solo aplica reglas que no dependen de los datos (no calcula medias ni medianas).
    El resumen cuenta lo que ha cambiado: filas quitadas, valores imposibles pasados a nulo, etc.
    """
    t = tabla.copy()
    resumen = {"filas_antes": len(t)}

    # Defecto 1 · duplicados exactos
    t = t.drop_duplicates().reset_index(drop=True)
    resumen["duplicados_quitados"] = resumen["filas_antes"] - len(t)

    # Defectos 2 y 3 · precio en texto (con coma) y fechas en dos formatos
    t["precio_noche"] = pd.to_numeric(t["precio_noche"].astype(str).str.replace(",", "."), errors="coerce")
    iso = pd.to_datetime(t["fecha_reserva"], format="%Y-%m-%d", errors="coerce")
    espanol = pd.to_datetime(t["fecha_reserva"], format="%d/%m/%Y", errors="coerce")
    t["fecha_reserva"] = iso.fillna(espanol)
    t["fecha_llegada"] = pd.to_datetime(t["fecha_llegada"], format="%Y-%m-%d")

    # Defectos 4 y 5 · categorías inconsistentes
    t["canal"] = t["canal"].str.strip().str.lower().str.replace(" ", "_")
    t["pais_origen"] = t["pais_origen"].str.strip().str.lower().map(EQUIV_PAIS)

    # Defectos 6, 7 y 8 · valores imposibles y outliers: pasan a nulo, NO se borra la fila
    nulos_antes = t[["precio_noche", "noches"]].isna().sum().sum()
    t["precio_noche"] = t["precio_noche"].where(t["precio_noche"].between(20, 1000))
    t["noches"] = t["noches"].where(t["noches"].between(1, 60))
    resumen["imposibles_a_nulo"] = int(t[["precio_noche", "noches"]].isna().sum().sum() - nulos_antes)

    # Defecto 9 · antelación: se recalcula desde las fechas, nunca se copia
    antelacion_vieja = t["antelacion_dias"]
    t["antelacion_dias"] = (t["fecha_llegada"] - t["fecha_reserva"]).dt.days
    resumen["antelaciones_recalculadas"] = int((t["antelacion_dias"] != antelacion_vieja).sum())

    # Columna nueva: el mes de llegada (la estacionalidad suele explicar cancelaciones)
    t["mes_llegada"] = t["fecha_llegada"].dt.month

    resumen["filas_despues"] = len(t)
    return t, resumen''')

code(r'''# CELDA 12 · Ejecutarla y leer el resumen. crudo NO cambia.
limpia, resumen = limpiar_reservas(crudo)
print(resumen)
print(crudo.shape, limpia.shape)''')

code(r'''# CELDA 13 · Antes y después (es el apartado 3 del informe)
antes_despues = pd.DataFrame({
    "antes": [len(crudo), crudo.duplicated().sum(),
              crudo["canal"].nunique(), crudo["pais_origen"].nunique()],
    "después": [len(limpia), limpia.duplicated().sum(),
                limpia["canal"].nunique(), limpia["pais_origen"].nunique()],
}, index=["filas", "duplicados", "valores distintos de canal", "valores distintos de país"])
antes_despues''')

code(r'''# CELDA 14 · Qué pasa con los huecos y comprobación de las fechas
nulos = pd.DataFrame({"antes": crudo.isna().sum(), "después": limpia[crudo.columns].isna().sum()})
print(nulos[nulos.sum(axis=1) > 0])

# Si el día y el mes se hubieran cambiado, el año se saldría de este rango
print("fechas de reserva:", limpia["fecha_reserva"].min().date(), "->", limpia["fecha_reserva"].max().date())''')

code(r'''# CELDA 15 · Elegir las columnas y separar train / test
# La pregunta para cada columna: ¿este dato se conoce AL RESERVAR?
excluidas = {
    "cancelada":       "es lo que queremos predecir (y)",
    "id_reserva":      "un número de identificación no predice nada",
    "fecha_reserva":   "ya está resumida en antelacion_dias",
    "fecha_llegada":   "ya está resumida en antelacion_dias y en mes_llegada",
}
for columna, motivo in excluidas.items():
    print(f"- fuera {columna}: {motivo}")
print()

columnas_num = ["antelacion_dias", "noches", "adultos", "ninos", "precio_noche",
                "peticiones_especiales", "cliente_repetidor", "cancelaciones_previas", "mes_llegada"]
columnas_cat = ["tipo_habitacion", "regimen", "canal", "pais_origen", "tarifa", "deposito"]
X = limpia[columnas_num + columnas_cat]
y = limpia["cancelada"]

from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=SEMILLA, stratify=y)
print(X_train.shape, X_test.shape)
print(round(y_train.mean(), 3), round(y_test.mean(), 3))''')

md(r'''## Qué ha conseguido `limpiar_reservas`

| | Antes | Después |
|---|---|---|
| Filas | 1545 | **1500** |
| Duplicados | 45 | **0** |
| Valores distintos de `canal` | 9 | **4** |
| Valores distintos de `pais_origen` | 12 | **8** |
| Nulos en `adultos` | 46 | 46 |
| Nulos en `regimen` | 61 | 59 |
| Nulos en `pais_origen` | 115 | 112 |
| Nulos en `precio_noche` | 84 | 87 |
| Nulos en `noches` | 0 | 6 |
| Fechas de reserva | — | 2024-01-01 → 2025-12-30 |

**Cómo se leen los nulos** (es la parte que más cuesta y la que más se pregunta):

- **`noches` sube de 0 a 6**: son las 6 estancias imposibles (−2 y 0 noches) que pasamos a nulo.
- **`precio_noche` sube de 84 a 87**: +8 por los 4 precios ≤ 0 y los 4 de 9999, −5 porque cinco
  de las filas duplicadas que hemos quitado ya tenían el precio vacío. (84 + 8 − 5 = 87.)
- **`regimen` baja de 61 a 59** y **`pais_origen` de 115 a 112**: al quitar los duplicados se van
  también sus huecos (2 y 3 filas respectivamente). **`adultos` no cambia**: ninguno de los
  duplicados tenía el `adultos` vacío.
- **Los huecos no se rellenan en la limpieza.** Eso lo hará el *pipeline* del Paso 4, ajustando
  **solo con *train***. Rellenarlos aquí ya sería fuga de datos.

Y el **14 de «imposibles a nulo»** son exactamente los 4 precios ≤ 0 + los 4 precios de 9999 +
las 6 noches ≤ 0 del inventario. Las **5 antelaciones recalculadas** son las 5 filas con
`antelacion_dias = -3`.

**Tres decisiones que hay que saber justificar:**

1. **No se borra ninguna fila por tener un valor imposible.** Solo se quitan las 45 duplicadas
   (que sí son filas repetidas), y se cuentan. Un precio negativo no invalida el resto de la
   reserva: se pone el precio a nulo y se conserva la fila.
2. **Los huecos no se rellenan aquí**, por lo dicho arriba: sería fuga.
3. **Se separa *train*/*test* antes de calcular nada.** 1200 reservas para entrenar, 300
   apartadas para examinar al final. `stratify=y` mantiene la misma proporción de canceladas
   en las dos partes (0,471 frente a 0,470), así que la comparación será justa.''')

# ----------------------------------------------------------------- PASO 4
md(r'''---
# Paso 4 · *Pipeline*, *baseline* y validación cruzada

**Qué hacemos:** montar una **cadena de montaje** (*pipeline*) que rellene los huecos, iguale
las escalas y convierta el texto en números; añadir un **modelo tonto** (*baseline*) y una
regresión logística; y compararlos con **validación cruzada**.

**Para qué sirve:** un *pipeline* se monta una vez y se reutiliza igual siempre; y comparar
contra el modelo tonto es lo único que responde a la pregunta del sprint:
**¿el modelo mejora de verdad o solo parece?**

**La idea que lo hace honesto (fuga de datos):** el rellenado de huecos y el escalado
**aprenden** de los datos (una mediana, una media, una desviación). Si los metemos **dentro**
del *pipeline*, en cada vuelta de la validación cruzada aprenden **solo de los 4 trozos de
entrenamiento** y la nota es honesta. Si los calculamos fuera, con todos los datos, el *test*
se cuela en el entrenamiento: eso es **fuga de datos** (*data leakage*).''')

code(r'''# CELDA 16 · El preprocesado: una ventanilla para números y otra para texto
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

preprocesado = ColumnTransformer([
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")),        # huecos -> mediana
                      ("esc", StandardScaler())]),                      # misma escala
     columnas_num),
    ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")), # huecos -> lo mas comun
                      ("oh", OneHotEncoder(handle_unknown="ignore"))]), # texto -> 0 y 1
     columnas_cat),
])''')

code(r'''# CELDA 17 · El modelo y el modelo tonto, con la MISMA cadena de preparación
from sklearn.linear_model import LogisticRegression
from sklearn.dummy import DummyClassifier

modelo = Pipeline([("prep", preprocesado), ("clf", LogisticRegression(max_iter=1000))])
tonto = Pipeline([("prep", preprocesado), ("clf", DummyClassifier(strategy="prior"))])

# Solo para mirar el efecto del preprocesado en las columnas (fit_transform sobre TRAIN)
matriz = preprocesado.fit_transform(X_train)
print(X_train.shape, "->", matriz.shape)''')

code(r'''# CELDA 18 · Validación cruzada con AUC (la métrica principal del paso)
from sklearn.model_selection import StratifiedKFold, cross_val_score

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
auc_tonto = cross_val_score(tonto, X_train, y_train, cv=cv, scoring="roc_auc")
auc_modelo = cross_val_score(modelo, X_train, y_train, cv=cv, scoring="roc_auc")

print("AUC tonto :", np.round(auc_tonto, 3))
print("AUC modelo:", np.round(auc_modelo, 3))

resultados = pd.DataFrame({
    "media": [auc_tonto.mean(), auc_modelo.mean()],
    "desviación": [auc_tonto.std(), auc_modelo.std()],
}, index=["modelo tonto", "regresión logística"]).round(3)
resultados''')

code(r'''# CELDA 19 · La misma comparación con F1, para decidir con dos métricas
f1_tonto = cross_val_score(tonto, X_train, y_train, cv=cv, scoring="f1")
f1_modelo = cross_val_score(modelo, X_train, y_train, cv=cv, scoring="f1")

comparativa = pd.DataFrame({
    "AUC media": [auc_tonto.mean(), auc_modelo.mean()],
    "AUC desv.": [auc_tonto.std(), auc_modelo.std()],
    "F1 media": [f1_tonto.mean(), f1_modelo.mean()],
    "F1 desv.": [f1_tonto.std(), f1_modelo.std()],
}, index=["modelo tonto", "regresión logística"]).round(3)
comparativa''')

code(r'''# CELDA 20 · El test se toca UNA sola vez, al final (nunca para decidir)
from sklearn.metrics import roc_auc_score, f1_score, confusion_matrix

modelo.fit(X_train, y_train)
probabilidad = modelo.predict_proba(X_test)[:, 1]
prediccion = modelo.predict(X_test)

print("AUC en test:", round(roc_auc_score(y_test, probabilidad), 3))
print("F1  en test:", round(f1_score(y_test, prediccion), 3))
print()
print("matriz de confusión (filas = realidad, columnas = predicción):")
print(pd.DataFrame(confusion_matrix(y_test, prediccion),
                   index=["no cancela", "cancela"], columns=["no cancela", "cancela"]))''')

code(r'''# CELDA 21 · NIVEL EXTRA · prueba de la fuga: ¿qué pasa si escalo con TODOS los datos?
from sklearn.base import clone

# MAL: el preprocesado aprende (medianas, medias, desviaciones) con train + test
preprocesado_fuga = clone(preprocesado)
preprocesado_fuga.fit(X)                      # <-- aquí se cuela el test
X_train_fuga = preprocesado_fuga.transform(X_train)

auc_fuga = cross_val_score(LogisticRegression(max_iter=1000),
                           X_train_fuga, y_train, cv=cv, scoring="roc_auc")

print("AUC correcto (pipeline dentro):", round(auc_modelo.mean(), 5))
print("AUC con fuga (escalado con X):  ", round(auc_fuga.mean(), 5))
print("Diferencia:                     ", round(auc_fuga.mean() - auc_modelo.mean(), 5))''')

code(r'''# CELDA 22 · NIVEL EXTRA · partición temporal: entrenar con el pasado, examinar con el futuro
ordenado = limpia.sort_values("fecha_reserva").reset_index(drop=True)
corte = int(len(ordenado) * 0.8)
train_t, test_t = ordenado.iloc[:corte], ordenado.iloc[corte:]

X_train_t, y_train_t = train_t[columnas_num + columnas_cat], train_t["cancelada"]
X_test_t, y_test_t = test_t[columnas_num + columnas_cat], test_t["cancelada"]

print("train temporal:", X_train_t.shape, "test temporal:", X_test_t.shape)
print("fechas train:", train_t["fecha_reserva"].min().date(), "->", train_t["fecha_reserva"].max().date())
print("fechas test :", test_t["fecha_reserva"].min().date(), "->", test_t["fecha_reserva"].max().date())
print("canceladas: train", round(y_train_t.mean(), 3), "· test", round(y_test_t.mean(), 3))

modelo_temporal = clone(modelo)
modelo_temporal.fit(X_train_t, y_train_t)
auc_aleatorio = roc_auc_score(y_test, probabilidad)
auc_temporal = roc_auc_score(y_test_t, modelo_temporal.predict_proba(X_test_t)[:, 1])
print()
print("AUC en test aleatorio:", round(auc_aleatorio, 3))
print("AUC en test temporal :", round(auc_temporal, 3))''')

md(r'''## El resultado, en una frase (la que va al informe)

> «Nuestro modelo obtiene un **AUC medio de 0,758 ± 0,025** frente a **0,500 ± 0,000** del
> modelo tonto. Eso significa que **ordena las reservas mucho mejor que el azar**: el modelo
> tonto no distingue nada (0,5 es puro azar), y el nuestro acierta a poner delante las
> reservas que se van a cancelar.»

Y con F1: **0,660 ± 0,029** frente a **0,000** del modelo tonto.

**Cómo se leen estas dos métricas** (no son lo mismo y conviene saber por qué):

| Métrica | Qué mide | 0,5 / 0 | Cuándo usarla |
|---|---|---|---|
| **AUC** (`roc_auc`) | Si el modelo **ordena** bien: pone delante las que se cancelan | 0,5 = azar | Cuando importa **priorizar** a quién llamar primero (el hotel llama a los clientes de más riesgo) |
| **F1** | Equilibrio entre *precisión* y *recall* de la clase «cancela» | 0 = no acierta ninguna | Cuando hay que **decidir sí o no** con un umbral concreto |

El modelo tonto da **0,000 en F1** porque nunca predice «cancela»: siempre apunta a la clase
más frecuente del *train* (`no cancela`, 52,9 %). Ese es exactamente el «suelo» del que hay
que salir.

**El test se ha tocado una sola vez**, al final, y solo para informar. Si hubiéramos mirado el
test antes para elegir el modelo o los parámetros, ya no sería un examen sorpresa.

## Los dos extras: fuga de datos y partición temporal

**1 · La prueba de la fuga (celda 21).** Escalar e imputar con **todos** los datos
(`preprocesado_fuga.fit(X)`) da **0,7582** frente a **0,7581** del método correcto: una
diferencia de **0,0001**. Casi nada, y **eso es justo lo peligroso**: la fuga no siempre da un
número escandaloso, da un número **ligeramente optimista** que nadie detecta mirando la tabla.
Por eso la regla no es «comprobar si mejora mucho», es **meter siempre la preparación dentro del
*pipeline* y ajustar solo con *train***. Y aquí la fuga es pequeña porque la mediana y la media
de este fichero apenas cambian si se añade el *test*; con datos que cambian con el tiempo (como
los de este hotel) el efecto puede ser mucho mayor.

**2 · La partición temporal (celda 22).** Para un hotel, las reservas llegan **en orden de
fecha**. Si partimos al azar, podemos entrenar con reservas de diciembre de 2025 y examinar con
las de enero de 2024: el modelo «conoce el futuro». La partición temporal entrena con las
reservas **más antiguas** (2024-01-01 → 2025-08-07) y examina con las **más recientes**
(2025-08-08 → 2025-12-30), que es justo lo que hará en producción.

| | Test aleatorio | Test temporal |
|---|---|---|
| AUC | 0,752 | **0,737** |
| Canceladas en el *test* | 47,0 % | **50,0 %** |

El AUC **baja un poco** (0,752 → 0,737) y eso es **normal y sano**: en el test temporal el
modelo se enfrenta a un periodo que no ha visto y con más cancelaciones (50 % frente al 46,3 %
del *train*). La nota aleatoria (0,752) era algo **optimista** porque mezclaba pasado y futuro.
Conclusión honesta para el informe: **el modelo sirve (0,74–0,75 de AUC, muy por encima del
0,50 del azar), pero la estimación realista es la temporal, no la aleatoria**.''')

# ----------------------------------------------------------------- PASO 5
md(r'''---
# Paso 5 · IA responsable y comprobaciones finales

**Qué hacemos:** responder con **números de este dataset** a la pregunta de IA responsable
(¿qué pasa si el país de origen se imputa mal?, ¿podría el modelo discriminar por
nacionalidad?), aplicar **una medida** y evaluarla, y apuntar las versiones.

**Para qué sirve:** un modelo puede tratar peor a un grupo de gente sin que nadie lo haya
decidido. En este fichero, `pais_origen` es la columna con más riesgo: falta en el **7,4 %** de
las reservas y hay países con tasas de cancelación muy distintas. Si el modelo la usa, puede
acabar penalizando a quien reserva desde un sitio concreto.''')

code(r'''# CELDA 23 · El país de origen, con números: tasa de cancelación y huecos
print(limpia.groupby("pais_origen")["cancelada"].agg(["mean", "count"]).round(2))
print()
print("reservas sin país:", limpia["pais_origen"].isna().sum(),
      "(el", round(limpia["pais_origen"].isna().mean() * 100, 1), "% del total)")''')

code(r'''# CELDA 24 · NIVEL EXTRA · medida aplicada y evaluada: el modelo SIN pais_origen
def construir_modelo(cols_cat):
    """Monta el mismo pipeline (imputar + escalar + codificar) para las columnas indicadas."""
    pre = ColumnTransformer([
        ("num", Pipeline([("imp", SimpleImputer(strategy="median")),
                          ("esc", StandardScaler())]), columnas_num),
        ("cat", Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                          ("oh", OneHotEncoder(handle_unknown="ignore"))]), cols_cat),
    ])
    return Pipeline([("prep", pre), ("clf", LogisticRegression(max_iter=1000))])

sin_pais = [c for c in columnas_cat if c != "pais_origen"]
modelo_sin_pais = construir_modelo(sin_pais)
auc_sin_pais = cross_val_score(modelo_sin_pais, X_train[columnas_num + sin_pais],
                               y_train, cv=cv, scoring="roc_auc")

comparacion_pais = pd.DataFrame({
    "media": [auc_modelo.mean(), auc_sin_pais.mean()],
    "desviación": [auc_modelo.std(), auc_sin_pais.std()],
}, index=["con pais_origen", "sin pais_origen"]).round(3)
comparacion_pais''')

code(r'''# CELDA 25 · Versiones, para que otra persona pueda repetirlo
import sys, pandas, sklearn
print("Python:", sys.version.split()[0], "· pandas:", pandas.__version__, "· scikit-learn:", sklearn.__version__)''')

md(r'''## Qué dice el país de origen (y qué hacemos con él)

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

**Tres hechos que se leen en esta tabla, y ninguno es una opinión:**

1. **Hay mucha diferencia entre países**: Italia cancela el **60 %** y Países Bajos el **37 %**.
   23 puntos de diferencia sobre grupos pequeños (77 y 75 reservas), así que parte de esa
   diferencia puede ser simple casualidad muestral y no una «cultura de cancelación».
2. **Faltan 112 reservas sin país (7,5 %)**. El imputador del *pipeline* rellena con el valor
   más frecuente, que es **`ES`**: esas 112 reservas pasarían a contar como españolas **sin que
   nadie lo haya decidido**. Eso es mezclar información y nadie se enteraría.
3. **El modelo funciona igual sin el país**: **0,759 ± 0,026 sin `pais_origen`** frente a
   **0,758 ± 0,025 con él**. La diferencia (0,001) está muy dentro de la desviación, así que es
   ruido, no mejora.

**La medida que hemos aplicado y evaluado:** como `pais_origen` **no aporta precisión** y sí
aporta riesgo de trato desigual, **la decisión recomendada es dejarla fuera del modelo** (o
mantenerla solo para el análisis, nunca como variable predictora). Es la respuesta del nivel
extra: no basta con decir «podría discriminar», hay que **medirlo**.

**Columnas que NO deben usarse, y por qué:**

| Columna | Motivo |
|---|---|
| `cancelada` | Es la respuesta (`y`); usarla sería el error más grave posible |
| `id_reserva` | Identificador: no predice nada y memorizaría casos concretos |
| `pais_origen` | No mejora el modelo (0,759 sin él) y puede penalizar por nacionalidad |
| `peticiones_especiales` | Legítima, pero conviene revisarla: puede ser un indicador del tipo de cliente; se mantiene porque se conoce al reservar |

**Límites del modelo que hay que decirle al cliente:** predice con un AUC de ~0,74–0,75, es
decir, **ordena bien el riesgo pero no es una bola de cristal**: en el *test* acierta 98 de 141
cancelaciones (69 %) y se le escapan 43. Sirve para **priorizar a quién llamar primero**, no
para cancelar reservas automáticamente.''')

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

# ----------------------------------------------------------------- ejecutar
nb2 = nbf.read(RUTA, as_version=4)
client = nbclient.NotebookClient(
    nb2, timeout=600, kernel_name="python3",
    resources={"metadata": {"path": os.path.dirname(RUTA)}},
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

print(f"\nOK: el cuaderno se ha ejecutado entero. Graficos generados: {figuras}")

# guardar el cuaderno CON las salidas, como quedaria en Colab
nbf.write(nb2, RUTA)
