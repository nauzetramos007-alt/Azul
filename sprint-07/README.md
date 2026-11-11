# Sprint 07 · ML supervisado: regresión y clasificación · Equipo AZUL

**Equipo:** AZUL — **Nauzet** y **Juanjo**
**Sprint:** S07 · ML supervisado: regresión y clasificación
**Reto:** «Precio y cancelación» (TurisData Canarias)
**Pregunta guía:** ¿podemos predecir el precio de una noche y la cancelación de una reserva?
**Nivel al que hemos llegado:** 🟢 mínimo · 🟡 estándar · **🔴 extras** (segundo modelo de clasificación, remuestreo solo en *train* y **análisis orientativo** de *overbooking*)

Los dos integrantes trabajamos **conjuntamente** todo el sprint: las decisiones de variables, las hipótesis de coste, el umbral y las conclusiones son del equipo. Los roles solo reparten **quién vigila qué** y aplican la regla «quien no escribe una parte, la revisa».

---

## Qué hay en esta carpeta

| Fichero | Qué es |
|---|---|
| [`reto_S07.ipynb`](reto_S07.ipynb) | **El cuaderno del reto.** 112 celdas (43 de código) con las dos herramientas completas: precio (**3 modelos** en la comparación principal: baseline, lineal e interacciones, más el ejercicio complementario de Ridge y Lasso) y cancelación (**3 modelos**: baseline, logística y k-NN, más los tratamientos de desbalanceo), curvas ROC/PR, umbral por coste, sensibilidad, economía y comprobaciones. **Ejecutado de arriba abajo: 0 errores, 12 gráficos.** |
| [`informe_modelado.md`](informe_modelado.md) | **El informe para el gerente, en 2–3 páginas.** Qué funciona, cuánto cuesta cada error en euros, umbral elegido, sensibilidad, *overbooking* como análisis orientativo, IA responsable, límites y **revisión con la rúbrica**. |
| [`informe_modelado.pdf`](informe_modelado.md) | **El informe para el gerente, en 2–3 páginas.** Qué funciona, cuánto cuesta cada error en euros, umbral elegido, sensibilidad, *overbooking* como análisis orientativo, IA responsable, límites y **revisión con la rúbrica**.

| `README.md` | Este fichero: cómo ejecutar, versiones, quién hizo qué y uso de la IA. |
| [`autoevaluacion_nauzet.md`](autoevaluacion_nauzet.md) | Autoevaluación **y coevaluación** de Nauzet, las dos completas (la coevaluación se hace sobre los entregables ya cerrados, con la rúbrica delante). |
| [`autoevaluacion_juanjo.md`](autoevaluacion_juanjo.md) | Autoevaluación **y coevaluación** de Juanjo, las dos completas (misma base de revisión cruzada). |
| `data/reservas_turisdata.csv` | Los datos del cliente, **sin modificar** (ver más abajo dónde va). |

---

## Cómo ejecutarlo (reproducibilidad)

1. Abrir `reto_S07.ipynb` en **Google Colab** (o en local con Jupyter).
2. **Entorno de ejecución → Reiniciar y ejecutar todo**.
3. Esperar a que termine. **No hace falta ejecutar celdas sueltas**: el cuaderno está pensado para ejecutarse **de arriba abajo**, en orden. Cada celda usa nombres que crean las anteriores.

**Orden exacto de ejecución:** es el del cuaderno, sin saltos. Los bloques son 0 · preparación y variables → 1 · hipótesis de coste → 2 · precio (2.1–2.11) → 3 · cancelación (3.1–3.12) → 4 · euros (4.1–4.4) → 5 · cierre. **El bloque 3 es el único que exige orden estricto dentro de sí mismo**: el umbral se elige en **3.7** *antes* de abrir el test en **3.8**.

**Datos.** La primera celda usa la función `dato("reservas_turisdata.csv")` del material del curso, con una búsqueda ampliada: mira en `datos/`, **`data/`**, `../datos/`, `../data/`, `../../datos/` y `../../data/` y lo usa si ya está; si no lo encuentra, **lo descarga** de
`https://raw.githubusercontent.com/cCoolBoox/IFCD107-alumnado/main/datos/reservas_turisdata.csv`.
Así funciona igual en Colab (descarga) que en local (usa el CSV de `data/`). **El CSV nunca se edita a mano**: la imputación del 2,3 % de `pais_origen` va dentro del `Pipeline`.

**Dónde va el CSV en el repositorio:** en `data/reservas_turisdata.csv`, en la **raíz** del repositorio del equipo (no dentro de `sprint-07/`, como pide la tabla de entrega si aún no está). El cuaderno lo encuentra desde `sprint-07/` por la ruta `../data/`.

