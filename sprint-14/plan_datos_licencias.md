# Plan de datos y licencias

**Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Proyecto:** Asistente de FP (Brief 3)
**Responsable de datos:** Nauzet · **Fecha de consulta de las fuentes:** 26/11/2026
**Última actualización del documento:** 28/11/2026 (versión 2, tras el dictamen GO del 26/11/2026)

> **Versión 2.** Aplica la **corrección obligatoria 4** del informe GO / NO-GO: documentar el origen de
> cada dato, **comprobar la licencia en la fuente con URL y texto**, aclarar el estado de la licencia
> CC BY 4.0 y responder sobre datos personales. Los añadidos van marcados **[C4]**.

> **Regla del proyecto:** sin licencia clara no hay proyecto (R2). El proyecto utiliza **tres fuentes oficiales de procedencia** —Catálogo del MEFPD, portal TodoFP y BOE—, organizadas en **cinco conjuntos de datos (D1–D5)**. Se reutilizan citando el organismo y la fecha de consulta.
> **No hay datos personales en ningún conjunto.**

---

## 1. Inventario de conjuntos de datos y fuentes oficiales: los nueve datos exigidos **[C4]**

**Criterio de contabilización:** se distinguen las fuentes oficiales de procedencia de los conjuntos descargados y procesados. Se contabilizan **3 fuentes oficiales** (Catálogo del MEFPD, TodoFP y BOE) y **5 conjuntos de datos** (D1–D5). D1 y D2 proceden del catálogo del MEFPD; D3 y D5, del portal TodoFP; D4, del BOE. D1–D4 forman parte de la reconstrucción principal de la base de datos; D5 se utiliza únicamente como conjunto complementario de verificación.

### D1 · Catálogo de ofertas formativas de grado D (edición 2026)

| Campo | Valor |
|---|---|
| **Nombre del conjunto** | Catálogo de ofertas formativas de grado D del Sistema de Formación Profesional |
| **Organismo responsable** | Ministerio de Educación, Formación Profesional y Deportes (MEFPD) · Secretaría General de Formación Profesional |
| **URL exacta** | `https://wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/catalogo-grados-d.pdf` |
| **Fecha de consulta** | **2026-11-26** |
| **Procedimiento de obtención** | Descarga con script reanudable (`descargar_datos.py`); lectura de los PDF con PyMuPDF por `scripts/01_extraer_catalogo.py`. **No hay copia manual.** |
| **Archivos / datos utilizados** | `datos/original/catalogo_oficial/catalogo-grados-d.pdf` (2,5 MB) → extraído a `datos/procesados/catalogo_oficial_registros.csv` (232 filas) |
| **Licencia y condiciones de uso** | Reutilización con cita de la fuente. Texto literal verificado en §2, D1 |
| **Datos personales** | **No** — es un inventario de títulos oficiales |
| **Limitaciones conocidas** | El PDF da el inventario (código, denominación, familia, nivel), **no** las características de cada título. Trae grafías anómalas («Mecanizado_loe») y una errata («sinietros»), que se conservan en `denominacion_catalogo` |

### D2 · Catálogo de ofertas formativas de grado E (edición 2026)

| Campo | Valor |
|---|---|
| **Nombre del conjunto** | Catálogo de ofertas formativas de grado E del Sistema de Formación Profesional |
| **Organismo responsable** | MEFPD · Secretaría General de Formación Profesional |
| **URL exacta** | `https://wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/catalogo-grados-e.pdf` |
| **Fecha de consulta** | **2026-11-26** |
| **Procedimiento de obtención** | Igual que D1 (`descargar_datos.py` + `scripts/01_extraer_catalogo.py`). Sin copia manual |
| **Archivos / datos utilizados** | `datos/original/catalogo_oficial/catalogo-grados-e.pdf` (2,2 MB) · `catalogo-familias.pdf` (12,4 MB) |
| **Licencia y condiciones de uso** | Ídem D1 (§2, D1) |
| **Datos personales** | **No** |
| **Limitaciones conocidas** | Ídem D1 |

### D3 · Fichas oficiales de cada título

