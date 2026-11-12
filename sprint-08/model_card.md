# Model card · Predicción de cancelaciones de reservas · TurisData Canarias

**Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Fecha:** 12/11/2026 · **Versión del modelo:** 1.0 · **Contacto:** el equipo, desde el repositorio `ifcd107-equipo-…` (carpeta `sprint-08/`)

> Documento de 1–2 páginas para el cliente y para quien mantenga el modelo. Todas las cifras salen del cuaderno
> `reto_S08.ipynb` y de `leaderboard_S08.csv` de esta misma entrega.
>
> **Estado:** el modelo **no está desplegado en producción**. Es un prototipo evaluado sobre datos sintéticos; este
> documento sirve para decidir si merece la pena llevarlo a producción y en qué condiciones.

## 1. Resumen

El modelo calcula la **probabilidad de que una reserva se cancele**. Sirve para que el equipo de reservas del hotel
**priorice a quién llamar o a quién enviar un recordatorio** antes de la llegada, empezando por las reservas de mayor
riesgo. Lo usa una persona de recepción o de *revenue management*: el modelo **avisa**, la persona **decide**. No es un
sistema automático y no debe usarse para aceptar, denegar ni tarificar reservas.

**Resultado en una frase:** una **regresión logística** acierta prácticamente igual que los modelos más complejos
(**AUC 0,755** en validación, **0,762** en el test oficial y **0,767** en una verificación independiente), se puede
explicar con una tabla de *odds ratio* y es el modelo más barato de mantener de todos los que se han probado.

## 2. Modelo campeón

- **Familia y algoritmo:** `lineal` · **regresión logística** (`sklearn.linear_model.LogisticRegression`).
- **Hiperparámetros finales:** `max_iter=1000`; el resto, los valores por defecto de la librería.
- **Preprocesado (`Pipeline`, idéntico para todos los modelos del duelo):** variables numéricas → imputación por
  **mediana** + **escalado** (`StandardScaler`); variables categóricas → imputación por el **valor más frecuente** +
  *one-hot* con `handle_unknown="ignore"`. El escalado se ajusta **dentro** de cada fold, así que no se cuela
  información de la validación.
- **Tamaño del modelo:** **4,1 KB**. **Predicción:** **7,3 ms por cada 1000 reservas**. **Ajuste:** **0,034 s por fold**.
- **Librerías y versiones:** Python 3.12.4 · scikit-learn 1.9.1 · lightgbm 4.7.0 · pandas 2.2.2 · numpy 2.0.0 ·
  scipy 1.18.1 · matplotlib 3.9.0 · seaborn 0.13.2. Semilla: `SEMILLA = 42` (partición de test: `SEMILLA_TEST = 7`).

## 3. Por qué este campeón (y no otro)

**Pesos acordados con el cliente** (deben sumar el 100 %; en el cuaderno, 1):

| Criterio | Peso | Por qué ese peso (la razón viene del cliente) |
|---|---|---|
| **Rendimiento** | **50 %** | *«Si el modelo se equivoca mucho, dejo de usarlo.»* El aviso tiene que acertar, pero no hace falta exprimir la última milésima de precisión |
| **Explicabilidad** | **30 %** | *«Si recepción pregunta por qué avisamos de esta reserva, tengo que saber qué contestar.»* Sin explicación, el aviso se ignora y el modelo no se usa |
| **Coste** | **20 %** | *«No tengo equipo de datos ni servidor: quiero algo que no me dé trabajo.»* Importa, pero los tres modelos buenos son ya baratos |

**Suma: 50 + 30 + 20 = 100 %.** El campeón **no se ha elegido a ojo**: es el resultado del cálculo de
`puntuacion_global` del cuaderno con estos pesos (normaliza cada criterio entre 0 y 1 y lo pondera).

| Criterio | Peso | Resultado del campeón (`logistica`) | Mejor rival y diferencia |
|---|---|---|---|
| Rendimiento (AUC en validación cruzada, 5 folds) | 50 % | **0,7546 ± 0,0136** | `lightgbm_ajustado` 0,7470 ± 0,0152 → **0,008 menos**, menos que la desviación: empate técnico |
| Explicabilidad (1–5) | 30 % | **4** (coeficientes y *odds ratio* legibles) | `arbol_podado` 5 (reglas que se leen), pero su AUC es 0,7194 |
| Coste (ajuste + predicción + tamaño) | 20 % | **4,1 KB · 7,3 ms/1000 · 0,034 s** por fold | `arbol_podado` 10,9 KB (0,031 s); el bosque pesa **11 846,9 KB** |

