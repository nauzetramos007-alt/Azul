# Asistente de FP · EQUIPO AZUL · Nauzet y Juanjo

**Brief:** 3 · Asistente FP (Orientación sobre ciclos) · **Curso:** IFCD107 · Especialista en IA
**Sprint:** 14 (26–30/11/2026) · **Congelación:** 10/12/2026 a las 14:30 · **Defensa:** 14/12/2026

> Este fichero va en la **raíz del repositorio**. Un compañero de otro equipo debe poder ejecutar el
> proyecto solo con este README. Los apartados marcados `[S15]` o `[S16]` se completan en su sprint.

---

## 1. El problema en 3 líneas

* **Pregunta de negocio:** «¿Podemos responder con documentación oficial y citando siempre la fuente a las preguntas que una persona hace sobre ciclos formativos y cursos de especialización —qué título es, qué requisitos de acceso tiene, cuánto dura, de qué familia es y qué estudia después— sin inventar ningún dato y respondiendo “no consta” cuando el dato no está en las fuentes?»
* **Decisión que apoya y para quién:** que una persona interesada en estudiar FP, un orientador o una familia **pueda informarse y verificar por sí misma** si un ciclo existe, qué requisitos pide y qué salidas tiene, con el enlace oficial para comprobarlo. Hoy exige abrir tres fuentes con formatos distintos y sin relación entre ellas. **El asistente informa; no decide por la persona**: no recomienda un ciclo ni ordena opciones.
* **Métricas de éxito:**
  * **Negocio:** pasar de **3 fuentes manuales a 1** consulta con citas y **reducir un 30 % el tiempo que tarda una persona** en localizar un título y sus requisitos. Ese tiempo está **medido con cronómetro** en la prueba del 30/11/2026 con 7 consultas (`sprint-14/sprint-14/ficha_proyecto.md` §5.1 A): **media 1,70 min por consulta → objetivo 1,19 min** (−30 %). La estimación previa con modelo de lectura (3,37 → 2,36 min) se conserva en la ficha **solo como referencia**. Se conservan aparte, con su nombre, dos datos que **no** son ese tiempo: **el equipo dedicó 3 horas** a buscar, recopilar y comprobar los datos, y **el sistema tarda 0,0047 s de media** en recorrer esas mismas tres fuentes ya descargadas (8 consultas típicas, `02_baseline.ipynb` §9), que es tiempo de máquina: la reducción frente al tiempo humano medido es del **99,995 %** en la parte de localización.
  * **Técnica (aciertos):** aciertos sobre el banco fijo de 40 preguntas, umbral **≥ 80 % (32/40)**. Baseline: **4/16 = 25,0 %** en test.
  * **Técnica (alucinaciones y sin fuente):** porcentaje de respuestas sin fuente verificable o con datos inventados, umbral **≤ 10 % (máximo 4 de 40)**. Baseline: **2/16 = 12,5 %** en test.

---

## 2. Resultados en una tabla

| Modelo / Configuración | Aciertos (desarrollo) | Aciertos (test) | Alucinaciones (test) | Notas |
| :--- | :---: | :---: | :---: | :--- |
| **Baseline léxico** (determinista, sin modelo) | 10/24 = **41,7 %** | 4/16 = **25,0 %** | 2/16 = **12,5 %** | Punto de partida a batir. **No alcanza** el 80 % de aciertos ni el 10 % de alucinaciones. |
| **Configuración 1 · TF-IDF + coseno** | `[S15]` | `[S15]` | `[S15]` | Pendiente (S15: 1–3/12) |
| **Configuración 2 · Embeddings + búsqueda vectorial** | `[S15]` | `[S15]` | `[S15]` | Pendiente (S15: 1–3/12) |
| **Candidato final · RAG con citas a fuente oficial** | `[S15]` | `[S15]` | `[S15]` | Pendiente (S15: 1–3/12) |

El detalle, el barrido del umbral de abstención, la comparativa entre configuraciones y el análisis de
errores están en `sprint-14/sprint-14/02_baseline.ipynb` §5–§8.

---

## 3. Estructura del repositorio

