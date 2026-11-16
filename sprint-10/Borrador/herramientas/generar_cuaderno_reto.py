# -*- coding: utf-8 -*-
"""
Genera el cuaderno del reto `reto_vale_la_pena.ipynb` (EQUIPO AZUL · Nauzet y Juanjo).

El cuaderno respeta la estructura y los cuatro ejercicios con comprobación automática
del esqueleto oficial `S10_04_reto_vale_la_pena.ipynb` y añade lo que piden los seis
pasos del reto: variantes elegidas solo con la validación, diagnóstico del sobreajuste,
comparación con incertidumbre, coste, guardado/recarga del modelo y la variante de
precio por noche.

Este script solo ESCRIBE el cuaderno; después se ejecuta de arriba abajo con
`_ejecutar_reto.py` (nbclient) para dejar los resultados visibles.
"""
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # carpeta Solucion_010
DESTINO = os.path.join(RAIZ, "reto_vale_la_pena.ipynb")

M = "markdown"
C = "code"

celdas = []
def md(texto):
    celdas.append((M, texto.strip("\n")))
def code(texto):
    celdas.append((C, texto.strip("\n")))

# ===========================================================================
# Portada
# ===========================================================================
md(r"""
# S10 · Reto «¿Vale la pena la red?» — Entrega del EQUIPO AZUL

**Equipo:** EQUIPO AZUL · **Nauzet** y **Juanjo** · Sprint 10 · IFCD107
**Pregunta del cliente:** *¿debemos sustituir nuestro modelo de cancelaciones por una red neuronal, y a qué precio?*

Este cuaderno es la versión entregable del esqueleto oficial `S10_04_reto_vale_la_pena`. Se ejecuta
**de arriba abajo** (*Reiniciar y ejecutar todo*) con semillas fijas y contiene:

| Sección | Qué contiene | Paso del reto |
|---|---|---|
| 1 | Datos y **una única partición** (64 / 16 / 20 %) | Paso 1 |
| 2 | Función `evaluar` (**ejercicio 1**): todos los modelos se miden igual | Paso 1 |
| 3 | Referencia: boosting de árboles, con su tiempo | Paso 1 |
| 4 | El MLP base (**ejercicio 2**) y **2–3 variantes** elegidas **solo con la validación** | Pasos 2 y 3 |
| 5 | Curvas de aprendizaje y **diagnóstico** del sobreajuste (**ejercicio 3**) | Paso 4 |
| 6 | **Veredicto en la prueba, una sola vez**, con *bootstrap* (**ejercicio 4**), coste y guardado/recarga del modelo | Paso 5 |
| 6.3 | IA responsable: umbral de decisión y equidad por canal y país (medido en **validación**) | Paso 5 |
| 7 | Extra: variante de **regresión** (precio por noche) con el mismo rigor | Paso 5 |
| 8–10 | Recomendación para TurisData, preguntas de reflexión y resumen | Paso 6 |

**Reglas que se respetan en todo el cuaderno:** una sola partición para todos los modelos; el
escalador se ajusta **solo** con el entrenamiento (sin fugas); las variantes se eligen **solo** con la
validación; el conjunto de **prueba se mira una única vez**, en la sección 6; y cada comparación se da
con su incertidumbre (media ± desviación entre semillas y un intervalo *bootstrap*).
""")

# ===========================================================================
# Preparación
# ===========================================================================
code(r'''
# Preparación (ejecuta esta celda siempre la primera)
import os, urllib.request

BASE_URL = "https://raw.githubusercontent.com/cCoolBoox/IFCD107-alumnado/main/datos/"

def dato(nombre):
    """Devuelve la ruta local de un archivo de datos del curso (lo descarga si no está).

    Busca primero en la carpeta `data/` de la entrega (donde va `reservas_turisdata.csv`)
    y en las carpetas habituales del repositorio del curso; si no aparece, lo descarga.
    """
    for carpeta in ("data", "../data", "datos", "../datos", "../../datos", "../../../datos"):
        ruta = os.path.join(carpeta, nombre)
        if os.path.exists(ruta):
            return ruta
    os.makedirs("data", exist_ok=True)
    ruta = os.path.join("data", nombre)
    urllib.request.urlretrieve(BASE_URL + nombre, ruta)
    print("Datos descargados en", ruta)
    return ruta
''')

code(r'''
import os, time, platform
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
import tensorflow as tf
from tensorflow import keras
import sklearn
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import roc_auc_score, average_precision_score, f1_score, accuracy_score, mean_absolute_error

SEMILLA = 42
keras.utils.set_random_seed(SEMILLA)

print("Python      ", platform.python_version())
print("TensorFlow  ", tf.__version__)
print("Keras       ", keras.__version__)
print("scikit-learn", sklearn.__version__)
print("NumPy       ", np.__version__)
print("pandas      ", pd.__version__)
print("Semilla fija SEMILLA =", SEMILLA, "· semillas del MLP: 1, 2 y 3")
''')

# ===========================================================================
# 1 · Datos y partición
# ===========================================================================
md(r"""
## 1. Datos y partición (la misma para todos los modelos)

Comparar modelos con particiones distintas no es justo. Usamos **una** partición: 64 % entrenamiento,
16 % validación (decisiones y curvas) y 20 % prueba (veredicto final, una sola vez).

**Problema elegido: cancelaciones** (`cancelada`). Es el que el esqueleto oficial trae montado y el
que corresponde al modelo que TurisData ya tiene en producción. El precio por noche se resuelve como
extra en la sección 7.
""")

code(r'''
df = pd.read_csv(dato("reservas_turisdata.csv"), parse_dates=["fecha_llegada"])
df["mes_llegada"] = df["fecha_llegada"].dt.month
num = ["antelacion_dias", "noches", "adultos", "ninos", "peticiones_especiales", "cliente_repetidor",
       "cancelaciones_previas", "mes_llegada", "precio_noche"]
cat = ["tipo_habitacion", "regimen", "canal", "pais_origen", "tarifa", "deposito"]
X, y = df[num + cat], df["cancelada"].to_numpy()
X_res, X_pru, y_res, y_pru = train_test_split(X, y, test_size=0.2, random_state=SEMILLA, stratify=y)
X_ent, X_val, y_ent, y_val = train_test_split(X_res, y_res, test_size=0.2, random_state=SEMILLA, stratify=y_res)
pre = ColumnTransformer([("n", StandardScaler(), num), ("c", OneHotEncoder(handle_unknown="ignore"), cat)])
A_ent = pre.fit_transform(X_ent).astype("float32")     # el escalador se ajusta SOLO con el entrenamiento
A_val = pre.transform(X_val).astype("float32")
A_pru = pre.transform(X_pru).astype("float32")
print("Partición (entrenamiento, validación, prueba):", A_ent.shape, A_val.shape, A_pru.shape)
print("Reservas totales:", len(df), "· tasa de cancelación:", round(float(y.mean()), 3))
print("Canceladas en cada montón:", round(float(y_ent.mean()), 3), round(float(y_val.mean()), 3), round(float(y_pru.mean()), 3))
''')

