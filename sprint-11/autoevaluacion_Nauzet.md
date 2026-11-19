# Autoevaluación y coevaluación · «Visión artificial para el cliente»

**EQUIPO AZUL · Nauzet y Juanjo** · Hoja personal de **Nauzet** · Sprint 11

> Esta hoja sigue la plantilla oficial (`3_Reto/2_Entregar/autoevaluacion_y_coevaluacion.md`). La rellena **cada persona**; la **coevaluación** va dentro del mismo fichero. El trabajo del sprint es **conjunto**: Nauzet y Juanjo han hecho juntos el análisis, la programación, las ejecuciones, el análisis de errores, el informe y la revisión, así que no se reparten méritos distintos.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Nauzet (EQUIPO AZUL)

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página):

| Pregunta | Mi respuesta |
|---|---|
| ¿El cuaderno se ejecuta de arriba abajo con semillas fijas? | **Sí.** Ejecutado entero tres veces con `SEMILLA = 42`; las cifras y los 15 errores salen iguales. |
| ¿El dataset tiene carpeta por clase y hemos comprobado su contenido? | **Sí.** 5 carpetas, 60 imágenes por clase (300), contadas con `contar_por_clase`, abiertas todas con PIL y con la partición comprobada sin solapamientos. |
| ¿Entrenamiento, validación y prueba están separados y la prueba se usó una vez? | **Sí.** 180 / 60 / 60 con la misma semilla; la prueba solo se usa en la sección 3 (y en la frase final del umbral ya elegido). |
| ¿Hay un modelo con transfer learning y una referencia para compararlo? | **Sí.** Transfer (base congelada + *fine-tuning* del bloque 3) frente a «desde cero» con los mismos datos, más dos variantes medidas (aumento de datos y MobileNetV2 + ImageNet). |
| ¿Hay métricas por clase y matriz de confusión interpretadas? | **Sí.** Precisión, recall y F1 por clase, matriz 5 × 5 y una frase que dice qué pares se confunden (casa rural ↔ camping, hotel ↔ apartamentos). |
| ¿Hay al menos 6 errores analizados con hipótesis y mejora? | **Sí.** Los **15** errores de la prueba, cada uno con la clase real, la predicha, la confianza, una hipótesis **que se ve en la foto** y una mejora propuesta. |
| ¿El demostrador devuelve clase, confianza y «revisar a mano»? | **Sí.** `clasificar_foto(ruta, umbral=0.7)` devuelve clase, confianza y las 5 probabilidades, y `"revisar a mano"` si no llega al umbral; `mostrar_prediccion` lo enseña en pantalla. |
| ¿Documentamos origen y licencia de los datos y al menos dos riesgos de IA responsable? | **Sí.** Datos sintéticos del curso (sin personas ni licencias de terceros) y 4 riesgos concretos con su medida en el README y en el informe. |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | El cuaderno se ejecuta entero, la prueba se usa una sola vez, hay referencia «desde cero» y el umbral está elegido midiendo cobertura y acierto en validación, además de comparar una segunda base (MobileNetV2 + ImageNet). | Ya está en el nivel 4; lo siguiente sería reentrenar con las etiquetas corregidas para ver el techo real. |
| Reproducibilidad | **3** | Otra persona obtiene las mismas cifras siguiendo solo el README, que indica versiones y qué debe salir; falta dejar el historial de 3 commits subido a GitHub. | Subir los tres commits con las dos cuentas y comprobar que otra persona repite las cifras en su equipo. |
| Análisis y comunicación al cliente | **4** | El informe explica sin jerga qué fotos se automatizan y cuáles se revisan, con el umbral justificado en números y con la mejora propuesta probada (y descartada) con datos. | Traducir el informe a PDF de una página con dos ejemplos gráficos para la reunión con el cliente. |
| IA responsable | **4** | Está declarado qué pidió y qué revisó la IA, el origen y la licencia de los datos, cuatro riesgos con medida y un fallo concreto al 95 % de confianza con lo que hacemos con él. | Añadir el muestreo humano del 10 % como proceso periódico documentado. |

- **Lo que más me costó fue** entender la diferencia entre **congelar la base**, **descongelar solo el último bloque** y **recompilar** el modelo después, **porque** son tres pasos que dependen del orden (si se descongela y no se recompila, el cambio no surte efecto; si se descongela todo con una tasa alta, los pesos preentrenados se estropean). Lo entendí comparando las dos curvas de aprendizaje de la sección 2 del cuaderno y las tres cifras de validación.
- **He usado IA para** que me explicara esa diferencia entre congelar y hacer *fine-tuning*, para que propusiera hipótesis de los errores y para revisar la redacción, **y lo que he comprobado a mano es** cada hipótesis mirando la foto concreta (con un filtro de mediana para quitar el ruido), todas las cifras contra la celda «Cifras para el informe», y el origen de los datos. Descartamos las hipótesis de «iluminación» y «resolución» que proponía la IA porque en dibujos de 48 px no explican nada, y el aumento de datos que recomendaba **lo medimos y no mejoró**.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** EQUIPO AZUL — Nauzet y Juanjo (entrega conjunta); reviso la **pasada final de redacción del informe y del README** de mi compañero Juanjo y la mía propia.  **Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_vision_cliente.ipynb` (cuaderno del reto) | ✔ | Ejecutado de arriba abajo, sin errores; los cinco ejercicios resueltos con sus `assert` en verde y todas las preguntas con respuesta escrita. |
| `analisis_errores.md` (informe) | ✔ | Tiene los seis apartados en orden, la tabla de los 15 errores con hipótesis que se ven en la foto y la recomendación con el umbral en números. |
| `README.md` | ✔ | Dice cómo se ejecuta, de dónde salen las fotos, qué hizo la IA, qué se comprobó y quién hizo qué; incluye la revisión con la rúbrica. |
| `clasificador_alojamientos.keras` | ✔ | Se guarda y se recarga en el cuaderno; el demostrador responde igual con el modelo recargado. |
| `practicas/` (cuadernos 01, 02 y 03) | ✔ | Los tres completados y ejecutados por el equipo, con sus resultados reales y las respuestas a sus preguntas de reflexión. |
| Fotos y datos | — | No se suben: el cuaderno las regenera (sección 1). Correcto según las instrucciones. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Ejecuta entero, prueba usada una vez, umbral elegido con validación y segunda base comparada. |
| Reproducibilidad | **3** | Cifras repetibles y README completo; queda subir los commits. |
| Análisis y comunicación al cliente | **4** | Se entiende sin saber programar: qué se automatiza, qué se revisa y por qué con esos números. |
| IA responsable | **4** | Riesgos concretos con medida, fallo real con confianza alta documentado y aviso de que sintético ≠ real. |

- **Lo que está muy bien:** el hallazgo de que **10 de los 15 errores son etiquetas mal puestas** y que llegan con confianzas del 81–95 %: es el dato que cambia la conversación con el cliente, porque demuestra que el umbral solo no basta y hace falta muestreo humano.
- **Lo que yo cambiaría, y por qué:** pondría la **matriz de confusión también por clase en porcentaje** además del número absoluto, porque con 10–14 fotos por clase los números absolutos se leen peor; y añadiría un ejemplo del **umbral por clase** (más alto en camping y piscina) para el caso de que al cliente le preocupe más un tipo de confusión grave.

> Se valora el **trabajo**, no a la persona.
