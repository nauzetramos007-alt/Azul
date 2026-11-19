# Sprint 11 · Visión artificial para el cliente · **EQUIPO AZUL**

**EQUIPO AZUL · Nauzet y Juanjo** · IFCD107 · Sprint 11 (UD 4.4 CNN · UD 4.5 transfer learning · UD 4.6 detección y segmentación)

Trabajo **conjunto** del equipo: **Nauzet y Juanjo** han participado en todas las fases (análisis, preparación de datos, programación, entrenamiento, evaluación, análisis de errores, demostrador, informe y revisión). Este `README.md` cuenta qué se entrega, cómo se repite, de dónde salen las fotos, qué hizo la IA y qué se comprobó.

---

## 1. Qué es

Un **pre-clasificador de fotos de alojamientos** para TurisData Canarias: recibe una foto y dice si es **hotel, apartamentos, casa rural, camping o piscina**, con qué **confianza** y —si no está seguro— que hay que **revisarla a mano**. El cliente no quiere solo un acierto: quiere saber **en qué se equivoca** y **qué fotos debe mirar una persona**.

Se entrega el cuaderno `reto_vision_cliente.ipynb` (dataset, modelo, evaluación, análisis de errores, umbral, demostrador) y el informe `analisis_errores.md`.

## 2. Estructura de la entrega

```
Solucion_S11/
├── README.md                          ← este fichero
├── reto_vision_cliente.ipynb           ← el reto completo, ejecutado de arriba abajo
├── analisis_errores.md                 ← informe de 1–2 páginas (6 apartados del paso 5)
├── autoevaluacion_nauzet.md            ← hoja personal (autoevaluación + coevaluación)
├── autoevaluacion_juanjo.md            ← hoja personal (autoevaluación + coevaluación)
├── clasificador_alojamientos.keras     ← modelo final guardado por el cuaderno
├── figuras/
│   ├── errores_prueba.png              ← los 10 errores con más confianza
│   ├── matriz_confusion.png            ← matriz de confusión de la prueba
│   └── curvas_aprendizaje.png          ← curvas de entrenamiento y validación
└── practicas/                          ← cuadernos de práctica completados y ejecutados
    ├── S11_01_cnn.ipynb
    ├── S11_02_transfer_learning.ipynb
    ├── S11_03_deteccion_segmentacion.ipynb
    └── Reto_expres.ipynb
```

- Los **tres ficheros del equipo** que pide el sprint (`reto_vision_cliente.ipynb`, `analisis_errores.md`, `README.md`) + **una hoja por persona** (2 en este equipo).
- **Las fotos no se suben**: el cuaderno las genera solo (`datos_sinteticos/`, se borra al final). El modelo `.keras` sí se incluye, aunque el cuaderno también lo reproduce.
- `practicas/` no forma parte de la entrega mínima del reto: son los **cuadernos completos del sprint** resueltos y ejecutados por el equipo (bloques 1, 2 y 3) y el **reto exprés**, con sus resultados reales y las respuestas a sus preguntas.

## 3. Datos: origen, licencia y partición

- **Origen:** conjunto **sintético** del curso, generado por el propio cuaderno con el código de `generar_dataset_sintetico.py` (`semilla=7`). Son **dibujos esquemáticos de 48 × 48 píxeles**, con ruido y variación de brillo.
- **Licencia:** material del curso, creado para la práctica; **no son fotos reales**, no hay personas, ni autores externos, ni licencias de terceros que citar. Además, el 12 % de las imágenes están **etiquetadas a propósito con la clase parecida** para simular etiquetas dudosas.
- **Cantidad:** **60 imágenes por clase**, 5 clases → **300 imágenes**. Equilibrado.
- **Partición:** **180 entrenamiento / 60 validación / 60 prueba** con `SEMILLA = 42`; se comprueba en el cuaderno que **ninguna foto está en dos conjuntos** (sin fuga de datos) y que las tres partes tienen las cinco clases. **La prueba se usa una sola vez** (sección 3); la validación se usa para elegir el **umbral** y comparar variantes.
- **Si algún día se usan fotos propias:** una carpeta por clase, mínimo 30 por clase (mejor 100), sin duplicados, sin personas reconocibles (RGPD) y **anotando autor y licencia de cada foto**; hay que poner `USAR_DATASET_PROPIO = True` y `RUTA_PROPIA` en la sección 1 del cuaderno.

