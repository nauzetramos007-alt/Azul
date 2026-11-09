# Tema 09 · Informe y documentación
## Sprint S06 · Equipo AZUL (Nauzet y Juanjo) · Tres niveles

> **Código ejecutable:** `cuaderno_3niveles.ipynb`, apartado «Tema 09» (celdas 195 a 210).
> Los entregables que este tema genera son `informe_calidad.md` y `README.md`.

---

## 1 · Explicación teórica

**Qué es.** El trabajo técnico **no existe para el cliente hasta que está contado** de forma que se
entienda **sin tener delante a quien lo hizo**.

**Para qué sirve.** Dos documentos, dos públicos distintos:

| Documento | Para quién | Qué responde |
|---|---|---|
| **Informe** (`informe_calidad.md`) | El **gerente**, que no programa | ¿Qué está mal en los datos, cuánto afecta y qué habéis hecho? |
| **README** (`README.md`) | Otra **persona técnica** | ¿Cómo lo repito y obtengo las mismas cifras? |

**Cómo funciona un informe útil.** Cada defecto con **seis datos**: qué es, dónde, cuántas filas,
cómo se detectó, causa probable, tratamiento **y su riesgo**. Un informe que dice «hay nulos» no es
un informe: es una queja.

**La regla que ordena todo:** **cada cifra del informe tiene que poder reproducirse con el código**.
Si un número no sale de una celda, **no va al informe**.

---

## 2 · 🟢 NIVEL BÁSICO

### 2.1 · Las cifras del informe se calculan, no se copian

```python
def cifras_del_informe(tabla_cruda, tabla_limpia):
    """Devuelve un diccionario con las cifras clave que van al informe."""
    precio = pd.to_numeric(tabla_cruda["precio_noche"].astype(str).str.replace(",", "."),
                           errors="coerce")
    iso = pd.to_datetime(tabla_cruda["fecha_reserva"], format="%Y-%m-%d", errors="coerce")
    esp = pd.to_datetime(tabla_cruda["fecha_reserva"], format="%d/%m/%Y", errors="coerce")
    return { ... }
```

**Resultado real:**

```text
filas_crudas             1545      columnas_crudas          18
duplicados               45        precio_con_coma          153
fechas_iso               1391      fechas_espanol           154
fechas_sin_leer          0         canal_antes              9
canal_despues            4         pais_antes               12
pais_despues             8         precios_imposibles       8
noches_imposibles        6         antelaciones_negativas   5
nulos_totales            306       filas_limpias            1500
```

**Cómo se interpreta:** esas **16 cifras** son las que aparecen repartidas por el informe. Al
calcularlas con una función, **si mañana cambia la limpieza, las cifras se actualizan solas** y
dejan de poder contradecir al código.

### 2.2 · La tabla del antes/después, generada

```python
def tabla_antes_despues(crudo_, limpia_):
    """Devuelve la tabla del apartado 3 del informe, en markdown."""
```

**Resultado real (listo para pegar en el `.md`):**

```markdown
| | Antes | Después |
|---|---|---|
| Filas | 1545 | 1500 |
| Duplicados | 45 | 0 |
| Valores distintos de `canal` | 9 | 4 |
| Valores distintos de `pais_origen` | 12 | 8 |
| Nulos en `adultos` | 46 | 46 |
| Nulos en `regimen` | 61 | 59 |
| Nulos en `pais_origen` | 115 | 112 |
| Nulos en `precio_noche` | 84 | 87 |
| Nulos en `noches` | 0 | 6 |
```

**Cómo se interpreta:** la tabla sale **ya en markdown**, con las cifras reales. Es el apartado 3 del
informe, sin una sola línea escrita a mano.

### 2.3 · Errores frecuentes del nivel básico

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Copiar cifras a mano al `.md` | Se teclean mal y nadie lo detecta | Generarlas con código |
| Informe sin cifras («hay nulos») | No es un informe, es una queja | Seis datos por defecto |
| Mezclar el informe y el README | Cada uno tiene su público | Informe para el gerente; README para técnicos |
| Escribir el informe antes de acabar | Las cifras cambian | Redactarlo al final, con el código hecho |