```text
.                              # raíz del repositorio del equipo
├── README.md                  # este archivo (puerta de entrada y guía reproducible)
├── requirements.txt           # dependencias con versiones fijas
└── sprint-14/                 # definición, datos, EDA y baseline (26–30/11)
    ├── ficha_proyecto.md      # ficha corregida tras el dictamen GO del 26/11
    ├── plan_datos_licencias.md
    ├── banco_preguntas.csv    # 40 preguntas: 20 directas / 8 varias fuentes / 8 sin respuesta / 4 engañosas
    ├── 01_eda.ipynb
    ├── 02_baseline.ipynb
    ├── backlog_y_sprints.md
    ├── riesgos_eticos.md
    ├── autoevaluacion_nauzet.md
    ├── autoevaluacion_juanjo.md
    ├── descargar_datos.py     # descarga reanudable de las fuentes oficiales (~10 min la primera vez)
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
    ├── datos/
    │   ├── procesados/        # CSV y JSON intermedios
    │   ├── db/                # asistente_fp.sqlite (la base que abren los cuadernos)
    │   └── original/          # NO está en el repositorio: lo crea `descargar_datos.py`
    ├── descargas/             # copia de la base, para recuperarla sin reconstruir nada
    ├── revision_docente/      # material de revisión del docente (el equipo no lo edita)
    └── Informe_S14_Azul_2026-11-30.md   # informe de cierre del docente
```

> **Las fuentes descargadas no se suben.** `sprint-14/sprint-14/datos/original/` (238 fichas de TodoFP,
> 361 reales decretos y 3 catálogos PDF, unos 142 MB) **no está en el repositorio**: se obtiene ejecutando
> `sprint-14/sprint-14/descargar_datos.py`. Lo que sí queda versionado es lo que no se puede reconstruir
> sin red: la base verificada, los CSV/JSON procesados y los informes.

`autoevaluacion_nauzet.md` y `autoevaluacion_juanjo.md` contienen, cada uno, la **autoevaluación y la
coevaluación** de esa persona.

---

## 4. Cómo reproducirlo

**Requisitos:** Python `3.12` · probado en Windows 11 · GPU: no necesaria.

### Paso 1 · Preparar el entorno

```bash
git clone https://github.com/nauzetramos007-alt/Azul.git
cd Azul
python -m venv .venv
.venv\Scripts\activate                # En Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

### Paso 2 · Opción rápida: usar la base ya construida

La base está en `sprint-14/sprint-14/datos/db/asistente_fp.sqlite`. Los dos cuadernos la abren solos buscándola
en las rutas habituales del repositorio, así que puedes saltar al **paso 4**.

**Dos soluciones que el equipo tuvo que añadir**, porque el repositorio tiene más de 100 archivos de
fuentes y no se podía abrir desde Google Colab al ser privado:

- **Carpeta de descargas.** Hay una copia de la base en `sprint-14/sprint-14/descargas/asistente_fp.sqlite`, para
  poder recuperarla sin reconstruir todo el pipeline. Es idéntica a la de `datos/db/`.
- **Carga manual en Colab.** Si el cuaderno no encuentra la base, en Colab la pide con `files.upload()`.
  En local no hace falta: la abre directamente del repositorio.

### Paso 3 · Opción completa: reconstruir la base desde las fuentes oficiales

```bash
# 1) Descargar las fuentes oficiales (reanudable; ~10 min la primera vez)
python sprint-14/sprint-14/descargar_datos.py

# 2) Construir la base de datos SQLite
python sprint-14/sprint-14/scripts/01_extraer_catalogo.py
python sprint-14/sprint-14/scripts/02_extraer_todofp.py
python sprint-14/sprint-14/scripts/03_extraer_boe.py
python sprint-14/sprint-14/scripts/04_construir_db.py

