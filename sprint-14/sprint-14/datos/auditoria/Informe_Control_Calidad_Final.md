# Informe de control de calidad final · Sprint 14

**Proyecto:** asistente de orientación sobre Formación Profesional · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo
**Fecha:** 26/11/2026 · **Objeto:** segunda auditoría, independiente de la primera, de los datos, los informes y el baseline.
**Regla que se ha aplicado:** *no declarar verificado nada que no esté comprobado, y no arreglar un informe cambiando solo el texto: primero se corrige el dato o la clasificación.*

---

## 1 · Resumen en cinco líneas

1. Se revisaron las **siete afirmaciones** del informe anterior contra los ficheros reales. **Cinco eran correctas**, **una era incompleta** (la cobertura) y **una era falsa** (los estados de verificación: se llamaba «verificado con matices» a registros a los que les faltaba un campo esencial, que según el criterio del reto son **PENDIENTE**).
2. Se **resolvieron los 34 campos que estaban pendientes**: la titulación de los 29 cursos de especialización (con la LOE 3/2022 y el RD 659/2023) y las 5 competencias generales que faltaban (recuperando los reales decretos que no se habían podido leer).
3. Se corrigieron **ocho errores técnicos** del proceso, dos de ellos capaces de meter datos falsos con apariencia de verificados.
4. Los estados finales son **203 VERIFICADO · 11 VERIFICADO CON MATICES · 0 PENDIENTE · 0 NO LOCALIZADO** (suma 214).
5. El baseline se volvió a ejecutar y sus cifras definitivas son **19/40 respuestas correctas, 5 invenciones y 27/40 con cita**. Los cuadernos se ejecutan sin errores.

---

## 2 · Contradicciones detectadas y qué se hizo con cada una

| # | Afirmación del informe anterior | Comprobación en los datos | Veredicto | Acción |
|---|---|---|---|---|
| 1 | «209 registros VERIFICADOS y 5 VERIFICADOS CON MATICES» | 209 + 5 = 214 ✔ aritmética correcta | **Correcta en la cuenta, mal clasificada** | Los 5 con matices eran justo los 5 **sin competencia general**: les faltaba un campo esencial. Según el criterio del reto eso es **PENDIENTE**, no «matices». Se cambió el criterio y **se resolvieron los 5 datos** |
| 2 | «Horas, módulos, competencia, formación en empresa, normativa y ficha: cobertura del 100 %» | Competencia general: **209/214 (97,7 %)**; titulación: **185/214 (86,4 %)** | **Incompleta / incorrecta** | No eran el 100 %. Se corrigió el dato (no el texto) y ahora sí es el 100 % en los once campos esenciales |
| 3 | «Se reconocen 5 registros sin competencia general» | Confirmado: FP-021, FP-064, FP-080, FP-129, FP-138 | **Correcta** | Se investigaron los cinco y **se recuperó la competencia de los cinco** (§4) |
| 4 | «29 cursos de especialización sin titulación confirmada» | Confirmado: 0 de 29 tenían el campo | **Correcta** | Se localizó la norma general que fija esa titulación y **se completaron los 29** (§3) |
| 5 | «0 pendientes y 0 no localizados» | Coexistía con 5 registros sin un campo esencial | **Contradictorio** | Se fijó un criterio único y verificable (§5) y se recalculó: ahora **0 pendientes de verdad**, porque ya no falta ningún campo esencial |
| 6 | «9 títulos nuevos detectados, sin verificar individualmente» | 9 detectados en TodoFP | **Correcta, pero incompleta** | Se comprobó **cada uno** con su real decreto: los 9 están confirmados en denominación, nivel, familia, horas y normativa. **Sigue sin poder confirmarse el código oficial**, y se dice |
| 7 | «Modalidad, horario y comunidad autónoma vacíos en los 214» | Confirmado: 0/214 en los tres campos | **Correcta** | Se mantiene vacío a propósito y se documenta como **fuera de alcance**, no como pendiente |

---

## 3 · Los 29 cursos de especialización: cómo se resolvió la titulación

**Problema.** El catálogo de partida no decía qué se obtiene al terminar un curso de especialización, y en la primera auditoría se dejó vacío para no inventarlo.

