# Informe comparativo · ¿Vale la pena la red? (Sprint 10)

**EQUIPO AZUL** · **Nauzet** y **Juanjo** · IFCD107 · Sprint 10 «Redes neuronales bien entrenadas»
Cuaderno de referencia: `reto_vale_la_pena.ipynb` (ejecutado de arriba abajo, con semillas fijas).
Todas las cifras de este informe salen de esa ejecución; ninguna está escrita «de memoria».

---

## 1 · Pregunta y respuesta

**Recomendamos mantener el boosting de árboles como modelo de cancelaciones de TurisData** porque, con la
misma partición y las mismas métricas, la red **no lo mejora de forma demostrable**: la diferencia de AUC en
la prueba es de **+0,007 a favor de la red, con un intervalo del 95 % de [−0,005 ; +0,019] que incluye el 0**
(empate técnico), mientras la red tarda **19 veces más** en entrenar (8,6 s frente a 0,45 s), es **unas 37
veces más lenta** al puntuar (291 ms frente a 7,9 ms por cada 960 reservas) y es **mucho más difícil de
explicar** a quien tiene que decidir sobre una reserva concreta. En el problema del precio por noche, además,
el boosting **gana con claridad** (6,89 € de error medio frente a 11,16 € de la red).

«No compensa» es la respuesta; y está demostrada, que es lo que pedía el cliente.

---

## 2 · Objetivo del reto

La dirección de TurisData pregunta si debe **sustituir su modelo de cancelaciones por una red neuronal**. El
reto no es «hacer que la red gane», sino **responder con evidencias, con el coste incluido**: comparar un MLP
con el modelo clásico de árboles/boosting, medir con las mismas reglas, diagnosticar el sobreajuste y decidir.

Objetivos concretos:

1. Reproducir una referencia clásica honesta (boosting) y anotar su métrica **y su tiempo**.
2. Entrenar un MLP con buenas prácticas (L2, *dropout*, parada temprana, 3 semillas).
3. Probar variantes **eligiéndolas solo con la validación**.
4. Diagnosticar el sobreajuste con curvas de aprendizaje.
5. Comparar con incertidumbre y usar la prueba **una sola vez**.
6. Escribir una recomendación accionable, con coste, límites y riesgos.

---

## 3 · Descripción del conjunto de datos

| Aspecto | Dato |
|---|---|
| Fichero | `reservas_turisdata.csv` (datos oficiales del curso, **sintéticos**) |
| Filas | 6 000 reservas |
| Columnas | 18 en el CSV: **15 de entrada** (9 numéricas + 6 categóricas) + la respuesta (`cancelada`); se descartan `id_reserva` y las dos fechas en bruto (`fecha_reserva` no se usa; de `fecha_llegada` se deriva `mes_llegada`) |
| Variable a predecir | `cancelada` (1 = se canceló, 0 = no) |
| Tasa de cancelación | **45,9 %** |
| Numéricas (9) | `antelacion_dias`, `noches`, `adultos`, `ninos`, `peticiones_especiales`, `cliente_repetidor`, `cancelaciones_previas`, `mes_llegada`, `precio_noche` |
| Categóricas (6) | `tipo_habitacion` (4 valores), `regimen` (4), `canal` (4), `pais_origen` (8), `tarifa` (2), `deposito` (3) |
| Descartadas | `id_reserva` (identificador, no informa) y las fechas en bruto (se resume la llegada en `mes_llegada`) |
| Valores ausentes | **138 reservas sin país**; el codificador *one-hot* las trata como una categoría más |
| Reparto por canal | `web_intermediaria` 3 020 · `directo` 1 462 · `agencia` 1 190 · `empresa` 328 |
| Reparto por país | ES 1 607 · UK 1 496 · DE 870 · otros 598 · Nórdicos 418 · NL, IT, FR y los 138 sin país |

**Dato clave para el cliente:** como la tasa de cancelación es del 45,9 %, un modelo que dijera siempre «no
cancela» acertaría el **54,1 %**. Esa es la línea base contra la que hay que medir cualquier promesa.