**Puntuación global con los pesos acordados (0,5 / 0,3 / 0,2):**

| Puesto | Modelo | Rendimiento | Explicabilidad | Coste | **Puntuación global** |
|---|---|---|---|---|---|
| 1 | **`logistica`** | 1,000 | 0,75 | ≈ 0,97 | **≈ 0,92** |
| 2 | `arbol_podado` | 0,862 | 1,00 | ≈ 0,90 | ≈ 0,91 |
| 3 | `lightgbm` | 0,963 | 0,25 | ≈ 0,66 | ≈ 0,69 |
| 4 | `lightgbm_ajustado` | 0,970 | 0,25 | ≈ 0,63 | ≈ 0,69 |
| 5 | `random_forest_ajustado` | 0,956 | 0,25 | ≈ 0,29 | ≈ 0,61 |
| 6 | `random_forest` | 0,932 | 0,25 | ≈ 0,06 | ≈ 0,55 |
| 7 | `baseline` | 0,000 | 1,00 | 1,000 | 0,500 |
| 8 | `svm_rbf` | 0,921 | 0,00 | 0,000 | ≈ 0,46 |

> Las notas de **rendimiento y explicabilidad** son estables (salen del AUC y de nuestra valoración). La nota de **coste**
> incluye tiempos de reloj, así que la **puntuación global se mueve unas centésimas** entre máquinas y ejecuciones; por
> eso se dan redondeadas. **El campeón no cambia** en ninguna de las ejecuciones realizadas.

**Por qué gana la logística y por qué no gana otro:**

- **Gana porque no sacrifica ningún criterio:** es el que **mejor acierta** (AUC 0,7546, el máximo de la tabla) y a la
  vez el **más barato del grupo bueno** (4,1 KB) y **muy explicable** (4 de 5).
- **No gana el `lightgbm_ajustado`** porque su ventaja de AUC (0,008) **es menor que la desviación típica** entre folds
  (± 0,015): no es una mejora demostrable. A cambio es **caja negra** (explicabilidad 2) y pesa **30 veces más**
  (123,4 KB). Pagar opacidad para no ganar precisión no es un buen negocio.
- **No gana el `arbol_podado`**, que sí es el más explicable (5), porque **pierde 0,035 de AUC**: con un 30 % de peso a
  la explicabilidad, esa pérdida no se compensa. Queda **segundo a una centésima** (≈ 0,91 frente a ≈ 0,92).
- **No gana la SVM** porque es la más lenta (4,199 s por fold), predice unas 50 veces más lento (397,4 ms frente a
  7,3 ms por 1000) y es **caja negra total**: cuesta más y acierta menos.
- **No gana el `baseline`** (AUC 0,500): está en la tabla para demostrar que los demás **sí** aportan. Es explicable y
  baratísimo, pero no sabe nada; por eso el cuaderno lo excluye como campeón.

**Análisis de sensibilidad (¿cambia el campeón si cambian los pesos?): sí, entre dos modelos.**

| Escenario (rendimiento / explicabilidad / coste) | Campeón | Puntuación |
|---|---|---|
| **0,50 / 0,30 / 0,20 (los acordados)** | **`logistica`** | ≈ 0,92 |
| 0,80 / 0,10 / 0,10 (solo rendimiento) | `logistica` | ≈ 0,97 |
| 0,40 / 0,40 / 0,20 (equilibrado) | `arbol_podado` | ≈ 0,92 |
| 0,20 / 0,60 / 0,20 (explicabilidad primero) | `arbol_podado` | ≈ 0,95 |
| 0,30 / 0,20 / 0,50 (coste primero) | `logistica` | ≈ 0,94 |
| 1,00 / 0,00 / 0,00 (rendimiento puro) | `logistica` | 1,000 |
| 0,20 / 0,80 / 0,00 (explicabilidad pura) | `arbol_podado` | ≈ 0,97 |

Con el coste fijado en el 20 %, el barrido fino sitúa la **frontera en ≈ 32–33 % de explicabilidad**: por debajo gana la
logística (hasta 0,30) y a partir del **35 %** gana el árbol podado.

