# Asistente de FP · EQUIPO AZUL · Nauzet y Juanjo · Sprint 16

**Brief:** 3 · Asistente FP (Orientación sobre ciclos) · **Curso:** IFCD107 · Especialista en IA
**Sprints:** S14 (26–30/11/2026) cerrado · S15 (1–3/12/2026) cerrado con **candidato congelado** · **S16: trabajo técnico y documentación completos; entrega administrativa pendiente de acciones humanas**
**Congelación prevista:** 10/12/2026 a las 14:30 · **Etiqueta `v1.0-entrega`:** ⏳ no creada (requiere publicar el repositorio, §11)
**Defensa:** 14/12/2026 (S17) · **Versión de este documento:** 3 · **mediciones ejecutadas el 2026-11-29**; el resto de fechas son del calendario del sprint

> **Qué es este fichero.** El `README.md` del **Sprint 16** (en el repositorio del equipo vive en `sprint-16/`; en
> esta entrega se entrega **aplanado**, con los 11 ficheros en la raíz de la carpeta). No es un proyecto nuevo: es la
> **continuación del asistente de FP** construido en
> S14 y S15. Explica el problema, la evolución de los tres sprints, los resultados **con su alcance real**, la
> estructura, cómo reproducirlo desde cero, cómo lanzar el demostrador, cómo pasar las pruebas, los datos y sus
> licencias, los riesgos, el equipo, el **estado de la entrega** y **qué queda pendiente y de quién depende**.

| Marca | Significado |
|---|---|
| **✅ HECHO Y COMPROBADO** | Ejecutado y verificado, con la evidencia indicada (fichero, cifra o prueba) |
| **↩︎ HEREDADO DE S14 / S15** | Hecho en un sprint anterior; se reutiliza tal cual y **no se duplica** |
| **⚠️ LIMITACIÓN** | Se conoce, está medida y se comunica. **No** se presenta como resuelta |
| **⏳ PENDIENTE HUMANO** | Requiere una persona: publicar, grabar, firmar o verificar de forma ajena |

---

## 1. El problema en 3 líneas

* **Pregunta de negocio:** «¿Podemos responder con documentación oficial y citando siempre la fuente a las preguntas que una persona hace sobre ciclos formativos y cursos de especialización —qué título es, qué requisitos de acceso tiene, cuánto dura, de qué familia es y qué estudia después— sin inventar ningún dato y respondiendo “no consta” cuando el dato no está en las fuentes?»
* **Decisión que apoya y para quién:** que una persona interesada en estudiar FP, un orientador o una familia **pueda informarse y verificar por sí misma** si un ciclo existe, qué requisitos pide y qué salidas tiene, con el enlace oficial para comprobarlo. **El asistente informa; no decide**: no recomienda un ciclo, no ordena opciones ni emite baremos. Ese límite es **prohibición de diseño**, no una carencia.
* **Umbrales del cliente** (fijados en S14 y **no** modificados), con el resultado real de cada etapa:

| Métrica | Umbral del cliente | Baseline S14 (test) | Candidato S15 (test) | S16 (test, con M-4) | Veredicto |
|---|---|---|---|---|---|
| **Aciertos** (banco de 40 preguntas) | ≥ 80 % | 4/16 = 25,0 % | 7/16 = 43,8 % | **10/16 = 62,5 %** (⚠️ comparación **condicionada**, §2.3) | **⚠️ NO se cumple** |
| **Alucinaciones / respuestas sin fuente** | ≤ 10 % | 2/16 = 12,5 % | 0/16 = 0,0 % | **0/16 = 0,0 %** | **✅ SÍ se cumple** |
| **Tiempo por consulta** | «30 % menos» (criterio no comparable, §6.5) | 0,0047 s (solo búsqueda léxica) | 0,026 s (decisión completa) | **0,0298 s de mediana** · p95 0,062 s (180 consultas) | **⚠️ no comparable con el criterio; latencia medida** |

> El asistente **no alcanza el 80 % de acierto** y este README lo dice en la primera tabla. Lo que sí consigue es
> **no inventar** (0 % de alucinaciones), **abstenerse con criterio** (acierta las 5 preguntas de test que exigen
> abstenerse o corregir una premisa falsa) y **corregir tres fallos concretos** cuando la pregunta cita el título.

---

## 2. Evolución del proyecto: S14 → S15 → S16

### 2.1 · Sprint 14 · datos, banco de evaluación y baseline (cerrado)

| Qué se hizo | Evidencia |
|---|---|
| **Base de datos verificada** de las enseñanzas de FP construida desde **tres fuentes oficiales**: catálogo de ofertas del MEFPD (API), fichas de **TodoFP** y **reales decretos del BOE** | `sprint-14/plan_datos_licencias.md`, `sprint-14/scripts/01…08` |
| **223 enseñanzas** (185 de Grado D y 38 de Grado E; 28 Básico, 64 Medio, 93 Superior), **27 familias**, 1 586 módulos, 3 053 relaciones título–módulo, 2 501 requisitos de acceso, 200 normas, **100 % de cobertura** y **0** violaciones de clave foránea ni duplicados | `sprint-14/01_eda.ipynb`, `08_control_calidad.py` |
| **Banco de 40 preguntas** con respuesta esperada, fuente y tipo: 20 `directa`, 8 `varias_fuentes`, 8 `sin_respuesta`, 4 `engañosa`; y con la columna `espera` (título, dato, agregado, abstención, corrección) que fija cómo se puntúa cada una | `sprint-14/banco_preguntas.csv` |
| **Métrica y umbrales fijados antes de medir**: `acierto` con regla congelada, umbral 80 %, alucinaciones ≤ 10 %, partición **24 desarrollo / 16 test** estratificada por tipo con semilla 42 | `sprint-14/ficha_proyecto.md` §5 |
| **Baseline léxico** medido: 10/24 = 41,7 % en desarrollo y **4/16 = 25,0 %** en test, con **2/16 = 12,5 %** de alucinaciones | `sprint-14/02_baseline.ipynb` |
| **Registro de riesgos** R-01…R-07 con probabilidad × impacto, y clasificación **AI Act de riesgo limitado** | `sprint-14/riesgos_eticos.md` |

**Limitaciones reales de S14:** el baseline **no alcanza ninguno de los dos umbrales**; el catálogo es **estatal**
(sin centros, plazas, notas de corte, precios ni calendario); las horas por módulo solo constan en el **2,1 %** de
los módulos; el repositorio **no se publicó** y no hay identidad de Git configurada.

**Situación de los archivos y datos originales:** `sprint-14/` conserva **todo lo que produce resultados** (cuadernos
ejecutados, banco, ficha, plan de datos y licencias, backlog, riesgos). **No se incluyen** en el paquete de entrega
`sprint-14/datos/` (la base SQLite) ni `sprint-14/descargar_datos.py` y `scripts/01`–`07`, por tamaño y porque la
evaluación de S16 no los necesita. **No se ha reconstruido nada de memoria ni se ha inventado ningún dato.**

### 2.2 · Sprint 15 · candidato congelado (cerrado)

