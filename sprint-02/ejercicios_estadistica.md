# Hoja de ejercicios 2 · Estadística, probabilidad, Bayes, muestreo y sesgo — respuestas

**Equipo:** Azul · **Fecha:** 23/10/2026 · **Personas:** Nauzet y Juanjo

> Respuestas de la hoja 2 del sprint 2 (UD 1a.5). El mínimo básico pedido son **E1, E2, E6, E8 y E10**; el resto va como extra. Cada cifra lleva su operación a la vista para que cualquiera pueda rehacerla.

## Bloque A · Estadística descriptiva

### E1 ★ · Media, mediana y cuartiles

Datos (ingresos en €): 90, 95, 100, 100, 105, 110, 120, 480.

- **a)** Media: 1.200 ÷ 8 = **150 €**. Mediana: los dos del medio son 100 y 105 → (100 + 105) ÷ 2 = **102,5 €**.
  Describe mejor «una reserva normal» la **mediana**: casi todas las reservas están alrededor de 100 € y la media no se parece a ninguna, porque la ha subido la de 480 €.
- **b)** Mitad de abajo: 90, 95, 100, 100 → Q1 = (95 + 100) ÷ 2 = **97,5**. Mitad de arriba: 105, 110, 120, 480 → Q3 = (110 + 120) ÷ 2 = **115**. IQR = 115 − 97,5 = **17,5 €**.
- **c)** Regla: atípico si supera Q3 + 1,5·IQR = 115 + 1,5·17,5 = 115 + 26,25 = 141,25. Como 480 > 141,25, **sí es un dato atípico** (*outlier*).
- **d)** Sin el 480: quedan 7 datos que suman 1.200 − 480 = 720; 720 ÷ 7 ≈ **102,9 €**. La media baja de 150 a 102,9: **unos 47 € menos**. Una sola reserva rara cambia mucho la media y casi nada la mediana.

### E2 ★ · Varianza y desviación típica

Datos (noches): 2, 4, 4, 4, 5, 5, 7, 9.

- **a)** Suma 40 ÷ 8 = **5 noches** de media.
- **b)** Diferencias a la media: −3, −1, −1, −1, 0, 0, 2, 4; cuadrados: 9, 1, 1, 1, 0, 0, 4, 16; suma 32.
  Varianza = 32 ÷ 8 = **4**; desviación típica = √4 = **2 noches**.
- **c)** Si los 8 datos son una muestra: 32 ÷ 7 ≈ **4,57** de varianza y √4,57 ≈ **2,14** de desviación: un poco mayor, porque dividir entre n − 1 corrige que la muestra tiende a quedarse corta.
- **d)** Una reserva típica se aleja unas **2 noches** de la media de 5: la mayoría de las estancias están entre unas 3 y unas 7 noches.

## Bloque B · Probabilidad y distribuciones

### E3 ★★ · Probabilidad condicionada

Datos: 200 reservas; 120 directas (30 canceladas) y 80 de la intermediaria (24 canceladas).

- **a)** Tabla de contingencia:

| | Cancelada | No cancelada | Total |
|---|---|---|---|
| Directa | 30 | 90 | 120 |
| Intermediaria | 24 | 56 | 80 |
| **Total** | **54** | **146** | **200** |

- **b)** P(cancelada) = 54 ÷ 200 = **0,27 (27 %)**; P(cancelada | directa) = 30 ÷ 120 = **0,25 (25 %)**; P(cancelada | intermediaria) = 24 ÷ 80 = **0,30 (30 %)**.
- **c)** Partimos de las 54 canceladas: 24 son de la intermediaria → 24 ÷ 54 ≈ **0,444 (44 %)**.
- **d)** Si «canal» y «cancelación» fueran independientes, las tres probabilidades serían iguales; son 0,25, 0,30 y 0,27, así que **no son independientes**, aunque la diferencia es pequeña y con solo 200 datos podría ser casualidad.

