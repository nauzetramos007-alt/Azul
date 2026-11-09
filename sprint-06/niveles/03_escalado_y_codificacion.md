# Tema 03 · Escalado y codificación de variables
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable de este tema:** `cuaderno_3niveles.ipynb`, apartado «Tema 03»
> (celdas 63 a 86). Todos los números salen de ahí, ejecutados sobre `reservas_sucio.csv` ya
> limpio con `limpiar_reservas` (1500 filas).

---

## 1 · Explicación teórica

**Qué es.** **Escalar** es poner las columnas numéricas en una escala parecida. **Codificar** es
convertir el texto en números. Las dos cosas juntas son la **traducción** de la tabla al idioma que
entienden los modelos.

**Para qué sirve.** Dos problemas muy concretos:

1. **Escalas incomparables.** En este fichero, `antelacion_dias` llega a **400** y
   `cliente_repetidor` solo vale **0 o 1**. Si el modelo mide distancias (KNN, PCA, SVM, k-means),
   la antelación **aplasta** a todo lo demás… no porque sea más importante, sino porque **sus
   números son más grandes**.
2. **Texto.** Los modelos calculan con números. `"agencia"` no es un número, y no se puede sumar.

**Cómo funciona.** Tres herramientas, tres fórmulas:

| Herramienta | Qué hace | Fórmula |
|---|---|---|
| `StandardScaler` | Centra en 0 con desviación 1 | $z=\dfrac{x-\bar{x}}{s}$ |
| `MinMaxScaler` | Comprime todo a [0, 1] | $x'=\dfrac{x-\min}{\max-\min}$ |
| `OneHotEncoder` | Una columna 0/1 por categoría | — |

**La regla que no se puede saltar.** El escalado **aprende** algo de los datos (la media y la
desviación; el mínimo y el máximo). Por eso va **dentro** del `Pipeline` y se ajusta **solo con
*train***. Si se escala con todos los datos, el *test* se cuela → **fuga de datos** (Tema 08).

---

## 2 · 🟢 NIVEL BÁSICO — verlo en una tabla diminuta

### 2.1 · El problema, en tres filas

```python
mini = pd.DataFrame({
    "antelacion_dias":   [10, 20, 300],   # escala de cientos
    "cliente_repetidor": [0, 1, 0],       # escala de 0 a 1
})
print(mini)
print((mini.iloc[0] - mini.iloc[1]).to_dict())
```

**Resultado real:**

```text
 antelacion_dias  cliente_repetidor
              10                  0
              20                  1
             300                  0

fila0 - fila1 -> {'antelacion_dias': -10, 'cliente_repetidor': -1}
```

**Cómo se interpreta:** la diferencia de `cliente_repetidor` es **1**, y la de `antelacion_dias` es
**10**. El modelo «vería» diez veces más la antelación **solo porque sus números son más
grandes**, no porque sea más importante.

### 2.2 · `StandardScaler`: media 0, desviación 1

```python
escalado_z = StandardScaler().fit_transform(mini)
```

**Resultado real:**

```text
 antelacion_dias  cliente_repetidor
           -0.74              -0.71
           -0.67               1.41
            1.41              -0.71
```

**Cómo se interpreta:** los valores se leen como **«cuántas desviaciones por encima de la media»**.
`0` es la media, `1` es una desviación por encima, `−0.74` está por debajo. **Ahora las dos
columnas hablan el mismo idioma**: la antelación y el «cliente repetidor» son comparables.

> **Ojo al dato:** `1.41` en `cliente_repetidor` es la raíz de 2. Con solo 3 valores (0, 1, 0), la
> media es 0,33 y la desviación 0,47; el 1 queda a 1,41 desviaciones. Con pocos datos, el escalado
> da números grandes: **se nota el tamaño de la muestra**.

### 2.3 · `MinMaxScaler`: todo entre 0 y 1

```python
escalado_minmax = MinMaxScaler().fit_transform(mini)
```

**Resultado real:**

```text
 antelacion_dias  cliente_repetidor
            0.00                0.0
            0.03                1.0
            1.00                0.0
```

