# Informe de calidad, cobertura y correcciones · Asistente de FP

**Base de datos:** `datos/db/asistente_fp.sqlite`
**Fecha de consulta de las fuentes:** 2026-11-26
**Generado por:** `sprint-14/scripts/07_informe_calidad.py` a partir de las comprobaciones ejecutadas.

> Todas las cifras de este informe proceden de consultas SQL sobre la base de datos real
> y de `datos/procesados/validacion_resultados.json`. No hay cantidades escritas a mano.

## 1 · Alcance y recuentos

| Concepto | Valor |
|---|---|
| Enseñanzas totales | 223 |
| Grado D · nivel 1 (Básico) | 28 |
| Grado D · nivel 2 (Medio) | 64 |
| Grado D · nivel 3 (Superior) | 93 |
| **Grado D total** | **185** |
| Grado E · nivel 2 (acceso desde GM) | 9 |
| Grado E · nivel 3 (acceso desde GS) | 29 |
| **Grado E total** | **38** |
| Familias profesionales | 27 |
| Módulos profesionales | 1586 |
| Relaciones título–módulo | 3053 |
| Relaciones de acceso a cursos de especialización | 281 |
| Cursos de especialización con relaciones de acceso documentadas | 38 de 38 |
| Requisitos de acceso | 2501 |
| Normas (reales decretos) | 200 |
| Fuentes documentadas | 4 |
| Líneas de continuación de estudios | 1345 |

## 2 · Cobertura frente al catálogo oficial

| Concepto | Valor |
|---|---|
| Filas del catálogo oficial (incluye títulos ofertados en dos familias) | 232 |
| Códigos únicos del catálogo oficial | 223 |
| Códigos en la base de datos | 223 |
| Coincidentes | 223 |
| Registros del catálogo ausentes en la base de datos | 0 |
| Registros de la base de datos que no están en el catálogo | 0 |
| **Cobertura** | **100.0%** |

La cobertura se ha comprobado **código a código** contra el catálogo oficial de grados D y E
del MEFPD (`wsext.educacion.gob.es`). El inventario de la base de datos es exactamente el
del catálogo: 223 títulos únicos.

## 3 · Exclusiones verificadas

| Comprobación | Resultado |
|---|---|
| Registros de grados A, B o C | 0 |
| Registros con «certificado» en la denominación | 0 |
| Códigos fuera del patrón de grados D y E (`12[1-5]XXXXX`) | 0 |
| Violaciones de clave foránea | 0 |

Los grados A (microacreditación), B (certificado de competencia) y C (certificado profesional)
**no** se han incorporado. Los títulos LOGSE históricos de TodoFP se conservan como fuente
documental pero no se añaden como ofertas nuevas.

## 4 · Integridad

| Comprobación | Resultado |
|---|---|
| Códigos oficiales repetidos | 0 |
| Denominaciones repetidas | 1 |
| Relaciones título–módulo duplicadas | 0 |
| Relaciones de acceso duplicadas | 0 |
| Familias inexistentes | 0 |
| Familias huérfanas | 0 |
| Módulos sin relación con ningún título | 0 |
| Relaciones de módulo huérfanas | 0 |
| Títulos sin módulos | 0 |
| Títulos sin requisitos de acceso | 0 |
| Títulos sin normativa | 0 |
| Normas sin identificador BOE | 11 |
| Normas sin URL oficial | 0 |
| Títulos con caracteres de codificación rotos | 0 |

### 4.1 · Detalle de los huecos que quedan

Títulos sin módulos (0):
- ninguno

Títulos sin requisitos de acceso (0):
- ninguno

Estos huecos corresponden a títulos cuya ficha de TodoFP no publica ese bloque de contenido
o cuyo real decreto no contiene la lista de módulos en la forma parseable. **No se han rellenado
con datos inventados**: quedan vacíos y documentados.

## 5 · Cobertura de campos clave

| Campo | Cumplimentados / total | Cobertura |
|---|---|---|
| `denominacion` | 223/223 | 100.0% |
| `denominacion_catalogo` | 223/223 | 100.0% |
| `rotulo_oficial` | 223/223 | 100.0% |
| `grado` | 223/223 | 100.0% |
| `nivel` | 223/223 | 100.0% |
| `nivel_etiqueta` | 223/223 | 100.0% |
| `tipo_ensenanza` | 223/223 | 100.0% |
| `titulacion_obtenida` | 223/223 | 100.0% |
| `duracion_horas` | 223/223 | 100.0% |
| `competencia_general` | 223/223 | 100.0% |
| `perfiles_profesionales` | 219/223 | 98.2% |
| `familia_principal_id` | 223/223 | 100.0% |
| `normativa_id` | 223/223 | 100.0% |
| `url_ficha_oficial` | 223/223 | 100.0% |
| `url_normativa` | 223/223 | 100.0% |

## 6 · Relaciones de acceso a cursos de especialización

- Cursos de especialización con al menos un ciclo de acceso documentado: **38 de 38**.
- Número de ciclos de acceso por curso: mínimo 1, máximo 21, media 7.4.
- Relaciones totales: **281**.

La relación se ha extraído de los requisitos de acceso que publica la ficha oficial de cada
curso y se ha enlazado con el ciclo correspondiente del catálogo por su denominación. Se
conserva además el texto literal del requisito (`acceso_especializacion.texto_fuente`) para
poder verificarlo.

## 7 · Módulos

- Módulos distintos: **1586**.
- Módulos por título: mínimo 2, máximo 22, media 13.7.
- Relaciones título–módulo: **3053**.