| Campo | Valor |
|---|---|
| **Nombre del conjunto** | TodoFP · Fichas oficiales de títulos de Formación Profesional (grados D y E) |
| **Organismo responsable** | MEFPD · TodoFP |
| **URL exacta** | `https://www.todofp.es/que-estudiar/familias-profesionales/…` (238 fichas concretas, listadas en `datos/original/manifiesto_descargas.json`) |
| **Fecha de consulta** | **2026-11-26** (descarga registrada a las `22:13:41`) |
| **Procedimiento de obtención** | Descarga reanudable con `descargar_datos.py` → `scripts/02_extraer_todofp.py`. El manifiesto guarda las **238 rutas** exactas. Sin copia manual |
| **Archivos / datos utilizados** | `datos/original/todofp_html/` (238 páginas HTML) → `datos/procesados/todofp_*.csv` |
| **Licencia y condiciones de uso** | Reproducción de los **textos** con cita expresa al Ministerio. Texto literal verificado en §2, D3 |
| **Datos personales** | **No** — son fichas de títulos |
| **Limitaciones conocidas** | No publica horas por módulo; los códigos de módulo solo aparecen en parte de los módulos (1 045 de 1 586). **La licencia no cubre imágenes ni elementos gráficos**, por lo que no se redistribuye ninguna imagen |

### D4 · Reales decretos de establecimiento

| Campo | Valor |
|---|---|
| **Nombre del conjunto** | Reales decretos de establecimiento de los títulos de Formación Profesional |
| **Organismo responsable** | Agencia Estatal Boletín Oficial del Estado (BOE) |
| **URL exacta** | `https://www.boe.es/…` — 361 URLs concretas listadas en `datos/original/manifiesto_descargas.json` |
| **Fecha de consulta** | **2026-11-26** |
| **Procedimiento de obtención** | Los enlaces se toman de cada ficha de TodoFP y se descargan con `descargar_datos.py` → `scripts/03_extraer_boe.py`. Sin copia manual |
| **Archivos / datos utilizados** | `datos/original/boe_html/` (361 documentos HTML) → `datos/procesados/boe_*.csv` · tabla `normativas` (200 normas) |
| **Licencia y condiciones de uso** | Condiciones de reutilización de la sede electrónica del BOE. Texto literal verificado en §2, D4 |
| **Datos personales** | **No** |
| **Limitaciones conocidas** | Acceso automatizado limitado; el texto plano no siempre permite emparejar horas por módulo. 13 de 200 normas no tienen título legible en el documento descargado |

### D5 · Títulos LOGSE (uso restringido)

| Campo | Valor |
|---|---|
| **Nombre del conjunto** | Títulos LOGSE que TodoFP sigue mostrando |
| **Organismo responsable** | MEFPD · TodoFP |
| **URL exacta** | `https://www.todofp.es/que-estudiar/antiguos-titulos.html` |
| **Fecha de consulta** | **2026-11-26** |
| **Procedimiento de obtención** | Script `scripts/02_extraer_todofp.py` |
| **Archivos / datos utilizados** | Se usan **solo** para verificar 5 títulos del catálogo con código antiguo |
| **Licencia y condiciones de uso** | Ídem D3 |
| **Datos personales** | **No** |
| **Limitaciones conocidas** | **Fuera del alcance** como oferta nueva: no se incorporan a la base como títulos vigentes |

**Recuento definitivo del inventario:** **3 fuentes oficiales de procedencia y 5 conjuntos de datos (D1–D5)**. D1–D4 se utilizan en la reconstrucción principal; D5 tiene uso exclusivamente complementario.

### Fuente descartada

*Fichero `Datos_FP.zip` de entregas anteriores* (los **214 registros y 15 campos sin origen documentado** que detectó el dictamen): **desestimado como fuente**. Su inventario era incompleto y sus campos de horas, módulos y normativa figuraban como pendientes y sin procedencia. El proyecto se reconstruyó íntegramente desde D1–D4:
- los **214 títulos** se sustituyen por **223** extraídos del catálogo oficial (185 de Grado D + 38 de Grado E), cobertura verificada **223/223 = 100 %**;
- los **15 campos sin origen** se sustituyen por campos extraídos con script, con `fuente_id` y URL en cada registro.

---

## 2. **[C4]** Verificación de la licencia EN LA FUENTE y clasificación

Las páginas siguientes se consultaron el **2026-11-28** y de ellas se transcribe el texto que autoriza la
reutilización. **No se atribuye ninguna licencia que no esté escrita en la fuente.**

### 2.1 · Clasificación de las tres fuentes oficiales

La clasificación de licencias se realiza por fuente oficial de procedencia, no contando cada conjunto D1–D5 como una licencia independiente. Los cinco conjuntos se agrupan en tres fuentes: Catálogo del MEFPD (D1 y D2), TodoFP (D3 y D5) y BOE (D4).

