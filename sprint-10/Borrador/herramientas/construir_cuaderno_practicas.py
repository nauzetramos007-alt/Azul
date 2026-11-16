# -*- coding: utf-8 -*-
"""
Constructor de los cuadernos de práctica resueltos del Sprint 10 (EQUIPO AZUL).

Qué hace este script:
  1. Copia los cuadernos oficiales del repositorio (sin modificarlos).
  2. Sustituye SOLO las celdas de ejercicio (las que tienen `...`) por la solución,
     comprobada contra `Solucionario_en_clase.md` y `Solucionario_para_casa.md`.
  3. Ejecuta cada cuaderno de arriba abajo con un kernel real de Jupyter (nbclient).
  4. Guarda el cuaderno ya ejecutado (con sus salidas y gráficos) en `practicas/`.

Uso:  python _build_practicas.py [nombre_del_cuaderno ...]
      sin argumentos, procesa los seis cuadernos.
"""
import asyncio
import json
import os
import shutil
import sys
import tempfile
import time

import nbformat
from nbclient import NotebookClient

# En Windows, zmq necesita el bucle selector para no avisar por el Proactor.
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

REPO = r"C:\.DeepSeek_Harness\TecIA\S10\2_Practica"
DESTINO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "practicas")

# ---------------------------------------------------------------------------
# Soluciones por cuaderno y por índice de celda.
# Se escribe la celda COMPLETA (no solo la línea del hueco) para que quede
# claro y reproducible; los `assert` oficiales se conservan tal cual.
# ---------------------------------------------------------------------------
SOLUCIONES = {
    "en_clase/S10_01_red_desde_cero_en_clase.ipynb": {
        7: '''# pista: usa np.dot(x, pesos) + sesgo y aplica sigmoide al resultado
def neurona(x, pesos, sesgo):
    """Salida de una neurona: sigmoide de la suma ponderada más el sesgo."""
    return sigmoide(np.dot(x, pesos) + sesgo)

salida_ejemplo = neurona(np.array([1.5, 1.0]), np.array([0.8, 1.2]), -1.0)
assert abs(salida_ejemplo - 0.8022) < 1e-3, "Revisa neurona(): debe ser sigmoide(x·pesos + sesgo). Esperado ≈ 0.802"
assert neurona(np.array([0.0, 0.0]), np.array([5.0, 5.0]), 0.0) == 0.5, "Con entradas 0 y sesgo 0 la sigmoide da 0.5"
print(f"neurona([1.5, 1.0], pesos [0.8, 1.2], sesgo -1.0) = {salida_ejemplo:.3f}")
print("✔ Ejercicio 1 correcto")''',
        11: '''# pista: np.maximum(0, z) para relu; (z > 0) convertido a float para la derivada
def relu(z):
    """Deja pasar lo positivo y anula lo negativo (no se satura por arriba)."""
    return np.maximum(0, z)

def relu_derivada(z):
    """Vale 1 donde la neurona está activa (z > 0) y 0 donde está apagada."""
    return (z > 0).astype(float)

_prueba = np.array([-2.0, 0.0, 3.0])
assert np.array_equal(relu(_prueba), [0.0, 0.0, 3.0]), "relu debe anular los negativos y dejar pasar los positivos"
assert np.array_equal(relu_derivada(_prueba), [0.0, 0.0, 1.0]), "relu_derivada vale 1 solo si z > 0"
print("relu([-2, 0, 3]) =", relu(_prueba).tolist(), "· derivada =", relu_derivada(_prueba).tolist())
print("✔ Ejercicio 2 correcto")''',
        17: '''# pista: recorre las claves y resta tasa * gradiente a cada parámetro
def paso_gradiente(parametros, gradientes, tasa):
    """Un paso de descenso de gradiente: devuelve un diccionario NUEVO."""
    return {k: parametros[k] - tasa * gradientes[k] for k in parametros}

_p = {"W1": np.array([1.0, 2.0]), "b1": np.array([0.5])}
_g = {"W1": np.array([0.5, -1.0]), "b1": np.array([1.0])}
_nuevo = paso_gradiente(_p, _g, 0.1)
assert np.allclose(_nuevo["W1"], [0.95, 2.1]) and np.allclose(_nuevo["b1"], [0.4]), "Cada parámetro debe restar tasa * gradiente"
assert _p["W1"][0] == 1.0, "No modifiques el diccionario original: devuelve uno nuevo"
print("W1:", _p["W1"].tolist(), "→", np.round(_nuevo["W1"], 2).tolist(), "· b1:", _p["b1"].tolist(), "→", np.round(_nuevo["b1"], 2).tolist())
print("✔ Ejercicio 3 correcto")''',
    },
    "para_casa/S10_01_red_desde_cero.ipynb": {
        7: None,  # se rellena más abajo (misma solución que «en clase»)
        11: None,
        17: None,
        29: '''# pista: exactitud = media de aciertos (predecir(X_val) == y_val); compara con lineal.score
exactitud_val = (mejor.predecir(X_val) == y_val).mean()
mejora_sobre_lineal = exactitud_val - lineal.score(X_val, y_val)

assert exactitud_val > 0.9, "La red de 8 neuronas debería superar el 90 %. ¿Has usado predecir(X_val) y comparado con y_val?"
assert mejora_sobre_lineal > 0.25, "La red debería superar claramente al modelo lineal (≈ 50 %)"
print(f"Exactitud de la red en validación: {exactitud_val:.1%} · modelo lineal: {lineal.score(X_val, y_val):.1%} · mejora: {mejora_sobre_lineal * 100:.0f} puntos")
print("✔ Ejercicio 4 correcto")''',
        31: '''# pista: RedNeuronal(2, 4).entrenar(..., tasa=0.01) y mide la exactitud igual que antes
red_lenta = RedNeuronal(2, 4).entrenar(X_ent, y_ent, epocas=1500, tasa=0.01, X_val=X_val, y_val=y_val)
exactitud_lenta = (red_lenta.predecir(X_val) == y_val).mean()

assert red_lenta.historial[-1][0] == 1499, "Entrena 1500 épocas (la última registrada es la 1499)"
assert exactitud_lenta < exactitud_val + 1e-9, "Con tasa 0.01 no debería superar a la red bien entrenada; revisa los parámetros"
print("Exactitud con tasa 0.01:", round(exactitud_lenta, 3))
print("✔ Mini-reto correcto")''',
    },
    "en_clase/S10_02_mlp_keras_en_clase.ipynb": {
        7: '''# pista: dos listas de nombres de columna, sin id_reserva, sin fechas y sin el objetivo
cols_num = ["antelacion_dias", "noches", "adultos", "ninos", "peticiones_especiales",
            "cliente_repetidor", "cancelaciones_previas", "mes_llegada"]
cols_cat = ["tipo_habitacion", "regimen", "canal", "pais_origen", "tarifa", "deposito"]

assert len(cols_num) == 8 and len(cols_cat) == 6, "Deben ser 8 numéricas y 6 categóricas"
assert all(c in df.columns for c in cols_num + cols_cat), "Alguna columna no existe: revisa los nombres"
assert "cancelada" not in cols_num + cols_cat and "id_reserva" not in cols_num, "No incluyas el objetivo ni el identificador"
print(f"{len(cols_num)} numéricas y {len(cols_cat)} categóricas: {len(cols_num) + len(cols_cat)} variables de entrada")
print("✔ Ejercicio 1 correcto")''',
        11: '''# pista: recorre `capas` añadiendo Dense(unidades, activation="relu"); termina con Dense(1, "sigmoid") y compila
def construir_mlp_clasificacion(n_entradas, capas=(32, 16)):
    """MLP de clasificación binaria en Keras: capas ocultas ReLU + salida sigmoide."""
    modelo = keras.Sequential([keras.layers.Input(shape=(n_entradas,))])
    for unidades in capas:
        modelo.add(keras.layers.Dense(unidades, activation="relu"))
    modelo.add(keras.layers.Dense(1, activation="sigmoid"))
    modelo.compile(optimizer="adam", loss="binary_crossentropy",
                   metrics=[keras.metrics.AUC(name="auc"), "accuracy"])
    return modelo

mlp_c = construir_mlp_clasificacion(Xc_ent.shape[1])
mlp_c.summary()
assert len(mlp_c.layers) == 3, "Con capas=(32, 16) debe haber 3 capas Dense (2 ocultas + salida)"
assert mlp_c.layers[-1].activation.__name__ == "sigmoid", "La salida debe ser sigmoid"
assert mlp_c.count_params() == Xc_ent.shape[1] * 32 + 32 + 32 * 16 + 16 + 16 + 1, "Número de parámetros inesperado: revisa capas y tamaños"
print(f"mlp_c: {len(mlp_c.layers)} capas Dense y {mlp_c.count_params()} parámetros")
print("✔ Ejercicio 2 correcto")''',
        17: '''# pista: roc_auc_score(yc_pru, probabilidades) y una comparación con margen 0.02
auc_mlp = roc_auc_score(yc_pru, prob_mlp)
auc_log = roc_auc_score(yc_pru, prob_log)
mlp_gana = bool(auc_mlp - auc_log > 0.02)   # margen del 2 % para no confundir ruido con mejora

assert 0.6 < auc_mlp < 0.9 and 0.6 < auc_log < 0.9, "Los AUC deberían estar entre 0.6 y 0.9. ¿Has usado las probabilidades y no las clases?"
assert isinstance(mlp_gana, bool), "mlp_gana debe ser True o False"
print(f"AUC MLP = {auc_mlp:.3f} · AUC logística = {auc_log:.3f} · ¿gana la red por más de 0.02? {mlp_gana}")
print("✔ Ejercicio 3 correcto")''',
    },
    "para_casa/S10_02_mlp_keras.ipynb": {
        7: None,
        11: None,
        17: None,
        21: '''# pista: misma estructura, pero la última capa no lleva activation y se compila con loss="mse", metrics=["mae"]
def construir_mlp_regresion(n_entradas, capas=(32, 16)):
    """MLP de regresión: capas ocultas ReLU y salida lineal (Dense(1) sin activación)."""
    modelo = keras.Sequential([keras.layers.Input(shape=(n_entradas,))])
    for unidades in capas:
        modelo.add(keras.layers.Dense(unidades, activation="relu"))
    modelo.add(keras.layers.Dense(1))
    modelo.compile(optimizer="adam", loss="mse", metrics=["mae"])
    return modelo

mlp_r = construir_mlp_regresion(Xr_ent.shape[1])
assert mlp_r.layers[-1].activation.__name__ == "linear", "La salida de regresión no lleva activación"
assert mlp_r.loss == "mse", "Compila con loss='mse'"

hist_r = mlp_r.fit(Xr_ent, esc(yr_ent), validation_data=(Xr_val, esc(yr_val)), epochs=30, batch_size=64, verbose=0)
dibujar_curvas(hist_r, "mae", "MLP de precio_noche: curvas de aprendizaje (escala estandarizada)")
print(f"mlp_r: {len(mlp_r.layers)} capas Dense · MAE de validación al acabar (escala estandarizada): {hist_r.history['val_mae'][-1]:.2f}")
print("✔ Ejercicio 4 correcto")''',
        25: '''# pista: mean_absolute_error(yr_pru, pred_mlp) y 1 - mae_mlp/mae_base
mae_mlp_euros = mean_absolute_error(yr_pru, pred_mlp)
mae_base = mean_absolute_error(yr_pru, np.full(len(yr_pru), yr_ent.mean()))
mejora_vs_media = 1 - mae_mlp_euros / mae_base

assert 5 < mae_mlp_euros < 20, "El MAE debería ser de unos 12 €. ¿Has comparado con yr_pru en euros?"
assert 0.3 < mejora_vs_media < 0.8, "El MLP debería reducir el error a menos de la mitad de la referencia"
print(f"MAE del MLP: {mae_mlp_euros:.2f} € · MAE de la referencia (la media): {mae_base:.2f} € · mejora: {mejora_vs_media:.0%}")
print("✔ Ejercicio 5 correcto")''',
        29: '''# pista: construir_mlp_clasificacion(n, capas=(128, 64)).fit(..., epochs=15, validation_data=...)
keras.utils.set_random_seed(SEMILLA)
mlp_ancho = construir_mlp_clasificacion(Xc_ent.shape[1], capas=(128, 64))
hist_ancho = mlp_ancho.fit(Xc_ent, yc_ent, validation_data=(Xc_val, yc_val), epochs=15, batch_size=64, verbose=0)
auc_ancho = hist_ancho.history["val_auc"][-1]

assert mlp_ancho.count_params() > mlp_c.count_params() * 3, "La red ancha debe tener muchos más parámetros"
assert len(hist_ancho.history["val_auc"]) == 15, "Entrena 15 épocas"
print(f"AUC en validación de la red ancha: {auc_ancho:.3f} · parámetros: {mlp_ancho.count_params()} frente a {mlp_c.count_params()}")
print("✔ Mini-reto correcto")''',
    },
    "en_clase/S10_03_regularizacion_en_clase.ipynb": {
        11: '''# pista: np.argmin(val_loss) + 1; y la resta de los últimos valores de val_loss y loss
perd_val = h_base.history["val_loss"]
perd_ent = h_base.history["loss"]
epoca_optima = int(np.argmin(perd_val)) + 1          # índice del mínimo + 1 (Python cuenta desde 0)
brecha_final = perd_val[-1] - perd_ent[-1]           # validación final menos entrenamiento final

assert 1 <= epoca_optima <= 60, "epoca_optima debe estar entre 1 y 60 (recuerda sumar 1 porque Python cuenta desde 0)"
assert brecha_final > 0.2, "Debería haber una brecha clara (validación bastante peor que entrenamiento). Revisa el signo de la resta"
print(f"Mejor época: {epoca_optima} de 60 · brecha final = {brecha_final:.2f}")
print("✔ Ejercicio 1 correcto")''',
        13: '''# pista: entrenar(A_peq, y_peq, epocas=60, dropout=0.4) y cuenta las capas Dropout de m_drop.layers
m_drop, h_drop = entrenar(A_peq, y_peq, epocas=60, dropout=0.4)
n_dropout = sum(isinstance(capa, keras.layers.Dropout) for capa in m_drop.layers)

assert n_dropout == 2, "Con capas=(256, 128) debe haber 2 capas Dropout (una tras cada capa oculta)"
assert len(h_drop.history["loss"]) == 60, "Entrena 60 épocas"
print(f"Capas Dropout: {n_dropout} · épocas entrenadas: {len(h_drop.history['loss'])}")
print("✔ Ejercicio 2 correcto")''',
        17: '''# pista: keras.callbacks.EarlyStopping(...) y keras.callbacks.ReduceLROnPlateau(...) dentro de una lista
mis_callbacks = [
    keras.callbacks.EarlyStopping(monitor="val_loss", patience=8, restore_best_weights=True),
    keras.callbacks.ReduceLROnPlateau(monitor="val_loss", factor=0.5, patience=4),
]
m_es, h_es = entrenar(A_peq, y_peq, epocas=100, callbacks=mis_callbacks, l2=0.005, dropout=0.3)
epocas_reales = len(h_es.history["loss"])   # épocas realmente ejecutadas antes de la parada temprana

assert any(isinstance(c, keras.callbacks.EarlyStopping) for c in mis_callbacks), "Falta EarlyStopping"
assert any(isinstance(c, keras.callbacks.ReduceLROnPlateau) for c in mis_callbacks), "Falta ReduceLROnPlateau"
assert epocas_reales < 100, "La parada temprana debería haber cortado antes de las 100 épocas"
print(f"Entrenó {epocas_reales} de 100 épocas posibles. Mejor pérdida de validación: {min(h_es.history['val_loss']):.3f}")
print("✔ Ejercicio 3 correcto")''',
    },
    "para_casa/S10_03_regularizacion.ipynb": {
        11: None,
        13: None,
        17: None,
        23: '''carpeta_tmp = tempfile.mkdtemp()
ruta_modelo = os.path.join(carpeta_tmp, "modelo_cancelaciones.keras")
# pista: m_es.save(ruta_modelo); keras.models.load_model(ruta_modelo); .predict(A_val, verbose=0)
m_es.save(ruta_modelo)
m_cargado = keras.models.load_model(ruta_modelo)
prob_cargado = m_cargado.predict(A_val, verbose=0)
prob_original = m_es.predict(A_val, verbose=0)

assert os.path.exists(ruta_modelo), "No se encuentra el archivo: ¿has llamado a m_es.save(ruta_modelo)?"
assert np.allclose(prob_original, prob_cargado, atol=1e-6), "El modelo cargado debe dar las mismas predicciones que el original"
print("Modelo guardado y recargado correctamente:", round(os.path.getsize(ruta_modelo) / 1024), "KB")
print("✔ Ejercicio 4 correcto")''',
        29: '''# pista: entrenar(A_ent, y_ent, epocas=40, lote=64, callbacks=..., ...) con dropout/L2 y/o EarlyStopping
m_final, h_final = entrenar(A_ent, y_ent, epocas=40, lote=64, capas=(64, 32), l2=0.003, dropout=0.3,
                            callbacks=[keras.callbacks.EarlyStopping(monitor="val_loss", patience=6,
                                                                     restore_best_weights=True)])
mejor_perdida_val = m_final.evaluate(A_val, y_val, verbose=0)[0]

assert mejor_perdida_val < perdida_referencia, "Aún no supera a la referencia: prueba una red más pequeña, dropout o L2"
print(f"Tu mejor pérdida de validación: {mejor_perdida_val:.4f} (referencia {perdida_referencia:.4f})")
print("✔ Mini-reto correcto")''',
    },
}

