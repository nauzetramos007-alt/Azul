# Trabajo 2 · Fichas de los 5 casos de uso

**Cliente:** TurisData Canarias · **Sprint 1**

> **Glosario rápido (para no confundir conceptos).**
> - **Modalidad** = *tipo de dato* con el que trabaja la IA (tablas, texto, imágenes, sonido).
> - **Tipo de aprendizaje** = *cómo aprende* (supervisado, no supervisado, por refuerzo, preentrenado + ajuste, o «no aplica» si son reglas).
> - **Familia de algoritmos** = *tipo de método* que podría servir (regresión, árboles, agrupación, modelos de lenguaje…).
>
> **Truco usado para el tipo de aprendizaje:** «¿Tenemos ejemplos del pasado con la respuesta correcta?» Sí → supervisado. No, y queremos agrupar o detectar rarezas → no supervisado.
>
> **Estado de los datos:** *Existentes* = el cliente los tiene según el enunciado; *Parciales* = existen pero con calidad o contenido por comprobar; *Pendientes* = hay que conseguirlos o crearlos. **Nada de esto se ha comprobado**: no hay datos reales todavía.
>
> ⚠️ **[PENDIENTE S0]** Los «problemas de negocio» son hipótesis derivadas del enunciado. Contrastadlos con las notas de la entrevista y el mapa de empatía.

---

## Caso 1 · Aviso de riesgo de cancelación

| Campo | Contenido |
|---|---|
| **1. Nombre** | Aviso de riesgo de cancelación (basado en la tarjeta C01) |
| **2. Problema de negocio** | Las cancelaciones de última hora dejan noches vacías que ya no se pueden revender. *Hipótesis: es uno de los dolores principales del cliente [CONFIRMAR con notas S0].* |
| **3. Objetivo** | Indicar a recepción **qué reservas tienen más riesgo de cancelarse** y por qué motivos principales, para contactarlas antes de que caduque la cancelación gratuita. Es una **ayuda**, no una decisión automática. |
| **4. Modalidad** | **Datos tabulares** (una fila por reserva). |
| **5. Tipo de aprendizaje** | **Supervisado**: el histórico de reservas contiene la respuesta correcta («se canceló: sí/no»). |
| **6. Familia de algoritmos** | **Clasificación binaria** que devuelve una **probabilidad**. Referencia: regresión logística. Candidatos: árboles y *ensembles* (conjuntos de árboles). Red neuronal: solo si compensa (hay pocos datos y se pierde explicabilidad). |
| **7. Datos necesarios** | Reservas de **2 años o más** (el ejemplo del curso habla de «varios miles»): fecha de reserva y de llegada, antelación, noches, nº de personas, canal, tarifa (flexible / no reembolsable), depósito, importe, isla/alojamiento y **estado final (cancelada sí/no) con su fecha**. **No** se necesitan nombre, correo ni teléfono. |
| **8. Disponibilidad** | **Parcial.** El cliente tiene datos de reservas, pero no sabemos si el estado de cancelación es fiable, si hay fecha de cancelación ni cuántos años cubren. |
| **9. Métrica de éxito** | *Técnica:* **recall** de la clase «cancela» (¿cuántas cancelaciones detectamos?) y **precisión** (¿cuántos avisos son correctos?) en un conjunto de **test separado por fechas**, comparadas con una regla sencilla de referencia. *Negocio:* noches vacías evitadas / ingresos recuperados durante una prueba. |
| **10. Beneficio esperado** | Reducir noches vacías por cancelación tardía y ordenar el trabajo de recepción. **No se cuantifica** porque no hay datos; se medirá en el piloto. |
| **11. Dificultad técnica** | **Media.** Modelo clásico, pero con desbalance, estacionalidad y riesgo de fuga de datos. |

**Por qué estas elecciones.** Se predice una **categoría de dos valores** (clasificación, no regresión, que predice un número). Hay etiqueta histórica, luego **supervisado**. Los datos son filas y columnas, luego **tabulares**. Con pocos miles de filas, los modelos clásicos suelen rendir bien y se **pueden explicar**, algo clave para una directora que no quiere decisiones opacas.

