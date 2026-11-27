# Documento de entrega · Sprint 14 · Asistente de FP

**Equipo:** AZUL (Nauzet, Juanjo) · **Curso:** IFCD107 · Especialista en IA
**Brief:** 3 · Asistente FP · **Sprint:** 14 · **Estado:** cerrado, pendiente del visto bueno del docente
**Fecha de cierre:** 2026-11-27

> Este documento consolida el Sprint 14. **No repite** las instrucciones de instalación (están en el
> `README.md` de la raíz) ni los datos completos (están en los artefactos que se citan). Su función es
> explicar *qué se ha construido, cómo se ha verificado y qué queda pendiente*.

---

## 1 · Resumen ejecutivo

El Sprint 14 pedía resolver el problema de los **datos** de un asistente sobre Formación Profesional.
El resultado es una **base de datos oficial, verificable y trazable** del catálogo estatal de FP que
cubre los Grados D y E completos, con un punto de partida medido (baseline) y un banco de preguntas
para comparar los modelos futuros.

| Indicador | Valor |
|---|---|
| Enseñanzas catalogadas | **223** (185 de Grado D + 38 de Grado E) |
| Cobertura frente al catálogo oficial | **100 %** (223/223 códigos del MEFPD) |
| Datos de calidad | `integrity_check` ok · 0 violaciones de clave foránea · 0 duplicados · 0 títulos sin módulos |
| Baseline | **17/24 (70,8 %)** en desarrollo · **9/16 (56,2 %)** en test |
| Umbral fijado antes de medir | 80 % — **no alcanzado** |

**Situación:** la base de datos está aprobada por el cliente; el baseline es el punto de partida que
deben superar los modelos de S15.

---

## 2 · Descripción del proyecto y pregunta de negocio

**Qué es:** un asistente que responde en lenguaje natural sobre la Formación Profesional oficial
española, devolviendo el título, sus requisitos de acceso, sus salidas profesionales y el enlace para
verificarlo en la fuente oficial.

**Pregunta de negocio:** *¿podemos ofrecer una única consulta en lenguaje natural que devuelva el
título oficial de FP, sus requisitos de acceso y sus salidas profesionales, para que una persona que
quiere estudiar FP decida sin cruzar a mano el catálogo del Ministerio, TodoFP y el BOE?*

**Problema que resuelve:** hoy esa consulta exige abrir tres fuentes con formatos distintos y sin
relación entre ellas (un PDF de catálogo, fichas HTML y reales decretos). El asistente las unifica y,
sobre todo, **enlaza cada dato con su origen** para que se pueda comprobar.

**Decisiones:** en `ficha_proyecto.md` (pregunta, cliente, métricas, modelos previstos, riesgos).

---

## 3 · Objetivos y alcance

### 3.1 · Objetivo del Sprint 14

Tener la base de datos oficial de grados D y E verificada, con el inventario de campos aprobado y un
baseline con métrica medida sobre un conjunto de test.

### 3.2 · Dentro del alcance

| Incluido | Detalle |
|---|---|
| Grado D · nivel 1 (Básico) | 28 títulos |
| Grado D · nivel 2 (Medio) | 64 títulos |
| Grado D · nivel 3 (Superior) | 93 títulos |
| Grado E · nivel 2 (acceso desde GM) | 9 cursos de especialización |
| Grado E · nivel 3 (acceso desde GS) | 29 cursos de especialización |
| Relaciones | título–módulo, título–familia, ciclo → curso de especialización, continuación de estudios |
| Normativa | reales decretos con enlace, título, número y fecha |

### 3.3 · Fuera del alcance (exclusiones declaradas)

- **Grado A** (microacreditaciones), **Grado B** (certificados de competencia) y **Grado C**
  (certificados profesionales). Verificado: **0 registros** de estos grados.
- **Oferta por comunidad autónoma** y centros que imparten cada título: el catálogo es **estatal**.
- **Horas por módulo** y **formación en empresa** como dato de respuesta: cobertura insuficiente
  (ver §9).
- Títulos LOGSE históricos: se usan solo para verificar 5 títulos con código antiguo, no como oferta nueva.

