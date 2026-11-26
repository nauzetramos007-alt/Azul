# Plan ético y registro de riesgos

**Proyecto:** Asistente de orientación sobre Formación Profesional (base documental oficial) · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Responsable de IA responsable (S14):** Nauzet · **Versión vigente:** **S14**

> Este documento actualiza el checklist de IA responsable del Sprint 1 para el proyecto final (requisito **R6**). Se revisará al final del Sprint 15 y se cerrará en el Sprint 16 con evidencias. Las columnas S15 y S16 se dejan vacías a propósito.
> Estado: **✔** cumplido con evidencia · **◐** parcial · **✘** no cumplido · **n/a** no aplica (justificado).

## Parte A · Checklist ético

### A1. Propósito y proporcionalidad

| Pregunta | S1 | **S14** | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Qué problema resolvemos y para quién? ¿Es necesario usar IA o basta una regla simple? | — | **◐** | | | El cliente es el departamento de orientación de un centro de FP (ficha, apartados 2 y 3). **No se ha demostrado todavía que haga falta un LLM**: precisamente el Sprint 14 mide un baseline de búsqueda por palabras clave (`02_baseline.ipynb`) para saber qué aporta de verdad el modelo grande. Si el baseline resuelve el 80 % de las preguntas, la IA generativa puede no merecer la pena: se decidirá con datos en S15. |
| ¿Qué pasa si el modelo falla? ¿Quién sale perjudicado? | — | **✔** | | | Un error de orientación hace que un alumno prepare el ciclo equivocado, crea que cumple un requisito que no cumple o pierda un plazo de inscripción. El perjudicado es el **alumnado y su familia**. Riesgo R-01. |
| ¿Hay usos indebidos previsibles (dual use)? ¿Qué **no** debe hacerse con el resultado? | — | **✔** | | | **No** debe usarse para decidir la admisión, la evaluación ni la promoción de una persona (riesgo R-04). El sistema informa y remite a la fuente oficial; no sustituye a la secretaría del centro ni al orientador. |

### A2. Datos y privacidad (RGPD / LOPDGDD)

| Pregunta | S1 | **S14** | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay **datos personales**? ¿Cuáles? ¿Podemos evitarlos (minimización)? | — | **✔** | | | **No hay ningún dato personal** en la base documental: son títulos oficiales, códigos, horas y normativa (plan de datos, apartado 6). |
| ¿Base legal y finalidad claras? ¿Se informa a las personas? | — | **n/a** | | | No se tratan datos personales en la base documental. En el demostrador (S16) se decidirá si se registran preguntas; de momento **no se guarda nada**. |
| ¿Datos sensibles (salud, biometría, menores, origen…)? Si sí, ¿justificado y autorizado? | — | **✔** | | | No hay. El alumnado de FP incluye menores, pero **no se recogen datos de alumnado**: solo se responde sobre títulos. |
| ¿Se pueden reidentificar personas a partir de los datos o de las salidas del modelo? | — | **✔** | | | No: la documentación es normativa pública sobre títulos, no sobre personas. |
| ¿Licencia de los datos compatible con el uso? ¿Se ha citado la fuente? | — | **✔** | | | Las tres fuentes tienen condiciones leídas y citadas en `plan_datos_licencias.md` (apartado 1): TodoFP (reproducción de textos citando al Ministerio), BOE (condiciones de reutilización; las disposiciones legales no son objeto de propiedad intelectual) y los catálogos del MEFPD. |
| ¿Se guardan datos de usuarios en el demostrador? ¿Dónde y cuánto tiempo? | — | **n/a** | | | Todavía no hay demostrador. Decisión prevista para S16: no guardar preguntas ni identificar a nadie. |

### A3. Sesgo y equidad

