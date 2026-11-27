# Asistente de FP · equipo AZUL

**Brief:** 3 Asistente FP · **Curso:** IFCD107 · Especialista en IA · **Defensa:** día 2 del Sprint 17

> Un compañero de otro equipo debe poder ejecutar el proyecto **solo con este README**.
> Los apartados marcados con *[S15 / S16]* se completan en los sprints siguientes.

## 1. El problema en 3 líneas
- **Pregunta de negocio:** ¿podemos ofrecer una única consulta en lenguaje natural que devuelva el título oficial de FP, sus requisitos de acceso y sus salidas profesionales, para que una persona que quiere estudiar FP decida sin cruzar a mano el catálogo del Ministerio, TodoFP y el BOE?
- **Decisión que apoya y para quién:** ayuda a **personas que quieren estudiar FP, orientadores y familias** a elegir qué ciclo o curso de especialización estudiar y comprobar si cumplen los requisitos. Hoy eso exige consultar tres fuentes con formatos distintos y sin relación entre ellas.
- **Métrica de éxito:** negocio *pasar de 3 fuentes a 1 consulta y bajar de 1 minuto la localización de un título y sus requisitos* · técnica *aciertos/40 sobre un banco fijo de preguntas* · baseline *56,2 % en test (9/16)*.

## 2. Resultados en una tabla

| Modelo | Métrica principal (validación) | Métrica en test | Tiempo | Notas |
|---|---|---|---|---|
| **Baseline léxico** (determinista, sin modelo) | 17/24 = 70,8 % | **9/16 = 56,2 %** | < 1 s | Referencia. No alcanza el umbral del 80 %: es el punto de partida a batir |
| Modelo 1 · TF-IDF + coseno | *[S15]* | *[S15]* | — | Pendiente (H9) |
| Modelo 2 · embeddings semánticos | *[S15]* | *[S15]* | — | Pendiente (H10) |
| **Candidato final** · LLM con RAG | *[S15]* | *[S15]* | — | Pendiente (H11) |

El baseline **no alcanza** el umbral del 80 % fijado en la ficha. Los detalles y el diagnóstico de
los errores están en `sprint-14/02_baseline.ipynb`, secciones 6-8.

## 3. Estructura del repositorio
```
.                              # raíz del repositorio del equipo
├── README.md                  # este archivo (la puerta de entrada)
├── requirements.txt           # versiones fijas
├── .gitignore                 # excluye entornos virtuales, cachés y copias de seguridad
└── sprint-14/                 # definición y punto de partida
    ├── entrega_sprint14.md    # documento de entrega: resultados, límites y pendientes
    ├── ficha_proyecto.md
    ├── plan_datos_licencias.md
    ├── 01_eda.ipynb
    ├── 02_baseline.ipynb
    ├── backlog_y_sprints.md
    ├── riesgos_eticos.md
    ├── autoevaluacion_nauzet.md
    ├── autoevaluacion_juanjo.md
    ├── descargar_datos.py     # descarga reanudable de las fuentes oficiales
    ├── scripts/               # pipeline: catálogo → TodoFP → BOE → base de datos → control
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
        └── db/                # asistente_fp.sqlite (+ copias de seguridad, no versionadas)
```
*Cada `sprint-NN/` lleva además una hoja `autoevaluacion_nombre.md` por persona.*

**Resumen del sprint:** el estado final, los resultados, las limitaciones declaradas y las
aprobaciones pendientes están en [`sprint-14/entrega_sprint14.md`](sprint-14/entrega_sprint14.md).

## 4. Cómo reproducirlo (pasos exactos)

**Requisitos:** Python **3.12.4** · probado en **Windows 11** · GPU: **no**

```bash
git clone [url-del-repositorio]
cd [carpeta]
python -m venv .venv
.venv\Scripts\activate                # Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

Después, **en este orden**:

```bash
# 1) Descargar las fuentes oficiales (reanudable; tarda ~10 min la primera vez)
python sprint-14/descargar_datos.py

# 2) Construir la base de datos desde los originales
python sprint-14/scripts/01_extraer_catalogo.py
python sprint-14/scripts/02_extraer_todofp.py
python sprint-14/scripts/03_extraer_boe.py
python sprint-14/scripts/04_construir_db.py

