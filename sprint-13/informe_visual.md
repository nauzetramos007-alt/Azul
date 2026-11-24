# Informe visual · Regresión logística de cancelaciones para TurisData Canarias

**Para:** Dirección (Marcos) · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Fecha:** 25/11/2026 · **Versión:** 1

---

## TITULAR: Avisar y pedir depósito a las reservas con 40 % o más de riesgo de cancelar ahorra unos 15.690 € por cada 1.500 reservas

## Los cuatro gráficos

![Panel de una página: matriz de confusión, curva ROC, importancia de variables y ahorro en euros](informe_visual_panel.png)

| ¿Qué falla y cuánto? | ¿Podemos fiarnos del modelo? |
|---|---|
| **Detectamos 76 % de las cancelaciones; avisamos por error al 43 % de quien no cancela** — Gráfico 1: matriz de confusión (en %) | **Ordena el riesgo mucho mejor que el azar (AUC 0,74), pero no es infalible** — Gráfico 2: curva ROC |
| Dejar escapar una cancelación cuesta 50 € y una falsa alarma 30 €, así que aceptamos avisar de más antes que dejar escapar reservas: **de cada 10 avisos, 6 son cancelaciones reales y 4 son falsas alarmas**. | El **AUC** es la probabilidad de que el modelo dé más riesgo a una reserva que cancela que a una que no: 0,50 sería azar y 1,00 sería perfecto. Aquí sale 0,74. |
| **¿Qué mueve el resultado?** | **¿Cuánto vale?** |
| **Lo que más pesa en una cancelación: la antelación de la reserva** — Gráfico 3: importancia de variables | **Con el modelo perdemos 15.690 € menos en 1.500 reservas** — Gráfico 4: ahorro en € |
| Si se desordena esa variable, el modelo pierde **0,099 puntos de AUC** —la misma nota de 0,5 a 1 explicada en el gráfico 2—, más del doble que el depósito (0,044) y el canal de venta (0,043). **Pesar en el modelo no es causar.** | Supuestos: 50 € por cancelación no detectada y 30 € por falsa alarma (hipótesis del equipo, no dato del hotel). Sin modelo 34.400 €; con modelo 18.710 €. |

## Tres viñetas

- **Qué hemos hecho:** un modelo que estima la probabilidad de que cada reserva se cancele, entrenado con 3.600 reservas y probado con 1.500 que no había visto (AUC 0,74, donde 0,50 es azar y 1,00 sería perfecto).
- **Qué recomendamos:** que **Ingresos y recepción** contacten y pidan depósito a toda reserva con **40 % o más** de probabilidad de cancelar, desde el próximo lunes. Con esa regla detectamos **76 %** de las cancelaciones y el coste baja de **34.400 €** a **18.710 €** (**15.690 € menos**, unos 10 € por reserva); con el umbral 0,50 de siempre serían 20.340 €.
- **Qué límites tiene:** los datos son **sintéticos**, así que no son cifras del negocio real; de cada 10 avisos **4 son falsas alarmas**; la detección varía **35 puntos entre canales** (del **85 %** en la web intermediaria al **50 %** en el directo), así que **no debe usarse para negar reservas**, solo para priorizar avisos; se revisa cada trimestre.

## IA responsable

**Riesgo:** el modelo avisa mucho más en unos canales que en otros —detecta el **85 %** en «web_intermediaria» y solo el **50 %** en «directo», y en la web intermediaria avisa por error al **58 %** de quien sí venía (en el directo, al **26 %**)—, de modo que esos clientes recibirían más presión comercial sin motivo. **Medida:** solo **priorizar avisos y pedir depósito**; **nunca** negar reservas ni cambiar precios; se vuelve a medir por canal y por país cada trimestre (hoy la detección por país va del 74 % al 87 %). **Uso de la IA:** se pidió ayuda para explicar la importancia por permutación, revisar la redacción de los títulos y hacer de lector no técnico en la prueba de los 30 segundos; se comprobó que **cada cifra sale de las variables del cuaderno**, que todo se calcula sobre el test y que el modelo y el umbral se eligieron en validación. Se descartó un borrador de título («el depósito evita las cancelaciones») porque el gráfico mide lo que **pesa**, no la causa. Datos sintéticos.

## Pie