**Cómo se interpreta:** el mínimo pasa a **0** y el máximo a **1**. El 20 queda en `0,03` porque
está muy cerca del mínimo (10) comparado con el máximo (300): (20−10)/(300−10) = 0,034.

> **La trampa del `MinMaxScaler`:** un solo valor extremo comprime todo lo demás contra el 0. Es
> exactamente lo que pasaría con los cuatro precios de `9999` si no se hubieran limpiado antes.

### 2.4 · `OneHotEncoder`: texto → columnas de 0 y 1

```python
mini_texto = pd.DataFrame({"canal": ["agencia", "directo", "agencia", "empresa"]})
codificador = OneHotEncoder(sparse_output=False)
codificado = codificador.fit_transform(mini_texto)
```

**Resultado real:**

```text
columnas generadas: ['canal_agencia', 'canal_directo', 'canal_empresa']

 canal_agencia  canal_directo  canal_empresa
           1.0            0.0            0.0
           0.0            1.0            0.0
           1.0            0.0            0.0
           0.0            0.0            1.0
```

**Cómo se interpreta:** cada categoría se convierte en **su propia columna** de 0 y 1. En cada fila
**exactamente una** columna vale 1 (de ahí el nombre: *one hot* = «uno encendido»).

**¿Y por qué no codificar como 1, 2, 3?** Porque el modelo creería que hay un orden y una distancia:

| Codificación | Lo que el modelo cree | ¿Es verdad? |
|---|---|---|
| `agencia=1, directo=2, empresa=3` | `empresa` está «dos veces más lejos» de `agencia` que `directo` | **Falso**: no hay ninguna distancia entre canales |
| One-hot (3 columnas) | Son tres cosas **distintas** e **independientes** | **Verdad** |

> **Una excepción legítima:** si la categoría **tiene orden real** (por ejemplo
> `solo_alojamiento < desayuno < media_pension < todo_incluido`), entonces sí se puede usar
> `OrdinalEncoder`. Pero eso hay que **justificarlo con el conocimiento del negocio**, no darlo por
> supuesto.

### 2.5 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Escalar sin mirar las escalas | El modelo da peso a la columna con números más grandes | `describe()` antes de escalar |
| Codificar categorías con 1, 2, 3 | Se inventa un orden falso | `OneHotEncoder` |
| Escalar antes de imputar | `StandardScaler` no admite nulos | `SimpleImputer` primero |
| Creer que escalar siempre mejora | No es magia (ver 4.1) | Medirlo con validación cruzada |

---

## 3 · 🟡 NIVEL MEDIO — aplicarlo a los datos reales

### 3.1 · Las 15 columnas que se preparan

```python
columnas_num = ["antelacion_dias", "noches", "adultos", "ninos", "precio_noche",
                "peticiones_especiales", "cliente_repetidor", "cancelaciones_previas", "mes_llegada"]
columnas_cat = ["tipo_habitacion", "regimen", "canal", "pais_origen", "tarifa", "deposito"]

X = limpia[columnas_num + columnas_cat]
y = limpia["cancelada"]
```

**Resultado real:** `X: (1500, 15) | y: (1500,)` · 9 numéricas · 6 categóricas

### 3.2 · Las escalas reales (el «antes»)

```python
print(limpia[["antelacion_dias", "noches", "precio_noche", "cliente_repetidor"]]
      .describe().loc[["min", "50%", "max"]].round(1))
```

**Resultado real:**

| | antelacion_dias | noches | precio_noche | cliente_repetidor |
|---|---|---|---|---|
| min | 1.0 | 1.0 | **52.7** | 0.0 |
| 50 % (mediana) | 76.0 | 5.0 | 93.2 | 0.0 |
| max | **400.0** | 15.0 | **232.9** | **1.0** |

**Cómo se interpreta:** el recorrido de `antelacion_dias` es de **1 a 400** y el de
`cliente_repetidor` de **0 a 1**. Son dos mundos distintos: sin escalar, cualquier modelo que mida
distancias solo «verá» la antelación.

> **Detalle que confirma la limpieza anterior:** el máximo de `precio_noche` es **232,9 €**, no
> `9999`. Los cuatro valores de 9999 se convirtieron en nulos en el Tema 02 y por eso ya no
> ensucian el máximo.