---

## 3 · 🟡 NIVEL MEDIO

### 3.1 · Comprobar que el informe no tiene cifras inventadas

```python
CIFRAS_ESPERADAS = {"filas_crudas": 1545, "duplicados": 45, ...}
for clave, esperado in CIFRAS_ESPERADAS.items():
    estado = "OK " if cifras[clave] == esperado else "MAL"
```

**Resultado real:**

```text
OK  filas_crudas             informe=1545   codigo=1545
OK  columnas_crudas          informe=18     codigo=18
OK  duplicados               informe=45     codigo=45
OK  precio_con_coma          informe=153    codigo=153
OK  fechas_iso               informe=1391   codigo=1391
OK  fechas_espanol           informe=154    codigo=154
OK  canal_antes              informe=9      codigo=9
OK  canal_despues            informe=4      codigo=4
OK  pais_antes               informe=12     codigo=12
OK  pais_despues             informe=8      codigo=8
OK  precios_imposibles       informe=8      codigo=8
OK  noches_imposibles        informe=6      codigo=6
OK  antelaciones_negativas   informe=5      codigo=5
OK  filas_limpias            informe=1500   codigo=1500

cifras que no coinciden: ninguna
```

**Cómo se interpreta:** esto es un **test del informe**. Si alguien cambia un número a mano en el
`.md` y ya no coincide con el código, **aquí se ve**. *Un informe se verifica, no se cree.*

### 3.2 · La frase del modelo, con media ± desviación

```python
auc_cv = cross_val_score(modelo_informe, X_train, y_train, cv=cv_informe, scoring="roc_auc")
f1_cv  = cross_val_score(modelo_informe, X_train, y_train, cv=cv_informe, scoring="f1")
auc_tonto = cross_val_score(tonto_informe, X_train, y_train, cv=cv_informe, scoring="roc_auc")
```

**Resultado real:**

```text
«Nuestro modelo obtiene un AUC medio de 0.758 ± 0.025 frente a 0.500 ± 0.000 del modelo tonto,
 y un F1 de 0.660 ± 0.029 frente a 0,000.»
```

**Cómo se interpreta:** **tres reglas** en una frase:

1. **Media ± desviación**, nunca la media sola.
2. **Con el modelo tonto al lado**: `0,500 ± 0,000` es el suelo.
3. **Con la métrica nombrada** (AUC y F1, no «precisión» a secas).

### 3.3 · La ficha de reproducibilidad

**Resultado real:**

```text
FICHA DE REPRODUCIBILIDAD
=============================================
Python      : 3.12.4
pandas      : 2.2.2
scikit-learn: 1.9.1
numpy       : 2.0.0
matplotlib  : 3.9.0
seaborn     : 0.13.2
Semilla     : 42
=============================================

Orden de ejecución: Reiniciar y ejecutar todo, de arriba abajo.
Fichero de datos : datos/reservas_sucio.csv (o descarga automática)
```

**Cómo se interpreta:** con esa ficha y el cuaderno, **otra persona obtiene las mismas cifras**. Sin
las versiones, los números pueden cambiar en la tercera decimal y nadie sabría por qué.

### 3.4 · La estructura del informe (los siete apartados)

| Apartado | Qué va | De dónde sale |
|---|---|---|
| 1 · Resumen para el gerente | Máx. 5 líneas: ¿se puede confiar? ¿qué es lo más grave? | Pasos 2 y 3 |
| 2 · Tabla de defectos | ≥ 6 filas con las 8 columnas; los 3 más graves en negrita | Paso 2 |
| 3 · Antes y después | La tabla generada por el código | Paso 3 |
| 4 · *Pipeline* y *baseline* | Columnas, qué va dentro del *pipeline*, la frase con media ± desviación | Pasos 3 y 4 |
| 5 · Preguntas al cliente | ≥ 3, con lo que se hace mientras no respondan | Paso 2 |
| 6 · IA responsable | Riesgos concretos **con números** y medida aplicada | Paso 5 |
| 7 · Cómo reproducirlo | Versiones, orden de ejecución, ficheros | Final |

