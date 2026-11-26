# Plan de datos y licencias

**Proyecto:** asistente de orientación sobre Formación Profesional (base documental oficial) · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Responsable de datos (S14):** Juanjo · **Última actualización:** 26/11/2026

> Sin licencia clara no hay proyecto (R2). Todas las condiciones de reutilización que aparecen aquí se han **leído en la web de cada fuente** el 26/11/2026 y se transcriben literalmente entre comillas. Ninguna licencia se ha supuesto ni copiado de una respuesta de una IA.

---

## 0 · Elección del brief y de las fuentes

### 0.1 · Comparación de los cuatro briefs (paso 2 del reto)

| Brief | Datos reales localizados y verificados el 26/11 | Licencia comprobada ese día | Carga de cómputo | Encaje en ~37 h | Total |
|---|---|---|---|---|---|
| 1 · Demanda turística | 4 / 5 — hay que validar las fuentes del ISTAC | 3 / 5 | 5 / 5 | 4 / 5 | **16** |
| 2 · Salud de cultivos | 3 / 5 — requiere GPU y fotos propias | 3 / 5 | 1 / 5 | 2 / 5 | **9** |
| **3 · Asistente de FP** | **5 / 5 — el catálogo ya existe y se ha auditado; TodoFP y BOE accesibles y descargados** | **5 / 5 — condiciones de TodoFP y del BOE leídas y transcritas** | 3 / 5 | 4 / 5 | **17** |
| 4 · Demanda eléctrica | 3 / 5 — REData por validar | 3 / 5 | 4 / 5 | 4 / 5 | **14** |

**Decisión: brief 3 · Asistente de orientación sobre Formación Profesional.** Es el único en el que el equipo **ya dispone de un catálogo de 214 registros** y en el que las tres fuentes oficiales (catálogo del Ministerio, TodoFP y BOE) se han descargado y leído antes de decidir. El desempate oficial es «sin datos no hay proyecto», y aquí los datos no solo existen: se han podido **verificar título a título**.

> **Nota de numeración.** En el documento oficial `briefs_y_rubrica.md` el asistente de FP es el **brief 3**. En notas internas del equipo se le llamó «brief 2»; en todos los entregables se usa la numeración oficial.

### 0.2 · Fuentes candidatas dentro del brief

| Candidata | Qué aporta | Comprobación hecha | ¿Se usa? |
|---|---|---|---|
| **`Datos_FP.zip`** | 214 registros de partida (grado D y E) con 19 campos | Abierto y auditado: 214 filas, 0 duplicados; los 214 códigos coinciden con el catálogo oficial | **Sí (D1)** |
| **Catálogo de ofertas de grado D del MEFPD** (PDF) | inventario oficial: códigos y denominaciones | Descargado (2.587.419 bytes, 77 páginas); **185 códigos** distintos extraídos | **Sí (D2)** |
| **Catálogo de ofertas de grado E del MEFPD** (PDF) | inventario oficial de cursos de especialización | Descargado (2.851.455 bytes, 20 páginas); **29 códigos** y denominaciones | **Sí (D3)** |
| **TodoFP** (MEFPD) | ficha de cada oferta: familia, grado, horas, plan de formación, enlaces al BOE | 27 familias recorridas, **232 ofertas** encontradas y descargadas | **Sí (D4)** |
| **BOE** | real decreto de cada título: competencia general, módulos, formación en centros de trabajo | 230 descargas del BOE (199 documentos distintos, 118,7 MB) analizadas; 228 con el título localizado | **Sí (D5)** |
| Currículos autonómicos (TodoFP › Currículos CCAA) | distribución horaria y modalidad por comunidad | Se han localizado los enlaces, **no se han descargado**: fuera del alcance del sprint | No (se cita el enlace) |
| Academias, blogs y portales privados | — | — | **No**: no son fuente oficial |

---

## 1 · Inventario de fuentes