### 3.3 · Escalar de verdad: imputar primero, escalar después

```python
numericas_imputadas = SimpleImputer(strategy="median").fit_transform(limpia[columnas_num])
numericas_escaladas = StandardScaler().fit_transform(numericas_imputadas)
```

**Resultado real (media, desviación, mínimo y máximo de cada columna):**

| | antelacion_dias | noches | adultos | ninos | precio_noche |
|---|---|---|---|---|---|
| **mean** | 0.00 | −0.00 | 0.00 | 0.00 | −0.00 |
| **std** | **1.00** | **1.00** | **1.00** | **1.00** | **1.00** |
| min | −1.41 | −2.14 | −1.51 | −0.56 | −1.51 |
| max | 5.00 | 4.53 | 2.15 | 3.09 | 3.98 |

**Cómo se interpreta:** **todas** las columnas quedan con media ≈ 0 y desviación ≈ 1. Ahora sí son
comparables, y el modelo no puede confundir «número grande» con «más importante».

> **El orden es obligatorio:** `SimpleImputer` **antes** de `StandardScaler`. `StandardScaler` no
> admite nulos (los propagaría) y, sobre todo, la mediana debe calcularse sobre el valor real, no
> sobre un hueco.

### 3.4 · Codificar el texto

```python
codificador_cat = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
categoricas_codificadas = codificador_cat.fit_transform(limpia[columnas_cat])
```

**Resultado real:**

```text
columnas categóricas originales: 6
columnas generadas al codificar: 27

algunas de las columnas generadas:
    tipo_habitacion_estandar
    tipo_habitacion_familiar
    tipo_habitacion_suite
    tipo_habitacion_superior
    regimen_desayuno
    regimen_media_pension
    regimen_solo_alojamiento
    regimen_todo_incluido
```

**Cómo se interpreta:** **6 columnas de texto se convierten en 27 columnas de 0/1**. En total, la
tabla preparada tiene **9 + 27 = 36 columnas**, cuando el fichero original tenía 18. Ese es el
**precio del one-hot**.

**El desglose exacto (ver Solución 4):**

| Columna | Categorías | Columnas generadas | Por qué |
|---|---|---|---|
| `tipo_habitacion` | 4 | 4 | Sin nulos |
| `canal` | 4 | 4 | Ya limpia en el Tema 02 |
| `regimen` | 4 | **5** | **+1 por los 59 nulos** |
| `pais_origen` | 8 | **9** | **+1 por los 112 nulos** |
| `tarifa` | 2 | 2 | Sin nulos |
| `deposito` | 3 | 3 | Sin nulos |
| **Total** | | **27** | |

> **Detalle importante:** el codificador crea **una categoría extra para los valores nulos**
> (`regimen_nan`, `pais_origen_nan`). Es decir, «no sabemos el régimen» se trata como **su propia
> categoría**, no se borra ni se rellena. Eso es útil: si las reservas sin régimen cancelan
> distinto, el modelo puede aprenderlo.

> **⚠️ Aclaración que aparece en el Tema 04:** esos **27** columnas salen de codificar **sin
> imputar antes**. Cuando el codificador va **detrás de un `SimpleImputer`** dentro del
> `ColumnTransformer`, el imputador rellena los nulos antes y el codificador ya no encuentra
> ninguno: entonces genera **25** columnas (9 + 25 = **34**, que es el número que aparece en el
> cuaderno del reto). **Imputar antes de codificar elimina la categoría «sin dato»**: es una
> decisión de diseño, no un detalle sin importancia.

### 3.5 · `handle_unknown="ignore"`: la red de seguridad

```python
futuro = limpia[columnas_cat].head(2).copy()
futuro.iloc[1, futuro.columns.get_loc("canal")] = "booking_nuevo"
codificado_futuro = codificador_cat.transform(futuro)
```

**Resultado real:**

```text
canales de prueba: ['agencia', 'booking_nuevo']

columnas de canal: ['canal_agencia', 'canal_directo', 'canal_empresa', 'canal_web_intermediaria']
filas codificadas (fila 0 = canal conocido, fila 1 = canal NUEVO):
 canal_agencia  canal_directo  canal_empresa  canal_web_intermediaria
           1.0            0.0            0.0                      0.0
           0.0            0.0            0.0                      0.0
```