## Versiones

Las de la ejecución de referencia (salen de la celda **5.3** del cuaderno):

```text
Python 3.12.4 · pandas 2.2.2 · numpy 2.0.0 · scikit-learn 1.9.1 · matplotlib 3.9.0 · seaborn 0.13.2
```

En Colab saldrán otras versiones y **eso es normal**: los números pueden variar en la tercera cifra decimal. Todo el cuaderno fija **`SEMILLA = 42`**, las particiones usan `random_state=SEMILLA` y la validación cruzada `StratifiedKFold(5, shuffle=True, random_state=42)`.

**De qué celda sale cada cifra del informe:**

| Cifra del informe | Celda del cuaderno |
|---|---|
| `(6000, 20)`, 138 nulos, periodo de fechas | 0.2 |
| Lista de variables usadas y excluidas | 0.3 |
| Precio medio 102,87 €, 5,52 noches, `COSTE_FN` = 284 € y `COSTE_FP` = 103 € | 1.1 y 1.2 |
| MAE 25,564 / 7,239 / 6,758 € y R² −0,002 / 0,915 / 0,928 | 2.3 |
| Coeficientes (67,27 € base · +101,18 suite · +22,41 temporada) | 2.4 |
| R² de validación cruzada (0,926 ± 0,005 / 0,934 ± 0,003) | 2.6 |
| Tabla de grados del polinomio (4 / 14 / 34 / 10 columnas) | 2.7 |
| Ridge y Lasso (7,120 / 6,808 €; 46 de 629 columnas) | 2.8 |
| Comprobación de fuga (7,2388 vs 7,2448 €; correlación −0,07) | 2.9 |
| 45,9 % de cancelaciones, 551 en *test* | 3.1 y 3.2 |
| Baseline: 54,1 % de exactitud y 0 % de recall | 3.3 |
| AUC 0,746 · AP 0,729 | 3.6 |
| **Umbral 0,25** elegido con validación cruzada sobre *train* | 3.7 |
| Costes en *test* 156.484 / 78.439 / 58.331 € y ahorro 98.153 € (63 %) | 3.8 |
| Menú de umbrales y comparación con el F1 | 3.9 |
| Sensibilidad: 6 hipótesis y umbral 0,15–0,50 | 3.10 |
| k-NN (k=101): AUC 0,726 · coste 59.474 € | 3.11 |
| Desbalanceo: 58.331 / 57.769 / 57.304 € y escenario raro del 7,8 % | 3.12 |
| Desglose en euros (12.496 € de FN + 45.835 € de FP) y contexto de ingresos | 4.1 |
| Ahorro por temporada (55.930 € en alta y 42.223 € en baja) | 4.2 |
| Colchón de *overbooking* (+422 noches) y extrapolación anual (245.382 €/año) | 4.3 |
| Falsas alarmas por canal (84,7 % / 48,8 %) y por país | 4.4 |
| Tabla de mando, versiones y 17 comprobaciones | 5.1, 5.3 y 5.4 |

---

## Quién hizo qué

Las dos personas hacemos **todo el trabajo del sprint de forma conjunta**: los costes, la elección de variables, el umbral y las conclusiones se deciden en pareja. Lo que cambia es **quién escribe primero cada parte y quién la revisa**:

| Tarea | Escribe | Revisa con la rúbrica |
|---|---|---|
| Preparación, EDA y lista de variables sin fuga (bloque 0) | Nauzet | Juanjo |
| Hipótesis de coste `COSTE_FN` / `COSTE_FP` y su sensibilidad (bloque 1) | Juanjo | Nauzet |
| Regresión del precio: baseline, lineal, polinómica, Ridge y Lasso (bloque 2) | Nauzet | Juanjo |
| Clasificación: logística, ROC/PR, umbral por coste, k-NN y desbalanceo (bloque 3) | Juanjo | Nauzet |
| Análisis económico, *overbooking* e IA responsable con datos (bloque 4) | Nauzet | Juanjo |
| `informe_modelado.md` | Nauzet | Juanjo |
| `README.md`, versiones y reproducibilidad | Juanjo | Nauzet |
| Autoevaluaciones | cada uno la suya | se leen entre los dos |

**Roles del sprint:** **Nauzet** = Scrum Master (tiempos, tablero y que el cuaderno se entregue completo) · **Juanjo** = responsable técnico (corrección, reproducibilidad y que las cifras coincidan). Los roles **no** separan el trabajo: los dos programamos, revisamos y decidimos.

---