## 4. Cómo se ejecuta (reproducibilidad)

1. Abrir `reto_vision_cliente.ipynb` en Jupyter o en Google Colab (*Archivo → Subir cuaderno*).
2. **Entorno de ejecución → Reiniciar y ejecutar todo** (en CPU tarda unos 5 minutos; no hace falta GPU).
3. El cuaderno: genera las 300 imágenes → comprueba el dataset → entrena el *transfer learning* y la referencia «desde cero» → evalúa en prueba (una vez) → analiza los errores → elige el umbral con la validación → prueba el demostrador → guarda `clasificador_alojamientos.keras` → escribe las cifras en JSON → **borra** `datos_sinteticos/` (normal: no se suben las fotos).
4. **Qué debe salir al terminar** (para comprobar que se ha reproducido bien): exactitud en prueba **0,750** con *transfer* + *fine-tuning* y **0,683** desde cero; F1 macro **0,749** y **0,679**; **15 errores** de 60 fotos; umbral elegido **0,70** con cobertura **80 %** y acierto **77,1 %** de las aceptadas; y `Dataset sintético eliminado (no debe subirse al repositorio).`

- **Versiones con las que se ha ejecutado y validado:** **Python 3.12.4** · **TensorFlow 2.21.0** · **Keras 3.15.1** · scikit-learn 1.9.1 · numpy 2.0.0 · matplotlib 3.9.0 · pandas 2.2.2 · Pillow 10.3.0 · OpenCV (`opencv-python-headless`) 5.1.0 · nbclient (para ejecutar los cuadernos sin interfaz). **Sin GPU.**
- **Un detalle de la sección 7.2:** la comparación con MobileNetV2 usa `weights="imagenet"`, que **la primera vez descarga unos 14 MB**. Si no hay conexión, la celda lo captura, imprime la limitación y **el cuaderno sigue hasta el final** (no se rompe nada); en ese caso la segunda base simplemente no se compara.
- **Semilla:** `SEMILLA = 42` (`keras.utils.set_random_seed`) y `semilla=7` para generar las imágenes. Volviendo a ejecutar todo se obtienen **las mismas cifras** (lo hemos comprobado: **cuatro ejecuciones completas** dan la misma exactitud, el mismo umbral y los mismos 15 errores con las mismas confianzas).
- **Demostrador:** se usa desde el propio cuaderno (sección 6):
  - `clasificar_foto(ruta)` → `(clase, confianza, {clase: probabilidad})`; devuelve `"revisar a mano"` si la confianza no llega al umbral;
  - `clasificar_foto(ruta, umbral=0.9)` → mismo resultado con otro umbral;
  - `mostrar_prediccion(ruta, umbral=0.7)` → dibuja la foto, la clase, la confianza, las 5 probabilidades y el aviso de revisión manual.
  - Opcional: `USAR_INTERFAZ = True` abre una interfaz Gradio para **arrastrar una foto** (requiere `pip install gradio`).

## 5. Resultados reales (resumen)

| | Validación (60) | Prueba (60, usada una vez) |
|---|---|---|
| Transfer · base congelada | 0,867 | — |
| **Transfer + fine-tuning** | **0,883** | **0,750** (F1 macro 0,749) |
| Desde cero (referencia) | 0,867 | 0,683 (F1 macro 0,679) |
| Transfer + aumento de datos | 0,850 | no se mide |
| MobileNetV2 + ImageNet (segunda base) | 0,917 | no se mide |

