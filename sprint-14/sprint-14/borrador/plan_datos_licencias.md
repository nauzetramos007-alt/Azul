# Plan de datos y licencias

**Proyecto:** Asistente de FP (equipo AZUL) · **Responsable de datos:** Nauzet ·
**Última actualización:** 26/11/2026

> Sin licencia clara no hay proyecto (R2). Las cuatro fuentes de este proyecto son
> de la administración pública española y se reutilizan citando el organismo y la
> fecha de consulta. **No hay datos personales en ningún conjunto.**

## 1. Inventario de fuentes

| ID | Nombre del conjunto | Fuente / enlace | Fecha de descarga | Licencia | ¿Permite uso académico / redistribución? | Formato y tamaño | ¿Datos personales? |
|---|---|---|---|---|---|---|---|
| D1 | Catálogo de ofertas formativas de grado D (ed. 2026) | API Catálogo Nacional de Ofertas (MEFPD) · `wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/catalogo-grados-d.pdf` | 2026-11-26 | Reutilización con cita de la fuente (administración pública) | Sí, citando organismo y fecha | PDF · 2,5 MB | **No** |
| D2 | Catálogo de ofertas formativas de grado E (ed. 2026) | `…/catalogo-grados-e.pdf` | 2026-11-26 | Ídem | Sí, citando | PDF · 2,2 MB | **No** |
| D3 | Fichas oficiales de cada título (grados D y E) | TodoFP (MEFPD) · `todofp.es/que-estudiar/familias-profesionales/…` | 2026-11-26 | Reutilización con cita de la fuente | Sí, citando | HTML · 238 páginas | **No** |
| D4 | Reales decretos de establecimiento | BOE · enlaces publicados en cada ficha de TodoFP | 2026-11-26 | Reutilización con cita (datos abiertos BOE) | Sí, citando | HTML · 361 páginas | **No** |

**Fuentes descartadas como primarias:**
- *Títulos LOGSE de TodoFP*: se usan **solo** para verificar 5 títulos del catálogo con código antiguo; no se incorporan como ofertas nuevas.
- *Catálogo de grados A, B y C*: **fuera del alcance** de esta primera versión.
- *Fichero `Datos_FP.zip` de entregas anteriores*: desestimado como fuente. Su inventario (214 títulos) estaba incompleto y sus campos de horas, módulos y normativa figuraban como pendientes.

Copia íntegra de los originales en `sprint-14/datos/original/` (no se modifica ninguno).

## 2. Descripción de las variables (diccionario de datos)

**Denominadores:** la cobertura de los campos de `ensenanzas` se mide sobre **223 títulos**; la de los campos de `modulos` sobre **1586 módulos**; la de `normativas` sobre **200 normas**. No son comparables entre sí.

### 2.1 Títulos (`ensenanzas`, N = 223)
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
| `duracion_horas` | entero | horas | Duración total del ciclo | 300 – 2540 (media 1767,8) | 0 % |
| `competencia_general` | texto | — | Competencia general y profesionales | — | 0 % |
| `perfiles_profesionales` | texto | — | Salidas profesionales | lista separada por ` \| ` | 0 % |
| `url_ficha_oficial` | texto | URL | Ficha oficial de verificación | URL absoluta | 0 % |
| `incluye_fct` | entero | — | Tiene formación en empresa | 0 · 1 | 0 % ⚠️ **no fiable** (ver §3) |
| `estado_vigencia` | texto | — | Vigencia | `vigente` | 0 % |

### 2.2 Módulos (`modulos`, N = 1586)
| Variable | Tipo | Unidad | Significado | Valores válidos | % nulos |
|---|---|---|---|---|---|
| `denominacion` | texto | — | Nombre del módulo | — | 0 % |
| `codigo` | texto | — | Código oficial del módulo | 4 dígitos | **34,1 %** (1045/1586 sin código) |
| `horas` | entero | horas | Horas del módulo | — | **97,9 %** ⚠️ se conserva, **no se usa** |