## Uso de la IA (declaración)

**Qué le pedimos a la IA.**

1. Explicar conceptos para las celdas de texto: diferencia entre MAE y RMSE en euros, qué significa un *odds ratio*, cómo leer una curva PR frente a una ROC y por qué el F1 no sirve cuando los errores cuestan distinto.
2. Ayuda para **estructurar** el cuaderno por bloques (0 a 5) y para redactar el informe **a partir de cifras ya calculadas**.
3. Revisar la redacción del resumen para el gerente y marcar lo que fuera demasiado técnico.

**Qué comprobamos (y cómo).** **Todas** las cifras del cuaderno y del informe se **ejecutaron** en el propio cuaderno (43 celdas de código, *Restart & Run all*, **0 errores**) y se contrastaron con los valores que el material del curso da como esperados (6000 × 20, 102,87 €/noche, 5,52 noches, tabla 25,564 / 7,239 / 6,758 €, umbral 0,25, costes 156.484 / 78.439 / 58.331 €, AUC 0,746, AP 0,729, y la tabla de sensibilidad 0,25 / 0,15 / 0,15 / 0,40): **coinciden**. Además, la celda 5.4 ejecuta **17 comprobaciones automáticas** (fuga, particiones disjuntas, test no usado para el umbral, matriz que suma, remuestreo solo en *train*…) y las pasa todas.

**Qué corregimos de la IA (fallos concretos, no genéricos).**

1. **Fallo de código:** el primer intento de generar el cuaderno daba `SyntaxError` porque el *docstring* de la función `dato()` (comillas triples) cerraba la cadena que lo contenía. Se corrigió y se volvió a ejecutar todo.
2. **Cifra mal afirmada en el borrador:** la primera redacción decía que el error del precio era «parecido en los cuatro tipos de habitación». Al ejecutar los residuos por tipo salió **5,40 € en estándar y 14,58 € en suite**. La afirmación era falsa: se reescribió el apartado 2.5 del cuaderno y el informe para decir que el error **crece con el precio** en euros y es homogéneo solo en porcentaje (7–9 %). **El error estaba en el texto, no en los datos.**
3. **k-NN descrito «de memoria»:** el borrador hablaba de k ≈ 61 y de una precisión del 47 %. En nuestra ejecución la validación cruzada elige **k = 101** y la precisión real es **50,7 %**. Se sustituyeron las cifras por las medidas.
4. **Extrapolación anual mal calculada:** el primer borrador decía que el colchón de *overbooking* era «del orden del centenar de noches al año»; la cuenta real (test de 1200 reservas × factor 2,5 a 3000 reservas/año) da **1.055 noches/año**. Se corrigió en el cuaderno y en el informe.
5. **Umbral y costes: son nuestros, no de la IA.** `COSTE_FN = 284 €` sale de `0,5 × 5,52 noches × 102,87 €` y `COSTE_FP = 103 €` de una noche al precio medio: las dos cuentas están escritas en la celda 1.2 y **se pueden discutir con el cliente**. El umbral **no lo eligió la IA**: sale del barrido de 19 umbrales minimizando `FN × 284 + FP × 103` con validación cruzada sobre *train* (celda 3.7).

---

## Resultados principales, en una frase

> «El modelo de precio se equivoca de media en **6,76 € por noche** (R² 0,928) sobre un precio medio de 103 €: un **7 %**. El aviso de cancelación, con un umbral de **0,25** elegido con nuestros costes (284 € por cancelación no vista y 103 € por falsa alarma), baja el coste esperado de **156.484 € a 58.331 € en 1200 reservas**: un **ahorro del 63 %**. Cuesta mucha falsa alarma (445) y deja escapar pocas cancelaciones (44): es exactamente la prudencia que piden esos costes.»

> Y una precisión que no queremos perder: **recomendamos avisar, no sobrevender**. El margen de *overbooking* que calculamos es un agregado orientativo; sin disponibilidad por fecha de llegada no es una instrucción operativa.

**Los cinco números que hay que recordar:**

| Qué | Cifra | Dónde |
|---|---|---|
| Error del precio (MAE) | **6,76 €/noche** (lineal: 7,24 €) · R² **0,928** | 2.3 |
| Cancelaciones no vistas: coste unitario | **284 €** (hipótesis del equipo, con su razón) | 1.2 |
| Falsas alarmas: coste unitario | **103 €** (hipótesis del equipo, con su razón) | 1.2 |
| Umbral elegido (minimiza coste, con CV sobre *train*) | **0,25** (frente al 0,5 de manual) | 3.7 |
| Ahorro en el *test* | **98.153 € (62,7 %)** · ≈**245.000 €/año** de orden de magnitud | 3.8 y 4.3 |