code(r'''
# Comprobación de que NO hay fuga de datos en el escalado:
# la media de las columnas numéricas es 0 en entrenamiento y algo distinto de 0 en validación.
print("Media de las 9 columnas numéricas ENTRENAMIENTO:", A_ent[:, :9].mean(axis=0).round(3))
print("Media de las 9 columnas numéricas VALIDACIÓN    :", A_val[:, :9].mean(axis=0).round(3))
''')

md(r"""
### 1.1 · El conjunto de datos, en una tabla

Antes de modelar conviene saber con qué se trabaja. Las 6000 reservas son **sintéticas** (inventadas
para el curso): esto es un límite importante y aparece en el informe.
""")

code(r'''
resumen_columnas = pd.DataFrame({
    "tipo": ["numérica"] * len(num) + ["categórica"] * len(cat) + ["objetivo"],
    "valores_distintos": [df[c].nunique() for c in num + cat] + [df["cancelada"].nunique()],
    "ejemplo": [df[c].iloc[0] for c in num + cat] + [int(df["cancelada"].iloc[0])],
}, index=num + cat + ["cancelada"])
display(resumen_columnas)

print("Reservas por canal:")
print(df["canal"].value_counts().to_string())
print()
print("Reservas por país (los 5 más frecuentes):")
print(df["pais_origen"].value_counts().head().to_string())
print()
print("Reservas sin país:", int(df["pais_origen"].isna().sum()), "(el codificador las trata como una categoría más)")
''')

# ===========================================================================
# 2 · Ejercicio 1
# ===========================================================================
md(r"""
## 2. Una función para evaluar a todos por igual

**Ejercicio 1.** Escribe `evaluar(y_real, prob, umbral=0.5)` que devuelva un diccionario con cuatro claves:
`"AUC"` (`roc_auc_score`), `"AP"` (`average_precision_score`, área bajo la curva precisión-recall),
`"F1"` y `"exactitud"` (`accuracy_score`) — las dos últimas con las clases obtenidas al aplicar el `umbral` a `prob`.

*La misma función mide al boosting y a la red: es la garantía de que la comparación es justa.*
""")

code(r'''
# TODO: Convierte prob a clases con (prob >= umbral).astype(int) y llama a las métricas de sklearn
def evaluar(y_real, prob, umbral=0.5):
    """Devuelve las cuatro métricas de siempre, con el mismo umbral para todos los modelos."""
    clases = (np.asarray(prob) >= umbral).astype(int)
    return {"AUC": roc_auc_score(y_real, prob),
            "AP": average_precision_score(y_real, prob),
            "F1": f1_score(y_real, clases),
            "exactitud": accuracy_score(y_real, clases)}

_r = evaluar(np.array([0, 0, 1, 1]), np.array([0.1, 0.6, 0.4, 0.9]))
assert set(_r) == {"AUC", "AP", "F1", "exactitud"}, "El diccionario debe tener las claves AUC, AP, F1 y exactitud"
assert abs(_r["AUC"] - 0.75) < 1e-9 and abs(_r["exactitud"] - 0.5) < 1e-9, "Revisa: AUC esperado 0.75 y exactitud 0.5 en la prueba mínima"
print("Ejercicio 1 correcto ·", {k: round(v, 3) for k, v in _r.items()})
''')

# ===========================================================================
# 3 · Referencia
# ===========================================================================
md(r"""
## 3. La referencia: boosting de árboles

Se entrena con las mismas filas y columnas ya preprocesadas que la red (a los árboles no les hace falta
escalar, pero tampoco les perjudica). Medimos también el **tiempo**: forma parte del coste de «la red».

La referencia **no se toca** para que la red gane: es el modelo que TurisData ya tiene funcionando.
""")

code(r'''
t0 = time.time()
boost = HistGradientBoostingClassifier(max_iter=200, learning_rate=0.05, max_depth=4, random_state=SEMILLA)
boost.fit(A_ent, y_ent)
t_boost = time.time() - t0
prob_boost_val, prob_boost_pru = boost.predict_proba(A_val)[:, 1], boost.predict_proba(A_pru)[:, 1]
print(f"Boosting entrenado en {t_boost:.1f} s · AUC validación = {roc_auc_score(y_val, prob_boost_val):.3f}")
''')

code(r'''
# Tiempo de inferencia del boosting sobre las 960 reservas de validación (coste de uso)
_t0 = time.time()
for _ in range(20):
    _ = boost.predict_proba(A_val)[:, 1]
t_boost_inf = (time.time() - _t0) / 20
print(f"Boosting: {t_boost_inf * 1000:.1f} ms por cada 960 reservas puntuadas")
''')

# ===========================================================================
# 4 · El MLP
# ===========================================================================
md(r"""
## 4. El MLP, con las buenas prácticas del Sprint 10

Pequeño, con L2, *dropout* y parada temprana. Para no depender de la suerte de una semilla, lo entrenamos
**con 3 semillas** y damos la media y la variación.

Los datos ya vienen escalados de la sección 1 con el escalador ajustado **solo** con el entrenamiento:
la red no ve nada de validación ni de prueba.
""")