| Qué se hizo | Evidencia |
|---|---|
| **25 configuraciones** medidas con la misma partición y validación cruzada `RepeatedStratifiedKFold(5×3)` = 15 evaluaciones | `sprint-15/registro.csv` (25 filas × 12 columnas, `datos_hash 99e8b7c6`, semilla 42) |
| **Candidato elegido con validación, nunca con el test**: `TFIDF_1_1+alcance_LR_C1.0` — recuperador **TF-IDF de palabras** (n-gramas 1-1, `sublinear_tf`, coseno) sobre **223 títulos × 9 campos** + **clasificador de alcance** (regresión logística, `C = 1.0`, `class_weight = balanced`) sobre **12 rasgos de la pregunta** | `sprint-15/justificacion_candidato.md`, `metadatos.json` |
| **Umbral de abstención 0,5221**, elegido con las 24 preguntas de desarrollo (validación interna de 3 pliegues); en la CV cada pliegue elige el suyo (mediana 0,242) | `metadatos.json` |
| **Validación: 0,667 ± 0,177** de acierto · Recall@1 **1,000** · MRR@5 **1,000** | `metadatos.json` |
| **Test evaluado una sola vez**: **7/16 = 43,8 %** de acierto y **0/16 = 0,0 %** de alucinaciones | `metadatos.json`, `registro.csv`, `README` de S15 |
| **Artefacto recargable** sin clases propias (1 040 KB) + metadatos + primera explicación por permutación | `modelo_candidato.joblib`, `explicacion_modelo.png` |

**Limitaciones metodológicas y trazabilidad de S15** (heredadas y vigentes):

1. **El test se consumió una vez, legítimamente**, con el candidato ya elegido; **no se usó para elegir**.
2. **24 preguntas de desarrollo y 16 de test**: cada pliegue tiene 4–5 preguntas, así que **no se puede afirmar
   superioridad estadística**; la regla del solape (diferencia < desviación ⇒ ruido) dejó **seis configuraciones
   empatadas** y se eligió la más simple y explicable.
3. **La validación no anticipó el test** (0,667 → 0,438): el test incluye un **subtipo** («dame el código oficial»)
   que **no existe en desarrollo**. Es la causa del análisis de errores que se usa después en S16.
4. **Techo de la métrica**: la regla congelada de S14 **no puede acreditar un recuento** (`agregado` = fallo aunque
   se acierte) → máximo alcanzable **30/40 = 75 %**.
5. **No se hicieron embeddings vectoriales** (no había modelos de embedding en el entorno y no se instalaron
   dependencias) y **no se midió la latencia de forma homogénea**.
6. **Trazabilidad:** todas las filas del registro llevan modelo, hiperparámetros, `datos_hash`, semilla, métrica y
   notas con el uso de IA declarado; el cuaderno verifica la lista de fugas **con código** (7 comprobaciones) y
   comprueba que el artefacto recargado reproduce las 16 decisiones.

### 2.3 · Sprint 16 · evaluación, mitigación, demostrador y documentación

| Qué se hizo | Evidencia |
|---|---|
| **Evaluación del candidato** con la medición de S15 **reproducida al dígito** (7/16 y los mismos 9 fallos), matriz de confusión, curva del umbral, **intervalos de confianza** y análisis de los 9 fallos por causa | `notebooks/04_evaluacion.ipynb` (38 celdas, 23,1 s, 0 errores, **18 comprobaciones internas**) |
| **Rendimiento por subgrupos** en 4 ejes (`tipo`, `espera`, grado, «¿pide el código oficial?»), con recuentos absolutos y marca de **no analizable** cuando n < 3 | §8 del cuaderno |
| **Cuatro mitigaciones probadas y medidas**; tres descartadas con datos (M-1, M-2, M-3) y **M-4 adoptada** | `experimentos/registro_s16.csv` (id 26–32) |
| **Demostrador ejecutable** con un comando, validación de entrada, aviso de incertidumbre con cifras reales, citas oficiales y plan B | `demostrador/logica.py` + `demostrador/app.py` + `demostrador/tests/test_logica.py` · **29 pruebas** en verde |
| **Registro de riesgos cerrado** (**16 riesgos**, colisión R-06/R-07 resuelta, **R-16** incluido), **model card** (9 apartados) y **memoria técnica** (12 páginas) | `docs/riesgos_eticos.md`, `docs/model_card.md`, `docs/memoria_tecnica.pdf` |
| **Latencia medida** sobre el demostrador real: **0,0298 s de mediana** por consulta (p95 0,062 s, 180 consultas), carga del modelo 0,33 s, arranque del servidor 1,5–1,9 s | §6.5 |
| **Guion y storyboard del vídeo** de demostración (3–5 min), con las consultas reales y sus salidas verificadas | Guion y storyboard, en la carpeta de trabajo del equipo (no viajan en esta entrega) |
| **Revisión de cierre**: auditoría metodológica, latencia, rúbrica y 19 correcciones aplicadas | §16 |

#### Cómo se lee el 62,5 % (importante, no es un detalle)

> «El acierto en el test pasa de **7/16 (43,8 %)** a **10/16 (62,5 %)** al aplicar la corrección M-4. Esta
> comparación es **condicionada**: la corrección se diseñó a partir del análisis de los fallos de ese mismo test y
> **no pudo validarse en desarrollo**, porque el subtipo de pregunta que la motiva no existe en el conjunto de
> desarrollo (ninguna de las 24 preguntas la activa). Es un **resultado medido en este test**, **no una estimación de
> rendimiento futuro**. La cifra **43,8 %** sigue siendo la referencia **no sesgada** del modelo congelado en S15; la
> **62,5 %** es la cifra del sistema tal como se entrega, medida en el único test disponible.»

**Qué sí se puede afirmar:** que en ese test el sistema acierta 10 de 16; que la corrección arregla **tres fallos
concretos** (P01, P03 y P08) y **no cuesta ningún acierto en desarrollo**; y que **no contesta ni una pregunta más**
que antes (6 antes, 6 después).
**Qué no se puede afirmar:** que la mejora se repita en preguntas nuevas; que sea estadísticamente significativa
(los intervalos [18,8–68,8] y [37,5–87,5] **se solapan**); ni que el sistema «generalice mejor».

**Riesgo asociado:** **R-16** (mejora condicionada por el análisis del test), **abierto y declarado** en
`docs/riesgos_eticos.md`.

**Validación independiente pendiente (S17):** redactar **preguntas nuevas** —incluido el subtipo «código oficial»—
**sin mirar el test**, y medir allí el sistema con y sin M-4.

---

## 3. Resultados en una tabla

| Modelo / configuración | Aciertos en desarrollo | Aciertos en test | Alucinaciones en test | Notas |
|---|---|---|---|---|
| **Baseline léxico** (determinista, sin modelo) — S14 | 10/24 = 41,7 % | 4/16 = 25,0 % | 2/16 = 12,5 % | Punto de partida a batir. Cifras históricas, no remedidas |
| **Candidato S15** · `TFIDF_1_1+alcance_LR_C1.0` | 0,667 ± 0,177 (CV 5×3) · 18/24 en ajuste | 7/16 = **43,8 %** | **0/16** | **Referencia no sesgada.** Su test se **reprodujo** en S16 al dígito |
| **Candidato S16** · candidato + mitigación **M-4** | 18/24 = 75,0 % (**neutra**) | **10/16 = 62,5 %** | **0/16** | **Comparación condicionada** (§2.3). +3 aciertos sin contestar ninguna pregunta más |

* **Intervalos de confianza del 95 %** (bootstrap, 2 000 réplicas, semilla 42): antes **[18,8 %, 68,8 %]**, después
  **[37,5 %, 87,5 %]**. **Se solapan**: con 16 preguntas **no se puede afirmar significación estadística**.
