# Resultados de las prácticas · Sprint 10 · EQUIPO AZUL (Nauzet y Juanjo)

Este documento es el **acta de las prácticas**: qué ejercicios trae cada cuaderno, qué se ha escrito en
cada hueco, **qué valor da el solucionario oficial** y **qué valor ha salido realmente** al ejecutar el
cuaderno de arriba abajo con las versiones de este entorno.

- Los cuadernos se han resuelto **partiendo de los archivos oficiales del repositorio**, sin tocar los
  originales: se copian, se sustituyen **solo** las celdas de ejercicio y se ejecutan.
- Todos los `assert` oficiales (las comprobaciones automáticas) se conservan **tal cual**. Si uno fallara,
  la ejecución se habría detenido: no hay comprobaciones desactivadas ni envueltas en `try/except`.
- Los valores se han contrastado con `Solucionario_en_clase.md` y `Solucionario_para_casa.md`. Las
  pequeñas diferencias están dentro de lo que el propio solucionario avisa («tus cifras pueden diferir un
  poco»), porque aquí se usan **otra versión de TensorFlow/Keras y otro ordenador**.

**Entorno de ejecución**

| Elemento | Versión |
|---|---|
| Python | 3.12.4 |
| TensorFlow | 2.21.0 (CPU, Windows) |
| Keras | 3.15.1 |
| scikit-learn | 1.9.1 |
| NumPy | 2.0.0 |
| pandas | 2.2.2 |
| matplotlib | 3.9.0 |
| Ejecución | `nbclient` 0.11.0 (kernel real de Jupyter, de arriba abajo) |
| Semilla global | `SEMILLA = 42` (`keras.utils.set_random_seed`) |

**Resumen:** 6 cuadernos ejecutados sin errores · **25 ejercicios + 3 mini-retos** con su `✔` ·
0 fallos de comprobación.

| Cuaderno | Ejercicios | Mini-retos | Errores | Celdas |
|---|---|---|---|---|
| `S10_01_red_desde_cero_en_clase.ipynb` | 3 | — | 0 | 32 |
| `S10_02_mlp_keras_en_clase.ipynb` | 3 | — | 0 | 30 |
| `S10_03_regularizacion_en_clase.ipynb` | 3 | — | 0 | 35 |
| `S10_01_red_desde_cero.ipynb` | 4 | 1 | 0 | 57 |
| `S10_02_mlp_keras.ipynb` | 5 | 1 | 0 | 51 |
| `S10_03_regularizacion.ipynb` | 4 | 1 | 0 | 54 |

---

## S10_01 · Una red neuronal desde cero, solo con NumPy

| Ejercicio | Qué había que escribir | Solución aplicada | Esperado (solucionario) | Obtenido | ✔ |
|---|---|---|---|---|---|
| 1 | `neurona(x, pesos, sesgo)` | `sigmoide(np.dot(x, pesos) + sesgo)` | `0.802` | `0.802` | ✅ |
| 2 | `relu(z)` y `relu_derivada(z)` | `np.maximum(0, z)` y `(z > 0).astype(float)` | `[0, 0, 3] · [0, 0, 1]` | `[0.0, 0.0, 3.0] · [0.0, 0.0, 1.0]` | ✅ |
| 3 | `paso_gradiente(parametros, gradientes, tasa)` | diccionario por comprensión `{k: p[k] - tasa * g[k]}` | `[0.95, 2.1] · [0.4]` | `[0.95, 2.1] · [0.4]` | ✅ |
| 4 (casa) | `exactitud_val` y `mejora_sobre_lineal` | `(mejor.predecir(X_val) == y_val).mean()` y resta con `lineal.score` | `100.0 % · 49.4 % · 51 puntos` | `100.0 % · 49.4 % · 51 puntos` | ✅ |
| Mini-reto (casa) | Red de 4 neuronas con `tasa=0.01` | `RedNeuronal(2, 4).entrenar(..., epocas=1500, tasa=0.01, ...)` | `0.606` | `0.606` | ✅ |

**Qué enseñan estos ejercicios (en una frase cada uno):**

- **Ejercicio 1.** Una neurona es *multiplicar por unos pesos, sumar, añadir un sesgo y pasar el resultado
  por la sigmoide*. Con entradas 0 y sesgo 0 da exactamente 0,5: la neurona está indecisa.
- **Ejercicio 2.** La derivada de la ReLU vale 1 donde la neurona está activa y 0 donde está apagada: una
  neurona apagada **no aprende** en esa muestra, porque el error no puede viajar hacia atrás a través de ella.
- **Ejercicio 3.** Se **resta** el gradiente porque el gradiente apunta hacia donde el error sube. Se
  devuelve un diccionario **nuevo** para no modificar el original mientras se entrena.
- **Ejercicio 4.** Un modelo lineal acierta un 49,4 % en los dos anillos (azar); la red de 8 neuronas
  acierta el 100 %. **51 puntos porcentuales** de diferencia en un problema que ninguna recta resuelve.
- **Mini-reto.** Con `tasa=0.01` (30 veces menor), la misma red solo llega al 60,6 % en 1500 épocas: los
  pasos son tan pequeños que no ha avanzado. Una tasa enorme (p. ej. 50) sería peor: se saltaría el mínimo y
  la pérdida subiría.

## S10_02 · Tu primer MLP en Keras: cancelaciones y precio por noche

