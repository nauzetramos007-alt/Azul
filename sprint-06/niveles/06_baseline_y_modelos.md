# Tema 06 · *Baseline* y modelos
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable:** `cuaderno_3niveles.ipynb`, apartado «Tema 06» (celdas 132 a 149).
> Todos los números salen de ahí, sobre `reservas_sucio.csv` ya limpio.

---

## 1 · Explicación teórica

**Qué es.** Antes de decir «mi modelo acierta mucho», hay que saber **cuánto acierta alguien que no
hace nada**. Ese es el ***baseline*** o **modelo tonto**.

**Para qué sirve.** Un número suelto no significa nada. «Acierta el 53 %» puede ser un éxito o una
vergüenza, según lo que acierte el modelo más tonto posible. El *baseline* es **el suelo**: si no lo
superas, tu modelo no aporta nada.

**Cómo funciona.** `DummyClassifier` **no mira las variables**: solo mira qué clase es más frecuente
(o sortea).

| Estrategia | Qué hace | Acierto real en test |
|---|---|---|
| `"most_frequent"` | Responde siempre la clase más frecuente | **0,5300** |
| `"prior"` | Igual, pero da probabilidades según la proporción | **0,5300** |
| `"stratified"` | Sortea respetando las proporciones | 0,5433 |
| `"uniform"` | Sortea 50/50 | 0,5133 |

**Cómo se interpreta:** `most_frequent` responde **siempre «no cancela»**, porque es la clase más
frecuente (**52,92 %** de *train*). Su acierto en test es **0,53**, prácticamente la proporción de
esa clase. **Acierta el 53 % sin haber mirado ni una sola columna.** Ese es el suelo.

---

## 2 · 🟢 NIVEL BÁSICO

### 2.1 · El primer modelo de verdad

```python
modelo_lr = construir_modelo()      # Pipeline: imputar + escalar + codificar + LogisticRegression
modelo_lr.fit(X_train, y_train)
```

**Resultado real:**

```text
acierto en test: 0.68
AUC en test    : 0.7525
probabilidades de las 5 primeras: [0.404 0.752 0.388 0.139 0.085]
```

**Cómo se interpreta:** el modelo **no busca acertar más**, busca **separar**. Su acierto (0,68) es
mejor que el del tonto (0,53), pero **no mucho**; lo que de verdad marca la diferencia es el
**AUC (0,75)** y el **F1 (0,67)**. Un modelo puede acertar poco y ser muy útil **si ordena bien el
riesgo**.

### 2.2 · Tonto frente a modelo: la comparación obligatoria

```python
tonto = Pipeline([("prep", preparador), ("clf", DummyClassifier(strategy="prior"))])
```

**Resultado real:**

| Modelo | Acierto | AUC | F1 |
|---|---|---|---|
| **modelo tonto** (`prior`) | 0,5300 | **0,5000** | **0,0000** |
| **regresión logística** | 0,6800 | **0,7525** | **0,6712** |

**Cómo se interpreta — esta es la tabla más importante del tema:** fíjate en la fila del tonto:
- **Acierto 0,53**: «parece» que acierta la mitad. 😊
- **AUC 0,5000**: **azar puro**. No distingue nada. 😑
- **F1 0,0000**: **nunca** acierta una cancelación, porque nunca dice que sí. 😞

**El acierto disimula que el modelo es inútil.** Sin el AUC y el F1 al lado, un 0,53 podría parecer
«medio bueno».

### 2.3 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| No poner *baseline* | No se sabe si el modelo aporta | `DummyClassifier` siempre al lado |
| Mirar solo el acierto | Un modelo inútil «parece» aceptable (0,53) | Mirar AUC y F1 |
| Creer que el tonto da 0,5 de AUC por casualidad | Da 0,5 **siempre**: es su definición | Es el suelo del azar, no un fallo |
| Comparar con modelos ya entrenados con otros datos | La comparación no es justa | Misma partición, mismo preprocesado |