| Pregunta | S1 | **S14** | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Quién falta o está infrahrepresentado en los datos (sesgo de muestreo)? | — | **✔** | | | Tres huecos documentados en el EDA: (1) **no hay información autonómica** (modalidad y distribución horaria dependen de la comunidad); (2) **4 de los 214 registros son títulos LOGSE**, no LOE; (3) la documentación del Ministerio **no cubre los certificados profesionales (grado C)**, que son la vía de muchas personas adultas. Quien pregunte por un certificado no encontrará respuesta: el asistente debe decirlo. |
| ¿Hay variables proxy de atributos protegidos? | — | **n/a** | | | La base documental no contiene datos de personas. En el chat, si el usuario escribe datos personales, el sistema no los usará para responder (aviso en S16). |
| ¿Se ha medido el rendimiento **por subgrupos**? | — | **◐** | | | Ya se mide el acierto **por tipo de pregunta** (directa, varias fuentes, sin respuesta, engaño) en `02_baseline.ipynb`. Falta por familia profesional y por nivel: previsto en H13 (S16). |
| ¿Se han aplicado y evaluado medidas de mitigación? | — | **◐** | | | Aplicada en S14: **abstención obligatoria** cuando no hay fundamento, y banco con 12 preguntas que **no se pueden responder** con los documentos. Falta evaluarla con el modelo final (S16). |

### A4. Transparencia y explicabilidad

| Pregunta | S1 | **S14** | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿El usuario sabe que interactúa con un sistema de IA? (obligatorio en chatbots) | — | **◐** | | | Está definido como requisito obligatorio del demostrador en la ficha (apartado 7) y en el riesgo R-05, pero **todavía no hay interfaz** que lo muestre. |
| ¿Se explica qué variables pesan y con qué límites? | — | **◐** | | | En el baseline sí: la respuesta se apoya en un documento concreto y se muestra la similitud. La explicación del LLM se aborda en S15. |
| ¿Se muestra la **incertidumbre** o el «no sé»? | — | **✔** | | | El baseline **se abstiene** por debajo de un umbral de similitud y el banco incluye preguntas sin respuesta: el «no lo sé» está medido, no es una promesa. |
| ¿Existe *model card* con usos previstos, límites y métricas? | — | **◐** | | | La información está repartida en ficha, plan de datos y este registro; la *model card* formal se escribe en S16 (H14). |

### A5. Supervisión humana y robustez

| Pregunta | S1 | **S14** | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay una persona que revisa las decisiones importantes y puede corregir? | — | **✔** | | | El sistema se define como **apoyo a la orientación**: la decisión sobre qué estudiar la toma la persona, y el centro revisa el contenido antes de publicarlo (ficha, apartado 3). |
| ¿Qué ocurre con entradas fuera de distribución o eventos atípicos? | — | **◐** | | | Caso concreto medido en S14: preguntas sobre títulos **que no existen** («Técnico en Ingeniería de Cohetes») y sobre datos **que no están en la base** (nota de corte, precio). El baseline debe abstenerse; se mide cuántas veces no lo hace. |
| ¿Se ha probado con datos reales distintos a los de entrenamiento? | — | **◐** | | | El banco de 40 preguntas incluye preguntas **formuladas de forma distinta** a como aparecen en los documentos («¿cuánto dura…?» frente a «Duración: 2.000 horas»). No hay «entrenamiento» en el baseline, así que la prueba es de generalización de la consulta. |
| ¿Hay riesgo de sobreconfianza del usuario? ¿Cómo se avisa? | — | **◐** | | | Riesgo R-05: se combate con cita obligatoria y «no consta»; el aviso en pantalla llega con el demostrador (S16). |

### A6. Impacto y sostenibilidad

| Pregunta | S1 | **S14** | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Impacto social, laboral o ambiental (coste de cómputo, energía)? | — | **◐** | | | Impacto social positivo esperado (mejor orientación). El coste de cómputo del baseline es mínimo (TF-IDF en CPU). El LLM de S15 sí tendrá coste y consumo: se medirá y se declarará. |
| ¿Se ha elegido el modelo más simple que cumple el objetivo? | — | **✔** | | | Sí: en S14 el baseline es **TF-IDF + umbral de abstención**, sin GPU y sin API. La comparación con modelos mayores se hará **contra este suelo**. |