Categorías admitidas: **CC0 / dominio público** · **CC BY** · **CC BY-NC** · **Sin licencia indicada**.

| Fuente | Categoría | Qué declara la fuente | URL de la evidencia |
|---|---|---|---|
| **MEFPD** · Catálogo de ofertas formativas (grados D y E) | **Sin licencia indicada** | No declara Creative Commons ni dominio público. Declara sus propias condiciones generales de reutilización: «La reutilización de esta información podrá tener objeto comercial o no comercial y se realizará siempre bajo las siguientes condiciones generales: Se prohíbe expresamente desnaturalizar el sentido de la información. Debe citarse la fuente…» | <https://todofp.es/buscadorgradosfp/avisoLegal/ES> |
| **TodoFP** · Fichas oficiales de los títulos | **Sin licencia indicada** | No declara Creative Commons ni dominio público. Declara: «Se autoriza la reproducción total o parcial de los textos proporcionados por el portal, siempre que se mantenga su integridad y que se cite expresamente al Ministerio…» | <https://www.todofp.es/comunes/aviso-legal.html> |
| **BOE** · Reales decretos de establecimiento | **Sin licencia indicada** | No declara Creative Commons para estos documentos. Declara sus condiciones de reutilización «conforme a la licencia tipo aprobada por Resolución de la Agencia de fecha 27 de junio de 2024», que permite la reutilización «para fines comerciales y no comerciales» | <https://www.boe.es/informacion/aviso_legal/index.php> |

**Conclusiones de la clasificación**

- **Ninguna de las tres fuentes usa una licencia Creative Commons** ni está en dominio público. Las tres
  se rigen por **condiciones propias de reutilización** que **sí autorizan** el uso académico con cita.
- **Información pública no es lo mismo que dominio público.** Que un documento sea accesible y reutilizable
  no significa que se pueda usar sin condiciones: hay que mantener la integridad del texto, citar la fuente
  y no sugerir que el organismo patrocina el trabajo.
- **La única licencia Creative Commons que aparece es CC BY-NC-ND 4.0, y no se aplica a este proyecto:** el
  aviso legal del BOE la reserva a las obras de su **Biblioteca Jurídica Digital**, que el proyecto no usa.
  **No se ha clasificado ninguna fuente como CC BY ni como CC BY-NC.** Esa conclusión sale de leer los tres
  avisos legales citados, no de una suposición.

### 2.2 · Texto literal de cada aviso legal

### D3 · TodoFP — Comprobado ✔

- **URL verificada:** <https://www.todofp.es/comunes/aviso-legal.html>
- **Texto literal** (apartado «1. Derechos de propiedad intelectual y de propiedad industrial»):
  > «Se autoriza la reproducción total o parcial de los textos proporcionados por el portal, siempre que se
  > mantenga su integridad y que se cite expresamente al Ministerio de Educación, Formación Profesional y
  > Deportes como fuente de la información. Para el resto de contenidos la licencia de uso se limita a la
  > descarga por parte del usuario de dicho contenido y el uso privado del mismo, siempre que los citados
  > contenidos permanezcan íntegros, quedando su uso, reproducción, distribución, comunicación pública,
  > transformación o cualquier otra actividad similar o análoga, totalmente prohibidos salvo que medie
  > expresa autorización del Ministerio de Educación, Formación Profesional y Deportes.»
- **Qué implica para el proyecto:** se reutilizan **solo los textos** de las fichas (denominación, duración,
  requisitos, módulos, perfiles), manteniéndolos íntegros y citando al Ministerio. **No se redistribuye
  ninguna imagen, logotipo ni elemento gráfico**, porque la licencia no los cubre.

### D1 / D2 · Catálogo de ofertas formativas del MEFPD — Comprobado ✔

- **URL verificada:** <https://todofp.es/buscadorgradosfp/avisoLegal/ES> (aviso legal del servicio de
  consulta del catálogo, que es el que sirve los datos de `gencatalogosfpwsr`)