**Lectura para el cliente:** la decisión **sí depende de lo que valore usted**, pero solo entre dos candidatos. Si la
explicabilidad pesa un tercio o más, **el campeón debe ser el árbol podado**, que además es baratísimo y se lee como
reglas («reserva con más de X días de antelación y sin depósito → riesgo alto»). Los modelos de **caja negra no ganan en
ningún escenario razonable**: su ventaja de rendimiento es demasiado pequeña.

## 4. Datos de entrenamiento

- **Fuente:** `reservas_turisdata.csv`, el conjunto **oficial y sintético** del curso (hotel de Canarias). El fichero
  **viaja dentro de la entrega**, en `datos/reservas_turisdata.csv`, y es **idéntico byte a byte** al del repositorio del
  curso (SHA256 `1fc331febfacdec07b75ef4de7e6256ed5a5f0ce40cc7d1276ae9d90b90bc3bb`). El cuaderno lo lee de ahí y, si no lo
  encontrara, lo descargaría solo desde
  `https://raw.githubusercontent.com/cCoolBoox/IFCD107-alumnado/main/datos/reservas_turisdata.csv`.
- **Tamaño:** **6000 reservas**; **4800** para entrenar y validar y **1200** de test, apartadas con partición
  estratificada (la tasa de cancelación es la misma en los dos trozos).
- **Variable objetivo:** `cancelada` → 3246 no canceladas (**54,1 %**) y 2754 canceladas (**45,9 %**). Clases
  razonablemente equilibradas: por eso se usa **AUC** (y AP como apoyo) y no hace falta remuestrear.
- **Variables usadas (15), todas disponibles en el momento de reservar:** `antelacion_dias`, `noches`, `adultos`,
  `ninos`, `precio_noche`, `peticiones_especiales`, `cliente_repetidor`, `cancelaciones_previas`, `temporada_alta`
  (derivada del mes de llegada), `tipo_habitacion`, `regimen`, `canal`, `pais_origen`, `tarifa`, `deposito`.
- **Variables excluidas (y por qué):**
  - `id_reserva`: identificador; no aporta señal y permitiría memorizar reservas concretas.
  - `fecha_reserva` y `fecha_llegada` **en bruto**: con pocos meses de datos el modelo aprendería efectos de calendario
    que no se repiten; de las fechas solo se conserva `temporada_alta`.
  - `cancelada`: es la respuesta (incluirla sería fuga de información).
- **Valores ausentes:** solo `pais_origen` (138 de 6000, un 2,3 %); se imputan, no se borran filas.
- **Limitaciones de los datos:** son **sintéticos**; un solo hotel; un periodo corto; **no hay ninguna variable
  económica real** (ni precio de la competencia ni política de cancelación ni eventos); no recogen el efecto de haber
  llamado al cliente (llamar cambia su comportamiento).

## 5. Rendimiento

- **Validación cruzada (solo train, 5 folds, `SEMILLA = 42`):** **AUC 0,7546 ± 0,0136** · **AP 0,7183**.
- **Test oficial del reto (una sola evaluación por ejecución, solo con el campeón):** **AUC 0,7623**. La diferencia con la
  validación (+0,008) está dentro de la desviación: **no hay sobreajuste**. En `leaderboard_S08.csv`, `auc_test` tiene
  valor **en una única fila**.
- **Verificación final independiente (pre-declarada):** con el **campeón ya congelado** (mismo algoritmo,
  hiperparámetros, preprocesado y pesos) y una **partición nueva** de las 6000 reservas (80/20 estratificado,
  `SEMILLA_CONFIRMACION = 2026`, semilla no usada antes en el cuaderno), el AUC es **0,7673**, es decir **+0,0050**
  respecto al test oficial. Procedimiento fijado **antes** de mirar el resultado y **una sola mirada**. Este valor **no se
  escribe en el CSV**: es información adicional, no una segunda oportunidad de elegir.
- **Transparencia sobre el proceso:** durante el desarrollo el cuaderno se ejecutó completo **8 veces** (6 en desarrollo y
  2 de cierre), de modo que el AUC de test se recalculó en cada una. Los resultados entregados son los de la **última**
  ejecución. Esto **no contamina** la estimación porque **ninguna decisión** se tomó mirando el test: variables
  (plantilla oficial, excluidas por fuga), hiperparámetros (`GridSearchCV`/`RandomizedSearchCV` con 5 folds sobre
  `X_train`), modelos del *leaderboard* (criterio del enunciado), pesos (acuerdo con el cliente) y campeón
  (`puntuacion_global` con AUC de validación cruzada). El valor ha sido **idéntico en todas las ejecuciones (0,7623)**,
  porque depende de las semillas y no de nuestras preferencias.
