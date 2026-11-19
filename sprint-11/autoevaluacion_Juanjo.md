# Autoevaluación y coevaluación · «Visión artificial para el cliente»

**EQUIPO AZUL · Nauzet y Juanjo** · Hoja personal de **Juanjo** · Sprint 11

> Esta hoja sigue la plantilla oficial (`3_Reto/2_Entregar/autoevaluacion_y_coevaluacion.md`). La rellena **cada persona**; la **coevaluación** va dentro del mismo fichero. El trabajo del sprint es **conjunto**: Nauzet y Juanjo han hecho juntos el análisis, la programación, las ejecuciones, el análisis de errores, el informe y la revisión, así que no se reparten méritos distintos.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Juanjo (EQUIPO AZUL)

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página):

| Pregunta | Mi respuesta |
|---|---|
| ¿El cuaderno se ejecuta de arriba abajo con semillas fijas? | **Sí.** Con `SEMILLA = 42`, ejecutado de principio a fin sin errores; las cifras se repiten entre ejecuciones. |
| ¿El dataset tiene carpeta por clase y hemos comprobado su contenido? | **Sí.** Una carpeta por clase con 60 fotos cada una; contadas, abiertas con PIL para descartar archivos corruptos y revisada la partición sin solapamientos. |
| ¿Entrenamiento, validación y prueba están separados y la prueba se usó una vez? | **Sí.** 180 / 60 / 60 separados con la misma semilla; el umbral se elige en validación y la prueba solo mide al final. |
| ¿Hay un modelo con transfer learning y una referencia para compararlo? | **Sí.** Base preentrenada congelada + cabeza nueva + *fine-tuning*, frente a la misma red entrenada desde cero; además probamos aumento de datos y MobileNetV2 con ImageNet. |
| ¿Hay métricas por clase y matriz de confusión interpretadas? | **Sí.** Precisión y recall por clase, matriz de confusión de la prueba y una frase que explica qué pares de clases se confunden. |
| ¿Hay al menos 6 errores analizados con hipótesis y mejora? | **Sí.** Los 15 errores, con hipótesis comprobada en la propia imagen y una mejora concreta para cada uno. |
| ¿El demostrador devuelve clase, confianza y «revisar a mano»? | **Sí.** Devuelve la clase, la confianza y el diccionario de probabilidades, y responde «revisar a mano» si la confianza no llega al umbral elegido. |
| ¿Documentamos origen y licencia de los datos y al menos dos riesgos de IA responsable? | **Sí.** En el README y en el informe: datos sintéticos del curso y cuatro riesgos concretos con su medida. |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | Cuaderno ejecutable con semilla fija, partición comprobada, prueba usada una sola vez, umbral elegido con datos y una segunda base preentrenada comparada con la primera. | Nada más en este criterio; el siguiente salto es mejorar los datos (etiquetas y fotos reales). |
| Reproducibilidad | **3** | El README permite repetir el trabajo y llegar a las mismas cifras e indica versiones y resultado esperado; queda pendiente el historial de 3 commits en GitHub. | Publicar los commits y pedir a alguien ajeno al equipo que lo repita siguiendo solo el README. |
| Análisis y comunicación al cliente | **4** | El informe está escrito para que lo entienda el cliente, con los 15 errores justificados, el umbral explicado con números y la mejora probada y descartada con datos. | Añadir al informe una gráfica de «fotos revisadas frente a fallos evitados» para cada umbral. |
| IA responsable | **4** | Declara el uso de la IA, el origen y la licencia de los datos, cuatro riesgos con medida y un fallo concreto con confianza del 95 % con lo que se hace con él. | Formalizar el muestreo humano del 10 % como parte del proceso de la empresa. |

- **Lo que más me costó fue** interpretar **qué parte del error era del modelo y qué parte de las etiquetas**, **porque** al principio los 15 errores parecían «fallos del modelo» y solo al mirar las fotos una a una (reduciendo el ruido) se vio que en 10 de ellas el dibujo era de otra clase. Lo que más nos ayudó fue ordenar los errores por confianza: los de etiqueta llegan muy seguros.
- **He usado IA para** entender con ejemplos qué mide la **cobertura** de un umbral de confianza, para proponer hipótesis de los errores y para revisar la redacción del README, **y lo que he comprobado a mano es** que cada hipótesis se ve en su foto, que todas las cifras coinciden con la celda «Cifras para el informe» de la ejecución real y que las versiones de Python y TensorFlow del README son las que usamos. Cambiamos además una recomendación de la IA: proponía el aumento de datos como mejora segura y, al medirlo, **no mejoró** (0,850 frente a 0,883 en validación), así que el informe lo dice tal cual.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** EQUIPO AZUL — Nauzet y Juanjo (entrega conjunta); reviso la **pasada final del cuaderno y de `analisis_errores.md`** de mi compañero Nauzet y la mía propia.  **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_vision_cliente.ipynb` (cuaderno del reto) | ✔ | Ejecutado de arriba abajo sin errores, con los cinco ejercicios resueltos y las preguntas de las secciones 4, 9 y 10 contestadas; al final imprime las cifras en JSON para que no se copien a mano. |
| `analisis_errores.md` (informe) | ✔ | Seis apartados en orden, tabla completa de errores, umbral justificado y riesgos concretos; se entiende sin saber programar. |
| `README.md` | ✔ | Qué es, cómo se ejecuta, de dónde salen las fotos, uso de la IA y revisión con la rúbrica; indica qué debe salir al terminar. |
| `clasificador_alojamientos.keras` | ✔ | Guardado y recargado en el cuaderno; el demostrador da la misma respuesta con el modelo recargado. |
| `practicas/` (cuadernos 01, 02 y 03) | ✔ | Completados y ejecutados por el equipo; cada uno con su tabla de resultados reales y las respuestas de reflexión. |
| Fotos y datos | — | No se suben: el cuaderno las genera y luego borra la carpeta. Correcto. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Se ejecuta entero, la prueba no se reutiliza, el umbral está elegido con la validación y hay segunda base comparada. |
| Reproducibilidad | **3** | Cifras repetibles y README claro con versiones; pendiente el historial de commits. |
| Análisis y comunicación al cliente | **4** | Se entiende qué se automatiza, qué se revisa a mano y por qué, con el umbral en números. |
| IA responsable | **4** | Origen y licencia de los datos, cuatro riesgos con medida, fallo real documentado y aviso de que es sintético. |

- **Lo que está muy bien:** la **tabla de errores con la hipótesis visible en cada foto** y la separación entre «fallo de etiqueta» (10) y «fallo del modelo» (5); y que el umbral no se eligiera «a ojo», sino con una regla escrita antes de mirar los resultados (≤ 10 % de fallos entre las aceptadas y cobertura ≥ 75 %).
- **Lo que yo cambiaría, y por qué:** incluiría también el **tiempo de inferencia por foto**, porque el cliente procesa cientos de fotos a la semana y ese dato ayuda a decidir si el sistema cabe en su flujo de trabajo; y probaría la mejora de **corregir etiquetas** en una segunda iteración para ver cuánto sube el techo.

> Se valora el **trabajo**, no a la persona.