- **Texto literal:**
  > «La reutilización de esta información podrá tener objeto comercial o no comercial y se realizará siempre
  > bajo las siguientes condiciones generales: Se prohíbe expresamente desnaturalizar el sentido de la
  > información. Debe citarse la fuente de la información objeto de reutilización. Esta cita podrá realizarse
  > de la siguiente manera: *Fuente: Catálogo de datos del Ministerio de Educación, Formación Profesional y
  > Deportes (educacionfpydeportes.gob.es)*, si no se realiza ningún tratamiento de los datos; *Elaboración
  > propia con datos extraídos del catálogo de datos del Ministerio de Educación, Formación Profesional y
  > Deportes (educacionfpydeportes.gob.es)*, en caso de que se realice tratamiento de los datos. Debe
  > mencionarse la fecha de la última actualización de la información objeto de reutilización, siempre y
  > cuando estuviera incluida en el original. No se podrá indicar, insinuar o sugerir que el Ministerio de
  > Educación, Formación Profesional y Deportes participa, patrocina o apoya la reutilización que se lleve a
  > cabo con la información. […] Se prohíbe la reproducción total o parcial de los contenidos de la
  > [aplicación] sin citar su origen o solicitar autorización.»
- **Qué implica para el proyecto:** la reutilización **está autorizada** para uso comercial y no comercial,
  con tres obligaciones que se cumplen: **(1)** no desnaturalizar el sentido de la información (el asistente
  cita el texto y enlaza a la fuente, no lo reescribe como propio); **(2)** citar la fuente con la fórmula de
  **«elaboración propia con datos extraídos»**, porque el proyecto **sí** transforma los datos — se aplica en
  §7; **(3)** no sugerir patrocinio del Ministerio — el proyecto no lo hace.
- **Limitación declarada por la propia fuente:** «los datos ofrecidos en este sitio pueden en algún caso no
  ser correctos […] no puede garantizarse que el contenido esté libre de errores». El asistente muestra el
  enlace oficial precisamente para que la persona pueda verificar el dato.

### D4 · BOE — Comprobado ✔

- **URL verificada:** <https://www.boe.es/informacion/aviso_legal/index.php>
- **Texto literal** (apartado «Condiciones de reutilización»):
  > «Las condiciones de reutilización de la información disponible en la sede electrónica de la Agencia Estatal
  > Boletín Oficial del Estado son las siguientes, conforme a la licencia tipo aprobada por Resolución de la
  > Agencia de fecha 27 de junio de 2024.»
  >
  > «Tercera. Autorización de reutilización y cesión no exclusiva de derechos de propiedad intelectual. Las
  > presentes condiciones permiten la reutilización de los documentos sometidos a ellas para fines comerciales
  > y no comerciales, siempre que dicho uso no constituya una actividad administrativa pública y que se realice
  > una utilización diligente de los contenidos […]»
- **Qué implica para el proyecto:** reutilización **autorizada** con uso diligente y sin atribuirle al BOE un
  carácter oficial del que el proyecto carece.

### Estado de la licencia CC BY 4.0 que el dictamen dejó pendiente **[C4]**

El dictamen señalaba una **licencia CC BY 4.0 sin comprobar**. Revisadas las condiciones aplicables a los **cinco conjuntos D1–D5**, agrupados en **tres fuentes oficiales**:

- **Ninguna de las tres fuentes oficiales declara CC BY 4.0**, ni CC BY, ni CC BY-NC, ni CC0 (ver la clasificación
  de §2.1). TodoFP autoriza la reproducción de textos con cita; el catálogo del MEFPD se rige por el aviso
  legal del servicio de consulta; el BOE usa la licencia tipo de su Resolución de 27 de junio de 2024.
- **La única referencia a Creative Commons aparece en el BOE y no se aplica a este proyecto:** el propio
  aviso legal indica que las obras de la **Biblioteca Jurídica Digital** se distribuyen bajo
  «**Creative Commons CC BY NC ND 4.0**», salvo indicación contraria. **El proyecto no usa la Biblioteca
  Jurídica Digital**: usa los documentos del diario oficial y de legislación consolidada, sujetos a las
  condiciones generales de reutilización.
- **Conclusión: CC BY 4.0 no es la licencia de estos datos y no debe citarse como tal.** La atribución
  correcta es la de §7.

---

## 3. **[C4]** Las tres licencias, que no se confunden

| Qué | Régimen | Dónde se documenta |
|---|---|---|
| **Datos** (catálogo, fichas y reales decretos) | **Sin licencia indicada** en la fuente (sin Creative Commons). Se rigen por las condiciones propias de reutilización con cita, transcritas en §2 | §1, §2, §7 y §8 |
| **Código** (scripts, cuadernos, banco de preguntas) | **MIT License**, para el código original del EQUIPO AZUL | `README.md` §10 |
| **Documentación** (ficha, plan de datos, backlog, riesgos, autoevaluaciones) | **MIT License** para lo redactado por el equipo; los textos oficiales citados conservan las condiciones de su fuente, no la MIT | `README.md` §10 |