- **Incertidumbre de las métricas (5 particiones distintas de los folds, solo train):** `logistica` 0,7533 ± 0,0009
  (rango 0,7520–0,7546); `lightgbm_ajustado` 0,7474 ± 0,0012; `lightgbm` 0,7448 ± 0,0012; `arbol_podado` 0,7190 ± 0,0006.
  El orden es estable, pero la ventaja de la logística sobre el *boosting* (0,008) es del tamaño del error típico de la
  media (± 0,006): **no es una superioridad demostrable**. Por eso **no se debe prometer una cifra exacta**: lo honesto
  es decir **«AUC en torno a 0,75, con una dispersión de ± 0,02 según la partición»**.
- **Umbral de decisión: 0,25** (se avisa si la probabilidad de cancelación supera el 25 %), heredado del informe del
  Sprint 7: **una cancelación no prevista cuesta más caro que una falsa alarma** (la habitación se queda vacía). Con ese
  umbral, en validación cruzada sobre train: **recall 0,93** (avisamos del 93 % de las cancelaciones reales) y
  **precisión 0,54** (de cada 100 avisos, 54 se cumplen). Es un intercambio deliberado: **avisar de más** antes que
  perder una cancelación.
- **Rendimiento por subgrupos** (predicciones fuera de fold sobre train; **el test no se vuelve a mirar**):

| Canal | Reservas | Cancelan de verdad | Avisadas | AUC |
|---|---|---|---|---|
| `web_intermediaria` | 2413 | 53,5 % | **89,8 %** | 0,737 |
| `agencia` | 964 | 43,7 % | 79,7 % | 0,755 |
| `empresa` | 261 | 42,9 % | 75,9 % | 0,695 |
| `directo` | 1162 | 32,5 % | **55,5 %** | 0,750 |

| País | Reservas | Cancelan | Avisadas | AUC |
|---|---|---|---|---|
| ES | 1314 | 45,3 % | 76,3 % | 0,760 |
| UK | 1194 | 47,8 % | 80,9 % | 0,739 |
| DE | 676 | 45,3 % | 78,1 % | 0,761 |
| otros | 475 | 46,1 % | 79,4 % | 0,750 |
| Nórdicos | 331 | 45,3 % | 81,0 % | 0,751 |
| NL | 290 | 44,8 % | 75,9 % | 0,749 |
| IT | 229 | 48,5 % | 83,8 % | 0,781 |
| FR | 183 | 46,4 % | 75,4 % | 0,810 |
| *(sin dato)* | 108 | 33,3 % | 79,6 % | 0,693 |

  **Diferencias observadas:** el AUC por canal va de 0,695 a 0,755 y por país de 0,693 a 0,810; en todos los grupos el
  modelo bate claramente al azar (0,5). Los grupos con **menos reservas** (FR, IT, sin dato) tienen las métricas más
  inestables: con pocos casos, un puñado de aciertos mueve el número. Las diferencias de tasa de aviso (55,5 %–89,8 %
  por canal) reflejan **diferencias reales de cancelación**, no un sesgo del modelo.

## 6. Uso previsto y usos NO previstos

- **Uso previsto:** **priorizar** las llamadas, correos de recordatorio o gestiones de *overbooking* del equipo de
  reservas, empezando por las reservas con probabilidad ≥ 0,25 y por las de mayor probabilidad. El aviso es una
  **ayuda a la decisión**: siempre lo interpreta y lo valida una persona.
- **NO usar para:**
  - **Denegar o cancelar reservas** de forma automática.
  - **Cobrar más, exigir depósitos distintos o aplicar condiciones peores** a un país, un canal o un tipo de cliente
    por lo que diga el modelo.
  - **Priorizar negativamente a clientes por su nacionalidad** o cualquier otra característica sensible.
  - **Sustituir el criterio humano** en decisiones con impacto económico para el cliente.
  - **Decidir sobre clientes reales** con este prototipo, que está entrenado con datos **sintéticos**.
  - Usarlo como sistema de *scoring* de clientes o para puntuar personas: predice **reservas**, no personas.

## 7. Explicabilidad

La logística se explica con sus **coeficientes convertidos en *odds ratio*** (`exp(coeficiente)`). Como las variables
numéricas están escaladas, cada *odds ratio* se lee **por cada desviación típica**, no por unidad. Hay además una
**importancia por permutación** (cuánto baja el AUC al desordenar cada variable), calculada sobre una parte del train que
el modelo no ha visto.