code(r'''
def construir_mlp(n_entradas, capas=(64, 32), l2=0.003, dropout=0.3, tasa=1e-3):
    """MLP binario: capas Dense+ReLU con L2 y dropout, salida sigmoide, Adam y entropía cruzada."""
    m = keras.Sequential([keras.layers.Input(shape=(n_entradas,))])
    for u in capas:
        m.add(keras.layers.Dense(u, activation="relu", kernel_regularizer=keras.regularizers.l2(l2)))
        m.add(keras.layers.Dropout(dropout))
    m.add(keras.layers.Dense(1, activation="sigmoid"))
    m.compile(optimizer=keras.optimizers.Adam(tasa), loss="binary_crossentropy", metrics=[keras.metrics.AUC(name="auc")])
    return m

CONFIG_BASE = dict(capas=(64, 32), l2=0.003, dropout=0.3, tasa=1e-3)

def entrenar_mlp(config, semillas=(1, 2, 3), devolver_modelos=True):
    """Entrena la misma receta con varias semillas y devuelve modelos, historiales, tiempos y AUC de validación."""
    modelos, historiales, tiempos, aucs = [], [], [], []
    for semilla in semillas:
        keras.utils.set_random_seed(semilla)
        t0 = time.time()
        m = construir_mlp(A_ent.shape[1], **config)
        h = m.fit(A_ent, y_ent, validation_data=(A_val, y_val), epochs=40, batch_size=64, verbose=0,
                  callbacks=[keras.callbacks.EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True)])
        tiempos.append(time.time() - t0)
        modelos.append(m); historiales.append(h)
        aucs.append(roc_auc_score(y_val, m.predict(A_val, verbose=0).ravel()))
        print(f"  semilla {semilla}: {len(h.history['loss'])} épocas, AUC validación = {aucs[-1]:.3f}")
    return modelos, historiales, tiempos, aucs

modelos_mlp, historiales, tiempos, aucs_mlp_val = entrenar_mlp(CONFIG_BASE)
print(f"tiempo medio de entrenamiento: {np.mean(tiempos):.1f} s")
''')

md(r"""
**Ejercicio 2.** Calcula en `aucs_mlp_val` una lista con el AUC de cada modelo de `modelos_mlp` sobre
la **validación** (usa `roc_auc_score(y_val, modelo.predict(A_val, verbose=0).ravel())`), y en
`auc_mlp_medio` su media.
""")

code(r'''
# TODO: Una lista por compresión sobre modelos_mlp y np.mean
aucs_mlp_val = [roc_auc_score(y_val, m.predict(A_val, verbose=0).ravel()) for m in modelos_mlp]
auc_mlp_medio = float(np.mean(aucs_mlp_val))

assert len(aucs_mlp_val) == 3, "Debe haber un AUC por cada uno de los 3 modelos"
assert 0.6 < auc_mlp_medio < 0.85, "El AUC medio debería rondar 0.7–0.75"
print("AUC de validación por semilla:", np.round(aucs_mlp_val, 3), "· media", round(auc_mlp_medio, 3))
''')

# ===========================================================================
# 4.1 · Variantes (paso 3)
# ===========================================================================
md(r"""
### 4.1 · Paso 3 — Variantes del MLP, elegidas **solo** con la validación

Imaginad que estáis ajustando una receta: si cambiáis tres cosas a la vez y sale mejor, no sabéis cuál
ayudó. Aquí cambiamos **un solo ajuste cada vez** respecto a la base, con **las mismas 3 semillas**, y
comparamos **el AUC de validación**. La prueba (el examen final) sigue guardada en el cajón: **no se
toca en esta sección**.

Cuidado con dos detalles:

- La pérdida incluye el castigo L2, así que con más L2 la pérdida **sube** aunque la red no sea peor.
  Por eso **la comparación se hace por el AUC**, no por la pérdida.
- Una mejora menor que el ruido entre semillas (el `±`) **no cuenta**: es suerte, no mejora.
""")

code(r'''
def medir_variante(etiqueta, cambios):
    """Entrena una variante (un solo cambio respecto a la base) y resume pérdidas y AUC en validación."""
    config = {**CONFIG_BASE, **cambios}
    modelos, historiales_v, tiempos_v, aucs_v = entrenar_mlp(config, devolver_modelos=True)
    perd_ent, perd_val = [], []
    for h in historiales_v:
        mejor = int(np.argmin(h.history["val_loss"]))         # la época de la que se quedan los pesos
        perd_ent.append(h.history["loss"][mejor])
        perd_val.append(h.history["val_loss"][mejor])
    return {"variante": etiqueta, "qué cambia": ", ".join(f"{k}={v}" for k, v in cambios.items()) or "—",
            "error entrenamiento": float(np.mean(perd_ent)), "error validación": float(np.mean(perd_val)),
            "AUC validación (media)": float(np.mean(aucs_v)), "± (desv. entre semillas)": float(np.std(aucs_v)),
            "tiempo medio (s)": float(np.mean(tiempos_v))}

# Fila de la base: se reutilizan los tres modelos ya entrenados en la sección 4 (no se repite trabajo).
perd_ent_base = [h.history["loss"][int(np.argmin(h.history["val_loss"]))] for h in historiales]
perd_val_base = [h.history["val_loss"][int(np.argmin(h.history["val_loss"]))] for h in historiales]
filas = [{"variante": "base", "qué cambia": "—",
          "error entrenamiento": float(np.mean(perd_ent_base)), "error validación": float(np.mean(perd_val_base)),
          "AUC validación (media)": float(np.mean(aucs_mlp_val)), "± (desv. entre semillas)": float(np.std(aucs_mlp_val)),
          "tiempo medio (s)": float(np.mean(tiempos))}]

VARIANTES = {
    "V1 · más simple (32)": dict(capas=(32,)),
    "V2 · dropout 0.5": dict(dropout=0.5),
    "V3 · L2 0.01": dict(l2=0.01),
    "V4 · más ancha (128, 64)": dict(capas=(128, 64)),
}
for etiqueta, cambios in VARIANTES.items():
    print(f"Variante «{etiqueta}»:")
    filas.append(medir_variante(etiqueta, cambios))

tabla_variantes = pd.DataFrame(filas).set_index("variante")
tabla_variantes.round(3)
''')

md(r"""
**Lectura de la tabla.** La regla de decisión, escrita de antemano:

1. Gana la variante con **mayor AUC medio de validación**.
2. Si la diferencia con la base es **menor que el `±`** (el ruido entre semillas), se considera un
   **empate** y se elige la **más sencilla**: menos neuronas, menos capas y menos piezas que ajustar.
3. La prueba no se mira aquí. Nunca.
""")