**Por qué el código puede ir en MIT y los datos no.** La licencia del código la elige quien lo escribe: el
EQUIPO AZUL. La de los datos **no**: los datos son de un tercero y conservan las condiciones de su fuente.
**No se atribuye la MIT a los datos de MEFPD, TodoFP ni BOE**, y ninguno de esos organismos ha licenciado
su información como Creative Commons.

**Compatibilidad de la MIT con las dependencias.** `pandas`, `numpy`, `nbformat`, `nbclient` e `ipykernel`
son BSD; `matplotlib` es PSF; todas son permisivas y compatibles con MIT. La única con licencia copyleft es
**PyMuPDF (AGPL-3.0)**, que se usa sin modificar y solo en `scripts/01_extraer_catalogo.py` para leer los
PDF del catálogo: los cuadernos, la base de datos y la evaluación del banco no dependen de ella. Si el
equipo distribuyera una aplicación empaquetada con PyMuPDF dentro, tendría que cumplir la AGPL-3.0 para ese
componente o usar su licencia comercial. El detalle está en `README.md` §10.

---

## 4. **[C4]** Procedencia registro a registro

El dictamen pedía saber de dónde sale **cada** registro. Es rastreable en dos niveles:

**a) Columna `fuente_id` en la base de datos** (tabla `fuentes`; sus identificadores técnicos deben distinguirse del recuento institucional de 3 fuentes y del inventario de 5 conjuntos D1–D5):

> **Nota de consistencia del inventario técnico:** el documento original indica que la tabla `fuentes` contiene 4 filas, mientras que en el inventario de procedencia se describen tres identificadores (`F1_CATALOGO`, `F2_TODOFP` y `F3_BOE`). Este dato técnico no cambia el recuento institucional de 3 fuentes y 5 conjuntos, pero conviene comprobar en la base de datos cuál es la cuarta fila y documentarla o corregir el número de filas.

| Tabla | Registros | `fuente_id` | Fuente |
|---|---:|---|---|
| `ensenanzas` | 223 | 223/223 | F2_TODOFP |
| `modulos` | 1 586 | 1 586/1 586 | F3_BOE (1 485) + F2_TODOFP (101) |
| `requisitos_acceso` | 2 501 | 2 501/2 501 | F2_TODOFP |
| `normativas` | 200 | 200/200 | F3_BOE |
| `familias` | 27 | 27/27 | F2_TODOFP |
| `continuacion_estudios` | 1 345 | 1 345/1 345 | F2_TODOFP |
| `acceso_especializacion` | 281 | 281/281 | F2_TODOFP |
| `ensenanza_modulo` / `ensenanza_familia` | 3 053 / 232 | relación | hereda la fuente de las tablas que une |

**b) Enlace al documento concreto de cada registro:** cada título lleva su `url_ficha_oficial`
(**223/223**) y su `url_normativa`; cada norma lleva su `url_oficial` (**200/200**). El manifiesto de
descarga guarda además las **238 rutas** de ficha de TodoFP y las **361 URLs** del BOE, con la fecha
`2026-11-26T22:13:41`.

> Comprobable: `SELECT fuente_id, COUNT(*) FROM ensenanzas GROUP BY fuente_id;` → `F2_TODOFP | 223`.

---

## 5. Descripción de las variables (diccionario de datos)

**Denominadores:** los campos de `ensenanzas` se miden sobre **223 títulos**; los de `modulos` sobre **1 586 módulos**; los de `normativas` sobre **200 normas**. No son comparables entre sí.

