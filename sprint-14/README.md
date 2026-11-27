# Asistente de FP · Equipo AZUL

**Brief:** 3 · Asistente FP (Orientación sobre ciclos)  
**Curso:** IFCD107 · Especialista en IA  
**Defensa:** 14 de diciembre de 2026 (Sprint 17 · ensayo general el 11/12)  

> Un compañero de otro equipo debe poder ejecutar el proyecto solo con este `README.md`. Los apartados marcados con `[S15]` o `[S16]` se completan en los sprints correspondientes.

---

## 1. El problema en 3 líneas

* **Pregunta de negocio:** ¿Podemos ofrecer un asistente conversacional que responda **con cita a fuente oficial** a preguntas en lenguaje natural sobre los títulos oficiales de FP, sus requisitos de acceso y sus salidas profesionales, sin recomendar ni decidir por la persona usuaria y sin que tenga que cruzar manualmente el catálogo del MEFPD, TodoFP y el BOE?
* **Decisión que apoya y para quién:** Ayuda a personas interesadas en estudiar FP, orientadores y familias a consultar información verificada sobre ciclos formativos y cursos de especialización, y a comprobar si cumplen los requisitos de acceso. Actualmente exige revisar tres fuentes distintas y sin enlace directo entre ellas.
* **Métrica de éxito:**
  * **Negocio:** Pasar de 3 fuentes manuales a 1 consulta con citas y reducir el tiempo medio de búsqueda un 30 %: **de `[X,X]` a `[Y,Y]` minutos** (70 % de la media medida sobre consultas tipo).
  * **Técnica (aciertos):** Aciertos sobre un banco fijo de al menos 40 preguntas (`≥ 80 %` como umbral objetivo). Baseline actual: **56,2 % en test (9/16)** y **70,8 % en validación (17/24)**.
  * **Técnica (alucinaciones y sin fuente):** Porcentaje de respuestas sin fuente verificable o con datos inventados **≤ `[X]` %** (incluyendo detección correcta de las 8 preguntas sin respuesta en los datos —donde debe responder *«no consta»*— y las 4 preguntas trampa).

---

## 2. Resultados en una tabla

| Modelo / Configuración | Aciertos (Validación) | Aciertos (Test) | Sin fuente / Alucinación | Tiempo / consulta | Notas |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Baseline léxico** (determinista, sin modelo) | 17/24 = **70,8 %** | 9/16 = **56,2 %** | `[X]` % | `< 1 s` | Punto de partida a batir. No alcanza el umbral del 80 %. |
| **Configuración 1 · TF-IDF + coseno** | `[S15]` | `[S15]` | `[S15]` | — | Pendiente (S15: 1–3/12) |
| **Configuración 2 · Embeddings + búsqueda vectorial** | `[S15]` | `[S15]` | `[S15]` | — | Pendiente (S15: 1–3/12) |
| **Candidato final · RAG con citas a fuente oficial** | `[S15]` | `[S15]` | `[S15]` | — | Pendiente (S15: 1–3/12) |

El detalle del baseline y el diagnóstico de errores están en `sprint-14/02_baseline.ipynb` (secciones 6–8).

---

## 3. Estructura del repositorio

```text
.                              # raíz del repositorio del equipo
├── README.md                  # este archivo (puerta de entrada y guía reproducible)
├── requirements.txt           # dependencias con versiones fijas
├── .gitignore                 # excluye .venv, cachés y copias de seguridad de BD
└── sprint-14/                 # definición, datos, EDA y baseline (26–30/11)
    ├── entrega_sprint14.md    # documento de entrega: resultados, límites y pendientes
    ├── ficha_proyecto.md      # ficha corregida tras dictamen del 26/11
    ├── plan_datos_licencias.md
    ├── 01_eda.ipynb
    ├── 02_baseline.ipynb
    ├── backlog_y_sprints.md
    ├── riesgos_eticos.md
    ├── autoevaluacion_nauzet.md
    ├── autoevaluacion_juanjo.md
    ├── descargar_datos.py     # descarga reanudable de las fuentes oficiales
    ├── scripts/               # pipeline: catálogo → TodoFP → BOE → BD → control
    │   ├── 01_extraer_catalogo.py
    │   ├── 02_extraer_todofp.py
    │   ├── 03_extraer_boe.py
    │   ├── 04_construir_db.py
    │   ├── 05_validar_db.py
    │   ├── 06_inventario_campos.py
    │   ├── 07_informe_calidad.py
    │   └── 08_control_calidad.py
    ├── informes/              # informe de calidad e inventario de campos
    └── datos/
        ├── original/          # fuentes descargadas, sin modificar
        ├── procesados/        # CSV y JSON intermedios
        └── db/                # asistente_fp.sqlite (+ copias no versionadas)
```