**Variables que reducen el riesgo de cancelación:**

| Variable | *Odds ratio* | Cómo se lo contamos a recepción |
|---|---|---|
| `deposito_total` | **0,43** | Un depósito total reduce el riesgo a **menos de la mitad** |
| `canal_directo` | **0,54** | La reserva directa es mucho más segura que la de intermediaria |
| `tarifa_no_reembolsable` | **0,60** | La tarifa no reembolsable baja el riesgo un 40 % |
| `precio_noche` | 0,71 | Por cada ≈ 34 € más de precio, el riesgo baja algo |
| `tipo_habitacion_estandar` | 0,78 | La habitación estándar se cancela menos que las caras |
| `peticiones_especiales` | 0,82 | Quien pide extras suele estar más comprometido con el viaje |

**Variables que aumentan el riesgo:**

| Variable | *Odds ratio* | Cómo se lo contamos a recepción |
|---|---|---|
| `antelacion_dias` | **2,14** | Por cada ≈ 63 días más de antelación, el riesgo **se duplica**: la señal más fuerte |
| `deposito_sin_deposito` | **1,87** | Sin depósito, el riesgo casi se duplica |
| `canal_web_intermediaria` | **1,62** | Las reservas de intermediaria online son las más frágiles |
| `tarifa_flexible` | 1,34 | La tarifa flexible se cancela más (es libre) |
| `temporada_alta` | 1,30 | La temporada alta cancela algo más |
| `cancelaciones_previas` | 1,16 | Haber cancelado antes sube un poco el riesgo |

**Importancia por permutación (caída del AUC al desordenar cada variable):** `antelacion_dias` **0,099** ≫ `deposito`
**0,065** > `canal` **0,042** > `tarifa` **0,030** > `precio_noche` 0,018; a partir de ahí, por debajo de 0,007
(`cliente_repetidor`, `peticiones_especiales`, `cancelaciones_previas`, `tipo_habitacion`, `temporada_alta`,
`pais_origen`, `regimen`, `ninos`, `noches`, `adultos`). Las tres últimas están en ≈ 0 o en negativo: son **ruido** para
esta predicción.

**Frase para el gerente:** *«El modelo se fija sobre todo en **cuándo** y **cómo** se reservó, no en quién reserva: las
reservas **muy anticipadas, sin depósito, por canal intermediario y con tarifa flexible** son las que más se cancelan. Lo
que más protege es **pedir depósito**.»* Es una explicación que se puede dar en una servilleta, y coincide con lo que ya
intuía el equipo de reservas.

## 8. Riesgos e IA responsable

- **Datos sintéticos:** este modelo se ha entrenado con datos **generados para el curso**. Las cifras no describen
  clientes reales y **no se puede usar con clientes reales** sin reentrenar con datos propios y volver a validar.
- **El país de origen es una variable sensible.** Es la gran pregunta: ¿estamos diciendo que unos países cancelan más?
  Lo hemos **medido**: su importancia por permutación es **0,0010** (la décima de quince variables) y el AUC por país va
  de 0,693 a 0,810, con tasas de aviso del 75 % al 84 %. **El modelo apenas usa el país y no trata a ningún grupo de
  forma radicalmente distinta**, pero el riesgo **no es cero**: una diferencia pequeña puede bastar para tratar distinto
  a un cliente. Por eso está **prohibido** cualquier uso del modelo que implique condiciones distintas por nacionalidad.
- **El canal es un sesgo más probable que el país.** Se avisa al **89,8 %** de las reservas de `web_intermediaria` y al
  **55,5 %** de las directas. En parte es real (cancelan más), pero la mayoría de las avisadas de la web **no iba a
  cancelar**: la precisión global es 0,54. Consecuencia práctica: **la sobrecarga de avisos cae sobre un tipo de
  reserva**, y el equipo debe saberlo para no «castigar» al cliente de intermediaria.
- **Impacto de los errores en las personas:** una **falsa alarma** es un cliente que sí venía y recibe una llamada de
  más (o, si se sobrevende, un traslado de habitación). Una **cancelación no vista** es una habitación vacía. El modelo
  está calibrado para el segundo error, así que **debe usarse como recordatorio, nunca como sanción**.
