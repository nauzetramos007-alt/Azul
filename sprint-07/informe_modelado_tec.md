# Informe de modelado · TurisData Canarias · «Precio y cancelación»

**Equipo:** AZUL — **Nauzet** y **Juanjo** · **Fecha:** 11/11 · **Cuaderno:** [`reto_S07.ipynb`](reto_S07.ipynb)
**Datos:** `reservas_turisdata.csv` (6000 reservas sintéticas) · **Nivel:** 🟢 mínimo · 🟡 estándar · 🔴 extras

## 1. Resumen para el gerente

1. Dos herramientas: una **tarifa de referencia** por noche y un **aviso de riesgo de cancelación**.
2. La tarifa se equivoca de media en **6,76 € por noche** (R² 0,93) sobre un precio medio de 103 €.
3. Una **cancelación no prevista** cuesta una hipótesis de **284 €**; una **falsa alarma**, **103 €**.
4. Con esos costes el umbral que menos cuesta es **0,25**: el coste pasa de **156.484 € a 58.331 €** en 1200 reservas, un **ahorro de 98.153 € (63 %)**.
5. Avisamos de **952 de 1200** reservas y acertamos el **53 %**, pero se escapan solo **44 de las 551** cancelaciones.
6. **Recomendamos avisar** (llamada o recordatorio), **no sobrevender**: el margen de *overbooking* es agregado y sin disponibilidad por fecha no es una instrucción operativa.

## 2. Datos y variables

6000 reservas × 18 columnas (más dos derivadas), reservas de 2024–2025 para llegadas 2024–2026. Un hueco: **`pais_origen`, 138 nulos (2,3 %)**, imputado dentro del *pipeline*. Precio medio **102,87 €/noche**, estancia media **5,52 noches**, **45,9 % de cancelaciones**. La regla para cada columna es una: **¿existe el dato al reservar?**

| Decisión | Columnas |
|---|---|
| **Precio** (núcleo, 3 modelos) | `tipo_habitacion`, `temporada_alta` |
| **Cancelación** (15) | `antelacion_dias`, `noches`, `adultos`, `ninos`, `precio_noche`, `peticiones_especiales`, `cliente_repetidor`, `cancelaciones_previas`, `temporada_alta`, `tipo_habitacion`, `regimen`, `canal`, `pais_origen`, `tarifa`, `deposito` |
| **Excluidas** | `id_reserva`, `fecha_reserva`, `fecha_llegada` (resumidas en temporada) y **`cancelada` como predictora del precio: es fuga** |

**Fuga comprobada:** con `cancelada` el MAE es 7,2448 € y sin ella 7,2388 € (correlación −0,07). Una fuga **no siempre mejora las métricas**: se detecta revisando variables, no el R². **Partición** 80/20 con `SEMILLA = 42`; en clasificación `stratify=y` (4800/1200, **551 canceladas en test**).

## 3. Regresión: precio por noche

**Tres modelos en la comparación principal** (el máximo de la rúbrica); Ridge y Lasso van aparte.

| Modelo | MAE (€) | RMSE (€) | R² | R² en validación cruzada |
|---|---|---|---|---|
| Referencia (predice la media) | 25,564 | 33,328 | −0,002 | −0,001 |
| **Regresión lineal** | **7,239** | **9,704** | **0,915** | 0,926 ± 0,005 |
| **Lineal con interacciones (polinómica grado 2)** | **6,758** | **8,936** | **0,928** | 0,934 ± 0,003 |

Se equivoca en el **7 % del precio** y reduce el error del *baseline* en **18,32 €/noche**. Coeficientes en euros: base **67,27 €**; **+44,96 €** familiar; **+101,18 €** suite; **+28,40 €** superior; **+22,41 €** temporada alta. Residuos sin sesgo (+0,15 € de media); el error **crece con el precio** (5 € en estándar, 15 € en suite) pero se mantiene en el 7–9 % del precio.

El **grado 3 no aporta nada** (34 columnas frente a 10). **Ejercicio complementario (`S07_02`, fuera de la comparación):** con las 629 columnas de todas las variables no se mejora —OLS 7,192 €, **Ridge** 7,120 €, **Lasso** 6,808 € conservando **46 de 629** columnas—; sirve para **comprobar que no falta información**. **Modelo entregado:** regresión lineal para el día a día (explicable en euros) y lineal con interacciones cuando prime afinar.

## 4. Clasificación: cancelación

**Tres modelos en la comparación principal** —referencia, logística y k-NN—. Los tratamientos de desbalanceo no son modelos nuevos, sino la misma logística con pesos o submuestreo.

