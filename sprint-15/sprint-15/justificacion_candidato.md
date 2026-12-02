# Justificación del modelo candidato · Sprint 15

**EQUIPO AZUL · Nauzet y Juanjo** · curso IFCD107 · Brief 3 (Asistente de FP) · Sprint 15 «El mejor modelo, demostrado»

> **Candidato elegido: `TFIDF_1_1+alcance_LR_C1.0`**
> Recuperador **TF-IDF de palabras (n-gramas 1-1, `sublinear_tf`) + similitud del coseno** sobre los
> 223 títulos del catálogo, con un **clasificador de alcance** (regresión logística, `C = 1.0`,
> `class_weight = balanced`) entrenado con **12 rasgos de la pregunta** que decide cuándo el asistente
> debe contestar **«No consta»**.
>
> **Validación** (cruzada 5×3 = 15 evaluaciones, 24 preguntas de desarrollo): **0,667 ± 0,177** de acierto ·
> Recall@1 **1,000** · MRR@5 **1,000** · **1,2 s** toda la validación.
> **Test** (evaluado **una sola vez**, 16 preguntas): **7/16 = 43,8 %** de acierto y **0 alucinaciones**.
> **Baseline de S14** en el mismo test: 4/16 = 25,0 % y 2/16 = 12,5 % de alucinaciones.

---

## 1 · Qué se ha comparado y con qué reglas

No se ha inventado un problema nuevo: se continúa el **asistente de orientación sobre FP** del Sprint 14
(Brief 3), con su banco de 40 preguntas, su base de 223 títulos y su **evaluación congelada** (métrica de
acierto, umbral del 80 % de aciertos y del 10 % de alucinaciones, partición 24/16 estratificada por tipo y
semilla 42). Lo que se ha hecho es **medir 25 configuraciones reales** de ese asistente.

La pregunta del sprint —*«¿qué modelo es el mejor y cómo lo demostramos sin engañarnos?»*— se traduce
aquí en dos preguntas técnicas:

1. **¿Con qué representación y qué función de búsqueda se encuentra el título correcto?**
   (cobertura léxica del baseline · TF-IDF palabra · TF-IDF carácter · BM25 · LSA/SVD · reordenadores
   supervisados de pares pregunta–título).
2. **¿Cómo se decide abstenerse?** El recuperador *siempre* encuentra algo: la decisión de no contestar es
   lo que separa a un asistente honesto de uno que inventa. Se compara un **umbral sobre la similitud**
   (lo que hacía S14) con un **clasificador de alcance** entrenado, y con un **LLM/RAG** generativo local.

Todo se mide igual: misma partición de test (intacta hasta el paso 5), las mismas 24 preguntas de
desarrollo, validación cruzada `RepeatedStratifiedKFold(5×3)`, **umbral de abstención elegido solo dentro
del pliegue de entrenamiento** (con validación interna de 3 pliegues) y la **misma regla** que S14
(maximizar aciertos; a igualdad, minimizar alucinaciones). El ajuste de hiperparámetros se hizo **solo con
validación**: 4 configuraciones de TF-IDF, 3 de BM25, 3 de LSA/SVD, 3 valores de `C`, 3 familias de
clasificador, 3 familias de reordenador.

## 2 · Tabla comparativa (25 pruebas reales, todas en `registro.csv`)

