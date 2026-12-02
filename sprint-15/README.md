# Asistente de FP · EQUIPO AZUL · Nauzet y Juanjo

**Brief:** 3 · Asistente FP (Orientación sobre ciclos) · **Curso:** IFCD107 · Especialista en IA
**Sprints:** S14 (26–30/11/2026) cerrado · **S15 (1–3/12/2026) cerrado: candidato congelado** · S16 (4–10/12/2026) siguiente
**Congelación:** 10/12/2026 a las 14:30 · **Defensa:** 14/12/2026
**Estado del documento:** actualizado al cierre del Sprint 15 · los resultados de S14 se conservan como histórico y **no se reescriben**.

> Este fichero va en la **raíz del repositorio**. Un compañero de otro equipo debe poder ejecutar el
> proyecto solo con este README. Los apartados marcados `[S16]` se completan en su sprint; lo que ya está
> hecho se indica con su evidencia, y lo que **no** se hizo se dice tal cual.

---

## 1. El problema en 3 líneas

* **Pregunta de negocio:** «¿Podemos responder con documentación oficial y citando siempre la fuente a las preguntas que una persona hace sobre ciclos formativos y cursos de especialización —qué título es, qué requisitos de acceso tiene, cuánto dura, de qué familia es y qué estudia después— sin inventar ningún dato y respondiendo “no consta” cuando el dato no está en las fuentes?»
* **Decisión que apoya y para quién:** que una persona interesada en estudiar FP, un orientador o una familia **pueda informarse y verificar por sí misma** si un ciclo existe, qué requisitos pide y qué salidas tiene, con el enlace oficial para comprobarlo. Hoy exige abrir tres fuentes con formatos distintos y sin relación entre ellas. **El asistente informa; no decide por la persona**: no recomienda un ciclo ni ordena opciones.
* **Métricas de éxito:**
  * **Negocio:** pasar de **3 fuentes manuales a 1** consulta con citas y **reducir el tiempo un 30 %**. Tres cifras distintas: **el equipo dedicó 3 horas** a buscar, recopilar y comprobar los datos en las tres fuentes; **el sistema tarda 0,0047 s de media** en recorrer esas mismas tres fuentes (8 consultas típicas, `02_baseline.ipynb` §9); **objetivo de ejecución = media × 0,70 = 0,0033 s**. El detalle está en `sprint-14/ficha_proyecto.md` §5.1. *Tras S15 esta métrica sigue **sin veredicto**: la cifra de S14 cronometraba solo la recuperación léxica y la de S15 mide la decisión completa del sistema, así que **no son comparables** (ver §2.4).*
  * **Técnica (aciertos):** aciertos sobre el banco fijo de 40 preguntas, umbral **≥ 80 % (32/40)**. Baseline: **4/16 = 25,0 %** en test. Candidato S15: **7/16 = 43,8 %** en test. **El umbral no se alcanza.**
  * **Técnica (alucinaciones y sin fuente):** porcentaje de respuestas sin fuente verificable o con datos inventados, umbral **≤ 10 % (máximo 4 de 40)**. Baseline: **2/16 = 12,5 %** en test. Candidato S15: **0/16 = 0,0 %**. **El umbral se cumple por primera vez.**

**Estado tras el Sprint 15.** El proyecto ya no tiene «un baseline y una idea»: tiene **un candidato elegido con
validación, guardado, explicado y evaluado una sola vez en test**, con sus límites escritos. Lo que falta para
poder entregarlo (demostrador, model card, memoria, análisis por subgrupos y mitigaciones) es el Sprint 16.

---

## 2. Resultados en una tabla

### 2.1 Resumen histórico y resumen actual

Las cifras de la **fila del baseline** son las publicadas en el Sprint 14 y **no se han tocado**. Las tres filas
que en la versión del Sprint 14 estaban pendientes se completan aquí con los resultados reales del
Sprint 15; el detalle de las 25 pruebas está en §2.2.

| Modelo / Configuración | Aciertos (desarrollo) | Aciertos (test) | Alucinaciones (test) | Notas |
| :--- | :---: | :---: | :---: | :--- |
| **Baseline léxico** (determinista, sin modelo) — S14 | 10/24 = **41,7 %** | 4/16 = **25,0 %** | 2/16 = **12,5 %** | Punto de partida a batir. **No alcanza** el 80 % de aciertos ni el 10 % de alucinaciones. Cifras de S14, sin modificar |
| **Configuración 1 · TF-IDF + coseno** — S15 | 0,433 ± 0,119 (media CV, n-gramas 1-1) | no evaluada en test | no evaluadas | Recupera muy bien (Recall@1 = **1,000**) pero **no sabe abstenerse**: cae al 43 % de acierto. Familia completa: 0,393–0,463 |
| **Configuración 2 · Embeddings + búsqueda vectorial** — S15 | **no realizada** | no evaluada | no evaluadas | No había `sentence-transformers` ni modelos de embedding en el entorno y **no se instalaron dependencias nuevas**. Se cubrió la representación latente con **LSA/SVD** (0,323–0,450). Queda pendiente para S16 |
| **Candidato final · RAG con citas a fuente oficial** — S15 | **0,667 ± 0,177** (media CV 5×3) | **7/16 = 43,8 %** | **0/16 = 0,0 %** | `TFIDF_1_1+alcance_LR_C1.0`. Detalle en §2.3 y §2.4 |

> **Cómo se leen las columnas.** «Aciertos (desarrollo)» del baseline es una medida única con el umbral de
> abstención que S14 fijó en desarrollo (0,60). Las cifras de S15 en esa columna son **medias de validación
> cruzada 5×3** (15 evaluaciones), que es una medida distinta y más exigente: no se mezclan. El test solo se
> evaluó con el candidato.

### 2.2 Sprint 15 · las 25 configuraciones evaluadas

Todas medidas con la **misma partición** (24 desarrollo / 16 test, la del Sprint 14), **semilla 42**,
**validación cruzada `RepeatedStratifiedKFold(5×3)` = 15 evaluaciones** y el **umbral de abstención elegido solo
dentro del pliegue de entrenamiento**. `acierto` es la métrica congelada en S14. Fuente: `sprint-15/registro.csv`.