- **Por clase (prueba):** apartamentos 0,86 P / 0,86 R · camping 0,46 / 0,60 · casa_rural 0,67 / 0,62 · hotel 0,82 / 0,82 · piscina 1,00 / 0,83.
- **Matriz de confusión:** los errores se concentran en **casa rural ↔ camping** y **hotel ↔ apartamentos**; **10 de los 15 errores son etiquetas dudosas** (el dibujo es de otra clase), no fallos del modelo.
- **Umbral 0,70** (elegido en validación con la regla «≤ 10 % de fallos entre las aceptadas y cobertura ≥ 75 %»): en prueba el modelo decide solo el **80 %** y acierta el **77,1 %**; una persona revisa **12 de 60**.
- **Mejora probada:** el **aumento de datos no mejoró** (0,850 frente a 0,883 en validación) y **no se incorpora**; la **segunda base (MobileNetV2 + ImageNet) sí mejoró** en validación (0,917).
- Detalle completo, tabla de los 15 errores con hipótesis y recomendación: [`analisis_errores.md`](analisis_errores.md).

## 6. Riesgos de IA responsable (y medidas)

1. **Etiquetas dudosas:** 10 de los 15 errores vienen de fotos con el dibujo de otra clase. Medida: revisión humana de las etiquetas antes de reentrenar y auditoría de los errores con confianza alta.
2. **Los dibujos no son fotos reales:** el 75 % de la prueba **no se puede prometer** con fotos de verdad. Medida: repetir la medición con ≥ 30 fotos reales por clase con licencia.
3. **Privacidad y licencias:** las fotos reales pueden tener personas reconocibles o material de terceros. Medida: nada de fotos en el repositorio, solo fotos propias o con licencia abierta anotando autor y licencia, y borrado/pixelado de personas.
4. **Automatizar de más:** con 77 % de acierto entre las aceptadas, 1 de cada 4 fotos que el modelo decide solo está mal. Medida: umbral 0,70 + **muestreo humano del 10 %** de las aceptadas + revisión obligatoria de las clases con peor recall (camping).

## 7. Uso de la IA (declarado)

- **Qué se pidió a la IA:** (1) que explicara con un ejemplo la diferencia entre *congelar* la base y hacer *fine-tuning*, y por qué se usa una tasa de aprendizaje pequeña; (2) que propusiera hipótesis para las fotos mal clasificadas; (3) que revisara la redacción del informe y del README; (4) que ayudara a plantear la regla para elegir el umbral de confianza.
- **Qué se revisó a mano:** **cada hipótesis se contrastó mirando la foto** (con un filtro de mediana para quitar el ruido y leyendo el dibujo por zonas); **todas las cifras** del cuaderno y del informe salen de la celda «Cifras para el informe» de la ejecución real, no de la IA; se comprobó que no hay claves, datos personales ni rutas personales en los ficheros.
- **Qué se cambió o se descartó:** la IA propuso como causa de los errores «iluminación» y «resolución», que **no explican nada** en dibujos sintéticos de 48 px (todas las fotos tienen el mismo tamaño y el brillo es aleatorio) → descartado. También propuso *data augmentation* como mejora segura: **lo medimos y no mejoró** (0,850 frente a 0,883), así que el informe dice lo contrario de lo que sugería la IA.
- **Un fallo concreto que hemos detectado (y qué hacemos con él):** el modelo clasificó `camping/img_020.png` como **casa rural con un 95 % de confianza** y acierta (el dibujo es una casa): **la etiqueta está mal**. Ese es justo el caso peligroso, porque **ningún umbral lo detecta**. Medida: no confiar solo en el umbral, **muestreo humano del 10 %** de las fotos aceptadas y auditoría de etiquetas. Este caso está analizado en el informe (`analisis_errores.md`, apartado 4).
- **Aviso:** el dataset es **sintético**; los resultados con fotos reales serán distintos. No se ha usado IA generativa para crear ninguna imagen ni ningún resultado.

## 8. Quién hizo qué

**Todo el trabajo es conjunto:** Nauzet y Juanjo han hecho el análisis, la programación, las ejecuciones, el análisis de errores, el informe y la revisión **entre los dos**, revisando cada uno el trabajo del otro.