| # | Modelo / configuración | Acierto validación (media ± desv.) | Recall@1 | Tiempo | Complejidad · explicabilidad | Comentario |
|---|---|---|---|---|---|---|
| 1 | **Baseline S14** · cobertura léxica | 0,373 ± 0,207 | 0,367 | 0,3 s | referencia | Reproduce S14 (10/24 = 41,7 % en desarrollo). Encuentra mal: R@1 0,367 |
| 2 | TF-IDF palabra 1-1 | 0,433 ± 0,119 | **1,000** | 0,4 s | baja · muy alta | Recupera perfecto, pero **no sabe abstenerse** |
| 3 | TF-IDF palabra 1-2 | 0,393 ± 0,112 | 0,900 | 0,5 s | baja · muy alta | Peor que 1-1: los bigramas diluyen |
| 4 | TF-IDF palabra 1-3 | 0,393 ± 0,112 | 0,900 | 0,6 s | baja · muy alta | Sin mejora |
| 5 | TF-IDF palabra sin `sublinear_tf` | 0,463 ± 0,147 | 0,800 | 0,5 s | baja · muy alta | Sube el acierto y baja R@1: señal mixta |
| 6 | TF-IDF carácter 3-5 | 0,450 ± 0,176 | 0,911 | 0,6 s | baja · alta | Robusto a erratas, pero no arregla la abstención |
| 7 | BM25 (k1=1,5 · b=0,75) | 0,297 ± 0,200 | 0,700 | 0,8 s | baja · alta | Peor que TF-IDF en títulos cortos |
| 8 | BM25 (k1=0,9 · b=0,4) | 0,310 ± 0,200 | 0,700 | 0,8 s | baja · alta | — |
| 9 | BM25 (k1=2,0 · b=1,0) | 0,340 ± 0,189 | 0,800 | 0,8 s | baja · alta | El mejor BM25 y aun así por debajo |
| 10 | LSA/SVD 50 componentes | 0,390 ± 0,127 | 0,711 | 0,6 s | baja · media | La reducción latente no aporta |
| 11 | LSA/SVD 100 componentes | 0,323 ± 0,170 | 0,633 | 1,0 s | baja · media | — |
| 12 | LSA/SVD 200 componentes | 0,450 ± 0,160 | 0,900 | 1,6 s | baja · media | Con 200 se acerca al TF-IDF original |
| 13 | **TF-IDF 1-1 + alcance · LogReg C=1,0** | **0,667 ± 0,177** | **1,000** | 1,2 s | media · alta (12 coeficientes) | **CANDIDATO** |
| 14 | TF-IDF 1-1 + alcance · LogReg C=0,1 | 0,667 ± 0,177 | 1,000 | 0,6 s | media · alta | Idéntico: la regularización no cambia nada |
| 15 | TF-IDF 1-1 + alcance · LogReg C=10 | 0,667 ± 0,177 | 1,000 | 0,7 s | media · alta | Idéntico |
| 16 | TF-IDF 1-1 + alcance · **bosque aleatorio** | 0,487 ± 0,136 | 1,000 | 31,8 s | media · media | 25× más lento para 0,18 menos |
| 17 | TF-IDF 1-1 + alcance · **red neuronal (MLP)** | **0,680 ± 0,179** | 1,000 | 8,1 s | alta · baja | Mejor media, **dentro del ruido** del candidato y 6× más lenta |
| 18 | TF-IDF 1-2 + alcance · LogReg | 0,627 ± 0,147 | 0,900 | 0,7 s | media · alta | Confirma que 1-1 es mejor base |
| 19 | TF-IDF carácter + alcance · LogReg | 0,627 ± 0,207 | 0,911 | 0,6 s | media · alta | Empatado, con más desviación |
| 20 | TF-IDF 1-1 + alcance **sin el vocabulario de alcance** | 0,487 ± 0,115 | 1,000 | 1,2 s | media · alta | **Ablación**: sin el vocabulario se pierden 0,18 |
| 21 | Reordenador de pares · LogReg | 0,393 ± 0,153 | 0,900 | 2,4 s | alta · media | 14 rasgos por par; no aporta |
| 22 | Reordenador de pares · bosque | 0,353 ± 0,154 | 0,856 | 48,6 s | alta · baja | El más caro de todos |
| 23 | Reordenador de pares · red neuronal | 0,393 ± 0,218 | 0,800 | 14,3 s | alta · baja | La más inestable (desv. 0,218) |
| 24 | **LLM/RAG local** (`llama3.2`, k=3, temp. 0) | 0,583 *(una sola partición)* | — | 199,9 s | muy alta · baja | Cuesta ~320× más **por consulta** que el candidato para 0,08 menos; no reproducible bit a bit |
| 25 | *`Fuga_Espia_respuestas_del_banco`* | *0,747 ± 0,140* | — | 0,3 s | — | **ALARMA**: mira la respuesta del banco. Excluida |

## 3 · Coste y beneficio

**Frente al baseline.** De **0,373** a **0,667** de acierto en validación (+0,294, casi el doble) por
**1,0 s más** de cómputo. En test: de 4/16 a 7/16 aciertos y **de 12,5 % a 0 % de alucinaciones** (el
umbral del 10 % que pide el cliente **se cumple por primera vez**). El beneficio es grande, el coste es
despreciable: es una sustitución, no un lujo.

**Frente a la red neuronal.** La `MLP` da 0,680 ± 0,179 y el candidato 0,667 ± 0,177: la diferencia
(+0,013) es **mucho menor que la desviación de cualquiera de los dos** (0,18), así que es ruido. Cuesta
8,1 s frente a 1,2 s, tiene cientos de parámetros opacos y su explicación es peor. Con 24 preguntas no
hay ninguna razón para pagar eso.

**Frente al LLM/RAG.** Es la alternativa más interesante del Brief 3 y **no gana**: 0,583 en la única
partición de validación, 8,3 s por consulta (frente a 0,026 s por consulta del candidato en test) y
resultados que no se pueden reproducir bit a bit (temperatura 0 y semilla fija, pero un modelo de lenguaje
no es determinista entre versiones ni máquinas). Sí es **mejor absteniéndose de forma semántica**: dijo
«No consta» en cinco de las siete preguntas fuera de alcance, sin necesidad de vocabulario. Es la línea a
explotar en el Sprint 16, pero hoy no compensa.

