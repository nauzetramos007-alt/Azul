# Sprint 06 · Datos listos para modelar · Equipo AZUL

**Equipo:** AZUL — **Nauzet** y **Juanjo**
**Sprint:** S06 · Datos listos para modelar
**Reto:** «Datos sucios, cliente impaciente» (TurisData Canarias)
**Pregunta guía:** ¿están los datos en condiciones de entrenar un modelo fiable?
**Nivel al que hemos llegado:** 🟡 estándar + 🔴 extras (10 defectos, partición temporal y prueba de fuga de datos)

---

## Qué hay en esta carpeta

| Fichero | Qué es |
|---|---|
| `reto_S06.ipynb` | **El cuaderno del reto.** Inventario de defectos, `limpiar_reservas`, partición *train*/*test*, `Pipeline`, *baseline*, validación cruzada, fuga de datos y partición temporal. 34 celdas (25 de código) |
| `informe_calidad.md` | **El informe para el gerente.** 10 defectos con causa, tratamiento y riesgo; antes/después; *pipeline* y *baseline*; 7 preguntas al cliente; IA responsable; cómo reproducirlo; revisión con la rúbrica |
| `README.md` | Este fichero: cómo ejecutar, versiones, quién hizo qué y uso de la IA |
| `autoevaluacion_nauzet.md` | Autoevaluación y coevaluación de Nauzet |
| `autoevaluacion_juanjo.md` | Autoevaluación y coevaluación de Juanjo |
| `datos/reservas_sucio.csv` | Los datos del cliente, **sin modificar** (toda corrección va en el código) |
| `niveles/` | **Material completo del sprint en tres niveles** (BÁSICO · MEDIO · AVANZADO): 9 temas + un cuaderno de práctica. Empieza por [`niveles/00_indice.md`](niveles/00_indice.md) |

## Material en tres niveles (carpeta `niveles/`)

Todo el contenido del sprint desarrollado en **tres niveles obligatorios**, con teoría, código
ejecutable, resultados reales, ejercicios y soluciones explicadas:

| # | Tema | Documento |
|---|---|---|
| 01 | pandas y EDA | [`01_pandas_y_EDA.md`](niveles/01_pandas_y_EDA.md) |
| 02 | Limpieza y control de calidad | [`02_limpieza_de_datos.md`](niveles/02_limpieza_de_datos.md) |
| 03 | Escalado y codificación | [`03_escalado_y_codificacion.md`](niveles/03_escalado_y_codificacion.md) |
| 04 | `ColumnTransformer` y `Pipeline` | [`04_column_transformer_y_pipeline.md`](niveles/04_column_transformer_y_pipeline.md) |
| 05 | Separación *train* / *test* | [`05_separacion_train_test.md`](niveles/05_separacion_train_test.md) |
| 06 | *Baseline* y modelos | [`06_baseline_y_modelos.md`](niveles/06_baseline_y_modelos.md) |
| 07 | Métricas y validación cruzada | [`07_metricas_y_validacion_cruzada.md`](niveles/07_metricas_y_validacion_cruzada.md) |
| 08 | Fuga de datos | [`08_fuga_de_datos.md`](niveles/08_fuga_de_datos.md) |
| 09 | Informe y documentación | [`09_informe_y_documentacion.md`](niveles/09_informe_y_documentacion.md) |

**Cuaderno de práctica:** [`niveles/cuaderno_3niveles.ipynb`](niveles/cuaderno_3niveles.ipynb) —
**212 celdas, 158 de código, todas ejecutadas, 0 errores**. Se ejecuta igual que el del reto
(*Reiniciar y ejecutar todo*).

Cada tema tiene: 1 · teoría · 2 · 🟢 básico · 3 · 🟡 medio · 4 · 🔴 avanzado · 5 · ejemplos
ejecutados · 6 · ejercicios · 7 · soluciones explicadas · 8 · resumen y errores frecuentes.

## Cómo ejecutarlo

1. Abrir `reto_S06.ipynb` en **Google Colab** (o en local con Jupyter).
2. **Entorno de ejecución → Reiniciar y ejecutar todo**.
3. Esperar a que termine. **No hace falta ejecutar celdas sueltas**: el cuaderno está pensado
   para ejecutarse **de arriba abajo**, en orden. Cada celda usa nombres que crean las anteriores.

**Datos:** la primera celda usa la función `dato("reservas_sucio.csv")`, que:
- busca el fichero en `datos/`, `../datos/` o `../../datos/` y lo usa si ya está;
- si no está, **lo descarga** de
  `https://raw.githubusercontent.com/cCoolBoox/IFCD107-alumnado/main/datos/reservas_sucio.csv`
  y lo guarda en `datos/`.

Por eso el cuaderno funciona igual en Colab (descarga) que en local (usa `datos/reservas_sucio.csv`).
**El CSV nunca se edita a mano.**

## Versiones

Las de la ejecución de referencia (salen de la última celda del cuaderno):

```text
Python 3.12.4 · pandas 2.2.2 · scikit-learn 1.9.1 · numpy 2.0.0 · matplotlib 3.9.0 · seaborn 0.13.2
```

En Colab saldrán otras versiones y **eso es normal**: los números pueden variar en la tercera
cifra decimal. Todo el cuaderno fija `SEMILLA = 42`.

## Quién hizo qué

| Tarea | Escribe | Revisa |
|---|---|---|
| Inventario de defectos (Paso 2) | Nauzet | Juanjo |
| Función `limpiar_reservas` y partición *train*/*test* (Paso 3) | Juanjo | Nauzet |
| `Pipeline`, *baseline* y validación cruzada (Paso 4) | Juanjo | Nauzet |
| Informe `informe_calidad.md` | Nauzet | Juanjo |
| `README.md` y autoevaluaciones | Juanjo | Nauzet |