### E4 ★★ · Distribución binomial

Probabilidad de cancelar 0,2 por reserva, 10 reservas flexibles.

- **a)** Esperanza = 10 · 0,2 = **2 cancelaciones** de media.
- **b)** P(2) = C(10,2)·0,2²·0,8⁸ = 45 · 0,04 · 0,168 ≈ **0,30 (30 %)**.
- **c)** P(0) = 0,8¹⁰ ≈ **0,107 (11 %)**.
- **d)** P(al menos una) = 1 − 0,107 ≈ **0,893 (89 %)**.

### E5 ★★ · Distribución normal

Ocupación con media 70 % y desviación típica 10 puntos.

- **a)** El 95 % está dentro de 2 desviaciones: 70 − 2·10 = 50 y 70 + 2·10 = 90 → **entre el 50 % y el 90 %**.
- **b)** z = (95 − 70) ÷ 10 = **2,5**: ese día está 2,5 desviaciones por encima de la media (es muy poco habitual).
- **c)** 0,6 % = 0,006; 0,006 · 365 ≈ **2,2 días al año** (unos 2).
- **d)** La ocupación **no puede pasar del 100 %**, pero la campana normal sí da probabilidad a valores mayores. Es una **aproximación**: cerca del tope del 100 %, el modelo deja de ser válido.

### E6 ★ · Distribución uniforme

Llegadas entre las 16:00 y las 20:00 (4 horas posibles, todas igual de probables).

- **a)** Antes de las 17:30 hay 1,5 horas favorables: 1,5 ÷ 4 = **0,375 (37,5 %)**.
- **b)** Entre las 18:00 y las 19:00 hay 1 hora favorable: 1 ÷ 4 = **0,25 (25 %)**.
- **c)** Si todo es parejo, la hora media es el punto de en medio: **las 18:00**.

## Bloque C · Teorema de Bayes

### E7 ★★★ · El detector de reservas fraudulentas

1 % de fraude; si es fraude, salta el 90 %; si no lo es, salta el 5 %.

- **a)** Con 10.000 reservas: **100** fraudulentas y 9.900 honestas. Alarmas verdaderas: 90 % de 100 = **90**. Falsas alarmas: 5 % de 9.900 = **495**.
- **b)** Alarmas totales: 90 + 495 = 585. Fraude real entre las alarmas: 90 ÷ 585 ≈ **0,154 (15,4 %)**: solo unas 15 de cada 100 alarmas son fraude.
- **c)** Confunde «si es fraude, salta el 90 %» con «si salta, es fraude el 90 %» (son probabilidades condicionadas distintas) y olvida que el fraude es raro: aunque la falsa alarma sea pequeña, las reservas honestas son muchas y sus falsas alarmas (495) superan a las verdaderas (90).
- **d)** Con 10 % de fraude: 1.000 fraudulentas y 9.000 honestas → 900 alarmas verdaderas y 450 falsas; 900 ÷ 1.350 ≈ **0,667 (67 %)**. Cuanto más frecuente es el fraude, más fiable es la alarma.
- **e)** P(A) = 0,9·0,01 + 0,05·0,99 = 0,009 + 0,0495 = 0,0585; P(F | A) = 0,009 ÷ 0,0585 ≈ **0,154 (15,4 %)**, el mismo resultado.

## Bloque D · Muestreo y sesgo

### E8 ★★ · ¿Qué sesgo tiene esta muestra?