code(r'''
def elegir_variante(tabla):
    """Aplica la regla de decisión y devuelve (nombre, config, motivo)."""
    mejor = tabla["AUC validación (media)"].idxmax()
    auc_mejor, ruido_mejor = tabla.loc[mejor, "AUC validación (media)"], tabla.loc[mejor, "± (desv. entre semillas)"]
    auc_base, ruido_base = tabla.loc["base", "AUC validación (media)"], tabla.loc["base", "± (desv. entre semillas)"]
    if mejor != "base" and (auc_mejor - auc_base) <= max(ruido_mejor, ruido_base):
        motivo = (f"«{mejor}» saca {auc_mejor - auc_base:+.3f} de AUC respecto a la base, pero el ruido entre "
                  f"semillas es ±{max(ruido_mejor, ruido_base):.3f}: es un empate y nos quedamos con la base, que es la más sencilla.")
        return "base", dict(CONFIG_BASE), motivo
    if mejor == "base":
        motivo = (f"la base sigue siendo la mejor ({auc_base:.3f} ± {ruido_base:.3f}): ninguna variante la supera "
                  f"por más del ruido entre semillas.")
        return "base", dict(CONFIG_BASE), motivo
    motivo = (f"«{mejor}» mejora la validación en {auc_mejor - auc_base:+.3f} de AUC, más que el ruido entre "
              f"semillas (±{max(ruido_mejor, ruido_base):.3f}).")
    return mejor, {**CONFIG_BASE, **VARIANTES[mejor]}, motivo

nombre_elegido, CONFIG_ELEGIDA, motivo_eleccion = elegir_variante(tabla_variantes)
print(f"Variante elegida: {nombre_elegido}")
print("Motivo:", motivo_eleccion)
print("Configuración:", CONFIG_ELEGIDA)
''')

code(r'''
# La variante elegida pasa a ser la que se usa de aquí en adelante (sección 4 del cuaderno).
if CONFIG_ELEGIDA == CONFIG_BASE:
    print("La variante elegida es la base: se reutilizan los 3 modelos ya entrenados en la sección 4.")
else:
    print(f"Se reentrena la sección 4 con la variante elegida «{nombre_elegido}»:")
    modelos_mlp, historiales, tiempos, aucs_mlp_val = entrenar_mlp(CONFIG_ELEGIDA)

auc_mlp_medio = float(np.mean(aucs_mlp_val))
print(f"MLP elegido · AUC validación: {auc_mlp_medio:.3f} ± {np.std(aucs_mlp_val):.3f} "
      f"· tiempo medio de entrenamiento: {np.mean(tiempos):.1f} s")
''')

# ===========================================================================
# 5 · Diagnóstico
# ===========================================================================
md(r"""
## 5. Diagnóstico con curvas de aprendizaje

Con `EarlyStopping` la red se detiene a tiempo; aun así conviene mirar las curvas: ¿cuántas épocas útiles?
¿cuánta brecha entre entrenamiento y validación?

Un alumno que memoriza el libro de ejercicios saca un 10 en el libro y un 5 en el examen: se ha
aprendido el libro, no la materia. Eso es el **sobreajuste**. Las curvas de aprendizaje son esas dos
notas, época a época.
""")

code(r'''
fig, ejes = plt.subplots(1, 3, figsize=(14, 3.6), sharey=True)
for eje, h, s in zip(ejes, historiales, (1, 2, 3)):
    eje.plot(h.history["loss"], label="entrenamiento"); eje.plot(h.history["val_loss"], label="validación")
    eje.axvline(int(np.argmin(h.history["val_loss"])), color="gray", ls=":", lw=1, label="mejor época")
    eje.set_title(f"MLP · semilla {s}"); eje.set_xlabel("época"); eje.set_ylabel("pérdida (incluye L2)"); eje.legend()
fig.suptitle(f"Curvas de aprendizaje · variante «{nombre_elegido}» (la pérdida incluye el castigo L2)")
plt.tight_layout()
plt.savefig("curvas_aprendizaje.png", dpi=150, bbox_inches="tight")   # queda guardada para el informe
plt.show()
''')

md(r"""
**Ejercicio 3.** Escribe `diagnostico(historial, margen=0.03)` que reciba el objeto `History` de Keras y devuelva
el texto `"sobreajuste"` si la pérdida de validación **final** supera a su **mínimo** en más de `margen`
**o** si la pérdida de entrenamiento final es menor que la de validación final en más de `0.15`;
si no, devuelve `"sin sobreajuste claro"`.
""")

code(r'''
# TODO: Compara val_loss[-1] con min(val_loss) + margen, y la brecha val_loss[-1] - loss[-1] con 0.15
def diagnostico(historial, margen=0.03):
    """Dice si el historial de Keras muestra sobreajuste al final del entrenamiento."""
    pv, pe = historial.history["val_loss"], historial.history["loss"]
    if pv[-1] > min(pv) + margen or (pv[-1] - pe[-1]) > 0.15:
        return "sobreajuste"
    return "sin sobreajuste claro"

class _H:  # historial de juguete para probar la función
    def __init__(self, loss, val): self.history = {"loss": loss, "val_loss": val}
assert diagnostico(_H([0.6, 0.3, 0.1], [0.6, 0.65, 0.9])) == "sobreajuste", "Validación creciente y brecha grande = sobreajuste"
assert diagnostico(_H([0.7, 0.65, 0.62], [0.7, 0.66, 0.64])) == "sin sobreajuste claro", "Curvas paralelas y juntas: sin sobreajuste"
for s, h in zip((1, 2, 3), historiales):
    print(f"MLP semilla {s}:", diagnostico(h))
''')

md(r"""
### 5.1 · La frase de diagnóstico (paso 4)

La frase tiene que decir qué **se ve en nuestras curvas**, con una época o una cifra, no lo que «suele»
pasar. La construimos a partir de los datos para que no pueda quedarse desfasada:

> *«Con la variante [X], la pérdida de validación deja de mejorar en la época [N] de [M] y el entrenamiento
> sigue bajando hasta [valor], mientras la validación se queda en [valor]: [hay un poco de sobreajuste,
> que la parada temprana corta a tiempo / no hay sobreajuste claro: las dos curvas bajan juntas].»*
""")

code(r'''
lineas = []
for s, h in zip((1, 2, 3), historiales):
    pv, pe = h.history["val_loss"], h.history["loss"]
    mejor = int(np.argmin(pv)) + 1
    lineas.append({"semilla": s, "épocas": len(pv), "mejor época": mejor,
                   "pérdida val. en su mínimo": float(min(pv)),
                   "pérdida val. final": float(pv[-1]),
                   "pérdida entr. final": float(pe[-1]),
                   "brecha final (val − entr)": float(pv[-1] - pe[-1]),
                   "diagnóstico": diagnostico(h)})
tabla_diag = pd.DataFrame(lineas).set_index("semilla")

# Frase de diagnóstico generada a partir de la semilla 1 (las tres se comportan igual; ver la tabla).
h1 = historiales[0]
mejor1 = int(np.argmin(h1.history["val_loss"])) + 1
diag1 = diagnostico(h1)
frase_diagnostico = (
    f"Con la variante «{nombre_elegido}», la pérdida de validación toca su mínimo en la época {mejor1} de "
    f"{len(h1.history['loss'])} ({min(h1.history['val_loss']):.3f}) y a partir de ahí no mejora, mientras la de "
    f"entrenamiento sigue bajando hasta {h1.history['loss'][-1]:.3f}: "
    + ("hay un poco de sobreajuste, que la parada temprana corta a tiempo devolviéndonos los pesos de esa mejor época."
       if diag1 == "sobreajuste" else
       "no hay sobreajuste claro: las dos curvas bajan juntas y se quedan cerca.")
)
print(frase_diagnostico)
print()
tabla_diag.round(3)
''')