**Frente a los reordenadores supervisados.** La familia de *learning to rank* (14 rasgos por par
pregunta–título) **no aporta nada** aquí (0,353–0,393): con solo unas 9 preguntas positivas en cada pliegue
de entrenamiento (11 en todo desarrollo), el modelo no tiene de dónde aprender. Es un resultado negativo
útil: más maquinaria no es mejor modelo.

**Lo que de verdad mueve la aguja** no es el recuperador, es la **abstención**. Entre las familias de
recuperación el Recall@1 va de 0,37 a 1,00 y el acierto solo sube de 0,37 a 0,46; al añadir el
clasificador de alcance salta a 0,667. El cuello de botella del asistente no es *encontrar* el título
(los títulos son denominaciones cortas y distintivas) sino **saber cuándo la pregunta se sale del
catálogo**.

## 4 · Por qué este candidato (y no el de mejor número)

1. **Se elige con validación, nunca con el test.** El test no se ha evaluado hasta el paso 5.
2. **Regla del solape:** con el mejor (0,680) están **dentro del ruido** seis configuraciones, entre ellas
   las tres logísticas y la red neuronal. Cuando la diferencia cabe en la desviación, **no se puede
   afirmar que uno sea mejor**.
3. **Entre los empatados, gana el más simple, el más rápido y el más explicable**: complejidad 2 (una
   regresión logística con 12 coeficientes legibles) frente a complejidad 3 (red neuronal). Y dentro de
   las tres logísticas (medias y desviaciones idénticas) se queda la de `C = 1.0`, la configuración de
   partida del plan.
4. **Hipótesis de por qué gana, contrastada con la explicación del paso 5:** el modelo gana por la
   **política de abstención**, y la importancia por permutación lo confirma —los dos rasgos que más pesan
   son `tiene_cues_fuera` y `cobertura_denominacion` (0,040 de caída de AUC cada uno), es decir, la señal
   de fuera de alcance y el ajuste del título, **no la similitud máxima** (`max_cos_tfidf` = 0,000). Eso
   explica por qué un umbral sobre la similitud no podía funcionar: las preguntas fuera de alcance
   contienen el nombre del título y puntúan alto.

## 5 · Resultado en test (evaluado una sola vez)

Con el candidato ya elegido y el umbral fijado con desarrollo (0,522):

| | Aciertos | Alucinaciones |
|---|---|---|
| **Candidato** (test, 16 preguntas) | **7/16 = 43,8 %** | **0/16 = 0,0 %** |
| Baseline de S14 (test publicado en S14) | 4/16 = 25,0 % | 2/16 = 12,5 % |
| Umbral del cliente | ≥ 80 % | ≤ 10 % |

**Se cumple el umbral de alucinaciones (0 % frente al 10 % exigido) y no se cumple el de aciertos.** Se
dice tal cual: el asistente **no está listo para producción** en acierto.

**El test salió 0,229 por debajo de la validación, y no es sobreajuste.** Los nueve fallos se explican:
4 son preguntas de **recuento** (`agregado`), que el lector `recuperar y leer` no sabe hacer (limitación
anunciada desde el principio, techo 30/40); 4 son las cuatro preguntas de tipo `titulo` del test y **las
cuatro piden el código oficial**, un subtipo que **en desarrollo no existe** (las tres preguntas de
`titulo` de desarrollo piden requisitos, acceso y norma); y 1 es una confusión entre dos títulos de la
misma familia. La partición está equilibrada por **tipo** pero no por **subtipo**: con 24 preguntas de
desarrollo, esa es la lección del sprint. **No se ha cambiado el candidato después de verlo.**

## 6 · Limitaciones

* **Recuentos y listados**: 10 de las 40 preguntas piden «cuántos» o «qué ciclos»; el lector no los
  produce y la métrica congelada los cuenta como fallo. Techo real de acierto: 30/40.
* **Muy pocas preguntas**: 24 de desarrollo y 16 de test; cada pliegue tiene 4–5 preguntas y la desviación
  entre pliegues es 0,18. Por eso la regla del solape deja casi todo empatado y **no se puede afirmar
  superioridad estadística**, solo que el candidato no es peor y cuesta mucho menos.
* **25 pruebas y 24 preguntas**: quedarse con la mejor de 25 **infla** la cifra de validación. Por eso no
  se eligió el máximo absoluto, sino el más simple dentro del ruido.
* **Validación que no anticipa el test**: la caída de 0,23 muestra que el banco no cubre todos los
  subtipos en desarrollo.
* **El vocabulario de fuera de alcance es conocimiento del dominio** escrito a mano a partir del alcance
  declarado en S14 (no del banco). La ablación dice que aporta 0,18; si el catálogo cambia, hay que
  revisarlo.