**Cómo se interpreta:** el canal nuevo (`booking_nuevo`) sale **todo a 0**. El modelo lo trata como
«ninguno de los conocidos» en lugar de **romperse**.

| Opción | Qué pasa con un canal nuevo |
|---|---|
| `handle_unknown="error"` (por defecto) | **`ValueError`** y el cuaderno se para en producción ❌ |
| **`handle_unknown="ignore"`** | Fila a 0 y el modelo sigue funcionando ✅ |

Ese es el motivo de ponerlo siempre al pasar a producción.

### 3.6 · `StandardScaler` frente a `MinMaxScaler` con los precios reales

**Resultado real:**

| | original (€) | standard | minmax |
|---|---|---|---|
| count | 1413.00 | 1500.00 | 1500.00 |
| min | 52.70 | −1.51 | 0.00 |
| 25 % | 77.99 | −0.71 | 0.15 |
| 50 % | 93.25 | −0.27 | 0.23 |
| 75 % | 119.38 | **0.48** | **0.36** |
| max | 232.92 | 3.98 | 1.00 |

**Cómo se interpreta:**

- Con **`MinMaxScaler`**, el **75 %** de los precios queda por debajo de **0,362**, es decir, en la
  **primera tercera parte** del recorrido. El precio máximo (232,9 €) estira la escala y aplasta
  todo lo demás.
- Con **`StandardScaler`**, el 75 % queda en **0,48**, mucho más centrado, y el máximo en **3,98**
  (casi 4 desviaciones), sin comprimir al resto.

**Conclusión práctica:** con datos sesgados o con valores extremos, **`StandardScaler` conserva
mejor la forma del reparto**.

### 3.7 · Cuándo usar cada escalador

| Situación | Escalador | Por qué |
|---|---|---|
| Datos sin extremos marcados | **`StandardScaler`** | El estándar; media 0 y desviación 1 |
| Con *outliers* | **`StandardScaler`** | `MinMaxScaler` los deja aplastar todo |
| Datos muy sesgados (precios) | `StandardScaler` o transformar antes con $\log$ | La media no representa el centro |
| Necesitas rango [0, 1] (redes neuronales) | **`MinMaxScaler`** | Rango acotado |
| **Árboles, Random Forest, boosting** | **Ninguno** | No miden distancias |
| **KNN, PCA, SVM, regresión con regularización** | **Siempre** | Dependen de la magnitud |

---

## 4 · 🔴 NIVEL AVANZADO — medir, no suponer

### 4.1 · La prueba que contradice la intuición

Escalar «siempre mejora» es **falso**. Lo comprobamos con KNN, que mide distancias y por tanto es
el caso donde más debería notarse.

```python
sin_escalar = Pipeline([("imp", SimpleImputer(strategy="median")),
                        ("knn", KNeighborsClassifier())])
con_escalar = Pipeline([("imp", SimpleImputer(strategy="median")),
                        ("esc", StandardScaler()),
                        ("knn", KNeighborsClassifier())])
```

**Resultado real, usando SOLO las 9 columnas numéricas:**

| Modelo | AUC media ± desv. |
|---|---|
| Sin escalar | **0,614 ± 0,018** |
| Con escalado | **0,601 ± 0,037** |

**El escalado EMPEORÓ el resultado.** Y tiene explicación:

> `antelacion_dias` es **la variable más informativa** del fichero (su correlación con `cancelada`
> es 0,307, muy por encima de las demás; ver Tema 01). Sin escalar, esa columna **domina la
> distancia**, y eso es justo lo que conviene: el vecino más cercano se parece sobre todo en
> antelación. Al escalar, su ventaja se **diluye** entre ocho columnas que aportan poco más que
> ruido, y KNN empieza a considerar «vecinas» reservas que solo se parecen en `ninos`.

**Resultado real, usando TODAS las columnas (9 numéricas + 27 codificadas):**

| Modelo | AUC media ± desv. |
|---|---|
| Sin escalar | 0,609 ± 0,013 |
| **Con escalado** | **0,646 ± 0,055** |

