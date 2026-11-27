# Ficha de proyecto (1 página) · Anexo A

**Equipo (nombre de la consultora):** AZUL · **Fecha:** 26/11/2026 · **Versión:** 1

## 1. Equipo y roles iniciales
| Persona | Rol en el Sprint 14 | Rotación prevista (S15 / S16) |
|---|---|---|
| Nauzet | Scrum Master · Responsable de datos | S15: Responsable técnico · S16: IA responsable |
| Juanjo | Responsable técnico · Responsable de IA responsable | S15: Responsable de datos · S16: Scrum Master |

*(Dos personas: cada una asume dos roles. La asignación es la propuesta inicial del equipo y rota cada sprint.)*

## 2. Brief elegido y pregunta de negocio
- **Brief:** **3 Asistente FP**
- **Pregunta de negocio en una frase:** *«¿Podemos ofrecer una única consulta en lenguaje natural que devuelva el título oficial de FP, sus requisitos de acceso y sus salidas profesionales, para que una persona que quiere estudiar FP decida sin tener que cruzar a mano el catálogo del Ministerio, TodoFP y el BOE?»*

## 3. Cliente y decisión que se apoyará
- **Quién usará el resultado:** personas que quieren estudiar FP, orientadores educativos y familias.
- **Decisión concreta que mejorará:** **elegir qué ciclo o curso de especialización estudiar y comprobar si cumple los requisitos de acceso.** Hoy, sin el asistente, esa persona tiene que abrir el catálogo de ofertas (PDF), buscar la ficha del título en TodoFP y localizar el real decreto en el BOE para confirmar requisitos y salidas: tres fuentes con formatos distintos y sin relación entre ellas.

## 4. Datos
| Fuente (enlace) | Licencia | Tamaño | Variables clave | Limitaciones previstas |
|---|---|---|---|---|
| Catálogo de ofertas formativas de grado D y E · API del Catálogo Nacional de Ofertas (MEFPD) — `wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/` | Reutilización con cita de la fuente (administración pública) | 2 PDF (2,5 MB + 2,2 MB) · 223 títulos | código oficial, denominación, familia, nivel | El PDF da el inventario, no las características de cada título |
| Fichas oficiales de TodoFP (MEFPD) — `todofp.es` | Reutilización con cita de la fuente | 238 páginas HTML | duración, requisitos, módulos, perfiles, normativa | No publica horas por módulo; códigos de módulo solo en parte de los módulos |
| Reales decretos del BOE — `boe.es` | Reutilización con cita (datos abiertos BOE) | 361 páginas HTML | código de módulo, duración del ciclo | Acceso automatizado limitado; el texto plano no siempre permite emparejar horas por módulo |

*Detalle completo en `plan_datos_licencias.md`. No hay datos personales.*

## 5. Métrica de éxito y baseline
- **Métrica de negocio:** reducir de **3 fuentes consultadas a 1** por consulta, y bajar el tiempo de localización de un título y sus requisitos por debajo de **1 minuto** (hoy son varios minutos y tres webs).
- **Métrica técnica:** **aciertos sobre 40 preguntas** (*hallazgos/40*): proporción de preguntas del banco fijo cuya respuesta recuperada coincide con el código oficial esperado.
- **Umbral de éxito acordado:** **≥ 32/40 (80 %)** en el conjunto de test.
- **Baseline previsto:** recuperador léxico determinista (normalización de texto + coincidencia por palabras clave sobre denominación, familia y módulos). Sin modelo entrenado.
- **Partición de los datos:** banco fijo de **40 preguntas**: **24 de desarrollo** (para ajustar el recuperador) y **16 de test** (se evalúan **una sola vez** al final). No hay serie temporal, así que no procede partición temporal. La partición y la métrica se fijan en `plan_datos_licencias.md` y en `02_baseline.ipynb` **antes** de mirar resultados.

## 6. Modelos previstos (≥ 3, incluyendo redes neuronales / LLM según el brief)
- **Enfoque elegido y por qué:** el problema es **recuperación de información** sobre un catálogo cerrado y verificado (223 títulos), no predicción. Hay pocos datos y la respuesta debe ser **explicable y trazable a la fuente**. Enfoque: recuperación + generación anclada en la base de datos (RAG), nunca generación libre.
1. **Baseline léxico determinista** (sin modelo): normalización y coincidencia de palabras clave.
2. **TF-IDF + similitud coseno** sobre denominación, familia, módulos y competencia general.
3. **Embeddings semánticos** (modelo de oraciones en español) + búsqueda por vecindad.
4. **LLM con RAG** sobre la base de datos SQLite, con citación obligatoria de `url_ficha_oficial` y respuesta «no consta» cuando el dato no existe.

## 7. Demostrador previsto
- **Tecnología:** Streamlit. **Qué hará:** el usuario escribe una pregunta; el sistema devuelve el título, grado, familia, duración, requisitos de acceso, salidas y el enlace oficial de verificación.
- **Plan B si falla la demo:** vídeo de 90 s.

## 8. Riesgos y mitigación
| Riesgo | Tipo (datos / modelo / uso / legal / técnico) | Mitigación |
|---|---|---|
| Alucinación: el asistente inventa un título, un requisito o una norma | modelo | Responder solo con registros de la base de datos y citar `url_ficha_oficial`; si no hay dato, responder «no consta» |
| Desinformación sobre requisitos de acceso, que puede llevar a matricularse sin cumplirlos | uso | Mostrar el texto literal del requisito y enlazar a la ficha oficial y al BOE |
| Que el asistente se use para decidir sobre personas (admisiones) | legal | Uso declarado: informativo y orientativo; no es un sistema de admisión |
| Datos personales en las preguntas del usuario | legal | No se almacenan consultas; no hay cuentas ni datos personales en el repositorio |
| Cobertura incompleta presentada como completa | datos | Declarar limitaciones por campo (horas por módulo al 2,3 %, normativa citable al 17,1 %) |

*Clasificación preliminar AI Act: **riesgo limitado** (obligaciones de transparencia: el usuario debe saber que habla con un sistema de IA). ¿Datos personales? **No**.*

## 9. Backlog inicial (10-15 historias) y objetivo de cada sprint
- **Historias principales:** corpus oficial verificado (H1-H3), EDA y calidad del dato (H4-H6), baseline y métrica (H7-H8), comparación de modelos y RAG (H9-H11), evaluación y sesgos (H12-H13), demostrador (H14), memoria y defensa (H15).
- **Objetivo S14:** base de datos oficial de grados D y E construida, verificada contra el catálogo del Ministerio y con inventario de campos aprobado.
- **Objetivo S15:** un modelo candidato (TF-IDF o embeddings) que supere el baseline en el conjunto de test con métrica congelada.
- **Objetivo S16:** demostrador estable con RAG, evaluación por subgrupos y memoria técnica.
- **Objetivo S17:** defensa ensayada y reparto de preguntas.

---
**Firmas del equipo (nombres):** Nauzet · Juanjo · **Respuesta del docente:** ☐ GO ☐ GO con cambios ☐ NO-GO — Comentarios: ______
