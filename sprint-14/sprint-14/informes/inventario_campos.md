# Inventario de campos de la base de datos del Asistente de FP

Generado automáticamente desde `datos/db/asistente_fp.sqlite` (67 campos).

| Campo | Tabla | Descripción | Tipo | Cumplimentados | Cobertura | Fuente | Utilidad | Clasificación |
|---|---|---|---|---|---|---|---|---|
| `ciclo_id` | acceso_especializacion | Ciclo formativo que da acceso | INTEGER | 281/281 | 100.0% | F2 TodoFP | Responder «¿qué ciclos dan acceso?» | imprescindible |
| `curso_id` | acceso_especializacion | Curso de especialización al que se accede | INTEGER | 281/281 | 100.0% | F2 TodoFP | Responder «¿qué cursos puedo hacer?» | imprescindible |
| `nivel_ciclo` | acceso_especializacion | Nivel del ciclo de acceso (Técnico / Técnico Superior) | TEXT | 281/281 | 100.0% | F2 TodoFP | Distinguir acceso desde GM o GS | imprescindible |
| `codigo_oficial` | ensenanzas | Código oficial del título publicado por el MEFPD | TEXT | 223/223 | 100.0% | F1 Catálogo | Identificar y enlazar títulos de forma inequívoca | imprescindible |
| `denominacion` | ensenanzas | Denominación normalizada del título | TEXT | 223/223 | 100.0% | F1 + F2 | Nombre que el asistente muestra y por el que busca | imprescindible |
| `duracion_horas` | ensenanzas | Duración total del ciclo en horas | INTEGER | 223/223 | 100.0% | F2 TodoFP + F3 BOE | Comparar duración entre títulos | imprescindible |
| `familia_principal_id` | ensenanzas | Familia profesional principal | INTEGER | 223/223 | 100.0% | F1 + F2 | Agrupar y filtrar por familia | imprescindible |
| `grado` | ensenanzas | Grado del sistema (D = ciclos, E = cursos de especialización) | TEXT | 223/223 | 100.0% | F1 + F2 | Separar ciclos de cursos de especialización | imprescindible |
| `nivel` | ensenanzas | Nivel 1/2/3 del Catálogo Nacional de Ofertas | INTEGER | 223/223 | 100.0% | F1 Catálogo | Ordenar y comparar por nivel | imprescindible |
| `nivel_etiqueta` | ensenanzas | Etiqueta del nivel (Básico/Medio/Superior) | TEXT | 223/223 | 100.0% | F1 Catálogo | Filtrar por grado básico, medio o superior | imprescindible |
| `rotulo_oficial` | ensenanzas | Rótulo completo oficial («Técnico Superior en …») | TEXT | 223/223 | 100.0% | F2 TodoFP | Mostrar el nombre legal completo de la titulación | imprescindible |
| `tipo_ensenanza` | ensenanzas | Tipo: ciclo_formativo o curso_especializacion | TEXT | 223/223 | 100.0% | F1 Catálogo | Filtrar por tipo de enseñanza | imprescindible |
| `url_ficha_oficial` | ensenanzas | URL de la ficha oficial en TodoFP | TEXT | 223/223 | 100.0% | F2 TodoFP | Enlace de verificación para el usuario | imprescindible |
| `codigo` | familias | Código interno de familia (3 letras) | TEXT | 27/27 | 100.0% | Interna | Identificar la familia | imprescindible |
| `denominacion` | familias | Denominación de la familia profesional | TEXT | 27/27 | 100.0% | F1 + F2 | Agrupar y filtrar por familia | imprescindible |
| `fecha_consulta` | fuentes | Fecha en que se consultó la fuente | TEXT | 4/4 | 100.0% | Interna | Fechar los datos | imprescindible |
| `licencia` | fuentes | Licencia o condiciones de reutilización | TEXT | 4/4 | 100.0% | Interna | Cumplir la licencia | imprescindible |
| `organismo` | fuentes | Organismo responsable de la fuente | TEXT | 4/4 | 100.0% | Interna | Acreditar la oficialidad | imprescindible |
| `url` | fuentes | URL de la fuente | TEXT | 4/4 | 100.0% | Interna | Verificar y citar la fuente | imprescindible |
| `denominacion` | modulos | Denominación del módulo profesional | TEXT | 1586/1586 | 100.0% | F2 TodoFP | Consultar y buscar módulos | imprescindible |
| `texto` | requisitos_acceso | Texto literal de cada requisito de acceso | TEXT | 2501/2501 | 100.0% | F2 TodoFP | Explicar los requisitos de acceso | imprescindible |
| `texto_fuente` | acceso_especializacion | Texto literal del requisito en la ficha oficial | TEXT | 281/281 | 100.0% | F2 TodoFP | Justificar la relación con la fuente | recomendado |
| `texto` | continuacion_estudios | Qué se puede estudiar después del título | TEXT | 1345/1345 | 100.0% | F2 TodoFP | Responder «¿y después qué?» | recomendado |
| `competencia_general` | ensenanzas | Competencia general y competencias del título | TEXT | 223/223 | 100.0% | F2 TodoFP | Responder «¿qué aprenderé?» | recomendado |
| `fuente_id` | ensenanzas | Fuente de la que procede el registro | TEXT | 223/223 | 100.0% | Interna | Trazabilidad del origen del dato | recomendado |
| `incluye_fct` | ensenanzas | Incluye formación en empresa (1/0) | INTEGER | 223/223 | 100.0% | F2 TodoFP | Informar de la formación en empresa | recomendado |
| `normativa_id` | ensenanzas | Real decreto de establecimiento | INTEGER | 223/223 | 100.0% | F3 BOE | Enlazar la normativa oficial del título | recomendado |
| `perfiles_profesionales` | ensenanzas | Perfiles y salidas profesionales | TEXT | 219/223 | 98.2% | F2 TodoFP | Responder «¿de qué puedo trabajar?» | recomendado |
| `titulacion_obtenida` | ensenanzas | Título que se obtiene al superarlo | TEXT | 223/223 | 100.0% | F2 TodoFP | Explicar qué titulación se consigue | recomendado |
| `url_normativa` | ensenanzas | URL del real decreto en el BOE | TEXT | 223/223 | 100.0% | F3 BOE | Enlace a la norma que crea el título | recomendado |
| `codigo` | modulos | Código oficial del módulo profesional (BOE) | TEXT | 1045/1586 | 65.9% | F3 BOE / F2 | Identificar módulos de forma inequívoca | recomendado |
| `id_boe` | normativas | Identificador BOE de la norma | TEXT | 189/200 | 94.5% | F3 BOE | Enlazar y citar la norma | recomendado |
| `numero_norma` | normativas | Número de la norma (Real Decreto nº/año) | TEXT | 186/200 | 93.0% | F3 BOE | Citar la norma de forma legible | recomendado |
| `titulo` | normativas | Título completo de la norma | TEXT | 200/200 | 100.0% | F3 BOE | Mostrar la norma completa | recomendado |
| `url_oficial` | normativas | URL oficial de la norma en el BOE | TEXT | 200/200 | 100.0% | F3 BOE | Verificar la norma en la fuente | recomendado |
| `tipo` | requisitos_acceso | Tipo: titulacion_concreta o requisito_general | TEXT | 2501/2501 | 100.0% | F2 TodoFP | Separar requisitos concretos de los generales | recomendado |
| `fuente_id` | acceso_especializacion | Campo fuente_id | TEXT | 281/281 | 100.0% | Interna | — | opcional |
| `fuente_id` | continuacion_estudios | Campo fuente_id | TEXT | 1345/1345 | 100.0% | Interna | — | opcional |
| `orden` | continuacion_estudios | Campo orden | INTEGER | 1345/1345 | 100.0% | Interna | — | opcional |
| `denominacion_catalogo` | ensenanzas | Grafía literal del PDF oficial (incluye etiquetas internas) | TEXT | 223/223 | 100.0% | F1 Catálogo | Trazabilidad con la fuente; no apta para mostrar | opcional |
| `descripcion_sector` | ensenanzas | Campo descripcion_sector | TEXT | 215/223 | 96.4% | Interna | — | opcional |
| `estado_vigencia` | ensenanzas | Estado de vigencia del título | TEXT | 223/223 | 100.0% | F1 Catálogo | Distinguir títulos vigentes | opcional |
| `observaciones` | ensenanzas | Observaciones del catálogo (familias adicionales) | TEXT | 9/223 | 4.0% | F1 Catálogo | Detectar títulos ofertados en varias familias | opcional |
| `url_curriculo` | ensenanzas | URL del currículo publicado por el Ministerio | TEXT | 174/223 | 78.0% | F2 TodoFP | Enlace al currículo detallado | opcional |
| `url_modificacion_norma` | ensenanzas | URL de la norma que modifica el título | TEXT | 185/223 | 83.0% | F3 BOE | Trazabilidad de modificaciones | opcional |
| `codigo_catalogo` | familias | Código oficial de familia, cuando existe | TEXT | 0/27 | 0.0% | F1 Catálogo | Enlazar con el catálogo nacional | opcional |
| `fuente_id` | familias | Campo fuente_id | TEXT | 27/27 | 100.0% | Interna | — | opcional |
| `slug_todofp` | familias | Ruta de la familia en TodoFP | TEXT | 27/27 | 100.0% | F2 TodoFP | Construir enlaces oficiales | opcional |
| `url_oficial` | familias | Campo url_oficial | TEXT | 27/27 | 100.0% | Interna | — | opcional |
| `cobertura` | fuentes | Campo cobertura | TEXT | 4/4 | 100.0% | Interna | — | opcional |
| `fecha_publicacion` | fuentes | Campo fecha_publicacion | TEXT | 4/4 | 100.0% | Interna | — | opcional |
| `formato` | fuentes | Campo formato | TEXT | 4/4 | 100.0% | Interna | — | opcional |
| `fuente_id` | fuentes | Campo fuente_id | TEXT | 4/4 | 100.0% | Interna | — | opcional |
| `limitaciones` | fuentes | Campo limitaciones | TEXT | 3/4 | 75.0% | Interna | — | opcional |
| `nombre` | fuentes | Campo nombre | TEXT | 4/4 | 100.0% | Interna | — | opcional |
| `tipo` | fuentes | Campo tipo | TEXT | 4/4 | 100.0% | Interna | — | opcional |
| `denominaciones_alternativas` | modulos | Campo denominaciones_alternativas | TEXT | 4/1586 | 0.3% | Interna | — | opcional |
| `es_fct` | modulos | El módulo es formación en centros de trabajo | INTEGER | 1586/1586 | 100.0% | F2 TodoFP | Distinguir la formación en empresa | opcional |
| `es_optativo` | modulos | El módulo es optativo | INTEGER | 1586/1586 | 100.0% | F2 TodoFP | Distinguir módulos optativos | opcional |
| `fuente_id` | modulos | Campo fuente_id | TEXT | 1586/1586 | 100.0% | Interna | — | opcional |
| `fecha` | normativas | Fecha de la norma | TEXT | 178/200 | 89.0% | F3 BOE | Ordenar y fechar la normativa | opcional |
| `fuente_id` | normativas | Campo fuente_id | TEXT | 200/200 | 100.0% | Interna | — | opcional |
| `normativa_id` | normativas | Campo normativa_id | INTEGER | 200/200 | 100.0% | Interna | — | opcional |
| `tipo_norma` | normativas | Campo tipo_norma | TEXT | 200/200 | 100.0% | Interna | — | opcional |
| `fuente_id` | requisitos_acceso | Campo fuente_id | TEXT | 2501/2501 | 100.0% | Interna | — | opcional |
| `orden` | requisitos_acceso | Campo orden | INTEGER | 2501/2501 | 100.0% | Interna | — | opcional |
| `horas` | modulos | Horas del módulo (solo cuando el BOE lo permite con garantías) | INTEGER | 33/1586 | 2.1% | F3 BOE | Detalle horario del módulo | pendiente |