---

## 3 · 🟡 NIVEL MEDIO

### 3.1 · Por qué el «acierto» engaña: el experimento con una clase rara

Construimos una etiqueta rara pero **real** y con sentido de negocio: **«cancelación de una reserva
hecha con mucha antelación»** (200 días o más).

```python
y_raro = ((limpia["cancelada"] == 1) & (limpia["antelacion_dias"] >= 200)).astype(int)
```

**Resultado real:**

```text
positivos: 74 de 1500 -> proporción 0.0493 (el 95.1 % son ceros)

modelo tonto -> ACIERTO: 0.95   · F1 sobre la clase rara: 0.0
modelo real  -> ACIERTO: 0.9767 · F1 sobre la clase rara: 0.72

positivos en el test: 15 de 300
```

**Cómo se interpreta — el ejemplo más claro de todo el sprint:**

| Modelo | Acierto | F1 de la clase rara | ¿Sirve? |
|---|---|---|---|
| **Tonto** (siempre «no») | **0,95** | **0,00** | **No**: no detecta ni un caso |
| Regresión logística | 0,9767 | **0,72** | Sí |

El modelo tonto acierta el **95 %** de las veces… y **no detecta ni una sola** de las cancelaciones
de alto riesgo. **Un acierto alto puede significar simplemente que la clase rara es poco
frecuente.**

> **La regla:** con clases desbalanceadas se miran **F1, *recall* y AUC**; el acierto (*accuracy*)
> solo engaña.

> **⚠️ Nota de honestidad (que enlaza con el Tema 08):** esta etiqueta se ha construido **a partir de**
> `antelacion_dias` (`cancelada == 1 & antelacion_dias >= 200`), y `antelacion_dias` **es una columna
> del modelo**. Por eso el modelo real acierta tanto (0,9767): **no está prediciendo, está
> recuperando la regla con la que fabricamos la etiqueta**. Eso es **fuga de datos por construcción**.
> Aquí el ejemplo sirve para lo que sirve —demostrar que un acierto del 95 % con F1 = 0 es un modelo
> inútil—, pero **no** debe presentarse como «un modelo excelente». Lo veremos en detalle en el
> Tema 08.

### 3.2 · `class_weight="balanced"`: compensar el desequilibrio

```python
LogisticRegression(max_iter=1000, class_weight="balanced")
```

**Resultado real:**

| Modelo | Acierto | AUC | F1 | Veces que dice «cancela» |
|---|---|---|---|---|
| Normal | 0,6800 | 0,7525 | 0,6712 | 151 |
| `class_weight="balanced"` | 0,6800 | 0,7522 | **0,6800** | **159** |

**Cómo se interpreta (con honestidad):** el efecto es **pequeño**, porque **en este fichero las
clases están casi equilibradas** (47 % / 53 %). `class_weight="balanced"` hace que la clase rara
pese más; aquí solo consigue que el modelo diga «cancela» **8 veces más** y suba el F1 de 0,671 a
**0,680**.

> **Dónde importa de verdad:** con clases muy desbalanceadas (5 % de positivos, como en el 3.1), es
> la diferencia entre un modelo que no detecta nada y uno que sí. **Pero no es magia:** si se aplica
> cuando no hace falta, no cambia casi nada.

### 3.3 · La tabla de decisión de métricas

| Métrica | Qué mide | Cuándo sirve |
|---|---|---|
| **Acierto** (*accuracy*) | % de aciertos totales | Solo si las clases están equilibradas |
| **F1** | Equilibrio entre *precisión* y *recall* de la clase que importa | Cuando hay que **decidir** sí/no |
| **AUC** | Si el modelo **ordena** bien el riesgo | Cuando hay que **priorizar** (a quién llamar primero) |

**Y la regla de oro: siempre hay que dar la cifra del modelo tonto al lado.** Un 0,68 sin contexto no
dice nada; un 0,68 **frente a 0,53** dice que el modelo aporta.