| Ejercicio | Qué había que escribir | Solución aplicada | Esperado (solucionario) | Obtenido | ✔ |
|---|---|---|---|---|---|
| 1 | `cols_num` y `cols_cat` | 8 numéricas + 6 categóricas (sin `id_reserva`, sin fechas, sin `cancelada`) | `14 variables` | `14 variables` | ✅ |
| 2 | `construir_mlp_clasificacion` | `Sequential` + `Dense(relu)` por capa + `Dense(1,"sigmoid")`, compilado con `adam`/`binary_crossentropy`/`AUC`+`accuracy` | `1 697 parámetros` | `1 697 parámetros` | ✅ |
| 3 | `auc_mlp`, `auc_log`, `mlp_gana` | `roc_auc_score` sobre probabilidades y margen de 0,02 | `0.727 · 0.746 · False` | `0.726 · 0.746 · False` | ✅ |
| 4 (casa) | `construir_mlp_regresion` | Igual pero `Dense(1)` sin activación, `mse` y `mae` | `MAE val. 0.33` | `MAE val. 0.33` | ✅ |
| 5 (casa) | `mae_mlp_euros`, `mae_base`, `mejora_vs_media` | `mean_absolute_error` y `1 − mae/mae_base` | `11.81 € · 25.52 € · 54 %` | `11.81 € · 25.52 € · 54 %` | ✅ |
| Mini-reto (casa) | Red ancha `(128, 64)`, 15 épocas | `construir_mlp_clasificacion(n, capas=(128, 64))` | `0.724 · 12 929` | `0.724 · 12 929` | ✅ |

**Lectura de los resultados:**

- **La red NO gana a la regresión logística en este problema** (0,726 frente a 0,746). Es el resultado que
  el propio cuaderno espera: `mlp_gana = False`. Es la primera pista de la respuesta al reto.
- **En precio, la red sí mejora mucho a predecir siempre la media** (11,81 € frente a 25,52 €, un 54 % menos
  de error), pero eso solo demuestra que hay señal en las variables, no que la red sea la mejor opción.
- **La red ancha (12 929 parámetros) no es mejor que la pequeña (1 697)**: 0,724 frente a 0,726. Más
  capacidad no es más acierto; con datos tabulares pequeños, a menudo es solo más facilidad para memorizar.

## S10_03 · Entrenar bien: sobreajuste, regularización y callbacks

| Ejercicio | Qué había que escribir | Solución aplicada | Esperado (solucionario) | Obtenido | ✔ |
|---|---|---|---|---|---|
| 1 | `epoca_optima` y `brecha_final` | `int(np.argmin(perd_val)) + 1` y `perd_val[-1] - perd_ent[-1]` | `2 de 60 · 2.11` | `2 de 60 · 2.09` ¹ | ✅ |
| 2 | `m_drop`, `h_drop`, `n_dropout` | `entrenar(A_peq, y_peq, epocas=60, dropout=0.4)` y contar capas `Dropout` | `2 capas · 60 épocas` | `2 capas · 60 épocas` | ✅ |
| 3 | `mis_callbacks`, `m_es`, `h_es` | `EarlyStopping(patience=8, restore_best_weights=True)` + `ReduceLROnPlateau(factor=0.5, patience=4)` | `26 de 100 · 0.743` | `26 de 100 · 0.743` | ✅ |
| 4 (casa) | `m_cargado`, `prob_cargado` | `m_es.save(ruta)`, `keras.models.load_model(ruta)`, `.predict(A_val)` | `525 KB` | `525 KB` | ✅ |
| Mini-reto (casa) | `m_final`, `mejor_perdida_val` | red `(64, 32)`, `l2=0.003`, `dropout=0.3`, parada temprana con `patience=6` | `0.6151 (ref. 1.3336)` | `0.6151 (ref. 1.3377)` ¹ | ✅ |

¹ Diferencia normal entre ejecuciones: el solucionario avisa de que las cifras pueden variar un poco según
la máquina y la versión. Las dos comprobaciones automáticas pasan igualmente.

**Lectura de los resultados:**

- **Ejercicio 1.** La red grande con solo 800 reservas alcanza su mejor validación en la **época 2 de 60** y
  acaba con una brecha de **2,09** entre validación y entrenamiento. Eso es sobreajuste de manual: memoriza
  y deja de generalizar casi de inmediato.
- **Ejercicio 2.** El `Dropout(0.4)` añade **una capa por cada capa oculta**: 2 en total. Durante el
  entrenamiento apaga el 40 % de las neuronas al azar en cada paso; al predecir están todas activas.
- **Ejercicio 3.** Con L2 y *dropout* más la parada temprana, el entrenamiento se corta en la **época 26**
  de 100 posibles: la validación había dejado de mejorar 8 épocas antes. La mejor pérdida de validación es
  **0,743**, la mitad que la brecha del ejercicio 1. `restore_best_weights=True` devuelve los pesos de esa
  mejor época; sin él, se quedaría con la última, ya peor.
- **Ejercicio 4.** Los **525 KB** del archivo `.keras` contienen la arquitectura y los pesos; el modelo
  recargado da **exactamente** las mismas probabilidades. En producción hay que guardar **también** el
  preprocesado (`pre`): si el escalador cambia, las predicciones dejan de tener sentido.
- **Mini-reto.** La red regularizada y con parada temprana baja la pérdida de validación a **0,6151** frente
  a **1,3377** de la red grande entrenada «a ciegas» hasta la época 40: **menos de la mitad**, con muchos
  menos parámetros.

---

## Cómo reproducir estas prácticas

```powershell
# 1. Situarse en la carpeta del equipo
cd Solucion_010\herramientas

# 2. Resolver y ejecutar los seis cuadernos (descarga los datos si no están)
python construir_practicas.py

# 3. Comprobar que las salidas coinciden con el solucionario
python verificar_practicas.py
```

Los cuadernos ya ejecutados están en `practicas/` y llevan las salidas y los gráficos **visibles**. Se
pueden abrir en Colab o en Jupyter y volver a ejecutar (*Reiniciar y ejecutar todo*); los datos se descargan
solos la primera vez.