---

## 4 · Preparación de los datos

1. **Una sola partición, igual para todos los modelos** (`random_state = SEMILLA = 42`, estratificada por la
   respuesta):

   | Montón | Reservas | % | Uso |
   |---|---|---|---|
   | Entrenamiento | 3 840 | 64 % | el modelo aprende |
   | Validación | 960 | 16 % | elegir variantes, leer curvas, medir umbral y equidad |
   | Prueba | 1 200 | 20 % | **veredicto final, una sola vez** |

   La estratificación funciona: la tasa de cancelación es **0,459 en los tres montones**.

2. **Escalado sin fugas.** Las 9 numéricas se estandarizan (`StandardScaler`) y las 6 categóricas se
   convierten en columnas 0/1 (`OneHotEncoder(handle_unknown="ignore")`), todo con un `ColumnTransformer`
   ajustado **solo** con el entrenamiento. La comprobación está en el cuaderno: la media de las columnas
   numéricas es **0,000** en entrenamiento (el escalador aprendió de ellas) y valores pequeños pero **no
   nulos** en validación (0,019 · 0,025 · −0,074 …), que es exactamente lo que debe pasar si no ha espiado.

3. **Resultado:** matrices de `(3840, 35)`, `(960, 35)` y `(1200, 35)` para la red; los árboles usan las
   mismas filas y columnas (a un árbol no le hace falta escalar, pero tampoco le perjudica).

4. **Problema elegido:** cancelaciones. El precio por noche se resuelve como extra en la sección 12, con
   partición propia y el mismo rigor.

---

## 5 · El modelo clásico de referencia

`HistGradientBoostingClassifier(max_iter=200, learning_rate=0.05, max_depth=4, random_state=42)`, entrenado
sobre las mismas filas y columnas ya preparadas.

| Métrica | Valor |
|---|---|
| AUC en **validación** | **0,734** |
| Tiempo de entrenamiento | **0,45 s** |
| Tiempo de puntuar 960 reservas | **7,9 ms** |
| Complejidad | 200 iteraciones × árboles de profundidad ≤ 4 |
| Explicabilidad | **alta**: importancia de variables y reglas legibles por árbol |

No se ha modificado la referencia para que la red gane; es el modelo que el cuaderno propone como «lo que ya
funciona en TurisData».

---

## 6 · Arquitectura de la red neuronal

```text
Entrada (35 columnas ya escaladas/codificadas)
   └─ Dense(64, ReLU, kernel_regularizer = L2(0,01))  → Dropout(0,3)
      └─ Dense(32, ReLU, kernel_regularizer = L2(0,01)) → Dropout(0,3)
         └─ Dense(1, sigmoide)  →  probabilidad de cancelar
Total: 4 417 pesos entrenables
```

- **4 417 pesos** calculados a mano: 35·64 + 64 + 64·32 + 32 + 32 + 1.
- La salida es una **sigmoide** porque el problema es binario; la pérdida, `binary_crossentropy`.
- **L2 = 0,01 y dropout = 0,3** son el resultado de la experimentación de la sección 8, no una elección a
  priori: se ajustaron **solo con la validación**.
- No se usa *batch normalization*: con 3 840 filas y una red de este tamaño no aportó nada en el cuaderno
  de práctica y añade piezas que mantener.

---

## 7 · Configuración del entrenamiento