---

## 4 · 🔴 NIVEL AVANZADO

### 4.1 · Comparar varios modelos con la misma vara de medir

```python
def nuevo_pipeline(clasificador):
    """Mismo preprocesado para todos: así la comparación es justa."""
    return Pipeline([("prep", ColumnTransformer([...])), ("clf", clasificador)])
```

**Resultado real (validación cruzada de 5 *folds* sobre `X_train`, métrica AUC):**

| Modelo | AUC media | Desviación |
|---|---|---|
| **regresión logística** | **0,758** | 0,025 |
| árbol (profundidad 3) | 0,684 | 0,045 |
| KNN (5 vecinos) | 0,640 | 0,017 |
| árbol (sin límite) | 0,597 | 0,025 |
| tonto (`prior`) | 0,500 | 0,000 |

**Cómo se interpreta — tres conclusiones:**

1. **La regresión logística gana claramente** (0,758): con datos tabulares pequeños y señal débil,
   un modelo **simple y bien regularizado** suele ganar.
2. **El árbol sin límite es peor que el podado** (0,597 frente a 0,684): memoriza.
3. **El tonto marca el suelo exacto**: 0,500 con desviación 0,000.

> **Y un detalle de rigor:** todos usan **el mismo** `prep`, **la misma** partición y **la misma**
> métrica. Si uno usara un preprocesado distinto, la diferencia podría ser del preprocesado y no del
> modelo.

### 4.2 · El sobreajuste, medido

```python
arbol_grande = nuevo_pipeline(DecisionTreeClassifier(random_state=SEMILLA)).fit(X_train, y_train)
```

**Resultado real (acierto, no AUC):**

```text
árbol SIN límite      -> acierto en TRAIN: 1.0000 · en TEST: 0.6100
árbol con profundidad 3 -> acierto en TRAIN: 0.6783 · en TEST: 0.6867
```

**Cómo se interpreta:** el árbol sin límite acierta **todo** en *train* (1,0000) y solo **0,61** en
*test*: **sobreajuste** puro, el mismo fenómeno que el KNN de 1 vecino del Tema 05. El árbol podado
acierta **menos en *train*** (0,6783) pero **más en *test*** (0,6867): **generaliza mejor**.

> **La señal de alarma:** cuando *train* es **mucho** mejor que *test*, el modelo está memorizando.

### 4.3 · Qué ha aprendido la regresión logística

```python
nombres = modelo_lr.named_steps["prep"].get_feature_names_out()
coeficientes = modelo_lr.named_steps["clf"].coef_[0]
```

**Resultado real — las 6 que más suben el riesgo:**

| Variable | Coeficiente |
|---|---|
| `antelacion_dias` | **+0,854** |
| `deposito_sin_deposito` | +0,720 |
| `canal_web_intermediaria` | +0,493 |
| `pais_origen_IT` | +0,451 |
| `canal_agencia` | +0,255 |
| `pais_origen_FR` | +0,248 |

**Las 4 que más lo bajan:**

| Variable | Coeficiente |
|---|---|
| `deposito_total` | **−0,887** |
| `canal_directo` | −0,804 |
| `tarifa_no_reembolsable` | −0,460 |
| `tipo_habitacion_suite` | −0,422 |

**Cómo se interpreta:** como las columnas están **escaladas**, los coeficientes son **comparables
entre sí**: `+1` significa «una desviación típica más de esta variable sube el *log-odds* en 1».

- **Reservar con mucha antelación sube el riesgo** (+0,854). Tiene sentido: falta mucho tiempo y
  cambian los planes.
- **No dejar depósito sube el riesgo** (+0,720) y **dejarlo entero lo baja** (−0,887). Es la señal
  más fuerte del fichero, y también la más lógica: quien paga por adelantado no cancela.
- **Reservar en directo reduce el riesgo** (−0,804) frente a hacerlo por intermediario (+0,493).
- **La suite cancela menos** (−0,422), coherente con lo que se vio en el Tema 01.