# 3) Verificar integridad de la base
python sprint-14/sprint-14/scripts/05_validar_db.py
python sprint-14/sprint-14/scripts/08_control_calidad.py
```

> **Qué hace exactamente cada verificación** (comprobado en un clon limpio el 30/11/2026):
>
> * `05_validar_db.py` recorre la base y termina escribiendo `datos/procesados/validacion_resultados.json`.
>   Su salida **no** incluye una línea de «RESULTADO»: hay que leer el JSON o el recuento de coberturas.
> * `08_control_calidad.py` supera las comprobaciones 1 a 8 e imprime
>   `RESULTADO: TODAS LAS COMPROBACIONES SUPERADAS` **solo si existe** la copia de seguridad previa a la
>   corrección del registro 12341601 (`datos/db/asistente_fp_backup_pre_correccion.sqlite`). Esa copia
>   **no está en el repositorio**: en un clon limpio la comprobación 9 sale como
>   `[FALLO] no existe la copia de seguridad` y el script devuelve código de salida 1.
>   La evidencia de que la corrección del registro 12341601 está bien hecha es la **comprobación 8**, que
>   sí se supera. Queda pendiente para el S15 convertir ese fallo en aviso (deuda registrada en el backlog).

### Paso 4 · Ejecutar los cuadernos

En orden, desde la carpeta `sprint-14/sprint-14/`:

1. `01_eda.ipynb`
2. `02_baseline.ipynb` — carga `banco_preguntas.csv`, fija los umbrales, evalúa el baseline y mide tiempos.

* **Tiempo total estimado:** ~15 minutos (10 min de descarga + 5 min de procesamiento y ejecución).
* **Semilla fija:** `SEMILLA = 42`.
* Los dos cuadernos se ejecutan **de arriba abajo sin errores** en local (Jupyter o VS Code) y también en Google Colab.
* La sección 9 de `02_baseline.ipynb` (medición de tiempos del sistema) necesita las fuentes descargadas en `sprint-14/sprint-14/datos/original/`. Si no están, el cuaderno **no falla**: avisa de que faltan, deja `tiempos = None` y continúa el resto del análisis con las mismas cifras de aciertos y alucinaciones.

---

## 5. Cómo lanzar el demostrador

`[S16 — pendiente de implementar tras congelar el candidato en S15]`

* **Plan A:** interfaz ligera en Streamlit conectada a `asistente_fp.sqlite` y al pipeline RAG, con citas explícitas a TodoFP/BOE. El comando exacto se documentará aquí en S16 (4–10/12).
* **Plan B (respaldo para la defensa):** vídeo de 90 s con consultas reales (directas, de varias fuentes, sin respuesta y trampa).

---

## 6. Datos y licencias

| Conjunto | Fuente | Categoría de licencia | Qué dice la fuente | ¿Incluido en el repo? |
| :--- | :--- | :--- | :--- | :--- |
| Catálogo de ofertas formativas Grado D y E (ed. 2026) | API Catálogo Nacional de Ofertas (MEFPD) | **Sin licencia indicada** (sin CC) | Reutilización comercial y no comercial con condiciones: citar la fuente y no desnaturalizar la información | **No** en el repositorio. Se descarga en `sprint-14/sprint-14/datos/original/catalogo_oficial/` con `sprint-14/sprint-14/descargar_datos.py` |
| Fichas oficiales de cada título | TodoFP (MEFPD) | **Sin licencia indicada** (sin CC) | Se autoriza reproducir los **textos** manteniéndolos íntegros y citando al Ministerio | **No** en el repositorio. Se descargan (238 páginas) en `sprint-14/sprint-14/datos/original/todofp_html/` con `sprint-14/sprint-14/descargar_datos.py` |
| Reales decretos de establecimiento | BOE | **Sin licencia indicada** (sin CC) | Condiciones de reutilización de la sede electrónica del BOE (licencia tipo, Resolución de 27/06/2024) | **No** en el repositorio. Se descargan (361 páginas) en `sprint-14/sprint-14/datos/original/boe_html/` con `sprint-14/sprint-14/descargar_datos.py` |

Tres licencias distintas que **no** se confunden:

* **Datos** — **sin licencia Creative Commons indicada** en ninguna de las tres fuentes. Se rigen por sus
  propias condiciones de reutilización, que **sí autorizan** el uso académico citando la fuente. No son
  de dominio público ni CC BY: que una información sea pública no la convierte en dominio público. La
  única referencia a Creative Commons en estas fuentes es la **CC BY-NC-ND 4.0** del BOE, que se aplica
  **solo** a su Biblioteca Jurídica Digital y que este proyecto **no** usa.
  Evidencia con URL y texto literal: `sprint-14/sprint-14/plan_datos_licencias.md` §2.
* **Código** — **MIT License**, para el código original del EQUIPO AZUL. Ver §10.
* **Documentación** — **MIT License** para los documentos redactados por el equipo, con la salvedad de
  que los textos oficiales citados conservan las condiciones de su fuente, no la MIT.

* **Datos personales:** **no existen** datos personales ni sensibles en ninguna tabla ni archivo del repositorio.
* **Imágenes:** el proyecto **no redistribuye** imágenes ni logotipos de los portales oficiales; solo texto y enlaces.

---

## 7. IA responsable (resumen)

* **Clasificación de riesgo (AI Act):** **Riesgo limitado** (obligaciones de transparencia: sistema conversacional que informa a personas). Sin datos personales.
* **Principales riesgos y medidas de mitigación** (detalle en `sprint-14/sprint-14/riesgos_eticos.md`):
  * **R-01 (Invención de títulos o normas):** el asistente responde únicamente a partir de registros de la base y adjunta el enlace oficial TodoFP/BOE; si no hay respaldo, responde *«no consta»*. **Medido**: 12,5 % de alucinaciones en test con el baseline.
  * **R-02 (Requisitos de acceso incompletos):** se muestra el texto literal del requisito y se enlaza a la ficha y al real decreto.
  * **R-03 (Uso indebido como recomendador vinculante):** el sistema informa sobre opciones y requisitos **sin decidir ni baremar** qué debe estudiar cada persona.
  * **R-04 (Preguntas engañosas o premisas falsas):** el banco incluye 4 preguntas trampa; se espera que el asistente corrija la premisa o se niegue a inventar.
  * **R-05 (Confusión entre catálogo estatal y oferta autonómica):** declaración explícita del alcance estatal en cada respuesta.
* **Limitaciones y usos no permitidos:** cubre únicamente el **catálogo estatal** (Grados D y E); no incluye oferta por comunidad autónoma, plazas ni centros. No debe emplearse para resolver procesos de admisión. Las horas por módulo no se muestran (cobertura del 2,1 %).
* **Uso de IA en el desarrollo y verificación humana:** se utilizó IA como apoyo para redactar scripts de extracción y revisar la estructura documental. **Comprobado manualmente:** descarga e inspección directa de las fuentes oficiales (catálogo MEFPD, fichas TodoFP y reales decretos del BOE); obtención de todas las métricas mediante consultas SQL verificables; detección y corrección de dos errores previos (incorporación de 9 cursos de especialización ausentes y corrección de un enlace erróneo de FP Básica que apuntaba a Grado Medio).

---

## 8. Equipo, planificación y contribuciones

| Persona | Usuario de GitHub | Rol S14 (26–30/11) | Rol S15 (1–3/12) | Rol S16 (4–10/12) | Contribución principal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Nauzet** | `nauzetramos007-alt` | Scrum Master + Datos | Responsable Técnico | IA Responsable | Corpus oficial, EDA, calidad del dato, banco de preguntas |
| **Juanjo** | `JamesBond007USA` | Responsable Técnico + IA Responsable | Datos | Scrum Master | Base de datos SQLite, trazabilidad, baseline, registro de riesgos |

**Quién es cada cuenta** (lo que pedía el cierre del S14):

* **Nauzet → `nauzetramos007-alt`.** Es la **cuenta propietaria del repositorio** y su identificador
  contiene el nombre.
* **Juanjo → `JamesBond007USA`.** Identificación **confirmada por el propio equipo**: el identificador no
  contiene el nombre, por eso queda escrita aquí.
* **`cCoolBoox`** es una **cuenta adicional del repositorio**. Sus commits **no se atribuyen** a Nauzet ni
  a Juanjo.
* Las cuentas de las dos personas tienen commits reales en `sprint-14/`, en jornadas distintas (27/11 y
  28/11), lo que sostiene la aportación de cada una sin inventar atribuciones.

* **Hoja de ruta:**
  * **S14 (26–30/11):** cerrar las correcciones del dictamen y dejar la evaluación preparada — datos, plan de licencias, **banco de 40 preguntas y métrica de alucinaciones con umbral**, EDA y baseline medido.
  * **S15 (1–3/12):** **modelos y comparación** — TF-IDF, embeddings y LLM con RAG; **al menos 3 configuraciones** medidas con las 40 preguntas y la partición congelada. Condición de entrada: el banco y los umbrales de S14 ya están fijados.
  * **S16 (4–10/12):** **evaluación, informe y cierre** — aciertos, respuestas sin fuente y alucinaciones del candidato, análisis de errores por subgrupo, demostrador con citas y memoria. **Congelación 10/12 a las 14:30.**
  * **S17 (11 y 14/12):** ensayo general y defensa.
* **Convención de commits:** `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`).
  **Estado de publicación:** el repositorio del equipo **está publicado y es público** en
  `https://github.com/nauzetramos007-alt/Azul`, con commits de las dos cuentas. Ver `backlog_y_sprints.md` §9.