- **Reparto operativo para el historial de commits** (lo que se sube con qué cuenta, no una autoría distinta del trabajo): **Nauzet** sube `reto_vision_cliente.ipynb` y `analisis_errores.md`; **Juanjo** sube `README.md` y su hoja personal; y al menos **un commit más** lo firma la otra persona (correcciones de la revisión cruzada) → **3 commits o más, con mensajes claros, sin claves ni datos personales**.
- **Revisión cruzada:** quien **no** redactó un apartado en la última pasada lo revisa con la rúbrica (ver sección 9). Los cuadernos de práctica los ha ejecutado y comprobado el equipo entero.

## 9. Revisión con la rúbrica

**Revisado por:** Juanjo (revisión cruzada de la versión final del cuaderno y del informe, redactados en la última pasada por Nauzet) · **Fecha:** 20/11/2026

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---|---|
| **Corrección técnica** | **4** | Se ejecuta entero con `SEMILLA = 42` (comprobado cuatro veces, mismas cifras y mismos 15 errores); base congelada + cabeza nueva y *fine-tuning* frente a «desde cero» con los mismos datos; **la prueba se usa una sola vez**; `clasificar_foto` devuelve clase, confianza y «revisar a mano»; **el umbral se elige midiendo cobertura y acierto en validación** y además hay **segunda base (MobileNetV2 + ImageNet) comparada**. |
| **Reproducibilidad** | **3** | Con solo el README y *Reiniciar y ejecutar todo* salen las mismas cifras (0,750 / 0,683, 15 errores): lo hemos comprobado ejecutando el cuaderno **en una carpeta distinta y vacía** y sale idéntico (misma matriz de confusión, mismos errores y mismas confianzas); el README indica versiones, cómo se generan las carpetas de fotos y qué debe salir al terminar; **falta** que el historial de 3 commits esté subido a GitHub (se hace al entregar; está planificado en la sección 8). |
| **Análisis y comunicación al cliente** | **4** | Los **15 errores** están en la tabla con la clase real, la predicha, la confianza, una hipótesis que se ve en la foto y una mejora; el informe dice sin jerga qué fotos se automatizan y cuáles se revisan, **con el umbral justificado con números** (88 % de cobertura / 92,5 % de acierto en validación, 12 de 60 fotos revisadas en prueba) y **la mejora propuesta (aumento de datos) se ha probado y se ha descartado con datos**. |
| **IA responsable** | **4** | El README y el informe dicen **qué se pidió a la IA, qué se revisó y qué se cambió** (se descartaron sus hipótesis de «iluminación/resolución»), dan origen y licencia de los datos y **cuatro riesgos concretos con su medida**, cuentan **un fallo concreto con confianza alta** (`camping/img_020.png`, 95 %) y qué se hace con él, y avisan de que **sintético no es lo mismo que fotos reales**. |

**Lo primero que mejoraríamos:** corregir las etiquetas dudosas de `camping` y `casa_rural` y volver a medir, para separar cuánto del error es del modelo y cuánto de las etiquetas; después, repetir todo con **fotos reales con licencia**.

## 10 KERAS
Un archivo .keras permite guardar un modelo de inteligencia artificial creado con Keras después de entrenarlo.
¿Qué contiene?
- Arquitectura: capas y neuronas de la red neuronal.
- Pesos y sesgos: valores aprendidos durante el entrenamiento.
- Configuración: parámetros del modelo.
- Optimizador: estado del entrenamiento, si se guarda.
Operaciones principales
# Guardar el modelomodelo.save("modelo.keras")# Cargar el modelofrom keras.models import load_modelmodelo = load_model("modelo.keras")# Realizar prediccionesmodelo.predict(datos_nuevos)


Diferencias entre archivos
Extensión	Función
.ipynb	Cuaderno de prácticas.
.py	Código Python.
.keras	Modelo de IA guardado.
.csv	Archivo de datos.

Idea clave para el test
El archivo .keras permite guardar y recuperar un modelo de Keras, conservando su arquitectura y los pesos aprendidos, para reutilizarlo sin tener que entrenarlo desde cero.

---

*Equipo AZUL · Nauzet y Juanjo · Sprint 11 · IFCD107.*
