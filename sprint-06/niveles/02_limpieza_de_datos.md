# Tema 02 · Limpieza y control de calidad
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable de este tema:** `cuaderno_3niveles.ipynb`, apartado «Tema 02»
> (celdas 35 a 53). Todos los números de este documento salen de ahí, ejecutados sobre
> `reservas_sucio.csv`.

---

## 1 · Explicación teórica

**Qué es.** Limpiar datos es **aplicar reglas escritas en código** para que un fichero sucio
quede utilizable por un modelo, **sin tocar el original** y **pudiendo repetir el proceso siempre
igual**.

**Para qué sirve.** Limpiar es entre el **60 y el 80 %** del trabajo de un proyecto de IA. Sin
limpiar, el modelo aprende de errores: si el precio está guardado como texto, no puede usarlo; si
las fechas están en dos formatos, 154 reservas se quedan sin fecha.

**Cómo funciona.** Siempre con la misma lista de ocho familias de defecto:

| Familia | Pregunta que se hace | Herramienta |
|---|---|---|
| **Duplicados** | ¿Hay filas repetidas? | `duplicated()`, `drop_duplicates()` |
| **Tipos incorrectos** | ¿Un número guardado como texto? | `to_numeric` |
| **Formatos de fecha** | ¿Hay más de un formato? | `to_datetime(format=..., errors="coerce")` |
| **Categorías inconsistentes** | ¿La misma cosa escrita de varias formas? | `.str.strip/.lower/.replace`, `.map()` |
| **Valores imposibles** | ¿Precios negativos, 0 noches? | `.where(between(a, b))` |
| **Outliers** | ¿Valores extremos? ¿Error o real? | `describe()`, `boxplot`, pregunta al cliente |
| **Nulos** | ¿Cuántos, dónde y qué hacemos? | `isna()`, `SimpleImputer` |
| **Incoherencias** | ¿Dos columnas se contradicen? | recalcular y comparar |

**La regla de oro.** Toda corrección va **en el código**. Nunca se edita el CSV a mano: si se
edita a mano, nadie puede repetirlo, revisarlo ni aplicarlo al fichero del mes siguiente.

---

## 2 · 🟢 NIVEL BÁSICO — las cinco herramientas imprescindibles

### 2.1 · Duplicados

```python
print("filas que son copia de una anterior:", crudo.duplicated().sum())
print("filas implicadas (copia y original):", crudo.duplicated(keep=False).sum())

duplicadas = crudo[crudo.duplicated(keep=False)]
tamanos = duplicadas.groupby(list(crudo.columns), dropna=False).size()
print("grupos repetidos:", len(tamanos))
print(tamanos.value_counts())
```

**Resultado real:**

```text
filas que son copia de una anterior: 45
filas implicadas (copia y original): 90

grupos repetidos: 45
filas por grupo:
2    45
```

**Cómo se interpreta:** hay **90 filas implicadas** repartidas en **45 grupos de exactamente 2
filas**. Es decir: cada duplicado es **una pareja**, no hay tríos ni cuádruples. Así que al quitar
los duplicados se eliminan **45 filas** y quedan **1500**.

| Concepto | Qué significa |
|---|---|
| `duplicated()` | Marca `True` en las filas que **repiten** una anterior (deja la primera como original) |
| `duplicated(keep=False)` | Marca `True` en **todas** las del grupo, también la primera |
| `drop_duplicates()` | Quita las marcadas |

```python
sin_duplicados = crudo.drop_duplicates().reset_index(drop=True)
```

**Resultado real:** `antes: (1545, 18) -> después: (1500, 18)` · `filas quitadas: 45` ·
índice `[0, 1, 2, 3, 4] ... 1499`

> **Detalle importante:** `drop_duplicates()` compara **las 18 columnas**. Si dos reservas se
> parecen en 17 pero difieren en una, **no son duplicadas** para pandas, y eso es lo correcto.
> Y `reset_index(drop=True)` es necesario porque, sin él, el índice quedaría con huecos
> (`0, 1, 3, 4, 7…`), lo que rompe muchas operaciones posteriores.

### 2.2 · Tipos incorrectos: el precio guardado como texto

```python
print(crudo["precio_noche"].dtype)                                   # object
print(crudo["precio_noche"].astype(str).str.contains(",").sum())     # 153

precio = pd.to_numeric(crudo["precio_noche"].astype(str).str.replace(",", "."), errors="coerce")
```

**Resultado real:**

```text
tipo actual: object
ejemplos tal y como están guardados: ['84.36', '74.14', '93.82', '77.77', '81.02']
cuántos llevan coma decimal: 153

tipo después: float64
máximo: 9999.0 · mediana: 93.33
```