| Elemento | Valor | Por qué |
|---|---|---|
| Optimizador | `Adam(tasa = 1e-3)` | el ajuste estándar y estable para este tamaño |
| Pérdida | `binary_crossentropy` | clasificación binaria: castiga mucho equivocarse con seguridad |
| Métrica vigilada | `AUC` (y `val_loss`) | el AUC no depende del umbral y es lo que se compara |
| Épocas máximas | **40** | tope del enunciado: más épocas no mejoran, solo sobreajustan |
| Tamaño de lote | 64 | 60 actualizaciones por época con 3 840 filas |
| Parada temprana | `EarlyStopping(monitor="val_loss", patience=6, restore_best_weights=True)` | devuelve los pesos de la mejor época, no los de la última |
| Semillas | **42** (partición) y **1, 2, 3** (redes) | medir cuánto depende el resultado del azar |
| Regularización | L2 = 0,01 en cada capa densa + dropout 0,3 | contenida y estable |
| Entorno | Python 3.12.4 · TensorFlow 2.21.0 · Keras 3.15.1 · scikit-learn 1.9.1 · NumPy 2.0.0 · CPU | sin GPU: no hace falta |

La red se entrena **tres veces**, una por semilla, y el veredicto usa la **media de las tres probabilidades**
(un pequeño *ensemble*). En las curvas y en las tablas se informa siempre de media **± desviación**.

---

## 8 · Experimentos realizados: las variantes del MLP

Se cambia **un solo ajuste cada vez** respecto a la base y se comparan las tres semillas. La decisión se toma
**solo con la validación**; la prueba no se toca en este experimento.

| Variante | Qué cambia | Error entrenamiento | Error validación | **AUC validación** | ± entre semillas | Tiempo (s) |
|---|---|---|---|---|---|---|
| Base | `capas=(64,32)`, `dropout=0.3`, `l2=0.003` | 0,591 | 0,618 | 0,744 | 0,001 | 9,5 ¹ |
| V1 · más simple | `capas=(32,)` | 0,579 | 0,605 | 0,746 | 0,001 | 8,9 ¹ |
| V2 · más dropout | `dropout=0.5` | 0,597 | 0,614 | 0,746 | 0,002 | 47,2 ¹ |
| **V3 · más L2** | **`l2=0.01`** | 0,606 | 0,615 | **0,748** | 0,001 | 44,7 ¹ |
| V4 · más ancha | `capas=(128,64)` | 0,586 | 0,623 | 0,743 | 0,002 | 14,3 ¹ |

¹ **Los tiempos dependen de la máquina y de su carga**, no del modelo: en esta misma ejecución, V2 y V3
salieron a 47 s y 45 s mientras V1 y la base tardaron unos 9 s, con arquitecturas equivalentes en coste. La
causa más probable es la carga del ordenador durante esas dos tandas, no las variantes. Por eso **la
comparación de coste del informe se hace en la sección 12**, con las dos redes medidas en las mismas
condiciones, y por eso las **métricas** (AUC, pérdida) son la base de todas las decisiones: son idénticas en
ejecuciones distintas, mientras los segundos no lo son.

**Lectura honesta de la tabla:**

- **Todas las variantes están entre 0,743 y 0,748 de AUC.** La horquilla completa es de **5 milésimas**: la
  arquitectura de esta red importa muy poco en este problema. Es la primera señal de que el techo lo pone el
  dato, no la red.
- La variante elegida es **V3 (L2 = 0,01)**: mejora +0,004 sobre la base, más que el ruido entre semillas
  (±0,001). Se cumple la regla de decisión escrita **antes** de ver los resultados.
- **Cautela metodológica (importante):** que +0,004 supere la dispersión entre semillas **no** significa que
  sea una mejora real. Esa dispersión solo mide la variabilidad del **entrenamiento**; no mide el error de
  muestreo del conjunto de validación, que con 960 reservas es del orden de ±0,01 en AUC. Dicho de otro modo:
  **el experimento de variantes no distingue estas cinco recetas**, y así se refleja en la recomendación.
- La red **más ancha es la peor** (0,743) y la que peor generaliza (error de validación 0,623 frente a 0,605
  de la más simple): más capacidad no es más acierto, es más facilidad para memorizar. Es la misma lección
  del mini-reto del cuaderno `S10_02` (red de 12 929 parámetros → 0,724 frente a 0,726 de la de 1 697).
- La pérdida **sube** al aumentar L2 (0,615 frente a 0,618 de la base, y 0,606 de error de entrenamiento
  frente a 0,591): es el castigo incluido en la cuenta. Por eso todas las comparaciones se hacen por **AUC**,
  nunca por pérdida.

