# Tema 07 · Métricas y validación cruzada
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable:** `cuaderno_3niveles.ipynb`, apartado «Tema 07» (celdas 152 a 171).
> Todos los números salen de ahí, sobre `reservas_sucio.csv` ya limpio.

---

## 1 · Explicación teórica

**Qué es.** Una métrica es **una forma de resumir aciertos y errores en un número**. Como ninguna lo
resume todo, hay que saber **cuál elegir y por qué**.

**El punto de partida: la matriz de confusión**, que cuenta los cuatro resultados posibles:

| | predice NO | predice SÍ |
|---|---|---|
| **real NO** | Verdadero Negativo (**VN**) | Falso Positivo (**FP**) |
| **real SÍ** | Falso Negativo (**FN**) | Verdadero Positivo (**VP**) |

**Todas las métricas salen de esas cuatro casillas.** Escritas como fórmulas, y explicadas antes de
usarlas:

$$\text{Acierto}=\frac{VP+VN}{VP+VN+FP+FN}\qquad
\text{Precisión}=\frac{VP}{VP+FP}\qquad
\text{Recall}=\frac{VP}{VP+FN}$$

$$F_1=2\cdot\frac{\text{Precisión}\cdot\text{Recall}}{\text{Precisión}+\text{Recall}}$$

- **Acierto:** del total de casos, ¿qué fracción he acertado? Fácil de entender y **peligroso con
  clases desbalanceadas**.
- **Precisión:** de todos los que he marcado como «sí», ¿qué fracción lo eran? Mide las **falsas
  alarmas**.
- **Recall:** de todos los que eran «sí», ¿a qué fracción he pillado? Mide los **casos que se
  escapan**.
- **F1:** media **armónica** (no aritmética) de las dos. Se usa la armónica porque castiga los
  extremos: si precisión = 1 y recall = 0, la media aritmética daría 0,5, pero el F1 da **0**, que
  es lo que merece un modelo que no detecta nada.
- **AUC:** área bajo la curva ROC. Mide si el modelo **ordena** bien el riesgo, sin fijar umbral.

---

## 2 · 🟢 NIVEL BÁSICO

### 2.1 · La matriz de confusión del modelo

```python
prediccion = modelo_lr.predict(X_test)
matriz_confusion = confusion_matrix(y_test, prediccion)
```

**Resultado real:**

```text
                 predice NO  predice SÍ
real NO cancela         106          53
real SÍ cancela          43          98

VN: 106   FP: 53   FN: 43   VP: 98
total: 300 = filas de test: 300
```

**Cómo se interpreta:** las cuatro casillas son las cuatro formas de acertar o equivocarse:

| Casilla | Valor | Significado |
|---|---|---|
| **VN** = 106 | Dijo «no cancela» y era verdad | Acierto |
| **FP** = 53 | Dijo «cancela» y no canceló | **Falsa alarma** |
| **FN** = 43 | Dijo «no cancela» y **sí** canceló | **Se le escapó** |
| **VP** = 98 | Dijo «cancela» y acertó | Acierto |

### 2.2 · Las cuatro métricas calculadas **a mano**

```python
acierto_mano   = (vp + vn) / (vp + vn + fp + fn)
precision_mano = vp / (vp + fp)
recall_mano    = vp / (vp + fn)
f1_mano        = 2 * precision_mano * recall_mano / (precision_mano + recall_mano)
```

**Resultado real:**

```text
acierto   = (VP+VN)/total = (98+106)/300 = 0.6800
precisión = VP/(VP+FP)    = 98/(98+53) = 0.6490
recall    = VP/(VP+FN)    = 98/(98+43) = 0.6950
F1        = 2*P*R/(P+R)   = 0.6712
```

**Cómo se interpreta:**
- **Acierto 0,6800**: 204 de 300 reservas clasificadas bien.
- **Precisión 0,6490**: cuando el modelo dice «va a cancelar», **acierta 2 de cada 3**.
- **Recall 0,6950**: de las **141** cancelaciones reales, **detecta 98**.
- **F1 0,6712**: el equilibrio entre las dos.