| Modelo | AUC | AP | Recall | Precisión | FN | FP | Coste en test |
|---|---|---|---|---|---|---|---|
| Referencia «nunca cancela» | 0,500 | 0,459 | 0 % | — | 551 | 0 | 156.484 € |
| **Logística, umbral 0,25 (elegido)** | **0,746** | **0,729** | **92,0 %** | **53,3 %** | **44** | **445** | **58.331 €** |
| Logística, umbral 0,50 | 0,746 | 0,729 | 61,5 % | 65,7 % | 212 | 177 | 78.439 € |
| k-NN (k=101), umbral 0,35 | 0,726 | 0,700 | 95,8 % | 50,7 % | 23 | 514 | 59.474 € |

**Sin jerga:** el **AUC 0,746** significa que, entre una reserva que canceló y otra que no, el modelo da más riesgo a la que canceló **tres de cada cuatro** veces. La **AP 0,729** (azar 0,459) indica que avisar es **1,59 veces** mejor que a ciegas. En *train* (CV) daban 0,758 y 0,719: **no hay sobreajuste**. **Matriz con umbral 0,25:** VN 204 · **FP 445** · **FN 44** · VP 507.

***Odds ratios*:** suben el riesgo `antelacion_dias` **×2,12**, `sin_depósito` **×2,01** y `web_intermediaria` **×1,70**; lo bajan `tarifa_no_reembolsable` **×0,44**, `deposito_total` **×0,46** y `canal_directo` **×0,55**. **El depósito y la tarifa no reembolsable son la mejor vacuna.** k-NN queda por detrás (0,726; 59.474 €). Con la clase al 46 % el desbalanceo **no** es el problema; con una clase rara simulada al **7,8 %** el modelo tonto acierta el 92 % sin detectar nada y **la AP (0,249 frente a 0,079)** es la única métrica que lo delata.

## 5. De las métricas a los euros

**Hipótesis de coste (nuestras, no del cliente):**

- **`COSTE_FN` = 284 €**: reserva media de 5,52 noches a 102,87 €; si se descubre tarde **solo se revende la mitad**: 0,5 × 5,52 × 102,87 ≈ 284 €.
- **`COSTE_FP` = 103 €**: realojar al cliente **una noche** al precio medio, más la disculpa; sin daño reputacional.

Un FN cuesta **2,76 veces** más que un FP, así que el umbral óptimo será bajo. **Umbral elegido sin mirar el test:** barrido de 0,05 a 0,95 con probabilidades de **validación cruzada sobre *train***, minimizando `FN × 284 € + FP × 103 €`. El test se abrió **una sola vez**:

| Escenario | FN | FP | Coste | Coste por reserva |
|---|---|---|---|---|
| Sin modelo | 551 | 0 | **156.484 €** | 130,40 € |
| Umbral 0,50 | 212 | 177 | **78.439 €** | 65,37 € |
| **Umbral 0,25** | 44 | 445 | **58.331 €** | **48,61 €** |

**Ahorro 98.153 € (62,7 %)**, de los que **20.108 €** son solo por elegir bien el umbral. En el test se cancelaron reservas por **307.436 €** de ingreso bruto: se recupera el **31,9 %** del daño. Elegir por F1 (máximo en 0,30) costaría ~1.100 € más: **el F1 supone que ambos errores cuestan igual, y aquí no**.

**Sensibilidad** (sobre *train*, sin tocar el test):

| Hipótesis | COSTE_FN | COSTE_FP | Umbral óptimo | Ahorro vs no hacer nada |
|---|---|---|---|---|
| **La nuestra** | 284 € | 103 € | **0,25** | 402.531 € (64 %) |
| FN el doble | 568 € | 103 € | 0,15 | 1.002.293 € (80 %) |
| FN la mitad | 142 € | 103 € | 0,40 | 135.466 € (43 %) |
| FP el doble | 284 € | 206 € | 0,40 | 270.932 € (43 %) |
| FP la mitad | 284 € | 51,5 € | 0,15 | 501.146 € (80 %) |
| Errores iguales | 103 € | 103 € | 0,50 | 73.439 € (32 %) |

El umbral se mueve **entre 0,15 y 0,50** en la dirección esperada (si el FN se encarece baja; si el FP se encarece, sube) y **en las seis hipótesis el modelo ahorra**. La recomendación es **robusta en «¿usar el modelo?»** y **sensible en «¿con qué umbral?»**.

## 6. Recomendación de negocio

1. **Avisar con umbral 0,25** para **priorizar una llamada o un recordatorio amable**; nunca para denegar reservas ni para cobrar depósitos distintos (apartado 7).
2. **Empezar por las más caras y probables:** las 348 reservas con probabilidad ≥ 0,60 concentran **185.273 €** de ingreso y aciertan el **73 %**.
3. **Palancas comerciales antes que modelos:** tarifa no reembolsable y depósito (×0,44 y ×0,46). La tarifa de referencia (error ~7 €/noche) se entrega como función explicable.

**Sobre el *overbooking* (extra 🔴): lectura orientativa, no instrucción.**