**¿Hace falta IA? Sí, pero se compara con reglas.** Una regla («tarifa flexible + mucha antelación») da una pista; el modelo combina muchas variables a la vez y da una probabilidad. La regla se mantiene como **modelo de referencia**: si el modelo no la mejora claramente, no compensa.

**Riesgos técnicos específicos.** (a) **Desbalance:** si cancela una minoría, un modelo que dice «nadie cancela» acierta mucho y no sirve (por eso se mira recall y precisión, no solo exactitud). (b) **Fuga de datos:** no usar variables que solo se conocen *después* de la cancelación (p. ej. fecha de cancelación, estado del reembolso). (c) **Estacionalidad:** evaluar con un corte por fechas, no mezclando meses. (d) **Cambios de política de tarifas** que invalidan el histórico.

---

## Caso 2 · Resumen semanal de reseñas y alertas de quejas repetidas (ORIGINAL)

| Campo | Contenido |
|---|---|
| **1. Nombre** | Resumen semanal de reseñas y alertas de quejas repetidas |
| **2. Problema de negocio** | Las reseñas son muchas y no se leen todas; las quejas repetidas sobre un mismo alojamiento (ruido, limpieza, wifi…) pasan desapercibidas. *Hipótesis [CONFIRMAR con S0].* |
| **3. Objetivo** | Entregar a la dirección cada semana un **resumen por alojamiento** con los temas más mencionados y una **alerta** cuando un mismo problema se repite, con enlaces a las reseñas originales. |
| **4. Modalidad** | **Texto (lenguaje).** |
| **5. Tipo de aprendizaje** | **Modelo preentrenado** (aprendizaje autosupervisado sobre mucho texto), usado sin entrenar de cero. Para descubrir temas sin categorías previas se puede añadir un paso **no supervisado**. Si más adelante se etiquetan reseñas a mano, podría pasar a **supervisado**. |
| **6. Familia de algoritmos** | **Modelos de lenguaje (LLM)** para resumir; **clasificación de texto** y **agrupación de temas** (representaciones numéricas del texto + clustering). |
| **7. Datos necesarios** | Reseñas: texto, puntuación, fecha, alojamiento e idioma. Para **evaluar**: una muestra pequeña de reseñas leída y etiquetada a mano por el equipo (el tamaño se acuerda con el cliente). |
| **8. Disponibilidad** | **Existentes** (el enunciado indica que hay datos de reseñas). **Por comprobar:** si contienen nombres o datos personales, idiomas presentes y cuántas hay. |
| **9. Métrica de éxito** | % de quejas repetidas que el sistema detecta frente a una lectura manual de una muestra; **cero afirmaciones inventadas** en los resúmenes de la muestra revisada; tiempo que ahorra a la dirección. |
| **10. Beneficio esperado** | Detectar problemas recurrentes antes y con menos esfuerzo; apoyar decisiones de mantenimiento y respuesta a clientes. **No se cuantifica.** |
| **11. Dificultad técnica** | **Media-baja** (se parte de modelos ya hechos), pero con cuidado en privacidad y fiabilidad. |

**Por qué estas elecciones.** El dato es **texto libre**, así que la modalidad es lenguaje. No hay etiquetas, y resumir es una tarea para la que ya existen modelos preentrenados: por eso **preentrenado**, no supervisado a medida. La agrupación de temas es **no supervisada** porque no se definen categorías de antemano.

**¿Hace falta IA?** Una alternativa sin IA es contar **palabras clave** («ruido», «wifi», «limpieza»). Es barata y sirve de referencia, pero falla con sinónimos, otros idiomas y frases como «no se oía nada» (que *no* es una queja). La IA compensa si se verifica contra la lectura manual.