# Las celdas «None» reutilizan la solución idéntica del cuaderno «en clase» o del mismo bloque.
HEREDADAS = {
    ("para_casa/S10_01_red_desde_cero.ipynb", 7): ("en_clase/S10_01_red_desde_cero_en_clase.ipynb", 7),
    ("para_casa/S10_01_red_desde_cero.ipynb", 11): ("en_clase/S10_01_red_desde_cero_en_clase.ipynb", 11),
    ("para_casa/S10_01_red_desde_cero.ipynb", 17): ("en_clase/S10_01_red_desde_cero_en_clase.ipynb", 17),
    ("para_casa/S10_02_mlp_keras.ipynb", 7): ("en_clase/S10_02_mlp_keras_en_clase.ipynb", 7),
    ("para_casa/S10_02_mlp_keras.ipynb", 11): ("en_clase/S10_02_mlp_keras_en_clase.ipynb", 11),
    ("para_casa/S10_02_mlp_keras.ipynb", 17): ("en_clase/S10_02_mlp_keras_en_clase.ipynb", 17),
    ("para_casa/S10_03_regularizacion.ipynb", 11): ("en_clase/S10_03_regularizacion_en_clase.ipynb", 11),
    ("para_casa/S10_03_regularizacion.ipynb", 13): ("en_clase/S10_03_regularizacion_en_clase.ipynb", 13),
    ("para_casa/S10_03_regularizacion.ipynb", 17): ("en_clase/S10_03_regularizacion_en_clase.ipynb", 17),
}