| Uso | Umbral | Qué se puede decir |
|---|---|---|
| **Aviso / llamada** (decisión de hoy) | **0,25** | Minimiza el coste con 284 €/103 €: precisión 53 %, recall 92 %. |
| **Escenarios de mayor probabilidad** (análisis) | **0,50 – 0,60** | Precisión 66–73 %, margen más holgado, pero **agregado**. |

Con 0,25 las cancelaciones detectadas liberan ~2.824 noches y las falsas alarmas comprometen ~2.402 en las 1200 reservas del test: **colchón neto agregado +422 noches** (+928 con 0,50; +909 con 0,60; **−6 con 0,15**). **Ese agregado no dice cuántas habitaciones libres hay un día concreto**: una cancelación del 14 de agosto no libera nada el 3 de enero. Por eso **no recomendamos sobreventa operativa**; haría falta disponibilidad real **por fecha de llegada**, número de habitaciones y curva diaria. El orden de magnitud anual (≈245.000 € de ahorro del aviso y ≈1.000 noches de margen sobre ~3000 reservas/año) es **una cota, no un presupuesto**.

**Límites:** datos **sintéticos** de un solo hotel; costes **hipotéticos** a confirmar con finanzas; si el hotel actúa, el comportamiento cambia y hay que **reentrenar**; **partición aleatoria**, no temporal; un solo umbral, aunque realojar en agosto no cuesta lo mismo que en enero; tarifa **no dinámica**; y el margen de *overbooking* es **agregado**. Para afinar pediríamos el coste real de realojar, el precio real de reventa y la **ocupación por noche**.

## 7. IA responsable

- **Quién sufre los falsos positivos: los clientes de la web intermediaria.** Entre las reservas que no cancelaron recibe falsa alarma el **84,7 %** de las de `web_intermediaria` frente al **48,8 %** de las directas (**1,7 veces más**); `empresa` 73,7 %, `agencia` 65,4 %.
- **Por país no hay brecha clara:** del 59,4 % (NL) al 71,1 % (nórdicos), con grupos de 29–168 reservas. Si apareciera una brecha estable, **quitaríamos `pais_origen`** y volveríamos a medir.
- **El riesgo no es el aviso, es su uso:** avisar para priorizar una llamada es inocuo; **usarlo para cobrar un depósito distinto o denegar una reserva sí es discriminatorio**. El modelo estima el riesgo **de una reserva**, no la fiabilidad **de una persona**.
- **Medidas:** aviso solo para priorizar contacto; revisión trimestral por país; compensación al cliente reubicado (presupuestada como `COSTE_FP`); modelo **explicable** para el equipo de reservas. El uso de IA se declara en el [README](README.md).

## 8. Cómo reproducirlo

`SEMILLA = 42`; particiones `random_state=SEMILLA`; validación cruzada `StratifiedKFold(5, shuffle=True, random_state=42)`. Versiones: **Python 3.12.4 · pandas 2.2.2 · numpy 2.0.0 · scikit-learn 1.9.1 · matplotlib 3.9.0 · seaborn 0.13.2**. Abrir el cuaderno y **Reiniciar y ejecutar todo** (112 celdas, 43 de código, 0 errores, 12 gráficos); la celda 5.4 ejecuta **17 comprobaciones automáticas**. El CSV se usa **sin modificar**.

## Revisión con la rúbrica

**Revisión interna del equipo antes de entregar** («quien no escribe una parte, la revisa»): Juanjo revisó precio, informe e IA responsable; Nauzet revisó clasificación, análisis económico y README. Se reejecutó el cuaderno y las cifras coincidieron. **La *review* y la coevaluación formales son del jueves 12/11 y no se han realizado todavía.**

| Criterio | Nivel | Prueba |
|---|---|---|
| Corrección técnica | **4** | *Baselines* y métricas en euros, R², matriz, ROC/PR con AUC y AP, umbral por coste con CV sobre *train*, test abierto una sola vez, segundo modelo y remuestreo solo en *train*; cifras del informe = cifras del cuaderno. |
| Reproducibilidad | **3** | Cuaderno reejecutado entero con las mismas cifras siguiendo el README (semilla, versiones, orden y de qué celda sale cada dato). **No es 4**: ese nivel exige commits de personas distintas en `sprint-07/` y la subida a GitHub aún no se ha hecho. |
| Análisis y comunicación | **4** | Resumen en euros, con sensibilidad, límites, y dice con qué costes cambiaría la recomendación (0,15–0,40) y qué dato del hotel falta (disponibilidad por fecha). |
| IA responsable | **4** | Riesgo medido con datos (84,7 % frente a 48,8 % por canal), medida propuesta, aviso de datos sintéticos y declaración de uso de IA. |

**Lo primero que mejoraríamos:** partición **temporal** (entrenar 2024, evaluar 2025), un **umbral por temporada** y, si TurisData aporta disponibilidad diaria, convertir el margen agregado en una política de *overbooking* concreta.