### 5.1 Títulos (`ensenanzas`, N = 223)
| Variable | Tipo | Unidad | Significado | Valores válidos | % nulos |
|---|---|---|---|---|---|
| `codigo_oficial` | texto | — | Código del título en el catálogo del Ministerio | 8 dígitos `12[1-5]XXXXX` | 0 % |
| `denominacion` | texto | — | Denominación normalizada | — | 0 % |
| `rotulo_oficial` | texto | — | Rótulo legal completo | «Técnico Superior en …», «Título Profesional Básico en …», «Curso de especialización …» | 0 % |
| `grado` | texto | — | Grado del sistema | `D` (ciclos) · `E` (especialización) | 0 % |
| `nivel` | entero | — | Nivel del Catálogo Nacional | 1 · 2 · 3 | 0 % |
| `nivel_etiqueta` | texto | — | Etiqueta del nivel | Básico · Medio · Superior | 0 % |
| `tipo_ensenanza` | texto | — | Tipo | `ciclo_formativo` · `curso_especializacion` | 0 % |
| `titulacion_obtenida` | texto | — | Título que se obtiene *(derivado del rótulo)* | Técnico Superior · Técnico · Título Profesional Básico · Especialista · Máster de FP | 0 % |
| `duracion_horas` | entero | horas | Duración total del ciclo | 300 – 2 540 (media 1 767,8) | 0 % |
| `competencia_general` | texto | — | Competencia general y profesionales | — | 0 % |
| `perfiles_profesionales` | texto | — | Salidas profesionales | lista separada por ` \| ` | 1,8 % (4 títulos) |
| `url_ficha_oficial` | texto | URL | Ficha oficial de verificación | URL absoluta | 0 % |
| `incluye_fct` | entero | — | Tiene formación en empresa | 0 · 1 | 0 % ⚠️ **no fiable** (§6) |
| `fuente_id` | texto | — | Fuente de procedencia | `F1_CATALOGO` · `F2_TODOFP` · `F3_BOE` | 0 % |
| `estado_vigencia` | texto | — | Vigencia | `vigente` | 0 % |

### 5.2 Módulos (`modulos`, N = 1 586)
| Variable | Tipo | Unidad | Significado | Valores válidos | % nulos |
|---|---|---|---|---|---|
| `denominacion` | texto | — | Nombre del módulo | — | 0 % |
| `codigo` | texto | — | Código oficial del módulo | 4 dígitos | **34,1 %** (541/1 586 sin código) |
| `horas` | entero | horas | Horas del módulo | — | **97,9 %** ⚠️ se conserva, **no se usa** |

### 5.3 Relaciones y registros dependientes
| Variable | Tabla | N | Significado | Cobertura |
|---|---|---|---|---|
| `ensenanza_id` + `familia_id` + `es_principal` | `ensenanza_familia` | 232 (223 principales + 9 adicionales) | Familia(s) de cada título | 100 % |
| `ensenanza_id` + `modulo_id` | `ensenanza_modulo` | 3 053 | Módulos de cada título | 100 % |
| `curso_id` + `ciclo_id` + `nivel_ciclo` | `acceso_especializacion` | 281 | Ciclo que da acceso a un curso | 38/38 cursos cubiertos |
| `texto` + `tipo` | `requisitos_acceso` | 2 501 | Requisitos de acceso (2 220 generales + 281 concretos) | 100 % |
| `texto` | `continuacion_estudios` | 1 345 | «¿Y después qué?» (220 títulos) | 98,7 % de títulos |

### 5.4 Normativa (`normativas`, N = 200)
| Variable | Significado | Cobertura | Uso |
|---|---|---|---|
| `url_oficial` | Enlace a la norma | **200/200 (100 %)** | Siempre |
| `id_boe` | Identificador BOE | 189/200 (94,5 %) | Solo si existe |
| `titulo` | Título de la disposición | **187/200 (93,5 %)** con título real; 13 sin él | **Solo si `NOT LIKE 'http%'`** |
| `numero_norma` | Número del real decreto | 186/200 (93 %) | Solo si existe |

---

## 6. Informe de calidad del dato (resumen del EDA)