**Ahora escalar SÍ mejora (+0,037).** Porque al añadir 27 columnas de texto, las distancias las
dominan las categóricas con más categorías y el efecto se invierte.

**La lección de nivel avanzado:** el escalado **no es una mejora garantizada, es una decisión que
se mide**. La regla útil es: *escala cuando el modelo mida distancias o regularice, y comprueba con
validación cruzada si de verdad mejora*.

### 4.2 · La dispersión del one-hot

```python
proporcion_unos = categoricas_codificadas.mean(axis=0)   # media DE CADA COLUMNA
```

> **Trampa de numpy:** `.mean()` **sin `axis`** devuelve la media de **toda la matriz** (un solo
> número), no la de cada columna. Aquí daría `0,2222` para las 27 columnas, que no significa nada.

**Resultado real:**

```text
columnas de entrada: 15
columnas tras imputar + escalar + codificar: 36 = 9 numéricas + 27 de texto

proporción de unos en las 8 columnas con más unos:
tarifa_flexible             0.599
deposito_sin_deposito       0.554
canal_web_intermediaria     0.529
tipo_habitacion_estandar    0.497
tarifa_no_reembolsable      0.401
regimen_desayuno            0.389
deposito_parcial            0.305
tipo_habitacion_superior    0.268

proporción de unos en las 5 columnas con menos unos:
pais_origen_FR    0.037
regimen_nan       0.039
pais_origen_NL    0.050
pais_origen_IT    0.051
canal_empresa     0.053

la matriz codificada es 77.8 % ceros -> esto es una matriz DISPERSA
columnas con menos del 5 % de unos: 2 de 27
```

**Cómo se interpreta:**

- La matriz es **77,8 % ceros**. Eso se llama **matriz dispersa** (*sparse*): muchísimos ceros y
  muy pocos unos.
- Se necesitan **27 columnas** para representar 6 variables, y la mitad de esas columnas solo
  acierta en menos de la cuarta parte de las filas.
- Las columnas más «vacías» son las de países pequeños: `pais_origen_FR` solo vale 1 en el
  **3,7 %** de las reservas.

**Consecuencias prácticas:**

| Problema | Solución |
|---|---|
| Mucha memoria para muy pocos unos | `OneHotEncoder(sparse_output=True)` (por defecto en producción) |
| Columnas casi constantes (casi todo 0) | Agrupar categorías raras en «otros» |
| Demasiadas columnas para pocas filas | Normalizar las categorías (Tema 02) **antes** de codificar |

> **El enlace con el Tema 02:** cada variante mal escrita de `canal` costaba **una columna nueva
> al modelo**. Pasar de 9 a 4 categorías no era solo estética: era **5 columnas menos** de ruido.

### 4.3 · Reducción de dimensionalidad con PCA

**Qué es:** PCA (*Principal Component Analysis*, análisis de componentes principales) crea
**columnas nuevas** que son combinaciones de las originales, ordenadas por cuánta **varianza**
(«cuánto varían los datos») explican.

**Para qué sirve:** para resumir muchas columnas en pocas sin perder demasiada información.

**Cómo funciona:** busca las direcciones del espacio donde los datos están **más dispersos**. La
primera componente es la dirección de máxima varianza; la segunda, la siguiente en perpendicular, y
así sucesivamente.

```python
preparado = numericas_escaladas          # PCA EXIGE columnas escaladas
pca = PCA().fit(preparado)
varianza = np.cumsum(pca.explained_variance_ratio_)
```

**Resultado real:**

| componente | varianza acumulada |
|---|---|
| 1 | 0.176 |
| 2 | 0.302 |
| 3 | 0.420 |
| 4 | 0.533 |
| 5 | 0.645 |
| 6 | 0.752 |
| 7 | 0.855 |
| 8 | **0.952** |
| 9 | 1.000 |

```text
Para acumular el 90 % de la varianza hacen falta 8 componentes de 9.
```

**Cómo se interpreta — y la conclusión crítica:** para conservar el 90 % de la información hacen
falta **8 de 9 componentes**. Es decir, **PCA apenas ahorra una columna** y a cambio **pierde toda
la interpretabilidad** (la componente 1 no es «antelación», es una mezcla de las nueve).