---

## 9. Evidencias de metodología

* **Backlog, alcance en tres listas («entra seguro» / «solo si sobra tiempo» / «fuera del alcance»), tablero y retrospectiva:** `sprint-14/sprint-14/backlog_y_sprints.md` §2 bis y §2 ter.
* **Registro de riesgos éticos y legales:** `sprint-14/sprint-14/riesgos_eticos.md`
* **Banco de preguntas y métrica de alucinaciones:** `sprint-14/sprint-14/banco_preguntas.csv` y `sprint-14/sprint-14/ficha_proyecto.md` §5.4
* **Validación reproducible del dato:** `sprint-14/sprint-14/scripts/05_validar_db.py` y `sprint-14/sprint-14/scripts/08_control_calidad.py`
* **Informes generados desde la BD:** `sprint-14/sprint-14/informes/`
* **Problemas detectados y soluciones aplicadas:** `sprint-14/sprint-14/backlog_y_sprints.md` §8.1

---

## 10. Créditos y licencia del código

* **Datos:** MEFPD (Catálogo Nacional de Ofertas y TodoFP) y BOE, consultados el 26/11/2026.
  **Los datos no son del equipo y no se relicencian:** mantienen las condiciones de su fuente (§6).
* **Librerías principales:** `pandas 3.1.2`, `numpy 2.5.5`, `matplotlib 3.9.4`, `scikit-learn 1.9.1`,
  `PyMuPDF 2.2` (las mismas versiones fijadas en `requirements.txt`).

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
| `pandas` | 3.1.2 | BSD 3-Clause | Sí (permisiva) |
| `numpy` | 2.5.5 | BSD 3-Clause | Sí (permisiva) |
| `matplotlib` | 3.9.4 | Python Software Foundation License | Sí (permisiva) |
| `scikit-learn` | 1.9.1 | BSD 3-Clause | Sí (permisiva) |
| `ipykernel` | 7.4.0 | BSD-3-Clause | Sí (permisiva) |
| `nbformat` / `nbclient` | 5.11.1 / 0.11.0 | BSD 3-Clause | Sí (permisiva) |
| **`PyMuPDF`** | 2.2 | **AGPL-3.0** o licencia comercial de Artifex | **Con salvedad** |