- **Quién revisa las decisiones:** siempre una **persona** del equipo de reservas. Ninguna decisión automática; ninguna
  consecuencia económica para el cliente sin intervención humana.
- **Uso de IA en el desarrollo (declaración):** se usó un asistente de IA para entender hiperparámetros, redactar y
  revisar los textos y generar preguntas de defensa. **Todo lo que produjo se ejecutó y se comprobó**: las cifras de
  esta ficha salen del cuaderno entregado y del CSV, no del asistente; los pesos 50/30/20 y su justificación se
  acordaron con la «voz del cliente»; y se **descartó** una sugerencia de la IA que proponía comparar varios modelos en
  el test, porque incumple la regla de oro. Los datos son sintéticos: no se compartió ningún dato personal ni clave.
- **Medidas pendientes:** medir el **efecto de llamar** (interviene sobre el resultado, cambia el comportamiento del
  cliente), revisar la calibración de probabilidades y volver a validar con datos reales del hotel antes de cualquier
  uso en producción.

## 9. Mantenimiento

- **Qué vigilar en producción (deriva):**

| Qué se mide | Umbral de alarma | Frecuencia |
|---|---|---|
| Tasa de cancelación **real** vs. **prevista** (media de `predict_proba`) | Desviación > **5 puntos porcentuales** durante 2 meses | Mensual |
| **AUC** recalculado con las reservas ya cerradas del mes | **AUC < 0,72** (por debajo de la banda 0,75 ± 0,02) | Trimestral |
| Reparto de **canales y tarifas** frente al del entrenamiento | Cambio > **10 %** en un canal | Mensual |
| **Recall** y **precisión** con el umbral 0,25 revisados | **Recall < 0,85** | Trimestral |
| Distribución de `antelacion_dias`, `precio_noche` y `deposito` | Cambio claro de media o de proporciones | Mensual |

- **Cuándo reentrenar:** al cumplirse **cualquiera** de los umbrales anteriores, o **como máximo cada 12 meses** aunque
  no salte ninguna alarma. Reentrenar es volver a ejecutar el cuaderno con datos actualizados: **menos de un minuto de
  ordenador** con 6000 reservas y un modelo de 4,1 KB.
- **Responsable:** la persona de **revenue management / reservas** de TurisData, con revisión técnica en cada
  reentrenamiento. Debe quedar **una persona con nombre y apellidos** identificada al desplegar.
- **Coste estimado de mantenimiento:** unas **2 horas al mes** de revisión de indicadores y **media jornada al año** para
  reentrenar y volver a validar. Es el modelo más barato del duelo: la SVM o el bosque exigirían además vigilar el
  tamaño del artefacto (11,6 MB en el bosque) y la calibración de probabilidades.
- **Plan B:** si la deriva hiciera bajar el AUC de 0,72, el modelo de recambio ya está preparado y evaluado: el
  **`arbol_podado`** (AUC 0,7194, explicabilidad 5, 10,9 KB), con la misma tabla y el mismo procedimiento.

## 10. Cómo reproducirlo

1. Abrir `reto_S08.ipynb` en Google Colab (*Archivo → Subir cuaderno*) o en Jupyter, **en la misma carpeta** que
   `datos/reservas_turisdata.csv` (los dos viajan juntos en la entrega).
2. *Entorno de ejecución → Reiniciar y ejecutar todo* (tarda un par de minutos; en un portátil de prueba, 1,4 min). El
   cuaderno lee `datos/reservas_turisdata.csv` de su propia carpeta y solo lo descargaría del repositorio del curso si no
   lo encontrara: **no depende de ninguna carpeta externa**.
3. Debe salir **el mismo leaderboard y el mismo campeón**: `logistica`, AUC en validación cruzada **0,7546** y **AUC en
   test 0,7623**; y, en la verificación independiente, **0,7673**. El propio cuaderno escribe `leaderboard_S08.csv`.
4. **Semilla:** `SEMILLA = 42` (validación cruzada y modelos), `SEMILLA_TEST = 7` (partición oficial del test) y
   `SEMILLA_CONFIRMACION = 2026` (verificación independiente, que no altera la partición oficial).
   **Versiones:** las del apartado 2. Con otras versiones de las librerías los AUC pueden variar en el último decimal y
   los **tiempos de ajuste y predicción cambian siempre**, con lo que la nota de coste y la puntuación global pueden
   moverse unas centésimas. El **campeón no cambia** en ninguna de las 8 ejecuciones realizadas.