# ===========================================================================
# 6 · Veredicto (test una vez)
# ===========================================================================
md(r"""
## 6. El veredicto en el conjunto de prueba

Ahora sí se usa la prueba: **una sola vez**. Para el MLP tomamos la **media de las 3 semillas** de la
probabilidad (un pequeño *ensemble*).

> ⚠️ A partir de aquí **no se cambia ningún modelo**. Si algo no gusta, se anota como «siguiente paso»
> en el informe; mirar la prueba para retocar la red sería hacer trampa.
""")

code(r'''
prob_mlp_pru = np.mean([m.predict(A_pru, verbose=0).ravel() for m in modelos_mlp], axis=0)
tabla = pd.DataFrame({"Boosting de árboles": evaluar(y_pru, prob_boost_pru),
                      "MLP (media de 3 semillas)": evaluar(y_pru, prob_mlp_pru)}).T
tabla["entrenamiento (s)"] = [t_boost, np.mean(tiempos)]
tabla["parámetros / árboles"] = ["200 iteraciones × árboles de profundidad ≤ 4", f"{modelos_mlp[0].count_params():,}".replace(",", ".") + " pesos"]
tabla.round(3)
''')

code(r'''
# Una referencia tonta: un modelo que dijera siempre «no cancela».
print("Exactitud de «siempre no cancela» en la prueba:", round(float(1 - y_pru.mean()), 3))
print("Tasa real de cancelación en la prueba          :", round(float(y_pru.mean()), 3))

# La diferencia en la prueba, con las mismas métricas (una sola vez)
print()
for nombre, prob in (("Boosting", prob_boost_pru), ("MLP", prob_mlp_pru)):
    m = evaluar(y_pru, prob)
    print(f"{nombre:9s} → AUC {m['AUC']:.3f} · AP {m['AP']:.3f} · F1 {m['F1']:.3f} · exactitud {m['exactitud']:.3f}")
''')

md(r"""
### ¿La diferencia es real o es ruido?

Con 1200 reservas de prueba, un AUC de 0.74 frente a 0.73 puede ser pura casualidad. Estimamos la
incertidumbre de la **diferencia de AUC** remuestreando la prueba (*bootstrap*): si el intervalo incluye
el 0, no podemos afirmar que un modelo sea mejor; es un **empate**, y un empate es una respuesta válida.
""")

code(r'''
rng = np.random.default_rng(SEMILLA)
difs = []
for _ in range(300):
    idx = rng.integers(0, len(y_pru), len(y_pru))
    if len(np.unique(y_pru[idx])) < 2:
        continue
    difs.append(roc_auc_score(y_pru[idx], prob_mlp_pru[idx]) - roc_auc_score(y_pru[idx], prob_boost_pru[idx]))
inf, sup = np.percentile(difs, [2.5, 97.5])
print(f"Diferencia de AUC (MLP − boosting): {np.mean(difs):+.3f} · intervalo 95 %: [{inf:+.3f}, {sup:+.3f}]")
plt.hist(difs, bins=25, color="steelblue"); plt.axvline(0, color="red", ls="--", label="sin diferencia")
plt.xlabel("AUC MLP − AUC boosting"); plt.ylabel("frecuencia"); plt.title("Incertidumbre de la comparación (bootstrap)")
plt.legend(); plt.show()
''')

md(r"""
**Ejercicio 4.** Guarda en `hay_diferencia` un booleano: `True` si el intervalo `[inf, sup]` **no** contiene el 0
(es decir, si `inf > 0` o `sup < 0`). Guarda en `mejor_modelo` el texto `"MLP"`, `"Boosting"` o `"Empate"`
según el resultado (`"Empate"` si no hay diferencia clara).
""")

code(r'''
# TODO: hay_diferencia = inf > 0 or sup < 0; si la hay, gana el MLP si la media es positiva
hay_diferencia = bool(inf > 0 or sup < 0)
mejor_modelo = ("MLP" if np.mean(difs) > 0 else "Boosting") if hay_diferencia else "Empate"

assert isinstance(hay_diferencia, bool), "hay_diferencia debe ser True/False"
assert mejor_modelo in ("MLP", "Boosting", "Empate"), "mejor_modelo debe ser 'MLP', 'Boosting' o 'Empate'"
assert (mejor_modelo == "Empate") == (not hay_diferencia), "Si no hay diferencia clara debe ser 'Empate' (y viceversa)"
print("Veredicto estadístico:", mejor_modelo)
''')

code(r'''
# Resumen de la comparación final, con su incertidumbre, en una sola frase.
print(f"AUC de validación del MLP: {np.mean(aucs_mlp_val):.3f} ± {np.std(aucs_mlp_val):.3f} (3 semillas)")
print(f"Diferencia de AUC en la prueba (MLP − boosting): {np.mean(difs):+.3f} · IC 95 % [{inf:+.3f}, {sup:+.3f}]")
print("Veredicto:", "hay diferencia clara a favor de " + mejor_modelo if hay_diferencia
      else "no hay diferencia clara: empate técnico")
''')

md(r"""
### 6.1 · El coste (paso 5)

Una red no solo cuesta aciertos: cuesta segundos, piezas que mantener y explicaciones que dar. Lo medimos
en las tres dimensiones que pide el reto.
""")

code(r'''
_t0 = time.time()
for _ in range(20):
    _ = np.mean([m.predict(A_val, verbose=0).ravel() for m in modelos_mlp], axis=0)
t_mlp_inf = (time.time() - _t0) / 20

coste = pd.DataFrame({
    "Boosting de árboles": {
        "entrenamiento (s)": t_boost,
        "inferencia por 960 reservas (ms)": t_boost_inf * 1000,
        "tamaño del modelo": "200 iteraciones × árboles de profundidad ≤ 4",
        "piezas a mantener": "una librería clásica (scikit-learn), 1 objeto",
        "explicabilidad": "alta: importancia de variables y reglas de los árboles"},
    "MLP (3 semillas)": {
        "entrenamiento (s)": float(np.mean(tiempos)),
        "inferencia por 960 reservas (ms)": t_mlp_inf * 1000,
        "tamaño del modelo": f"{modelos_mlp[0].count_params():,} pesos × 3 modelos".replace(",", "."),
        "piezas a mantener": "TensorFlow/Keras + preprocesado + 3 modelos + versiones",
        "explicabilidad": "baja: no hay una regla legible; hacen falta técnicas post-hoc"},
})
print(f"La red tarda {np.mean(tiempos) / t_boost:.1f} veces más en entrenar que el boosting.")
coste.T
''')

