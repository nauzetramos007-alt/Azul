# Autoevaluación y coevaluación · «Datos sucios, cliente impaciente»

**Equipo:** AZUL · **Sprint:** S06 · **Persona:** Nauzet
**Rol en este sprint:** Scrum Master (tiempos y tablero) · **Nivel del equipo:** 🟡 estándar + extras 🔴

> Las actividades del sprint (inventario, limpieza, *pipeline*, *baseline*, informe y README) las
> hemos hecho **conjuntamente** Nauzet y Juanjo: las respuestas de abajo son sobre el trabajo del
> equipo, no sobre una parte aislada de una persona.

---

## 1. Autoevaluación

**Nombre:** Nauzet

### Repaso rápido (Sí / No / A medias)

| Pregunta | Mi respuesta | Prueba |
|---|---|---|
| ¿El informe recoge todos los defectos con causa probable y tratamiento? | **Sí** | 10 defectos con las 8 columnas de la plantilla (defecto, columna, filas, cómo se detectó, causa, tratamiento y riesgo); los 3 más graves destacados y 7 preguntas al cliente |
| ¿El cuaderno se ejecuta de principio a fin sin errores? | **Sí** | *Reiniciar y ejecutar todo*: 73 celdas, 46 de código, **13 gráficos** y 0 errores |
| ¿Imputación, escalado y codificación se ajustan **solo con train**? | **Sí** | Van dentro del `Pipeline` (`ColumnTransformer`) y `cross_val_score` recibe solo `X_train`; la prueba de fuga da 0,75819 frente a 0,75815 |
| ¿Hay un baseline (`DummyClassifier`) y un modelo comparados con validación cruzada? | **Sí** | 0,500 ± 0,000 frente a 0,758 ± 0,025 de AUC (5 *folds*), y también con F1 (0,000 frente a 0,660 ± 0,029) |
| ¿El README tiene instrucciones y versiones de librerías? | **Sí** | Python 3.12.4 · pandas 2.2.2 · scikit-learn 1.9.1, semilla 42, orden de ejecución y de dónde sale el CSV |
| ¿Hemos respondido a la pregunta de IA responsable (país de origen, discriminación)? | **Sí** | IT 0,60 sobre 77 reservas frente a NL 0,37 sobre 75; 112 sin país (7,5 %); modelo sin `pais_origen` 0,759 ± 0,026 |
| ¿Está subido a Git, con autoevaluación y coevaluación? | **A medias** | Los ficheros están listos en la carpeta `Solucion`; falta el *commit* de cada persona en `sprint-06/` |

### Puntúate de 1 a 4 en cada criterio de la rúbrica

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | `limpiar_reservas` es una sola función con *docstring*, no toca `crudo` y devuelve la misma tabla que las copias `d1`–`d6` (`d6.equals(limpia)` → `True`); el `Pipeline` se ajusta solo con *train*, hay *baseline* frente a modelo con validación cruzada, los dos extras (prueba de fuga y partición temporal) y los gráficos se generan al ejecutar el cuaderno | Con esta rúbrica ya está en el nivel máximo; lo siguiente que haríamos es pasar la función por otro fichero sucio del cliente para ver qué defectos nuevos aparecen |
| Reproducibilidad | **3** | El cuaderno corre entero con *Reiniciar y ejecutar todo* y el README da versiones, semilla, orden de ejecución y el origen del CSV, pero **no lo hemos probado en un cuaderno nuevo de Colab**, así que no podemos afirmar el nivel 4 | Probarlo en un cuaderno nuevo de Colab siguiendo **solo** el README y anotar que las cifras y los 13 gráficos coinciden |
| Análisis y comunicación al cliente | **4** | 10 defectos con causa, tratamiento y riesgo; resumen para el gerente sin jerga; medición de las filas afectadas (607, 39,3 %) y de cada etapa `d1`–`d6`; **gráficos de EDA y de antes/después con su interpretación**; 7 preguntas al cliente y la frase del *baseline* con media ± desviación | Con esta rúbrica está en el máximo; añadiríamos una recomendación escrita para el cliente con el coste de llamar a los 300 clientes de más riesgo |
| IA responsable | **4** | Contesta con números del dataset (IT 0,60 frente a NL 0,37; 112 sin país), **aplica y evalúa** una medida (sin `pais_origen`: 0,759 ± 0,026) y cuenta fallos concretos de la IA que detectamos (el `SyntaxError` del *docstring* y la cifra de 705 filas que era 607) | Ya está en el máximo; el siguiente paso sería medir también el modelo sin `peticiones_especiales` para ver si aporta o solo añade ruido |