# 3) Comprobar (debe terminar en «TODAS LAS COMPROBACIONES SUPERADAS»)
python sprint-14/scripts/05_validar_db.py
python sprint-14/scripts/08_control_calidad.py
```

Después, ejecutar los cuadernos **en orden**: `sprint-14/01_eda.ipynb` y `sprint-14/02_baseline.ipynb`.

Tiempo total aproximado: **15 minutos** (10 de descarga + 5 de proceso). **Semilla fija:** `SEMILLA = 42` (definida en la primera celda de cada cuaderno).

> Si prefieres no descargar, la base de datos ya construida está en `sprint-14/datos/db/asistente_fp.sqlite`
> y los cuadernos funcionan directamente sobre ella.

## 5. Cómo lanzar el demostrador
*[S16 — pendiente]* Está previsto en Streamlit sobre la base de datos SQLite. Se documentará aquí.

**Plan B:** vídeo de 90 s.

## 6. Datos y licencias

| Conjunto | Fuente | Licencia | ¿Incluido en el repo? |
|---|---|---|---|
| Catálogo de ofertas formativas de grado D (ed. 2026) | API Catálogo Nacional de Ofertas (MEFPD) | Reutilización con cita de la fuente | Sí (`datos/original/catalogo_oficial/`) |
| Catálogo de ofertas formativas de grado E (ed. 2026) | API Catálogo Nacional de Ofertas (MEFPD) | Reutilización con cita de la fuente | Sí |
| Fichas oficiales de cada título | TodoFP (MEFPD) | Reutilización con cita de la fuente | Sí (`datos/original/todofp_html/`, 238 páginas) |
| Reales decretos de establecimiento | BOE | Reutilización con cita (datos abiertos) | Sí (`datos/original/boe_html/`, 361 páginas) |

**No hay datos personales** en el repositorio: confirmado. Las cuatro fuentes son catálogos públicos
de títulos, módulos y normas. La atribución completa está en `plan_datos_licencias.md` §7.

## 7. IA responsable (resumen)
- **Clasificación de riesgo (AI Act):** **limitado** (obligaciones de transparencia: es un sistema conversacional que informa a personas). **Datos personales: no.**
- **Principales riesgos y medidas:** (R-01) que el asistente invente un título o una norma → responde solo con registros de la base de datos y cita el enlace oficial; (R-02) requisito de acceso incompleto → se muestra el texto literal y se enlaza a la ficha y al BOE; (R-05) que se confunda el catálogo estatal con la oferta de una comunidad autónoma → se declara el alcance en cada respuesta. Detalle en `sprint-14/riesgos_eticos.md`.
- **Limitaciones y usos no permitidos:** el asistente responde sobre el **catálogo estatal**, no sobre la oferta de cada comunidad autónoma ni los centros que imparten cada título. **No debe usarse para resolver admisiones ni baremar personas.** Las horas por módulo no se muestran (cobertura del 2,1 %).
- **Uso de IA:** se usó IA como apoyo para escribir el código de extracción y para revisar la estructura del proyecto. **Lo que se comprobó a mano:** las cuatro fuentes oficiales se descargaron y se inspeccionaron directamente (PDF del catálogo, fichas de TodoFP y reales decretos del BOE); las cifras de todos los entregables se obtuvieron con consultas SQL sobre la base de datos, no de la memoria del modelo; y se detectaron y corrigieron dos errores que las entregas anteriores arrastraban (faltaban 9 cursos de especialización, y un título de FP Básica apuntaba a la ficha de Grado Medio).

## 8. Equipo y contribuciones

| Persona | Roles (S14 / S15 / S16) | Contribución principal |
|---|---|---|
| Nauzet | Scrum Master + Responsable de datos · S15: Responsable técnico · S16: IA responsable | Corpus oficial, EDA, calidad del dato, banco de preguntas |
| Juanjo | Responsable técnico + Responsable de IA responsable · S15: Responsable de datos · S16: Scrum Master | Base de datos, trazabilidad, baseline, registro de riesgos |

Convención de commits: `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`). **Todas las personas** deben tener commits propios.

> **Estado del repositorio Git:** todavía **no está inicializado** y no hay ningún commit. `git` está
> disponible, pero falta configurar la identidad de cada persona. El procedimiento completo para
> publicarlo está en [`sprint-14/entrega_sprint14.md`](sprint-14/entrega_sprint14.md) §14. El
> `.gitignore` de la raíz ya excluye entornos virtuales, cachés y las copias de seguridad de la base de datos.

## 9. Evidencias de metodología
- Backlog, Sprint Backlog con las 36 tareas y su estado, tablero y retrospectiva: `sprint-14/backlog_y_sprints.md`.
- Registro de riesgos: `sprint-14/riesgos_eticos.md`.
- Validación reproducible del dato: `scripts/05_validar_db.py` y `scripts/08_control_calidad.py`.
- Informes generados desde la base de datos: `sprint-14/informes/`.
- Documento de entrega del sprint (resultados, límites y pendientes): `sprint-14/entrega_sprint14.md`.

## 10. Créditos y licencia del código
Datos: MEFPD (Catálogo Nacional de Ofertas y TodoFP) y BOE, consultados el 26/11/2026.
Librerías principales: pandas 2.2.2, numpy 2.0.0, matplotlib 3.9.0, PyMuPDF 2.1.
Licencia del código: *[a decidir por el equipo]*

## 11 · Estado del dato (resumen verificable)

| Concepto | Valor |
|---|---|
| Enseñanzas | **223** (185 de Grado D + 38 de Grado E) |
| Grado D | 28 básico · 64 medio · 93 superior |
| Grado E | 9 con acceso desde GM · 29 con acceso desde GS |
| Familias profesionales | 27 |
| Módulos | 1 586 |
| Relaciones título–módulo | 3 053 |
| Relaciones de acceso a especializaciones | 281 (38/38 cursos cubiertos) |
| Requisitos de acceso | 2 501 |
| Relaciones título–familia | 232 (223 principales + 9 adicionales) |
| Continuación de estudios | 1 345 líneas en 220 títulos |
| Normas (reales decretos) | 200 |
| Cobertura frente al catálogo oficial | **100 %** (223/223 códigos) |
| Violaciones de clave foránea / duplicados / grados A-B-C | **0 / 0 / 0** |

Todas las cifras proceden de consultas SQL y se comprueban con `scripts/08_control_calidad.py`.

## Revisión con la rúbrica

*Sprint 14. La rellena quien revisa y **no escribió esa parte**.*

**Revisado por:** *[nombre]* · **Fecha:** *[dd/mm/aaaa]*

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | *[1–4]* | *[p. ej. «los dos cuadernos se ejecutan; la métrica y la partición se fijaron antes de medir»]* |
| Reproducibilidad | *[1–4]* | *[¿obtienes 9/16 en el baseline siguiendo solo este README?]* |
| Análisis y comunicación al cliente | *[1–4]* | *[¿se entiende la pregunta, la decisión que apoya y la métrica sin jerga?]* |
| IA responsable | *[1–4]* | *[¿hay al menos 5 riesgos específicos y dice qué se pidió a la IA y qué se comprobó a mano?]* |

**Lo primero que mejoraríamos:** *[una cosa concreta]*