md(r"""
### 6.2 · Extra: guardar el modelo y probarlo recargado

Un modelo que no se puede guardar y recargar no se puede poner en producción. Guardamos el MLP final
(la semilla con **mejor AUC de validación**) en `mlp_final.keras`, lo volvemos a cargar y comprobamos que
da **exactamente** las mismas probabilidades. También comparamos ese modelo suelto con el *ensemble* de
las tres semillas, para no ocultar la diferencia.
""")

code(r'''
# Modelo final = el de la semilla con mejor AUC de validación (elegido con validación, nunca con la prueba)
i_mejor = int(np.argmax(aucs_mlp_val))
mlp_final = modelos_mlp[i_mejor]
print(f"Semilla elegida para el modelo final: {i_mejor + 1} (AUC validación = {aucs_mlp_val[i_mejor]:.3f})")

mlp_final.save("mlp_final.keras")
print("Modelo guardado en mlp_final.keras ·", round(os.path.getsize("mlp_final.keras") / 1024), "KB")

recargado = keras.models.load_model("mlp_final.keras")
prob_recargado = recargado.predict(A_pru, verbose=0).ravel()
prob_original = mlp_final.predict(A_pru, verbose=0).ravel()
assert np.allclose(prob_original, prob_recargado, atol=1e-6), "El modelo recargado debe dar las mismas probabilidades"
print("El modelo recargado da exactamente las mismas probabilidades (np.allclose ✔)")

print()
print("AUC en la prueba del modelo guardado :", round(roc_auc_score(y_pru, prob_recargado), 3))
print("AUC en la prueba del ensemble de 3  :", round(roc_auc_score(y_pru, prob_mlp_pru), 3))
''')

md(r"""
### 6.3 · IA responsable: el umbral de decisión y la equidad por grupos

Dos riesgos concretos de este caso, y una medida para cada uno:

1. **El umbral de 0,5 no es neutro.** Marcar «cancelará» de más hace *overbooking* (se sobrevende una
   habitación que sí se ocupaba); de menos deja habitaciones vacías. El umbral debería elegirse por el
   **coste** de cada error, no por costumbre. → *Medida:* medimos F1, exactitud y **cuántas reservas
   marcamos** con varios umbrales.
2. **Grupos pequeños.** Con países o canales poco frecuentes el modelo puede rendir peor sin que la
   media lo delate. → *Medida:* medimos el AUC **por canal y por país** antes de fiarnos de la media.

**Todo esto se calcula sobre la validación**, no sobre la prueba: la prueba ya se ha gastado en el
veredicto de la sección 6 y no se vuelve a mirar.
""")

code(r'''
filas_umbral = []
for u in (0.30, 0.40, 0.50, 0.60, 0.70):
    m_mlp = evaluar(y_val, np.mean([mod.predict(A_val, verbose=0).ravel() for mod in modelos_mlp], axis=0), umbral=u)
    m_boo = evaluar(y_val, prob_boost_val, umbral=u)
    filas_umbral.append({"umbral": u,
                         "F1 boosting": m_boo["F1"], "F1 MLP": m_mlp["F1"],
                         "exactitud boosting": m_boo["exactitud"], "exactitud MLP": m_mlp["exactitud"],
                         "% reservas marcadas (MLP)": float((np.mean([mod.predict(A_val, verbose=0).ravel() for mod in modelos_mlp], axis=0) >= u).mean() * 100)})
pd.DataFrame(filas_umbral).set_index("umbral").round(3)
''')

code(r'''
# AUC por canal y por país, sobre la validación (grupos con menos de 30 reservas no se evalúan)
prob_mlp_val = np.mean([m.predict(A_val, verbose=0).ravel() for m in modelos_mlp], axis=0)
val = X_val.copy()
val["y"] = y_val
val["prob_boosting"] = prob_boost_val
val["prob_mlp"] = prob_mlp_val

def auc_por_grupo(columna):
    filas = []
    for grupo, sub in val.groupby(columna, dropna=False):
        if len(sub) < 30 or sub["y"].nunique() < 2:
            continue
        filas.append({"grupo": str(grupo), "reservas": len(sub),
                      "AUC boosting": roc_auc_score(sub["y"], sub["prob_boosting"]),
                      "AUC MLP": roc_auc_score(sub["y"], sub["prob_mlp"])})
    return pd.DataFrame(filas).set_index("grupo").sort_values("reservas", ascending=False)

print("AUC por CANAL (validación):"); display(auc_por_grupo("canal").round(3))
print("AUC por PAÍS (los grupos con ≥ 30 reservas, validación):"); display(auc_por_grupo("pais_origen").round(3))
''')

code(r'''
# ¿Cuántas reservas se quedan fuera del análisis anterior por tener un país poco frecuente?
conteo_pais = X_val["pais_origen"].value_counts(dropna=False)
print("Grupos de país en validación:", len(conteo_pais))
print("Países con menos de 30 reservas en validación:", int((conteo_pais < 30).sum()),
      "· reservas afectadas:", int(conteo_pais[conteo_pais < 30].sum()),
      f"({conteo_pais[conteo_pais < 30].sum() / len(X_val):.1%} de la validación)")
''')

# ===========================================================================
# 7 · Regresión
# ===========================================================================
md(r"""
## 7. Extra · Variante de regresión (precio por noche)

El mismo razonamiento para `precio_noche`, con el **mismo rigor**: se quita `precio_noche` de las
entradas (si no, sería trampa), se usa una partición propia con la misma semilla y el escalador se
ajusta solo con el entrenamiento. Comparamos el boosting de regresión, una **regresión lineal (Ridge)**
y un MLP de 3 semillas, y damos media ± desviación e intervalo *bootstrap* de la diferencia.
""")