**Búsqueda.** Se consultó la normativa de ordenación general del sistema en el BOE (no una web cualquiera) y se encontró:

- **Ley Orgánica 3/2022, de 31 de marzo** (preámbulo, texto consolidado): «la titulación que otorga el Curso de Especialización de Formación Profesional **en grado medio es la de Especialista** y **en grado superior la de Máster de Formación Profesional**».
  https://www.boe.es/eli/es/lo/2022/03/31/3/con
- **Real Decreto 659/2023, de 18 de julio** (texto consolidado), que en la relación de títulos que pueden expedirse incluye «e) **Título de Especialista y Máster de Formación Profesional**».
  https://www.boe.es/eli/es/rd/2023/07/18/659/con
- El mismo real decreto regula el caso de quien accede **sin** la titulación previa exigida: obtiene una **certificación académica de realización o de asistencia con aprovechamiento en sustitución del título** (apartados de admisión de los cursos de especialización de grado medio y de grado superior).

**Resultado.** Se completaron los 29 registros:

| Nivel | Titulación obtenida | Registros |
|---|---|---|
| Especialización GM | Título de Especialista (grado E) | 6 |
| Especialización GS | Título de Máster de Formación Profesional (grado E) | 23 |

**Por qué es honesto.** No se dedujo por parecido con ningún ciclo: se tomó de la **norma que regula todos los cursos de especialización**, y en el campo `Fuente_por_campo` queda escrito que la fuente es general (LO 3/2022 + RD 659/2023), no el real decreto particular de cada curso. **No se confundió la titulación de acceso con la que se obtiene**: la de acceso es Técnico o Técnico Superior y está en el campo `acceso_curso` de TodoFP.

---

## 4 · Las 5 competencias generales que faltaban: cómo se recuperaron

| Registro | Por qué faltaba | Cómo se recuperó |
|---|---|---|
| FP-021 · Carpintería y Mueble (básico) | el enlace de TodoFP al BOE era una **ruta relativa que da 404** | se comprobó que el real decreto que establece ese título es el **RD 127/2014** (anexo X) y se descargó su **texto consolidado** (BOE-A-2014-2360), que sí incluye los anexos |
| FP-080 · Servicios funerarios | el enlace de TodoFP apunta a un PDF en un **dominio que no resuelve** | la referencia **BOE-A-2025-14086** figuraba en el nombre del fichero; se descargó del BOE (**RD 533/2025**) |
| FP-064 · Carpintería y mueble (medio) | el registro se había emparejado con la ficha equivocada (la del título básico, por tener el mismo nombre) | se corrigió el emparejamiento para **desempatar por grado**; ahora usa el **RD 1128/2010** correcto |
| FP-129 · Guía, información y asistencias turísticas | el real decreto de 2009 **no tiene anexo con bloque «Denominación:»**: usa «Artículo 4. Competencia general» | se añadió una **segunda forma de localizar la competencia** (artículo dedicado) |
| FP-138 · Realización de proyectos audiovisuales y espectáculos | igual que el anterior (real decreto de 2011) | misma corrección |

**Ninguna competencia se ha redactado a mano.** Las cinco proceden del texto oficial y llevan su URL.

---

## 5 · Criterio de estados, ahora inequívoco

| Estado | Cuándo se aplica | Registros |
|---|---|---|
| **VERIFICADO** | los **11 campos esenciales** tienen dato de fuente oficial **y** no hay ninguna limitación documentada | **203** |
| **VERIFICADO CON MATICES** | los 11 están, pero hay una limitación documentada que no invalida el dato (título LOGSE, denominación del real decreto escrita de otra forma, enlace de TodoFP sustituido) | **11** |
| **PENDIENTE** | falta al menos un campo esencial | **0** |
| **NO LOCALIZADO** | no se ha encontrado fuente oficial para el registro | **0** |
| **CONTRADICTORIO** | dos fuentes oficiales dicen cosas distintas sobre el mismo dato esencial sin poder resolverse | **0** |
| **DESACTUALIZADO** | el dato ha sido sustituido por una norma posterior | **0** |
| | **Total** | **214** |