**Salvedad sobre PyMuPDF.** Es la única dependencia con licencia copyleft (**AGPL-3.0**). Se usa como
dependencia sin modificarla, y **solo** la necesita `scripts/01_extraer_catalogo.py` para leer los PDF del
catálogo: los cuadernos, la base de datos y la evaluación del banco **no dependen** de ella. Si el equipo
distribuyera una aplicación empaquetada con PyMuPDF dentro, tendría que cumplir la AGPL-3.0 para ese
componente o usar su licencia comercial. **La licencia MIT se aplica al código del equipo, no a PyMuPDF
ni a los datos.**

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

*Todas las cifras proceden de consultas SQL directas y se verifican ejecutando `python sprint-14/sprint-14/scripts/08_control_calidad.py`.*

---

## Revisión con la rúbrica (Sprint 14)

> Aplicada en la revisión del **30/11/2026** sobre los entregables del Sprint 14. La valoración de cada
> criterio se apoya en un hecho comprobado que se indica en la misma fila; no se puntúa nada que no se
> haya verificado.

| Criterio | Nivel (1–4) | Prueba (hecho comprobado) |
| :--- | :---: | :--- |
| **Corrección técnica** | **3** | Los dos cuadernos se ejecutan de arriba abajo sin errores en un clon limpio; la métrica, los dos umbrales y la partición se fijaron antes de medir; la base pasa `integrity_check`, 0 violaciones de clave foránea y 0 duplicados. No llega a 4 porque el baseline no alcanza ninguno de los dos umbrales. |
| **Reproducibilidad** | **3** | `requirements.txt` con versiones fijas probadas en el entorno real (Python 3.12.4), semilla 42, `descargar_datos.py` reanudable, commits de las dos cuentas en el repositorio público y los cuadernos ejecutables siguiendo solo este README. No llega a 4 porque el tiempo de partida humano son 7 consultas de una sola sesión. |
| **Análisis y comunicación al cliente** | **3** | La ficha define la decisión que se apoya, el alcance en tres listas y los umbrales en términos del cliente; el EDA y el baseline se explican sin jerga y con los fallos declarados. No llega a 4 porque el ahorro de tiempo se midió con 7 consultas de una sola sesión (1,70 → 1,19 min). |
| **IA responsable** | **3** | 7 riesgos con probabilidad × impacto, medida, responsable y evaluación; clasificación AI Act justificada como riesgo limitado; la alucinación, que es el riesgo principal, **está medida** con umbral (12,5 % en test, por encima del 10 %). No llega a 4 porque las mitigaciones todavía no se han evaluado sobre el modelo final de S15. |

> **Por qué no hay ningún 4.** En los cuatro criterios el nivel Excelente exige algo que el Sprint 14
> todavía no tiene: superar los umbrales (el baseline se queda en 4/16 de aciertos y 12,5 % de
> alucinaciones), una medición del tiempo humano con más consultas que las 7 de una sola sesión, y evaluar
> las mitigaciones sobre el modelo final de S15. Ninguna de esas tres cosas está hecha, así que no se puntúan.

REVISADO 30/11/2026
