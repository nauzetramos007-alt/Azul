# Análisis de errores · Visión artificial para el cliente (Sprint 11)

**EQUIPO AZUL · Nauzet y Juanjo** · Sprint 11 · Reto «Visión artificial para el cliente» (TurisData Canarias)

> Todas las cifras de este informe salen de la **ejecución real** del cuaderno [`reto_vision_cliente.ipynb`](reto_vision_cliente.ipynb) (celda «Cifras para el informe»), con `SEMILLA = 42`. Entorno: Python 3.12.4 · TensorFlow 2.21.0 · Keras 3.15.1 · scikit-learn 1.9.1 · numpy 2.0.0 (CPU).

## 1. Qué se ha hecho y con qué datos

- **Cliente:** TurisData Canarias. Hoy una persona clasifica a mano las fotos que suben propietarios y huéspedes (hotel, apartamentos, casa rural, camping, piscina). Queremos saber si un modelo puede **pre-clasificarlas** y, sobre todo, **en qué se equivoca** y **cuándo debe revisar una persona**.
- **Qué clasifica el modelo:** cinco clases (`apartamentos`, `camping`, `casa_rural`, `hotel`, `piscina`).
- **Datos y licencia:** el conjunto **sintético** del curso, generado por el propio cuaderno con `semilla=7` (`generar_dataset_sintetico.py`): **dibujos esquemáticos de 48 × 48 px** con ruido y un **12 % de imágenes «ambiguas»** cuyo dibujo se parece más a otra clase que a la de su carpeta. **No son fotos reales**, no hay personas, ni autores, ni licencias de terceros que citar. **60 imágenes por clase** (300 en total): dataset equilibrado (ninguna clase por debajo del 50 % de la mayor, comprobado en la sección 1).
- **Comprobaciones del dataset antes de entrenar:** conteo por clase con `contar_por_clase`, apertura de **las 300 imágenes** con PIL (formato, modo RGB y tamaño 48 × 48) y **verificación de que no hay fuga de información**: ninguna ruta se repite entre entrenamiento, validación y prueba, y las tres partes tienen las cinco clases.
- **Partición:** **180 entrenamiento / 60 validación / 60 prueba** con `SEMILLA = 42`. La **prueba se usó una sola vez** (sección 3); la validación se usó para decidir el **umbral** y para comparar variantes.
- **Modelos comparados:** (1) *transfer learning* con base convolucional preentrenada en una tarea auxiliar de formas y texturas, **congelada**, + cabeza nueva; (2) el mismo modelo tras **fine-tuning** del último bloque (tasa 1e-4); (3) la misma arquitectura **desde cero** como referencia; (4) variante con **aumento de datos**; (5) segunda base **MobileNetV2 con pesos de ImageNet**.

## 2. Resultados

Exactitud de **validación** (es donde se deciden las cosas) y de **prueba**:

| Modelo | Validación | Prueba | F1 macro (prueba) |
|---|---|---|---|
| Transfer · base congelada | 0,867 | — | — |
| **Transfer + fine-tuning** | **0,883** | **0,750** | **0,749** |
| Desde cero (referencia) | 0,867 | 0,683 | 0,679 |
| Transfer + aumento de datos | 0,850 | no se mide (la prueba no se reutiliza) | — |
| MobileNetV2 + ImageNet (base congelada) | 0,917 | no se mide (la prueba no se reutiliza) | — |

Métricas **por clase** en la prueba (60 fotos):

| Clase | Precisión | Recall | F1 | Fotos en la prueba |
|---|---|---|---|---|
| apartamentos | 0,86 | 0,86 | 0,86 | 14 |
| camping | 0,46 | 0,60 | 0,52 | 10 |
| casa_rural | 0,67 | 0,62 | 0,64 | 13 |
| hotel | 0,82 | 0,82 | 0,82 | 11 |
| piscina | 1,00 | 0,83 | 0,91 | 12 |

**Cómo se leen estas cifras.** El modelo acierta el **75,0 %** de la prueba y el F1 macro es **0,749**; la referencia «desde cero» se queda en **68,3 %** y **0,679**, así que el *transfer learning* aporta unos **6,7 puntos** con los mismos datos. Pero el dato más importante está en la columna de recall: hay clases con **0,86** y clases con **0,60** (camping). Con 60 fotos de prueba, **cada error mueve la exactitud 1,7 puntos**: no se deben sobreinterpretar diferencias de uno o dos errores.