- **a)** Encuesta a la salida solo a quienes pasan por el desayuno: **falta** quien se va temprano o no desayuna (quizá con prisa o más molesto). **Sesgo de selección**. Mejora: preguntar a una **muestra aleatoria de todos los que salen**.
- **b)** Media de las reseñas online: **faltan** quienes no escriben (la mayoría, que está «normal»). **Autoselección**: escriben sobre todo los muy contentos o los muy enfadados. Mejora: invitar a una **muestra aleatoria de todos los huéspedes**.
- **c)** «Los alojamientos con más de 10 años tienen buena valoración, luego la buena valoración garantiza durar»: **faltan los alojamientos que cerraron**. **Sesgo de supervivencia**. Mejora: **incluir también los que cerraron** y comparar sus valoraciones.
- **d)** Correo a «quienes dejaron su email en la web»: **faltan** quienes no lo dejaron (suelen estar menos comprometidos). **Autoselección** y además una pregunta que invita a decir que sí. Mejora: muestra **aleatoria**, pregunta **neutra** con **escala** de 1 a 5.

### E9 ★★ · Tamaño de muestra y margen de error

400 huéspedes al azar; el 62 % volvería.

- **a)** Error típico: √(0,62 · 0,38 ÷ 400) = √0,000589 ≈ **0,0243** (unos 2,4 puntos).
- **b)** Intervalo del 95 %: 0,62 ± 1,96·0,0243 = 0,62 ± 0,0476 → **entre el 57,2 % y el 66,8 %**.
- **c)** Para ±2 puntos: n = (1,96 · 0,5 ÷ 0,02)² = 49² = **2.401 personas** (unas 2.400).
- **d)** El margen depende de 1/√n: con 4 veces más muestra, √4 = 2, así que el margen **se reduce a la mitad**.

## Bloque E · Correlación, causalidad y contraste

### E10 ★★ · ¿Correlación o causalidad?

- **a)** «Los meses con más helados vendidos tienen más reservas»: **tercera variable**, la **temporada alta** (hace más calor, hay más gente y se venden más helados y más reservas). Se comprobaría comparando **semanas de la misma temporada** con y sin helados regalados.
- **b)** «Los hoteles con más personal reciben más quejas»: **tercera variable**, el **tamaño del hotel** (un hotel grande tiene más personal, más huéspedes y más quejas en total); o **causalidad inversa**: contratan más personal donde ya hay más problemas. Se comprobaría comparando **quejas por cada 100 huéspedes**.
- **c)** «Cuanto más gastamos en publicidad, más reservas tenemos»: **tercera variable**, la **demanda o temporada** (se gasta más cuando se espera más gente); o **causalidad inversa** (se invierte porque ya hay muchas reservas). Se comprobaría con un **experimento**: lanzar la campaña solo en algunas islas o semanas **elegidas al azar** y comparar con las que no la tienen (grupo de control).

### E11 ★★★ · Prueba A/B en la web

Versión A: 20 reservas de 200 visitantes. Versión B: 30 de 200.

- **a)** Tasas: A = 20 ÷ 200 = **10 %**; B = 30 ÷ 200 = **15 %**; diferencia = **5 puntos**.
- **b)** Error típico de la diferencia: √(0,10·0,90 ÷ 200 + 0,15·0,85 ÷ 200) = √(0,00045 + 0,0006375) = √0,0010875 ≈ **0,033**.
- **c)** Intervalo del 95 %: 0,05 ± 1,96·0,033 = 0,05 ± 0,065 → **de −1,5 % a +11,5 %**. **Incluye el 0**.
- **d)** **No podemos afirmar que B sea mejor**: la diferencia podría ser casualidad (incluso B podría ser peor). Seguiríamos la prueba con **más visitantes** (unas 700 por versión para notar de forma fiable 5 puntos) y volveríamos a calcular.

### E12 ★★ · Coeficiente de correlación

Cinco alojamientos: fotos en decenas x = 1, 2, 3, 4, 5; reservas en decenas y = 2, 4, 5, 4, 5.

