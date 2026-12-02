# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

**Nombre:** Nauzet · **Equipo:** **EQUIPO AZUL · Nauzet y Juanjo** · curso IFCD107 · Sprint 15

> El proyecto y su elaboración técnica son **trabajo conjunto del EQUIPO AZUL**. Esta hoja es la reflexión
> individual que pide la actividad; no reparte la autoría de nada de lo entregado.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Nauzet

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿Hay baseline + ≥ 3 modelos + 1 neuronal (o LLM/RAG) con la **misma** partición? | **Sí.** Baseline de S14, TF-IDF (palabra y carácter), BM25, LSA/SVD, dos redes `MLPClassifier` (una como clasificador de alcance y otra como reordenador) y un LLM/RAG local, todo con la misma partición 24/16 del Sprint 14 |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | **Sí.** No hay series ni imágenes; la partición es la de S14 (misma semilla, mismo test) y el umbral de abstención se elige solo dentro del pliegue de entrenamiento |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | **Sí.** 25 filas: 16 con `responsable = Nauzet` y 9 con `responsable = Juanjo` |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | **Sí.** Semilla 42 en las 25 filas, `datos_hash` única, versiones en `metadatos.json` y el cuaderno ejecutado entero cuatro veces con las mismas cifras |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | **Sí.** `TFIDF_1_1+alcance_LR_C1.0`: 0,667 ± 0,177, 1,2 s, 12 coeficientes legibles; elegido dentro del ruido por simplicidad |
| ¿El test se evaluó una sola vez, después de elegir? | **Sí.** 7/16 = 43,8 % y 0 alucinaciones, con el candidato ya fijado |
| ¿Hay modelo guardado y primera explicación? | **Sí.** `modelo_candidato.joblib` (1,0 MB, recargado y verificado), `metadatos.json` y `explicacion_modelo.png` |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | **A medias.** Los roles del sprint están definidos en el README del proyecto; el tablero y la retro se cierran en la ceremonia del 3/12. **Acción concreta propuesta:** que cada subtipo de pregunta esté representado en desarrollo (hoy las cuatro preguntas de «darme el código» están todas en test) y añadir un lector que sepa contar y listar |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **3** | Baseline, cuatro familias clásicas, red neuronal y LLM/RAG comparados con la misma partición y media ± desviación de 15 evaluaciones, con la lista de fugas contestada y verificada, modelo guardado y test evaluado una sola vez | Cerrar el análisis de errores que hoy deja a la vista la caída de 0,23 en test: cubrir los subtipos en desarrollo y añadir el lector de recuentos |
| Reproducibilidad | **3** | Semilla, versiones, huella de datos y tiempos en las 25 filas, y cuatro ejecuciones completas con cifras idénticas | Publicar los 3 *commits* de personas distintas en el repositorio del equipo |
| Análisis y comunicación al cliente | **3** | La justificación da la tabla completa, nombra al candidato, dice en llano que la diferencia con el siguiente puede ser ruido y explica el resultado en test, incluido lo que **no** se cumple | Cuantificar el ahorro de tiempo humano con una sesión cronometrada con una persona real |
| IA responsable | **3** | Uso de IA declarado y marcado en las 25 filas del registro, con tres correcciones y un fallo concreto de la IA contados | Contar también un límite de la explicación distinto del ya escrito (por ejemplo, que la permutación de campos es redundante entre campos) |

- **Lo que más me costó fue** entender que el problema **no era encontrar el título** sino **decidir cuándo
  no contestar**: los primeros recuperadores subían el Recall@1 a 1,000 y el acierto apenas se movía. Y
  **por qué**: porque las preguntas fuera de alcance contienen el nombre del título y por eso puntúan alto;
  un umbral sobre la similitud no las puede separar.
- **He usado IA para** escribir y depurar el código del cuaderno (el bucle de validación cruzada, la caché
  de puntuaciones y los gráficos) y para revisar la lista de fugas, **y lo que he comprobado a mano es**
  que la base de S14 no se modifica (se abre en modo solo lectura y la huella `datos_hash` es única), que
  el baseline reproduce **10/24 = 41,7 %** en desarrollo con el umbral 0,60 de S14, y que ninguna fila del
  registro se ha escrito sin ejecutarla.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** el otro integrante del **EQUIPO AZUL** (revisión cruzada
interna: cada uno revisa la parte del entregable que no escribió) · **Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `registro.csv` (25 filas, 12 columnas) | ✔ | Baseline en la fila 1, sin casillas vacías salvo `notas`, una fila por persona y la marca de uso de IA en todas |
| `03_modelos.ipynb` | ✔ | Se ejecuta de arriba abajo sin errores y se rehace solo; la comprobación de fugas no es un texto, tiene código que falla si algo se rompe |
| `justificacion_candidato.md` | ✔ | La tabla da las 25 pruebas y el candidato se justifica por coste y explicabilidad, no solo por el número |
| `modelo_candidato.joblib` + `metadatos.json` | ✔ | El modelo se recarga y reproduce el mismo resultado; los metadatos permiten rehacerlo desde el cuaderno |
| `explicacion_modelo.png` | ✔ | Dos paneles legibles: los rasgos que deciden abstenerse y los campos que sostienen la búsqueda |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **3** | Comparación completa y honesta; el test se evaluó una vez y el resultado malo se explica en lugar de esconderse |
| Reproducibilidad | **3** | Cuatro ejecuciones completas con cifras idénticas; falta publicar los commits |
| Análisis y comunicación al cliente | **3** | Se entiende sin jerga por qué gana ese modelo y qué no se cumple todavía |
| IA responsable | **3** | Declaración completa, con un fallo de la IA contado y las filas marcadas |

- **Lo que está muy bien:** que el resultado negativo se cuenta tal cual. La red neuronal tenía la mejor
  media y **no** se eligió, y el descenso en test se explica con el análisis de errores en lugar de
  maquillarse.
- **Lo que yo cambiaría, y por qué:** el lector. Ahora mismo el asistente **identifica** bien el título
  (Recall@1 = 1,000) pero no sabe **contar ni listar**, y eso son 10 de las 40 preguntas: sin tocar el
  recuperador se podrían ganar 5 respuestas en test.