**Cómo funciona la receta, parte por parte:**

| Paso | Qué hace | Por qué |
|---|---|---|
| `.astype(str)` | Todo a texto | Para poder usar `.str` aunque haya huecos |
| `.str.replace(",", ".")` | La coma decimal pasa a punto | Excel en español escribe `52,7`; Python necesita `52.7` |
| `pd.to_numeric(..., errors="coerce")` | Texto → número | Lo que no se pueda convertir se queda nulo en vez de romper |

> **Por qué `.astype(str)` antes:** si no se pone, `.str` falla cuando la columna tiene números
> mezclados con huecos. Con `.astype(str)` todos los valores son texto y `.str` funciona siempre.

### 2.3 · Formatos de fecha mezclados

```python
iso     = pd.to_datetime(crudo["fecha_reserva"], format="%Y-%m-%d", errors="coerce")
espanol = pd.to_datetime(crudo["fecha_reserva"], format="%d/%m/%Y", errors="coerce")
fecha_reserva = iso.fillna(espanol)
```

**Resultado real:**

```text
leídas con formato ISO (2025-11-09): 1391
leídas con formato español (19/11/2024): 154
no leídas con ninguno de los dos: 0
suma: 1545 = filas totales: 1545

¿queda alguna fecha sin leer? 0
rango: 2024-01-01 -> 2025-12-30
```

**Cómo se interpreta:** entre los dos formatos se leen **todas** las fechas (1391 + 154 = 1545) y
**ninguna** se queda sin leer. Y el rango de años (2024–2025) es coherente: si alguien hubiera
confundido día y mes, aparecerían años imposibles.

> **La comprobación de seguridad:** el formato `%d/%m/%Y` es ambiguo para fechas como `02/11/2025`
> (¿2 de noviembre o 11 de febrero?). Se resuelve mirando los datos: **97 de las 154** fechas en
> formato español tienen día mayor que 12, y eso **demuestra** que es `dd/mm` y no `mm/dd`.

### 2.4 · Categorías inconsistentes: texto sucio

```python
canal_limpio = crudo["canal"].str.strip().str.lower().str.replace(" ", "_")
```

**Resultado real (antes), con `repr()` para ver los espacios:**

```text
 9
   'Directo'
   'WEB_INTERMEDIARIA'
   'Web Intermediaria'
   'agencia'
   'directo'
   'directo '              <- espacio al final, invisible
   'empresa'
   'web intermediaria '    <- espacio al final, invisible
   'web_intermediaria'

valores distintos DESPUÉS: 4
['agencia', 'directo', 'empresa', 'web_intermediaria']
```

**Cómo funciona cada eslabón:**

| Método | Qué hace | Sin él, ¿qué pasa? |
|---|---|---|
| `.str.strip()` | Quita espacios de los extremos | `'directo '` sigue siendo distinto de `'directo'` |
| `.str.lower()` | Todo a minúsculas | `'Directo'` sigue siendo distinto de `'directo'` |
| `.str.replace(" ", "_")` | Espacio → guion bajo | `'web intermediaria'` sigue siendo distinto de `'web_intermediaria'` |

**Los tres pasos son imprescindibles.** Con solo los dos primeros se pasa de 9 a **5** valores, y
parece que ya está limpio… pero no: sigue habiendo dos formas de escribir el mismo canal.

### 2.5 · Un diccionario de equivalencias con `map()`

```python
EQUIV_PAIS = {"es": "ES", "españa": "ES", "uk": "UK", "reino unido": "UK", "de": "DE",
              "nl": "NL", "it": "IT", "fr": "FR", "nordicos": "Nordicos", "otros": "otros"}
pais_limpio = crudo["pais_origen"].str.strip().str.lower().map(EQUIV_PAIS)
```

**Resultado real:**

```text
pais_origen, valores distintos antes: 12
pais_origen, valores distintos después: 8
['DE', 'ES', 'FR', 'IT', 'NL', 'Nordicos', 'UK', 'otros']
nulos que había: 115 · nulos que quedan: 115
```

**Cómo se interpreta:** `.map(diccionario)` busca cada valor en el diccionario y lo sustituye.
Se baja de **12 a 8** valores y **los nulos no aumentan** (115 → 115), lo que demuestra que
**todas** las variantes estaban contempladas en el diccionario.

> **El riesgo de `map()`:** lo que **no** esté en el diccionario se convierte en **nulo**. Si
> mañana llega un fichero con `PT` (Portugal), esas reservas se quedarían **sin país en silencio**.
> Por eso la comprobación «nulos antes = nulos después» es obligatoria, y por eso la tabla de
> equivalencias hay que mantenerla.

