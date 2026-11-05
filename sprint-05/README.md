# Solución · Sprint 05 · «¿La ocupación depende de esto?» · Equipo AZUL

**Sprint 05 · Matemáticas y estadística en código** · IFCD107
**Equipo:** AZUL · **Integrantes:** Nauzet y Juanjo
**Metodología:** Agile / Scrum · trabajo por sprints, responsabilidades rotatorias
**Cliente del reto:** TurisData Canarias (datos sintéticos de un alojamiento, 1096 días)

---

## 0 · Cómo leer esta entrega (importante, antes que nada)

Este documento distingue **tres cosas que no son lo mismo**:

1. **Lo que está hecho y comprobado.** El cuaderno, la base de datos y el análisis existen, se ejecutan y
   los cuatro puntos de control oficiales están en verde. Las comprobaciones están detalladas en el
   [apartado 8](#8--comprobaciones-realizadas-y-su-resultado) y se pueden repetir con los comandos indicados.
2. **Lo que ha ejecutado el sistema.** El trabajo técnico de esta carpeta (código, ejecución, redacción de los
   documentos) se ha realizado con **asistencia de IA** a petición del equipo. Dónde exactamente, y qué hay que
   verificar, está en el [apartado 9](#9--uso-de-ia-qué-se-pidió-qué-se-comprobó-y-qué-se-cambió).
3. **Lo que queda pendiente de validación personal de Nauzet y Juanjo.** Está listado, sin adornos, en el
   [apartado 10](#10--pendiente-de-validación-por-nauzet-y-juanjo). **No se afirma en ningún sitio que esa
   validación ya haya ocurrido.**

> **Regla de honestidad de este README:** aquí no se inventan reuniones, revisiones ni opiniones personales.
> Si algo no ha pasado, aparece como pendiente.

---

## 1 · Objetivo del Sprint 05

El sprint trabaja tres ideas matemáticas **en código**: el cálculo con arrays de NumPy, el **descenso del
gradiente** para entrenar una regresión lineal desde cero y la **estadística** que permite decir *cuánto* y
*con qué seguridad*.

El reto que las integra es el de TurisData: al dueño le han dicho *«cuando hace calor se llena menos»* y
*«los festivos llenan»*, y antes de tocar personal y precios quiere saber **cuánto** cambia la ocupación diaria
con la temperatura y con los festivos, y **con qué seguridad** se puede afirmar.

**Objetivo concreto de esta entrega:**

- Un **cuaderno** (`S05_07_reto_ocupacion.ipynb`) que carga los datos en SQLite, los explora, ajusta la regresión
  con descenso del gradiente programado a mano, la compara con `statsmodels`, mide la seguridad del resultado y
  responde al cliente en 150 palabras.
- Una **base de datos** (`turisdata_reto.db`) con la tabla `ocupacion_diaria` (1096 filas) y su índice.
- La **documentación de equipo** (este README) y **una hoja de autoevaluación y coevaluación por persona**.

**Niveles del reto y hasta dónde se ha llegado:** 🟢 mínimo ✔ · 🟡 estándar ✔ · 🔴 extra ✔ *(detalle en el apartado 7)*.

---

## 2 · Integrantes y organización del equipo

| Integrante | Papel en el sprint |
|---|---|
| **Nauzet** | Desarrollo y análisis · revisión cruzada del trabajo de Juanjo |
| **Juanjo** | Análisis estadístico y documentación · revisión cruzada del trabajo de Nauzet |

**Organización:** el equipo AZUL trabaja por sprints con **responsabilidades rotatorias**. Ninguna persona tiene
asignada de forma permanente la programación ni la documentación: cada bloque de trabajo tiene un **responsable
principal** y un **revisor distinto**, de forma que **nadie valida lo que ha escrito** (que es exactamente lo que
pide la rúbrica en el criterio «Revisión y autoevaluación»).

La rotación aplicada al reparto de tareas de este sprint está en el apartado 3.

---

## 3 · Tareas realizadas e intercambio de responsabilidades

La tabla siguiente es el **reparto de responsabilidades registrado para el Sprint 05**. La columna «Estado»
indica, con honestidad, en qué punto está cada tarea: lo que ya está hecho y comprobado técnicamente, y lo que
necesita la validación de la persona responsable.

| # | Tarea | Responsable principal | Revisor cruzado | Estado |
|---|---|---|---|---|
| 1 | Estudio del material oficial (README, teoría, cuadernos, reto, rúbrica y los seis pasos) | Nauzet | Juanjo | Hecho · pendiente de lectura propia de Juanjo |
| 2 | Pasos 1 y 2: base de datos SQLite, índice, lectura con SQL y análisis exploratorio | Nauzet | Juanjo | Hecho y comprobado técnicamente |
| 3 | Paso 3: `gradiente_mse` y `entrenar`; modelo simple y modelo con control | Juanjo | Nauzet | Hecho y comprobado técnicamente · **Nauzet debe poder explicar las dos funciones línea a línea** |
| 4 | Paso 4: contraste con `statsmodels` y tabla `comparacion` | Nauzet | Juanjo | Hecho y comprobado técnicamente |
| 5 | Paso 5: p-valor, intervalo de confianza, tamaño del efecto y su interpretación | Juanjo | Nauzet | Hecho y comprobado técnicamente · interpretación pendiente de validar por Nauzet |
| 6 | Extras: comparación de tasas de aprendizaje y correlación frente a causalidad | Nauzet | Juanjo | Hecho y comprobado técnicamente |
| 7 | Paso 6: respuesta al cliente (≤ 150 palabras) y recuento | Juanjo | Nauzet | Redactada y medida (147 palabras) · **pendiente de lectura crítica de Nauzet** |
| 8 | Documentación (README) y hojas de autoevaluación y coevaluación | Ambos, por separado | — | README hecho · hojas **rellenadas en su parte objetiva, con las reflexiones personales pendientes** |
| 9 | Subida a GitHub en `sprint-05/` con *commits* de personas distintas | Ambos | — | **Pendiente** (no se puede hacer desde aquí) |
| 10 | Review y retrospectiva del sprint | Ambos | — | **Pendiente** (se hace de palabra, no se sube) |

**Cómo se ha aplicado el intercambio (responsabilidades alternas):**

- **Nauzet** ha llevado el **desarrollo y la verificación** (base de datos, comparación con la librería, extras)
  y **Juanjo** ha llevado el **análisis estadístico y la documentación** (gradiente, interpretación, respuesta al
  cliente). Después **cada uno revisa lo del otro**: Juanjo revisa la base de datos y la comparación; Nauzet revisa
  las funciones del gradiente y la interpretación estadística.
- Los papeles se intercambian respecto al sprint anterior en los bloques 3 y 4, y en el bloque 5-7 respecto al
  bloque 1-2, de forma que **las dos personas programan y las dos documentan**.
- **Todas las tareas técnicas del listado las ha ejecutado el sistema con asistencia de IA** a petición del
  equipo; por eso los estados dicen «hecho y comprobado técnicamente» y no «hecho por Nauzet/Juanjo». Lo que
  convierte la tarea en trabajo del equipo es la **validación del apartado 10**, y esa está pendiente.

---

## 4 · Tecnologías utilizadas

| Herramienta | Para qué |
|---|---|
| **Python 3.11.15** | Lenguaje de todo el cuaderno |
| **NumPy 2.4.3** | Arrays, vectorización, `@` (producto de matrices) y el descenso del gradiente |
| **pandas 3.0.6** | DataFrames, `describe`, `groupby`, `get_dummies`, `read_sql_query`, `to_sql` |
| **matplotlib 3.11.2** | Los seis gráficos del cuaderno |
| **statsmodels 0.15.0** | `smf.ols`: el mismo modelo por el método clásico, con p-valores e intervalos |
| **SciPy 1.17.1** | `stats.ttest_ind` (t de Welch) |
| **sqlite3** | Base de datos `turisdata_reto.db` (SQLite 3, incluido en Python) |
| **Jupyter / nbclient** | Ejecución del cuaderno completo en un kernel limpio (prueba de reproducibilidad) |
| **Git + GitHub** | Entrega en la carpeta `sprint-05/` del repositorio del equipo |

**Deliberadamente NO se usa `scikit-learn`** en la implementación de la regresión: el reto exige escribir el
descenso del gradiente a mano.

---

## 5 · Procedimiento seguido

1. **Estudio del material oficial** de `sprints/S05/` en el repositorio del curso: `README.md`, las seis
   presentaciones de `1_Teoria/`, los siete cuadernos de `2_Practica/` con su `codigo_explicado/`, el reto en una
   página, la ficha completa, **la entrega y la rúbrica**, la plantilla de autoevaluación, y **los seis pasos
   explicados** de `3_Reto/3_Consultar/`. Se dio prioridad a los requisitos específicos de entrega y a la rúbrica
   sobre las indicaciones generales del README, como pide el propio sprint.
2. **Obtención del dato oficial.** Se descarga `ocupacion_diaria.csv` del repositorio del curso **sin
   modificarlo** y se guarda en `data/`. No se ha generado ningún dato simulado.
3. **Comprobación de calidad del CSV** (sección 0 del cuaderno): estructura, tipos, ausentes, duplicados,
   huecos en el calendario y valores imposibles. Resultado: 1096 filas, 5 columnas, 0 ausentes, 0 duplicados,
   1096 días de calendario sin huecos, `festivo` solo 0/1, todo dentro de rangos plausibles.
4. **Paso 1 · Base de datos.** `datos.to_sql(..., if_exists="replace")`, índice `idx_ocupacion_fecha`, y lectura
   con SQL añadiendo la columna `mes` con `CAST(SUBSTR(fecha, 6, 2) AS INTEGER)`. Punto de control 1.
5. **Paso 2 · Análisis exploratorio.** `describe()` de ocupación, temperatura y precio; media por mes; conteo y
   medias por tipo de día; matriz de correlaciones; y tres gráficos (cajas por mes, dispersión temperatura-ocupación
   por tipo de día, y evolución mensual de ocupación y temperatura). Observaciones escritas.
6. **Paso 3 · Regresión desde cero.** `gradiente_mse` = (2/n)·Xᵀ(Xw − y) y `entrenar` (bucle con
   `w ← w − α∇J`). Modelo simple (temperatura estandarizada, 2000 épocas, α = 0,1) y modelo con control
   (temperatura + festivo + 11 indicadores de mes, todo estandarizado). Se **deshace la estandarización** dividiendo
   cada coeficiente por la desviación de *su* variable. Curva de aprendizaje de los dos modelos. Punto de control 2.
7. **Extra del paso 3.** Comparación de **seis tasas de aprendizaje** (0,5 · 0,1 · 0,01 · 0,001 · 1,0 · 1,1) con la
   época en la que cada una converge.
8. **Paso 4 · Contraste con la librería.** `smf.ols` para los dos modelos, tabla `comparacion` de 3 × 2 y
   comprobación de coincidencia (tolerancia 0,02). Se compara **también el intercepto**, devuelto antes a unidades
   originales. Punto de control 3.
9. **Paso 5 · Seguridad estadística.** `p_temp_control`, `ic_festivo`, `p_festivo_ttest` (t de Welch),
   `r2_control`; además tamaño del efecto (puntos, % sobre la media y *d* de Cohen), intervalo de la temperatura y
   comparación simple frente a control. Punto de control 4. Todo explicado con palabras.
10. **Extra del paso 5.** Por qué **correlación no es causalidad**: el mes como variable de confusión y la caída de
    la pendiente de −1,86 a −0,09.
11. **Paso 6 · Respuesta al cliente.** Redactada, pegada en una celda de código y **contada** con
    `len(texto.split())`: **147 palabras**.
12. **Paso 7 · Reproducibilidad y cierre.** `con.close()`, versiones de las librerías impresas y checklist.
13. **Verificación técnica** (apartado 8) y redacción de esta documentación.

---

## 6 · Resultados obtenidos

### 6.1 Base de datos

| Comprobación | Resultado |
|---|---|
| Archivo | `sprint-05/turisdata_reto.db` (80 KB) |
| Tabla | `ocupacion_diaria` |
| Filas | **1096** |
| Columnas | `fecha`, `ocupacion_pct`, `temperatura_c`, `festivo`, `precio_medio` |
| Índice | `idx_ocupacion_fecha` sobre `fecha` |
| Primera fila | `2023-01-01 · 89.0 · 18.1 · 1 · 97.43` (idéntica al CSV oficial) |

### 6.2 Análisis exploratorio

- Ocupación media **68,5 %** (desviación 9,6; mínimo 47,3 %; máximo 96,8 %).
- Temperatura media **21,1 °C** (desviación 3,25 °C; de 13,7 a 29,3 °C).
- Estacionalidad marcada: **enero 78,8 %** y **diciembre 78,6 %** frente a **septiembre 60,1 %** y **junio 60,8 %**.
- **61 días festivos** de 1096 (5,6 %), con ocupación media **83,9 %** frente a **67,6 %** de un día normal.
- Correlaciones: ocupación–temperatura **−0,63**; ocupación–festivo **+0,39**; temperatura–mes **+0,33**;
  ocupación–mes **−0,24**.

### 6.3 Regresión lineal desde cero (descenso del gradiente)

| Modelo | Resultado |
|---|---|
| Simple (`ocupacion ~ temperatura`) | pendiente **−1,860 puntos/°C** · intercepto 68,488 (en °C estandarizados) = **107,734** en unidades originales |
| Con control (`+ festivo + mes`) | temperatura **−0,089 puntos/°C** · festivo **+9,111 puntos** |
| Curva de aprendizaje | MSE de **3081,26 → 55,95** en ~50 épocas y plano después (convergencia) |
| Formas | `X` (1096, 2) · `Xc` (1096, 14) = unos + temperatura + festivo + 11 meses |

### 6.4 Contraste con `statsmodels`

| Coeficiente | Desde cero | `statsmodels` | Diferencia |
|---|---|---|---|
| `pendiente_simple` | −1,860 | −1,860 | 2,0e-15 |
| `efecto_temp_control` | −0,089 | −0,089 | 1,1e-08 |
| `efecto_festivo_control` | 9,111 | 9,111 | 1,2e-08 |
| Intercepto del modelo simple (unidades originales) | 107,7337 | 107,7337 | ≈ 0 |

### 6.5 Seguridad estadística

| Cifra | Valor | Lectura |
|---|---|---|
| `p_temp_control` | **0,4805** | Con el mes controlado, la temperatura **no es significativa**: los datos no bastan para afirmar que influya |
| `ic_festivo` (95 %) | **(7,355 ; 10,867)** | Un festivo suma entre 7 y 11 puntos de ocupación |
| `p_festivo_ttest` (Welch) | **1,127e-30** | Diferencia entre festivos y no festivos imposible de explicar por azar |
| `r2_control` | **0,5793** | El modelo explica el 57,9 % de la variación (el simple, el 39,4 %) |
| Temperatura con control, IC 95 % | (−0,337 ; +0,159) | Aunque hubiera efecto, sería irrelevante en la práctica |
| Tamaño del efecto del festivo | +9,11 puntos = **+13,3 %** sobre la media · *d* de Cohen 1,84 (diferencia bruta) | Efecto **grande** |

### 6.6 Respuesta al cliente (147 palabras)

> Con tres años de datos (1096 días), la temperatura y la ocupación se mueven juntas, pero sobre todo por el
> calendario: sin corregir, cada grado más se asocia con 1,86 puntos menos de ocupación (IC 95 %: −2,00 a −1,72);
> al descontar el mes la cifra baja a −0,09 puntos por grado (IC 95 %: −0,34 a +0,16; p = 0,48), así que con estos
> datos no podemos afirmar que la temperatura influya por sí misma. Los festivos sí: suben la ocupación unos 9,1
> puntos (IC 95 %: +7,4 a +10,9; p < 0,001), un 13 % sobre la media del 68,5 %. Recomendamos planificar personal y
> precios por calendario (festivos y meses de invierno), no por el termómetro. No podemos afirmar causalidad: el mes
> confunde, los datos son sintéticos y de un solo alojamiento (R² = 0,58). Este modelo no debería fijar precios sin
> revisión humana.

### 6.7 La conclusión en una frase

**El calor no es el que se lleva la ocupación: es el calendario.** Sin controlar nada, la temperatura parece
dramática (−1,86 puntos/°C); al descontar el mes casi desaparece (−0,09 puntos/°C, p = 0,48). Lo que **sí** aguanta
el control estadístico son **los festivos** (+9,1 puntos, IC 95 % 7,4-10,9). Es un caso de libro de *variable de
confusión* y del motivo por el que el reto pedía el modelo con control.

---

## 7 · Correspondencia con la rúbrica

| Requisito (Tabla B de `entrega_y_rubrica.md`) | Nivel | Dónde está | Estado |
|---|---|---|---|
| `turisdata_reto.db` con `ocupacion_diaria` (1096 filas) e índice `idx_ocupacion_fecha`; lectura con SQL a `diaria` con `mes` 1-12 | 🟢 | Cuaderno §1 · punto de control 1 | ✔ |
| `describe()`, media por mes y **al menos dos gráficos** con título y ejes en español; 2-3 observaciones | 🟢 | Cuaderno §2 (tres gráficos + observaciones) | ✔ |
| `gradiente_mse` y `entrenar` sin `scikit-learn`; `pendiente_simple` en puntos/°C | 🟢 | Cuaderno §3 · punto de control 2 | ✔ |
| Curva de aprendizaje (MSE por época) con título, ejes y frase de convergencia | 🟢 | Cuaderno §3 | ✔ |
| Respuesta al cliente ≤ 150 palabras con una cifra y su intervalo de confianza | 🟢 | Cuaderno §6 (147 palabras, con `assert`) | ✔ |
| Celda «Uso de IA» al final del cuaderno | 🟢 | Cuaderno, penúltima sección | ✔ |
| Subida a GitHub con *commits* de personas distintas | 🟢 | — | **Pendiente** (fuera de esta carpeta) |
| Modelo con control (temperatura + festivo + 11 meses), todo estandarizado, 2000 épocas a tasa 0,1; `efecto_temp_control` y `efecto_festivo_control` en unidades originales | 🟡 | Cuaderno §3 | ✔ |
| `ols_simple`, `ols_control` y `comparacion` 3 × 2 que coincide (diferencia < 0,02) | 🟡 | Cuaderno §4 · punto de control 3 | ✔ |
| `p_temp_control`, `ic_festivo`, `p_festivo_ttest`, `r2_control` explicados con palabras junto al tamaño del efecto | 🟡 | Cuaderno §5 · punto de control 4 | ✔ |
| Respuesta al cliente completa: dos preguntas, recomendación, qué no se puede afirmar y frase de IA responsable | 🟡 | Cuaderno §6 | ✔ |
| Cuaderno reproducible: *Reiniciar y ejecutar todo* sin errores, `SEMILLA = 42`, cuatro puntos de control en verde | 🟡 | Ejecución limpia verificada (apartado 8) | ✔ |
| Celda «Uso de IA» con qué se pidió, qué se comprobó y qué se cambió | 🟡 | Cuaderno | ✔ |
| Celda «Revisión con la rúbrica» con nivel y prueba por criterio + hoja por persona | 🟡 | Cuaderno (celda final) y hojas individuales | ✔ (revisión técnica) · **firma del equipo pendiente** |
| Explicar con el control por mes por qué correlación no es causalidad · comparar varias tasas de aprendizaje · gráficos cuidados | 🔴 | Cuaderno §3 (seis tasas) y §5 (extra de confusión) | ✔ |

---

## 8 · Comprobaciones realizadas y su resultado

Todas estas pruebas se han ejecutado y **el resultado es el que se indica**. Cualquiera puede repetirlas.

| # | Prueba | Cómo se ha hecho | Resultado |
|---|---|---|---|
| 1 | El cuaderno se ejecuta de principio a fin | Ejecución del `.ipynb` en un **kernel limpio** con `nbclient` (equivalente a *Reiniciar y ejecutar todo*) | ✔ sin errores, 43 celdas |
| 2 | Los cuatro `assert` oficiales pasan | Salida del cuaderno: «Punto de control 1/2/3/4 superado» | ✔ los cuatro |
| 3 | No depende de variables de sesiones anteriores | La ejecución limpia parte de cero (`execution_count` de 1 a N, sin estado previo) | ✔ |
| 4 | Es reproducible | Semilla `SEMILLA = 42`, CSV local en `data/`, `if_exists="replace"`; dos ejecuciones completas dan las mismas cifras | ✔ |
| 5 | La base SQLite se genera correctamente | Se **borró** `turisdata_reto.db` antes de ejecutar y el cuaderno la volvió a crear | ✔ |
| 6 | Existe la tabla `ocupacion_diaria` | `SELECT name FROM sqlite_master` | ✔ |
| 7 | Contiene exactamente 1096 filas | `SELECT COUNT(*)` | ✔ 1096 |
| 8 | La regresión propia coincide con `statsmodels` | Diferencia máxima entre las dos columnas de `comparacion` | ✔ ≤ 1,2e-08 (tolerancia 0,02) |
| 9 | Se calculan correctamente los p-valores | `p_temp_control = 0,4805` y `p_festivo_ttest = 1,13e-30`, coherentes con la teoría y con los valores de referencia del material | ✔ |
| 10 | Se calculan correctamente los intervalos de confianza | `ic_festivo = (7,355 ; 10,867)`, contrastado con `conf_int()` | ✔ |
| 11 | Se interpreta el tamaño del efecto | Puntos, % sobre la media, *d* de Cohen y diferencia bruta frente a efecto controlado | ✔ |
| 12 | La respuesta al cliente ≤ 150 palabras | `len(respuesta_cliente.split())` dentro del cuaderno **y** `assert` | ✔ 147 palabras |
| 13 | Las hojas individuales siguen la plantilla oficial | Estructura y tablas de `autoevaluacion_y_coevaluacion.md` respetadas, sin borrar las barras `|` | ✔ |
| 14 | Correspondencia con la rúbrica | Tabla del apartado 7, requisito por requisito | ✔ |
| 15 | No se ha escrito nada fuera de `Solucion/` | Los ficheros originales de S05 conservan su tamaño y fecha de modificación | ✔ |

**Los asserts oficiales están intactos.** Se han copiado **literalmente** del cuaderno plantilla, incluidas las
tolerancias (0,02 · 0,1 · 0,05 · 0,05 · 1e-20 · 0,55 < R² < 0,62). No se ha relajado ni uno solo.

---

## 9 · Uso de IA: qué se pidió, qué se comprobó y qué se cambió

**Se ha usado IA, y se declara sin rodeos.** El trabajo técnico de esta carpeta se ha ejecutado con un **agente de
IA** (asistente de programación) a petición del equipo AZUL. Esto es exactamente lo que la rúbrica pide declarar.

**Qué se pidió a la IA**

1. Estudiar el material oficial del sprint y extraer **todos los requisitos** antes de escribir código.
2. Rellenar los huecos de la plantilla `S05_07`, ejecutar el cuaderno y depurar hasta que los cuatro puntos de
   control pasaran.
3. Redactar las explicaciones con palabras (p-valor, intervalo, tamaño del efecto, correlación frente a
   causalidad) y la respuesta al cliente de 150 palabras.

**Qué se ha comprobado a mano (no se aceptó nada «porque lo dijo la IA»)**

- **Las fórmulas.** Se contrastó la derivación de la función de coste MSE: `J(w) = (1/n)Σ(ŷ−y)²` ⇒
  `∇J = (2/n)Xᵀ(Xw−y)`. El factor `2/n` y la traspuesta `Xᵀ` están justificados en el cuaderno, no copiados.
- **Cada cifra de los textos** se ha buscado en la **salida real** de las celdas: −1,86 · −0,09 · +9,11 ·
  (7,355 ; 10,867) · p = 0,4805 · 1,13e-30 · R² = 0,5793 · 68,5 % · 83,9 % frente a 67,6 %. Ninguna cifra de los
  documentos es «de memoria».
- **Los datos.** Se usó el `ocupacion_diaria.csv` **oficial** descargado del repositorio del curso; se verificó que
  la primera fila de la base coincide byte a byte con el CSV y que hay 1096 filas. **No se ha inventado ni
  simulado ningún dato.**
- **Los valores de referencia del material** (`pendiente_simple ≈ −1,86`, `efecto_festivo_control ≈ 9,11`,
  `p ≈ 0,48`, IC (7,35 ; 10,87), R² ≈ 0,58, medias 83,9 % y 67,6 %) **coinciden** con los obtenidos aquí.

**Qué se cambió respecto a lo que propuso la IA (fallos detectados y corregidos)**

1. **Un borrador explicaba el resultado como «la temperatura *causa* menos ocupación».** Se cambió a
   «**se asocia con**» y se añadió el argumento de la variable de confusión (el mes). Era una afirmación causal
   que los datos no sostienen.
2. **Un borrador daba el efecto del festivo como ≈ +16 puntos.** Era la **diferencia bruta de medias**
   (83,9 − 67,6), sin controlar el mes. La cifra correcta del modelo con control es **+9,11**. Se detectó al comparar
   el texto con la tabla `comparacion` del propio cuaderno.
3. **La primera versión comparaba el intercepto de nuestro modelo con el de `statsmodels` sin más** y salían
   68,49 frente a 107,73, que parecía un error. **No lo era:** estábamos comparando el intercepto en °C
   estandarizados con el intercepto en °C reales. Se corrigió devolviendo el nuestro a unidades originales
   (`a = w₀ − pendiente·media(temperatura)`) y ahora coinciden (107,7337). Se dejó escrito en el cuaderno.
4. **La primera versión de la tabla de tasas de aprendizaje imprimía `inf` y números de 80 cifras.** Se corrigió el
   formato y se añadió la columna «época en la que converge», que es lo que de verdad se quiere comparar.

**Qué NO ha hecho la IA:** no ha generado datos, no ha relajado ningún `assert`, no ha firmado ninguna revisión y
**no ha sustituido la validación del equipo** (apartado 10).

---

## 10 · Pendiente de validación por Nauzet y Juanjo

> Esto **no se ha hecho** y por eso aparece como pendiente. Marcad cada casilla cuando lo hayáis hecho de verdad.

- [ ] **Nauzet:** abrir el cuaderno y ejecutar *Reiniciar y ejecutar todo*. Confirmar los cuatro puntos de control.
- [ ] **Juanjo:** confirmar que la base `turisdata_reto.db` tiene la tabla, el índice y las 1096 filas.
- [ ] **Nauzet:** **explicar de memoria** `gradiente_mse` y `entrenar` (qué es `X.T`, por qué `2/n`, qué hace
      `w = w - tasa * gradiente`). *Es requisito del nivel 4 del criterio «IA responsable» y hoy no consta.*
- [ ] **Juanjo:** comprobar una a una las cifras de la respuesta al cliente contra la salida del cuaderno.
- [ ] **Los dos:** leer la respuesta al cliente «como si fuerais el dueño de TurisData» y decir si se entiende.
- [ ] **Los dos:** completar las **reflexiones personales** de sus hojas de autoevaluación (marcadas con ⚠️) y la
      **coevaluación**, que solo puede escribir cada uno sobre el trabajo del otro.
- [ ] **Los dos:** rellenar y firmar la celda «Revisión con la rúbrica» del cuaderno con nombre y fecha.
- [ ] **Los dos:** subir los ficheros a `sprint-05/` del repositorio del equipo **con sus cuentas**, repartiéndose
      los *commits* (uno sube el cuaderno, el otro la base de datos y su hoja).
- [ ] **Los dos:** hacer la **review** y la **retrospectiva** de palabra al cerrar el sprint.
- [ ] **Opcional (para el nivel 4 de reproducibilidad):** probar el cuaderno en una sesión nueva de Colab y anotar
      las versiones con `!pip freeze`.

---

## 11 · Metodología Agile / Scrum aplicada al sprint

| Ceremonia | Qué ha pasado realmente en este sprint |
|---|---|
| **Planning** (10 min, día 1) | Identificación del reto, de los seis pasos y de los requisitos de la rúbrica. **Acuerdo de reparto** con responsabilidades rotatorias (apartado 3) y decisión de llegar al nivel 🔴 **extra** (tasas de aprendizaje + correlación frente a causalidad). El reparto está registrado en este README; **la reunión de planning en sí la deben confirmar los integrantes**. |
| **Desarrollo** | Ejecución de los pasos 1-7 en el cuaderno, más los dos extras. Cada bloque con su responsable principal y su revisor cruzado distintos. |
| **Review** | **Pendiente de hacer por el equipo.** El material para la review está preparado: (1) la pregunta y la base de datos; (2) la convergencia del descenso y su comparación con la librería; (3) el resultado clave con su intervalo (+9,1 puntos; IC 7,4-10,9); (4) qué muestran los datos y qué no pueden demostrar; (5) la recomendación al cliente. También está preparada la revisión técnica con la rúbrica (celda final del cuaderno). |
| **Retrospectiva** | **Pendiente de hacer por el equipo.** Punto de partida propuesto, a partir de hechos y no de impresiones: *lo que ha funcionado* — los puntos de control oficiales convierten el reto en un camino con señales y permiten trabajar sin miedo a equivocarse; *lo que hay que mejorar* — (a) comparar siempre el texto con la salida del cuaderno antes de escribirlo (los fallos 2 y 3 del apartado 9 habrían llegado a la entrega), (b) no dejar la validación personal para el final, (c) probar el cuaderno en Colab, no solo en local. |

**Definition of Done** (`README.md` del sprint) — estado real:

- [x] Todos los `assert` pasan y *reiniciar y ejecutar todo* funciona
- [x] `turisdata_reto.db` con la tabla `ocupacion_diaria` (1096 filas)
- [x] La regresión coincide con `statsmodels`; hay p-valor, intervalo y tamaño del efecto interpretados
- [x] Respuesta al cliente (≤ 150 palabras) con recomendación y límites
- [ ] **Alguien que no escribió esa parte ha revisado el entregable con la rúbrica y lo ha anotado** → pendiente (apartado 10)

---

## 12 · Limitaciones del análisis (declaradas también al cliente)

1. **Correlación no es causalidad.** El estudio es **observacional**: no hay experimento ni grupo de control, así
   que no se puede afirmar que la temperatura o los festivos *produzcan* el cambio de ocupación.
2. **Variable de confusión: el mes.** La temperatura y la ocupación se mueven con el calendario; al controlarlo, el
   efecto de la temperatura desaparece (−0,09 puntos/°C, p = 0,48). Puede haber otras confusoras no medidas
   (eventos, promociones, competencia, precio).
3. **El precio medio está en los datos pero no se ha usado como control.** Se correlaciona con la ocupación (+0,60)
   y con la temperatura (−0,37), así que es otra posible confusora: incluirlo sería la mejora natural del modelo.
4. **Datos sintéticos y de un solo alojamiento.** Sirven para practicar y para demostrar el método, **no** para
   tomar decisiones reales de personal o precios.
5. **R² = 0,579.** El modelo explica el 58 % de la variación; el 42 % restante no está en los datos. El error típico
   residual es de 6,3 puntos de ocupación, demasiado grande para predecir un día concreto.
6. **Un p-valor alto no demuestra ausencia de efecto.** De la temperatura solo se puede decir que **estos datos no
   bastan** para afirmar que influya; no que no influya.
7. **Relación supuestamente lineal.** Se ha ajustado una recta; si el efecto fuera no lineal (por ejemplo, que solo
   importen los extremos de calor), este modelo no lo detectaría.

---

## 13 · Contenido de la entrega, archivo por archivo

```
Solucion/
├── README.md                          ← este documento (documentación del equipo AZUL)
├── data/
│   └── ocupacion_diaria.csv           ← CSV OFICIAL del curso, sin modificar (1096 días)
└── sprint-05/
    ├── S05_07_reto_ocupacion.ipynb    ← cuaderno entregable, resuelto y ejecutado
    ├── turisdata_reto.db              ← base SQLite generada por el cuaderno (1096 filas + índice)
    ├── autoevaluacion_Nauzet.md       ← hoja individual de Nauzet
    └── autoevaluacion_Juanjo.md       ← hoja individual de Juanjo
```

| Archivo | Qué es | Qué tiene que revisar o validar el equipo |
|---|---|---|
| `README.md` | Documentación del sprint: objetivos, reparto, procedimiento, resultados, comprobaciones, uso de IA, limitaciones y ceremonias Scrum. | Contrastar el reparto del apartado 3 con lo que realmente hizo cada uno; completar la review y la retro. |
| `data/ocupacion_diaria.csv` | **Copia sin modificar** del CSV oficial del curso. Se incluye porque la rúbrica pide que los datos estén en `data/` y porque hace la entrega **reproducible sin conexión**. | Confirmar que no se ha editado (1096 filas, primera fila `2023-01-01,89.0,18.1,1,97.43`). |
| `sprint-05/S05_07_reto_ocupacion.ipynb` | El cuaderno completo: base de datos, exploración, regresión desde cero, comparación con `statsmodels`, seguridad estadística, extras y respuesta al cliente. Los cuatro `assert` oficiales **intactos**. | Ejecutar *Reiniciar y ejecutar todo*; leer la respuesta como cliente; rellenar y firmar «Revisión con la rúbrica». |
| `sprint-05/turisdata_reto.db` | Base SQLite con la tabla `ocupacion_diaria` (1096 filas) y el índice `idx_ocupacion_fecha`. | Comprobar que abre y que tiene 1096 filas (apartado 8, pruebas 5-7). |
| `sprint-05/autoevaluacion_Nauzet.md` | Hoja de autoevaluación y coevaluación de Nauzet, con la plantilla oficial. | Nauzet completa sus reflexiones personales (⚠️) y la coevaluación de Juanjo. |
| `sprint-05/autoevaluacion_Juanjo.md` | Hoja de autoevaluación y coevaluación de Juanjo, con la plantilla oficial. | Juanjo completa sus reflexiones personales (⚠️) y la coevaluación de Nauzet. |

**Archivos que NO se incluyen, y por qué:** no se suben los gráficos sueltos en `.png` (la rúbrica lo prohíbe
expresamente: los gráficos ya están dentro del cuaderno con sus salidas guardadas), ni copias de prueba del
cuaderno, ni la *review* y la *retro* (se hacen de palabra). No se añade ningún otro archivo porque la rúbrica no
lo pide.

**Cómo se comprueba la entrega de un vistazo** (desde `Solucion/sprint-05/`):

```bash
python -c "import sqlite3; c=sqlite3.connect('turisdata_reto.db'); print(c.execute('SELECT COUNT(*) FROM ocupacion_diaria').fetchone())"
jupyter nbconvert --to notebook --execute S05_07_reto_ocupacion.ipynb --output /tmp/prueba.ipynb
```