* **Precisión de lo que el sistema contesta:** 2/6 (33,3 %) **antes** → **5/6 (83,3 %) después**. No contesta más:
  contesta mejor.
* **Desarrollo está «en ajuste»**: el clasificador se entrenó con esas 24 preguntas; la estimación no sesgada es la
  validación cruzada de S15 (**0,667 ± 0,177**).
* **Techo de la métrica:** **30/40 = 75 %** por la regla congelada de los recuentos (§12).

---

## 4. Qué se ha hecho en el Sprint 16 (y qué no)

| Entregable | Estado | Evidencia |
|---|---|---|
| Evaluación completa del candidato | ✅ | `notebooks/04_evaluacion.ipynb` — 38 celdas, 0 errores, 23,1 s, 4 figuras, 18 comprobaciones |
| Reproducción exacta de la medición de S15 | ✅ | 7/16 y los mismos 9 fallos; el cuaderno falla si no coincide |
| Matriz de confusión, curvas, intervalos | ✅ | `docs/figuras/fig1…fig4.png`, con título-conclusión |
| Análisis de errores individual | ✅ | 9 fallos → 4 causas, con pregunta y código devuelto |
| Rendimiento por subgrupos (H12) | ✅ | 4 ejes; familia **no analizable** y declarado |
| Mitigación aplicada y medida | ✅ | 4 probadas, 3 descartadas con datos, **M-4** adoptada y medida antes/después |
| Registro de experimentos | ✅ | `experimentos/registro_s16.csv` — 7 filas × 12 columnas, id 26–32, con la advertencia metodológica en la fila 32 |
| Registro de riesgos cerrado | ✅ | `docs/riesgos_eticos.md` — **16 riesgos**, con R-16 |
| Model card | ✅ | `docs/model_card.md` — 9 apartados, con la advertencia del 62,5 % y la latencia |
| Memoria técnica | ✅ | `docs/memoria_tecnica.pdf` — **12 páginas**, con advertencia metodológica, latencia y fechas |
| Demostrador ejecutable (H13) | ✅ | `demostrador/app.py` + `demostrador/logica.py` + `demostrador/tests/test_logica.py` — **29 pruebas**, HTTP 200, sin guardar consultas |
| Latencia del demostrador | ✅ | **0,0298 s** de mediana (p95 0,062 s) en 180 consultas — §6.5 |
| Guion y storyboard del vídeo | ✅ | Guion (3–5 min, 7 bloques) y storyboard (10 escenas, 7 columnas), en la carpeta de trabajo del equipo |
| Autoevaluaciones | ✅ | `autoevaluacion_nauzet.md`, `autoevaluacion_juanjo.md` |
| **Vídeo de demostración** | ✅ | `docs/demo.mp4` — **narrado en español** (2 min 23 s, 14,3 MB, 1080p). Los subtítulos **no están incrustados**: van aparte, en `subtitulos.srt`, en la carpeta de producción del vídeo |
| **Publicación del repositorio y etiqueta** | ⏳ | Sin identidad de Git ni credenciales. **No se ha inventado un historial** |
| **Validación independiente de la mejora** | ⏳ | Requiere preguntas nuevas (§2.3); no se puede hacer con el test actual |
| **Coevaluación confidencial entregada** | ⏳ | Redactada y revisada en `entrega_al_docente_NO_SUBIR/`; falta **firmarla y enviarla** |

---

## 5. Estructura de la entrega

Los **11 entregables** van en las carpetas oficiales, y con ellos el banco de preguntas (en `Descargas/`) y el modelo
con sus ficheros auxiliares (en `modelo/`), que es lo que hace que el demostrador responda y las pruebas pasen.

```text
S16_Final_06-12-26/                    # raíz de la entrega consolidada (06/12/2026)
├── README.md                          # ✅ este documento
├── autoevaluacion_nauzet.md           # ✅ hoja individual (lleva dentro la coevaluación de la review)
├── autoevaluacion_juanjo.md           # ✅ hoja individual (lleva dentro la coevaluación de la review)
├── notebooks/
│   └── 04_evaluacion.ipynb            # ✅ evaluación, errores, subgrupos y mitigación (38 celdas)
├── demostrador/
│   ├── logica.py                      # ✅ lógica del asistente, sin interfaz
│   ├── app.py                         # ✅ interfaz del demostrador (Streamlit)
│   ├── requirements.txt               # ✅ 8 dependencias con versión fija (Python 3.12)
│   └── tests/
│       └── test_logica.py             # ✅ 29 pruebas automáticas (`python -m pytest -q`)
├── docs/
│   ├── riesgos_eticos.md              # ✅ 16 riesgos con estado y evidencia, RGPD / AI Act justificados
│   ├── model_card.md                  # ✅ 9 apartados, 2 páginas
│   ├── memoria_tecnica.pdf            # ✅ 12 páginas sin contar anexos
│   ├── demo.mp4                       # ✅ vídeo de demostración narrado en español (2 min 23 s, 14,3 MB)
│   └── presentacion_proyecto_S16.pdf  # ✅ presentación del proyecto: 12 diapositivas
├── Descargas/
│   └── banco_preguntas.csv            # ↩︎ banco de 40 preguntas de S14 (lo usa el cuaderno y las pruebas)
└── modelo/                            # ↩︎ lo que el demostrador carga (S15 + S16)
    ├── modelo_candidato.joblib        #    artefacto congelado en S15 (1 065 002 B)
    ├── metadatos.json                 #    metadatos del artefacto (S15)
    └── metricas_s16.json              #    métricas reales del aviso de incertidumbre (S16)
```

> `Descargas/` y `modelo/` son **apoyo del código**: sin ellos el demostrador no responde, `pytest` no puede pasar y
> el cuaderno no arranca. `demostrador/app.py` y `tests/test_logica.py` los buscan subiendo desde `demostrador/` a la raíz, así
> que la estructura de arriba es la que hay que mantener si se mueve la carpeta.

**Material citado en este documento que NO viaja en esta carpeta.** Para que nadie lo busque donde no está: se
citan, pero **no forman parte de la entrega**, los scripts y la base de datos de `sprint-14/`, el registro y el
cuaderno de `sprint-15/`, la **fuente de la memoria** (`memoria_tecnica_fuente.py`), el **guion y el storyboard del
vídeo**, el `checklist_congelacion.md` y la **coevaluación confidencial (anexo B)**, que se entrega al docente por el
canal privado. Todos ellos viven en el repositorio del equipo y en la carpeta de trabajo de la auditoría de cierre.
(`docs/figuras/` y `experimentos/` **sí** los crea el cuaderno al ejecutarse: ver §6.4.)

**Fuera del paquete y a la vista:** la auditoría de cierre vive en la carpeta de trabajo `Auditoria_Cierre_S16/`
(dictamen metodológico, informe de latencia, revisión con la rúbrica y registro de correcciones). **No forma parte
de esta entrega** y no se sube.

---

## 6. Requisitos, instalación y ejecución

### 6.1 · Requisitos

* **Python 3.12** (probado en **3.12.4**; **Windows 10** 10.0.19045 y Windows 11). GPU: **no necesaria**.
* Las versiones están fijadas en `demostrador/requirements.txt`, **única referencia** del demostrador: `numpy 2.0.0` ·
  `pandas 2.2.2` · `scikit-learn 1.9.1` · `joblib 1.6.0` · `matplotlib 3.9.0` · `streamlit 1.40.2` · `jupyter 1.1.1` ·
  `pytest 8.3.4`.