- **a)** x̄ = (1 + 2 + 3 + 4 + 5) ÷ 5 = **3**; ȳ = (2 + 4 + 5 + 4 + 5) ÷ 5 = **4**.
- **b)** Desviaciones de x: −2, −1, 0, 1, 2; de y: −2, 0, 1, 0, 1.
  Σ(x − x̄)(y − ȳ) = 4 + 0 + 0 + 0 + 2 = **6**; Σ(x − x̄)² = 4 + 1 + 0 + 1 + 4 = **10**; Σ(y − ȳ)² = 4 + 0 + 1 + 0 + 1 = **6**.
  r = 6 ÷ √(10·6) = 6 ÷ √60 ≈ **0,775**: relación **positiva y bastante fuerte** (más fotos, más reservas).
- **c)** r² ≈ 0,775² ≈ **0,60**: el **60 %** de la variación de las reservas se explica linealmente por las fotos; el otro 40 %, por otras cosas.
- **d)** Con **solo 5 datos**, un dato distinto puede cambiar mucho el resultado, así que es poco fiable; y **correlación no es causalidad**: puede que los alojamientos mejor gestionados pongan más fotos **y** tengan más reservas sin que las fotos sean la causa.

## Bloque F · Evaluación y paradojas

### E13 ★★ · Cuando el acierto engaña

1.000 reservas, 210 canceladas (21 %). El modelo marca 200 como «se cancelará» y de ellas 120 se cancelan.

- **a)** Matriz de confusión: VP = **120**; FP = 200 − 120 = **80**; FN = 210 − 120 = **90**; VN = 790 − 80 = **710**. Comprobación: 120 + 80 + 90 + 710 = 1.000 ✓.
- **b)** Exactitud = (120 + 710) ÷ 1.000 = **83 %**; precisión = 120 ÷ 200 = **60 %**; recall = 120 ÷ 210 ≈ **57 %**.
- **c)** Un «modelo» que siempre dice «no se cancela» acierta 790 ÷ 1.000 = **79 %** y no detecta ninguna cancelación: la exactitud engaña cuando abunda la clase «no».
- **d)** Depende del coste de cada error: si llamar es barato y perder una reserva es caro, importa el **recall**; si cada llamada molesta o cuesta dinero, importa la **precisión**. Se decide con el cliente.

### E14 ★★★ · Una pequeña paradoja

| | Clientes habituales | Clientes nuevos |
|---|---|---|
| Agencia A | 18 de 20 | 480 de 800 |
| Agencia B | 640 de 800 | 8 de 20 |

- **a)** Habituales: A = 18 ÷ 20 = **90 %**, B = 640 ÷ 800 = **80 %**. Nuevos: A = 480 ÷ 800 = **60 %**, B = 8 ÷ 20 = **40 %**. **A es mejor en los dos tipos de cliente**.
- **b)** Totales: A = (18 + 480) ÷ (20 + 800) = 498 ÷ 820 ≈ **60,7 %**; B = (640 + 8) ÷ (800 + 20) = 648 ÷ 820 ≈ **79,0 %**. Ahora **B parece mejor**.
- **c)** Porque **atienden a clientes distintos**: A atiende casi solo a clientes nuevos (800 de 820), que son los difíciles de convertir; B atiende casi solo a clientes habituales (800 de 820), que son fáciles. B parece mejor porque le tocan los clientes fáciles, no porque trabaje mejor.
- **d)** La comparación justa es **dentro de cada tipo de cliente**. Frase para el director: «A convierte mejor que B con clientes del mismo tipo; B parece mejor porque atiende sobre todo a clientes habituales».
- **e)** Esto es la **paradoja de Simpson**: la tendencia del total se invierte al separar por el tipo de cliente oculto.

---

## Autoevaluación

- [x] Distingo media, mediana y sus efectos con valores atípicos
- [x] Sé calcular probabilidades condicionadas con una tabla
- [x] Sé aplicar Bayes con frecuencias naturales
- [x] Reconozco al menos tres tipos de sesgo de muestreo
- [x] Entiendo qué es un intervalo de confianza y qué no
- [x] Sé explicar por qué correlación no implica causalidad
- [x] Sé explicar la paradoja de Simpson con un ejemplo