### 2.3 · Las mismas métricas con `scikit-learn`

**Resultado real:**

```text
accuracy_score : 0.68      precision_score: 0.649
recall_score   : 0.695     f1_score       : 0.6712

¿coinciden con el cálculo a mano? True
```

Y el `classification_report` completo:

```text
              precision    recall  f1-score   support

  no cancela       0.71      0.67      0.69       159
     cancela       0.65      0.70      0.67       141

    accuracy                           0.68       300
```

**Cómo se interpreta:** hacerlas **una vez a mano** sirve para entender de dónde salen; a partir de
ahí, siempre con `sklearn`. Y coincide exactamente (`True`), lo que confirma que la fórmula a mano y
la función hacen lo mismo.

### 2.4 · Lo que de verdad le importa al hotel

**Resultado real:**

```text
de las 141 cancelaciones reales del test, el modelo detecta 98 (69.5 %) y se le escapan 43
y avisa 53 veces de cancelaciones que no ocurrieron (falsas alarmas)
```

**Cómo se interpreta — y esta es la frase para el cliente:** **de cada 100 reservas que se van a
cancelar, detecta 69 y se le escapan 31.** Eso es mucho más útil que decir «acierta el 68 %».

### 2.5 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Usar solo el acierto | El tonto «parece» aceptable (0,53) y su F1 es 0 | Mirar la matriz completa |
| Confundir VP con FN | Se cuenta al revés | Recordar: **F**also = se equivoca; **N**egativo/Positivo = lo que **dijo** |
| Calcular el AUC con etiquetas en vez de probabilidades | Error de tipo | `predict_proba(X)[:, 1]` |
| No mirar el `support` | No se sabe sobre cuántos casos se calcula | Leer el `classification_report` entero |

---

## 3 · 🟡 NIVEL MEDIO

### 3.1 · El umbral: la decisión que casi nadie mira

```python
for umbral in [0.3, 0.4, 0.5, 0.6, 0.7]:
    prediccion_umbral = (probabilidades >= umbral).astype(int)
```

**Resultado real:**

| umbral | dice «cancela» | precisión | recall | F1 |
|---|---|---|---|---|
| 0,3 | 215 | 0,572 | **0,872** | 0,691 |
| 0,4 | 180 | 0,617 | 0,787 | **0,692** |
| **0,5** | 151 | 0,649 | 0,695 | 0,671 |
| 0,6 | 118 | 0,695 | 0,582 | 0,633 |
| 0,7 | 82 | 0,732 | 0,426 | 0,538 |

**Cómo se interpreta — aquí se ve el compromiso (*trade-off*) con números:**

- **Bajar el umbral** → el modelo dice «cancela» más veces → **sube el *recall*** (de 0,426 a 0,872)
  pero **baja la precisión** (de 0,732 a 0,572): más falsas alarmas.
- **Subir el umbral** → lo contrario: pocas alarmas pero **se le escapan** casi todas las
  cancelaciones.
- **El 0,5 no es una ley**, es una convención. Se elige según el **coste del error**.

**En este problema:** el hotel llama a los clientes de riesgo para ofrecerles algo. Una llamada de
más cuesta poco; una habitación vacía cuesta mucho. Por eso aquí **conviene bajar el umbral**
(alrededor de 0,30–0,40), y el F1 óptimo está en **0,692** con umbral 0,4.

### 3.2 · La curva ROC y el AUC

```python
fpr, tpr, umbrales = roc_curve(y_test, probabilidades)
auc = roc_auc_score(y_test, probabilidades)
```

**Resultado real:** `AUC: 0.7525` · `puntos de la curva: 118`

**Cómo funciona la curva ROC:** se recorren **todos** los umbrales posibles. En cada uno se calcula:

- **eje Y** = *recall* = $\frac{VP}{VP+FN}$ → cuántas cancelaciones pillo.
- **eje X** = falsos positivos = $\frac{FP}{FP+VN}$ → cuántas falsas alarmas genero.

La curva va del punto (0,0) al (1,1). **Un modelo perfecto pasaría por la esquina (0,1)**: todas las
cancelaciones detectadas y ninguna falsa alarma. El **AUC** es el **área** bajo esa curva:

| AUC | Qué significa |
|---|---|
| 0,5 | **Azar**: la diagonal |
| 0,7–0,8 | Aceptable para problemas con señal débil |
| 0,9+ | Muy bueno |
| 1,0 | Perfecto (sospechoso: suele indicar fuga) |

**Resultado real: 0,7525**, claramente por encima del **0,5000** del modelo tonto. Y su gran ventaja:
**no depende del umbral**, así que sirve para comparar modelos de forma justa.

### 3.3 · La tabla comparativa que hay que presentar siempre

**Resultado real:**

| modelo | acierto | precisión | recall | F1 | AUC |
|---|---|---|---|---|---|
| modelo tonto | 0,53 | 0,000 | 0,000 | 0,0000 | **0,5000** |
| regresión logística | 0,68 | 0,649 | 0,695 | 0,6712 | **0,7525** |

**Cómo se interpreta:** el tonto acierta **0,53** pero su **precisión, recall y F1 son 0** (nunca dice
«cancela») y su **AUC es 0,5** (azar). **Las cinco métricas juntas cuentan la historia completa**; el
acierto solo, no.

### 3.4 · Cuándo usar cada métrica

| Si el coste de equivocarse es… | Métrica a mirar |
|---|---|
| Simétrico (da igual FP que FN) | **Acierto** (solo si las clases están equilibradas) |
| **No detectar** un caso es caro (fraude, cancelación) | **Recall** |
| **Dar una falsa alarma** es caro (llamadas, descuentos) | **Precisión** |
| Los dos importan | **F1** |
| Hay que **ordenar** el riesgo (a quién llamo primero) | **AUC** |

---

## 4 · 🔴 NIVEL AVANZADO

### 4.1 · `KFold` frente a `StratifiedKFold`

**Resultado real (proporción de canceladas en el trozo de validación de cada vuelta):**

| vuelta | `KFold` | `StratifiedKFold` |
|---|---|---|
| 1 | **0,5208** | 0,4708 |
| 2 | **0,4375** | 0,4708 |
| 3 | 0,4417 | 0,4708 |
| 4 | 0,4833 | 0,4708 |
| 5 | 0,4708 | 0,4708 |

**Cómo se interpreta:** con `KFold` la proporción baila entre **0,4375 y 0,5208** (más de 8 puntos).
Con `StratifiedKFold` es **0,4708 las cinco veces**: constante. Menos variación en los trozos → medida
**más fiable**.

> Y con una **clase rara** el problema es peor: `KFold` puede dar un trozo **sin ningún positivo**, y
> entonces la métrica es impredecible. Ver la Solución 6.

### 4.2 · Validación cruzada con varias métricas a la vez

```python
cross_validate(modelo, X_train, y_train, cv=cv_estratificado,
               scoring=["roc_auc", "f1", "accuracy", "recall", "precision"])
```

**Resultado real:**

| Métrica | Media | Desviación |
|---|---|---|
| AUC | **0,7581** | 0,0250 |
| F1 | 0,6602 | 0,0288 |
| acierto | 0,6867 | 0,0229 |
| recall | 0,6478 | 0,0417 |
| precisión | 0,6744 | 0,0260 |

Tiempo total de ajuste: **0,16 s**

**Cómo se interpreta:** `cross_validate` da **todas las métricas en una sola pasada**, y **siempre con
media y desviación**. La desviación dice **cuánto fiarse de la media**:

- El **recall** es la métrica **más inestable** (desviación 0,0417): depende más de qué casos caigan.
- El **acierto** es el más estable (0,0229)… y también el menos informativo.
- **Siempre media ± desviación**, nunca la media sola.

### 4.3 · ¿La diferencia entre dos modelos es real o es ruido?

Comparar **medias** no basta. Comparamos **vuelta a vuelta** (*emparejado*):

**Resultado real:**

| vuelta | regresión logística | KNN (25 vecinos) | diferencia |
|---|---|---|---|
| 1 | 0,7462 | 0,7235 | +0,0227 |
| 2 | 0,7556 | 0,7047 | +0,0509 |
| 3 | 0,8056 | 0,7312 | +0,0744 |
| 4 | 0,7509 | 0,6904 | +0,0605 |
| 5 | 0,7324 | 0,6698 | +0,0626 |

```text
media de la diferencia: 0.0542 · desviación: 0.0174
vueltas en las que gana la RL: 5 de 5
```

**Cómo se interpreta:** la diferencia media es **+0,0542** y **gana en las 5 de 5 vueltas**, siempre
con signo positivo. **La conclusión es sólida**: no es casualidad de una partición.

> **El contraste que hay que enseñar (Solución 5):** frente al **bosque aleatorio**, la regresión
> logística ganó en **3 de 5** vueltas, con diferencias que cambian de signo (+0,036, +0,033, +0,032,
> −0,010, −0,004). Ahí **no se puede afirmar** que uno sea mejor: la diferencia está dentro del ruido.

### 4.4 · Cómo se lee una validación cruzada

| Lo que ves | Lo que significa |
|---|---|
| Media alta, desviación pequeña | Resultado **fiable** |
| Media alta, desviación grande | Resultado **inestable**: depende de qué filas toquen |
| Dos modelos con medias parecidas y desviaciones grandes | **No se puede afirmar** que uno sea mejor |
| Un modelo gana en **todas** las vueltas | La diferencia es **sólida** |

### 4.5 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Comparar solo las medias de la CV | La diferencia puede ser ruido | Mirar desviación y comparación emparejada |
| Elegir el umbral mirando el *test* | El *test* deja de valer | Elegirlo con CV sobre *train* |
| Usar `KFold` con clases raras | Algún trozo puede no tener positivos | `StratifiedKFold` |
| Presentar una única métrica | El tonto «parece» bueno (0,53) | Tabla con las cinco |
| Confundir la desviación de los *folds* con el error del modelo | No son lo mismo | La desviación mide **estabilidad**, no error |
| Un AUC de 0,99 y celebrarlo | **Sospechoso de fuga** | Revisar si alguna columna delata la respuesta |

---

## 5 · Ejemplos prácticos ejecutados

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| Matriz de confusión | Los cuatro tipos de resultado | **106 / 53 / 43 / 98** |
| Métricas a mano | De dónde sale cada número | 0,6800 / 0,6490 / 0,6950 / 0,6712 |
| Métricas con `sklearn` | Coinciden exactamente | `True` |
| `classification_report` | Todo junto, con `support` | 159 no cancelan · 141 cancelan |
| Umbral 0,3 → 0,7 | El compromiso precisión/recall | recall 0,872 → 0,426 |
| Curva ROC | El AUC no depende del umbral | **AUC 0,7525** (118 puntos) |
| Tonto vs modelo | Las cinco métricas juntas | 0,53/0/0/0/**0,5** frente a 0,68/0,649/0,695/**0,671**/**0,7525** |
| `KFold` vs `StratifiedKFold` | Estabilidad de los trozos | 0,4375–0,5208 frente a **0,4708 constante** |
| `cross_validate` | 5 métricas de una pasada | AUC 0,7581 ± 0,0250 en **0,16 s** |
| Comparación emparejada | ¿Real o ruido? | RL gana **5 de 5** a KNN; **3 de 5** al bosque |
| Umbral óptimo de F1 | Se puede mejorar | 0,34 → F1 **0,7093** (frente a 0,6712) |