---

## 9 · Curvas de aprendizaje y diagnóstico del sobreajuste

![Curvas de aprendizaje de las tres semillas](curvas_aprendizaje.png)

*Guardada también como `curvas_aprendizaje.png`. La línea vertical punteada marca la mejor época de cada
semilla. La pérdida incluye el castigo L2.*

| Semilla | Épocas | Mejor época | Pérdida val. en su mínimo | Pérdida val. final | Pérdida entr. final | Brecha final | Diagnóstico |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 30 | 0,611 | 0,613 | 0,601 | **0,011** | sin sobreajuste claro |
| 2 | 28 | 22 | 0,619 | 0,619 | 0,606 | **0,013** | sin sobreajuste claro |
| 3 | 32 | 26 | 0,613 | 0,614 | 0,602 | **0,012** | sin sobreajuste claro |

**Frase de diagnóstico (la que exige el reto):**

> *«Con la variante V3 (L2 = 0,01), la pérdida de validación toca su mínimo en la época 30 de 36 (0,611) y a
> partir de ahí no mejora, mientras la de entrenamiento sigue bajando hasta 0,601: **no hay sobreajuste
> claro**: las dos curvas bajan juntas y se quedan cerca.»*

**Por qué no hay sobreajuste aquí y sí lo había en el cuaderno `S10_03`:** allí la red era grande
(`(256, 128)`) con **800** reservas de entrenamiento; aquí es pequeña, con L2, *dropout* y **3 840** filas.
La brecha final pasa de **2,09** (cuaderno de práctica) a **0,011–0,013** (este reto), es decir, **entre 160 y 190 veces menor**. Las medidas correctoras están justificadas por ese contraste, no por la teoría:

| Medida | Qué evitó |
|---|---|
| Red pequeña (4 417 pesos) | 3 840 filas para 4 417 pesos no es «muchos más parámetros que datos»; una red de 12 929 pesos empeoró |
| L2 = 0,01 | pesos moderados en lugar de unos pocos enormes que memorizan |
| Dropout = 0,3 | que ninguna neurona dependa de otra concreta |
| Parada temprana (paciencia 6, `restore_best_weights`) | quedarse con la mejor época en vez de con la última, ya peor |
| Máximo 40 épocas | que el entrenamiento siguiera «presumiendo» de memoria |

---

## 10 · Comparación de métricas en la prueba (una sola vez)

| Modelo | AUC | AP | F1 | Exactitud | Tiempo de entrenamiento | Tamaño |
|---|---|---|---|---|---|---|
| **Boosting de árboles** | 0,738 | 0,722 | **0,639** | 0,672 | **0,45 s** | 200 iteraciones × árboles de profundidad ≤ 4 |
| **MLP (media de 3 semillas)** | **0,745** | **0,725** | 0,616 | 0,672 | 8,6 s | 4 417 pesos × 3 modelos |
| *(referencia tonta: «siempre no cancela»)* | 0,500 | 0,459 | 0,000 | 0,541 | — | — |

- AUC de validación del MLP: **0,748 ± 0,001** (3 semillas). El boosting no tiene dispersión entre semillas
  porque su azar está fijado con `random_state`; su incertidumbre la da el *bootstrap*.
- Los dos modelos **aciertan lo mismo** (exactitud 0,672) y quedan **13 puntos porcentuales por encima** de la referencia
  tonta. Pero el boosting consigue **mejor F1** (0,639 frente a 0,616): con el mismo número de aciertos, deja
  escapar menos cancelaciones reales.
- El **AUC** de la red es 0,007 mayor. La sección 11 dice si eso es real.

---

## 11 · Incertidumbre de los resultados

**Diferencia de AUC (MLP − boosting) en la prueba, con *bootstrap* de 300 remuestreos:**