### 2.6 · Nulos: las tres opciones

```python
nulos = crudo.isna().sum()
print("total de casillas vacías:", crudo.isna().sum().sum())
print("filas con algún hueco:", crudo.isna().any(axis=1).sum())
```

**Resultado real:**

```text
adultos          46
regimen          61
pais_origen     115
precio_noche     84

total de casillas vacías: 306
filas con algún hueco: 290
```

| Opción | Código | Resultado real en este fichero |
|---|---|---|
| **A · borrar las filas** con huecos | `crudo.dropna()` | Quedan **1255** de 1545 → **se pierden 290 reservas (18,8 %)** ❌ |
| **B · borrar columnas** con demasiados huecos | `crudo.dropna(axis=1, thresh=...)` | Aquí **no hace falta**: ninguna columna supera el 10 % de huecos |
| **C · rellenar (imputar)** | `SimpleImputer` | La opción correcta, y se hace **dentro del *pipeline*** |

**Por qué A es mala:** 290 reservas se perderían solo porque les falta **un** campo de cuatro.
Y perder filas es perder información: `pais_origen` es una de las columnas que más aporta al
análisis.

### 2.7 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Editar el CSV a mano | Nadie puede repetirlo ni revisarlo | Toda corrección en código |
| Olvidar `.copy()` | Se modifica `crudo` y se pierde el testigo | Primera línea de la función: `t = tabla.copy()` |
| Usar `dropna()` sin mirar cuánto se pierde | Se borran 290 reservas de 1545 | Contar antes: `len(crudo.dropna())` |
| Poner solo `.str.lower()` | `'directo '` sigue distinto | Añadir `.str.strip()` **y** unificar el separador |
| No mirar `repr()` | El espacio invisible nunca se descubre | `print(repr(valor))` o `len(valor)` |

---

## 3 · 🟡 NIVEL MEDIO — aplicar con criterio

### 3.1 · `errors="coerce"`: el detalle que decide todo

```python
ejemplo = pd.Series(["84.36", "52,7", "", "n/d", None, "96.02"])
```

**Resultado real (tres modos):**

```text
con errors='raise' (el de fábrica):
   ¡Error! Unable to parse string "52,7" at position 1

con errors='coerce':
[84.36, nan, nan, nan, nan, 96.02]

con errors='ignore' (NO usar):
['84.36', '52,7', '', 'n/d', None, '96.02']
```

| Modo | Qué hace | Cuándo usarlo |
|---|---|---|
| `raise` (por defecto) | Lanza un error al primer valor malo | Cuando **quieres** enterarte de que algo está mal |
| **`coerce`** | Convierte lo que puede y pone **nulo** en el resto | **El que se usa al limpiar** |
| `ignore` | Devuelve la columna tal cual, sin convertir nada | **Nunca**: deja la columna mezclada sin avisar |

**Cómo se interpreta:** `coerce` es **el modo de trabajo**, porque evita que el cuaderno se pare
con un solo valor raro entre 1545. Pero tiene un **peligro**: convierte un error visible en un
nulo silencioso.

### 3.2 · Medir cuánto destruye `coerce`

```python
sin_arreglar_coma   = pd.to_numeric(crudo["precio_noche"], errors="coerce")
con_coma_arreglada  = pd.to_numeric(crudo["precio_noche"].astype(str).str.replace(",", "."),
                                    errors="coerce")
```

**Resultado real:**

```text
precios válidos sin arreglar la coma: 1308
precios válidos arreglando la coma:   1461
=> se perderían 153 precios, en silencio, sin ningún error
```

**Cómo se interpreta:** si se pone el `errors="coerce"` **sin arreglar antes la coma**, se
pierden **153 precios** y el cuaderno **no da ningún error**. Nadie se enteraría. Ese es el
motivo por el que el orden importa: **primero arreglar el formato, después convertir**.

Y una buena práctica profesional: una función que **cuente** lo que se ha perdido.

```python
def tasa_coercion(serie_texto):
    habia  = serie_texto.notna() & (serie_texto.astype(str).str.strip() != "")
    se_pudo = pd.to_numeric(serie_texto.astype(str).str.replace(",", "."), errors="coerce").notna()
    return int((habia & ~se_pudo).sum())
```

**Resultado real:** `precio_noche: valores perdidos al convertir: 0`