| # | Configuración | Bloque | Acierto (media ± desv.) | Recall@1 | Tiempo | Lectura |
|---|---|---|---|---|---|---|
| 1 | `Baseline_S14_cobertura` | A · clásico | 0,373 ± 0,207 | 0,367 | 0,3 s | Referencia a batir. Encuentra mal |
| 2 | `TFIDF_palabra_1_1` | A · clásico | 0,433 ± 0,119 | **1,000** | 0,4 s | Recupera perfecto, no se abstiene |
| 3 | `TFIDF_palabra_1_2` | A · clásico | 0,393 ± 0,112 | 0,900 | 0,5 s | Los bigramas diluyen |
| 4 | `TFIDF_palabra_1_3` | A · clásico | 0,393 ± 0,112 | 0,900 | 0,6 s | Sin mejora |
| 5 | `TFIDF_palabra_sin_sublinear` | A · clásico | **0,463 ± 0,147** | 0,800 | 0,5 s | Mejor TF-IDF puro, pero R@1 baja |
| 6 | `TFIDF_caracter_3_5` | A · clásico | 0,450 ± 0,176 | 0,911 | 0,6 s | Robusto a erratas; no arregla la abstención |
| 7 | `BM25_k1_1.5_b_0.75` | A · clásico | 0,297 ± 0,200 | 0,700 | 0,8 s | Peor que TF-IDF en títulos cortos |
| 8 | `BM25_k1_0.9_b_0.4` | A · clásico | 0,310 ± 0,200 | 0,700 | 0,8 s | — |
| 9 | `BM25_k1_2.0_b_1.0` | A · clásico | 0,340 ± 0,189 | 0,800 | 0,8 s | El mejor BM25 y aun así por debajo |
| 10 | `LSA_SVD_50` | A · clásico | 0,390 ± 0,127 | 0,711 | 0,6 s | La reducción latente no aporta |
| 11 | `LSA_SVD_100` | A · clásico | 0,323 ± 0,170 | 0,633 | 1,0 s | — |
| 12 | `LSA_SVD_200` | A · clásico | 0,450 ± 0,160 | 0,900 | 1,6 s | Con 200 se acerca al TF-IDF original |
| 13 | **`TFIDF_1_1+alcance_LR_C1.0`** | B · abstención | **0,667 ± 0,177** | **1,000** | **1,2 s** | **CANDIDATO** |
| 14 | `TFIDF_1_1+alcance_LR_C0.1` | B · abstención | 0,667 ± 0,177 | 1,000 | 0,6 s | Idéntico: la regularización no cambia nada |
| 15 | `TFIDF_1_1+alcance_LR_C10.0` | B · abstención | 0,667 ± 0,177 | 1,000 | 0,7 s | Idéntico |
| 16 | `TFIDF_1_1+alcance_bosque` | B · abstención | 0,487 ± 0,136 | 1,000 | 31,8 s | 25× más lento para 0,18 menos |
| 17 | `TFIDF_1_1+alcance_MLP` | B · abstención | **0,680 ± 0,179** | 1,000 | 8,1 s | **Mejor media**, pero dentro del ruido del candidato y 6× más lenta |
| 18 | `TFIDF_1_2+alcance_LR_C1.0` | B · abstención | 0,627 ± 0,147 | 0,900 | 0,7 s | Confirma que 1-1 es mejor base |
| 19 | `TFIDF_caracter+alcance_LR_C1.0` | B · abstención | 0,627 ± 0,207 | 0,911 | 0,6 s | Empatado, con más desviación |
| 20 | `TFIDF_1_1+alcance_LR_sin_lexicon` | B · ablación | 0,487 ± 0,115 | 1,000 | 1,2 s | **Sin el vocabulario de alcance se pierden 0,18** |
| 21 | `Reordenador_pares_LogReg` | C · supervisado | 0,393 ± 0,153 | 0,900 | 2,4 s | 14 rasgos por par; no aporta |
| 22 | `Reordenador_pares_bosque` | C · supervisado | 0,353 ± 0,154 | 0,856 | 48,6 s | El más caro de todos |
| 23 | `Reordenador_pares_MLP` | C · supervisado | 0,393 ± 0,218 | 0,800 | 14,3 s | El más inestable |
| 24 | `LLM_RAG_llama3.2` | D · LLM/RAG | 0,583 *(sin desviación: una sola partición)* | — | 199,9 s | 8,3 s por consulta; no reproducible bit a bit. **2 alucinaciones** |
| 25 | *`Fuga_Espia_respuestas_del_banco`* | E · fuga | *0,747 ± 0,140* | — | 0,3 s | **ALARMA**: mira la respuesta del banco. **Excluida** de la comparación |

**Reglas de lectura de esta tabla** (están escritas en el cuaderno, no son un adorno):

* La fila **25** es una **fuga provocada a propósito** para comprobar que la métrica detecta un resultado
  imposible. Lleva «Fuga» en el nombre y el código la excluye de la comparación.
* La fila **24** se midió con **una sola partición de validación** (sin desviación), como permite el documento
  del reto para modelos generativos; **no es comparable** con una media ± desviación. Necesita un Ollama local
  con `llama3.2`; si no está, el cuaderno **no registra esa fila** en lugar de inventarla.
* **Regla del solape (ruido):** si la diferencia de medias es menor que la mayor de las desviaciones, no se
  puede afirmar que un modelo sea mejor. Con el mejor (0,680) quedaron **seis configuraciones dentro del ruido**.
* **Ajustes de hiperparámetros**, todos solo con validación: 4 configuraciones de TF-IDF (n-gramas y
  `sublinear_tf`), 3 de BM25 (`k1`, `b`), 3 de LSA/SVD (componentes), 3 valores de `C`, 3 familias de
  clasificador y 3 de reordenador. No se probaron más combinaciones a propósito: con 24 preguntas de
  desarrollo, buscar entre 200 configuraciones sería ajustar el ruido.

### 2.3 El candidato elegido: `TFIDF_1_1+alcance_LR_C1.0`

| Pieza | Qué es |
|---|---|
| **Recuperador** | **TF-IDF de palabras** con n-gramas **1-1**, `sublinear_tf`, similitud del **coseno**, ajustado solo con el corpus documental: **223 títulos × 9 campos** (denominación, rótulo oficial, nivel/grado, duración, familia, módulos, perfiles, continuación de estudios y acceso) |
| **Abstención** | **Clasificador de alcance**: regresión logística con **`C = 1.0`** y `class_weight = balanced` sobre **12 rasgos de la pregunta** (nº de tokens, dígitos, similitud máxima, BM25 máximo y su concentración, cobertura máxima, cobertura y solape con el título, señales de fuera de alcance y de recuento, petición explícita). Si `P(respondible) < umbral`, el asistente contesta **«No consta»** |
| **Umbral de abstención** | **0,5221**, elegido con las 24 preguntas de desarrollo y validación interna de 3 pliegues (en la validación cruzada, cada pliegue elige el suyo: mediana **0,242**) |
| **Lector** | `recuperar y leer`: dado el título, lee de la base SQLite el campo que pide la pregunta (duración, nivel, rótulo, familia, nº de módulos) y devuelve la URL oficial de la ficha |
| **Hiperparámetros (registro, fila 13)** | `{"C": 1.0, "clasificador_alcance": "LogisticRegression", "n_rasgos": 12, "recuperador": "TF-IDF palabra 1-1 + coseno"}` |