```text
Diferencia de AUC (MLP − boosting): +0,007 · intervalo 95 %: [−0,005 ; +0,019]
Veredicto estadístico: Empate
```

El intervalo **contiene el 0**: los datos no permiten afirmar que la red sea mejor. Un +0,007 en 1 200
reservas está dentro de lo que el azar del muestreo produce por sí solo.

Además, la dispersión entre semillas del propio MLP (±0,001) es **menor** que el error de muestreo del
conjunto de validación (±0,01 aproximado con 960 casos). Por eso el informe **no** presenta las variantes de
la sección 8 como una mejora: su conclusión es que la red está en una meseta.

---

## 12 · Coste computacional

| Dimensión | Boosting | MLP (3 semillas) | Ratio |
|---|---|---|---|
| Entrenamiento | 0,45 s | 8,6 s | **×19** |
| Puntuar 960 reservas | 7,9 ms | 291 ms | **×37** |
| Tamaño del modelo | 200 iteraciones × árboles de profundidad ≤ 4 | 4 417 pesos × 3 modelos (81 KB el `.keras` de uno) | — |
| Piezas a mantener | 1 objeto de `scikit-learn` | TensorFlow/Keras + preprocesado congelado + 3 modelos + versiones | — |
| Ajuste disponible | pocos hiperparámetros, todos con sentido físico | arquitectura, L2, *dropout*, tasa, lote, épocas, parada… | — |
| Explicabilidad | **alta**: reglas e importancia de variables | **baja**: no hay una regla legible; hacen falta técnicas post-hoc | — |
| Hardware | CPU corriente | CPU corriente (aquí **sin GPU**) | — |

**Lo que este coste significa para TurisData:** el modelo se reentrena cada noche, así que 8,6 s no son un
problema de tiempo. El coste real es **de mantenimiento y de confianza**: hay que versionar TensorFlow, guardar
el preprocesado junto al modelo, reentrenar tres redes y explicar a negocio por qué una reserva concreta sale
marcada. A cambio se obtiene un AUC que, con estos datos, **no es demostrablemente mejor**.

---

## 13 · IA responsable: umbral, equidad y riesgos

### 13.1 · El umbral de 0,5 no es neutro (medido en validación)

| Umbral | F1 boosting | F1 MLP | Exactitud boosting | Exactitud MLP | % de reservas marcadas (MLP) |
|---|---|---|---|---|---|
| 0,30 | **0,691** | 0,686 | 0,631 | 0,629 | 72,0 % |
| 0,40 | 0,668 | **0,693** | 0,646 | 0,684 | 56,9 % |
| 0,50 | 0,636 | 0,629 | 0,674 | 0,685 | 38,9 % |
| 0,60 | 0,547 | 0,507 | 0,662 | 0,651 | 24,8 % |
| 0,70 | 0,412 | 0,354 | 0,631 | 0,620 | 12,9 % |

Bajar el umbral a 0,40 **sube el F1 de la red de 0,629 a 0,693** (mejor que el boosting en cualquier umbral),
pero marca el **56,9 %** de las reservas frente al 38,9 % actual: eso es *overbooking* de más. Subirlo a 0,60
deja habitaciones vacías. **El umbral es una decisión de negocio**, no del modelo: hay que ponerle precio a
cada tipo de error antes de elegirlo.

### 13.2 · Equidad por grupos (medido en validación)

| Canal | Reservas | AUC boosting | AUC MLP |
|---|---|---|---|
| `web_intermediaria` | 474 | 0,712 | **0,732** |
| `directo` | 234 | **0,727** | 0,712 |
| `agencia` | 190 | 0,721 | **0,744** |
| `empresa` | 62 | 0,771 | **0,776** |

| País | Reservas | AUC boosting | AUC MLP |
|---|---|---|---|
| ES | 250 | **0,754** | 0,753 |
| UK | 237 | 0,726 | **0,758** |
| DE | 142 | 0,687 | **0,701** |
| otros | 103 | 0,642 | **0,644** |
| Nórdicos | 84 | 0,781 | **0,819** |
| NL | 53 | 0,895 | **0,896** |
| IT | 38 | **0,858** | 0,828 |
| FR | 37 | 0,812 | **0,833** |