**Veredicto para este fichero: PCA NO merece la pena.** Con 15 columnas y 1500 filas no hay
problema de dimensionalidad. PCA se usa cuando hay **centenares** de columnas o mucha redundancia.

> **Y una advertencia todavía más importante:** PCA busca **varianza**, no **utilidad predictiva**.
> Puede tirar justo la columna con la señal débil pero real (aquí, `antelacion_dias` aporta solo el
> 17,6 % de la varianza total, pero es la variable más predictiva del fichero).

### 4.4 · Por qué PCA **obliga** a escalar antes

PCA maximiza la varianza de las proyecciones. Si una columna va de 0 a 400 y otra de 0 a 1, la
primera aporta casi toda la varianza **solo por sus unidades**. Sin escalar, la componente 1 sería
prácticamente «`antelacion_dias`» y PCA no habría resumido nada: habría **escondido** el resto.

**Regla:** `PCA` va **siempre** después de `StandardScaler`, y los dos **dentro** del `Pipeline`.

### 4.5 · Regresión logística: el escalado casi no cambia el AUC

```python
for nombre, pre in [("sin escalar", prepro_sin_escalar), ("con escalado", prepro_completo)]:
    modelo = Pipeline([("prep", pre), ("clf", LogisticRegression(max_iter=1000))])
    auc = cross_val_score(modelo, X, y, cv=cv, scoring="roc_auc")
```

**Resultado real (usando las 1500 filas de `limpia`):**

| Modelo | AUC media ± desv. |
|---|---|
| Sin escalar | 0,758 ± 0,032 |
| Con escalado | 0,758 ± 0,032 |
| **Diferencia** | **−0,000** |

**Cómo se interpreta:** la regresión logística **no mide distancias**, solo busca unos coeficientes.
Multiplicar una columna por 100 se compensa dividiendo su coeficiente por 100: **el orden de las
predicciones no cambia**, y por eso el AUC es idéntico.

**Entonces, ¿para qué escalarla?**

| Motivo | Detalle |
|---|---|
| **Convergencia** | Con columnas de escalas muy distintas, el optimizador tarda mucho más (o no converge dentro de `max_iter`) |
| **Regularización justa** | Con `C` (o Ridge/Lasso), la penalización trata igual a todos los coeficientes; sin escalar, penaliza más a las columnas con números pequeños, que necesitan coeficientes grandes |
| **Coherencia del `Pipeline`** | Si mañana se cambia a KNN, SVM o una red neuronal, la cadena ya está lista |

> **Nota sobre las cifras:** aquí el AUC sale **0,758 ± 0,032** porque la validación cruzada se
> hace sobre las **1500** filas de `limpia`. En el cuaderno del reto daba **0,758 ± 0,025** porque
> se hacía solo sobre las **1200** de `X_train`. El centro es el mismo; cambia la dispersión porque
> el conjunto es distinto.

### 4.6 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Escalar con todos los datos | **Fuga de datos** | Dentro del `Pipeline`, solo *train* |
| Suponer que escalar siempre mejora | Aquí con solo numéricas **empeoró** (0,614 → 0,601) | Medir con validación cruzada |
| `.mean()` sin `axis` | Devuelve un escalar, no la media por columna | `.mean(axis=0)` |
| `np.allclose` con `NaN` | Devuelve `False` aunque los números coincidan | `equal_nan=True` |
| Hacer PCA sin escalar | La componente 1 es solo la columna más grande | Escalar antes |
| Usar PCA «porque suena avanzado» | Aquí hacen falta 8 de 9 componentes | Comprobar la varianza acumulada |
| Codificar categorías raras una a una | Columnas con un 1 % de unos | Agrupar en «otros» |

---