---

## 4 · 🔴 NIVEL AVANZADO

### 4.1 · Auditar el informe contra la rúbrica

**Resultado real:**

```text
Requisitos del nivel estándar y cuántos cumple este trabajo:
  OK  tabla de defectos con 6+ filas                (10)
  OK  preguntas al cliente (mínimo 3)               (7)
  OK  frase del baseline con media ± desviación     (1)
  OK  sección de IA responsable                     (1)
  OK  cómo reproducirlo (versiones)                 (1)
  OK  revisión con la rúbrica                       (1)

Y las comprobaciones técnicas:
  OK  el cuaderno corre de arriba abajo
  OK  limpiar_reservas no toca el original
  OK  el Pipeline se ajusta solo con train
  OK  hay DummyClassifier al lado del modelo
  OK  el test se ha usado una sola vez
```

**Cómo se interpreta:** los niveles 🟡 de la rúbrica exigen **contar**, no solo tener. Esta auditoría
convierte la rúbrica en una **lista de comprobación ejecutable**.

### 4.2 · Declarar los límites del modelo (lo que casi nadie escribe)

**Resultado real:**

```text
LÍMITES Y DECISIONES QUE HAY QUE DECLARAR AL CLIENTE:
  · AUC realista (temporal, no aleatoria): 0,737
  · cancelaciones detectadas en test: 98 de 141 (69,5 %)
  · cancelaciones que se escapan: 43 de 141 (30,5 %)
  · falsas alarmas: 53 de 159 (33,3 %)
  · reservas sin país (imputadas como ES): 112 (7,5 %)
  · precios imputados tras la limpieza: 87
  · columna recomendada NO usar: pais_origen (0,759 sin ella frente a 0,758 con ella)
```

**Cómo se interpreta:** **un informe que solo cuenta lo bueno no es un informe: es publicidad.**
Declarar el 30,5 % de cancelaciones que se escapan y el 33,3 % de falsas alarmas es lo que permite al
gerente **decidir con criterio** si le sirve el modelo.

> **El número que hay que defender en la *review*:** el AUC realista es **0,737**, no el 0,752 de la
> partición aleatoria. Decir el 0,752 sería quedarse con el número más halagüeño.

### 4.3 · Auditar el informe automáticamente (contar bien, no leer «a ojo»)

**Resultado real (con un informe diminuto de prueba):**

```text
filas de la tabla de defectos: 3
preguntas al cliente: 1
apartados del 1 al 7: 1
tiene revisión con la rúbrica: False
```

**Cómo se interpreta:** una función que **cuenta** filas de tabla y preguntas es lo mismo que hace un
revisor con la rúbrica, pero **sin cansarse**. Con el informe real se leería el fichero:

```python
with open("../informe_calidad.md", encoding="utf-8") as f:
    print(auditar_informe(f.read()))
```

### 4.4 · El resumen para el gerente, sin jerga

**Resultado real (688 caracteres, sin una sola palabra técnica):**

> «De las 1.545 reservas del fichero, 705 (el 46 %) tienen algún error y no se pueden usar tal cual
> para predecir cancelaciones. Lo más grave es que el precio viene guardado como texto, que las
> fechas están escritas de dos maneras distintas (con riesgo de confundir el día con el mes) y que
> hay 45 reservas repetidas que contarían dos veces. Además hay 4 precios imposibles, 4 de 9.999
> euros, 6 estancias de cero noches, 5 antelaciones negativas y 306 huecos. Con un proceso automático
> que ya está escrito en código, el fichero queda en 1.500 reservas utilizables, y el primer modelo
> distingue el riesgo de cancelación bastante mejor que el azar: detecta 98 de cada 141 cancelaciones
> reales.»

**Lo que se sacrifica:** la precisión en la medida del modelo. «Distingue mejor que el azar» es menos
exacto que «AUC 0,737», pero **el gerente no programa**: la versión exacta va en el apartado 4.