**Por qué este y no el de mejor número.** El mejor acierto medio fue la red neuronal `MLPClassifier`
(**0,680 ± 0,179**), pero la diferencia con el candidato (**+0,013**) es **menor que la desviación de cualquiera
de los dos** (0,18): es ruido. Cuesta 8,1 s frente a 1,2 s y tiene cientos de parámetros opacos. Entre las
configuraciones empatadas dentro del ruido se eligió **la más simple y explicable** (12 coeficientes legibles),
tal como pide el reto. **El test no se usó para elegir**: se evaluó después, una sola vez.

**Qué mueve la aguja no es el recuperador, es la abstención.** Entre las familias de recuperación el Recall@1 va
de **0,367 a 1,000** y el acierto solo sube de 0,373 a 0,463; al añadir el clasificador de alcance salta a
**0,667**. El cuello de botella del asistente no es *encontrar* el título (son denominaciones cortas y
distintivas) sino **saber cuándo la pregunta se sale del catálogo**, porque las preguntas fuera de alcance
**contienen el nombre del título** y puntúan alto con cualquier umbral de similitud.

### 2.4 Resultados del candidato en validación y en test

| | Aciertos | Alucinaciones | Detalle |
|---|---|---|---|
| **Validación** (CV 5×3 = 15 evaluaciones, 24 preguntas) | **0,667 ± 0,177** | — | Recall@1 **1,000** · MRR@5 **1,000** · 1,2 s toda la validación |
| **Test** (16 preguntas, evaluado **una sola vez**) | **7/16 = 43,8 %** | **0/16 = 0,0 %** | 0,42 s para las 16 consultas (**0,026 s por consulta** de la decisión completa) |
| Baseline S14 (test publicado en S14, no remedido) | 4/16 = 25,0 % | 2/16 = 12,5 % | Cifra histórica |
| **Umbral del cliente** | ≥ 80 % | ≤ 10 % | **Aciertos: no se cumple. Alucinaciones: se cumple** (0 % frente al 10 %) |

**Desglose por tipo de pregunta en test:** `directa` 2/8 · `engañosa` 2/2 · `sin_respuesta` 3/3 ·
`varias_fuentes` 0/3.

**Análisis de errores (los 9 fallos, y no es sobreajuste).** El test salió **0,229 por debajo** de la validación.
Los fallos se explican uno a uno:

| Tipo de fallo | Preguntas | Por qué |
|---|---|---|
| Preguntas de **recuento** (`agregado`) | P12, P24, P26, P27 | El lector `recuperar y leer` **no cuenta ni lista**. Limitación anunciada desde S14; el techo de la métrica es 30/40 |
| Preguntas que piden el **código oficial** | P01, P02, P03, P04 | Es un **subtipo que en desarrollo no existe**: las tres preguntas de tipo `titulo` de desarrollo piden requisitos, acceso y norma. En P02 y P04 el clasificador se abstuvo (prudente, pero contestable); en P01 y P03 recuperó un título parecido |
| Dato con el título equivocado | P08 | Confundió «Producción agroecológica» con otro título de la misma familia |

La partición está equilibrada por **tipo** (`directa`, `varias_fuentes`, `sin_respuesta`, `engañosa`) pero no por
**subtipo**. Con 24 preguntas de desarrollo eso es lo que hay, y es **la primera mejora que necesita el banco en
S16**: cada subtipo tiene que estar representado en desarrollo, no solo en test.

**Sobre el tiempo (importante para §1).** La cifra de 0,0047 s de S14 cronometraba **solo la recuperación
léxica** de 8 consultas; los 0,026 s de S15 cronometran la **decisión completa** (TF-IDF + clasificador +
lector) sobre 16 preguntas. **No son comparables**, así que el objetivo de negocio de 0,0033 s queda **sin
veredicto** hasta hacer una medición homogénea en S16.

### 2.5 Artefacto y explicación del modelo

* **`sprint-15/modelo_candidato.joblib`** (1 040 KB) guarda **datos + componentes de scikit-learn, sin clases
  propias**, para que `joblib.load` funcione en cualquier Python: vocabulario y matriz TF-IDF del recuperador
  (1-1), vocabulario y matriz de los rasgos (1-2), el clasificador ajustado, el corpus de tokens e IDF para
  BM25, los 223 títulos con sus campos, el umbral, `k1`/`b` y el vocabulario de fuera de alcance.
  La **receta de inferencia** es `predecir_asistente(artefacto, pregunta)` del cuaderno, y el propio cuaderno
  comprueba que el artefacto recargado de disco **reproduce las mismas 16 decisiones** en test.
* **`sprint-15/explicacion_modelo.png`** (2009×828). Dos paneles, los dos de permutación y los dos calculados
  **sobre desarrollo, nunca sobre test**:
  * **(A) qué pesa al decidir abstenerse**: los dos rasgos que más pesan son `cobertura_denominacion` y
    `tiene_cues_fuera` (0,040 de caída de AUC cada uno); `max_cos_tfidf` **no aporta** (0,000). Eso explica por
    qué un umbral sobre la similitud no podía funcionar.
  * **(B) qué parte del documento sostiene la búsqueda** (permutación de campos del índice): al desordenar
    `denominacion` el Recall@1 cae 0,182, al desordenar `modulos` cae **0,273** (los módulos desambiguan títulos
    parecidos) y `nivel_grado`, `familia`, `duracion`, `continuacion` y `acceso` no cambian nada.
  * **Límite de la explicación:** dice **qué usa** el modelo, no **qué provoca** el acierto.

---

## 3. Estructura del repositorio

```text
.                              # raíz del repositorio del equipo
├── README.md                  # este archivo (puerta de entrada y guía reproducible)
├── requirements.txt           # dependencias del Sprint 14 (ver nota al final de §3)
├── .gitignore                 # excluye .venv, cachés, credenciales y copias de seguridad
├── sprint-14/                 # definición, datos, EDA y baseline (26–30/11)
│   ├── ficha_proyecto.md      # ficha corregida tras el dictamen GO del 26/11
│   ├── plan_datos_licencias.md
│   ├── banco_preguntas.csv    # 40 preguntas: 20 directas / 8 varias fuentes / 8 sin respuesta / 4 engañosas
│   ├── 01_eda.ipynb
│   ├── 02_baseline.ipynb
│   ├── backlog_y_sprints.md
│   ├── riesgos_eticos.md
│   ├── autoevaluacion_nauzet.md
│   ├── autoevaluacion_juanjo.md
│   ├── descargar_datos.py     # descarga reanudable de las fuentes oficiales
│   ├── scripts/               # pipeline: catálogo → TodoFP → BOE → BD → control
│   ├── informes/              # informe de calidad e inventario de campos
│   └── datos/                 # original/ · procesados/ · db/asistente_fp.sqlite
└── sprint-15/                 # modelos, comparación y evaluación única (1–3/12)
    ├── registro.csv                  # 25 pruebas reales, 12 columnas de la plantilla oficial
    ├── 03_modelos.ipynb              # 33 celdas (23 de código): los cinco pasos del reto
    ├── justificacion_candidato.md    # 1 página + tabla de 25 pruebas + revisión con la rúbrica
    ├── modelo_candidato.joblib       # artefacto del candidato (1 040 KB), sin clases propias
    ├── metadatos.json                # modelo, configuración, versiones, semilla, fecha, métricas, límites
    ├── explicacion_modelo.png        # importancia por permutación (2 paneles)
    ├── autoevaluacion_nauzet.md      # autoevaluación + coevaluación
    └── autoevaluacion_juanjo.md      # autoevaluación + coevaluación
```