---

## 4 · Fuentes y tratamiento de datos

### 4.1 · Las cuatro fuentes oficiales

| ID | Fuente | Organismo | Qué aporta |
|---|---|---|---|
| F1 | Catálogo de ofertas formativas de grado D y E (ed. 2026) · API del Catálogo Nacional de Ofertas | MEFPD · Secretaría General de FP | Inventario oficial: código, denominación, familia y nivel |
| F2 | Fichas de cada título | MEFPD · TodoFP | Duración, requisitos, módulos, perfiles, enlaces normativos |
| F3 | Reales decretos de establecimiento | BOE | Código de módulo, duración del ciclo, título y fecha de la norma |
| F4 | Títulos LOGSE | MEFPD · TodoFP | Verificación de 5 títulos con código antiguo (fuera de alcance como oferta nueva) |

### 4.2 · Tratamiento

1. **Descarga** reanudable y conservación **sin modificar** de los originales
   (`descargar_datos.py` → `datos/original/`): 238 fichas de TodoFP, 361 reales decretos y 3 catálogos PDF.
2. **Extracción** a CSV/JSON intermedios (`scripts/01` a `scripts/03` → `datos/procesados/`).
3. **Carga** en SQLite (`scripts/04` → `datos/db/asistente_fp.sqlite`).
4. **Validación** con comprobaciones automáticas (`scripts/05` y `scripts/08`).

Cada paso es reproducible y deja rastro. Licencias y atribución en `plan_datos_licencias.md` §1 y §7.

**No hay datos personales** en ninguna de las cuatro fuentes.

---

## 5 · Arquitectura y estructura

```
Solucion_S14_FP_OK/
├── README.md                  # puerta de entrada: qué es y cómo ejecutarlo
├── requirements.txt           # versiones fijas
├── .gitignore
└── sprint-14/
    ├── ficha_proyecto.md      # definición del proyecto (1 página)
    ├── plan_datos_licencias.md# fuentes, variables, calidad, linaje, privacidad
    ├── 01_eda.ipynb           # análisis y calidad del dato
    ├── 02_baseline.ipynb      # métrica, banco de preguntas y baseline
    ├── backlog_y_sprints.md   # Scrum completo
    ├── riesgos_eticos.md      # plan ético y registro de riesgos
    ├── autoevaluacion_*.md    # una por persona
    ├── entrega_sprint14.md    # este documento
    ├── descargar_datos.py     # descarga de las fuentes oficiales
    ├── scripts/               # pipeline 01-08
    ├── informes/              # informe de calidad e inventario de campos
    └── datos/
        ├── original/          # fuentes sin modificar
        ├── procesados/        # CSV/JSON intermedios
        └── db/                # asistente_fp.sqlite (+ copias de seguridad)
```

**Modelo relacional:** 10 tablas con claves primarias, claves foráneas, integridad referencial,
6 índices y trazabilidad de fuentes en cada registro.

---

## 6 · Base de datos y calidad de los datos

### 6.1 · Contenido

| Entidad | Registros |
|---|---|
| Enseñanzas | 223 |
| Familias profesionales | 27 |
| Módulos | 1 586 |
| Relaciones título–módulo | 3 053 |
| Requisitos de acceso | 2 501 (2 220 generales + 281 concretos) |
| Relaciones de acceso a especializaciones | 281 (38/38 cursos cubiertos) |
| Relaciones título–familia | 232 (223 principales + 9 adicionales) |
| Continuación de estudios | 1 345 líneas en 220 títulos |
| Normas | 200 |
| Fuentes documentadas | 4 |

### 6.2 · Comprobaciones superadas

| Comprobación | Resultado |
|---|---|
| `PRAGMA integrity_check` | ok |
| Violaciones de clave foránea | 0 |
| Códigos oficiales repetidos | 0 |
| Relaciones duplicadas | 0 |
| Títulos sin módulos | 0 |
| Módulos huérfanos | 0 |
| Registros de grados A/B/C o certificados | 0 |
| Cobertura frente al catálogo oficial | 100 % (223/223) |
| Normas que mostrarían una URL como título | 0 de 200 |