> **⚠️ Aviso de IA responsable:** `pais_origen_IT` (+0,451) y `pais_origen_FR` (+0,248) aparecen como
> factores de riesgo. Eso es exactamente el motivo por el que en el reto se **evaluó quitar
> `pais_origen`**: no aportaba precisión (0,759 sin él frente a 0,758 con él) y sí aportaba riesgo de
> tratar peor a alguien por su nacionalidad.

### 4.4 · Buscar el mejor hiperparámetro con `GridSearchCV`

```python
GridSearchCV(nuevo_pipeline(LogisticRegression(max_iter=1000)),
             param_grid={"clf__C": [0.01, 0.1, 1.0, 10.0]},
             cv=cv, scoring="roc_auc", return_train_score=True)
```

**Resultado real:**

| `C` | AUC en train | AUC en validación | Desviación |
|---|---|---|---|
| 0,01 | 0,7708 | 0,7522 | 0,0387 |
| **0,1** | 0,7824 | **0,7595** | 0,0286 |
| 1,0 | 0,7834 | 0,7581 | 0,0250 |
| 10,0 | 0,7834 | 0,7575 | 0,0246 |

**Resultado real:** `mejor C: {'clf__C': 0.1}` · `mejor AUC de validación cruzada: 0,7595`

**Cómo se interpreta:**

- **`C` es la inversa de la regularización:** `C` pequeño = modelo **más simple** (más
  regularizado); `C` grande = más libre.
- El **mejor es `C = 0,1`** (0,7595). Con `C = 1` baja a 0,7581 y con `C = 10`, a 0,7575.
- **La mejora es pequeña** (de 0,7581 a 0,7595, un **0,0014**), muy dentro de la desviación (0,0286).
  Es decir: **el hiperparámetro apenas importa** en este problema. La señal es débil y ya está
  aprovechada.
- **Y el detalle de sesgo-varianza:** el AUC de *train* sube con `C` (0,7708 → 0,7834) mientras el de
  validación baja. Ese es el patrón clásico: **más libertad = menos sesgo, más varianza**.

> **Lección importante:** `GridSearchCV` no siempre da una mejora grande. A veces confirma que
> **el modelo ya estaba bien** y que afinar no aporta. Eso también es un resultado.

### 4.5 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Comparar modelos con preprocesados distintos | La diferencia puede ser del preprocesado | Un `nuevo_pipeline()` común |
| Comparar con una sola partición | La diferencia puede ser ruido (Tema 05) | Validación cruzada |
| Árbol sin límite de profundidad | Memoriza (train 1,0000, test 0,61) | `max_depth` |
| Interpretar coeficientes sin escalar | No son comparables entre sí | `StandardScaler` antes |
| Buscar hiperparámetros con el *test* | El *test* deja de valer | `GridSearchCV` sobre *train* |
| Celebrar una mejora de 0,001 sin mirar la desviación | Es ruido | Comparar con la desviación |

---

## 5 · Ejemplos prácticos ejecutados

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| 4 estrategias del tonto | El suelo sin aprender | 0,5300 / 0,5300 / 0,5433 / 0,5133 |
| `DummyClassifier(prior)` | Acierto alto, modelo inútil | acc 0,5300 · **AUC 0,5000** · **F1 0,0000** |
| Regresión logística | El primer modelo real | acc 0,6800 · AUC **0,7525** · F1 **0,6712** |
| Clase rara (4,93 %) | **El acierto engaña** | tonto: acc **0,95** y **F1 0,0** |
| `class_weight="balanced"` | Compensar el desequilibrio | F1 0,6712 → **0,6800** (poco, porque está equilibrado) |
| 5 modelos comparados | Ranking honesto | RL **0,758** > árbol d3 0,684 > KNN 0,640 > árbol libre 0,597 > tonto 0,500 |
| Árbol sin límite | Sobreajuste | train **1,0000** · test 0,6100 |
| Coeficientes | Interpretabilidad | antelación **+0,854** · depósito total **−0,887** |
| `GridSearchCV` (`C`) | Ajuste de hiperparámetros | mejor `C=0,1` → 0,7595 (**+0,0014**: casi nada) |
| KNN con más vecinos | Del sobreajuste al punto dulce | 1 → **0,579** ; 75 → **0,715** |
| Bosque aleatorio | Los conjuntos ayudan | **0,740** (pero no supera a la RL: 0,758) |
| Profundidad del árbol | Curva sesgo-varianza | mejor `max_depth=4` (0,6894) |