* `autoevaluacion_nauzet.md` y `autoevaluacion_juanjo.md` contienen, cada uno, la **autoevaluación y la
  coevaluación** de esa persona (también las de `sprint-14/`).
* **Dónde están realmente los ficheros.** En el espacio de trabajo de la entrega, la carpeta `sprint-15/` del
  repositorio corresponde a `Proyecto_S15/` y contiene **exactamente los ocho ficheros** de arriba; este
  `README.md` vive en la raíz. El paquete entregable `Proyecto_S15_Rev_Definitivo.zip` incluye esos **nueve**
  ficheros.
* **Nota sobre `requirements.txt`** (pendiente, no hecho): el fichero del Sprint 14 **todavía no incluye**
  `scikit-learn` ni `joblib`, que el cuaderno de S15 necesita, ni `requests` para la prueba opcional del LLM.
  Hasta que se añadan (**tarea de S16**), la reproducción de `03_modelos.ipynb` exige instalarlos a mano con las
  versiones de §4.

---

## 4. Cómo reproducirlo

**Requisitos:** Python `3.12` · probado en Windows 11 · GPU: no necesaria.

### Paso 1 · Preparar el entorno

```bash
git clone <URL-DEL-REPOSITORIO-DEL-EQUIPO>
cd <CARPETA-DEL-REPOSITORIO>
python -m venv .venv
.venv\Scripts\activate                # En Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pip install "scikit-learn==1.9.1" "joblib==1.6.0" "requests==2.34.2"   # S15 (§3)
```

### Paso 2 · Opción rápida: usar la base ya construida

La base está en `sprint-14/datos/db/asistente_fp.sqlite`. Los cuadernos la abren solos buscándola
en las rutas habituales del repositorio, así que puedes saltar al **paso 4**.

**Dos soluciones que el equipo tuvo que añadir**, porque el repositorio tiene más de 100 archivos de
fuentes y no se podía abrir desde Google Colab al ser privado:

- **Carpeta de descargas.** Hay una copia de la base en `sprint-14/descargas/asistente_fp.sqlite`, para
  poder recuperarla sin reconstruir todo el pipeline. Es idéntica a la de `datos/db/`.
- **Carga manual en Colab.** Si el cuaderno no encuentra la base, en Colab la pide con `files.upload()`.
  En local no hace falta: la abre directamente del repositorio.

### Paso 3 · Opción completa: reconstruir la base desde las fuentes oficiales

```bash
# 1) Descargar las fuentes oficiales (reanudable; ~10 min la primera vez)
python sprint-14/descargar_datos.py

# 2) Construir la base de datos SQLite
python sprint-14/scripts/01_extraer_catalogo.py
python sprint-14/scripts/02_extraer_todofp.py
python sprint-14/scripts/03_extraer_boe.py
python sprint-14/scripts/04_construir_db.py

# 3) Verificar integridad (debe terminar con «RESULTADO: TODAS LAS COMPROBACIONES SUPERADAS»)
python sprint-14/scripts/05_validar_db.py
python sprint-14/scripts/08_control_calidad.py
```

> `08_control_calidad.py` emite un **aviso** sobre la copia de seguridad previa a la corrección del
> registro 12341601: esa copia no está en el repositorio. El aviso **no impide** dar por superadas las
> comprobaciones; la evidencia de esa corrección es la comprobación 8 del propio script.

### Paso 4 · Ejecutar los cuadernos del Sprint 14

En orden, desde la carpeta `sprint-14/`:

1. `01_eda.ipynb`
2. `02_baseline.ipynb` — carga `banco_preguntas.csv`, fija los umbrales, evalúa el baseline y mide tiempos.

* **Tiempo total estimado:** ~15 minutos (10 min de descarga + 5 min de procesamiento y ejecución).
* **Semilla fija:** `SEMILLA = 42`.
* Los dos cuadernos se ejecutan **de arriba abajo sin errores** en local (Jupyter o VS Code) y también en Google Colab.
* La sección 9 de `02_baseline.ipynb` (medición de tiempos) necesita las fuentes descargadas en `datos/original/`.

### Paso 5 · Ejecutar el cuaderno de modelos del Sprint 15

```bash
# desde sprint-15/ o desde la raíz del repositorio (el cuaderno busca los datos y la base)
jupyter nbconvert --to notebook --execute 03_modelos.ipynb    # o Jupyter → Restart & Run All
```

* **Se ejecuta de arriba abajo, sin errores y sin tocar nada a mano.** Duración medida: **341,3 s** (la prueba
  del LLM/RAG local es la parte más lenta; sin ella, ~2 min).
* **Semilla fija:** `SEMILLA = 42`, la misma que S14. **Versiones** con las que se ejecutó (también en
  `metadatos.json`): Python `3.12.4` · numpy `2.0.0` · pandas `2.2.2` · scikit-learn `1.9.1` ·
  matplotlib `3.9.0` · joblib `1.6.0`.
* **De dónde lee.** El cuaderno no lleva rutas personales: busca `banco_preguntas.csv` y
  `asistente_fp.sqlite` desde el directorio actual y sus carpetas padre, en las rutas habituales del
  repositorio (`sprint-14/…`, `datos/db/…`, `descargas/…`). Si no los encuentra, se para con un mensaje que
  lista las rutas probadas.
* **Qué deja escrito:** borra y rehace `registro.csv` (25 filas), y genera `modelo_candidato.joblib`,
  `metadatos.json` y `explicacion_modelo.png`. Al final imprime **18 comprobaciones internas** y
  **7 comprobaciones de fuga**, y falla si alguna no se cumple.
* **Prueba del LLM/RAG (opcional).** La fila del LLM necesita un **Ollama local** con `llama3.2`
  (`temperature 0`, `seed 42`). Si no hay servidor, el cuaderno **avisa y no registra esa fila**: no se
  inventan resultados. Para reproducirla: `ollama pull llama3.2` y el servidor en `127.0.0.1:11434`.
