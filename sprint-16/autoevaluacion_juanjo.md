# Autoevaluación y coevaluación · «Entrega final: evaluar, demostrar y documentar»

**Nombre:** Juanjo · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · curso IFCD107 · **Sprint 16**

> El proyecto y su elaboración técnica son **trabajo conjunto del EQUIPO AZUL**. Esta hoja es la reflexión
> individual que pide la actividad; no reparte la autoría de nada de lo entregado. En este sprint mi rol fue
> **Scrum Master** y el de Nauzet **IA responsable**.

---

## 1. Autoevaluación

**Repaso rápido** (Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿La evaluación en test se hizo una sola vez, con gráficos y análisis de errores? | **A medias, y está declarado.** El test se usó una vez en S15 y aquí se ha **reproducido** exactamente (7/16, 0 alucinaciones, los mismos 9 fallos). Hubo una **segunda lectura declarada** para medir el antes/después de la mitigación, con un contador en el cuaderno que impide una tercera. Gráficos: matriz de confusión, curva del umbral y dos figuras por subgrupo, todas con título-conclusión |
| ¿Hay rendimiento por subgrupos y una mitigación aplicada **y medida**? | **Sí.** Por tipo de pregunta, por exigencia, por grado y por «¿pide el código oficial?». Cuatro medidas probadas: tres descartadas porque empeoraban o no mejoraban, y la cuarta (**M-4**) aplicada con medición antes/después por subgrupo y coste declarado |
| ¿El registro de riesgos está cerrado y hay clasificación RGPD / AI Act justificada? | **Sí.** Cerrado con 16 riesgos, estado y evidencia; RGPD (sin datos personales) y AI Act (riesgo limitado) justificados, y la clasificación no se presenta como una certificación |
| ¿El demostrador funciona desde cero, gestiona entradas erróneas y avisa de la incertidumbre? | **Sí.** Un comando y arranca; probado con 3 entradas normales, 1 imposible y 1 vacía, más solo dígitos, 400 caracteres, pregunta fuera de alcance y título inexistente. El aviso de incertidumbre sale con las cifras reales del modelo |
| ¿Hay pruebas (`pytest -q`) y vídeo plan B? | **A medias.** `pytest -q` → **29 pruebas en verde** (4,1 s). El vídeo **no está grabado**; hay guion de 90 s y capturas reales, y se ha decidido no fabricar uno falso |
| ¿`requirements.txt` con versiones y README probado por otra persona del equipo? | **A medias.** Versiones fijas y versión de Python en `demostrador/requirements.txt`; el README lo revisó la otra persona del equipo, pero **no se ha podido clonar el repositorio** porque no está publicado |
| ¿Model card y memoria (10–15 páginas) en PDF dentro de `docs/`? | **Sí.** `docs/model_card.md` y `docs/memoria_tecnica.pdf` de **12 páginas**, con la fuente en la carpeta de trabajo del equipo para poder corregirla |
| ¿Etiqueta `v1.0-entrega` creada antes de las 14:30? | **No.** Sin identidad de Git ni credenciales no se puede publicar, y no se ha inventado un historial de commits |
| ¿Cada integrante ha entregado su coevaluación? | **Todavía no.** La de la review está dentro de esta hoja; la **confidencial del anexo B** está redactada y revisada en `entrega_al_docente_NO_SUBIR/`, pero **falta que cada persona la firme y la envíe** al docente por el canal privado |

**Puntuación de 1 a 4** (con la rúbrica del reto):

| Criterio | Mi puntuación | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | El cuaderno reproduce el test de S15 al dígito, hay métrica por subgrupo, la mitigación se eligió en desarrollo y se midió antes/después, el demostrador rechaza entradas erróneas y `pytest` pasa; además hay intervalos de incertidumbre y comparación de dos mitigaciones | Nada del criterio; el trabajo que queda es de contenido (lector de recuentos y subtipo nuevo en el banco), no de nivel |
| Reproducibilidad | **2** | Están los comandos, las versiones, el tiempo, la estructura y el comando único de la demo, pero **sin repositorio publicado no hay commits de las dos personas ni etiqueta**, y nadie de fuera lo ha clonado | Publicar el repositorio, subir los ficheros con la cuenta de cada uno, crear la etiqueta y pedir una prueba en limpio en un Colab |
| Análisis y comunicación al cliente | **4** | La memoria y el README dicen la cifra real (62,5 %) junto al umbral que no se alcanza, las cifras coinciden en los cinco documentos y el demostrador comunica la incertidumbre en cada respuesta | Nada del criterio; a futuro, medir el ahorro de tiempo con una persona real |
| IA responsable | **4** | Registro cerrado y con evidencia, límites y usos prohibidos en la model card, demostrador que se niega a inventar y a guardar consultas, uso de IA declarado, y **dos fallos concretos contados** con la decisión tomada | Nada del criterio; queda abierto R-09 (recuentos) y está declarado |

- **Lo que más me costó fue** el **demostrador**. Pasar de un cuaderno que imprime resultados a una aplicación que
  cualquiera pueda usar obliga a decidir qué se enseña y qué no: al principio la respuesta era solo el título, y
  tuvimos que añadir la lectura del campo, la cita oficial, la probabilidad y el aviso. Y a **no romperse** con una
  entrada vacía, que es lo que más veces falla en una demo delante de gente.
- **He usado IA para** escribir y depurar código y para revisar la redacción de la documentación. **Lo que he
  comprobado a mano** es que el demostrador **no escribe nada en disco** (hay una prueba que compara el contenido de
  las carpetas antes y después de varias consultas), que el artefacto cargado desde `modelo/` es el mismo
  del Sprint 15 (huella `sha256`) y que las respuestas del vídeo guion coinciden con lo que devuelve el sistema hoy.

---

## 2. Coevaluación (durante la review)

**Trabajo revisado de:** el otro integrante del EQUIPO AZUL (revisión cruzada interna: cada uno revisa la parte del
entregable que no escribió) · **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** ✔ (sí) · ✘ (no) · — (no procede)

| Entregable | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `notebooks/04_evaluacion.ipynb` | ✔ | 38 celdas que se ejecutan de arriba abajo en 23 s, con 18 comprobaciones internas y las figuras guardadas |
| `docs/riesgos_eticos.md` | ✔ | Cerrado, con la equivalencia de identificadores explicada: se entiende por qué un riesgo de S14 tiene ahora otro número |
| `docs/model_card.md` | ✔ | Corta y con lo que hace falta para decidir: métricas, subgrupos, usos no permitidos y cuándo no fiarse |
| `docs/memoria_tecnica.pdf` | ✔ | Se lee sin abrir el cuaderno; los límites van antes que las conclusiones, y no promete nada que no esté medido |
| `docs/figuras/` | ✔ | Cuatro figuras con título que dice la conclusión, no el nombre del eje |
| `autoevaluacion_nauzet.md` | ✔ | Dice lo que falta sin adornarlo (reproducibilidad 2 por el repositorio sin publicar) |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Comparó cuatro mitigaciones y adoptó la que no cuesta nada en desarrollo; el análisis de errores deja claro que el techo viene de la métrica, no del modelo |
| Reproducibilidad | **2** | Coincido: el contenido está, la evidencia de Git no existe todavía |
| Análisis y comunicación al cliente | **4** | La frase «el sistema no contesta más: contesta mejor» resume el resultado sin exagerarlo |
| IA responsable | **4** | La tabla de riesgos con estado y evidencia es lo más útil del entregable para quien tenga que decidir si lo adopta |

- **Lo que está muy bien:** que el **mismo cuaderno se niegue a seguir** si el banco o el artefacto no son los
  heredados. Eso convierte la evaluación en algo que se puede creer, no en una captura de pantalla.
- **Lo que yo cambiaría, y por qué:** añadiría **una prueba de integración sobre las 16 preguntas del test** en la
  batería de `pytest`, no solo en el cuaderno. Hoy está comprobado en el cuaderno; llevarlo a las pruebas dejaría la
  garantía también al lanzar la demo.