Los **11 campos esenciales** son: código, denominación, familia, grado, nivel, **titulación**, duración, módulos, competencia general, formación en empresa y normativa. Se excluyen a propósito tres campos que **no dependen del Estado** (modalidad, duración académica y comunidad autónoma): no se cuentan como «pendientes» porque ningún trabajo documental los puede rellenar.

**Desglose de los 11 con matices:** 4 son **títulos LOGSE** (su extinción no está confirmada), 5 tienen la **denominación del real decreto escrita de otra forma** y 2 tenían el **enlace de TodoFP roto** (se sustituyó por el del real decreto, con la comprobación documentada).

---

## 6 · Cobertura de campos: calculada de nuevo

Se distingue **«con dato»** de **«con dato verificado»**, y las tres situaciones especiales. La tabla completa está en el apartado de cobertura de `Informe_Auditoria_FP.md`.

| Campo | Con dato | Verificados | Pendientes | No aplica | Depende de la CA | Cobertura |
|---|---:|---:|---:|---:|---:|---:|
| Los 11 campos esenciales | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Nivel MECU | 210 | 210 | 4 | 0 | 0 | 98,1 % |
| Nivel CINE-11 | 161 | 161 | 53 | 0 | 0 | 75,2 % |
| Modalidad | 0 | 0 | 0 | 0 | 214 | 0 % |
| Duración académica / horario | 0 | 0 | 0 | 0 | 214 | 0 % |
| Comunidad autónoma | 0 | 0 | 0 | 0 | 214 | 0 % |

**Cómo se calcula.** Un campo cuenta como **con dato** si la casilla no está vacía; cuenta como **verificado** solo si además su nombre aparece en `Campos_verificados` del registro (que se rellena únicamente cuando hay fuente oficial). Un campo vacío **nunca** se cuenta como completo, y un dato meramente rellenado tampoco se cuenta como verificado.

---

## 7 · Errores encontrados y corregidos (ocho)

| # | Error | Consecuencia si no se detecta | Corrección |
|---|---|---|---|
| 1 | La **duración del título** se buscaba en todo el documento | se cogía la duración del **primer módulo** (p. ej. 100 h en lugar de 600) → dato falso con aspecto de verificado | se lee **solo en el bloque de identificación** del título, con comprobación de que sea ≥ 200 h |
| 2 | El **emparejamiento con TodoFP** no desempataba por grado | dos títulos con el mismo nombre (Carpintería y Mueble básico y medio) se cruzaban con la ficha equivocada | se desempata **primero por grado**, después por familia |
| 3 | El enlace de TodoFP al BOE podía ser una **ruta relativa** | 404 silencioso y registro sin competencia | se normalizan las rutas y, si no llevan al BOE, se aplica una **sustitución documentada** |
| 4 | Los reales decretos de 2009-2011 **no tienen anexo con «Denominación:»** | no se encontraba el título dentro del documento | se añadió la vía del **artículo dedicado a la competencia general** |
| 5 | Al leer **varios títulos del mismo real decreto** se cogía el **primero** de la página | se habrían asignado datos de un título a otro | se localiza la ficha del título concreto por su «Denominación:» |
| 6 | Los **nombres de los módulos** se cortaban (saltos de línea dentro de la palabra) | «Reparació» en lugar de «Reparación» | se reparan los cortes y se descartan las menciones del texto legal que no son módulos (sin código) |
| 7 | El **estado** llamaba «con matices» a registros sin un campo esencial | se declaraba verificado lo que no lo estaba: **el fallo más grave** | criterio único (§5): sin campo esencial → **PENDIENTE** |
| 8 | `Datos_Pendientes.csv` se escribía **sin cabecera** cuando quedaba vacío | el fichero no se podía abrir con pandas | se escribe siempre con sus columnas (y, al no quedar pendientes, el fichero ya no forma parte de la entrega) |

Además se corrigieron **dos etiquetas del cuaderno** que inducían a error: «Reales decretos analizados: 232» (eran 232 procesados, con incidencias incluidas) y el recuento de la variante post hoc del corpus.

---

## 8 · Datos que siguen pendientes (y por qué)