* **El test se evalúa una sola vez** en el paso 5 del cuaderno, con el candidato ya elegido; un contador
  (`TEST_CONSUMIDO`) impide repetirlo en la misma sesión.

### Paso 6 · Cómo se evalúa (procedimiento congelado)

| Pieza | Decisión |
|---|---|
| **Banco** | 40 preguntas (`sprint-14/banco_preguntas.csv`): 20 directas · 8 de varias fuentes · 8 sin respuesta · 4 engañosas |
| **Partición** | **24 desarrollo / 16 test**, estratificada por tipo y **idéntica a la del Sprint 14**: se rehace con `random.seed(42)` y el mismo orden de tipos, y el cuaderno verifica que el test sale igual |
| **Métrica principal** | `acierto`, **regla congelada en S14** (no se modifica en S15): `abstencion` y `correccion` aciertan si el sistema **no** devuelve título; `agregado` cuenta como fallo; `titulo` exige el código esperado; `dato` exige además leer el campo correcto de la base |
| **Alucinación** | Contestar con un título cuando lo correcto era «No consta» |
| **Métricas de recuperación** | **Recall@1** y **MRR@5** sobre las preguntas que tienen un título como respuesta: miden la búsqueda sin depender del umbral |
| **Validación** | `RepeatedStratifiedKFold(5 pliegues × 3 repeticiones)` = **15 evaluaciones**; estratos «la pregunta se responde con un título (sí/no)» |
| **Umbral de abstención** | Se elige **solo dentro del pliegue de entrenamiento** (validación interna de 3 pliegues) con la regla de S14: maximizar aciertos; a igualdad, minimizar alucinaciones. Si se eligiera con el pliegue de validación habría **fuga** |
| **Selección del candidato** | Con validación, **nunca con el test**: regla del solape (diferencia < desviación ⇒ ruido) y, entre los empatados, el más simple |
| **Huella de los datos** | `datos_hash = 99e8b7c6` en las 25 filas del registro: cambia si cambia el banco, el corpus o la partición |

### Paso 7 · Usar el modelo candidato sin reentrenar

```python
import joblib
art = joblib.load("sprint-15/modelo_candidato.joblib")
# la receta está en 03_modelos.ipynb, celda de «Paso 5 · artefactos»
codigo, evidencia = predecir_asistente(art, "¿Cuántas horas dura el ciclo «Estética y belleza»?")
# -> ('12140501', 0.9...)
```

`metadatos.json` incluye el modelo, la configuración, los hiperparámetros, las versiones, la semilla, la fecha
real de ejecución, las métricas de validación y test, la partición, las limitaciones y la forma de recargarlo.

---

## 5. Cómo lanzar el demostrador

`[S16 — pendiente. El candidato ya está congelado, pero el demostrador no existe todavía]`

* **Plan A:** interfaz ligera en Streamlit conectada a `asistente_fp.sqlite` y al candidato de S15, con **citas
  explícitas a TodoFP/BOE**, **validación de entradas** y **aviso de incertidumbre** (si la evidencia del
  clasificador de alcance es baja, la interfaz debe decir «No consta», no adivinar). El comando exacto se
  documentará aquí en S16 (4–10/12).
* **Plan B (respaldo para la defensa):** vídeo de 90 s con consultas reales (directas, de varias fuentes, sin
  respuesta y trampa).
* **Lo que el demostrador tiene que dejar claro** (porque son límites medidos, no opiniones): el candidato
  **acierta el 43,8 %** de las 16 preguntas de test, **no responde recuentos ni listados**, y su alcance es el
  **catálogo estatal**. No está listo para producción y la demo no debe sugerir lo contrario.

---

## 6. Datos y licencias

| Conjunto | Fuente | Categoría de licencia | Qué dice la fuente | ¿Incluido en el repo? |
| :--- | :--- | :--- | :--- | :--- |
| Catálogo de ofertas formativas Grado D y E (ed. 2026) | API Catálogo Nacional de Ofertas (MEFPD) | **Sin licencia indicada** (sin CC) | Reutilización comercial y no comercial con condiciones: citar la fuente y no desnaturalizar la información | Sí (`datos/original/catalogo_oficial/`) |
| Fichas oficiales de cada título | TodoFP (MEFPD) | **Sin licencia indicada** (sin CC) | Se autoriza reproducir los **textos** manteniéndolos íntegros y citando al Ministerio | Sí (`datos/original/todofp_html/`, 238 páginas) |
| Reales decretos de establecimiento | BOE | **Sin licencia indicada** (sin CC) | Condiciones de reutilización de la sede electrónica del BOE (licencia tipo, Resolución de 27/06/2024) | Sí (`datos/original/boe_html/`, 361 páginas) |

Tres licencias distintas que **no** se confunden:

* **Datos** — **sin licencia Creative Commons indicada** en ninguna de las tres fuentes. Se rigen por sus
  propias condiciones de reutilización, que **sí autorizan** el uso académico citando la fuente. No son
  de dominio público ni CC BY: que una información sea pública no la convierte en dominio público. La
  única referencia a Creative Commons en estas fuentes es la **CC BY-NC-ND 4.0** del BOE, que se aplica
  **solo** a su Biblioteca Jurídica Digital y que este proyecto **no** usa.
  Evidencia con URL y texto literal: `sprint-14/plan_datos_licencias.md` §2.
* **Código** — **MIT License**, para el código original del EQUIPO AZUL. Ver §10.
* **Documentación** — **MIT License** para los documentos redactados por el equipo, con la salvedad de
  que los textos oficiales citados conservan las condiciones de su fuente, no la MIT.

* **Datos personales:** **no existen** datos personales ni sensibles en ninguna tabla ni archivo del repositorio.
* **Imágenes:** el proyecto **no redistribuye** imágenes ni logotipos de los portales oficiales; solo texto y enlaces.
* **Sprint 15:** no incorpora **ninguna fuente de datos nueva**. Trabaja sobre el mismo banco de 40 preguntas y
  la misma base de 223 títulos, y la toca en **solo lectura** (`mode=ro`).

---

## 7. IA responsable (resumen)