## 3. La matriz de confusión

Filas = clase **real**, columnas = clase **predicha** (prueba, 60 fotos):

| real \ predicho | apartamentos | camping | casa_rural | hotel | piscina |
|---|---|---|---|---|---|
| **apartamentos** | 12 | 0 | 0 | 2 | 0 |
| **camping** | 0 | 6 | 4 | 0 | 0 |
| **casa_rural** | 0 | 5 | 8 | 0 | 0 |
| **hotel** | 2 | 0 | 0 | 9 | 0 |
| **piscina** | 0 | 2 | 0 | 0 | 10 |

**Qué se confunde, en una frase:** el modelo se equivoca **15 veces de 60** y los errores se concentran en **dos pares**: **casa rural ↔ camping** (5 fotos reales de casa rural predichas como camping y 4 de camping predichas como casa rural) y **hotel ↔ apartamentos** (2 + 2); el resto son 2 piscinas que se van a camping. La clase con menor recall es **camping (0,60)** y la que peor precisión tiene también es **camping (0,46)**: se lleva errores de las dos direcciones.

## 4. Los errores

Los **15 errores** de la prueba, ordenados de mayor a menor confianza (los primeros son los más peligrosos: el modelo estaba muy seguro y se equivocó). La figura `figuras/errores_prueba.png`, que genera el cuaderno, muestra los 10 primeros con su clase real, la predicha y la confianza.

![Los diez errores con más confianza](figuras/errores_prueba.png)

| Foto | Verdadera | Predicha | Confianza | Hipótesis de causa (se ve en la foto) | Mejora propuesta |
|---|---|---|---|---|---|
| `apartamentos/img_043.png` | apartamentos | hotel | 96 % | El edificio es **más alto que ancho** y con rejilla de ventanas: proporción de hotel. No se ven los balcones que caracterizan a los apartamentos. | Más ejemplos de **apartamentos altos** y acordar con el cliente si la altura define la clase. |
| `camping/img_020.png` | camping | casa_rural | 95 % | Se ve una **casa con tejado rojo a dos aguas** y cuerpo beige sobre el césped: no hay ninguna tienda de campaña. | Revisar a mano las etiquetas de la carpeta `camping` antes de reentrenar (dos personas). |
| `camping/img_045.png` | camping | casa_rural | 95 % | Otra vez una **casa con tejado rojo** (triángulo granate sobre la pared): no aparece la tienda. | Revisar a mano las etiquetas de la carpeta `camping`. |
| `casa_rural/img_046.png` | casa_rural | camping | 94 % | Se ve una **tienda de campaña** (triángulo naranja/amarillo) sobre el césped: no hay casa ni tejado. | Revisar a mano las etiquetas de la carpeta `casa_rural`. |
| `hotel/img_037.png` | hotel | apartamentos | 93 % | Edificio **bajo y ancho**, pegado al césped, con una sola fila de ventanas: proporción de apartamentos. | Más ejemplos de **hoteles bajos**; el aumento de datos no cambia la proporción, aquí lo que faltan son datos. |
| `piscina/img_012.png` | piscina | camping | 92 % | No hay ni agua ni terraza: se ve una **tienda naranja** sobre el césped, es decir, el dibujo de un camping. | Revisar a mano las etiquetas de la carpeta `piscina`. |
| `camping/img_043.png` | camping | casa_rural | 88 % | Casa con **tejado rojo** ocupando el centro de la imagen; ninguna tienda. | Revisar a mano las etiquetas de la carpeta `camping`. |
| `casa_rural/img_025.png` | casa_rural | camping | 87 % | También es una **tienda naranja** sobre el césped: no hay casa. | Revisar a mano las etiquetas de la carpeta `casa_rural`. |
| `casa_rural/img_041.png` | casa_rural | camping | 84 % | Tienda amarilla pequeña sobre el césped, sin tejado ni paredes: el dibujo no es una casa. | Revisar las etiquetas y, si se confirma, reetiquetar como `camping`. |
| `casa_rural/img_010.png` | casa_rural | camping | 81 % | **Tienda azul** sobre el césped; no hay casa. | Revisar a mano las etiquetas de la carpeta `casa_rural`. |
| `piscina/img_017.png` | piscina | camping | 71 % | No aparece la piscina (no hay rectángulo azul con borde blanco): se ve una **tienda azul** sobre el césped. | Revisar a mano las etiquetas de la carpeta `piscina`. |
| `hotel/img_034.png` | hotel | apartamentos | 65 % | El edificio ocupa muy poco y está **muy bajo y disperso**: apenas se ve la pared, así que no hay señal de la altura del hotel. | Más ejemplos con el edificio pequeño en el encuadre (el cliente sube fotos de detalle). |
| `casa_rural/img_001.png` | casa_rural | camping | 56 % | Tienda **azul oscura** sobre el césped; sin tejado ni fachada. | Revisar a mano las etiquetas de la carpeta `casa_rural`. |
| `apartamentos/img_052.png` | apartamentos | hotel | 52 % | Edificio ancho, pero con las ventanas apiladas en **columna**: el modelo duda (52 %) porque la proporción no es la típica de ninguna de las dos clases. | Revisar el criterio de etiquetado y añadir ejemplos de bloques de proporción intermedia. |
| `camping/img_046.png` | camping | casa_rural | 51 % | Aquí **sí** hay un **triángulo (tienda) sobre el césped**, pero con colores apagados y mezclados con el verde: la etiqueta parece correcta y el error es del modelo. | Más ejemplos de tiendas con colores apagados y usar también la **forma** (contorno), no solo el color. |