**Lo que se ve:** el grupo **`otros` (0,642 / 0,644)** y **DE (0,687 / 0,701)** son los peores para *ambos*
modelos, y el canal **`directo`** es el único donde el boosting gana claramente (0,727 frente a 0,712).
No es un sesgo que introduzca la red: es que hay **menos datos y menos señal** en esos grupos. La media de
0,74 esconde diferencias de **más de 0,25 de AUC entre países** (de 0,642 en `otros` a 0,896 en NL), y los
tres grupos con menos reservas (NL 53, IT 38 y FR 37) dan AUC sospechosamente altos: con tan pocos casos,
ese 0,89 es casi seguro **ruido de muestreo**, no una ventaja real. Además, **16 reservas de validación
(1,7 %)** se quedan fuera del desglose por país por tener un país con menos de 30 casos: sobre ellas no se
puede afirmar nada.

### 13.3 · Tres riesgos concretos, con su medida

1. **Riesgo: los datos son sintéticos.** Las 6 000 reservas están inventadas para el curso; las relaciones que
   aprende el modelo pueden no existir en reservas reales.
   *Medida:* repetir la comparación con los datos reales del hotel **antes** de cambiar nada en producción; el
   cuaderno ya está preparado para ello (solo cambia la ruta del CSV).
2. **Riesgo: el umbral y el coste de equivocarse.** Un «cancelará» de más provoca *overbooking* (recolocar al
   cliente: coste económico y reputacional); un «no cancelará» de más deja habitaciones vacías.
   *Medida:* medido en 13.1; el umbral debe fijarse con el coste real de cada error, y revisarse cuando cambie.
3. **Riesgo: grupos con pocos datos.** Los clientes de países poco frecuentes (`otros`, DE) y del canal
   `empresa` (62 reservas en validación) son peor atendidos por el modelo.
   *Medida:* medido en 13.2; no desplegar decisiones automáticas sobre grupos con menos de 30 casos por
   trimestre, y vigilar el AUC por grupo en cada reentrenamiento.

---

## 14 · Limitaciones

- **Los datos son sintéticos** y pequeños (6 000 filas, 35 columnas tras el *one-hot*). El resultado puede no
  transferirse a un hotel real.
- **Una sola partición.** Repetir la comparación con validación cruzada de 5 particiones daría un intervalo
  más estrecho; aquí se ha seguido la partición única que exige el reto para que todos los modelos se midan
  con las mismas reglas.
- **El test se usó una vez y no se repite.** Cualquier idea nueva (otra arquitectura, otro umbral ajustado al
  coste) exige **una nueva partición**: mirar la prueba otra vez invalidaría el veredicto.
- **El AUC no es una métrica de negocio.** Dice «ordena bien», no «cuánto dinero ahorra». Falta traducirlo a
  euros con el coste real del *overbooking* y de la habitación vacía.
- **La red se ha comparado en su mejor versión razonable** (variantes, regularización, 3 semillas). Una red
  mucho más grande o un ajuste más agresivo podrían cambiar el resultado, pero con 3 840 filas es poco
  probable, y el experimento V4 apunta en la dirección contraria (la red más ancha empeoró).
- **El «campeón del Sprint 8»** del equipo (XGBoost/LightGBM) no se ha usado: se ha seguido el boosting del
  cuaderno para que el resultado sea reproducible por cualquiera. Sustituirlo es un «siguiente paso» directo.

---

## 15 · Recomendación final para TurisData

**Recomendamos mantener el boosting y no sustituirlo por una red neuronal**, por tres razones con cifras:

1. **No hay mejora demostrable.** Diferencia de AUC en la prueba **+0,007** con intervalo **[−0,005 ; +0,019]**,
   que incluye el 0. Con el mismo número de aciertos (0,672), el boosting incluso tiene **mejor F1**
   (0,639 frente a 0,616).