* **Clasificación de riesgo (AI Act):** **Riesgo limitado** (obligaciones de transparencia: sistema conversacional que informa a personas). Sin datos personales.
* **Principales riesgos y medidas de mitigación** (detalle en `sprint-14/riesgos_eticos.md`):
  * **R-01 (Invención de títulos o normas):** el asistente responde únicamente a partir de registros de la base y adjunta el enlace oficial TodoFP/BOE; si no hay respaldo, responde *«no consta»*. **Medido**: **12,5 %** de alucinaciones en test con el baseline de S14 y **0,0 %** con el candidato de S15. Desde S15 la decisión de abstenerse ya no es un umbral ciego sobre la similitud, sino un **clasificador de alcance** entrenado con 12 rasgos de la pregunta.
  * **R-02 (Requisitos de acceso incompletos):** se muestra el texto literal del requisito y se enlaza a la ficha y al real decreto.
  * **R-03 (Uso indebido como recomendador vinculante):** el sistema informa sobre opciones y requisitos **sin decidir ni baremar** qué debe estudiar cada persona.
  * **R-04 (Preguntas engañosas o premisas falsas):** el banco incluye 4 preguntas trampa; el candidato de S15 **acertó 2/2** de las que caen en test (se abstiene), pero eso no es lo mismo que corregir la premisa, que sigue pendiente.
  * **R-05 (Confusión entre catálogo estatal y oferta autonómica):** declaración explícita del alcance estatal en cada respuesta.
* **Riesgos nuevos o reajustados en S15** (van al registro de riesgos en S16):
  * **R-06 (Acierto insuficiente para producción):** el candidato acierta **43,8 %** en test, lejos del 80 % exigido. Mitigación: que el demostrador **diga «no consta» antes que adivinar** y que el material no presente el sistema como resuelto.
  * **R-07 (Recuentos y listados fuera de alcance):** 10 de las 40 preguntas piden «cuántos» o «qué ciclos» y el lector no los produce. Mitigación pendiente: lector generativo o planificador de consultas SQL en S16.
  * **R-08 (Dependencia de un vocabulario escrito a mano):** el clasificador de alcance usa un léxico de «fuera de alcance» tomado del alcance declarado del proyecto. La ablación mide su aporte (**0,18 de acierto**); si el catálogo cambia, hay que revisarlo.
  * **R-09 (Explicabilidad limitada):** la importancia por permutación dice qué usa el modelo, **no** qué provoca el acierto, y los campos del índice son redundantes entre sí.
* **Limitaciones y usos no permitidos:** cubre únicamente el **catálogo estatal** (Grados D y E); no incluye oferta por comunidad autónoma, plazas ni centros. No debe emplearse para resolver procesos de admisión. Las horas por módulo no se muestran (cobertura del 2,1 %).
* **Uso de IA en el desarrollo y verificación humana:**
  * **S14:** IA como apoyo para redactar scripts de extracción y revisar la estructura documental. **Comprobado manualmente:** descarga e inspección directa de las fuentes oficiales (catálogo MEFPD, fichas TodoFP y reales decretos del BOE); obtención de todas las métricas mediante consultas SQL verificables; detección y corrección de dos errores previos (incorporación de 9 cursos de especialización ausentes y corrección de un enlace erróneo de FP Básica que apuntaba a Grado Medio).
  * **S15:** IA como apoyo para escribir y depurar el código del cuaderno. **Comprobado manualmente:** que el baseline reproduce 10/24 en desarrollo, que la base no se modifica, y que ninguna fila del registro se escribió sin ejecutarla. **Correcciones a propuestas de la IA:** se añadieron negativos difíciles al reordenador (la red degeneraba con R@1 = 0,000), se sustituyó el umbral elegido con el pliegue de validación (era una fuga) por validación interna, y se descartó un rasgo que convertía la búsqueda en una comparación de cadenas. **Fallo detectado:** una caché de puntuaciones anulaba la permutación de campos y daba importancia 0,000 en los nueve campos. Está declarado en `sprint-15/justificacion_candidato.md` §7 y **marcado en las 25 filas del registro**.

---

## 8. Equipo, planificación y contribuciones

| Persona | Rol S14 (26–30/11) | Rol S15 (1–3/12) | Rol S16 (4–10/12) | Contribución principal |
| :--- | :--- | :--- | :--- | :--- |
| **Nauzet** | Scrum Master + Datos | Responsable Técnico | IA Responsable | Corpus oficial, EDA, calidad del dato, banco de preguntas |
| **Juanjo** | Responsable Técnico + IA Responsable | Datos | Scrum Master | Base de datos SQLite, trazabilidad, baseline, registro de riesgos |

* **Hoja de ruta:**
  * **S14 (26–30/11) — completado:** cerrar las correcciones del dictamen y dejar la evaluación preparada — datos, plan de licencias, **banco de 40 preguntas y métrica de alucinaciones con umbral**, EDA y baseline medido.
  * **S15 (1–3/12) — completado, con dos desviaciones declaradas:** **modelos y comparación** con el banco y la partición congelados. Hecho: **25 configuraciones** medidas (TF-IDF palabra y carácter, BM25, LSA/SVD, clasificador de alcance con tres familias, tres reordenadores de pares y un LLM/RAG local), **candidato elegido con validación**, **test evaluado una sola vez**, modelo guardado con metadatos y explicación por permutación. No hecho: **embeddings vectoriales** (no había modelos de embedding en el entorno y no se instalaron dependencias) y **medición homogénea de latencia**.
  * **S16 (4–10/12) — pendiente, sin empezar.** Según el sprint: evaluación en test con gráficos y análisis de errores por **subgrupos**, **mitigación de sesgos aplicada y medida**, cierre del **registro de riesgos** (RGPD y AI Act), **demostrador** con validación de entradas y aviso de incertidumbre, **model card**, **memoria técnica de 10–15 páginas**, README reproducible verificado por otra persona, vídeo de reserva, checklist de congelación y coevaluación confidencial. Entregables previstos en `sprint-16/`: `README.md`, `notebooks/04_evaluacion.ipynb`, `demostrador/logica.py`, `demostrador/app.py`, `demostrador/tests/test_logica.py`, `demostrador/requirements.txt`, `docs/riesgos_eticos.md`, `docs/model_card.md`, `docs/memoria_tecnica.pdf` y una hoja de autoevaluación por persona. **Congelación 10/12 a las 14:30.**
  * **S17 (11 y 14/12):** ensayo general y defensa.
* **Qué se hizo en S15, en números:** 25 pruebas registradas (**16 con `responsable = Nauzet` y 9 con
  `responsable = Juanjo`**). La columna `responsable` del registro indica **quién lanzó cada prueba** en el
  cuaderno compartido, no quién la diseñó: el diseño, la ejecución y la revisión son **trabajo conjunto del
  EQUIPO AZUL**.
* **Convención de commits:** `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`).
  **Estado de publicación:** el repositorio del equipo **todavía no está publicado**; `git` está instalado pero
  sin identidad configurada y no hay credenciales de GitHub en el equipo de trabajo. Ver `backlog_y_sprints.md` §9.
  **Esto deja sin cumplir dos requisitos del sprint:** los **3 commits de personas distintas** y la verificación
  en limpio clonando el repositorio (S16). Está anotado como limitación en la revisión con la rúbrica de §Rúbrica.

---

## 9. Evidencias de metodología

**Sprint 14**