* Cada carpeta `sprint-NN/` incluye una hoja `autoevaluacion_nombre.md` y coevaluación por integrante.
* El resumen del estado final y limitaciones del sprint está en `sprint-14/entrega_sprint14.md`.

---

## 4. Cómo reproducirlo (pasos exactos)

**Requisitos:** Python `3.12.4` · probado en Windows 11 · GPU: no necesaria.

### Paso 1: Clonar y preparar el entorno

```bash
git clone [URL-DEL-REPOSITORIO]
cd [CARPETA-DEL-REPOSITORIO]
python -m venv .venv
.venv\Scripts\activate                # En Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

### Paso 2: Descargar datos y construir la base de datos

```bash
# 1) Descargar las fuentes oficiales (reanudable; tarda ~10 min la primera vez)
python sprint-14/descargar_datos.py

# 2) Construir la base de datos SQLite desde los archivos originales
python sprint-14/scripts/01_extraer_catalogo.py
python sprint-14/scripts/02_extraer_todofp.py
python sprint-14/scripts/03_extraer_boe.py
python sprint-14/scripts/04_construir_db.py

# 3) Verificar integridad (debe finalizar con: «TODAS LAS COMPROBACIONES SUPERADAS»)
python sprint-14/scripts/05_validar_db.py
python sprint-14/scripts/08_control_calidad.py
```

### Paso 3: Ejecutar los cuadernos

Ejecutar en orden:
1. `sprint-14/01_eda.ipynb`
2. `sprint-14/02_baseline.ipynb`

* **Tiempo total estimado:** ~15 minutos (10 min de descarga + 5 min de procesamiento y ejecución).
* **Semilla fija:** `SEMILLA = 42` (definida en la primera celda de cada cuaderno).
* **Ejecución rápida sin descarga:** La base de datos preconstruida está incluida en `sprint-14/datos/db/asistente_fp.sqlite`, por lo que los cuadernos pueden ejecutarse directamente sin repetir la descarga.

---

## 5. Cómo lanzar el demostrador

`[S16 — pendiente de implementar tras congelar el candidato en S15]`

* **Plan A:** Interfaz ligera en Streamlit conectada a `asistente_fp.sqlite` y al pipeline RAG con citas explícitas a TodoFP/BOE. Se documentará el comando exacto aquí en S16 (4–10/12).
* **Plan B (respaldo para defensa):** Vídeo grabado de 90 segundos mostrando consultas reales (directas, multisource, sin respuesta y trampa).

---

## 6. Datos y licencias

| Conjunto | Fuente | Licencia | ¿Incluido en el repo? |
| :--- | :--- | :--- | :--- |
| Catálogo de ofertas formativas Grado D (ed. 2026) | API Catálogo Nacional de Ofertas (MEFPD) | Reutilización con cita de la fuente | Sí (`datos/original/catalogo_oficial/`) |
| Catálogo de ofertas formativas Grado E (ed. 2026) | API Catálogo Nacional de Ofertas (MEFPD) | Reutilización con cita de la fuente | Sí (`datos/original/catalogo_oficial/`) |
| Fichas oficiales de cada título | TodoFP (MEFPD) | Reutilización con cita de la fuente | Sí (`datos/original/todofp_html/`, 238 páginas) |
| Reales decretos de establecimiento | BOE | Reutilización con cita (datos abiertos) | Sí (`datos/original/boe_html/`, 361 páginas) |

* **Datos personales:** Confirmado que **no existen datos personales** ni sensibles en ninguna tabla ni archivo del repositorio.
* **Detalle y URLs:** La trazabilidad completa y el texto de licencia de cada fuente están documentados en `sprint-14/plan_datos_licencias.md`.

---

## 7. IA responsable (resumen)

* **Clasificación de riesgo (AI Act):** **Riesgo limitado** (obligaciones de transparencia: sistema conversacional que informa a personas). Sin datos personales.
* **Principales riesgos y medidas de mitigación** (detalle completo en `sprint-14/riesgos_eticos.md`):
  * **R-01 (Invención de títulos o normas):** El asistente responde únicamente a partir de registros recuperados de la base de datos y adjunta el enlace oficial de TodoFP/BOE; si no hay respaldo, responde *«no consta»*.
  * **R-02 (Requisitos de acceso incompletos):** Se muestra el texto literal del requisito oficial y se enlaza a la ficha y al Real Decreto correspondiente.
  * **R-03 (Uso indebido como recomendador vinculante):** El sistema informa sobre opciones y requisitos sin decidir ni baremar qué debe estudiar cada persona.
  * **R-04 (Consultas engañosas o premisas falsas):** Validación frente a un subconjunto de preguntas trampa para detectar premisas inexistentes en la normativa estatal.
  * **R-05 (Confusión entre catálogo estatal y oferta autonómica/centros):** Declaración explícita del alcance estatal en cada respuesta.
* **Limitaciones y usos no permitidos:** Cubre únicamente el **catálogo estatal** (Grados D y E); no incluye oferta por comunidad autónoma, plazas ni centros educativos. No debe emplearse para resolver procesos de admisión. Las horas por módulo no se muestran (cobertura actual del 2,1 %).
* **Uso de IA en el desarrollo y verificación humana:** Se utilizó IA como apoyo para redactar scripts de extracción y revisar la estructura documental. **Comprobado manualmente:** descarga e inspección directa de las fuentes oficiales (catálogo MEFPD, fichas TodoFP y reales decretos del BOE); obtención de todas las métricas mediante consultas SQL verificables; detección y corrección manual de dos errores previos (incorporación de 9 cursos de especialización ausentes y corrección de un enlace erróneo de FP Básica que apuntaba a Grado Medio).

---

## 8. Equipo, planificación y contribuciones

| Persona | Rol S14 (26–30/11) | Rol S15 (1–3/12) | Rol S16 (4–10/12) | Contribución principal |
| :--- | :--- | :--- | :--- | :--- |
| **Nauzet** | Scrum Master + Datos | Responsable Técnico | IA Responsable | Corpus oficial, EDA, calidad del dato, banco de preguntas |
| **Juanjo** | Responsable Técnico + IA Responsable | Datos | Scrum Master | Base de datos SQLite, trazabilidad, baseline, registro de riesgos |

* **Hoja de ruta de sprints:**
  * **S14 (26–30/11):** Repositorio, datos, plan de licencias, banco de 40 preguntas con umbral de alucinación, EDA y baseline.
  * **S15 (1–3/12):** Embeddings, búsqueda vectorial y comparación de al menos 3 configuraciones RAG.
  * **S16 (4–10/12 · congelación 10/12 a las 14:30):** Evaluación final (aciertos, sin fuente y alucinaciones), análisis de errores, demostrador con citas y memoria.
  * **S17 (11 y 14/12):** Ensayo general (11/12) y defensa (14/12).
* **Convención de commits:** `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`). Ambos integrantes mantienen commits propios verificables en el historial de Git.

---

## 9. Evidencias de metodología

* **Backlog, alcance («entra seguro»), tablero y retrospectiva:** `sprint-14/backlog_y_sprints.md`
* **Registro de riesgos éticos y legales:** `sprint-14/riesgos_eticos.md`
* **Validación reproducible del dato:** `sprint-14/scripts/05_validar_db.py` y `sprint-14/scripts/08_control_calidad.py`
* **Informes generados desde la BD:** `sprint-14/informes/`
* **Entrega consolidada del sprint:** `sprint-14/entrega_sprint14.md`

---

## 10. Créditos y licencia del código

* **Datos:** MEFPD (Catálogo Nacional de Ofertas y TodoFP) y BOE, consultados el 26/11/2026.
* **Librerías principales:** `pandas 2.2.2`, `numpy 2.0.0`, `matplotlib 3.9.0`, `PyMuPDF 2.1`.
* **Licencia del código:** MIT `[o la elegida por el equipo]`.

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

---

## Revisión con la rúbrica (Sprint 14)

> La rellena quien revisa y no escribió esa parte.

* **Revisado por:** `[Nombre del compañero]` · **Fecha:** `[dd/mm/2026]`

| Criterio | Nivel (1–4) | Prueba (una frase de lo comprobado) |
| :--- | :---: | :--- |
| **Corrección técnica** | `[1–4]` | `[Ej.: Los cuadernos se ejecutan sin errores; la métrica y la partición se fijaron antes de medir.]` |
| **Reproducibilidad** | `[1–4]` | `[Ej.: Se obtiene 9/16 en test y 17/24 en validación siguiendo únicamente este README.]` |
| **Análisis y comunicación al cliente** | `[1–4]` | `[Ej.: Se entiende la pregunta de negocio, el alcance y las métricas sin jerga innecesaria.]` |
| **IA responsable** | `[1–4]` | `[Ej.: Constan 5 riesgos específicos con medidas y se distingue qué hizo la IA y qué se verificó a mano.]` |