Datos: `reservas_turisdata.csv` (sintéticos, n = 6.000, llegadas del 2024-01-13 al 2026-12-04; test = 1.500) · Modelo: **regresión logística** · Umbral: **0,40** · Semilla: **42** · Notebook: `informe_visual.ipynb` · Costes supuestos: FN 50 €, FP 30 € · Límites: datos sintéticos; no usar para negar reservas · Versiones: Python 3.12.4, numpy 2.0.0, pandas 2.2.2, scikit-learn 1.9.1, matplotlib 3.9.0, seaborn 0.13.2 · **Responsable:** EQUIPO AZUL · Nauzet y Juanjo

---

### Lista de comprobación antes de entregar

- [x] ¿Entiende la decisión una persona no técnica en 30 segundos? — Sí: un lector independiente que no había visto la página dijo «que recepción e Ingresos llamen y pidan depósito, desde el lunes, a toda reserva con riesgo de cancelar del 40 % o más: como lista de prioridades, nunca para rechazar reservas».
- [x] ¿Cada título dice algo que se pueda **discutir** (una conclusión), no solo describe? — Los cuatro títulos llevan cifra y afirmación.
- [x] ¿Barras desde 0, ejes con nombre y unidades, colores con sentido? — Eje del ahorro desde 0, ocho ejes con nombre, gris = sin modelo / verde = con modelo / azul = modelo.
- [x] ¿Métricas del **test**, no del entrenamiento? — Todo sale de las 1.500 reservas de prueba; modelo y umbral se eligieron en las 900 de validación.
- [x] ¿Las cifras del texto coinciden con las del gráfico? — Revisadas una por una contra la salida del cuaderno (§9 del notebook).
- [x] ¿Figura al menos un límite y un riesgo? — Viñeta de límites y sección «IA responsable».
- [x] ¿Cabe en una página y se lee proyectada? — Titular + tabla de cuatro casillas + tres viñetas + pie.

### Reglas de oro de comunicación de datos

1. **Un gráfico, un mensaje.** 2. **El título es la conclusión.** 3. **Ejes honestos** (barras desde 0). 4. **Color con sentido**: uno para destacar, gris para el resto; accesible a daltónicos. 5. **Nada de 3D ni tartas** de más de 3 trozos. 6. **Etiqueta directa** de los valores. 7. **Di lo que no sabes**: tamaño de la muestra, incertidumbre, límites.

---

## Revisión con la rúbrica

**Revisado por:** Juanjo (revisión cruzada: no escribió el texto del informe; Nauzet revisó el cuaderno y el panel) · **Fecha:** 25/11/2026

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | 4 | Cuatro gráficos calculados sobre las 1.500 reservas de prueba, con barras desde 0, sin 3D y tres colores con sentido; el ahorro del gráfico (15.690 €) coincide con la celda de cálculos; compara dos modelos y dos umbrales (logística 18.710 € y 20.340 €; bosque 19.010 € y 21.170 €) y justifica el 0,40 con los costes de validación. |
| Reproducibilidad | 4 | Se ejecutó el cuaderno de arriba abajo, sin internet y con `SEMILLA = 42`: salieron el mismo PNG (idéntico byte a byte) y las mismas cifras; el pie indica datos, modelo, umbral, semilla y versiones, y el PNG va junto al informe. |
| Análisis y comunicación al cliente | 4 | El titular dice qué hacer, a quién y con qué efecto en euros; los cuatro títulos son conclusiones; el lector independiente entendió la misma decisión en 30 segundos; las cifras del texto coinciden con las del gráfico y el ahorro está cuantificado con recomendación accionable (quién, cuándo, con qué umbral) y sus límites. Tras esa prueba se reescribieron dos frases con jerga (se quitó «AP 0,72» y se explicó el AUC en la misma casilla). |
| IA responsable | 4 | Riesgo específico con cifras (falsas alarmas del 58 % en la web intermediaria frente al 26 % en el directo; detección del 85 % frente al 50 %; por país del 74 % al 87 %) y medida concreta («solo priorizar avisos, nunca negar reservas», revisión trimestral); se dice qué se pidió a la IA y qué se revisó, y que los datos son sintéticos. |

**Lo primero que mejoraríamos:** calcular el ahorro con los costes reales del hotel (los 50 €/30 € son una hipótesis) y probar **un umbral distinto por canal**, porque la web intermediaria recibe el doble de falsas alarmas que el canal directo.