* **Backlog, alcance en tres listas («entra seguro» / «solo si sobra tiempo» / «fuera del alcance»), tablero y retrospectiva:** `sprint-14/backlog_y_sprints.md` §2 bis y §2 ter.
* **Registro de riesgos éticos y legales:** `sprint-14/riesgos_eticos.md`
* **Banco de preguntas y métrica de alucinaciones:** `sprint-14/banco_preguntas.csv` y `sprint-14/ficha_proyecto.md` §5.4
* **Validación reproducible del dato:** `sprint-14/scripts/05_validar_db.py` y `sprint-14/scripts/08_control_calidad.py`
* **Informes generados desde la BD:** `sprint-14/informes/`
* **Problemas detectados y soluciones aplicadas:** `sprint-14/backlog_y_sprints.md` §8.1

**Sprint 15**

* **Registro de experimentos:** `sprint-15/registro.csv` — 25 filas, 12 columnas de la plantilla oficial, `datos_hash` y semilla en todas, baseline en la fila 1.
* **Cuaderno reproducible:** `sprint-15/03_modelos.ipynb` — 33 celdas, ejecutado entero, **18 comprobaciones internas y 7 de fuga** en verde, con el test usado una sola vez.
* **Justificación del candidato y revisión con la rúbrica:** `sprint-15/justificacion_candidato.md`
* **Artefacto y trazabilidad:** `sprint-15/modelo_candidato.joblib` y `sprint-15/metadatos.json` (modelo, configuración, versiones, semilla, fecha real de ejecución, métricas, variables y límites).
* **Explicación del modelo:** `sprint-15/explicacion_modelo.png` + lectura en §2.5.
* **Autoevaluación y coevaluación de cada persona:** `sprint-15/autoevaluacion_nauzet.md` y `sprint-15/autoevaluacion_juanjo.md`.
* **Auditoría independiente del entregable de S15** (revisión de solo lectura, **137 comprobaciones, 0 fallos**). Comprobado de forma independiente: que el baseline se reproduce con una reimplementación desde cero (**10/24** con 0 alucinaciones en desarrollo), que la partición se rehace idéntica con la semilla 42, que las cifras coinciden al decimal entre registro, metadatos, artefacto y salida del cuaderno, y que el artefacto se carga **sin las clases del cuaderno**. **Observaciones que se dejan escritas, no corregidas:**
  * En el cuaderno, además de la evaluación única, el test se recorre en **dos controles de identidad del artefacto** y su *texto* se lee en el control de casi duplicados entre particiones. **Ninguno produce métrica ni influye en la elección**; para S16 conviene mover esos controles a desarrollo.
  * No son verificables desde los ficheros entregados: las «cuatro ejecuciones con cifras idénticas» (solo se conserva una salida), el número de comprobaciones de la auditoría de desarrollo, ni los tiempos al milisegundo. Lo que **sí** consta: la salida guardada está completa, sin errores y es coherente en las cuatro fuentes.

---

## 10. Créditos y licencia del código

* **Datos:** MEFPD (Catálogo Nacional de Ofertas y TodoFP) y BOE, consultados el 26/11/2026.
  **Los datos no son del equipo y no se relicencian:** mantienen las condiciones de su fuente (§6).
* **Librerías principales:** `pandas 2.2.2`, `numpy 2.0.0`, `matplotlib 3.9.0`, `PyMuPDF 2.1` ·
  **desde S15:** `scikit-learn 1.9.1`, `joblib 1.6.0`, `requests 2.34.2`.

### Licencia del código del equipo

**MIT License** — propuesta para el código original del EQUIPO AZUL (scripts, cuadernos, banco de
preguntas y documentación propia).

```
MIT License

Copyright (c) 2026 EQUIPO AZUL · Nauzet y Juanjo

Se concede permiso, libre de cargo, a cualquier persona que obtenga una copia
de este software y de los archivos de documentación asociados (el "Software"),
para tratar el Software sin restricción, incluyendo sin limitación los derechos
de usar, copiar, modificar, fusionar, publicar, distribuir, sublicenciar y/o
vender copias del Software, y para permitir a las personas a las que se les
proporcione el Software que lo hagan, con sujeción a las siguientes condiciones:

El aviso de copyright anterior y este aviso de permiso se incluirán en todas
las copias o partes sustanciales del Software.

EL SOFTWARE SE PROPORCIONA "TAL CUAL", SIN GARANTÍA DE NINGÚN TIPO, EXPRESA O
IMPLÍCITA, INCLUYENDO PERO NO LIMITADO A LAS GARANTÍAS DE COMERCIABILIDAD,
IDONEIDAD PARA UN PROPÓSITO PARTICULAR Y NO INFRACCIÓN. EN NINGÚN CASO LOS
AUTORES O TITULARES DEL COPYRIGHT SERÁN RESPONSABLES DE NINGUNA RECLAMACIÓN,
DAÑO U OTRA RESPONSABILIDAD, YA SEA EN UNA ACCIÓN CONTRACTUAL, AGRAVIO O DE
OTRO MODO, QUE SURJA DE, O EN RELACIÓN CON EL SOFTWARE O EL USO U OTRAS
OPERACIONES EN EL SOFTWARE.
```

**Comprobación de compatibilidad con las dependencias** (metadatos leídos de los paquetes instalados):

| Dependencia | Versión | Licencia | ¿Compatible con MIT? |
|---|---|---|---|
| `pandas` | 2.2.2 | BSD 3-Clause | Sí (permisiva) |
| `numpy` | 2.0.0 | BSD 3-Clause | Sí (permisiva) |
| `matplotlib` | 3.9.0 | Python Software Foundation License | Sí (permisiva) |
| `ipykernel` | 7.4.0 | BSD-3-Clause | Sí (permisiva) |
| `nbformat` / `nbclient` | 5.11.1 / 0.11.0 | BSD 3-Clause | Sí (permisiva) |
| **`scikit-learn`** | **1.9.1** | **BSD-3-Clause** | Sí (permisiva) · añadida en S15 |
| **`joblib`** | **1.6.0** | **BSD-3-Clause** | Sí (permisiva) · añadida en S15 |
| **`requests`** | **2.34.2** | **Apache-2.0** | Sí (permisiva; solo para la prueba opcional del LLM) |
| **`PyMuPDF`** | 2.1 | **AGPL-3.0** o licencia comercial de Artifex | **Con salvedad** |

**Salvedad sobre PyMuPDF.** Es la única dependencia con licencia copyleft (**AGPL-3.0**). Se usa como
dependencia sin modificarla, y **solo** la necesita `scripts/01_extraer_catalogo.py` para leer los PDF del
catálogo: los cuadernos, la base de datos y la evaluación del banco **no dependen** de ella. Si el equipo
distribuyera una aplicación empaquetada con PyMuPDF dentro, tendría que cumplir la AGPL-3.0 para ese
componente o usar su licencia comercial. **La licencia MIT se aplica al código del equipo, no a PyMuPDF
ni a los datos.**