**Interpretación:** el resultado **esperado** era 0 (todos los precios no vacíos son números, solo
escritos con coma). Si hubiera salido, por ejemplo, 3, significaría que hay un formato nuevo que
no conocíamos y habría que investigarlo.

### 3.3 · Valores imposibles: pasar a nulo, **no** borrar la fila

```python
precio_limpio  = con_coma_arreglada.where(con_coma_arreglada.between(20, 1000))
noches_limpias = crudo["noches"].where(crudo["noches"].between(1, 60))
```

**Resultado real:**

```text
precios <= 0: 4 · precios > 1000: 4
noches <= 0: 6

precios nulos antes: 84 -> después: 92
noches nulas antes: 0 -> después: 6
filas totales (no se borra ninguna): 1545 = 1545
```

**Cómo funciona `.where(condición)`:** si la condición se cumple, **deja el valor**; si no,
**pone nulo**. Es lo contrario de `.mask()`, que pone nulo cuando la condición se cumple.

**Por qué pasar a nulo y no borrar la fila:** un precio de `−50` no invalida los adultos, las
noches, el canal ni la cancelación de esa reserva. Se estropea **un dato**, no la fila entera.

**Y una comprobación de regalo:** el total de imposibles es **8 precios + 6 noches = 14**. Como el
rango elegido es 20–1000, ese 14 demuestra que **no hay ningún precio entre 0 y 20** que se haya
anulado por error. Si lo hubiera, el total sería mayor.

### 3.4 · Imputar: la mediana gana a la media

```python
print(con_coma_arreglada.mean(), con_coma_arreglada.median())   # con imposibles
print(precio_limpio.mean(),      precio_limpio.median())        # sin imposibles
```

**Resultado real:**

```text
CON los valores imposibles (media y mediana):
   media  : 129.6
   mediana: 93.33

SIN los valores imposibles:
   media  : 102.86
   mediana: 93.33

la media se mueve 26.74  y la mediana solo 0.0
```

**Cómo se interpreta (y por qué esto es importante):**

- La **media** baja **26,74 €** cuando se quitan los 8 valores imposibles. Los cuatro `9999` y los
  dos `−50` la arrastran: la media «se deja engañar» por los extremos.
- La **mediana** (el valor que queda en el medio al ordenar) **no se mueve ni un céntimo**: 93,33
  antes y después.

**Conclusión práctica:** por eso `SimpleImputer(strategy="median")` es la opción por defecto en
las columnas numéricas con *outliers*. Si se imputara con la **media**, cada hueco se rellenaría
con `129,6 €` cuando el precio típico es `93,33 €`: se inventaría un precio un 39 % más alto.

### 3.5 · Errores frecuentes del nivel medio

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| `errors="coerce"` sin arreglar el formato | 153 precios se pierden **en silencio** | Arreglar formato primero; después convertir |
| Poner `errors="ignore"` | Columna mezclada texto/número sin aviso | Nunca; usar `coerce` y contar |
| Imputar con la media habiendo *outliers* | Precio inventado un 39 % más alto | `strategy="median"` |
| Borrar filas con valores imposibles | Se pierden reservas válidas | `.where(between(...))` → nulo |
| Elegir el rango «a ojo» sin comprobar | Puede anular datos buenos | Comprobar el recuento total esperado |

---

## 4 · 🔴 NIVEL AVANZADO — la función reproducible

### 4.1 · `limpiar_reservas`: la receta completa en una función

```python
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
    iso     = pd.to_datetime(t["fecha_reserva"], format="%Y-%m-%d", errors="coerce")
    espanol = pd.to_datetime(t["fecha_reserva"], format="%d/%m/%Y", errors="coerce")
    t["fecha_reserva"] = iso.fillna(espanol)
    t["fecha_llegada"] = pd.to_datetime(t["fecha_llegada"], format="%Y-%m-%d")
    # 4 y 5 · categorías inconsistentes
    t["canal"] = t["canal"].str.strip().str.lower().str.replace(" ", "_")
    t["pais_origen"] = t["pais_origen"].str.strip().str.lower().map(EQUIV_PAIS)
    # 6, 7 y 8 · imposibles y outliers -> nulo (no se borra la fila)
    nulos_antes = t[["precio_noche", "noches"]].isna().sum().sum()
    t["precio_noche"] = t["precio_noche"].where(t["precio_noche"].between(20, 1000))
    t["noches"]       = t["noches"].where(t["noches"].between(1, 60))
    resumen["imposibles_a_nulo"] = int(
        t[["precio_noche", "noches"]].isna().sum().sum() - nulos_antes)
    # 9 · antelación: se recalcula desde las fechas
    antelacion_vieja = t["antelacion_dias"]
    t["antelacion_dias"] = (t["fecha_llegada"] - t["fecha_reserva"]).dt.days
    resumen["antelaciones_recalculadas"] = int((t["antelacion_dias"] != antelacion_vieja).sum())
    # columna nueva
    t["mes_llegada"] = t["fecha_llegada"].dt.month
    resumen["filas_despues"] = len(t)
    return t, resumen
```