---

## 6 · Ejercicios

**Ejercicio 1 (básico).** Con la matriz de confusión del modelo: ¿cuántas reservas que **no** se
cancelaban se han marcado como cancelación? ¿Qué porcentaje de las que no cancelan son?

**Ejercicio 2 (básico).** ¿Qué métrica empeora más si se sube el umbral a 0,8? ¿Por qué?

**Ejercicio 3 (medio).** Calcula la precisión y el *recall* del modelo tonto. ¿Por qué la precisión da
un aviso (`UndefinedMetricWarning`) si no se pone `zero_division=0`?

**Ejercicio 4 (medio).** Elige el umbral que maximice el **F1**. Compáralo con el 0,5 y explica la
diferencia. ¿Y por qué elegirlo así con el *test* es hacer trampa?

**Ejercicio 5 (avanzado).** Compara la regresión logística con el bosque aleatorio vuelta a vuelta.
¿Gana siempre la RL? ¿Qué conclusión sacas?

**Ejercicio 6 (avanzado).** Haz la validación cruzada con `KFold` (no estratificado) sobre una clase
rara (4,93 %) y compara los positivos por trozo con `StratifiedKFold`.

---

## 7 · Soluciones explicadas

### Solución 1

**Resultado real:**

```text
Falsos Positivos (dijo 'cancela' y no canceló): 53
de 159 reservas que no se cancelaron
-> el 33.3 % de las que no cancelan reciben una falsa alarma
```

**Explicación:** de las **159** reservas que no se cancelaron, **53 (33,3 %)** recibieron una falsa
alarma. Cada falsa alarma es **una llamada al cliente que no hacía falta**: el coste real del modelo.

### Solución 2

**Resultado real:**

```text
umbral 0.5: dice 'cancela' 151 veces · precisión 0.649 · recall 0.695 · F1 0.671
umbral 0.8: dice 'cancela'  48 veces · precisión 0.708 · recall 0.241 · F1 0.360
```

**Explicación: empeora el *recall* de forma dramática** (0,695 → **0,241**). Subir el umbral exige
mucha más seguridad para decir «cancela», así que el modelo se calla: pasa de avisar 151 veces a solo
**48**, y **se le escapan 3 de cada 4 cancelaciones**. La precisión sube un poco (0,649 → 0,708), pero
el F1 se hunde (0,671 → **0,360**). **Para este problema sería una mala decisión.**

### Solución 3

**Resultado real:**

```text
veces que dice 'cancela': 0
AVISO: Precision is ill-defined and being set to 0.0 due to no predicted samples
precisión: 0.0 · recall: 0.0
```

**Explicación:** el tonto **nunca** dice «cancela», así que $VP + FP = 0$ y la precisión es
$\frac{0}{0}$, **indefinida**. `sklearn` avisa (`UndefinedMetricWarning`) y devuelve 0. Con
`zero_division=0` se le dice explícitamente «si divides por cero, devuelve 0» y el aviso desaparece.

### Solución 4

**Resultado real:**

```text
mejor umbral en TEST: 0.34 con F1 = 0.7093
con umbral 0,50     : F1 = 0.6712
mejora: +0.0381
```

**Explicación:** bajando el umbral a **0,34** el F1 sube de 0,6712 a **0,7093** (+0,0381). Tiene
sentido: con la clase positiva algo menos frecuente y el *recall* importando más, conviene ser menos
exigente.

> **Y la parte importante:** **elegir el umbral mirando el *test* es hacer trampa.** Ese 0,7093 está
> calculado sobre el mismo *test* con el que se elige, así que es **optimista**. Lo correcto es
> elegir el umbral con **validación cruzada sobre *train*** y aplicarlo al *test* **una sola vez**.

### Solución 5

**Resultado real:**