def resolver(nombre, idx):
    """Devuelve el texto de la celda resuelta (o None si esa celda no cambia)."""
    tabla = SOLUCIONES[nombre]
    if idx not in tabla:
        return None
    if tabla[idx] is not None:
        return tabla[idx]
    origen, origen_idx = HEREDADAS[(nombre, idx)]
    return SOLUCIONES[origen][origen_idx]


def construir(nombre):
    """Prepara el cuaderno resuelto (sin ejecutar) y devuelve el objeto nbformat."""
    origen = os.path.join(REPO, nombre.replace("/", os.sep))
    nb = nbformat.read(origen, as_version=4)
    cambios = 0
    for idx, nuevo in SOLUCIONES[nombre].items():
        texto = resolver(nombre, idx).strip("\n")
        nb.cells[idx]["source"] = texto
        cambios += 1
    # Metadatos: dejamos constancia de cómo se generó este cuaderno.
    nb.metadata["equipo"] = "Equipo Azul · Nauzet y Juanjo"
    nb.metadata["sprint"] = "S10 · Redes neuronales bien entrenadas"
    nb.metadata["origen"] = f"sprints/S10/2_Practica/{nombre}"
    return nb, cambios


def ejecutar(nombre, nb):
    """Ejecuta el cuaderno de arriba abajo en una carpeta temporal propia."""
    carpeta = tempfile.mkdtemp(prefix="s10_practica_")
    t0 = time.time()
    cliente = NotebookClient(
        nb,
        timeout=900,
        kernel_name="python3",
        resources={"metadata": {"path": carpeta}},
        allow_errors=False,          # si algo falla, queremos verlo, no taparlo
        record_timing=True,
    )
    cliente.execute()          # arranca el kernel, ejecuta de arriba abajo y lo cierra
    return time.time() - t0, carpeta


def main(objetivo=None):
    nombres = list(SOLUCIONES) if not objetivo else objetivo
    for nombre in nombres:
        nb, cambios = construir(nombre)
        print(f"→ {nombre}: {cambios} celdas resueltas", flush=True)
        segundos, carpeta = ejecutar(nombre, nb)
        salida = os.path.join(DESTINO, os.path.basename(nombre))
        nbformat.write(nb, salida)
        # Resumen rápido de errores (no debería haber ninguno)
        errores = [
            o for c in nb.cells if c.cell_type == "code"
            for o in c.get("outputs", []) if o.get("output_type") == "error"
        ]
        print(f"  ejecutado en {segundos:.0f} s · errores: {len(errores)} → {salida}", flush=True)
        if errores:
            for e in errores:
                print("   ", e.get("ename"), e.get("evalue"))
        shutil.rmtree(carpeta, ignore_errors=True)


if __name__ == "__main__":
    main(sys.argv[1:] or None)