**Sobre el modelo de lenguaje de la prueba del LLM/RAG (S15).** No se distribuye ningún modelo: el cuaderno
llama a un **Ollama local** con `llama3.2` y solo se usa para una prueba comparativa. Sus pesos y su licencia
son las del modelo, **no** las de este repositorio, y no se incluyen en el artefacto entregado (el
`modelo_candidato.joblib` contiene únicamente el recuperador TF-IDF y el clasificador del equipo).

---

## 11. Estado del dato (resumen verificable)

| Concepto | Valor verificado |
| :--- | :--- |
| **Enseñanzas totales** | **223** (185 de Grado D + 38 de Grado E) |
| **Desglose Grado D** | 28 Básico · 64 Medio · 93 Superior |
| **Desglose Grado E** | 9 con acceso desde GM · 29 con acceso desde GS |
| **Familias profesionales** | 27 |
| **Módulos formativos** | 1 586 |
| **Relaciones título–módulo** | 3 053 |
| **Relaciones de acceso a especializaciones** | 281 (38/38 cursos cubiertos) |
| **Requisitos de acceso** | 2 501 |
| **Relaciones título–familia** | 232 (223 principales + 9 adicionales) |
| **Continuación de estudios** | 1 345 líneas en 220 títulos |
| **Normas (reales decretos)** | 200 |
| **Cobertura frente al catálogo oficial** | **100 %** (223/223 códigos) |
| **Violaciones FK / duplicados / grados A-B-C** | **0 / 0 / 0** |

*Todas las cifras proceden de consultas SQL directas y se verifican ejecutando `python sprint-14/scripts/08_control_calidad.py`.*

> **Revalidado al cierre de S15:** las mismas cifras se comprobaron de nuevo contra `asistente_fp.sqlite`
> (223 enseñanzas con 223 códigos oficiales únicos, 185/38 por grado, 28/64/93 en Grado D, 27 familias,
> 1 586 módulos, 3 053 relaciones título–módulo, 281 de acceso, 2 501 requisitos, 232 relaciones título–familia,
> 1 345 líneas de continuación y 200 normas). **Los datos de S15 no cambian el estado del dato**: el Sprint 15
> solo lee la base.

---

## Revisión con la rúbrica (Sprint 14)

> Aplicada en la revisión del **28/11/2026** sobre los entregables del Sprint 14. La valoración de cada
> criterio se apoya en un hecho comprobado que se indica en la misma fila; no se puntúa nada que no se
> haya verificado.

| Criterio | Nivel (1–4) | Prueba (hecho comprobado) |
| :--- | :---: | :--- |
| **Corrección técnica** | **3** | Los dos cuadernos se ejecutan de arriba abajo sin errores; la métrica, los dos umbrales y la partición se fijaron antes de medir; la base pasa `integrity_check` y las 8 comprobaciones de control, con 0 violaciones de clave foránea y 0 duplicados. No llega a 4 porque el baseline no alcanza ninguno de los dos umbrales. |
| **Reproducibilidad** | **3** | `requirements.txt` con versiones fijas, semilla 42, `descargar_datos.py` reanudable y los cuadernos ejecutables siguiendo solo este README. No llega a 4 porque el historial de commits de las dos personas todavía no está publicado. |
| **Análisis y comunicación al cliente** | **3** | La ficha define la decisión que se apoya, el alcance en tres listas y los umbrales en términos del cliente; el EDA y el baseline se explican sin jerga y con los fallos declarados. No llega a 4 porque el ahorro de tiempo no está cuantificado en tiempo humano medido. |
| **IA responsable** | **3** | 7 riesgos con probabilidad × impacto, medida, responsable y evaluación; clasificación AI Act justificada como riesgo limitado; la alucinación, que es el riesgo principal, **está medida** con umbral (12,5 % en test, por encima del 10 %). No llega a 4 porque las mitigaciones todavía no se han evaluado sobre el modelo final de S15. |

> **Por qué no hay ningún 4.** En los cuatro criterios el nivel Excelente exige algo que el Sprint 14
> todavía no tiene: superar los umbrales (el baseline se queda en 4/16 de aciertos y 12,5 % de
> alucinaciones), publicar los commits de las dos personas con sus cuentas, comparar el tiempo del sistema
> con el del equipo en las mismas condiciones y evaluar las mitigaciones sobre el modelo final de S15.
> Ninguna de esas cuatro cosas está hecha, así que no se puntúan.

---

## Revisión con la rúbrica (Sprint 15)

> Lo revisa **una persona que no escribió esa parte** (revisión cruzada entre los dos integrantes): se
> ejecutó el cuaderno de arriba abajo, se miró el registro, se buscaron fugas y se leyó la justificación
> como el cliente. La valoración de cada criterio se apoya en un hecho comprobado.

| Criterio | Nivel (1–4) | Prueba (hecho comprobado) |
| :--- | :---: | :--- |
| **Corrección técnica** | **3** | Baseline + cuatro familias clásicas + dos redes neuronales + LLM/RAG comparados con la **misma partición**, media ± desviación de 15 evaluaciones, hiperparámetros ajustados **solo con validación**, lista de fugas contestada y **verificada con código** (7/7), modelo guardado y recargado (reproduce las 16 decisiones) y **test evaluado una sola vez**. No se pone 4 porque el análisis de errores existe pero deja a la vista que la validación no anticipó el test (0,667 → 0,438). |
| **Reproducibilidad** | **3** | Semilla 42, versiones en `metadatos.json`, `datos_hash` y semilla en las 25 filas, y el cuaderno se ejecuta de arriba abajo dando las mismas cifras. No llega a 4 porque faltan los **3 commits publicados** de personas distintas: el repositorio del equipo no está publicado. |
| **Análisis y comunicación al cliente** | **3** | La tabla da media ± desviación de 25 pruebas, el candidato está nombrado, se dice en lenguaje llano que la diferencia con el siguiente **puede ser ruido** (+0,013 frente a desviación 0,18) y se explica el resultado en test sin jerga, **incluido lo que no se cumple**. |
| **IA responsable** | **3** | Dice qué se pidió a la IA, qué se revisó y qué se cambió (tres correcciones y un rasgo descartado), cuenta un **fallo concreto** (la caché que anulaba la permutación) y un **límite** de la explicación (importancia ≠ causa); las 25 filas del registro llevan la marca de uso de IA y no hay datos personales ni claves. |

> **Lo primero que mejoraríamos (y pasa a S16):** que **cada subtipo de pregunta esté representado en
> desarrollo** (hoy las cuatro preguntas de «darme el código» están todas en test) y añadir un lector que sepa
> **contar y listar**, que es lo que separa 7/16 de los 12/16 posibles sin tocar el recuperador.