**Cómo se han mirado las fotos.** Estos dibujos llevan mucho ruido a propósito (σ ≈ 40 sobre 48 × 48 px), así que se han descrito aplicando un filtro de mediana para quitar el ruido de sal y pimienta y leyendo el dibujo por zonas: cielo, césped, paredes claras, **tejado rojo** (casa rural), **triángulo naranja/amarillo/azul** (tienda), **rectángulo azul saturado con borde blanco** (agua) y la **proporción del edificio** (alto y estrecho = hotel; ancho y bajo = apartamentos). El cuaderno regenera exactamente estas mismas fotos (`semilla=7`), así que cualquiera puede abrirlas y comprobarlo.

**Lo que vemos (conclusión del análisis).** **10 de los 15 errores** son fotos en las que **el dibujo corresponde a otra clase**: casas dentro de `camping`, tiendas dentro de `casa_rural` y dentro de `piscina`. Son las **imágenes «ambiguas» que el dataset incluye a propósito** para simular etiquetas dudosas de un caso real. En esos casos **no falla el modelo: falla la etiqueta**, y ninguna mejora del modelo lo arregla. Los otros **5** sí son errores del modelo, y casi todos son de **proporción del edificio** (hotel bajo / apartamentos alto), es decir, un parecido **real** entre clases.

Sobre la confianza: **8 de los 10 errores de etiqueta llegan con una confianza del 81–95 %** (solo dos bajan al 71 % y al 56 %), mientras que **3 de los 5 errores propios del modelo aparecen con confianza baja (51–65 %)**. Es decir: **la confianza ayuda a detectar la duda del modelo, pero no protege de una etiqueta mal puesta** — y además hay errores del modelo con 93 % y 96 %, así que «confianza alta» nunca equivale a «acierto garantizado».

## 5. Recomendación al cliente

**Umbral elegido con datos (validación).** Antes de mirar la tabla fijamos la regla: *como mucho un 10 % de fallos entre las fotos que el modelo decide solo y cobertura de al menos el 75 %*; de los umbrales que cumplen las dos condiciones, el más bajo. Tabla medida en la validación (60 fotos):

| Umbral | Cobertura | Exactitud de las aceptadas | Fotos a revisar (de 60) | Fallos que pasan sin revisar |
|---|---|---|---|---|
| 0,00 | 100 % | 88,3 % | 0 | 7 |
| 0,50 | 95 % | 89,5 % | 3 | 6 |
| 0,60 | 92 % | 89,1 % | 5 | 6 |
| **0,70** | **88 %** | **92,5 %** | **7** | **4** |
| 0,80 | 77 % | 93,5 % | 14 | 3 |
| 0,90 | 63 % | 92,1 % | 22 | 3 |
| 0,95 | 40 % | 95,8 % | 36 | 1 |
| 0,99 | 20 % | 100 % | 48 | 0 |