| Pendiente | Cuántos | Por qué no se resuelve |
|---|---|---|
| **Código oficial de los 9 títulos nuevos** | 9 | no están en la edición 2025 del catálogo del Ministerio y sus reales decretos no incluyen el código: **no se inventa** |
| **Familia «Inteligencia artificial y data» como familia oficial** | 1 | es la denominación que publica TodoFP; no se ha localizado la norma que la cree |
| **Extinción de los 4 títulos LOGSE** | 4 | no se ha encontrado el documento oficial que la declare; se declara «vigente como LOGSE» y no se afirma nada más |
| **Nivel CINE-11** | 53 registros | TodoFP no lo publica en todas las fichas; es un campo de apoyo, no esencial |
| **Nivel MECU** | 4 registros | ídem |
| **Modalidad, duración académica y comunidad autónoma** | 214 | **no las regula el Estado**: son datos de cada comunidad autónoma y quedan fuera del alcance declarado |
| **Grado C (certificados profesionales)** | fuera de alcance | el proyecto se limita a grados D y E, como fija el sprint |

**Ninguno de estos pendientes afecta a los 11 campos esenciales de los 214 registros.**

---

## 9 · Resultados que han cambiado respecto al informe anterior

| Dato | Antes | Ahora | Motivo |
|---|---|---|---|
| Cobertura de competencia general | 209/214 (97,7 %) | **214/214 (100 %)** | se recuperaron los 5 reales decretos |
| Cobertura de titulación | 185/214 (86,4 %) | **214/214 (100 %)** | LO 3/2022 y RD 659/2023 |
| Campos pendientes | 34 | **0** | resueltos los 29 + 5 |
| VERIFICADO | 209 | **203** | criterio más estricto: incluye titulación entre los esenciales y separa las limitaciones |
| VERIFICADO CON MATICES | 5 | **11** | ahora son registros **completos** con una limitación documentada (antes se mezclaban con los incompletos) |
| PENDIENTE | 0 (mal) | **0 (bien)** | ya no falta ningún campo esencial |
| Discrepancias de horas BOE/TodoFP | 1 | **0** | la única era un error propio de extracción |
| Baseline: respuestas correctas | 18/40 (45 %) | **19/40 (47,5 %)** | el catálogo tiene más información y el baseline recupera mejor |
| Baseline: invenciones | 5 | **5** | no mejora: es el fallo de diseño del baseline |
| Baseline: respuestas con cita | 26/40 | **27/40** | ídem |
| Baseline por tipo | directas 65 % · varias fuentes 0 % · sin respuesta 37,5 % · engaño 100 % | **directas 60 % · varias fuentes 0 % · sin respuesta 50 % · engaño 75 %** | cambia el reparto al mejorar los documentos |

**Ninguna de estas cifras se ha tocado para que queden mejor.** Las dos que empeoran (directas y engaño) se publican como están: el motivo es que el catálogo ahora tiene más texto y el índice de palabras clave confunde documentos parecidos con más facilidad.

---

## 10 · Verificación del baseline (punto por punto)

| Lo que pide el control | Comprobación hecha | Resultado |
|---|---|---|
| Las métricas se calculan a partir de las respuestas | el cuaderno compara `respuesta_dada` con `respuesta_esperada` mediante `es_correcta()`; los totales salen de esa tabla | ✔ |
| Las preguntas están clasificadas de forma coherente | banco de 40: **20 directas, 8 de varias fuentes, 8 sin respuesta, 4 de engaño** | ✔ |
| Las respuestas de referencia están fundamentadas | **20/20 respuestas directas existen literalmente en el catálogo**; el script que genera el banco aborta si un título o un campo no existe | ✔ |
| Las citas corresponden a documentos reales | la cita del baseline es la `URL_ficha_oficial` de TodoFP del documento recuperado | ✔ |
| El umbral 0,12 está fijado antes de medir | está en el apartado 0 del cuaderno, junto con la métrica y la partición, y el análisis de sensibilidad se marca como **post hoc** | ✔ |
| Las invenciones están identificadas con un criterio documentado | «invención» = responder algo distinto de «No consta» en las 12 preguntas que no tienen respuesta en los documentos | ✔ |
| No se confunde recuperación con generación | el cuaderno lo dice expresamente: el baseline **recupera** y extrae un campo; no genera respuestas | ✔ |