| vuelta | regresión logística | bosque aleatorio | diferencia |
|---|---|---|---|
| 1 | 0,7462 | 0,7558 | **−0,0096** |
| 2 | 0,7556 | 0,7597 | **−0,0041** |
| 3 | 0,8056 | 0,7698 | +0,0358 |
| 4 | 0,7509 | 0,7144 | +0,0365 |
| 5 | 0,7324 | 0,7004 | +0,0321 |

```text
media RL: 0.7581 · media RF: 0.740
gana la RL en 3 de 5 vueltas
```

**Explicación: no, no gana siempre.** Gana **3 de 5** vueltas y pierde en las dos primeras. La
diferencia de medias (0,7581 frente a 0,740) **parece** a favor de la regresión logística, pero al
mirar vuelta a vuelta **cambia de signo**.

> **Conclusión honesta:** con estos datos **no se puede afirmar** que la regresión logística sea
> mejor que el bosque aleatorio. La conclusión correcta es: *«son comparables, con una ligera ventaja
> de la regresión logística y mucha menos complejidad»*. Y eso ya es un resultado útil: **si dos
> modelos empatan, se elige el más simple.**

### Solución 6

**Resultado real:**

```text
KFold            positivos por trozo: [15, 12, 20, 15, 12] · AUC 0.994 +- 0.003
StratifiedKFold  positivos por trozo: [15, 15, 15, 15, 14] · AUC 0.993 +- 0.005
```

**Explicación:** con `KFold` los positivos por trozo bailan entre **12 y 20** (casi el doble);
`StratifiedKFold` los mantiene en **15** (14 en una vuelta). Por tanto **`StratifiedKFold` es más
estable**, que es lo esperado.

> **⚠️ Pero hay algo mucho más importante en este resultado, y es una lección de honestidad:** el AUC
> es **0,994**, altísimo. ¿Un modelo buenísimo? **No.** La etiqueta se construyó **a partir de**
> `antelacion_dias` (`cancelada == 1 & antelacion_dias >= 200`), y `antelacion_dias` **es una de las
> columnas del modelo**. El modelo **no predice: recupera** la regla que usamos para fabricar la
> etiqueta.
>
> **Un AUC de 0,99 casi siempre significa que algo está mal, no que el modelo sea genial.** Es el
> puente perfecto al **Tema 08 · Fuga de datos**.

---

## 8 · Resumen de los conceptos fundamentales

1. **Todo sale de la matriz de confusión**: VN, FP, FN, VP. Aquí: **106 / 53 / 43 / 98**.
2. **Acierto** $=\frac{VP+VN}{total}$: **0,6800**. Engaña con clases desbalanceadas.
3. **Precisión** $=\frac{VP}{VP+FP}$: **0,6490**. Mide las falsas alarmas.
4. **Recall** $=\frac{VP}{VP+FN}$: **0,6950**. De las 141 cancelaciones reales **detecta 98** y se le
   escapan 43.
5. **F1** $=2\frac{P\cdot R}{P+R}$: **0,6712**. Media armónica: castiga los extremos.
6. **El umbral no es sagrado:** de 0,3 a 0,7 el *recall* cae de **0,872 a 0,426**. Se elige según el
   **coste del error**.
7. **El AUC no depende del umbral**: **0,7525** frente al **0,5000** del tonto. Y **un AUC de 0,99
   es sospechoso de fuga**, no una buena noticia.
8. **`StratifiedKFold`** mantiene la proporción en cada trozo (0,4708 constante frente a 0,4375–0,5208
   de `KFold`).
9. **Siempre media ± desviación**, y mejor aún **comparación emparejada**: RL gana **5 de 5** a KNN
   (conclusión sólida) pero solo **3 de 5** al bosque (conclusión: son comparables).
10. **No elegir el umbral ni el modelo mirando el *test***: se elige con validación cruzada sobre
    *train*, y el *test* se abre **una vez**.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 07 de 09*