| Aspecto | Hallazgo | Acción tomada y justificación |
|---|---|---|
| **Nulos** | `modulos.horas` al 97,9 % y `normativas.titulo` legible al 93,5 % (13 normas sin título) | Se conservan; `horas` se excluye de las respuestas y el título de norma se sustituye por «Norma oficial» con enlace |
| **Duplicados** | 0 códigos oficiales repetidos; 0 relaciones duplicadas. El catálogo tiene 232 filas para 223 títulos porque 9 títulos se ofertan en dos familias | Se modela como relación N:M (`ensenanza_familia`), no como duplicado |
| **Valores imposibles / outliers** | Duraciones entre 300 y 2 540 h. El máximo corresponde a un ciclo de Grado Superior con módulos de especialidad; no es un error de captura | Se conserva; el EDA comprueba que la distribución por nivel es coherente |
| **Formatos y tipos** | El PDF del catálogo trae grafías anómalas («Mecanizado_loe», «Carpintería y mueble fpb») y una errata («sinietros») | Se conserva la grafía original en `denominacion_catalogo` y se normaliza `denominacion` |
| **Sesgo de muestreo** (¿quién o qué falta?) | El catálogo es **estatal**: no incluye la oferta de cada comunidad autónoma ni los centros. Hay familias con 2 títulos y otras con 22 | **Limitación declarada**: el asistente responde sobre el catálogo estatal, no sobre la oferta autonómica |
| **Desequilibrio de clases / periodos** | Fuerte desequilibrio por familia (Transporte y Mantenimiento de Vehículos 22 frente a Industrias Extractivas 2). No hay periodo temporal | Se analiza en el EDA; el baseline se evalúa también por familia para no ocultar el desequilibrio |
| **Fuga de datos potencial** | No aplica en el sentido clásico. Riesgo equivalente: **construir las preguntas con las mismas cadenas que usa el recuperador**, lo que inflaría la métrica | El banco se redacta con formulaciones distintas y se separa en desarrollo (24) y test (16) **antes** de medir |
| **Trazabilidad** | Cada registro apunta a su fuente (`fuente_id`) y cada título a su ficha oficial | 223/223 títulos con `url_ficha_oficial` |

---

## 7. Linaje del dato y atribución

```
D1/D2 Catálogo Nacional de Ofertas (PDF) ─┐
D3    Fichas TodoFP (HTML)                ├→ descarga (descargar_datos.py, 2026-11-26)
D4    Reales decretos BOE (HTML)         ─┘        ↓
                                          original/ sin modificar + manifiesto_descargas.json (fecha y URLs)
                                                   ↓
                              scripts/01,02,03 → procesados/ (CSV + JSON)
                                                   ↓
                              scripts/04 → datos/db/asistente_fp.sqlite  (fuente_id por registro)
                                                   ↓
                              scripts/05,06,07,08 → validación, inventario, informes
                                                   ↓
                              banco_preguntas.csv → cuadernos 01_eda.ipynb y 02_baseline.ipynb
```

- **Script de descarga:** `sprint-14/descargar_datos.py` (reanudable; conserva los originales).
- **Huella del conjunto final:** se calcula en el EDA sobre la tabla `ensenanzas` (`01_eda.ipynb` §8).
- **¿Se puede recrear todo desde el README?** **Sí**: descarga → pipeline → base de datos → cuadernos.

### Atribución (para pegar tal cual en la memoria)

> **Fuente:** Catálogo de datos del **Ministerio de Educación, Formación Profesional y Deportes** (educacionfpydeportes.gob.es).
>
> **Elaboración propia con datos extraídos del catálogo de datos del Ministerio de Educación, Formación Profesional y Deportes** (educacionfpydeportes.gob.es). *Catálogo de ofertas formativas de grado D y grado E del Sistema de Formación Profesional*, edición 2026. Consultados el 26/11/2026 en `https://wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/`.
>
> **Ministerio de Educación, Formación Profesional y Deportes.** *TodoFP · Fichas oficiales de títulos de Formación Profesional*. Consultadas el 26/11/2026 en `https://www.todofp.es/`. Reproducción de textos conforme al aviso legal de TodoFP, que autoriza la reproducción total o parcial de los textos **manteniendo su integridad y citando expresamente al Ministerio** como fuente.
>
> **Agencia Estatal Boletín Oficial del Estado.** Reales decretos de establecimiento de los títulos de Formación Profesional. Consultados el 26/11/2026 en `https://www.boe.es/`. Reutilización conforme a las condiciones de reutilización de la sede electrónica del BOE (licencia tipo aprobada por Resolución de la Agencia de 27 de junio de 2024).
>
> Este proyecto **no** cuenta con el patrocinio ni la participación del Ministerio de Educación, Formación Profesional y Deportes, y no se le atribuye la responsabilidad del uso que se hace de los datos reutilizados.

---

## 8. Privacidad y RGPD **[C4]**

Respuesta explícita a la pregunta del dictamen («responded en el plan de datos si hay datos personales»):

- **¿Hay datos personales?** **No.** Ninguna de las fuentes contiene datos de personas: son catálogos de títulos, módulos y normas. **Comprobado** en las 223 enseñanzas, 1 586 módulos, 2 501 requisitos, 200 normas y 1 345 líneas de continuación: no hay nombres, DNI/NIE, correos, teléfonos ni direcciones de personas.
- **¿Datos de menores, salud, biometría u otras categorías especiales?** **No.**
- **¿Se pueden reidentificar personas a partir de los datos o de las salidas?** **No.** Las salidas son títulos oficiales y enlaces públicos.
- **Consultas de los usuarios:** el demostrador **no almacenará** las preguntas ni identificadores. No hay cuentas ni sesiones persistentes.
- **Datos que no se suben al repositorio:** ninguno de los originales contiene datos personales.