* ⚠️ **Python 3.13 no está soportado**: `numpy 2.0.0`, `pandas 2.2.2` y `matplotlib 3.9.0` no publican paquetes
  precompilados para 3.13. No se actualizan para no cambiar el entorno con el que se congeló el modelo en S15.
* **Sin rutas personales**: los ficheros se buscan subiendo por las carpetas del repositorio y, si no aparecen, el
  programa **se para** y lista dónde ha buscado.
* **Sin claves, tokens ni datos personales.**

### 6.2 · Instalación

Desde la raíz de la entrega (la carpeta que contiene `demostrador/`, `docs/`, `notebooks/`, `modelo/` y `Descargas/`):

```bash
py -3.12 -m venv .venv                       # En Linux/macOS: python3.12 -m venv .venv
.venv\Scripts\activate                       # En Linux/macOS: source .venv/bin/activate
python --version                             # debe mostrar 3.12.x
python -m pip install -r demostrador/requirements.txt
python -m pip check
```

> El `demostrador/requirements.txt` de esta entrega es el del demostrador: trae las **8 dependencias con versión fija** para
> Python 3.12. **No** es el `requirements.txt` de la raíz del repositorio, que es el heredado de S14 y al que
> le faltan `scikit-learn` y `joblib` (⚠️ deuda declarada, ver §16).

### 6.3 · Datos y modelo (incluidos en esta entrega)

| Fichero | De dónde sale | Dónde está en esta entrega | `sha256` |
|---|---|---|---|
| Banco de 40 preguntas (S14) | `banco_preguntas.csv` del Sprint 14 | `Descargas/banco_preguntas.csv` | `7696735…15aab6` ✅ verificado |
| Artefacto del candidato (S15) | `modelo_candidato.joblib` del Sprint 15 | `modelo/modelo_candidato.joblib` | `b201ca2…ce1a32b` ✅ verificado |
| Metadatos del artefacto (S15) | `metadatos.json` del Sprint 15 | `modelo/metadatos.json` | idéntico al de S15 ✅ verificado |
| Métricas que lee el demostrador | las genera `notebooks/04_evaluacion.ipynb` | `modelo/metricas_s16.json` | las de S16 ✅ verificado |

> **Por qué esas dos ubicaciones.** `demostrador/logica.py` busca `modelo/` subiendo desde `demostrador/` hasta la raíz, y el
> cuaderno busca el banco en `Descargas/` y el artefacto en `modelo/`. Los ficheros son **byte a byte** los de S15 y
> S16: se han comprobado los `sha256` al copiarlos, no se ha generado ni retocado nada. Con ellos, el demostrador
> responde, `pytest -q` pasa las 29 pruebas y el cuaderno se ejecuta entero (§6.7).

Reconstruir la base desde las fuentes oficiales (opcional, ~10 min) exige los scripts de S14, que **no viajan en el
paquete**:

```bash
python sprint-14/descargar_datos.py
python sprint-14/scripts/01_extraer_catalogo.py … 04_construir_db.py
python sprint-14/scripts/05_validar_db.py && python sprint-14/scripts/08_control_calidad.py
```

> ⚠️ **Aviso comprobado:** en **este paquete de entrega** no están ni `sprint-14/descargar_datos.py` ni
> `sprint-14/scripts/01`–`07` ni `sprint-14/datos/` (solo viaja `scripts/08_control_calidad.py`). Por tanto **este
> bloque no se ha podido ejecutar desde aquí** y **no se afirma que se haya ejecutado**: se documenta porque es el
> procedimiento del repositorio del equipo, y la evaluación de S16 **no lo necesita** (el artefacto lleva dentro los
> 223 títulos con sus campos).

### 6.4 · Cuadernos, en orden

```bash
# desde la raíz de la entrega:
jupyter nbconvert --to notebook --execute notebooks/04_evaluacion.ipynb
```

* **Semilla fija `SEMILLA = 42`** en todo el proyecto.
* **Tiempos medidos:** cuaderno 04 **23,1 s** (medido en esta entrega: **23,8 s** desde la copia limpia); cuaderno
  de S15 **341,3 s** (con la prueba del LLM/RAG; sin ella ~2 min). **Reproducción de S16: ~30 s** más la instalación.
* El cuaderno 04 **rehace** las figuras, el registro y las métricas, y **falla a propósito** si el banco o el
  artefacto no son los heredados o si el test no sale **7/16** antes de la mitigación.
* **Dónde deja sus salidas** (comprobado ejecutándolo entero desde una copia limpia de esta entrega: **0 errores**,
  18 comprobaciones internas en verde):
  `docs/figuras/fig1…fig4.png` · `experimentos/registro_s16.csv` · `modelo/metricas_s16.json`.
  Las cuatro figuras regeneradas salieron **idénticas byte a byte** a las de S16.
* Para ejecutarlo hacen falta la raíz con `demostrador/` y `docs/` (es donde escribe) y los insumos de §6.3; si
  falta algo, **se detiene con un mensaje explícito** en lugar de adivinar rutas.
* **Lecturas del test:** **3 en todo el proyecto** — la evaluación única de S15 y **2** dentro de S16 (reproducir y
  medir el antes/después). El cuaderno lleva un contador que impide una tercera lectura dentro del sprint.
  ⚠️ Si se reejecuta el cuaderno, **el registro y las métricas se regeneran**: hay que volver a añadir a mano la
  nota metodológica de la fila 32 y la advertencia de `metricas_s16.json` (está avisado en el propio fichero). Por
  eso el `modelo/metricas_s16.json` que se entrega es el **validado en S16**, no el de una reejecución.

### 6.5 · Demostrador, pruebas y latencia

Desde la raíz de la entrega:

```bash
streamlit run demostrador/app.py    # se abre en http://localhost:8501
python -m pytest -q                 # 29 passed (~4 s)
```

**Latencia medida** (180 consultas, proceso caliente, Windows 10, 4 CPU lógicos, `time.perf_counter`):

| Noción | Medida |
|---|---|
| Carga inicial del modelo | **0,33 s** de mediana (0,66 s en frío) |
| Arranque del servidor hasta servir la primera página | **1,5–1,9 s** |
| Una consulta completa (validación → respuesta → aviso) | **0,0298 s** de mediana · p95 **0,062 s** · máximo 0,091 s |
| Variabilidad entre consultas | 24,6 ms (cita corta con campo) a 61,3 ms (pregunta larga sin cita) |
| Desglose | rasgos + BM25 **27,6 ms** · clasificador 0,6 ms · resolución de la cita 2,5 ms |

> **Sobre la métrica de negocio («30 % menos tiempo»): sigue sin veredicto, y ahora se sabe por qué.** La cifra de
> S14 (**0,0047 s**) cronometraba **solo la recuperación léxica** sobre las fuentes descargadas; la de S16
> (**0,0298 s**) mide **la decisión completa** del asistente. **No son la misma magnitud**, así que no se puede decir
> que se haya cumplido ni que no. Lo correcto es reformular el objetivo: «pasar de 3 fuentes a 1 consulta con cita»
> (se cumple) y «responder por debajo de 100 ms por consulta en un equipo de oficina» (se cumple: p95 = 62 ms).

### 6.6 · Pruebas que se han ejecutado (y sus resultados)