code(r'''
num_r = [c for c in num if c != "precio_noche"]
Xr, yr = df[num_r + cat], df["precio_noche"].to_numpy()
Xr_res, Xr_pru, yr_res, yr_pru = train_test_split(Xr, yr, test_size=0.2, random_state=SEMILLA)
Xr_ent, Xr_val, yr_ent, yr_val = train_test_split(Xr_res, yr_res, test_size=0.2, random_state=SEMILLA)
pre_r = ColumnTransformer([("n", StandardScaler(), num_r), ("c", OneHotEncoder(handle_unknown="ignore"), cat)])
Ar_ent = pre_r.fit_transform(Xr_ent).astype("float32")     # solo con el entrenamiento
Ar_val = pre_r.transform(Xr_val).astype("float32")
Ar_pru = pre_r.transform(Xr_pru).astype("float32")
mu, sd = yr_ent.mean(), yr_ent.std()
print("Partición de regresión:", Ar_ent.shape, Ar_val.shape, Ar_pru.shape, "· precio medio:", round(float(mu), 2), "€")
''')

code(r'''
t0 = time.time()
boost_r = HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, max_depth=4, random_state=SEMILLA).fit(Ar_ent, yr_ent)
t_boost_r = time.time() - t0
t0 = time.time()
ridge_r = Ridge().fit(Ar_ent, yr_ent)
t_ridge_r = time.time() - t0
pred_ridge_val = ridge_r.predict(Ar_val)
print(f"Boosting de regresión entrenado en {t_boost_r:.2f} s · MAE validación = {mean_absolute_error(yr_val, boost_r.predict(Ar_val)):.2f} €")
print(f"Ridge (lineal)        entrenado en {t_ridge_r:.2f} s · MAE validación = {mean_absolute_error(yr_val, pred_ridge_val):.2f} €")
''')

code(r'''
def construir_mlp_regresion(n_entradas, capas=(32, 16), l2=0.003, dropout=0.2, tasa=1e-3):
    """MLP de regresión: salida lineal (sin activación) y pérdida MSE sobre el precio estandarizado."""
    m = keras.Sequential([keras.layers.Input(shape=(n_entradas,))])
    for u in capas:
        m.add(keras.layers.Dense(u, activation="relu", kernel_regularizer=keras.regularizers.l2(l2)))
        m.add(keras.layers.Dropout(dropout))
    m.add(keras.layers.Dense(1))
    m.compile(optimizer=keras.optimizers.Adam(tasa), loss="mse", metrics=["mae"])
    return m

modelos_r, historiales_r, tiempos_r, mae_val_r = [], [], [], []
for semilla in (1, 2, 3):
    keras.utils.set_random_seed(semilla)
    t0 = time.time()
    m = construir_mlp_regresion(Ar_ent.shape[1])
    h = m.fit(Ar_ent, ((yr_ent - mu) / sd).astype("float32"), validation_data=(Ar_val, ((yr_val - mu) / sd).astype("float32")),
              epochs=40, batch_size=64, verbose=0,
              callbacks=[keras.callbacks.EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True)])
    tiempos_r.append(time.time() - t0)
    modelos_r.append(m); historiales_r.append(h)
    pred_val_euros = m.predict(Ar_val, verbose=0).ravel() * sd + mu
    mae_val_r.append(mean_absolute_error(yr_val, pred_val_euros))
    print(f"  semilla {semilla}: {len(h.history['loss'])} épocas · MAE validación = {mae_val_r[-1]:.2f} €")
print(f"MLP de precio · MAE validación: {np.mean(mae_val_r):.2f} € ± {np.std(mae_val_r):.2f} €")
''')

code(r'''
# Veredicto de la regresión: la prueba se usa aquí una sola vez, con los modelos ya fijados.
pred_mlp_pru = np.mean([m.predict(Ar_pru, verbose=0).ravel() for m in modelos_r], axis=0) * sd + mu
pred_boost_pru = boost_r.predict(Ar_pru)
pred_ridge_pru = ridge_r.predict(Ar_pru)
pred_media_pru = np.full(len(yr_pru), mu)

tabla_r = pd.DataFrame({
    "MAE en la prueba (€)": {
        "Siempre el precio medio": mean_absolute_error(yr_pru, pred_media_pru),
        "Ridge (lineal)": mean_absolute_error(yr_pru, pred_ridge_pru),
        "Boosting de árboles": mean_absolute_error(yr_pru, pred_boost_pru),
        "MLP (media de 3 semillas)": mean_absolute_error(yr_pru, pred_mlp_pru)}})
tabla_r["RMSE en la prueba (€)"] = [
    float(np.sqrt(np.mean((yr_pru - p) ** 2))) for p in (pred_media_pru, pred_ridge_pru, pred_boost_pru, pred_mlp_pru)]
tabla_r.round(2)
''')

code(r'''
# Incertidumbre de la diferencia de MAE (boosting − MLP) por bootstrap, sobre la prueba.
rng_r = np.random.default_rng(SEMILLA)
difs_mae = []
for _ in range(300):
    idx = rng_r.integers(0, len(yr_pru), len(yr_pru))
    difs_mae.append(mean_absolute_error(yr_pru[idx], pred_boost_pru[idx]) - mean_absolute_error(yr_pru[idx], pred_mlp_pru[idx]))
inf_r, sup_r = np.percentile(difs_mae, [2.5, 97.5])
print(f"Diferencia de MAE (boosting − MLP): {np.mean(difs_mae):+.2f} € · intervalo 95 %: [{inf_r:+.2f} €, {sup_r:+.2f} €]")
# Ojo con el signo: la diferencia se calcula MAE(boosting) − MAE(MLP). Como en el MAE MENOS es mejor,
# un intervalo entero negativo significa que el boosting se equivoca MENOS que la red.
print("Cómo se lee: diferencia = MAE(boosting) − MAE(MLP); negativa ⇒ el boosting se equivoca menos.")
if sup_r < 0:
    print("Interpretación: el BOOSTING comete menos error que la red (diferencia clara, el intervalo no incluye el 0).")
elif inf_r > 0:
    print("Interpretación: la RED comete menos error que el boosting (diferencia clara, el intervalo no incluye el 0).")
else:
    print("Interpretación: no hay diferencia clara entre los dos (el intervalo incluye el 0).")
plt.hist(difs_mae, bins=25, color="darkorange"); plt.axvline(0, color="red", ls="--", label="sin diferencia")
plt.xlabel("MAE boosting − MAE MLP (€)"); plt.ylabel("frecuencia"); plt.title("Regresión del precio: ¿la diferencia es real?")
plt.legend(); plt.show()
''')

code(r'''
plt.figure(figsize=(5, 5))
plt.scatter(yr_pru, pred_mlp_pru, s=8, alpha=0.4, label="MLP")
plt.scatter(yr_pru, pred_boost_pru, s=8, alpha=0.4, label="Boosting", marker="x")
lim = [yr_pru.min(), yr_pru.max()]
plt.plot(lim, lim, "r--", label="predicción perfecta")
plt.xlabel("precio real (€/noche)"); plt.ylabel("precio predicho (€/noche)")
plt.title("Precio por noche: real frente a predicho"); plt.legend(); plt.show()
''')