---

## 9. Partición del banco de evaluación

- **Estrategia:** partición fija del banco de preguntas, **estratificada por tipo**, no aleatoria simple. El «conjunto de datos» del modelo es el catálogo completo (no se entrena un clasificador); lo que se parte es el **banco de 40 preguntas** con respuesta conocida.
- **Tamaños:** desarrollo **24** · test **16**. **El test no se toca hasta que haya un modelo candidato, y entonces se mira una sola vez.**
- **Por qué evita fugas:** las preguntas se escriben con formulaciones que **no** copian las cadenas almacenadas, y la partición se fija en `02_baseline.ipynb` **antes** de calcular ninguna métrica. Con solo 40 preguntas, mezclar desarrollo y test inflaría el resultado de forma engañosa.
- **No hay serie temporal**, por lo que no procede partición temporal.

---

## 10. Campos aprobados para el Asistente de FP (decisión del cliente, 26/11/2026)

| Grupo | Contenido | Tratamiento |
|---|---|---|
| **A · Uso en la primera versión** | identificación del título, grado/nivel, familia(s), duración, titulación obtenida, competencia general, perfiles, módulos, requisitos de acceso, relaciones de acceso, continuación de estudios, enlaces de verificación y fuentes | Se muestran en las respuestas |
| **B · Conservados y no usados inicialmente** | `modulos.horas`, `modulos.es_fct`, `modulos.es_optativo`, `incluye_fct`, `normativas.fecha`, `estado_vigencia`, `denominacion_catalogo`, `observaciones`, `url_curriculo`, `url_modificacion_norma`, `codigo_catalogo`, `slug_todofp`, claves de soporte | Permanecen en la base; **sus valores incompletos no se interpretan como ausencia real** de FCT ni de optatividad |
| **C · Solo si están verificados** | `modulos.codigo` (65,9 %), `normativas.numero_norma` (93 %), `normativas.titulo` (93,5 %) y `normativas.id_boe` (94,5 %) | Se muestran solo con valor verificado; en otro caso se omite el campo |

**Regla de presentación de normativa:** el asistente **nunca** muestra una URL como título de una disposición legal. Si el título no es verificable, muestra la etiqueta **«Norma oficial»** enlazando a `url_oficial`. El filtrado se aplica en la consulta (`titulo NOT LIKE 'http%'`), **sin modificar los valores originales**.

---

## 11. Estado de la corrección 4

| Requisito del dictamen | Estado | Dónde |
|---|---|---|
| Origen de cada conjunto de datos | ✔ | §1 |
| Origen de cada registro (página, documento o descarga) | ✔ | §4 |
| Fecha de obtención | ✔ | §1 y manifiesto `2026-11-26T22:13:41` |
| Procedimiento de extracción | ✔ | §1 y §7 |
| ¿Copia manual o con scripts? | ✔ **Scripts** | §1 (los cinco conjuntos) |
| Scripts guardados | ✔ | `descargar_datos.py` + `scripts/01`–`04` |
| URL de la fuente | ✔ | §1 y §7 |
| **Licencia con URL y texto, en TodoFP** | ✔ Comprobada | §2, D3 |
| **Licencia con URL y texto, en MEFPD** | ✔ Comprobada | §2, D1/D2 |
| **Licencia con URL y texto, en BOE** | ✔ Comprobada | §2, D4 |
| Estado de la licencia CC BY 4.0 | ✔ Aclarado: **no aplica** | §2 |
| ¿Hay datos personales? | ✔ **No** | §8 |
| Las tres licencias diferenciadas (datos / código / documentación) | ✔ | §3 |
| Clasificación de cada fuente en las categorías del informe | ✔ | §2.1 |

**Nota de corrección.** En una revisión anterior la licencia del catálogo del MEFPD quedó marcada como no
verificable porque la ruta del servicio devolvía «página no encontrada». **Se ha localizado el aviso legal
del servicio de consulta del catálogo** (`https://todofp.es/buscadorgradosfp/avisoLegal/ES`) y su texto está
transcrito en §2. La corrección 4 queda **cerrada por completo**.

REVISADO 30/11/2026