| Prueba | Cómo | Resultado |
|---|---|---|
| Cuaderno de evaluación completo | Ejecución de las 38 celdas | **0 errores**, 23,1 s, 4 figuras, **18 comprobaciones internas en verde** |
| Reproducción del test de S15 | Recálculo desde el artefacto | **7/16** y los mismos 9 fallos |
| Pruebas del demostrador | `python -m pytest -q` | **29 passed** (3,7–4,1 s) |
| Interfaz de extremo a extremo | Simulador de Streamlit (6 escenarios) | Sin excepciones; entrada válida, vacía, fuera de alcance, «inventar» y código oficial correctos |
| Servidor real | Arranque y petición HTTP | **HTTP 200** en `127.0.0.1:8501` |
| Reproducción en carpeta limpia | Copia sin S14/S15 al lado | Cuaderno **24,5 s** y pruebas en verde; regeneró figuras, registro y métricas |
| Memoria técnica | Verificación con PyMuPDF | **12 páginas**, 4 figuras, acentos y secciones correctos, **sin páginas en blanco** |
| Latencia | 180 consultas con `perf_counter` | **0,0298 s** mediana · p95 0,062 s (§6.5) |
| Estado de los originales | `sha256` de S14 y S15 antes y después del trabajo | **Idénticos**: no se ha tocado ni un byte |
| **Prueba en limpio por una persona ajena** | Clonar en Colab nuevo | ⏳ **no hecha** (el repositorio no está publicado) |

### 6.7 · Estado de cada pieza (medido en esta entrega)

| Pieza | Estado | Con qué se comprobó |
|---|---|---|
| `README.md`, `docs/riesgos_eticos.md`, `docs/model_card.md`, `docs/memoria_tecnica.pdf` y las dos autoevaluaciones | **Sí**: se abren y se leen completos | Revisión de contenido y de cifras cruzadas |
| `demostrador/app.py` (`streamlit run demostrador/app.py`) | **Sí**: arranca, **carga el modelo de `modelo/` y no muestra el plan B** | Servidor real (HTTP 200) + 6 escenarios con el simulador de Streamlit: 3 normales, 1 imposible, 1 vacía, 1 fuera de alcance |
| `demostrador/tests/test_logica.py` (`python -m pytest -q` desde la raíz) | **Sí**: **29 passed** (~4 s) | Ejecutado en esta entrega |
| `demostrador/requirements.txt` | **Sí**: `pip install -r demostrador/requirements.txt` instala las 8 dependencias fijadas | 11/12/2026: instalación limpia y `pip check` sin conflictos en Python 3.12.3 (Linux). ⏳ Repetir en 3.12.4 (Windows) |
| `notebooks/04_evaluacion.ipynb` | **Sí**: se ejecuta entero en **23,8 s con 0 errores** | Copia limpia de la entrega; 18 comprobaciones internas en verde |
| `docs/demo.mp4` | **Sí**: se reproduce completo y con audio; **sin subtítulos incrustados** | Verificado con `ffprobe` y decodificación completa (0 errores); `sha256` idéntico al vídeo de producción |
| `docs/presentacion_proyecto_S16.pdf` | **Sí**: 12 diapositivas, 960 × 540 pt (16:9) | Comprobado que abre, que son 12 páginas y que no hay texto fuera de página |

> **Qué se ha verificado en esta misma entrega** (no heredado): demostrador sirviendo HTTP 200 y contestando los 5
> casos de la rúbrica sin plan B, 29 pruebas en verde, cuaderno completo con las 4 figuras regeneradas **idénticas
> byte a byte**, `sha256` del banco y del artefacto idénticos a S14 y S15, memoria de 12 páginas con 4 figuras, y las
> cifras cuadradas entre README, model card, riesgos y métricas del modelo. **La lógica no se ha tocado para
> disimular nada**: del código solo se han corregido **rutas** (modelo en la raíz, banco en `Descargas/`, mensajes) y
> el cálculo de la carpeta raíz de las pruebas; las cuentas, el umbral y las decisiones son las mismas.

---

## 7. Cómo lanzar el demostrador y qué hace

**Comando único:** `streamlit run demostrador/app.py` (desde la raíz de la entrega; el modelo está en `modelo/`)

* **Entrada:** una pregunta en lenguaje natural; mejor con el título entre comillas angulares («Estética y
  belleza»). **7 ejemplos** en botones, incluidos los casos difíciles (centros, título inexistente, petición de
  inventar).
* **Salida:** título, **código oficial**, **campo pedido** (duración, nivel, rótulo, familia, nº de módulos), **URL
  oficial** de la ficha de TodoFP, **probabilidad** frente al umbral **0,5221**, etiqueta de confianza y **aviso de
  incertidumbre con las cifras reales**. El aviso **no lleva números escritos a mano**: los lee de
  `modelo/metricas_s16.json`, en la raíz de la entrega.
* **Abstención:** si el clasificador no llega al umbral → **«No consta» con el motivo**. Abstenerse es una respuesta
  válida.
* **Entradas probadas:** **3 normales, 1 imposible (pedir que invente), 1 vacía**, más solo dígitos, 400 caracteres,
  fuera de alcance y título inexistente. Sin romperse.
