# Autoevaluación y coevaluación · «Entrega final: evaluar, demostrar y documentar»

**Nombre:** Nauzet · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · curso IFCD107 · **Sprint 16**

> El proyecto y su elaboración técnica son **trabajo conjunto del EQUIPO AZUL**. Esta hoja es la reflexión
> individual que pide la actividad; no reparte la autoría de nada de lo entregado. En este sprint mi rol fue
> **IA responsable** y el de Juanjo **Scrum Master**.

---

## 1. Autoevaluación

**Repaso rápido** (Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿La evaluación en test se hizo una sola vez, con gráficos y análisis de errores? | **A medias, y está declarado.** El test se consumió **una vez** en S15, con el modelo ya elegido. En S16 se ha **reproducido** al dígito (7/16 y los mismos 9 fallos) y se ha leído **una segunda vez y última** para medir el antes/después de una mitigación que ya estaba cerrada en desarrollo. El cuaderno lleva un contador que impide una tercera lectura. Hay gráficos (matriz de confusión, curvas, figuras por subgrupo) y análisis de los 9 fallos uno a uno |
| ¿Hay rendimiento por subgrupos y una mitigación aplicada **y medida**? | **Sí.** Cuatro ejes: tipo, `espera`, grado y «¿pide el código oficial?». Y **cuatro mitigaciones**: tres descartadas con datos (M-1, M-2, M-3) y **M-4 aplicada y medida antes/después** en desarrollo y en test, con su coste. La familia profesional **no** es analizable (8 familias para 16 preguntas) y se dice |
| ¿El registro de riesgos está cerrado y hay clasificación RGPD / AI Act justificada? | **Sí.** 16 riesgos con estado y evidencia. Además se resolvió una **colisión real de identificadores** entre S14 y S15 (R-06 y R-07 significaban cosas distintas) con tabla de equivalencias y sin borrar filas |
| ¿El demostrador funciona desde cero, gestiona entradas erróneas y avisa de la incertidumbre? | **Sí.** Un comando (`streamlit run demostrador/app.py`), probado por HTTP y con el simulador de Streamlit. Rechaza vacío, solo dígitos, 400 caracteres y peticiones de inventar. El aviso lleva las cifras reales leídas del fichero de métricas |
| ¿Hay pruebas (`pytest -q`) y vídeo plan B? | **A medias.** `pytest -q` pasa (**29 pruebas**). El **vídeo no está grabado**: hay guion y capturas reales en la carpeta de trabajo del equipo, pero no se ha creado un vídeo ficticio |
| ¿`requirements.txt` con versiones y README probado por otra persona del equipo? | **A medias.** `demostrador/requirements.txt` tiene versiones fijas y la versión de Python. El README lo ha revisado la otra persona del equipo (revisión cruzada), **pero nadie de fuera lo ha clonado** porque el repositorio no está publicado |
| ¿Model card y memoria (10–15 páginas) en PDF dentro de `docs/`? | **Sí.** `docs/model_card.md` (9 apartados) y `docs/memoria_tecnica.pdf`, **12 páginas**, con fuente reproducible en la carpeta de trabajo del equipo |
| ¿Etiqueta `v1.0-entrega` creada antes de las 14:30? | **No.** El repositorio del equipo no está publicado: `git` no tiene identidad configurada y no hay credenciales. **No se ha inventado un historial** |
| ¿Cada integrante ha entregado su coevaluación? | **Todavía no.** La de la review está dentro de esta hoja; la **confidencial del anexo B** está redactada y revisada en `entrega_al_docente_NO_SUBIR/`, pero **falta que cada persona la firme y la envíe** al docente por el canal privado |

**Puntuación de 1 a 4** (con la rúbrica del reto):

| Criterio | Mi puntuación | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | El cuaderno reproduce S15 al dígito, mide por subgrupos, elige la mitigación con desarrollo y la mide antes/después, analiza los errores con ejemplos y el demostrador rechaza entradas erróneas con `pytest` en verde; además hay **intervalos de incertidumbre** y **comparación de dos mitigaciones** | Nada del criterio: el siguiente paso real es cubrir el subtipo «código oficial» en desarrollo y añadir un lector de recuentos, que es contenido nuevo, no nivel de rúbrica |
| Reproducibilidad | **2** | Están los comandos, las versiones fijas, la versión de Python, el tiempo, la estructura y un comando único para la demo, pero **faltan los commits de las dos personas, la etiqueta y la prueba en limpio ajena**: el repositorio no está publicado | Publicar el repositorio, hacer commits con la cuenta de cada uno, crear `v1.0-entrega` y pedir a otra persona que lo clone en un Colab limpio |
| Análisis y comunicación al cliente | **4** | La memoria empieza con un resumen ejecutivo que se entiende sin leer el resto, las cifras son idénticas en los cinco documentos y las recomendaciones están priorizadas diciendo qué **no** hacer con el modelo | Nada del criterio; a futuro, cuantificar el ahorro de tiempo humano con una sesión cronometrada con una persona real |
| IA responsable | **4** | Registro cerrado con evidencia, clasificación justificada, mitigación medida, límites en la model card, supervisión y transparencia explicadas, uso de IA declarado, **y se cuentan dos fallos concretos** (una mitigación que empeoraba y un error propio en la curva del umbral) con qué se decidió | Nada del criterio; el trabajo pendiente es aplicar la mitigación al subgrupo que queda abierto (R-09) |

- **Lo que más me costó fue** entender que **el umbral no era el problema**. Probé tres formas de moverlo y todas
  daban lo mismo o peor: en desarrollo el sistema contesta 11 preguntas y **las acierta todas**. Fue al mirar la
  matriz de confusión cuando vi el patrón de verdad: no fallaba al decidir *si* contestar, fallaba al decidir **de
  qué título hablaba** cuando la pregunta lo citaba entre comillas.
- **He usado IA para** escribir y depurar el código del cuaderno, del demostrador y de las pruebas, y para revisar
  la redacción de la documentación. **Lo que he comprobado a mano** es que el cuaderno reproduce las 16 decisiones
  de test del Sprint 15 y sus 9 fallos, que las 29 pruebas pasan, que el demostrador no escribe nada en disco y que,
  de las **tres lecturas del test en todo el proyecto** (la de S15 y dos en S16), ninguna sirvió para elegir.
  **Un error que detecté y corregí:** la primera versión de la curva del umbral usaba el resultado final de cada
  pregunta en lugar de «qué pasaría si contestara», y dibujaba una meseta falsa; la delató que el recuento de
  preguntas contestadas no cuadraba con la tabla de la evaluación. **Y una corrección de cierre que me toca asumir:**
  la comparación 7/16 → 10/16 se presentaba como una mejora sin advertir de que la regla se diseñó con el análisis
  de errores del propio test; ahora se explica como **comparación condicionada** en el README, la model card y la
  memoria (riesgo R-16).

---

## 2. Coevaluación (durante la review)

**Trabajo revisado de:** el otro integrante del EQUIPO AZUL (revisión cruzada interna: cada uno revisa la parte del
entregable que no escribió) · **Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?** ✔ (sí) · ✘ (no) · — (no procede)

| Entregable | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `demostrador/logica.py`, `demostrador/app.py` y `demostrador/tests/test_logica.py` | ✔ | Arranca con un comando, valida las entradas y no se rompe; el aviso de incertidumbre lee las métricas del fichero, así que no puede contradecir a la memoria. 29 pruebas en verde |
| `docs/model_card.md` | ✔ | Los 9 apartados, con el rendimiento por subgrupo y los usos no permitidos; las cifras coinciden con la memoria |
| `docs/memoria_tecnica.pdf` | ✔ | 12 páginas con figuras con pie y referencias; el resumen ejecutivo se entiende sin leer el resto |
| `experimentos/registro_s16.csv` | ✔ | 7 filas con las 12 columnas del registro de S15, `id` desde 26; las notas de las filas 26 y 32 declaran las lecturas del test y la advertencia metodológica de la 32 |
| `README.md` | ✔ | Reproducible paso a paso, con la huella de los dos ficheros de entrada y sin prometer lo que no hay |
| `docs/riesgos_eticos.md` | ✔ | Registro cerrado (16 riesgos), con R-16 declarado y la colisión de identificadores resuelta |
| `docs/guion_demo.md` · `docs/storyboard_demo.md` | ✔ | Guion de 3–5 min y storyboard escena a escena, con capturas reales y las escenas que requieren acción manual marcadas |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | La mitigación está validada en desarrollo antes de tocar el test y su efecto se mide por subgrupo; no se contesta ni una pregunta más. **Con una salvedad declarada:** la mejora es una comparación condicionada (ver R-16), así que el nivel se sostiene siempre que esa advertencia viaje con la cifra |
| Reproducibilidad | **2** | Todo lo del contenido está, pero sin repositorio publicado no hay commits ni etiqueta que enseñar |
| Análisis y comunicación al cliente | **4** | La memoria no esconde el 62,5 % ni el techo del 75 %; explica por qué el umbral no era el problema |
| IA responsable | **4** | Los límites están escritos en los tres sitios donde se leen (README, model card y demostrador) y coinciden |

- **Lo que está muy bien:** que los **resultados negativos se quedan escritos**. Las tres mitigaciones descartadas
  siguen en el registro con su cifra, y el documento cuenta el error de la curva en lugar de borrarlo.
- **Lo que yo cambiaría, y por qué:** el **vídeo**. Con el guion y el storyboard ya escritos (`docs/guion_demo.md` y
  `docs/storyboard_demo.md`) y las capturas reales guardadas, grabarlo es cuestión de grabar la pantalla. Y lo otro
  que cambaría es haber **publicado el repositorio en el Sprint 14**: sin historial no hay commits ni etiqueta, y esa
  es la carencia que nos deja en reproducibilidad 2.