**Límites que decimos en voz alta:** los datos son **sintéticos** y de **un solo hotel**; los costes son **hipótesis nuestras**; si el hotel actúa sobre los avisos, el comportamiento del cliente cambia y **hay que reentrenar**; la partición es aleatoria (el reto la pide así), no temporal; el umbral es único aunque realojar en agosto no cuesta lo mismo que en enero. Y una más, del *overbooking*: el margen de noches que damos (**+422 agregadas con 0,25; +928 con 0,50**) está **agregado sobre todo el test**, así que **no autoriza a sobrevender**: haría falta la disponibilidad real por fecha de llegada. Por eso la recomendación entregada es **avisar**, no sobrevender.

**Recuento de modelos (límite de la rúbrica).** En el precio, la **comparación principal son 3** (referencia, lineal e interacciones) y Ridge/Lasso es un **ejercicio complementario** con otras variables que no compite ni decide. En la cancelación, la **comparación principal son 3** (referencia, logística y k-NN) y los tratamientos de desbalanceo no son modelos nuevos, sino la misma logística con pesos o submuestreo.

---

## Antes de entregar (comprobado)

- [x] El cuaderno corre con *Reiniciar y ejecutar todo*: **112 celdas, 43 de código, 0 errores, 12 gráficos**
- [x] **Sin fuga:** solo variables conocidas al reservar; `cancelada` **no** se usa para el precio y se documenta con números (2.9)
- [x] Precio con **baseline** y **MAE/RMSE en euros** + **R²**; mejora con polinómica/interacciones y anexo Ridge/Lasso
- [x] Cancelación con **baseline**, regresión logística, **matriz de confusión**, **ROC/PR con AUC y AP**
- [x] **`COSTE_FN` y `COSTE_FP`** escritos como variables, cada uno con su frase de razón (1.2)
- [x] **Umbral elegido con validación cruzada sobre *train***; **el test se usó una sola vez** (3.8)
- [x] **Análisis de sensibilidad** con 6 hipótesis de coste (3.10)
- [x] **Segundo modelo de clasificación** (k-NN) comparado y **remuestreo solo en *train*** (3.11 y 3.12) — nivel 🔴
- [x] **Análisis orientativo de *overbooking***: colchón neto agregado de noches, umbrales 0,50–0,60 separados del umbral de aviso (0,25) y aviso explícito de que **sin disponibilidad por fecha de llegada no se recomienda sobreventa operativa** (4.3)
- [x] **Límite de 3 modelos por problema respetado**: comparación principal de 3 en precio (2.3) y 3 en cancelación (4.2); Ridge y Lasso van aparte, como ejercicio complementario de `S07_02` (2.8)
- [x] **IA responsable** con riesgos medidos con datos: falsas alarmas por canal y por país (4.4)
- [x] Informe **condensado a 2–3 páginas** (1.864 palabras) con euros, límites y sección **«Revisión con la rúbrica»** rellena
- [x] **README** con `SEMILLA = 42`, versiones, orden de ejecución, quién hizo qué y uso de la IA
- [x] **17 comprobaciones automáticas** superadas (celda 5.4)
- [x] **Autoevaluaciones y coevaluaciones completas** de las dos personas, con los cuatro criterios puntuados y justificados

**Lo que no depende de los ficheros y todavía no se ha hecho** (se dice como es, sin dejarlo en blanco):

| Actividad | Situación real |
|---|---|
| **Commit y push** a `sprint-07/` | Aún no se ha hecho: los cinco ficheros están terminados y comprobados en local, y la subida la hará cada persona con su cuenta de GitHub. Mientras falte, **Reproducibilidad se puntúa en 3, no en 4**. |
| ***Review*** y ***retro*** en el aula (jueves 12/11) | La sesión aún no se ha celebrado. La **coevaluación ya está hecha** en las dos hojas, sobre los entregables cerrados y con la rúbrica delante. Si la sesión aporta algo nuevo, se añade a la misma hoja. |
| **Test de M3 (parte 1)** | Actividad individual de aula, el miércoles 11/11; no forma parte de estos ficheros. |

---

## Estructura del repositorio del equipo

```text
repositorio-del-equipo/
├── data/
│   └── reservas_turisdata.csv        ← los datos, sin modificar
└── sprint-07/
    ├── README.md                     ← este fichero
    ├── informe_modelado.md
    ├── reto_S07.ipynb
    ├── autoevaluacion_nauzet.md
    └── autoevaluacion_juanjo.md
```