# ===========================================================================
# 8 · Informe
# ===========================================================================
md(r"""
## 8. Tu informe: la recomendación para TurisData

Esta estructura está desarrollada en `informe_comparativo.md`. La celda siguiente la genera con **las
cifras de esta ejecución**, para que el informe y el cuaderno no puedan contradecirse.
""")

code(r'''
os.makedirs("resultados", exist_ok=True)
tabla.round(4).to_csv("resultados/tabla_comparativa.csv")
tabla_variantes.round(4).to_csv("resultados/variantes_validacion.csv")
tabla_diag.round(4).to_csv("resultados/diagnostico_sobreajuste.csv")
tabla_r.round(4).to_csv("resultados/tabla_regresion.csv")
coste.to_csv("resultados/coste.csv")

resumen_final = pd.DataFrame({
    "AUC en la prueba": {"Boosting": evaluar(y_pru, prob_boost_pru)["AUC"],
                          "MLP (ensemble de 3)": evaluar(y_pru, prob_mlp_pru)["AUC"]},
    "AP en la prueba": {"Boosting": evaluar(y_pru, prob_boost_pru)["AP"],
                         "MLP (ensemble de 3)": evaluar(y_pru, prob_mlp_pru)["AP"]},
    "F1 en la prueba": {"Boosting": evaluar(y_pru, prob_boost_pru)["F1"],
                         "MLP (ensemble de 3)": evaluar(y_pru, prob_mlp_pru)["F1"]},
})
print("TABLA PARA EL INFORME (prueba, una sola vez)")
display(resumen_final.round(3))
print(f"AUC validación MLP: {np.mean(aucs_mlp_val):.3f} ± {np.std(aucs_mlp_val):.3f}")
print(f"Diferencia de AUC (MLP − boosting): {np.mean(difs):+.3f} · IC 95 % [{inf:+.3f}, {sup:+.3f}] → {mejor_modelo}")
print(f"Coste: boosting {t_boost:.1f} s · MLP {np.mean(tiempos):.1f} s (×{np.mean(tiempos)/t_boost:.1f})")
print("Informe generado:", frase_diagnostico)
print("Archivos guardados: curvas_aprendizaje.png · mlp_final.keras · resultados/*.csv")
''')

# ===========================================================================
# 9 · Reflexión
# ===========================================================================
md(r"""
## 9. Preguntas de reflexión

**1. Si la red y el boosting empatan, ¿cuál recomendarías a un hotel con un solo técnico? ¿Por qué?**
El boosting. Un solo técnico puede mantener `scikit-learn` y un objeto entrenado; una red añade
TensorFlow (que cambia de versión), el preprocesado congelado, tres modelos y una GPU opcional.
Si el AUC es el mismo, la opción más simple y barata de mantener es la correcta.

**2. ¿En qué tipo de datos esperarías que la red sí ganara claramente (imágenes, texto, series)? ¿Por qué no aquí?**
En datos donde la información está en la **estructura** (píxeles vecinos, orden de las palabras, secuencia
temporal), donde una red convolucional o recurrente aporta algo que un árbol no puede construir. Aquí
tenemos 6000 filas y 35 columnas ya resumidas en variables tabulares: los árboles de boosting ya capturan
interacciones y umbrales con muy pocos datos y con menos ajuste.

**3. ¿Qué coste tiene equivocarse cancelando «de más» frente a «de menos»? ¿Cómo movería eso el umbral?**
Marcar de más lleva a *overbooking*: hay que recolocar al cliente, con coste económico y reputacional.
Marcar de menos deja habitaciones vacías, que se pierden sin recuperación. Si el *overbooking* es más caro,
hay que **subir el umbral** (exigir más probabilidad para decidir «cancelará»); si lo caro es la habitación
vacía, **bajarlo**. La sección 6.3 muestra cómo cambian F1 y el número de reservas marcadas al moverlo.

**4. Keras hace `model.fit` por ti. ¿Qué parte del proceso no delegarías a ciegas?**
La partición y el escalado (fugas), la elección de la variante (solo validación), el uso único de la
prueba, y la lectura de las curvas: son decisiones de método, no cálculos.
""")

# ===========================================================================
# 10 · Resumen
# ===========================================================================
md(r"""
## 10. Resumen: qué hemos aprendido

- «Vale la pena» se responde con **métrica + incertidumbre + coste**, no con la moda tecnológica.
- En datos tabulares pequeños, el boosting suele **igualar o superar** al MLP con menos esfuerzo: aquí se
  ve en cancelaciones (comparación con intervalo) y en el precio por noche (sección 7).
- Las **curvas de aprendizaje** y la **parada temprana** evitan que la red «presuma» de un entrenamiento
  memorizado: se entrega la mejor época, no la última.
- Se compara con la **misma partición**, **varias semillas** y un **intervalo de confianza**; si el
  intervalo incluye el 0, se dice «empate» y no «la red gana».
- Un modelo que no se puede **guardar y recargar** con las mismas predicciones no se puede poner en
  producción: por eso se comprueba en la sección 6.2.
- El **umbral** y la **equidad por grupos** son parte del trabajo, no un adorno del informe.
""")

# ===========================================================================
# Escritura del cuaderno
# ===========================================================================
def construir():
    nb = {
        "cells": [],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.12"},
            "equipo": "Equipo Azul · Nauzet y Juanjo",
            "sprint": "S10 · Redes neuronales bien entrenadas",
            "origen": "sprints/S10/2_Practica/S10_04_reto_vale_la_pena.ipynb (esqueleto oficial)",
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    for tipo, texto in celdas:
        fuente = texto.split("\n")
        fuente = [l + "\n" for l in fuente[:-1]] + [fuente[-1]]
        celda = {"cell_type": tipo, "id": f"celda-{len(nb['cells']):03d}", "metadata": {}, "source": fuente}
        if tipo == "code":
            celda["execution_count"] = None
            celda["outputs"] = []
        nb["cells"].append(celda)
    return nb


if __name__ == "__main__":
    nb = construir()
    with open(DESTINO, "w", encoding="utf-8") as f:
        json.dump(nb, f, ensure_ascii=False, indent=1)
        f.write("\n")
    n_code = sum(1 for t, _ in celdas if t == "code")
    print(f"Cuaderno escrito: {DESTINO} · {len(celdas)} celdas ({n_code} de código)")