Sobre las **horas por módulo**: el BOE publica la duración de cada módulo en su Anexo I, pero
el texto plano no siempre permite emparejarla con el módulo correcto. Para no publicar datos
falsos, sólo se han cargado las horas cuando la suma de las duraciones del anexo coincide
exactamente con la duración total del ciclo. El resto queda vacío y marcado como *pendiente*.

## 8 · Duraciones

| Duración | Títulos |
|---|---|
| 300 h | 2 |
| 360 h | 1 |
| 400 h | 1 |
| 410 h | 1 |
| 420 h | 1 |
| 430 h | 1 |
| 500 h | 3 |
| 540 h | 1 |
| 600 h | 14 |
| 630 h | 1 |
| 650 h | 3 |
| 680 h | 1 |
| 690 h | 1 |
| 700 h | 2 |
| 710 h | 1 |
| 720 h | 2 |
| 750 h | 1 |
| 800 h | 1 |
| 1400 h | 1 |
| 2000 h | 179 |
| 2540 h | 5 |

## 9 · Familias profesionales

| Familia | Títulos grado D | Cursos grado E |
|---|---|---|
| Actividades Físicas y Deportivas | 5 | 0 |
| Administración y Gestión | 5 | 0 |
| Agraria | 11 | 2 |
| Artes Gráficas | 6 | 0 |
| Artes y Artesanías | 2 | 0 |
| Comercio y Marketing | 7 | 3 |
| Edificación y Obra Civil | 6 | 0 |
| Electricidad y Electrónica | 10 | 6 |
| Energía y Agua | 5 | 1 |
| Fabricación Mecánica | 13 | 2 |
| Hostelería y Turismo | 11 | 4 |
| Imagen Personal | 8 | 0 |
| Imagen y Sonido | 6 | 1 |
| Industrias Alimentarias | 7 | 1 |
| Industrias Extractivas | 2 | 0 |
| Informática y Comunicaciones | 6 | 6 |
| Instalación y Mantenimiento | 8 | 3 |
| Inteligencia Artificial y Data | 0 | 2 |
| Madera, Mueble y Corcho | 5 | 0 |
| Marítimo - Pesquera | 9 | 0 |
| Química | 5 | 1 |
| Sanidad | 13 | 0 |
| Seguridad y Medio Ambiente | 7 | 0 |
| Servicios Socioculturales y a la Comunidad | 9 | 0 |
| Textil, Confección y Piel | 9 | 0 |
| Transporte y Mantenimiento de Vehículos | 16 | 6 |
| Vidrio y Cerámica | 3 | 0 |

## 10 · Errores detectados y correcciones aplicadas

| Nº | Error encontrado | Dónde | Corrección aplicada |
|---|---|---|---|
| 1 | El catálogo oficial escribe «Mecanizado_loe» y «Carpintería y mueble fpb» | PDF F1 | Se conserva la grafía original en `denominacion_catalogo` y se normaliza `denominacion` a «Mecanizado» y «Carpintería y mueble» |
| 2 | El catálogo oficial contiene la errata «sinietros» | Código 12441204 | Se corrige a «siniestros» en `denominacion`; se conserva el original |
| 3 | Algunas fichas de TodoFP tienen rótulos genéricos («Curso de especialización») sin el título | 4 cursos de grado E | Se enlazan por código con la ficha correcta mediante `ALIAS_FICHAS`, documentado en el script |
| 4 | Las fichas oficiales escriben «Ciberseguridad en en entornos…» y «Mecatrónica Industria» | F2 | No se copian a la denominación; sirven sólo como texto de requisito |
| 5 | TodoFP clasifica «Inteligencia artificial y data» como familia propia mientras el catálogo D la reparte | F1/F2 | Se conserva como familia propia (27 familias) y se documentan las familias adicionales |
| 6 | Los reales decretos de currículo contienen varios títulos y sus anexos no son parseables por título | F3 | No se usan para inventariar títulos; sólo para códigos de módulo por denominación exacta |

## 11 · Limitaciones declaradas

1. **Horas por módulo**: cobertura parcial (sólo cuando el anexo del BOE es coherente con el total del ciclo).
2. **Estado de vigencia**: todos los títulos del catálogo 2026 se marcan `vigente`; no se ha contrastado
   título a título con el BOE si alguno está en extinción.
3. **Oferta autonómica**: la base de datos es el **catálogo estatal**. No contiene la oferta de cada
   comunidad autónoma ni los centros que imparten cada título.
4. **Títulos LOGSE**: se usan como fuente de verificación de 5 títulos del catálogo con código antiguo,
   pero no se incorporan como ofertas nuevas.
5. **Módulos optativos**: se recogen como una única línea genérica, porque su contenido depende de cada
   comunidad autónoma.

## 12 · Fuentes

| ID | Organismo | Fuente | Uso |
|---|---|---|---|
| F1 | MEFPD · Secretaría General de FP | Catálogo de ofertas formativas de grado D y E (API del Catálogo Nacional de Ofertas, edición 2026) | Inventario oficial de títulos, familia y nivel |
| F2 | MEFPD · TodoFP | Fichas oficiales de cada título | Duración, requisitos, módulos, perfiles, enlaces normativos |
| F3 | Boletín Oficial del Estado | Reales decretos de establecimiento | Códigos de módulo y verificación de la norma |
| F4 | MEFPD · TodoFP | Títulos LOGSE (antiguos) | Verificación de 5 títulos con código antiguo (fuera de alcance como oferta nueva) |