### 2.3 Relaciones y registros dependientes
| Variable | Tabla | N | Significado | Cobertura |
|---|---|---|---|---|
| `ensenanza_id` + `familia_id` + `es_principal` | `ensenanza_familia` | 232 (223 principales + 9 adicionales) | Familia(s) de cada título | 100 % |
| `ensenanza_id` + `modulo_id` | `ensenanza_modulo` | 3053 | Módulos de cada título | 100 % |
| `curso_id` + `ciclo_id` + `nivel_ciclo` | `acceso_especializacion` | 281 | Ciclo que da acceso a un curso | 38/38 cursos cubiertos |
| `texto` + `tipo` | `requisitos_acceso` | 2501 | Requisitos de acceso (2 220 generales + 281 concretos) | 100 % |
| `texto` | `continuacion_estudios` | 1345 | «¿Y después qué?» (220 títulos) | 98,7 % de títulos |

### 2.4 Normativa (`normativas`, N = 200)
| Variable | Significado | Cobertura | Uso |
|---|---|---|---|
| `url_oficial` | Enlace a la norma | **200/200 (100 %)** | Siempre |
| `id_boe` | Identificador BOE | 189/200 (94,5 %) | Solo si existe |
| `titulo` | Título de la disposición | **187/200 (93,5 %)** tienen título real; 13 no lo tienen | **Solo si `NOT LIKE 'http%'`** |
| `numero_norma` | Número del real decreto | 186/200 (93 %) | Solo si existe |

## 3. Informe de calidad del dato (resumen del EDA)

| Aspecto | Hallazgo | Acción tomada y justificación |
|---|---|---|
| **Nulos** | `modulos.horas` al 97,9 % y `normativas.titulo` legible al 93,5 % (13 normas sin título) | Se conservan; `horas` se excluye de las respuestas y el título de norma se sustituye por «Norma oficial» con enlace |
| **Duplicados** | 0 códigos oficiales repetidos; 0 relaciones duplicadas. El catálogo tiene 232 filas para 223 títulos porque 9 títulos se ofertan en dos familias | Se modela como relación N:M (`ensenanza_familia`), no como duplicado |
| **Valores imposibles / outliers** | Duraciones entre 300 y 2540 h. El máximo (2540 h) corresponde a un ciclo de Grado Superior con módulos de especialidad; no es un error de captura | Se conserva; se comprueba en el EDA que la distribución por nivel es coherente |
| **Formatos y tipos** | El PDF del catálogo trae grafías anómalas («Mecanizado_loe», «Carpintería y mueble fpb») y una errata («sinietros») | Se conserva la grafía original en `denominacion_catalogo` y se normaliza `denominacion`. Ver corrección del 26/11 del registro 12341601 |
| **Sesgo de muestreo** (¿quién o qué falta?) | El catálogo es **estatal**: no incluye la oferta de cada comunidad autónoma ni los centros que imparten cada título. Hay familias con 2 títulos y otras con 22 | **Limitación declarada**: el asistente responde sobre el catálogo estatal, no sobre la oferta autonómica |
| **Desequilibrio de clases / periodos** | Fuerte desequilibrio por familia (Transporte y Mantenimiento de Vehículos 22 vs. Industrias Extractivas 2). No hay periodo temporal | Se analiza en el EDA; el baseline se evalúa también por familia para no ocultar el desequilibrio |
| **Fuga de datos potencial** | No aplica en el sentido clásico (no hay etiqueta que predecir). Riesgo equivalente: **construir las preguntas de evaluación a partir de las mismas cadenas que usa el recuperador**, lo que inflaría la métrica | El banco de preguntas se redacta con formulaciones distintas de las de la base de datos y se separa en desarrollo (24) y test (16) **antes** de medir |
| **Trazabilidad** | Cada registro apunta a su fuente (`fuente_id`) y cada título a su ficha oficial | 223/223 títulos con `url_ficha_oficial` |

## 4. Linaje del dato (de dónde viene y qué le hemos hecho)

```
F1 Catálogo Nacional de Ofertas (PDF)  ─┐
F2 Fichas TodoFP (HTML)                 ├→ descarga (descargar_datos.py, 2026-11-26)
F3 Reales decretos BOE (HTML)          ─┘        ↓
                                              original/ (sin modificar)
                                                    ↓
                             scripts/01,02,03 → procesados/ (CSV + JSON)
                                                    ↓
                             scripts/04 → datos/db/asistente_fp.sqlite
                                                    ↓
                             scripts/05,06,07,08 → validación, inventario, informes
                                                    ↓
                             cuadernos 01_eda.ipynb y 02_baseline.ipynb
```
- **Script de descarga / preparación:** `sprint-14/descargar_datos.py` (reanudable; conserva los originales).
- **Huella (hash) del conjunto final:** se calcula en el EDA sobre la tabla `ensenanzas` (ver `01_eda.ipynb`, sección 8).
- **¿Se puede recrear todo desde el README?** **Sí**: descarga → pipeline de scripts → base de datos → cuadernos, en ese orden.