## 5 · Ejemplos prácticos ejecutados

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| Restar dos filas de `mini` | La escala manda | antelación −10 frente a repetidor −1 |
| `StandardScaler` en `mini` | Media 0, desviación 1 | `−0.74 / −0.67 / 1.41` |
| `MinMaxScaler` en `mini` | Todo en [0, 1] | `0.00 / 0.03 / 1.00` |
| `OneHotEncoder` en `mini` | Una columna por categoría | 3 columnas de 4 filas |
| Escalas reales | El «antes» | antelación 1–400; repetidor 0–1 |
| Escalado real | El «después» | media 0.00, desv 1.00 en **todas** |
| Codificación real | El coste del one-hot | 6 → **27** columnas; total **36** |
| `handle_unknown` | Canal nuevo | Fila **todo a 0**, sin error |
| `MinMax` con precios | Outliers aplastan | el 75 % por debajo de **0.362** |
| KNN solo numéricas | Escalar no siempre ayuda | 0,614 → **0,601** |
| KNN todas | Escalar sí ayuda | 0,609 → **0,646** |
| Dispersión | Matriz sparse | **77,8 % ceros** |
| PCA | ¿Merece la pena? | **8 de 9** componentes → no |
| Regresión logística | No mide distancias | 0,758 → **0,758** |

---

## 6 · Ejercicios para practicar

**Ejercicio 1 (básico).** Escala a mano la columna `noches` con la fórmula del z-score usando
`pandas` y comprueba que coincide con `StandardScaler`.

**Ejercicio 2 (básico).** ¿Cuántas columnas genera `OneHotEncoder` con `tipo_habitacion`? ¿Y con
`canal` ya limpia? Compruébalo ejecutándolo.

**Ejercicio 3 (medio).** Escala `antelacion_dias` con los dos escaladores y compara el valor máximo
y el percentil 75 de cada uno. ¿Cuál conserva mejor la forma del reparto?

**Ejercicio 4 (medio).** Codifica las 6 categóricas y cuenta cuántas columnas nuevas salen. ¿Cuál
es la que más genera? ¿Por qué genera una columna de más de lo que cabría esperar?

**Ejercicio 5 (avanzado).** Repite la comparación KNN con y sin escalado **usando todas las
columnas**. ¿Se mantiene la diferencia? ¿Qué conclusión sacas?

**Ejercicio 6 (avanzado).** Entrena un `LogisticRegression` con y sin escalado sobre todas las
columnas. ¿Cambia el AUC? ¿Por qué cambia mucho menos que en KNN?

---

## 7 · Soluciones explicadas

### Solución 1

```python
noches = limpia["noches"].astype(float)
a_mano    = (noches - noches.mean()) / noches.std(ddof=0)
a_sklearn = pd.Series(StandardScaler().fit_transform(noches.to_frame())[:, 0], index=noches.index)
print("¿coinciden?", np.allclose(a_mano, a_sklearn, equal_nan=True))
print("diferencia máxima:", float(np.nanmax(np.abs(a_mano - a_sklearn))))
```

**Resultado real:**

```text
¿coinciden? True
diferencia máxima: 0.0
media a mano: 0.0 · desviación: 1.0
primeros valores: [-0.709, -0.709, 0.241]
```

**Explicación:** coincide **exactamente** (diferencia máxima `0.0`). Dos detalles que hay que
cuidar para que la comprobación no dé un falso negativo:

1. **`ddof`:** pandas usa `ddof=1` (desviación **muestral**) por defecto, y `StandardScaler` usa
   `ddof=0` (desviación **poblacional**). Hay que escribir `.std(ddof=0)` para que coincidan.
2. **`NaN`:** `noches` tiene **6 nulos** (los valores imposibles del Tema 02). `np.allclose`
   devuelve **`False`** en cuanto encuentra un `NaN`, aunque todas las demás cifras coincidan. Hay
   que poner `equal_nan=True`. **Un `False` no siempre significa que el cálculo esté mal.**

### Solución 2

```python
for columna in ["tipo_habitacion", "canal", "regimen", "pais_origen", "tarifa", "deposito"]:
    cod = OneHotEncoder(handle_unknown="ignore", sparse_output=False).fit(limpia[[columna]])
    print(columna, limpia[columna].nunique(), "->", len(cod.get_feature_names_out()))
```

**Resultado real:**

| columna | categorías | columnas generadas |
|---|---|---|
| tipo_habitacion | 4 | 4 |
| canal | 4 | 4 |
| regimen | 4 | **5** |
| pais_origen | 8 | **9** |
| tarifa | 2 | 2 |
| deposito | 3 | 3 |