**Riesgos técnicos específicos.** (a) **Alucinaciones:** el resumen puede afirmar algo que ninguna reseña dice → mostrar siempre las reseñas de origen. (b) **Idiomas minoritarios** peor tratados. (c) **Ironía y negaciones.** (d) **Nombres de personas** (huéspedes o empleados) dentro de las reseñas. (e) Enviar texto a un servicio externo → anonimizar antes (ver caso 3 y checklist).

---

## Caso 3 · Control de calidad de los datos de reservas (ORIGINAL)

| Campo | Contenido |
|---|---|
| **1. Nombre** | Control de calidad automático de los datos de reservas |
| **2. Problema de negocio** | El cliente reconoce, según el material del curso, que sus datos **no siempre están completos ni limpios**. Datos defectuosos estropean cualquier modelo y cualquier informe. *[CONFIRMAR con S0]* |
| **3. Objetivo** | Detectar de forma automática duplicados, fechas imposibles, importes o estancias extrañas y campos vacíos, y generar una **lista para revisar a mano**. No corrige nada por su cuenta. |
| **4. Modalidad** | **Datos tabulares.** |
| **5. Tipo de aprendizaje** | **Reglas de validación** (no aprendizaje) + **no supervisado** (detección de anomalías) para lo que las reglas no cubren. No hay lista de errores etiquetada. |
| **6. Familia de algoritmos** | **Reglas** (salida antes que llegada, importe > 0, duplicados exactos) y **detección de anomalías** (p. ej. bosques de aislamiento). |
| **7. Datos necesarios** | La misma tabla de reservas del caso 1 y el catálogo de alojamientos (capacidad máxima, tarifas válidas). |
| **8. Disponibilidad** | **Existentes** (hay que confirmar el acceso y el formato). |
| **9. Métrica de éxito** | Proporción de registros defectuosos que detecta, medida sobre una **muestra revisada a mano**; **% de avisos que resultan ser errores reales** (para no saturar con falsas alarmas); reducción de campos incompletos tras la corrección. |
| **10. Beneficio esperado** | Datos fiables para los casos 1 y 2 y menos revisión manual. Es un **habilitador**: su valor es indirecto. |
| **11. Dificultad técnica** | **Baja.** |

**Por qué estas elecciones.** Es tabular (filas y columnas). **No hay etiquetas** de «dato malo», así que un modelo supervisado no es posible; las **reglas** cubren lo evidente y el enfoque **no supervisado** busca lo «raro» sin saber de antemano qué es.

**¿Hace falta IA?** **Solo en parte.** La mayor parte se resuelve con reglas; la IA se reserva para casos raros que ninguna regla anticipa. Esto es deliberado: *empezar por lo simple*.

**Riesgos técnicos específicos.** (a) Raro **no** significa erróneo: un grupo grande o una estancia larga pueden ser legítimos → siempre revisión humana. (b) Sin etiquetas no se mide el *recall* real, solo sobre muestra. (c) Demasiadas falsas alarmas harían que nadie use la herramienta. (d) **Nunca borrar** datos automáticamente.

---

## Caso 4 · Clasificación de fotos del catálogo

| Campo | Contenido |
|---|---|
| **1. Nombre** | Clasificación automática de fotos de alojamientos (tarjeta C07) |
| **2. Problema de negocio** | Etiquetar a mano las fotos (dormitorio, baño, piscina, terraza, vistas) consume tiempo y retrasa fichas y búsquedas. *Hipótesis; no consta en el enunciado que existan fotos.* |
| **3. Objetivo** | Proponer una etiqueta para cada foto; una persona confirma o corrige. |
| **4. Modalidad** | **Imágenes (visión artificial).** |
| **5. Tipo de aprendizaje** | **Preentrenado + ajuste** (*transfer learning*): se parte de un modelo de visión ya entrenado y se ajusta con unas pocas fotos **etiquetadas** (ese ajuste es **supervisado**). |
| **6. Familia de algoritmos** | **Redes neuronales (modelos de visión)** para clasificación de imágenes. |
| **7. Datos necesarios** | Fotos del catálogo y **etiquetas** para una muestra (orden de magnitud: unos cientos o ~1.000 fotos etiquetadas, según el ejemplo del curso). |
| **8. Disponibilidad** | **Pendiente de conseguir:** no consta que existan fotos ni etiquetas; hay que verificar derechos de uso. |
| **9. Métrica de éxito** | Exactitud **por categoría** en un conjunto de test; % de fotos que una persona debe corregir; tiempo de etiquetado ahorrado. |
| **10. Beneficio esperado** | Ahorro de tiempo administrativo. Beneficio **bajo-medio**, no cuantificado. |
| **11. Dificultad técnica** | **Media.** |