**Roles del sprint:** **Nauzet** = Scrum Master (tiempos y tablero) · **Juanjo** = responsable
técnico (corrección y que se pueda repetir). Los dos hacemos todo el trabajo; los roles solo
reparten quién vigila qué. Regla que seguimos: **quien no escribe una parte, la revisa**.

## Uso de la IA (declaración)

- **Qué le pedimos:** explicar `fillna`, `drop_duplicates`, `to_datetime`, `SimpleImputer`,
  `ColumnTransformer` y `cross_val_score`; montar la estructura del cuaderno; y redactar el
  informe a partir de cifras ya calculadas.
- **Qué revisamos:** **todas** las cifras se ejecutaron en el cuaderno (34 celdas, 0 errores) y
  se compararon con los valores que el material del curso da como esperados.
- **Qué cambiamos y qué fallo detectamos:**
  1. Descartamos calcular medianas **antes** de partir los datos: eso es **fuga de datos**. Todo
     el aprendizaje quedó **dentro** del `Pipeline`.
  2. Comprobamos que el rango de precio 20–1000 € **no anula precios válidos**, porque el total
     de imposibles salió exactamente **14** (8 precios + 6 noches).
  3. Fallo concreto de la IA: el primer intento de generar el cuaderno dio un `SyntaxError`
     porque el *docstring* de `dato()` (comillas triples) cerraba la cadena que lo contenía. Se
     corrigió y se volvió a ejecutar todo.
  4. **Corrección de una cifra del informe:** nuestro primer resumen decía «871 de 1545 filas
     (56,4 %) con algún defecto». Al escribir la comprobación automática del Tema 09 se vio que el
     número correcto es **705 (45,6 %)**: el filtro contaba `directo` (311 filas legítimas) como
     defecto y fallaba con `'web intermediaria '` (espacio final). Se corrigió en el informe, en el
     cuaderno y en todo el material. **El error estaba en el código que contaba, no en los datos.**

## El resultado, en una frase

> «Nuestro modelo obtiene un **AUC medio de 0,758 ± 0,025** frente a **0,500 ± 0,000** del
> modelo tonto, y un **F1 de 0,660 ± 0,029** frente a **0,000**. En el *test* (que se toca una
> sola vez) el AUC es **0,752**, y con partición temporal (más realista) **0,737**. Es decir:
> **ordena mucho mejor que el azar y sirve para priorizar a quién llamar**, pero no es una bola
> de cristal.»

**Límites que hay que decirle al cliente:**

- Acierta ~69 % de las cancelaciones en *test* y se le escapan 43 de 141.
- La estimación realista es **0,74** (temporal), no 0,76 (aleatoria).
- **Recomendamos no usar `pais_origen`**: no aporta precisión (0,759 ± 0,026 sin ella frente a
  0,758 ± 0,025 con ella) y sí aporta riesgo de trato desigual por nacionalidad.
- Las 112 reservas sin país (7,5 %) se imputan con `ES`, el valor más frecuente: es información
  inventada que hay que tener en cuenta.

## Antes de entregar (comprobado)

- [x] El cuaderno corre con *Reiniciar y ejecutar todo*: **34 celdas, 25 de código, 0 errores**
- [x] `limpiar_reservas` es una sola función con *docstring* que devuelve tabla y resumen
- [x] `crudo` no se modifica: `(1545, 18)` antes y después de llamar a la función
- [x] El `Pipeline` se ajusta **solo con *train*** (la imputación y el escalado van dentro)
- [x] Hay `DummyClassifier` y regresión logística comparados con validación cruzada, con media ± desviación
- [x] El informe recoge **10 defectos** con causa probable y tratamiento, y los 3 más graves destacados
- [x] Hay **7 preguntas** al cliente con lo que se hace mientras tanto
- [x] IA responsable respondida con números del dataset y con una medida aplicada y evaluada
- [x] Sección «Revisión con la rúbrica» rellena en el informe
- [ ] Subido a `sprint-06/` del repositorio del equipo (commit de cada persona)
- [ ] Review y retro hechas en clase