2. **Cuesta entre 19 y 37 veces más** en entrenamiento y en uso, y añade tres modelos, una librería pesada y el
   preprocesado a mantener.
3. **Es más difícil de explicar.** El boosting se justifica variable a variable; la red no. Para decisiones que
   acaban en *overbooking*, la explicabilidad no es un adorno.

**Qué sí recomendamos hacer con el modelo actual:**

- **Ajustar el umbral con criterio económico.** En validación, bajar a 0,40 sube el F1 de 0,629 a 0,693 a costa
  de marcar más reservas. Es dinero: hay que decidirlo con el coste real de cada error.
- **Vigilar el rendimiento por grupo:** el AUC cae a 0,64 en el grupo `otros` y a 0,69 en DE. Antes de
  automatizar decisiones, medir por canal y país cada trimestre.
- **Repetir este mismo experimento con datos reales.** El cuaderno está listo: cambia el CSV y vuelve a
  ejecutar.

**¿Cuándo cambiaría la recomendación?** Si en la prueba el intervalo de la diferencia dejara de incluir el 0
con una mejora de al menos +0,02 de AUC, o si el F1 mejorara de forma clara y estable. Y sobre todo si el
problema cambiara de naturaleza: con **imágenes** (fotos de habitaciones), **texto** (reseñas, peticiones
especiales en lenguaje natural) o **series temporales** (ocupación día a día), la red convolucional o
recurrente aporta algo que un árbol no puede construir. Con 35 columnas tabulares ya resumidas, no.

---

## 16 · Extra · La variante de regresión (precio por noche)

Mismo rigor: se quita `precio_noche` de las entradas, partición propia con la misma semilla
(3 840 / 960 / 1 200), escalado solo con el entrenamiento y **una sola** mirada a la prueba.

| Modelo | MAE en la prueba (€) | RMSE en la prueba (€) | MAE en validación (€) |
|---|---|---|---|
| Siempre el precio medio (referencia tonta) | 25,52 | 33,34 | — |
| Ridge (regresión lineal) | 11,87 | 14,96 | 11,69 |
| **Boosting de árboles** | **6,89** | **9,24** | **6,91** |
| MLP (media de 3 semillas) | 11,16 | 14,15 | 11,06 ± 0,09 |

**Diferencia de MAE (boosting − MLP): −4,27 € · intervalo 95 %: [−4,68 € ; −3,85 €].**

El signo se lee así: la diferencia se calcula **MAE(boosting) − MAE(MLP)**; al ser **negativa**, el boosting
se equivoca **menos**. El intervalo no incluye el 0: **la ventaja del boosting es clara**, no es ruido. La red
se queda al nivel de una simple regresión lineal (11,16 € frente a 11,87 €) y **un 62 % peor** que el boosting.

Esto refuerza la recomendación: en el segundo problema el veredicto no es «empate», es **derrota clara de la
red**.

---

## 17 · Uso de la IA

- **Para qué se ha usado.** Para entender conceptos (diferencia entre «sobreajuste» y «ruido de muestreo»),
  para revisar redacción y claridad del informe y del README, y para preparar código repetitivo (los bucles de
  variantes y el *bootstrap*). También para comprobar la coherencia entre el cuaderno y las cifras del informe.
- **Qué se ha comprobado a mano.** Todo se ha **ejecutado de arriba abajo** (*Reiniciar y ejecutar todo*) y las
  cifras del informe se han copiado de la salida real del cuaderno, no de la respuesta de una IA. Los cuatro
  ejercicios pasan sus `assert` oficiales. Las soluciones de las prácticas se contrastaron una a una con
  `Solucionario_en_clase.md` y `Solucionario_para_casa.md`. Los tiempos se han medido con `time.time()` en
  este ordenador concreto, así que en otro equipo cambiarán (las métricas no).