**Por qué estas elecciones.** El dato es **imagen**. Entrenar una red de cero requeriría muchísimas fotos; con pocas, lo razonable es **partir de un modelo preentrenado y ajustarlo**.

**¿Hace falta IA?** **Quizá no.** Si el catálogo son pocos cientos de fotos, **etiquetarlas a mano** sale más barato que montar el sistema. La IA compensa con catálogos grandes o que crecen.

**Riesgos técnicos específicos.** Categorías desbalanceadas (pocas fotos de «vistas»), fotos con poca luz o ambiguas (¿terraza o balcón?), fotos con **personas, matrículas o metadatos de ubicación (GPS)**.

---

## Caso 5 · Recordatorio automático 48 h antes de la llegada (NO REQUIERE IA)

| Campo | Contenido |
|---|---|
| **1. Nombre** | Recordatorio de llegada con instrucciones de entrada (tarjeta C16) |
| **2. Problema de negocio** | Huéspedes que llegan sin saber cómo acceder, llamadas a recepción y esperas. *Hipótesis.* |
| **3. Objetivo** | Enviar un correo automático **48 h antes de la llegada** con las instrucciones de entrada. |
| **4. Modalidad** | **Datos tabulares** (fecha de llegada, idioma, alojamiento), sin tratamiento de IA. |
| **5. Tipo de aprendizaje** | **No aplica:** es una **regla determinista**, no aprende de datos. |
| **6. Familia de algoritmos** | **Reglas / automatización programada** (condición «faltan 48 h» → acción «enviar plantilla»). |
| **7. Datos necesarios** | Fecha de llegada, correo del huésped, idioma, plantilla de instrucciones por alojamiento. |
| **8. Disponibilidad** | **Parciales:** fechas de llegada, sí; **correo** e idioma, por comprobar. |
| **9. Métrica de éxito** | % de reservas con recordatorio enviado a tiempo; nº de consultas «¿cómo entro?» a recepción antes y después; incidencias de llegada. |
| **10. Beneficio esperado** | Menos consultas y llegadas más fluidas. Mejora operativa, **sin riesgo de IA**. |
| **11. Dificultad técnica** | **Baja.** |

**Por qué NO usar IA.** La regla es **exacta** (siempre 48 h), **explicable** y **barata**. Un modelo de IA «decidiría cuándo avisar» sin mejorar nada y añadiría errores posibles, coste y datos extra. Saber decir «aquí no hace falta IA» es parte del criterio profesional.

**Riesgos específicos.** Correo mal escrito; **códigos de acceso enviados por correo** sin protección (mejor un enlace con caducidad); idioma incorrecto; confundir mensaje de servicio con publicidad (no mezclar).

---

## Resumen comparativo (consistente con la matriz, el checklist y el informe)

| Caso | Modalidad | Aprendizaje | Familia | Datos |
|---|---|---|---|---|
| 1. Riesgo de cancelación | Tabular | Supervisado | Clasificación (logística, árboles) | Parciales |
| 2. Resumen de reseñas (ORIG.) | Texto | Preentrenado (+ no supervisado para temas) | LLM / clasificación / agrupación | Existentes (por comprobar) |
| 3. Calidad de datos (ORIG.) | Tabular | Reglas + no supervisado | Reglas + detección de anomalías | Existentes |
| 4. Fotos del catálogo | Imágenes | Preentrenado + ajuste | Redes de visión | Pendientes |
| 5. Recordatorio 48 h | Tabular | No aplica | Reglas (sin IA) | Parciales |