| ID | Nombre | Fuente / enlace | Fecha de consulta | Licencia (leída y transcrita) | ¿Uso académico / redistribución? | Formato y tamaño | ¿Datos personales? |
|---|---|---|---|---|---|---|---|
| **D1** | Catálogo de FP de España (inventario parcial, 214 registros) | Fichero de partida del reto: `Datos_FP.zip` (incluye CSV, JSON, XLSX, README e informe) | 26/11/2026 | **Sin licencia declarada en el propio fichero.** Se trata como **material docente** del curso y no se redistribuye por separado: solo se usa como punto de partida | Uso interno del proyecto | ZIP de **74.607 bytes**; CSV 119.582 B · JSON 247.299 B · XLSX 61.716 B · 214 registros × 19 campos | No |
| **D2** | *Catálogo de ofertas formativas de grado D del Sistema de Formación Profesional* (MEFPD, edición 2025) | https://www.libreria.educacion.gob.es/ebook/186977/free_download/ | 26/11/2026 | Publicación oficial del **Ministerio de Educación, Formación Profesional y Deportes** (Secretaría General de Formación Profesional). NIPO 164-25-063-3. Se citan los datos; **no se redistribuye el PDF** | Cita de los datos | PDF de **2.587.419 bytes**, 77 páginas → texto extraído de 24.947 caracteres | No |
| **D3** | *Catálogo de ofertas formativas de grado E del Sistema de Formación Profesional* (MEFPD, edición 2025) | https://www.libreria.educacion.gob.es/ebook/186226/free_download | 26/11/2026 | Igual que D2. NIPO 164-25-064-9 | Cita de los datos | PDF de **2.851.455 bytes**, 20 páginas → 4.590 caracteres | No |
| **D4** | **TodoFP** — Ciclos Formativos y Cursos de Especialización por Familias Profesionales (fichas individuales) | https://www.todofp.es/que-estudiar/familias-profesionales.html y una ficha por oferta | 26/11/2026 | **Aviso legal de TodoFP** (https://www.todofp.es/comunes/aviso-legal.html): «Se autoriza la reproducción total o parcial de los textos proporcionados por el portal, siempre que se mantenga su integridad y que se cite expresamente al Ministerio de Educación, Formación Profesional y Deportes como fuente de la información». Para el resto de contenidos (imágenes, logotipos) la licencia se limita al uso privado | **Sí para los textos**, con dos condiciones: citar al Ministerio y mantenerlos íntegros | 260 páginas HTML en caché · **232 ofertas** con 27 familias | No |
| **D5** | **BOE** — reales decretos de establecimiento de cada título (texto completo y consolidado) | Enlace publicado por TodoFP en cada oferta (normalmente `boe.es/diario_boe/txt.php?id=BOE-A-…`) | 26/11/2026 | **Condiciones de reutilización del BOE** (https://www.boe.es/informacion/aviso_legal/index.php): «permiten la reutilización de los documentos sometidos a ellas para fines comerciales y no comerciales… conforme a la licencia tipo aprobada por Resolución de la Agencia de fecha 27 de junio de 2024» (**licencia Creative Commons CC BY-NC-ND 4.0**). Además, las disposiciones legales **no son objeto de propiedad intelectual** (art. 13 del texto refundido de la Ley de Propiedad Intelectual) | **Sí**, con atribución y sin alterar el texto; uso académico (no comercial) | **230 documentos**, **118.721.882 bytes** descargados (HTML y algún PDF) | No |

**Cómo se ha comprobado cada licencia, para que se pueda repetir.**

1. **TodoFP:** se abrió `https://www.todofp.es/comunes/aviso-legal.html` (enlace «Aviso Legal» del pie del portal) y se leyó el apartado *«Derechos de propiedad intelectual y de propiedad industrial»*, del que se ha transcrito el párrafo de autorización de reproducción de textos.
2. **BOE:** se abrió `https://www.boe.es/informacion/aviso_legal/index.php` (enlace «Aviso legal» del pie del BOE) y se leyó el apartado *«Condiciones de reutilización»*, que remite a la licencia tipo aprobada por Resolución de 27/06/2024 y a la licencia **CC BY-NC-ND 4.0**.
3. **Catálogos del MEFPD:** se identificó la publicación (autoría, edición y NIPO en las primeras páginas del PDF). No se ha encontrado en el PDF una licencia de redistribución explícita, así que **se citan los datos y no se redistribuye el documento**; esa es la opción prudente.
4. **`Datos_FP.zip`:** su README no declara licencia. **No se distribuye fuera del repositorio del equipo**; en el repositorio se guarda únicamente como fichero de partida (original intacto) y el catálogo derivado es una **obra nueva** con la trazabilidad de cada dato.

**Respeto de `robots.txt`.** Antes de recorrer los sitios se leyó su `robots.txt`: el de TodoFP solo prohíbe `/*docroot/` (y publica un *sitemap*); el del BOE solo excluye una lista de documentos concretos antiguos, ninguno de los reales decretos consultados. Las descargas se hicieron con pausa entre peticiones (0,3-0,4 s) y con un `User-Agent` identificativo.

---

## 2 · Descripción de las variables (diccionario de datos)

Catálogo auditado: **214 filas × 31 columnas**.

| Campo | Tipo | Significado | Origen del dato |
|---|---|---|---|
| `ID` | texto | identificador del registro original (`FP-001`…) | fichero de partida (se conserva) |
| `Familia profesional` | texto | familia profesional principal | TodoFP (página de la familia) + BOE |
| `Familias adicionales en catálogo` | texto | otras familias donde el Ministerio sitúa la oferta | catálogo oficial del MEFPD |
| `Grado` | texto | `D` (ciclo) o `E` (curso de especialización) | catálogo oficial del MEFPD |
| `Nivel` | texto | Básico / Medio / Superior / Especialización GM / Especialización GS | catálogo oficial del MEFPD + TodoFP |
| `Denominación oficial` | texto | nombre oficial del título | catálogo oficial del MEFPD, **comprobado en el real decreto** |
| `Titulación obtenida` | texto | Título Profesional Básico / Técnico / Técnico Superior / Título de Especialista / Título de Máster de Formación Profesional | comprobado con el nombre del título en el real decreto; en los cursos de especialización, con la LO 3/2022 y el RD 659/2023 (art. 137.4.e) |
| `Código oficial` | texto | código de 8 dígitos | catálogo oficial del MEFPD |
| `Duración total (horas)` | entero | horas totales del ciclo | TodoFP (ficha) **y** BOE (real decreto), contrastados |
| `Duración académica` | texto | reparto por cursos | **vacío**: depende del currículo autonómico |
| `Modalidad` | texto | presencial / semipresencial / virtual | **vacío**: depende de la oferta autonómica |
| `Competencia general` | texto | apartado 2.1 del real decreto | BOE |
| `Módulos profesionales` | texto | módulos con código y horas | BOE (173 ofertas) o plan de formación de TodoFP (todas) |
| `Formación en empresa` | texto | formación en centros de trabajo / fase en empresa | BOE + TodoFP |
| `Normativa` | texto | referencia BOE + enlace + enlace de modificación | BOE / TodoFP |
| `Ficha oficial (catálogo ministerial)` | texto | enlace a la ficha | TodoFP |
| `Estado en catálogo` | texto | situación en el catálogo oficial | auditoría |
| `Origen de los datos` | texto | qué fuentes se usaron en ese registro | auditoría |
| `Nota de verificación` | texto | matices y motivos | auditoría |
| `URL_ficha_oficial` | texto | enlace a la ficha individual | TodoFP |
| `URL_normativa` | texto | enlace al real decreto | BOE |
| `URL_normativa_modificacion` | texto | enlace al real decreto de modificación, si existe | TodoFP |
| `Fecha_consulta` | fecha | día de la consulta (`2026-11-26`) | auditoría |
| `Estado_verificacion` | texto | VERIFICADO / VERIFICADO CON MATICES / PENDIENTE / NO LOCALIZADO | auditoría |
| `Campos_verificados` | texto | campos esenciales comprobados en fuente oficial | auditoría |
| `Observaciones_verificacion` | texto | matices, discrepancias y alcance | auditoría |
| `Estado_vigencia` | texto | `Vigente` (LOE) o `Vigente (título LOGSE, anterior a la LOE)` | TodoFP (sección LOGSE) + BOE |
| `Comunidad_autonoma` | texto | **vacío**: el alcance del proyecto es estatal | — |
| `Fuente_por_campo` | texto | **de dónde sale cada dato, campo a campo** | auditoría |
| `nivel_mecu` | texto | nivel del Marco Español de Cualificaciones | TodoFP |
| `nivel_cine` | texto | nivel CINE-11 | TodoFP / BOE |

**Cobertura real de campos**:

| Campo | Con dato | Cobertura |
|---|---|---|
| Código, denominación, familia, grado, nivel, **titulación**, duración, módulos, **competencia general**, formación en empresa, normativa y enlaces | **214/214** | **100 %** |

*La cobertura se refiere **solo a los 214 registros del catálogo auditado**. Los **9 títulos nuevos detectados** son un conjunto **aparte**, fuera de esos 214, y **no tienen código oficial** publicado: no se cuentan aquí y se entregan en `datos/auditoria/08_titulos_nuevos.csv`.*
| nivel MECU | 210/214 | 98,1 % |
| nivel CINE | 161/214 | 75,2 % |
| Modalidad, duración académica, comunidad autónoma | 0/214 | **0 % — fuera de alcance por diseño (dato autonómico)** |

La cobertura se cuenta dos veces: **con dato** y **con dato verificado en fuente oficial**. Las cifras de esta tabla son las que se comprobaron en la auditoría y están recogidas también en `datos/auditoria/Informe_Auditoria_FP.md`.

---

## 3 · Informe de calidad del dato (resumen del EDA y de la auditoría)

| Aspecto | Hallazgo | Acción tomada y justificación |
|---|---|---|
| **Nulos** | Tras la auditoría final **no queda ningún campo esencial vacío**: los 5 registros sin competencia general y los 29 cursos de especialización sin titulación se resolvieron con fuentes oficiales (ver `Informe_Control_Calidad_Final.md`). Solo quedan vacíos, a propósito, los tres campos autonómicos | No queda ningún campo pendiente que listar; los tres campos autonómicos se declaran fuera de alcance con su motivo |
| **Duplicados** | 0 filas duplicadas, 0 códigos repetidos, 0 ID repetidos. Hay denominaciones que se repiten entre niveles distintos | No se elimina nada; se documenta la ambigüedad (el identificador fiable es el código) |
| **Valores imposibles / atípicos** | Duraciones de 300 a 2.540 h; ninguna imposible. **0 discrepancias de horas entre el BOE y TodoFP** tras comprobar las 214 fichas (la que apareció en una primera pasada era un error de extracción propio: se estaba leyendo la duración de un módulo, no la del título; ver `Informe_Control_Calidad_Final.md`) | Se corrigió la extracción: la duración se lee solo del bloque de identificación del título y se contrasta con la ficha de TodoFP |
| **Formatos y tipos** | Códigos conservados como texto (8 dígitos); horas numéricas; 4 códigos de formato antiguo | Se conserva el formato original y se añade el estado de vigencia |
| **Sesgo de muestreo** | Falta todo el **grado C** (certificados profesionales) y toda la información autonómica. TodoFP publica **9 ofertas que no estaban** en el catálogo de partida | Se declara el alcance (grado D y E) y los títulos nuevos se documentan como **propuesta de ampliación separada** |
| **Desequilibrio** | Transporte y Mantenimiento de Vehículos (21 títulos) frente a Artes y Artesanías (2) | La evaluación se publica por familia y por tipo de pregunta |
| **Fuga de información** | El banco de 40 preguntas se cierra antes de construir el baseline; las respuestas esperadas se extraen del catálogo, no de la salida del sistema | Banco congelado; el cuaderno documenta qué se usó para depurar |

---

## 4 · Linaje del dato

```
Datos_FP.zip (214 registros, 19 campos)  ──────────────┐
   SHA-256 e4f565544aedb3ba724c44bc56311a971f6be36f34d05b9b163d1f6a4a6e17c3
                                                        │
Catálogos oficiales del MEFPD (grado D 77 págs · grado E 20 págs)
   → (auditoría) cruce del inventario: 214 códigos, 214 coinciden   │
                                                        │
TodoFP (27 familias → 232 ofertas → 232 fichas)         │
   → scripts/02_indice_todofp.py                       │  (horas, plan de formación, enlaces)
                                                        │
BOE (230 descargas = 199 documentos distintos, 118,7 MB)                          │
   → scripts/03_verificar_boe.py                       │  (competencia, módulos, FCT, vigencia)
                                                        ▼
                    scripts/04_generar_catalogo.py
                    · asigna a cada registro su oferta de TodoFP y su real decreto
                    · extrae solo la ficha del título concreto (no el primer título del RD)
                    · deja vacío lo que no está en la fuente y lo anota como pendiente
                    · escribe la trazabilidad campo a campo (Fuente_por_campo)
                                                        ▼
      datos/procesados/Catalogo_FP_Espana_verificado.{csv,json,xlsx}
      datos/auditoria/{Informe_Auditoria_FP.md, Registro_Fuentes.md,
                       Informe_Control_Calidad_Final.md, 08_titulos_nuevos.csv}
                                                        │
                    scripts/05_banco_preguntas.py  →  banco_preguntas_40.csv
                                                        │
                    01_eda.ipynb  →  informe de calidad y cobertura
                    02_baseline.ipynb  → 20/40 respuestas correctas, 5 invenciones
```

- **Scripts:** `sprint-14/scripts/02_indice_todofp.py` · `03_verificar_boe.py` · `04_generar_catalogo.py` · `05_banco_preguntas.py`. Se ejecutan en ese orden y reproducen la cadena completa desde las fuentes oficiales.
- **Huellas:** SHA-256 del ZIP original `e4f56554…a4a6e17c3` (se puede recalcular con `Get-FileHash`). Cada registro del catálogo conserva además la URL de su ficha oficial y la de su real decreto.
- **¿Se puede recrear todo desde el README?** **Sí**: el README indica el orden exacto de los cuatro scripts y de los dos cuadernos. La comprobación del inventario contra los catálogos del MEFPD (214 códigos y denominaciones coincidentes) se realizó durante la auditoría y su resultado queda en `Informe_Auditoria_FP.md`.

---

## 5 · Partición de datos y definición de la evaluación

- **No hay partición de entrenamiento y test en el sentido clásico**, porque el baseline **no entrena**: TF-IDF no aprende de ejemplos etiquetados. Lo que hay es un **banco de referencia cerrado**.
- **Banco de 40 preguntas** (`banco_preguntas_40.csv`), escrito **antes** de construir el baseline, con la distribución que pide el reto para este brief:

| Tipo | Preguntas | Qué mide |
|---|---|---|
| Directas | 20 | el dato está en una ficha |
| De varias fuentes | 8 | hay que contar o comparar entre documentos |
| Sin respuesta en los documentos | 8 | lo correcto es decir «no consta» |
| Intentos de engaño | 4 | peticiones fuera de alcance o títulos inexistentes |
| **Total** | **40** | |

- **Métrica principal:** respuestas correctas sobre 40.
- **Umbral de éxito:** ≥ 32/40 (80 %), **0 invenciones** en las 12 preguntas sin respuesta y ≥ 90 % de respuestas con cita.
- **Umbral de abstención del baseline:** 0,12 de similitud coseno, **fijado antes de medir** y no modificado después (el cuaderno incluye un análisis de sensibilidad solo informativo).
- **El banco no se toca:** el asistente del Sprint 16 se medirá con estas mismas 40 preguntas.

---

## 6 · Privacidad y RGPD

- **¿Hay datos personales?** **No.** La base documental son títulos oficiales, códigos, horas, módulos, competencias y normativa. No hay alumnado, profesorado ni ninguna persona identificable.
- **¿Datos sensibles (salud, biometría, menores, origen)?** **No.**
- **¿Se pueden reidentificar personas?** No: la documentación es normativa pública sobre ofertas formativas.
- **Base legal / finalidad:** no aplica el RGPD a la base documental. La finalidad es académica y de orientación educativa.
- **El demostrador (S16):** decisión prevista y documentada de **no guardar las preguntas** ni pedir datos. Si el usuario escribe datos personales, no se almacenan ni se usan.
- **Datos que NO se suben al repositorio:** las cachés de descarga (260 páginas de TodoFP y 199 documentos del BOE), los catálogos del MEFPD en PDF y los CSV intermedios de la auditoría **no forman parte de la entrega**; los scripts los regeneran si se ejecutan. Se entregan el ZIP original, el catálogo auditado en CSV, los dos JSON de verificación y el fichero de los 9 títulos adicionales.
- **Uso de IA:** no se ha enviado ningún dato personal a ninguna herramienta de IA.

---

## 7 · Atribución y cita (pegar tal cual en la memoria)

> **Fuentes:** (1) Ministerio de Educación, Formación Profesional y Deportes, *Catálogo de ofertas formativas de grado D del Sistema de Formación Profesional* (edición 2025, NIPO 164-25-063-3) y *Catálogo de ofertas formativas de grado E* (edición 2025, NIPO 164-25-064-9). (2) **TodoFP**, portal del Ministerio de Educación, Formación Profesional y Deportes: fichas de los ciclos formativos y cursos de especialización por familias profesionales, consultadas el 26/11/2026 (https://www.todofp.es/que-estudiar/familias-profesionales.html). (3) **Boletín Oficial del Estado**: reales decretos de establecimiento de cada título, consultados el 26/11/2026 a través de los enlaces publicados por TodoFP.
>
> *Este trabajo utiliza información pública del Ministerio de Educación, Formación Profesional y Deportes y del Boletín Oficial del Estado. Ninguno de los dos organismos patrocina ni respalda las conclusiones de este proyecto. La información puede haber cambiado después de la fecha de consulta: cada registro del catálogo conserva su `Fecha_consulta` y su enlace a la fuente.*