- **Lo que más me costó fue** cuadrar los nulos de `precio_noche` al pasar de 84 a 87, **porque** el
  número no subía por los 8 valores imposibles sino que bajaba por las 5 filas duplicadas que se
  quitaban con el precio ya vacío; lo resolvimos midiendo antes y después de cada etapa en las
  copias `d1`–`d6` hasta que la cuenta cuadró (84 + 8 − 5 = 87).
- **He usado IA para** entender `SimpleImputer`, `ColumnTransformer` y `cross_val_score`, montar
  la estructura del cuaderno, escribir el código de los gráficos de `matplotlib` y `seaborn` y
  redactar el informe a partir de cifras ya calculadas, **y lo que he comprobado a mano es** todas
  las cifras del informe y de los gráficos: las volví a calcular sobre el CSV una por una (607
  filas afectadas, 45 y 94 filas de `canal` y país, 14 imposibles, las tasas de cancelación por
  país, los tramos de precio antes y después) y corregí el «705 (45,6 %)» que no se podía
  reproducir.

---

## 2. Coevaluación (durante la review)

**Trabajo revisado de (persona o equipo):** Juanjo, compañero del EQUIPO AZUL — revisión cruzada de las partes que redactó él (copias `d1`–`d6`, `limpiar_reservas`, `Pipeline`/`baseline` y README) · **Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?** ✔ sí · ✘ no · — no procede

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_S06.ipynb` | ✔ | Corre de arriba abajo sin errores y genera los 13 gráficos; cada defecto tiene su copia con MIDE / DECIDE / ESCRIBE / COMPRUEBA y al final se demuestra que la función da lo mismo que `d6` |
| `informe_calidad.md` | ✔ | Se entiende sin saber programar: dice cuántas filas están mal, qué es lo más grave y qué se ha hecho con cada defecto |
| `README.md` | ✔ | Con el README se puede repetir: versiones, semilla, orden de ejecución y de dónde sale el CSV. Falta probarlo en un Colab nuevo |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | El *pipeline* se ajusta solo con *train*, hay *baseline* con validación cruzada y los dos extras (fuga y temporal) están probados con números |
| Reproducibilidad | **3** | Todo está documentado y la semilla fijada, pero la prueba en un cuaderno nuevo de Colab está pendiente |
| Análisis y comunicación al cliente | **4** | Los nulos están explicados uno a uno (por qué suben y por qué bajan) y hay 7 preguntas al cliente con lo que se hace mientras tanto |
| IA responsable | **4** | La medida del país está aplicada y medida, no solo mencionada; y el README declara qué se pidió a la IA y qué se cambió |

- **Lo que está muy bien:** que cada corrección tenga su copia (`d1`–`d6`) con el antes y el
  después, y que los gráficos de antes/después se dibujen con los datos reales de cada copia, porque
  así se puede comprobar que no se ha limpiado «a ciegas» y se puede volver atrás.
- **Lo que yo cambiaría, y por qué:** dejar en el cuaderno la versión **sin `pais_origen`** como
  modelo definitivo (hoy solo se construye para compararla); si es la que recomendamos al cliente,
  debería ser también la que se entrega funcionando.

> Se valora el **trabajo**, no a la persona.