**Las cinco propiedades que la hacen profesional:**

| Propiedad | Cómo se consigue | Por qué importa |
|---|---|---|
| **No toca el original** | `t = tabla.copy()` | Se puede comparar el antes y el después; los datos del cliente quedan intactos |
| **Devuelve un resumen** | diccionario `resumen` | Cada cambio queda **contado en el código**, no en un comentario |
| **Docstring** | texto entre `"""` | Quien la use sabe qué hace sin leer el cuerpo |
| **Una sola función** | todo dentro | No hay 8 scripts sueltos que hay que ejecutar en orden |
| **Idempotente** | ver 4.3 | Aplicarla dos veces da lo mismo |

### 4.2 · Ejecutarla y comprobar que el original no cambia

```python
testigo = crudo.copy()
limpia, resumen = limpiar_reservas(crudo)
print(resumen)
print("¿crudo ha cambiado?", not crudo.equals(testigo))
```

**Resultado real:**

```text
{'filas_antes': 1545, 'duplicados_quitados': 45, 'imposibles_a_nulo': 14,
 'antelaciones_recalculadas': 5, 'filas_despues': 1500}

forma: (1545, 18) -> (1500, 19)
¿crudo ha cambiado? False
tipos después de limpiar:
fecha_reserva    datetime64[ns]
precio_noche            float64
canal                    object
pais_origen              object
```

**Cómo se interpreta:** la prueba del algodón son **dos líneas**: `crudo` sigue en `(1545, 18)` y
`crudo.equals(testigo)` es `True`. Y los tipos han cambiado como debían: `fecha_reserva` es
`datetime64[ns]` (ya no texto) y `precio_noche` es `float64` (ya no texto). Eso es lo que hará
posible el escalado del Tema 03.

### 4.3 · Idempotencia: la prueba de que la función es honesta

```python
limpia_2, resumen_2 = limpiar_reservas(limpia)
print(resumen_2)
print("¿las dos tablas son iguales?", limpia.equals(limpia_2))
```

**Resultado real:**

```text
segunda pasada: {'filas_antes': 1500, 'duplicados_quitados': 0, 'imposibles_a_nulo': 0,
                 'antelaciones_recalculadas': 0, 'filas_despues': 1500}

¿las dos tablas son iguales? True
```

**Qué es la idempotencia:** aplicar la función **dos veces** da **el mismo resultado**. Es una
propiedad muy valiosa:

- Si el cliente **reenvía el fichero ya limpio**, el resultado no cambia. Nada se estropea.
- Si la función quitara más filas en la segunda pasada, significaría que **está haciendo algo que
  no dice**: por ejemplo, borrar filas «raras» cada vez.
- Y en la segunda pasada el resumen sale a **0 en todo**: esa es la señal de que no quedaba nada
  por arreglar.

### 4.4 · Reglas fijas frente a reglas aprendidas (la distinción clave del sprint)

```python
# REGLA FIJA
print(((con_coma_arreglada < 20) | (con_coma_arreglada > 1000)).sum())   # 8

# REGLA APRENDIDA
mediana_con_test    = limpia["precio_noche"].median()
mediana_solo_train  = limpia.iloc[:1200]["precio_noche"].median()
```

**Resultado real:**

```text
REGLA FIJA: 'el precio va entre 20 y 1000'
   precios fuera de rango en el fichero original: 8

REGLA APRENDIDA: 'rellenar los huecos con la mediana'
   mediana calculada con TODO:       93.25
   mediana calculada solo con TRAIN: 93.22
   diferencia: 0.03
```

**La distinción, en una tabla:**

| | **Regla fija** | **Regla aprendida** |
|---|---|---|
| Ejemplo | «el precio va entre 20 y 1000 €» | «rellena con la mediana» |
| ¿Depende de los datos? | **No** | **Sí** |
| ¿Dónde va? | En `limpiar_reservas`, **antes** del *pipeline* | **Dentro** del `Pipeline`, solo con *train* |
| Resultado | Siempre el mismo | Cambia según qué datos se usen |