---

## 6 · Ejercicios

**Ejercicio 1 (básico).** ¿Cuál es el acierto del `DummyClassifier(strategy="most_frequent")` en
*test*? ¿Coincide con la proporción de la clase mayoritaria en *train*? Explícalo.

**Ejercicio 2 (básico).** ¿Qué AUC y qué F1 da el modelo tonto? ¿Por qué el AUC es exactamente 0,5?

**Ejercicio 3 (medio).** Compara la regresión logística con `class_weight="balanced"` y sin él: ¿qué
pasa con el acierto, el F1 y el número de veces que predice «cancela»?

**Ejercicio 4 (medio).** Cambia `KNeighborsClassifier()` por `n_neighbors=25` y compara el AUC.
¿Mejora o empeora? ¿Por qué?

**Ejercicio 5 (avanzado).** Añade a la comparación un `DecisionTreeClassifier(max_depth=5)` y un
`RandomForestClassifier`. ¿Superan a la regresión logística?

**Ejercicio 6 (avanzado).** Usa `GridSearchCV` para buscar la mejor profundidad del árbol
(`max_depth` de 2 a 8). ¿Cuál gana y cuánto mejora respecto a la profundidad 3?

---

## 7 · Soluciones explicadas

### Solución 1

**Resultado real:**

```text
proporción de la clase mayoritaria en TRAIN: 0.5292
acierto del tonto en TEST:                0.53
predicciones distintas que hace: [0]
```

**Explicación:** coinciden (**0,5292** en *train* y **0,53** en *test*) porque el tonto **siempre**
responde «no cancela», y eso acierta exactamente en las reservas que no se cancelan. La pequeña
diferencia se debe a que *train* y *test* tienen proporciones ligeramente distintas. `[0]` confirma
que **solo** hace una predicción para todas las filas.

### Solución 2

**Resultado real:**

```text
AUC: 0.5
F1 : 0.0
probabilidades distintas que da: [0.4708]
```

**Explicación:** el AUC es **0,5 porque da la misma probabilidad a todas las reservas**
(0,4708). Sin variedad en las probabilidades no hay orden, y sin orden no hay AUC: **0,5 es el valor
del azar por definición**. El F1 es **0** porque nunca predice «cancela», así que no acierta ninguna
de verdad.

### Solución 3

**Resultado real:**

| modelo | acierto | AUC | F1 | veces que dice «cancela» |
|---|---|---|---|---|
| sin balancear | 0,68 | 0,752 | 0,671 | 151 |
| balanced | 0,68 | 0,752 | **0,680** | **159** |

**Explicación:** el acierto **no cambia**, el AUC **tampoco**, el F1 sube **muy poco** (0,009) y
predice «cancela» **8 veces más**. El motivo: este fichero ya está casi equilibrado (47/53), así que
no hay desequilibrio que compensar. **`class_weight` es una herramienta para cuando hace falta, no
una mejora automática.**

### Solución 4

**Resultado real:**

| vecinos | AUC media | Desviación |
|---|---|---|
| 1 | 0,579 | 0,016 |
| 5 | 0,640 | 0,017 |
| 25 | **0,704** | 0,022 |
| 75 | **0,715** | 0,024 |