> **🕵️ Una corrección real que salió de este tema:** nuestro primer resumen decía «**871** de 1545
> reservas (56,4 %)». Al escribir la comprobación del ejercicio 3 se vio que el número correcto es
> **705 (45,6 %)**: el filtro contaba `directo` (311 filas **legítimas**) como defecto, y además
> fallaba con `'web intermediaria '` (con espacio final). **El error estaba en el código que contaba,
> no en los datos.** Lo arreglamos en el informe, en el cuaderno del reto y aquí — y es el mejor
> argumento posible a favor de **verificar el informe con código**.

### 4.5 · Errores frecuentes del nivel avanzado

| Error | Qué pasa | Cómo evitarlo |
|---|---|---|
| Dar solo el número más favorable | El AUC 0,752 en vez del 0,737 realista | Declarar el límite |
| Elegir a mano qué defectos mencionar | El informe se vuelve publicidad | Contar con código |
| Filtrar «lo malo» listando cadenas a mano | Un espacio invisible y el filtro falla sin avisar | Comprobar lo que **no** está en el conjunto bueno |
| No versionar las cifras | Cambian y el `.md` queda obsoleto | Generar la tabla con código |
| Informe sin riesgos | El cliente no puede decidir | Una columna de «riesgo» por defecto |

---

## 5 · Ejemplos prácticos ejecutados

| Ejemplo | Qué demuestra | Resultado real |
|---|---|---|
| `cifras_del_informe()` | 16 cifras calculadas | 1545/18/45/153/1391/154/… |
| `tabla_antes_despues()` | Tabla markdown generada | 9 filas listas para pegar |
| `CIFRAS_ESPERADAS` | Test del informe | **14 de 14 coinciden** |
| Frase del modelo | Media ± desviación | 0,758 ± 0,025 frente a 0,500 |
| Ficha de reproducibilidad | Versiones y semilla | Python 3.12.4 · pandas 2.2.2 · sklearn 1.9.1 |
| Auditoría de rúbrica | Contar requisitos | 10 defectos · 7 preguntas |
| Límites declarados | Honestidad | 43 de 141 se escapan |
| `auditar_informe()` | Revisión automatizada | 3 defectos · 1 pregunta (prueba) |
| Resumen sin jerga | Para el gerente | **705 (46 %)** en 688 caracteres |
| **Corrección real** | Verificar salva el informe | **871 → 705** (45,6 %) |

---

## 6 · Ejercicios

**Ejercicio 1 (básico).** Ejecuta `cifras_del_informe(crudo, limpia)` y comprueba que las cifras
coinciden con las del informe entregado. ¿Hay alguna que no?

**Ejercicio 2 (básico).** ¿Por qué es mejor **generar** la tabla del antes/después con código que
escribirla a mano? Da tres razones.

**Ejercicio 3 (medio).** Añade a `CIFRAS_ESPERADAS` el número de filas con al menos un defecto (705) y
comprueba que el código lo confirma.

**Ejercicio 4 (medio).** Escribe la frase del *baseline* con las cifras de **tu** ejecución. ¿Por qué
el centro no debe cambiar aunque cambies la semilla?

**Ejercicio 5 (avanzado).** Escribe `auditar_informe(ruta_md)`: lee `informe_calidad.md`, cuenta las
filas de la tabla de defectos y las preguntas al cliente, y comprueba que hay siete apartados.

**Ejercicio 6 (avanzado).** Redacta el «Resumen para el gerente» en 5 líneas **sin ninguna palabra
técnica** (nada de AUC, nulo, *outlier* ni *pipeline*) y explica qué has tenido que sacrificar.

---

## 7 · Soluciones explicadas

### Solución 1

**Resultado real:** las 16 cifras, idénticas a las del informe entregado.

**Explicación:** coinciden **porque se generaron con esta misma función**. Ese es exactamente el
punto: el informe **no se dicta**, se **deriva** del código.

### Solución 2

**Resultado real:**

```text
Escribir a mano:
   · se puede teclear mal un número
   · si cambia el dato, la tabla queda obsoleta y nadie se entera
   · no se puede comprobar

Generar con código:
   · el número es el que ha salido de verdad
   · si cambia la limpieza, la tabla se actualiza sola
   · se puede comparar con el .md (ejercicio de CIFRAS_ESPERADAS)
```