**Cómo se interpreta la diferencia de 0,03 €:** con este fichero es pequeñísima, y por eso la
fuga es fácil de no ver. Pero el principio es lo que cuenta: la mediana **cambia** según qué datos
se usen, así que **no puede** estar en la función de limpieza, porque entonces se calcularía con
*train* **y** *test* a la vez → **fuga de datos** (Tema 08).

### 4.5 · El orden de las operaciones importa

```python
a = pd.DataFrame({"c": crudo["canal"]}).drop_duplicates()
b = pd.DataFrame({"c": crudo["canal"].str.strip().str.lower().str.replace(" ", "_")}).drop_duplicates()
print(len(a), "->", len(b))
```

**Resultado real:** `9 -> 4`

**Cómo se interpreta:** normalizar **reduce** el número de valores únicos (9 → 4). Si se normaliza
**antes** de contar, se ven las 4 categorías reales; si se cuenta antes, se ven 9 y se cree que hay
más variedad de la que hay.

**El orden correcto, y por qué:**

| Paso | Qué se hace | Por qué en ese orden |
|---|---|---|
| 1 | Quitar duplicados **exactos** | Se hace sobre el dato **tal y como llega**: así queda constancia de lo que mandó el cliente |
| 2 | Arreglar tipos y categorías | Los pasos siguientes necesitan números y fechas de verdad |
| 3 | Pasar imposibles a nulo | Requiere que los tipos ya estén arreglados (no se puede comparar texto con `20`) |
| 4 | Recalcular columnas derivadas | `antelacion_dias` **necesita** las fechas ya convertidas |
| 5 | Crear columnas nuevas (`mes_llegada`) | Necesita las fechas convertidas |

Si se hace al revés (por ejemplo, calcular `antelacion_dias` antes de convertir las fechas), la
operación **falla** o da un resultado absurdo.

### 4.6 · Añadir una regla nueva sin romper nada

```python
def limpiar_reservas_v2(tabla):
    """Igual que limpiar_reservas pero con una red de seguridad en adultos y ninos."""
    t, resumen = limpiar_reservas(tabla)          # reutilizamos lo que ya funciona
    nulos_antes = t[["adultos", "ninos"]].isna().sum().sum()
    t["adultos"] = t["adultos"].where(t["adultos"].between(1, 6))
    t["ninos"]   = t["ninos"].where(t["ninos"].between(0, 6))
    resumen["personas_a_nulo"] = int(
        t[["adultos", "ninos"]].isna().sum().sum() - nulos_antes)
    return t, resumen
```

**Resultado real:** `personas_a_nulo = 0` y `¿sigue siendo idempotente? True`

**Cómo se interpreta:** el `0` **confirma** lo que habíamos sospechado en el análisis: `adultos`
solo toma los valores 1, 2, 3 y 4, y `ninos` de 0 a 3. **No había valores imposibles** en esas
columnas. La regla queda como **red de seguridad** para el próximo fichero del cliente, y como no
cambia nada, no rompe la idempotencia.

> **Buena práctica:** para añadir una regla, se **envuelve** la función anterior en lugar de
> copiarla entera. Así no hay dos versiones del código que se puedan desincronizar.

### 4.7 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Calcular la mediana en la función | **Fuga de datos**: usa *test* | Imputar en el `Pipeline`, solo con *train* |
| No devolver un resumen | Nadie sabe cuántas filas se han quitado ni por qué | Diccionario `resumen` con cada cambio contado |
| Copiar la función para añadir una regla | Dos versiones que se desincronizan | Envolver: `t, r = limpiar_reservas(...)` y añadir |
| No comprobar el original | Se modifica `crudo` sin darse cuenta | `t = tabla.copy()` + `crudo.equals(testigo)` |
| No comprobar la idempotencia | La función hace cosas que no dice | `limpiar_reservas(limpia)` debe dar 0 cambios |
| `map()` sin revisar nulos | Países nuevos se vuelven nulos en silencio | Comparar nulos antes/después |

---

## 5 · Ejemplos prácticos ejecutados

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| `duplicated(keep=False)` agrupado | Cómo son los duplicados | **45 grupos de exactamente 2** |
| `drop_duplicates()` | Filas que se van | 1545 → 1500 (**45**) |
| `to_numeric` + `str.replace` | Precio de texto a número | `object` → `float64`, máx 9999, mediana 93,33 |
| Dos `to_datetime` + `fillna` | Fechas en dos formatos | 1391 + 154 = 1545, **0 sin leer** |
| `strip().lower().replace()` | `canal` | **9 → 4** |
| `map(EQUIV_PAIS)` | `pais_origen` | **12 → 8**, nulos 115 → 115 |
| `dropna()` | Coste de borrar huecos | Quedan 1255 (**−290 filas**) |
| Tres modos de `errors=` | Qué hace cada uno | `raise` rompe, `coerce` nula, `ignore` no convierte |
| Sin arreglar la coma | Pérdida silenciosa | **153 precios perdidos sin error** |
| `.where(between())` | Imposibles → nulo | precio 84→92, noches 0→6, **filas 1545** |
| Media frente a mediana | Robustez | Media se mueve **26,74**; mediana **0,00** |
| `limpiar_reservas(crudo)` | Función completa | Resumen exacto y `crudo` intacto |
| Segunda pasada | Idempotencia | **0 cambios**, tablas idénticas |