* **El LLM/RAG se midió con una sola partición** (y con un modelo local de 3B): su cifra no lleva
  desviación y no es comparable a una media ± desviación.
* **La explicación no es causal**: dice qué usa el modelo, no qué provoca el acierto. Y el campo del
  índice que más sostiene la búsqueda (`denominacion`: al permutarlo, el MRR@5 cae 0,158 y el Recall@1
  0,182) no es el único: los `modulos` desambiguan títulos parecidos.

## 7 · Uso de la IA (declarado)

* **Qué se pidió.** Apoyo para escribir y depurar el código del cuaderno (bucle de validación cruzada,
  caché de puntuaciones, gráficos) y para revisar la lista de fugas.
* **Qué se revisó y se cambió.** Todo el código se ejecutó y se leyó línea a línea. Se **corrigieron tres
  propuestas de la IA**: (a) la primera versión del reordenador entrenaba con los 223 títulos de cada
  pregunta y la red degeneraba (R@1 = 0,000) hasta que se muestrearon **negativos difíciles** con BM25;
  (b) la primera versión elegía el umbral de abstención **con el propio pliegue de validación**: era una
  fuga y se sustituyó por validación interna de 3 pliegues; (c) se **descartó** un rasgo que proponía la
  IA («¿el código de la pregunta coincide con el del título?») porque convertía la búsqueda en una
  comparación de cadenas.
* **Un fallo concreto de la IA.** La primera explicación por permutación permutaba los campos del índice
  **sin invalidar la caché de puntuaciones**: las nueve permutaciones daban exactamente 0,000 de
  importancia, como si ningún campo importara. Lo delató que la cifra era *demasiado limpia*. Es el aviso
  del reto al revés: un resultado perfecto también puede ser un error.
* **Marcado en el registro.** Las 25 filas de `registro.csv` llevan en `notas`: «código generado con
  ayuda de IA y revisado y ejecutado por el equipo».
* **Sin datos personales ni claves.** El cuaderno solo lee la base pública de S14 (en modo solo lectura) y
  el banco de preguntas. No hay credenciales en el repositorio.

---

## Revisión con la rúbrica

**Revisado por:** revisión cruzada del EQUIPO AZUL (cada integrante revisó la parte del entregable que no
escribió) · **Fecha:** 28/11/2026

Comprobaciones hechas antes de puntuar: (1) `03_modelos.ipynb` se ejecutó de arriba abajo **cuatro veces** en
un entorno limpio (383,5 s, 369,7 s, 371,6 s y 341,3 s) y **las cifras salieron idénticas** (mismo candidato, 0,667 ± 0,177,
7/16 en test); (2) el registro tiene 25 filas, el baseline en la fila 1, ninguna columna obligatoria vacía
y una fila de cada persona; (3) la lista de fugas está contestada y **verificada con código** (7 de 7
comprobaciones), y el test no aparece antes de elegir; (4) la justificación se leyó como si fuéramos el
cliente.

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---|---|
| **Corrección técnica** | **3** | Baseline + 4 recuperadores clásicos + 2 redes neuronales + LLM/RAG, todos con la misma partición, media ± desviación de 15 evaluaciones, hiperparámetros ajustados solo con validación, lista de fugas contestada y verificada, modelo guardado y recargado (1,0 MB) y test evaluado una sola vez. No se pone 4 porque el análisis de errores existe pero deja a la vista que la validación no anticipó el test (0,667 → 0,438). |
| **Reproducibilidad** | **3** | Semilla 42, versiones anotadas en `metadatos.json`, `datos_hash` y semilla en las 25 filas, y el cuaderno se ejecuta de arriba abajo dando las mismas cifras en cuatro ejecuciones. Falta para el 4 el requisito de los 3 *commits* publicados de personas distintas: el repositorio del equipo todavía no está publicado (ver `sprint-14/backlog_y_sprints.md` §9 de S14). |
| **Análisis y comunicación al cliente** | **3** | La tabla da media ± desviación de 25 pruebas, el candidato está nombrado, se dice en lenguaje llano si la diferencia con el siguiente **puede ser ruido** (sí, +0,013 frente a desviación 0,18) y se explica el resultado en test sin jerga, incluido lo que no se cumple. |
| **IA responsable** | **3** | Dice qué se pidió a la IA, qué se revisó y qué se cambió (tres correcciones y un rasgo descartado), cuenta un **fallo concreto** (la caché que anulaba la permutación) y un **límite** de la explicación (importancia ≠ causa); las 25 filas del registro llevan la marca de uso de IA y no hay datos personales ni claves. |

**Lo primero que mejoraríamos:** que **cada subtipo de pregunta esté representado en desarrollo** (hoy las
cuatro preguntas de «darme el código» están todas en test) y añadir un lector que sepa **contar y listar**,
que es lo que separa 7/16 de los 12/16 posibles sin tocar el recuperador.