## Parte B · Clasificación normativa preliminar

| Cuestión | Respuesta y justificación |
|---|---|
| **¿Trata datos personales? ¿De qué tipo?** | **No.** La base documental son títulos oficiales, códigos, horas, módulos y normativa. No hay datos de alumnado, profesorado ni de ninguna persona identificable. |
| **Base legal / finalidad (si aplica)** | No aplica el RGPD a la base documental. En el demostrador, la finalidad sería informativa y educativa; si en S16 se decidiera registrar consultas, habría que fijar base legal y plazo de conservación **antes** de ponerlo en marcha. |
| **¿Necesitaría una evaluación de impacto (EIPD)?** | **No**, con el diseño actual: no hay datos personales, no hay perfilado y no se adoptan decisiones automatizadas sobre personas. **Cambiaría** si el asistente se usara para admitir alumnado o para evaluarlo. |
| **Nivel de riesgo AI Act** | **Riesgo limitado**, con **obligaciones de transparencia**. Justificación sobre el uso previsto: es un sistema que **interactúa con personas** mediante un chat (art. 50: hay que informar de que es una IA) y que se limita a **informar sobre ofertas formativas**. No está en las prácticas prohibidas del art. 5 ni en los supuestos de alto riesgo del Anexo III, porque **no evalúa ni decide sobre el acceso de una persona a la educación**. |
| **Obligaciones que se derivan** | Transparencia en la interfaz (avisar de que es un sistema automático y de que puede equivocarse), citar siempre la fuente, documentación del sistema (*model card* en S16), supervisión humana y registro de los usos no permitidos. |
| **¿El sistema toma o apoya decisiones sobre personas?** | **No, y no debe hacerlo.** Informa sobre títulos. Si en el futuro se usara para **admitir, evaluar o clasificar alumnado**, el sistema pasaría a **alto riesgo** (Anexo III, ámbito educativo) y requeriría supervisión humana reforzada, gestión de riesgos y evaluación de conformidad. Esa frontera queda escrita aquí para que no se cruce por descuido. |

*La clasificación se ha razonado sobre el uso previsto de este proyecto y se revisará si el alcance cambia. No se copia de ningún catálogo.*

## Parte C · Registro de riesgos

**Probabilidad (P)** e **impacto (I)** de 1 (bajo) a 3 (alto). **Nivel = P × I:** 1-2 bajo · 3-4 medio · 6-9 alto.
La columna «Cómo se evaluó la mitigación» se rellena en S16.