---

## 6 · Ejercicios para practicar

**Ejercicio 1 (básico).** ¿Cuántas filas quedarían si se aplicara
`dropna(subset=["regimen", "pais_origen"])`? ¿Es una buena idea? Justifícalo.

**Ejercicio 2 (básico).** Cuenta cuántos valores de `deposito` hay de cada tipo y comprueba si esa
columna necesita limpieza.

**Ejercicio 3 (medio).** Comprueba si `adultos` tiene valores imposibles (0 adultos o más de 6) y
decide qué hacer con ellos. Escribe la regla como código.

**Ejercicio 4 (medio).** ¿Cuántos precios se quedan nulos **después** de la limpieza, y por qué hay
**más** que antes? Demuéstralo con números.

**Ejercicio 5 (avanzado).** Añade a `limpiar_reservas` una regla que ponga a nulo `adultos` fuera
del rango 1–6 y `ninos` mayor que 6, contándolo en el resumen. Comprueba que sigue siendo
idempotente.

**Ejercicio 6 (avanzado).** Escribe una función `resumen_limpieza(antes, despues)` que devuelva una
tabla comparando filas, duplicados, nulos por columna y número de categorías.

---

## 7 · Soluciones explicadas

### Solución 1

```python
quedan = len(crudo.dropna(subset=["regimen", "pais_origen"]))
```

**Resultado real:** `filas que quedan: 1374 de 1545 -> se pierden 171 (11.1 %)`

**Explicación: no es buena idea.** Se pierden **171 reservas (11,1 %)** solo porque les falta uno
de los dos campos. Y esos huecos pueden ser **informativos**: por ejemplo, si las reservas hechas
por agencia no guardan el país, borrarlas eliminaría precisamente el grupo de agencias, sesgando
el análisis. **Se imputa, no se borra.**

### Solución 2

```python
print(crudo["deposito"].nunique())
print(crudo["deposito"].value_counts(dropna=False))
print(crudo["deposito"].str.endswith(" ").sum())
print((crudo["deposito"] != crudo["deposito"].str.lower()).sum())
print(crudo["deposito"].isna().sum())
```

**Resultado real:** 3 valores (`sin_deposito` 852, `parcial` 476, `total` 217) · 0 espacios al
final · 0 mayúsculas · 0 nulos.

**Explicación: `deposito` está limpia.** Solo 3 valores, sin nulos y sin variantes ocultas.
**Comprobar que una columna está bien también es parte del trabajo**: si se diera por supuesto que
todas están mal, se perdería tiempo y se correría el riesgo de «arreglar» lo que ya funcionaba.

### Solución 3

```python
print(sorted(crudo["adultos"].dropna().unique()))
print((crudo["adultos"] == 0).sum(), (crudo["adultos"] > 6).sum())
print((crudo["ninos"] > 6).sum(), crudo["adultos"].isna().sum())
```

**Resultado real:** valores `[1.0, 2.0, 3.0, 4.0]` · `adultos == 0`: **0** · `adultos > 6`: **0** ·
`ninos > 6`: **0** · nulos en `adultos`: **46**

**Explicación:** **no hay valores imposibles** en `adultos` ni en `ninos`. El único defecto de esas
columnas son los **46 nulos** de `adultos`, y esos se resuelven con el `SimpleImputer` del
*pipeline*. Aun así, añadir el rango 1–6 como red de seguridad es buena idea (Solución 5), porque
el próximo fichero puede venir peor.

### Solución 4

```python
antes = crudo.isna().sum()
despues = limpia[crudo.columns].isna().sum()
tabla = pd.DataFrame({"antes": antes, "después": despues, "diferencia": despues - antes})
print(tabla[tabla["diferencia"] != 0])
```

**Resultado real:**

| columna | antes | después | diferencia |
|---|---|---|---|
| `noches` | 0 | 6 | **+6** |
| `regimen` | 61 | 59 | −2 |
| `pais_origen` | 115 | 112 | −3 |
| `precio_noche` | 84 | 87 | **+3** |

