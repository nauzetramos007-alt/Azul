# Autoevaluación y coevaluación · «El mejor modelo, demostrado»

**Nombre:** Juanjo · **Equipo:** **EQUIPO AZUL · Nauzet y Juanjo** · curso IFCD107 · Sprint 15

> El proyecto y su elaboración técnica son **trabajo conjunto del EQUIPO AZUL**. Esta hoja es la reflexión
> individual que pide la actividad; no reparte la autoría de nada de lo entregado.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Juanjo

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página; contesta Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿Hay baseline + ≥ 3 modelos + 1 neuronal (o LLM/RAG) con la **misma** partición? | **Sí.** Baseline de S14, TF-IDF palabra, TF-IDF carácter, BM25 y LSA/SVD como clásicos, dos redes `MLPClassifier` y un LLM/RAG local, todos con la partición 24/16 congelada en S14 |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | **Sí.** Sin series ni grupos: la partición es la misma de S14 y el umbral de abstención se elige con validación interna dentro del pliegue de entrenamiento |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | **Sí.** 25 filas: 16 de Nauzet y 9 mías, con la columna `responsable` como quién lanzó cada prueba en el cuaderno compartido |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | **Sí.** Semilla 42, `datos_hash` 99e8b7c6 en las 25 filas, versiones en `metadatos.json` y el cuaderno ejecutado entero cuatro veces |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | **Sí.** Logística de alcance + TF-IDF 1-1: 0,667 ± 0,177, 1,2 s, doce coeficientes; la red neuronal tenía la mejor media (0,680) y quedó descartada por estar dentro del ruido |
| ¿El test se evaluó una sola vez, después de elegir? | **Sí.** 7/16 = 43,8 % y 0 alucinaciones; el resultado no gustó y se anotó, no se volvió a elegir |
| ¿Hay modelo guardado y primera explicación? | **Sí.** `modelo_candidato.joblib`, `metadatos.json` y `explicacion_modelo.png` con dos paneles de permutación |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | **A medias.** Los roles del sprint están definidos en el README del proyecto; el tablero y la retro se cierran en la ceremonia del 3/12. **Acción concreta propuesta:** cambiar el lector para que sepa contar y listar (10 de las 40 preguntas), y ampliar el banco con los subtipos que hoy solo están en test |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **3** | Las 25 pruebas usan la misma partición y la misma métrica congelada, los hiperparámetros se ajustan solo con validación, la lista de fugas está contestada y **verificada con código**, y el test se evaluó una sola vez | Cubrir los subtipos en desarrollo: el test salió 0,23 por debajo y el análisis de errores dice exactamente por qué |
| Reproducibilidad | **3** | Semilla, versiones, huella y tiempos en todas las filas; el cuaderno se rehace de cero y da las mismas cifras (0,667 ± 0,177 y 7/16) | Publicar los 3 *commits* de personas distintas y subir el modelo junto a los metadatos en la carpeta `sprint-15/` |
| Análisis y comunicación al cliente | **3** | La justificación explica con palabras normales qué se gana frente al baseline (0,373 → 0,667; alucinaciones 12,5 % → 0 %) y que la diferencia con el segundo candidato puede ser ruido | Medir el tiempo de una persona real resolviendo las consultas, que es el ahorro que le importa al cliente |
| IA responsable | **3** | Uso de IA declarado y marcado en las 25 filas, con tres correcciones concretas y un fallo de la IA que se detectó al ver una cifra «demasiado limpia» | Documentar un límite más de la explicación: los campos del índice son redundantes entre sí y la permutación no los separa bien |

- **Lo que más me costó fue** que el **umbral de abstención se eligiera sin fuga**: mi primera versión lo
  elegía con el propio pliegue de validación, que es exactamente lo que el reto advierte, y hubo que
  montar una validación interna de 3 pliegues dentro del pliegue de entrenamiento. Y **por qué** costó:
  porque con 24 preguntas cada pliegue tiene 4 o 5, y cualquier atajo se nota mucho en el resultado.
- **He usado IA para** escribir y depurar el código del cuaderno y para revisar si había fugas en el
  pipeline, **y lo que he comprobado a mano es** que el baseline de S14 se reproduce (10/24 en desarrollo
  con el umbral 0,60), que la regla de acierto y el banco de preguntas **no** se han tocado, y que cada
  cifra de la tabla comparativa sale de ejecutar la prueba, no de copiarla.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** el otro integrante del **EQUIPO AZUL** (revisión cruzada
interna: cada uno revisa la parte del entregable que no escribió) · **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `registro.csv` | ✔ | 25 filas con modelo, ajustes, métrica, desviación y tiempo; el baseline en la fila 1 y ninguna columna obligatoria vacía |
| `03_modelos.ipynb` | ✔ | Reproducible y legible; la partición se rehace con la semilla y hay una comprobación que detecta si alguien usa el test antes de tiempo |
| `justificacion_candidato.md` | ✔ | Una tabla completa con coste y explicabilidad, el resultado en test dicho sin adornos y la revisión con la rúbrica anotada |
| `modelo_candidato.joblib` + `metadatos.json` | ✔ | Artefacto cargable (1,0 MB) con índice, clasificador y umbral; los metadatos incluyen cómo regenerarlo |
| `explicacion_modelo.png` | ✔ | Se lee de un vistazo: los rasgos de fuera de alcance son los que deciden abstenerse |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **3** | Método limpio y comprobado; el resultado en test es modesto y se explica en vez de esconderse |
| Reproducibilidad | **3** | Cuatro ejecuciones completas con las mismas cifras; queda publicar los commits |
| Análisis y comunicación al cliente | **3** | Se entiende por qué gana el candidato y qué falta para llegar al 80 % de aciertos |
| IA responsable | **3** | Declaración honesta, con el fallo de la caché en la permutación contado como aviso |

- **Lo que está muy bien:** la **demostración de la fuga**. Ver un sistema con 0,747 de acierto y saber que
  está prohibido tocar el test es la mejor prueba de que la comparación se ha hecho sin engañarse.
- **Lo que yo cambiaría, y por qué:** la red neuronal merecería una segunda oportunidad con más preguntas
  de desarrollo. Hoy su ventaja (+0,013) cabe dentro del ruido y por eso no se elige, pero con un banco más
  grande podría dejar de ser ruido.