| ID | Riesgo (qué puede ir mal y a quién afecta) | Tipo | P | I | Nivel | Medida de mitigación | Responsable | Estado | Evaluación |
|---|---|---|---|---|---|---|---|---|---|
| **R-01** | **Alucinación**: el asistente inventa un título, un código, unas horas o una salida profesional que no existen. Un alumno se orienta con un dato falso y descubre el error tarde (o nunca). | modelo / uso | 3 | 3 | **9 alto** | Responder **solo** con documentos recuperados y **citar el documento**; banco con 12 preguntas sin respuesta para medir la invención; **umbral de abstención**; prohibición de responder de memoria en el mensaje de sistema; revisión humana del contenido antes de publicarlo. → **H7**, **H11**, **H12**, **H13** | Ambos (responsable técnico) | abierto | |
| **R-02** | **Mezcla LOE / LOGSE**: el catálogo incluye **4 títulos LOGSE** (Joyería, Óptica de Anteojería, Cuidados Auxiliares de Enfermería y Dietética) y 9 cursos de especialización nuevos que no están en la edición 2025. El asistente podría presentar como vigente lo que está en extinción, u omitir lo nuevo. | datos | 3 | 2 | **6 alto** | Campo `Estado_vigencia` en los 214 registros y aviso explícito; el catálogo auditado **ya incorpora 15 títulos publicados en TodoFP que no estaban** en el fichero original (documentados en `Informe_Auditoria_FP.md`); fecha de consulta en cada ficha y verificación repetible. → **H4**, **H5**, **H13** | Ambos (responsable de datos) | **mitigado en S14** | Se reevalúa en S16 |
| **R-03** | **Confundir lo estatal con lo autonómico**: el asistente responde sobre modalidad, horario o distribución de cursos cuando eso lo decide **cada comunidad autónoma** y no está en el real decreto. | datos / uso | 3 | 2 | **6 alto** | Esos campos se dejan **vacíos** en el catálogo y este registro documenta el motivo; el asistente debe responder «depende de la comunidad autónoma» y enlazar a la página de currículos de TodoFP. → **H6**, **H13** | Ambos (responsable de datos) | abierto | |
| **R-04** | **Uso indebido**: que el asistente se emplee para **admitir, evaluar o clasificar** alumnado, o que sus respuestas se tomen como requisito oficial vinculante. | uso / legal | 1 | 3 | **3 medio** | Uso previsto limitado a orientación informativa, escrito en ficha y en la *model card*; aviso de que la información **no sustituye** a la secretaría del centro ni a la normativa vigente; se prohíbe explícitamente el uso para decisiones sobre personas. → **H8**, **H14** | Ambos (IA responsable) | abierto | |
| **R-05** | **Sobreconfianza**: el orientador deja de comprobar la fuente porque «lo dice el asistente», y un error se propaga a muchas personas a la vez. | uso | 3 | 2 | **6 alto** | Cita visible con enlace a la fuente en **todas** las respuestas; mostrar el «no consta»; aviso permanente de que es un sistema automático y puede equivocarse; el asistente nunca responde sin documento. → **H9**, **H14** | Ambos (IA responsable) | abierto | |
| **R-06** | **Fuera de alcance**: preguntas sobre **grado C (certificados profesionales)**, notas de corte, precios, plazos o centros concretos. El asistente podría rellenar el hueco con una respuesta plausible. | modelo / uso | 3 | 2 | **6 alto** | El banco de 40 preguntas incluye **8 sin respuesta** y **4 de engaño**; la base documental declara su alcance (grado D y E) y el asistente debe decir que no cubre grado C. → **H7**, **H13** | Ambos (responsable técnico) | abierto | |
| **R-07** | **Documentación desactualizada**: se publica un real decreto nuevo o se modifica uno existente y la base documental se queda atrás sin que nadie lo note. | datos | 2 | 2 | **4 medio** | `Fecha_consulta` en cada registro, `URL_normativa` y `URL_normativa_modificacion` auditables; los scripts de verificación se pueden volver a ejecutar y comparar (detectan altas y cambios). → **H3**, **H4**, **H5** | Ambos (responsable de datos) | **mitigado en S14** | Verificación repetible probada |
| **R-08** | **Datos personales en el chat**: un usuario escribe su nombre, su DNI o su expediente y el sistema lo registra. | legal (RGPD) | 2 | 3 | **6 alto** | El demostrador no guardará las consultas ni pedirá datos; si el usuario los escribe, no se almacenan ni se usan; aviso visible. Se decidirá y documentará en S16 antes de publicar. → **H14** | Ambos (IA responsable) | abierto | |

**Riesgos aceptados conscientemente:** el asistente es informativo y **no sustituye la normativa**; ese límite se comunica en cada respuesta. Un sistema que cita la fuente puede seguir siendo incompleto: lo que se acepta es el **hueco declarado** («no consta»), nunca el hueco rellenado con una invención.

## Parte D · Cierre (final del Sprint 16)

- ¿Qué riesgos altos quedaron mitigados y con qué evidencia? *(se rellena en S16)*
- ¿Qué riesgos **residuales** aceptamos y se comunican al cliente? *(se rellena en S16)*
- Limitaciones y usos no permitidos (pasan a la *model card* y a la memoria): alcance limitado a grado D y E; sin información autonómica de modalidad u horario; sin grado C; **prohibido** su uso para decisiones sobre personas. *(redacción definitiva en S16)*
- Fecha y firmas del responsable de IA responsable y del equipo: *(pendiente; S16)*