- **Un fallo concreto de la IA que se detectó y se corrigió.** En la variante de regresión, el texto que
  interpretaba el resultado del *bootstrap* estaba escrito con **el signo invertido**: con una diferencia de
  MAE de −4,27 € (el boosting se equivoca menos) la primera versión imprimía «la red comete MENOS error». Se
  detectó comparando esa frase con los MAE absolutos de la tabla (6,89 € frente a 11,16 €), se corrigió la
  condición y se añadió al cuaderno una línea que **explica el signo** para que no pueda repetirse el error.
  Es exactamente el tipo de error que la ficha del reto avisa: la IA explica con mucha seguridad algo que está
  mal.
- **Nada de datos personales ni claves** se ha compartido con ninguna IA: los datos son sintéticos y del curso.

---

## 18 · Revisión con la rúbrica

**Revisado por:** Nauzet · **Fecha:** 18/11/2025
*(Revisa quien **no** escribió el informe: el cuaderno y los experimentos los trabajó Nauzet; el informe lo
redactó Juanjo. La revisión del cuaderno la firma Juanjo en el apartado siguiente.)*

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---|---|
| **Corrección técnica** | **4** | Se reinicia y ejecuta de arriba abajo en un kernel limpio: **33 celdas de código, 0 errores**, los cuatro ejercicios pasan sus `assert`, hay **una sola partición** (3 840/960/1 200 con 0,459 de tasa en los tres montones), el escalador se ajusta solo con el entrenamiento (media 0,000 en entrenamiento y −0,074…0,025 en validación), la prueba se usa una única vez (sección 6) y el modelo guardado se recarga dando el **mismo AUC (0,745)**. |
| **Reproducibilidad** | **4** | `README.md` indica versiones (Python 3.12.4, TensorFlow 2.21.0, Keras 3.15.1, scikit-learn 1.9.1), las semillas (42 y 1, 2, 3) y la ruta exacta de los datos (`Solucion_010/data/reservas_turisdata.csv`); dos ejecuciones completas seguidas dan **las mismas métricas** (0,738 / 0,745 · IC [−0,005; +0,019]) y solo cambian los tiempos. |
| **Análisis y comunicación al cliente** | **4** | La recomendación está en la primera línea («Recomendamos mantener el boosting… porque…»), da media ± desviación (0,748 ± 0,001), dice **explícitamente que la diferencia es ruido** porque el intervalo incluye el 0, añade el coste (×19 entrenando, ×37 puntuando, explicabilidad), los límites y **cuándo cambiaría la recomendación** (imágenes/texto/series, o +0,02 de AUC con el intervalo fuera del 0). |
| **IA responsable** | **4** | Tres riesgos concretos del caso (datos **sintéticos**, umbral/*overbooking* y grupos con pocos datos) **con la medida aplicada y su efecto medido**: F1 de la red de 0,629 a 0,693 al bajar el umbral a 0,40, marcando el 56,9 % de las reservas; y AUC por canal y país, que destapa el grupo `otros` (0,644) frente a Nórdicos (0,819). Incluye un **fallo real de la IA detectado y corregido** (signo invertido en la lectura del MAE). |

**Lo primero que mejoraríamos:** repetir la comparación con **validación cruzada de 5 particiones** (o con los
datos reales del hotel) para tener un intervalo más estrecho que el de una sola partición de 1 200 reservas;
es lo único que hoy impide distinguir de verdad entre recetas que difieren en 5 milésimas de AUC.

---

### Revisión del cuaderno (la firma quien no lo escribió)

**Revisado por:** Juanjo · **Fecha:** 18/11/2025

Comprobado en una pestaña nueva, siguiendo solo el `README.md`: el cuaderno se ejecuta entero sin errores, las
cifras de las tablas coinciden con las del informe (AUC 0,738 / 0,745, IC [−0,005 ; +0,019], MAE 6,89 € /
11,16 €), la prueba no se usa antes de la sección 6, el escalador solo ve el entrenamiento y el modelo recargado
da exactamente las mismas probabilidades. **Nivel: 4** en los cuatro criterios, con la misma prueba indicada
arriba.