* **Privacidad:** no guarda consultas, sesiones ni identificadores (lo verifica una prueba automática).
* **Plan B:** si falta el modelo, la app sigue en pie, explica qué falta y ofrece el canal oficial.
* ✅ **Vídeo de demostración: [`docs/demo.mp4`](docs/demo.mp4).** Grabación real del demostrador **narrada en
  español**, de **2 min 23 s** (1080p, 30 fps, H.264 + AAC, 14,3 MB). Recorre siete consultas reales —«Estética y
  belleza» → 2 000 horas, código oficial de «Integración social», familia profesional de «Joyería» y el ejemplo de
  «Sistemas microinformáticos y redes» → Informática y Comunicaciones, recuento de títulos, centros y título
  inexistente— y termina con el aviso de incertidumbre y los resultados (10/16, 0 alucinaciones). **Los subtítulos no
  están incrustados en la imagen**: se entregan aparte, como `subtitulos.srt`, en `S16_video\Video_narrado\`.

---

## 7 bis · Presentación del proyecto (12 diapositivas)

**Enlace:** [`docs/presentacion_proyecto_S16.pdf`](docs/presentacion_proyecto_S16.pdf)

Presentación visual del trabajo desarrollado **hasta el 06/12/2026**, pensada para explicarlo y defenderlo ante el
profesor o un tribunal. **12 diapositivas** en 16:9, con diagramas y gráficos construidos con los resultados reales
del proyecto:

| # | Diapositiva | Qué aporta |
|---|---|---|
| 1 | Portada | Proyecto, equipo y estado a 06/12/2026 |
| 2 | El problema | Por qué encontrar información fiable de FP cuesta más que estudiar |
| 3 | El objetivo | Qué hace el asistente, su alcance y lo que **no** hace por diseño |
| 4 | La base de conocimiento | 223 enseñanzas, 27 familias, 1 586 módulos, 200 normativas, 2 501 requisitos y 281 relaciones de acceso a especialización |
| 5 | La arquitectura | Recuperación TF-IDF → clasificador de alcance → umbral 0,5221 → lectura del campo → respuesta o abstención |
| 6 | Evolución S14 → S16 | Del 25 % al 62,5 % con la misma partición de test (con gráfico) |
| 7 | Evaluación de S16 | Exactitud, alucinaciones y latencia, separadas (con gráfico) |
| 8 | La abstención responsable | Por qué «no consta» es una respuesta válida, con tres casos reales |
| 9 | La demostración | Qué muestra `docs/demo.mp4` y cómo abrirlo |
| 10 | Limitaciones | Lo que queda pendiente, con el 80 % como objetivo experimental futuro |
| 11 | Conclusiones | Qué se ha conseguido |
| 12 | Cierre | Equipo y frase final |

> La presentación **no inventa nada**: todas las cifras proceden del cuaderno de evaluación, del registro de
> experimentos y de los documentos de `docs/`. El sistema se presenta como lo que es —recuperación y clasificación
> con lectura literal del catálogo—, **no** como un generador de texto con un modelo de lenguaje.

---

## 8. Datos y licencias

| Conjunto | Fuente | Licencia | ¿Incluido? |
|---|---|---|---|
| Catálogo de ofertas formativas Grado D y E (ed. 2026) | API Catálogo Nacional de Ofertas (MEFPD) | **Sin licencia indicada** (sin CC): reutilización comercial y no comercial citando la fuente | Derivados sí, fuentes no |
| Fichas oficiales de cada título | TodoFP (MEFPD) | **Sin licencia indicada** (sin CC): se autoriza reproducir los textos íntegros citando al Ministerio | Derivados sí, fuentes no |
| Reales decretos de establecimiento | BOE | **Sin licencia indicada** (sin CC): condiciones de la sede electrónica (Resolución 27/06/2024) | Derivados sí, fuentes no |

* **Tres licencias que no se confunden:** los **datos** no son de dominio público ni CC BY (que una información sea
  pública no la convierte en dominio público); el **código** del equipo es **MIT**; la **documentación** del equipo
  también es MIT, salvo los **textos oficiales citados**, que conservan las condiciones de su fuente.
* **Datos personales: no existen.** S16 **no incorpora fuentes nuevas**.
* **Estado del dato** (↩︎ EDA de S14, revalidado al cierre de S15): **223 enseñanzas** (185 D + 38 E; 28 Básico,
  64 Medio, 93 Superior), **27 familias**, 1 586 módulos, 3 053 relaciones, 2 501 requisitos, 200 normas, **100 %**
  de cobertura, **0** violaciones de clave foránea y **0** duplicados.

---

## 9. IA responsable (resumen)

* **Clasificación:** **riesgo limitado** (AI Act, obligaciones de transparencia) y **sin datos personales** (RGPD: no
  procede base legal ni evaluación de impacto). **No** es alto riesgo porque **no evalúa, no barema y no decide**
  sobre el acceso de personas a la educación; ese uso está **prohibido por diseño**. Análisis justificado en
  `docs/riesgos_eticos.md` §2. **No es una certificación de cumplimiento**: la calificación formal corresponde a
  quien lo despliegue.
* **Registro cerrado:** **16 riesgos** con P×I, medida, responsable, estado y evidencia. Altos: **R-01, R-02, R-04 y
  R-05 cerrados**; **R-08** (acierto insuficiente), **R-09** (recuentos) y **R-16** (mejora condicionada)
  **abiertos, medidos y comunicados**.
* **Colisión de identificadores resuelta:** S14 y el README de S15 usaban **R-06 y R-07 para riesgos distintos**. Se
  conservan R-01…R-07 de S14, los cuatro de S15 pasan a **R-08…R-11** y los dos que chocaban a **R-12 y R-13**;
  los nuevos son **R-14, R-15 y R-16**. Hay tabla de equivalencias y **no se ha borrado ninguna fila**.
* **Transparencia:** el demostrador dice que es un sistema de IA, cita la fuente y muestra probabilidad, umbral y
  métricas reales junto al umbral del cliente **que no se alcanza**.
* **Supervisión humana:** el sistema informa; la decisión la toma la persona con la ficha oficial delante.
* **Uso de IA en el desarrollo (declarado):** se pidió apoyo para escribir y depurar código y para revisar redacción.
  **Comprobado a mano:** la reproducción de las 16 decisiones de S15 y sus 9 fallos, las 29 pruebas, que el
  demostrador no escribe en disco, que las huellas de S14 y S15 no cambian y que de las tres lecturas del test
  ninguna sirvió para elegir. **Fallos propios contados:** (1) la curva del umbral que usaba el resultado final en
  lugar de «qué pasaría si contestara»; (2) la mitigación M-2 que empeoraba el resultado; (3) la cifra del 62,5 %
  presentada sin advertir de que la comparación es condicionada (corregido en la revisión de cierre, R-16).

---

## 10. Equipo y contribuciones

| Persona | Rol S14 | Rol S15 | **Rol S16** | Contribución declarada en el backlog |
|---|---|---|---|---|
| **Nauzet** | Scrum Master + Datos | Responsable Técnico | **IA Responsable** | H1, H2, H4, H5, H8 · en S16 **H12** (subgrupos) y **H14** (memoria) |
| **Juanjo** | Responsable Técnico + IA Responsable | Datos | **Scrum Master** | H3, H6, H7, H9, H11 · en S16 **H13** (demostrador) |

* **El trabajo es conjunto.** Los entregables están firmados como **EQUIPO AZUL**; los roles rotan cada sprint y las
  hojas de autoevaluación son reflexión individual, no reparto de autoría. **La única traza por persona en el
  repositorio es la columna `responsable` del registro de S15** (16 filas Nauzet / 9 Juanjo), que indica **quién
  lanzó la prueba**, no quién la diseñó.
* **Convención de commits:** `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`).

---

## 11. Estado de Git y publicación (⏳ pendiente humano)

* **El repositorio del equipo no está publicado.** `git` está instalado pero **sin identidad configurada** y **no hay
  credenciales de GitHub** (`sprint-14/backlog_y_sprints.md` §9).
* **Decisión mantenida desde S14:** **no se inventan autores, fechas ni historial**. Por eso **no hay commits, ni
  etiqueta `v1.0-entrega`, ni prueba en limpio clonando el repositorio**, y esa carencia se declara aquí y en la
  revisión con la rúbrica.
* **Lo que falta exactamente:** configurar la identidad de cada integrante, publicar, hacer los commits de las dos
  personas, crear la etiqueta **antes de las 14:30 del 10/12**, repetir la prueba en limpio en un Colab nuevo y
  entregar la coevaluación confidencial al docente. *(El vídeo de demostración ya está grabado y narrado: ver §7.)*

---

## 12. Registro de experimentos y criterios de aceptación

### 12.1 · Registro

* **`sprint-15/registro.csv` (↩︎ intocable):** 25 filas × 12 columnas, `datos_hash 99e8b7c6`, semilla 42, baseline en
  la fila 1. Referencia histórica de la comparación de modelos.
* **`sprint-16/experimentos/registro_s16.csv` (✅):** **7 filas × 12 columnas**, `id` **26–32**, huella `76967357`
  y semilla 42. Contiene la reproducción del test (fila 26), la medición en ajuste (27), las tres mitigaciones
  descartadas (28–30) y la adoptada (31–32).
  * La fila **26** es la **segunda lectura del test en todo el proyecto** y la **cifra no sesgada** de referencia.
  * La fila **32** es la **tercera lectura** (segunda dentro del sprint) y lleva la **ADVERTENCIA METODOLÓGICA**:
    la regla se diseñó con el análisis de errores del test y su mejora **no está validada de forma independiente**.
* **Fechas:** el registro y `metricas_s16.json` llevan la marca real del sistema, **2026-11-29**, no la fecha de
  entrega (10/12/2026).
* **Coherencia obligatoria:** las mismas cifras en registro ↔ `metricas_s16.json` ↔ cuaderno ↔ model card ↔ memoria
  ↔ este README. Y son las mismas: 7/16 → 10/16, 0 alucinaciones, intervalo [37,5 %, 87,5 %].

### 12.2 · Criterios de aceptación

| Criterio | Umbral | Resultado | Veredicto |
|---|---|---|---|
| Aciertos en test | ≥ 80 % | **62,5 %** (IC 95 %: 37,5–87,5 %), **comparación condicionada** | ⚠️ **NO** |
| Alucinaciones en test | ≤ 10 % | **0,0 %** | ✅ **SÍ** |
| Una sola lectura del test | ideal | 1 en S15 + **2 declaradas** en S16 para el antes/después de una regla ya elegida | ⚠️ desviación **declarada** |
| Métrica por subgrupos | obligatoria | 4 ejes; familia no analizable y declarado | ✅ |
| Mitigación elegida con desarrollo y medida | obligatoria | M-4 neutra en desarrollo (18/24 → 18/24) y medida antes/después | ✅ |
| Demostrador con un comando | obligatorio | HTTP 200 | ✅ |
| Entradas erróneas e incertidumbre | obligatorio | 5 casos + aviso con cifras reales | ✅ |
| `pytest -q` | obligatorio | **29 passed** | ✅ |
| Latencia | — | **0,0298 s** de mediana (p95 0,062 s) | ✅ medida; criterio del cliente no comparable (§6.5) |
| Memoria 10–15 páginas | obligatorio | **12 páginas** | ✅ |
| Vídeo de demostración | estándar | ✅ **`docs/demo.mp4`** narrado en español, 2 min 23 s, con subtítulos externos (no incrustados) | ✅ |
| Repositorio publicado, commits y etiqueta | mínimo | ⏳ no publicado | ⚠️ |
| Prueba en limpio por otra persona | estándar | ⏳ pendiente | ⚠️ |

---

## 13. Evidencias de metodología

* **Backlog, alcance en tres listas, tablero y retrospectiva:** `sprint-14/backlog_y_sprints.md` §2 bis y §2 ter.
* **Banco y métrica de alucinaciones:** `sprint-14/banco_preguntas.csv`, `sprint-14/ficha_proyecto.md` §5.4.
* **25 configuraciones y elección del candidato:** `sprint-15/registro.csv`, `sprint-15/justificacion_candidato.md`.
* **Evaluación, subgrupos y mitigación:** `notebooks/04_evaluacion.ipynb` (18 comprobaciones internas).
* **Riesgos y normativa:** `docs/riesgos_eticos.md` (16 riesgos, R-16 incluido).
* **Registro del sprint:** `sprint-16/experimentos/registro_s16.csv`.
* **Pruebas:** `demostrador/tests/test_logica.py` (`pytest -q`).
* **Vídeo:** `docs/demo.mp4` — demostración real narrada en español (2 min 23 s). Subtítulos aparte, en `subtitulos.srt`.
* **Congelación:** `sprint-16/checklist_congelacion.md` (⚠️ no se sube).
* **Revisión de cierre (interna):** `Auditoria_Cierre_S16/` — dictamen metodológico, informe de latencia,
  revisión con la rúbrica y registro de correcciones.

---

## 14. Créditos y licencia

* **Datos:** MEFPD (Catálogo Nacional de Ofertas y TodoFP) y BOE, consultados el 26/11/2026. **No son del equipo y no
  se relicencian.**
* **Librerías:** `pandas 2.2.2`, `numpy 2.0.0`, `matplotlib 3.9.0`, PyMuPDF 2.1 (S14) · `scikit-learn 1.9.1`,
  `joblib 1.6.0` (S15) · `streamlit 1.40.2`, `jupyter 1.1.1`, `pytest 8.3.4` (S16).
* **Licencia del código del equipo: MIT**, con la salvedad de que los textos oficiales citados conservan las
  condiciones de su fuente y de que **PyMuPDF es AGPL-3.0** (solo lo usa `sprint-14/scripts/01_extraer_catalogo.py`).
* **No se distribuye ningún modelo de lenguaje**: la comparación con `llama3.2` de S15 usaba un Ollama local.

---

## 15. Limitaciones declaradas

1. **El acierto es 62,5 %** (10/16) y el umbral del cliente es 80 %: **no está listo para producción**. Con 16
   preguntas el intervalo es ancho y no permite afirmar significación.
2. **La mejora 7/16 → 10/16 es una comparación condicionada** (§2.3, riesgo R-16): se diseñó con el análisis de
   errores del test y no tiene validación independiente. **No debe presentarse como expectativa de rendimiento.**
3. **No cuenta ni lista** (10 de 40 preguntas). La métrica congelada **no puede acreditar un recuento**: techo
   **30/40 = 75 %**.
4. **No cubre la oferta autonómica**: ni centros, ni plazas, ni notas de corte, ni precios, ni calendario.
5. **No se puede analizar por familia profesional**: 8 familias para 16 preguntas de test. Se explica en la memoria
   §7 qué haría falta (un banco de ≥ 100 preguntas estratificado por familia).
6. **El test se ha leído tres veces** en el proyecto (una en S15 y dos en S16); las dos últimas no eligen nada,
   pero reducen la independencia del conjunto.
7. **La lectura de campos se hace desde el artefacto**, no desde la base SQLite, que no viaja en el paquete. Las 11
   preguntas de campo dan el mismo resultado que el registro de S15.
8. **No se ha reentrenado el modelo**: si cambia el catálogo, hay que rehacer la indexación y volver a evaluar.
9. **La métrica de negocio del tiempo no es comparable** entre S14 y S16 (§6.5); la latencia real ya está medida.
10. **No hay historial de Git ni etiqueta de entrega** (§11), ni prueba en limpio por una persona ajena.
11. **La revisión con la rúbrica es interna y documental**: no la ha hecho una persona ajena al equipo.

---

## 16. Estado de la entrega

### 16.1 · Correcciones aplicadas en esta revisión de cierre

Todas están justificadas en `registro_correcciones.md` de la carpeta de trabajo de la auditoría de cierre (C-01 a
C-19) y **aplicadas** en los ficheros del Sprint 16 (§16.3 indica las que no dependen de nosotros):

| ID | Qué se corrigió | Dónde |
|---|---|---|
| C-01 | El 62,5 % se presenta como **comparación condicionada** y el 43,8 % como referencia no sesgada | este README, `docs/model_card.md`, `docs/memoria_tecnica.pdf` |
| C-02 | Nota metodológica en la fila 32 del registro (y en la 26 como referencia) | `experimentos/registro_s16.csv` |
| C-03 | Alta del riesgo **R-16** | `docs/riesgos_eticos.md` |
| C-04 | **Latencia medida** incorporada (0,0298 s · p95 0,062 s) | README §6.5, model card §1 y §5, memoria §10–§11 |
| C-05 | Explicación de **por qué la familia no es analizable** y qué haría falta | memoria §7 |
| C-06 | La revisión con la rúbrica es **interna**, sin revisor externo | README (revisión), model card §7, memoria §12 |
| C-07 | **Validación independiente** prevista (preguntas nuevas) | README §2.3, memoria §13 |
| C-08 | Nota sobre el alcance de la prueba de privacidad (R-12) | `docs/riesgos_eticos.md` |
| C-10 | Tabla de **pruebas ejecutadas** y de latencia | README §6.6 |
| C-15 | **Fechas reales** (2026-11-29) frente a la de entrega (10/12/2026) | README, registro, memoria, model card, checklist |
| C-16 | Nota de revisión interna en la model card | `docs/model_card.md` |
| C-17 | Coevaluaciones **sin afirmaciones sin respaldo** (borradores firmables) | `entrega_al_docente_NO_SUBIR/` |
| C-18 | Sistema operativo correcto (**Windows 10**) | README §6.1, model card §1 |
| C-19 | Recuento exacto de lecturas del test (**3 en todo el proyecto**) | README, registro, métricas, memoria, riesgos, autoevaluaciones |
| — | **Guion y storyboard del vídeo** creados | Carpeta de trabajo del equipo (no viajan en esta entrega) |

**No aplicadas (y por qué):**

| ID | Por qué no se aplica aquí |
|---|---|
| C-09 (grabar el vídeo) | ✅ **Resuelto**: el vídeo está grabado y narrado en español (`docs/demo.mp4`, 2 min 23 s). Los subtítulos se entregan aparte (`subtitulos.srt`), sin incrustar en la imagen |
| C-11 (mostrar latencia en la app) | Opcional y no exigido; requeriría tocar `demostrador/app.py` |
| C-12 / C-13 (publicar, commits, etiqueta, prueba externa) | **Tarea humana**: identidad de Git, credenciales y una persona ajena |
| C-14 (`requirements.txt` de la raíz) | Ese fichero es **de S14** y está en la raíz del repositorio, fuera de `sprint-16/`; no se toca. Para S16 se usa `demostrador/requirements.txt` (§6.2) |

### 16.2 · Pendientes que exigen intervención humana

| # | Pendiente | Quién | Por qué no se puede automatizar |
|---|---|---|---|
| 1 | ~~**Grabar `demo.mp4`**~~ ✅ **hecho**: `docs/demo.mp4` (narrado en español, 2 min 23 s, subtítulos aparte) | EQUIPO AZUL | — |
| 2 | **Publicar el repositorio** con la cuenta de cada integrante | EQUIPO AZUL | Necesita identidad de Git y credenciales propias |
| 3 | **Commits de las dos personas y etiqueta `v1.0-entrega`** antes de las 14:30 | EQUIPO AZUL | Un historial inventado sería una evidencia falsa |
| 4 | **Prueba en limpio por una persona ajena** en un Colab nuevo | Persona externa al equipo | Requiere a alguien que no sea del equipo y, antes, el repositorio publicado |
| 5 | **Firmar y entregar la coevaluación confidencial** al docente | Cada integrante | Es un juicio personal y confidencial: **no puede firmarlo otra persona** |
| 6 | **Firmar el checklist de congelación** y la revisión con la rúbrica | EQUIPO AZUL | Requiere la firma de la persona que verifica |
| 7 | **Validación independiente** de la mejora (preguntas nuevas) | EQUIPO AZUL / S17 | Fuera del alcance de este sprint |

### 16.3 · Resumen honesto

* **Terminado y comprobado:** evaluación, subgrupos, mitigación medida, demostrador, pruebas, riesgos, model card,
  memoria, registro, autoevaluaciones, latencia medida, **vídeo de demostración narrado (`docs/demo.mp4`)** y
  **presentación del proyecto (`docs/presentacion_proyecto_S16.pdf`)**.
* **Pendiente:** **publicar el repositorio con commits y etiqueta**, la **prueba en limpio ajena**, **firmar y
  entregar** la coevaluación y el checklist, y la **validación independiente** de la mejora.
* **Por eso el Sprint 16 no se declara cerrado ni la entrega publicada en este documento.**

---

## Revisión con la rúbrica (Sprint 16)

> **Quién revisa y con qué límites.** Esta revisión la ha hecho el **EQUIPO AZUL** de forma **interna y documental**
> (auditoría de cierre: `../Auditoria_Cierre_S16/revision_rubrica.md`). **No la ha hecho una persona ajena al
> equipo** y **no se simula** que la haya habido: la prueba en limpio externa sigue pendiente (§16.2). Cada nivel se
> apoya en un hecho comprobado o en un fichero; lo que no se ha podido comprobar, se dice.

| Criterio | Nivel (1–4) | Prueba (hecho comprobado) |
|---|---|---|
| **Corrección técnica** | **4, con salvedad declarada** | Cuaderno ejecutado (38 celdas, 23,1 s, 0 errores) que **reproduce el test de S15 al dígito** (7/16 y los mismos 9 fallos); métrica por subgrupo en 4 ejes; **mitigación elegida con desarrollo** (18/24 → 18/24) y **medida antes/después** (7/16 → 10/16); análisis de los 9 fallos con causa; demostrador que rechaza entradas erróneas; `pytest -q` en verde (29); latencia medida. Extras: **intervalos de incertidumbre** y **comparación de dos mitigaciones** (M-2 frente a M-4). **Salvedad:** esa mejora es una **comparación condicionada** (§2.3, R-16) sin validación independiente; si el docente considera que la independencia forma parte del criterio, el nivel aplicable es **3** |
| **Reproducibilidad** | **2** | Comandos exactos, versión de Python, versiones fijas, tiempo de reproducción, estructura de carpetas, comando único de la demo y `sha256` de las dos entradas; ejecución correcta en carpeta limpia. **No llega a 3** porque faltan los **commits de las dos personas**, la **etiqueta `v1.0-entrega`** y la **prueba en limpio ajena**: el repositorio no está publicado |
| **Análisis y comunicación al cliente** | **4** | Memoria de 12 páginas con **resumen ejecutivo**, 4 figuras con **título-conclusión**, referencias y **cifras idénticas en cinco documentos**; el 62,5 % va acompañado de la advertencia metodológica **también en la portada**; recomendaciones priorizadas con lo que **no** debe hacerse; el demostrador comunica la incertidumbre con cifras reales |
| **IA responsable** | **4** | Registro de **16 riesgos** con estado y evidencia, **R-16** incluido; RGPD/AI Act justificados; colisión de identificadores resuelta; mitigación medida; límites y usos no permitidos en la model card; supervisión y transparencia; uso de IA declarado; **tres fallos propios contados** con la decisión tomada; y se aclara que la revisión es **interna** |

**Lo primero que mejoraríamos (S17):** **validar la mejora con preguntas nuevas**, cubrir el **subtipo «dame el código
oficial» en desarrollo** —hoy sus cuatro preguntas están todas en test—, construir un **lector que sepa contar y
listar** y **redefinir la métrica** para que pueda acreditarlos. Eso, y no otro algoritmo, es lo que separa 10/16 de
los 12/16 posibles sin tocar el recuperador.

**Lo que falló y se corrigió:** (1) la curva del umbral usaba el resultado final de cada pregunta en lugar de «qué
pasaría si contestara» y dibujaba una meseta falsa; (2) el cuaderno afirmaba que la mitigación no degradaba nada
**antes** de comprobarlo; (3) el 62,5 % se presentaba como una mejora sin advertir de que la comparación es
condicionada; (4) los borradores de coevaluación contenían una anécdota con fecha que ningún fichero respaldaba; (5)
el recuento de lecturas del test estaba mal (decía dos; son tres en todo el proyecto). Todo está corregido y
registrado en `../Auditoria_Cierre_S16/registro_correcciones.md`.