**Explicación:** las tres razones son **verificabilidad, actualización y comprobación**. Un informe a
mano se convierte en una copia que puede mentir sin que nadie lo sepa.

### Solución 3

**Resultado real:**

```text
filas con al menos un defecto: 705 de 1545 (45.6 %)
el informe dice 705 (45,6 %) -> coincide
```

**Explicación:** se comprueban **705 filas**. Y la forma robusta de contarlas es preguntar **qué NO
está en el conjunto de formas buenas** (`~isin(["agencia", "directo", "empresa",
"web_intermediaria"])`) en vez de listar las malas a mano: con `'web intermediaria '` (espacio final)
un filtro literal **falla en silencio** y da un número equivocado, que es justo lo que nos pasó con
las 871.

### Solución 4

**Resultado real:**

```text
«Nuestro modelo obtiene un AUC medio de 0.758 ± 0.025 frente a 0.500 ± 0.000 del modelo tonto.»
```

**Explicación:** el **centro (la media) no cambia** al cambiar la semilla, porque es una propiedad de
los datos. Lo que cambia es la **tercera decimal**, porque cambia qué filas caen en cada trozo de la
validación cruzada. Por eso se da **media ± desviación**: la desviación ya cuenta ese baile.

### Solución 5

**Resultado real (con un informe diminuto):**

```text
filas de la tabla de defectos: 3
preguntas al cliente: 1
apartados del 1 al 7: 1
tiene revisión con la rúbrica: False
```

**Explicación:** contar filas de una tabla markdown es sencillo con una expresión regular
(`^\|\s*\d+\s*\|` para las filas numeradas). Es la versión automatizada de lo que hace el revisor con
la rúbrica, y sirve para **comprobar antes de entregar** que no falta ningún apartado.

### Solución 6

**Resultado real:** el resumen de **688 caracteres**, con **705 (46 %)** y sin ninguna palabra técnica.

**Explicación:** lo que se sacrifica es **precisión en la medida del modelo**. «Distingue bastante
mejor que el azar» no es lo mismo que «AUC 0,737», pero da la información que el gerente necesita
para decidir. **La versión exacta va en el apartado 4**, para quien la quiera.

---

## 8 · Resumen de los conceptos fundamentales

1. **Dos documentos, dos públicos**: el **informe** para el gerente (que no programa) y el **README**
   para otra persona técnica (que quiere repetirlo).
2. **Cada cifra del informe sale del código**, nunca se copia a mano. `cifras_del_informe()` produce
   las **16 cifras** del informe.
3. **La tabla del antes/después se genera con código** (`tabla_antes_despues()`): no se teclea mal y
   se actualiza sola.
4. **Un informe se verifica**: `CIFRAS_ESPERADAS` compara el `.md` con el código — **14 de 14 OK** —
   y **falla si alguien cambia un número a mano**.
5. **Cada defecto necesita seis datos**: qué es, dónde, cuántas filas, cómo se detectó, causa
   probable, tratamiento **y su riesgo**.
6. **La frase del modelo siempre con media ± desviación** y **siempre con el modelo tonto al lado**:
   `0,758 ± 0,025` frente a `0,500 ± 0,000`.
7. **Hay que declarar los límites**: 43 de 141 cancelaciones se escapan (30,5 %), 53 falsas alarmas
   (33,3 %), 112 reservas sin país imputadas como `ES`, y la estimación realista es **0,737**.
8. **La ficha de reproducibilidad** (Python 3.12.4, pandas 2.2.2, scikit-learn 1.9.1, semilla 42,
   orden de ejecución) es lo que permite obtener **las mismas cifras**.
9. **Un informe que solo cuenta lo bueno es publicidad.** Los límites y los riesgos van escritos.
10. **Verificar con código salva el informe**: nuestro «871 (56,4 %)» era falso y el código lo
    demostró — **705 (45,6 %)**. El error no estaba en los datos, estaba en el filtro.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06 · Tema 09 de 09*