**Explicación:** los nulos **suben** porque los valores imposibles se convierten en nulos
(`noches` +6 por las estancias ≤ 0) y **bajan** porque las filas duplicadas eliminadas también
tenían huecos (`regimen` −2, `pais_origen` −3).

Para `precio_noche` hay que hacer la cuenta completa: **84 + 8 imposibles − 5 duplicados = 87**.
Ese `−5` es lo que hace que la diferencia neta sea solo `+3` en lugar de `+8`. **Si no se explica,
parece que la limpieza ha metido nulos sin motivo.**

### Solución 5

```python
def limpiar_reservas_v2(tabla):
    t, resumen = limpiar_reservas(tabla)
    nulos_antes = t[["adultos", "ninos"]].isna().sum().sum()
    t["adultos"] = t["adultos"].where(t["adultos"].between(1, 6))
    t["ninos"]   = t["ninos"].where(t["ninos"].between(0, 6))
    resumen["personas_a_nulo"] = int(t[["adultos", "ninos"]].isna().sum().sum() - nulos_antes)
    return t, resumen
```

**Resultado real:** `personas_a_nulo: 0` · `¿sigue siendo idempotente? True`

**Explicación:** la regla **no cambia nada** en este fichero (0 valores afectados), lo que
**confirma** el resultado del ejercicio 3, y **no rompe la idempotencia** porque la segunda pasada
también da 0.

### Solución 6

```python
def resumen_limpieza(antes, despues):
    """Compara dos tablas: filas, duplicados, nulos por columna."""
    comunes = [c for c in antes.columns if c in despues.columns]
    tabla = pd.DataFrame({
        "antes":   [len(antes),   antes.duplicated().sum()]   + list(antes[comunes].isna().sum()),
        "después": [len(despues), despues.duplicated().sum()] + list(despues[comunes].isna().sum()),
    }, index=["filas", "duplicados"] + [f"nulos en {c}" for c in comunes])
    tabla["diferencia"] = tabla["después"] - tabla["antes"]
    return tabla[tabla["diferencia"] != 0]
```

**Resultado real:**

| | antes | después | diferencia |
|---|---|---|---|
| filas | 1545 | 1500 | −45 |
| duplicados | 45 | 0 | −45 |
| nulos en `noches` | 0 | 6 | 6 |
| nulos en `regimen` | 61 | 59 | −2 |
| nulos en `pais_origen` | 115 | 112 | −3 |
| nulos en `precio_noche` | 84 | 87 | 3 |

**Explicación:** filtrar por `diferencia != 0` deja **solo lo que ha cambiado**, que es justo lo
que necesita el apartado 3 del informe. `comunes` evita el `KeyError` cuando la tabla limpia tiene
columnas nuevas (`mes_llegada`): se comparan solo las que existen en las dos.

---

## 8 · Resumen de los conceptos fundamentales

1. **Duplicados:** `duplicated()` cuenta, `drop_duplicates()` quita. Compara **todas** las
   columnas. En este fichero: **45 grupos de 2 filas** → quedan 1500.
2. **Tipos:** un número en texto se arregla con `to_numeric(astype(str).str.replace(",", "."),
   errors="coerce")`. Resultado: `object` → `float64`.
3. **Fechas:** dos formatos se prueban **por separado** con `errors="coerce"` y se unen con
   `fillna` (1391 + 154 = 1545). Se comprueba el **rango de años**.
4. **Categorías:** `strip()` + `lower()` + `replace(" ", "_")` para texto; `map()` para
   equivalencias. **Comprobar el número final** (9 → 4, no 9 → 5) y que los nulos no aumenten.
5. **`errors="coerce"` convierte errores en nulos silenciosos.** Después hay que **contar** lo
   perdido: sin arreglar la coma se perderían **153 precios sin ningún aviso**.
6. **Imposibles → nulo, no fila borrada:** `.where(between(a, b))`. Aquí: 8 precios + 6 noches.
7. **Imputar con la mediana, no con la media:** la media se movió **26,74 €**; la mediana, **0**.
8. **`limpiar_reservas`** aplica solo **reglas fijas**, sobre una **copia**, devuelve un
   **resumen** y es **idempotente** (segunda pasada = 0 cambios).
9. **Fijas frente a aprendidas:** «precio 20–1000» es fija (va en la función); «rellena con la
   mediana» es aprendida (va en el `Pipeline`, solo con *train*).
10. **El orden importa:** duplicados exactos → tipos y categorías → imposibles → derivadas.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 02 de 09*