Reproducible con `python sprint-14/scripts/08_control_calidad.py`.

### 6.3 · Correcciones aplicadas durante el sprint

El sprint incluyó una auditoría del cliente que destapó defectos reales, todos corregidos y
verificados con un diff contra la copia de seguridad previa:

| Defecto | Alcance | Corrección |
|---|---|---|
| Título de FP Básica apuntando a la ficha de Grado Medio | 1 registro | Emparejamiento consciente del nivel |
| Módulos no capturados (nombres sin punto final) | 78 títulos | Parser corregido: 1 506 → 1 586 módulos |
| Frase del sector mezclada con los puestos | 202 títulos | Campo `descripcion_sector` |
| Coletilla administrativa en la competencia | 7 cursos | Filtro en la extracción |
| Códigos de módulo duplicados por grafía | 4 códigos | Unificación conservando ambas grafías |
| `titulo` de normativa con URL en vez de título | 166 de 200 normas | Título, número y fecha desde el `<title>` del BOE |
| Módulos de una ficha LOGSE dentro de un título LOE | 1 título | Fichas LOGSE sin respaldo por URL |

Detalle en `backlog_y_sprints.md` §3.9 (tareas T14-23 a T14-30).

---

## 7 · Análisis exploratorio (EDA)

`01_eda.ipynb` — 13 celdas de código, 5 gráficos, ejecución sin errores.

**Qué se analiza:** descripción del conjunto, distribución por grado y nivel, distribución por familia,
duración, módulos, completitud por campo con su denominador, calidad (duplicados, integridad,
duraciones extremas), cobertura de fuentes y huella SHA-256, relaciones de acceso a especializaciones y
continuación de estudios. Cierra con el informe de calidad.

**Hallazgos principales:**

1. **Fuerte desequilibrio por familia:** de 2 títulos (Industrias Extractivas) a 22 (Transporte y
   Mantenimiento de Vehículos).
2. **Dos huecos de cobertura relevantes:** `modulos.horas` al 2,1 % y `modulos.codigo` al 65,9 %.
3. **Catálogo estatal:** no incluye la oferta de cada comunidad autónoma ni los centros.
4. **9 títulos ofertados en dos familias** (se modela como relación N:M, no como duplicado).

---

## 8 · Baseline y evaluación

`02_baseline.ipynb` — métrica y partición **congeladas antes** de medir.

| Concepto | Valor |
|---|---|
| Métrica técnica | `aciertos/40` (aciertos sobre banco fijo de preguntas) |
| Umbral de éxito | 80 % (32/40) |
| Partición | 24 desarrollo / 16 test |
| Modelo | Recuperador léxico determinista (sin entrenamiento) |
| **Resultado en desarrollo** | **17/24 (70,8 %)** |
| **Resultado en test** | **9/16 (56,2 %)** |
| ¿Alcanza el umbral? | **No** |

**Por qué no hay Machine Learning todavía:** el problema es de *recuperación de información sobre un
catálogo cerrado*, no de predicción; no existe una variable objetivo que estimar. Inventar una
clasificación artificial habría sido engañoso.

**Diagnóstico de los errores** (documentado en el cuaderno): palabras meta que diluyen la consulta,
relaciones de acceso que exigen invertir una relación de la base de datos, y un test que resultó más
difícil que el desarrollo por el reparto aleatorio.

**Lectura honesta:** el baseline **no** alcanza el objetivo. Su función es fijar el punto de partida
que los modelos de S15 deben superar; una referencia fácil de batir no serviría de nada.

---

## 9 · Riesgos, ética y limitaciones

### 9.1 · Riesgos principales

`riesgos_eticos.md` registra **7 riesgos** con probabilidad × impacto, medida, responsable y evaluación.
Los cuatro de nivel alto son:

| ID | Riesgo | Nivel | Medida |
|---|---|---|---|
| R-01 | El asistente inventa un título, un requisito o una norma | 6 alto | Responder solo con registros de la base y citar la fuente; «no consta» si no hay dato |
| R-02 | Requisito de acceso incompleto o desactualizado | 6 alto | Mostrar el texto literal y enlazar a ficha y BOE |
| R-04 | Cobertura incompleta presentada como completa | 6 alto | **Mitigado y evaluado**: declarar cobertura por campo; 0 de 200 normas mostrarían una URL |
| R-05 | Confundir el catálogo estatal con la oferta autonómica | 6 alto | Declarar el alcance en cada respuesta |

**Clasificación AI Act:** riesgo **limitado** (obligaciones de transparencia). **Datos personales: no.**
**Usos prohibidos:** admisiones, baremos o cualquier decisión sobre personas.

### 9.2 · Limitaciones declaradas

| Limitación | Dato |
|---|---|
| Horas por módulo | Cobertura del **2,1 %** — excluido de las respuestas |
| Código de módulo | **65,9 %** — se muestra solo cuando existe |
| Títulos sin listado de puestos | **4** (su ficha solo publica el párrafo del sector, que se conserva) |
| Normas sin título legible | **13 de 200** — se muestran como «Norma oficial» con enlace |
| Títulos sin continuación de estudios | **3** — ausencia real de la fuente |
| Formación en empresa | Campo no fiable: no se interpreta como ausencia real |
| Alcance geográfico | Catálogo **estatal**, no oferta autonómica |

---

## 10 · Resultados del Sprint 14

| Objetivo | Resultado |
|---|---|
| Base de datos oficial y completa de grados D y E | ✅ 223 títulos · cobertura 100 % |
| Inventario de campos aprobado por el cliente | ✅ 65 campos en grupos A / B / C |
| EDA con informe de calidad | ✅ `01_eda.ipynb` |
| Baseline con métrica medida | ✅ 17/24 · 9/16 (por debajo del umbral) |
| Backlog y objetivos por sprint | ✅ 15 historias · 36 tareas |
| Registro de riesgos éticos | ✅ 7 riesgos |
| README, `requirements.txt` y documentación | ✅ |
| Autoevaluaciones individuales | ✅ una por persona |
| Repositorio con commits de ambas personas | ❌ **pendiente** (ver §14) |
| Visto bueno del docente | ⏳ **pendiente externo** |

---

## 11 · Retrospectiva

| Qué fue bien | Qué mejorar | Acción acordada |
|---|---|---|
| Encontrar la API del Catálogo Nacional de Ofertas permitió pasar de 214 a 223 títulos | Se aceptaron cifras con denominadores distintos | **Toda cifra lleva su denominador explícito** |
| Trazabilidad completa: cada título y cada norma con su enlace | El parser descartaba módulos en silencio y se detectó tras la entrega | **Comparar cada extracción contra la fuente en la misma iteración** |
| El control automático permitió corregir sin romper nada | Se aceptaron coberturas sin comprobar el contenido (el campo `titulo` tenía URLs) | **Comprobar el contenido, no solo que el campo esté relleno** |
| El baseline se midió con métrica congelada | El reparto aleatorio dejó un test más difícil | **Estratificar la partición por tipo de pregunta** en S15 |

---

## 12 · Trabajo previsto para Sprint 15

No iniciado. Nada de esta lista se ha empezado.

| ID | Trabajo | Criterio de éxito |
|---|---|---|
| H9 | TF-IDF + similitud coseno | Superar **9/16 (56,2 %)** en test con la partición congelada |
| H10 | Embeddings semánticos | Métrica comparada con H9 y coste de cómputo anotado |
| H11 | LLM con RAG anidado en la base de datos | Toda respuesta cita la fuente; «no consta» sin dato |
| T15-01 | Estratificar la partición del banco por tipo | Test con la misma composición que desarrollo |
| T15-02 | Analizar errores del baseline por tipo | Informe con las 3 causas y su mitigación |
| T15-03 | Ampliar el banco a ≥ 60 preguntas | Partición recalculada **antes** de medir |

**Referencia a batir:** 9/16 (56,2 %) en test, misma partición y misma métrica.

---

## 13 · Instalación y ejecución

Están en el **`README.md` de la raíz** (§4), para no duplicarlas aquí. Resumen:

```bash
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
python sprint-14/descargar_datos.py          # ~10 min la primera vez
python sprint-14/scripts/01_extraer_catalogo.py
python sprint-14/scripts/02_extraer_todofp.py
python sprint-14/scripts/03_extraer_boe.py
python sprint-14/scripts/04_construir_db.py
python sprint-14/scripts/05_validar_db.py
python sprint-14/scripts/08_control_calidad.py
```

Después, ejecutar `sprint-14/01_eda.ipynb` y `sprint-14/02_baseline.ipynb` en orden.
La base de datos ya construida está en `sprint-14/datos/db/asistente_fp.sqlite`, así que los cuadernos
funcionan sin repetir la descarga.

---

## 14 · Publicación en GitHub

**Estado:** el repositorio **no está inicializado**. `git` está disponible en la máquina, pero **no hay
identidad configurada**, y no se ha creado ningún commit: un historial con autores o fechas inventadas
sería una evidencia falsa.

**Procedimiento para publicarlo (lo ejecuta el equipo):**

```bash
# 1. Cada persona configura su identidad en su máquina
git config --global user.name  "Nombre Apellido"
git config --global user.email "correo@ejemplo.com"

# 2. Crear el repositorio local en esta carpeta
cd Solucion_S14_FP_OK
git init
git add .
git status              # revisar que NO aparecen copias de seguridad ni .venv

# 3. Primer commit (que lo haga una persona; el resto añade los suyos)
git commit -m "data: catalogo oficial de FP grados D y E verificado"

# 4. Conectar con el repositorio remoto del equipo y publicar
git remote add origin https://github.com/<organizacion>/ifcd107-equipo-azul.git
git branch -M main
git push -u origin main
```

**Qué se versiona y qué no:** el `.gitignore` de la raíz excluye entornos virtuales, cachés de Python y
Jupyter, ficheros temporales, credenciales y **las copias de seguridad de la base de datos**
(`asistente_fp_backup_*.sqlite`). Sí se versiona la base de datos definitiva `asistente_fp.sqlite`.

**Convención de commits:** `tipo: descripción` con `feat:`, `fix:`, `docs:`, `data:`, `exp:`.
**Todas las personas deben tener commits propios** (requisito de la rúbrica).

> No se ha publicado nada en GitHub. Hace falta autorización expresa y el repositorio remoto del equipo.

---

## 15 · Entregables y estado

| Entregable | Ubicación | Estado |
|---|---|---|
| `ficha_proyecto.md` | `sprint-14/` | ✅ (GO del docente pendiente) |
| `plan_datos_licencias.md` | `sprint-14/` | ✅ |
| `01_eda.ipynb` | `sprint-14/` | ✅ ejecuta sin errores |
| `02_baseline.ipynb` | `sprint-14/` | ✅ ejecuta sin errores |
| `backlog_y_sprints.md` | `sprint-14/` | ✅ |
| `riesgos_eticos.md` | `sprint-14/` | ✅ |
| `autoevaluacion_nauzet.md` | `sprint-14/` | ✅ (apartados personales en borrador) |
| `autoevaluacion_juanjo.md` | `sprint-14/` | ✅ (apartados personales en borrador) |
| `README.md` | raíz | ✅ |
| `requirements.txt` | raíz | ✅ |
| Base de datos | `sprint-14/datos/db/` | ✅ aprobada |
| Scripts del pipeline | `sprint-14/scripts/` | ✅ 8 scripts |
| Datos originales | `sprint-14/datos/original/` | ✅ conservados |
| Informes | `sprint-14/informes/` | ✅ |

---

## 16 · Aprobaciones pendientes

| Aprobación | Quién | Estado |
|---|---|---|
| **Visto bueno del docente (GO / NO-GO)** | El docente | ⏳ **Pendiente externo**. No se ha inventado ni marcado como concedido |
| Confirmación de los apartados personales de las autoevaluaciones | Nauzet y Juanjo | ⏳ Pendiente de validación por cada integrante |
| Publicación del repositorio y commits | El equipo | ⏳ Pendiente (ver §14) |