→ **Umbral = 0,70.** Cobertura 88 % y exactitud de las aceptadas 92,5 % en validación; frente a no poner umbral se **evitan 3 de los 7 fallos** aceptados, a cambio de que una persona revise **7 de 60** fotos (12 %). Con 0,95 se evitarían más fallos (6 de 7), pero la persona tendría que revisar **36 de 60** fotos (60 %): eso ya no es una pre-clasificación que ahorre trabajo.

**Medido en la prueba (una sola vez):** con el umbral 0,70 el modelo decide solo el **80 %** de las fotos y acierta el **77,1 %** de esas; una persona revisaría **12 de 60** fotos.

> **Frase para el cliente:** «Con un umbral de 0,70, el modelo decide solo el **80 %** de las fotos y acierta el **77 %** de ellas; el resto (**20 %**) lo revisa una persona».

**Qué fotos se automatizan y cuáles se revisan.** Se pre-clasifican solas las fotos con confianza ≥ 0,70 (8 de cada 10). Se revisan a mano las que quedan por debajo del umbral **y, además, un muestreo del 10 % de las aceptadas**: es la única forma de detectar los errores con confianza alta que hemos visto en la sección 4 (una casa etiquetada como camping llega con 95 % de confianza). **No lo dejaríamos decidir solo todavía**: antes hay que (1) revisar las etiquetas de `camping` y `casa_rural`, (2) volver a medir y (3) probar con fotos reales.

**Mejora probada (y descartada por ahora).** Probamos el **aumento de datos** (`RandomFlip`, `RandomTranslation`, `RandomZoom` dentro del modelo), medido **en validación** para no gastar la prueba: **0,850** con aumento frente a **0,883** sin aumento tras el *fine-tuning* (y 0,767 frente a 0,867 con la base congelada). **No ha ayudado** en este caso: con 180 fotos y errores que son de etiqueta, girar la foto no arregla nada. **No lo incorporamos** y lo dejamos anotado como experimento negativo (útil: evita que otro equipo lo dé por bueno sin medirlo).

**Segunda base probada.** MobileNetV2 con pesos de ImageNet (base congelada, cabeza nueva) alcanzó **0,917** de exactitud de validación, por encima de nuestra base propia (0,867 / 0,883). Conclusión: los filtros genéricos de ImageNet transfieren bien incluso a dibujos de 48 px. Es la base que probaríamos primero con **fotos reales**.

## 6. Riesgos de IA responsable

1. **Riesgo: etiquetas dudosas.** El 12 % del dataset está mal etiquetado a propósito y **10 de nuestros 15 errores vienen de ahí**: las métricas castigan al modelo por algo que no ha hecho y, si se reentrena sin corregir, el modelo aprende el patrón equivocado. **Medida:** dos personas revisan las fotos con error de confianza alta antes de reentrenar, se guarda quién corrigió cada etiqueta y se vuelve a medir el mismo conjunto.
2. **Riesgo: los dibujos no son fotos reales.** El 75 % de exactitud en prueba **no se puede prometer** con fotos de verdad (fondos, luz, encuadres, personas). **Medida:** repetir la medición con al menos **30 fotos reales por clase** con licencia y **no publicar cifras de este cuaderno como rendimiento en producción**.
3. **Riesgo: privacidad y licencias de las fotos reales.** Las fotos las suben propietarios y huéspedes y pueden contener personas reconocibles o material de terceros. **Medida:** no subir fotos al repositorio (el cuaderno las regenera), usar solo fotos propias o con licencia abierta anotando **autor y licencia** en el `README.md`, y borrar o pixelar personas antes de usarlas.
4. **Riesgo: automatizar de más.** Un modelo con 77 % de acierto entre las fotos que acepta se equivoca en **1 de cada 4**, y en las clases peores (camping) falla el 40 % de las fotos suyas. **Medida:** umbral de confianza 0,70 + muestreo humano del 10 % de las aceptadas + revisión obligatoria de las clases con peor recall.

---

**Reproducir este informe:** abrir `reto_vision_cliente.ipynb` → *Entorno de ejecución → Reiniciar y ejecutar todo*; la sección 11 imprime estas cifras en JSON y las figuras se guardan en `figuras/`.