**Explicación:** `regimen` y `pais_origen` generan **una columna más** porque tienen nulos, y el
codificador crea **una categoría para los valores ausentes** (`regimen_nan`, `pais_origen_nan`). Es
una decisión inteligente por defecto: «no sabemos el régimen» puede ser informativo.

### Solución 3

```python
z  = StandardScaler().fit_transform(antelacion)[:, 0]
mm = MinMaxScaler().fit_transform(antelacion)[:, 0]
```

**Resultado real:**

| | standard | minmax |
|---|---|---|
| min | −1.414 | 0.000 |
| **p75** | **0.513** | **0.301** |
| max | 4.995 | 1.000 |

**Explicación:** con `MinMaxScaler` el **75 % de los datos queda por debajo de 0,301**, es decir,
en el **30 %** del recorrido. El máximo (400 días) comprime todo lo demás contra el 0.
`StandardScaler` mantiene el 75 % en **0,513**, mucho más cerca del centro. **Con valores extremos,
`StandardScaler` conserva mejor la forma del reparto.**

### Solución 4

**Resultado real:** `pais_origen` es la que más genera, con **9 columnas** (8 países + la de nulos).
En total, las 6 categóricas generan **27 columnas**.

**Explicación:** cada categoría extra cuesta una columna. Por eso **normalizar las categorías
antes** (Tema 02) **reduce el tamaño del modelo**: pasar `canal` de 9 a 4 valores ahorra **5
columnas** de ruido.

### Solución 5

```python
for nombre, pre in [("sin escalar", prepro_sin_escalar), ("con escalado", prepro_completo)]:
    modelo = Pipeline([("prep", pre), ("knn", KNeighborsClassifier())])
    auc = cross_val_score(modelo, X, y, cv=cv, scoring="roc_auc")
```

**Resultado real:**

| Modelo | AUC media ± desv. |
|---|---|
| Sin escalar | 0,609 ± 0,013 |
| **Con escalado** | **0,646 ± 0,055** |

**Explicación:** ahora **sí mejora (+0,037)**, al contrario que con solo las numéricas. Al añadir
las 27 columnas codificadas, las distancias las dominan las categóricas y el efecto se invierte.
**La conclusión honesta es que hay que medirlo**: no se puede afirmar de antemano en qué dirección
va a ir.

### Solución 6

**Resultado real:** sin escalar **0,758 ± 0,032** · con escalado **0,758 ± 0,032** ·
diferencia **−0,000**

**Explicación:** la regresión logística **no mide distancias**: escala una columna por 100 y
compensa dividiendo su coeficiente por 100, sin cambiar el orden de las predicciones. Por eso el
AUC es **idéntico**. El escalado sigue siendo útil para **converger antes** y para que la
regularización trate igual a todas las columnas, pero no cambia el resultado predictor.

---

## 8 · Resumen de los conceptos fundamentales

1. **Escalar** pone las columnas en la misma escala; **codificar** convierte el texto en números.
2. **`StandardScaler`**: $z=(x-\bar{x})/s$ → media 0, desviación 1. **`MinMaxScaler`**:
   $x'=(x-\min)/(\max-\min)$ → todo en [0, 1].
3. **`OneHotEncoder`**: una columna 0/1 por categoría. **Nunca** 1, 2, 3, salvo que exista un orden
   real justificado.
4. **El codificador crea una columna extra para los nulos**: 4 categorías → 5 columnas si hay nulos.
5. **`handle_unknown="ignore"`** evita que el cuaderno se rompa con categorías nuevas (fila a 0).
6. **El orden es imputar → escalar → codificar**, todo dentro del `Pipeline`.
7. **Escalar no siempre mejora**: KNN con solo las numéricas pasó de 0,614 a **0,601**; con todas
   las columnas, de 0,609 a **0,646**. **Hay que medirlo.**
8. **La regresión logística casi no cambia** al escalar (0,758 → 0,758) porque no mide distancias.
9. **El one-hot genera una matriz dispersa**: **77,8 % ceros**, 6 columnas → **27**.
10. **PCA aquí no merece la pena**: hacen falta **8 de 9** componentes para el 90 % de la varianza.
11. **El escalado aprende** (media, desviación) → va **dentro** del `Pipeline`, solo con *train*.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 03 de 09*