**Copia de seguridad:** antes de la corrección del registro 12341601 se guardó `datos/db/asistente_fp_backup_pre_correccion.sqlite`, que se conserva para poder auditar el cambio.

## 5. Partición de datos

- **Estrategia:** **partición fija del banco de evaluación**, no aleatoria. El «conjunto de datos» del modelo es el catálogo completo (no se entrena un clasificador), y lo que se parte es el **banco de 40 preguntas** con respuesta conocida.
- **Tamaños:** desarrollo **24** · test **16** · (validación: no se usa en S14). **El test no se toca hasta que haya un modelo candidato, y entonces se mira una sola vez.**
- **Justificación de por qué evita fugas:** las preguntas se escriben con formulaciones que **no** copian literalmente las cadenas almacenadas, y la partición se fija en `02_baseline.ipynb` **antes** de calcular ninguna métrica. Con solo 40 preguntas, mezclar desarrollo y test inflaría el resultado de forma engañosa.
- **No hay serie temporal**, por lo que no procede partición temporal.

## 6. Privacidad y RGPD

- **¿Hay datos personales?** **No.** Ninguna de las cuatro fuentes contiene datos de personas: son catálogos de títulos, módulos y normas.
- **¿Datos de menores, salud, biometría u otras categorías especiales?** **No.**
- **Consultas de los usuarios:** el demostrador **no almacena** las preguntas ni identificadores. No hay cuentas ni sesiones persistentes.
- **Datos que NO se subirán al repositorio:** ninguno de los originales contiene datos personales. Se conservan íntegros por trazabilidad, salvo que el docente indique lo contrario por tamaño.

## 7. Atribución y cita (pegar tal cual en la memoria)

> **Ministerio de Educación, Formación Profesional y Deportes.** *Catálogo de ofertas formativas de grado D del Sistema de Formación Profesional* y *Catálogo de ofertas formativas de grado E del Sistema de Formación Profesional*, edición 2026. Secretaría General de Formación Profesional. Consultados el 26/11/2026 en `https://wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/`.
>
> **Ministerio de Educación, Formación Profesional y Deportes.** *TodoFP · Fichas oficiales de títulos de Formación Profesional*. Consultadas el 26/11/2026 en `https://www.todofp.es/`.
>
> **Boletín Oficial del Estado.** Reales decretos de establecimiento de los títulos de Formación Profesional. Consultados el 26/11/2026 en `https://www.boe.es/`.

## 8. Campos aprobados para el Asistente de FP (decisión del cliente, 26/11/2026)

| Grupo | Contenido | Tratamiento |
|---|---|---|
| **A · Uso en la primera versión** | identificación del título, grado/nivel, familia(s), duración, titulación obtenida, competencia general, perfiles, módulos, requisitos de acceso, relaciones de acceso, continuación de estudios, enlaces de verificación y fuentes | Se muestran en las respuestas |
| **B · Conservados y no usados inicialmente** | `modulos.horas`, `modulos.es_fct`, `modulos.es_optativo`, `incluye_fct`, `normativas.fecha`, `estado_vigencia`, `denominacion_catalogo`, `observaciones`, `url_curriculo`, `url_modificacion_norma`, `codigo_catalogo`, `slug_todofp`, claves de soporte | Permanecen en la base de datos; **sus valores incompletos no se interpretan como ausencia real** de FCT ni de optatividad |
| **C · Solo si están verificados** | `modulos.codigo` (65,9 %), `normativas.numero_norma` (93 %), `normativas.titulo` (93,5 %) y `normativas.id_boe` (94,5 %) | Se muestran solo con valor verificado; en otro caso se omite el campo |

**Regla de presentación de normativa:** el asistente **nunca** muestra una URL como título de una disposición legal. Si el título no es verificable, muestra la etiqueta **«Norma oficial»** enlazando a `url_oficial`. El filtrado se aplica en la consulta (`titulo NOT LIKE 'http%'`), **sin modificar los valores originales** de la base de datos.