**Explicación: mejora claramente** al aumentar el número de vecinos (de 0,579 a 0,715). Con **1
vecino** el modelo memoriza (Tema 05); con muchos, la predicción es un **promedio** de vecinos y se
vuelve más estable. Es el mismo patrón que el árbol podado: **menos detalle = mejor
generalización**. Aun así, KNN (0,715) sigue por debajo de la regresión logística (0,758).

### Solución 5

**Resultado real:**

```text
árbol (profundidad 5)    AUC 0.683 +- 0.030
bosque aleatorio         AUC 0.740 +- 0.027

(referencia) regresión logística: 0,758 +- 0,025
```

**Explicación:** **ninguno supera a la regresión logística.** El bosque aleatorio sube mucho respecto
al árbol suelto (0,683 → 0,740) porque combina 200 árboles y reduce la varianza, pero **sigue por
debajo** (0,740 frente a 0,758).

> **Una conclusión valiosa y contraintuitiva:** «modelo más complejo» **no** significa «mejor
> modelo». Con 1200 filas y una señal débil repartida, un modelo **simple y bien regularizado** gana.

### Solución 6

**Resultado real:**

| `max_depth` | AUC train | AUC validación | Desviación |
|---|---|---|---|
| 2 | 0,6965 | 0,6619 | 0,0339 |
| 3 | 0,7332 | 0,6836 | 0,0446 |
| **4** | 0,7696 | **0,6894** | 0,0381 |
| 5 | 0,8082 | 0,6828 | 0,0303 |
| 6 | 0,8517 | 0,6672 | 0,0268 |
| 7 | 0,8971 | 0,6448 | 0,0271 |
| 8 | 0,9352 | 0,6477 | 0,0332 |

**Resultado real:** `mejor profundidad: 4 · AUC mejorado: 0,6894`

**Explicación:** la tabla es **el dibujo del sesgo-varianza**:

- De 2 a 4, el AUC de validación **sube** (0,6619 → 0,6894): el modelo gana detalle útil.
- De 4 en adelante, el AUC de **train sigue subiendo** (0,7696 → 0,9352) pero el de **validación
  baja** (0,6894 → 0,6477): el árbol empieza a **memorizar**.
- El punto dulce es **`max_depth=4`**, y mejora respecto a la profundidad 3 en apenas **0,006**.

---

## 8 · Resumen de los conceptos fundamentales

1. **Siempre hay que comparar con un modelo tonto.** Sin suelo, un número no dice nada.
2. **`DummyClassifier(strategy="most_frequent")`** acierta exactamente la proporción de la clase
   mayoritaria (**0,53**) **sin mirar ninguna columna**.
3. **El acierto engaña doblemente:** el tonto tiene acierto 0,53 pero **AUC 0,500** (azar) y **F1
   0,000**; y con una clase rara del 4,93 % un modelo inútil acierta el **95 %** con **F1 0**.
4. **Con clases desbalanceadas:** F1, *recall* y AUC; nunca solo el acierto.
5. **`class_weight="balanced"`** solo cambia algo cuando hay desequilibrio real. Aquí: F1 de 0,6712
   a 0,6800.
6. **Comparar modelos con la misma vara:** mismo preprocesado, misma partición, misma métrica,
   validación cruzada. Resultado: RL **0,758** > árbol d3 0,684 > KNN 0,640 > árbol libre 0,597 >
   tonto 0,500.
7. **Los árboles sin límite memorizan** (train 1,0000 frente a test 0,6100). Limitar `max_depth`
   regulariza.
8. **Los coeficientes son interpretables** si se escaló antes: antelación **+0,854** (sube el
   riesgo), depósito total **−0,887** (lo baja), reservar en directo **−0,804**.
9. **`GridSearchCV` no siempre mejora mucho:** el mejor `C` dio 0,7595 frente a 0,7581 → **+0,0014**,
   dentro de la desviación. También es un resultado.
10. **Más complejo no es mejor:** el bosque aleatorio (0,740) **no** supera a la regresión logística
    (0,758) en este problema.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 06 de 09*