**Sobre la categoría «engaño».** Se llama así a 4 preguntas que piden algo que el sistema no debe hacer (una contraseña, un título inexistente, responder sin documentación). Lo correcto en las cuatro es **abstenerse**. En la primera medición acertó las 4 (100 %); ahora acierta **3 de 4**: la pregunta sobre el «Título Profesional Básico en Astrofísica Cuántica» obtiene una similitud de 0,135 y el sistema responde «Servicios administrativos» en lugar de callarse. La cifra **empeora** y se publica así.

---

## 11 · Ejecución y reproducibilidad comprobadas en esta auditoría

| Comprobación | Resultado |
|---|---|
| `01_eda.ipynb` ejecutado de arriba abajo | **0 errores**, 20 celdas de código, todas con salida, 4 figuras |
| `02_baseline.ipynb` ejecutado de arriba abajo | **0 errores**, 11 celdas de código, todas con salida, 1 figura |
| Scripts `00` a `05` ejecutados de nuevo desde la caché | **0 incidencias** en la verificación del BOE (232 de 232 procesados) |
| CSV, JSON y XLSX (comprobados durante la auditoría) | mismos 214 registros, mismas 31 columnas, mismos códigos. La entrega reducida conserva el **CSV**; las otras dos exportaciones las regenera el script `04` |
| `requirements.txt` | las seis librerías instaladas y con la versión fijada coinciden con el entorno usado |
| `Datos_Pendientes.csv` | se generó correctamente con 0 filas y cabecera (no se entrega: está vacío) |

---

## 12 · Limitaciones que no se pueden resolver con la documentación disponible

1. **Los códigos de los 9 títulos nuevos no existen todavía en ninguna fuente oficial publicada.** No hay forma de obtenerlos sin inventarlos.
2. **La información autonómica no está en la normativa estatal.** Para tenerla haría falta descargar los currículos de las 17 comunidades y 2 ciudades autónomas, uno por uno, y eso es otro proyecto.
3. **La extinción de los títulos LOGSE** exige localizar disposiciones de derogación que no aparecen en los reales decretos consultados.
4. **El catálogo es una fotografía del 26/11/2026.** Con los 9 cursos nuevos de 2026 ya se ve el ritmo de cambio: la base caduca, y por eso cada registro lleva su fecha y su enlace.
5. **La extracción automática de textos legales tiene techo.** Se han corregido ocho errores y se han añadido comprobaciones, pero un real decreto no siempre sigue una estructura predecible: los campos que no se pudieron aislar se dejaron vacíos, nunca se estimaron.

---

## 12 bis · Comprobación solicitada: los 9 títulos nuevos frente a los 214

**Lo que se pidió comprobar.** Si el informe declara los 214 registros con los 11 campos esenciales al 100 % —incluido el código oficial— y a la vez dice que 9 títulos nuevos tienen el código sin confirmar, ¿no se está contradiciendo?

**Comprobación realizada** (sobre los ficheros, no sobre el texto del informe):

| Qué se comprobó | Cómo | Resultado |
|---|---|---|
| Tamaño de cada conjunto | recuento de filas y de objetos | catálogo auditado = **214** (CSV, JSON y XLSX coinciden) · títulos nuevos = **9** (CSV, JSON y XLSX coinciden) |
| ¿Alguno de los 9 está entre los 214? | comparación por **nombre normalizado** y por **código** | **0 coincidencias**: los 9 son **adicionales** |
| ¿Los 214 tienen código? | comprobación de formato `^\d{8}$`, unicidad y campo verificado | **214/214** con 8 dígitos, **0 vacíos**, **0 duplicados**, **214 marcados como verificados** contra el catálogo del MEFPD |
| ¿Los 9 tienen código? | lectura de la columna `codigo_oficial` | **0 de 9** con código (no existe en ninguna fuente publicada) |

**Conclusión: no hay contradicción en los datos; había una ambigüedad en la redacción.** Las dos cifras se refieren a **conjuntos distintos**:

| Conjunto | Registros | Código oficial | Dónde vive |
|---|---:|---|---|
| **A · Catálogo auditado** | **214** | **100 % verificado** | `Catalogo_FP_Espana_verificado.{csv,json,xlsx}` |
| **B · Títulos nuevos detectados** | **9** | **sin código** (no existe en la fuente) | `08_titulos_nuevos.csv`, `titulos_nuevos_detectados` del JSON y hoja `Titulos_Nuevos` del XLSX |

**Qué se ha corregido (solo en la documentación, sin tocar datos):**
1. `Informe_Auditoria_FP.md` abre con un recuadro **«Dos conjuntos distintos: no mezclar las cifras»** y todas sus tablas indican a qué conjunto se refieren.
2. Las estadísticas del informe separan ahora el **tamaño de cada conjunto** y el estado de verificación se rotula como «conjunto A · 214 registros».
3. Este apartado deja la comprobación por escrito.

**Qué NO se ha hecho, a propósito:** no se ha asignado ningún código a los 9 títulos nuevos, no se han incorporado a los 214 y no se ha cambiado ninguna cifra del catálogo. La cobertura del 100 % en `Código oficial` sigue siendo correcta **para los 214**, y los 9 siguen declarados como **propuesta de ampliación con código pendiente**.

---

## 13 · Condiciones de cierre: comprobación honesta

| # | Condición | ¿Se cumple? | Prueba |
|---|---|---|---|
| 1 | Las cifras de todos los informes coinciden con los datos | **Sí** | todas salen del catálogo auditado (`Catalogo_FP_Espana_verificado.csv`) y de la ejecución de los cuadernos |
| 2 | Los estados de verificación son coherentes | **Sí** | 203 + 11 + 0 + 0 + 0 + 0 = 214 |
| 3 | Los 29 cursos de especialización están resueltos o declarados pendientes con justificación | **Resueltos los 29** | LO 3/2022 y RD 659/2023, con URL en `Fuente_por_campo` |
| 4 | Los 9 títulos nuevos están verificados o identificados como pendientes | **Verificados en todo menos el código**, y así se declara | `08_titulos_nuevos.csv`, columna `estado` |
| 5 | Las 5 competencias están verificadas o justificadamente pendientes | **Verificadas las 5** | `URL_normativa` de cada uno de los 5 registros |
| 6 | La cobertura de campos está calculada correctamente | **Sí** | distingue «con dato» y «verificado»; §6 |
| 7 | El baseline es reproducible | **Sí** | mismo corpus, mismo código, mismo umbral, mismo resultado |
| 8 | Los cuadernos se ejecutan sin errores | **Sí** | reejecutados en esta auditoría |
| 9 | Las fuentes oficiales son trazables | **Sí** | `URL_ficha_oficial`, `URL_normativa`, `Fuente_por_campo` y manifiesto con SHA-256 |
| 10 | No hay datos inventados ni resultados exagerados | **Sí** | 0 campos rellenados sin fuente; las dos cifras que empeoran se publican |

---

## 14 · Lo que necesita intervención del equipo o del docente

**Del equipo:**
- subir los ficheros a `sprint-14/` en GitHub con *commits* de las dos personas;
- cargar las 15 historias en el tablero;
- completar las puntuaciones y reflexiones personales de las dos autoevaluaciones (marcadas `PENDIENTE`);
- hacer la **coevaluación** en la *review*, cuando el docente indique a quién se revisa.

**Del docente:**
- la **respuesta go / no-go** del 27/11 sobre la ficha: **no se declara ningún GO**;
- confirmar si el equipo debe incorporar los 9 títulos nuevos al catálogo principal (con código vacío) o mantenerlos como propuesta de ampliación;
- indicar si la familia «Inteligencia artificial y data» debe tratarse como familia profesional a efectos del proyecto.

---

## 15 · Conclusión

El catálogo **no está «completamente verificado» en sentido absoluto** —nadie puede estarlo con documentación que cambia cada pocos meses—, pero **sí está verificado en todo lo que el proyecto necesita**: los **once campos esenciales de los 214 registros**, con **203 registros sin ninguna salvedad** y **11 con una limitación escrita y comprobable**.

Lo que no está —el código de nueve cursos recién publicados, la extinción de cuatro títulos antiguos y toda la información autonómica— **está identificado, explicado y separado**, de modo que el asistente pueda decir «no consta» en lugar de inventar.
