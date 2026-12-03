# Plan ético y registro de riesgos

**Proyecto:** Asistente de FP (equipo AZUL) · **Responsable de IA responsable:** Juanjo ·
**Versión vigente:** **S14** · revisado el 28/11/2026 tras el dictamen GO del 26/11 (S15 / S16 pendientes de revisión)

> Actualiza el checklist de IA responsable del Sprint 1 para el proyecto final (requisito R6).
> En cada sprint se anota en su columna qué ha cambiado y con qué evidencia comprobable.

## Parte A · Checklist ético (versión proyecto final)
Estado: **✔** cumplido con evidencia · **◐** parcial · **✘** no cumplido · **n/a** no aplica (justificar).

### A1. Propósito y proporcionalidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Qué problema resolvemos y para quién? ¿Es necesario usar IA o basta una regla simple? | — | ✔ | | | `ficha_proyecto.md` §2-3. Se resuelve una búsqueda en 3 fuentes dispersas. **Para el Sprint 14 basta una regla simple** (búsqueda léxica): la IA se evalúa después, no antes |
| ¿Qué pasa si el modelo falla? ¿Quién sale perjudicado? | — | ✔ | | | Quien consulta puede recibir un requisito de acceso equivocado y matricularse sin cumplirlo. Mitigación: texto literal + enlace oficial (R-02) |
| ¿Hay usos indebidos previsibles (dual use)? ¿Qué **no** debe hacerse con el resultado? | — | ✔ | | | Usos no permitidos declarados en el README §7: usar el asistente para **resolver admisiones o baremar** a personas |

### A2. Datos y privacidad (RGPD / LOPDGDD)
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay **datos personales**? ¿Cuáles? ¿Podemos evitarlos (minimización)? | — | ✔ | | | **No hay datos personales**: 4 fuentes son catálogos de títulos, módulos y normas (`plan_datos_licencias.md` §6) |
| ¿Base legal y finalidad claras? ¿Se informa a las personas? | — | n/a | | | No se tratan datos personales, luego no procede base legal de tratamiento |
| ¿Datos sensibles (salud, biometría, menores, origen…)? | — | ✔ | | | Ninguno. Verificado en las 4 fuentes |
| ¿Se pueden reidentificar personas a partir de los datos o de las salidas del modelo? | — | ✔ | | | Las salidas son títulos oficiales y enlaces públicos; no contienen identificadores |
| ¿Licencia de los datos compatible con el uso? ¿Se ha citado la fuente? | — | ✔ | | | `plan_datos_licencias.md` §2: las tres licencias **comprobadas en la fuente con URL y texto literal** (TodoFP, catálogo del MEFPD y BOE), más la atribución redactada en §7 |
| ¿Se guardan datos de usuarios en el demostrador? ¿Dónde y cuánto tiempo? | — | ◐ | | | Decisión tomada: **no se almacenan consultas**. Pendiente de verificar en el demostrador (S16) |

### A3. Sesgo y equidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Quién falta o está infrarrepresentado en los datos (sesgo de muestreo)? | — | ✔ | | | `01_eda.ipynb`: el catálogo es **estatal**, no recoge la oferta de cada comunidad autónoma ni los centros. Familias de 2 títulos frente a otras de 22 |
| ¿Hay variables proxy de atributos protegidos (edad, sexo, origen, discapacidad, ubicación)? | — | ✔ | | | No hay variables de personas en el conjunto; el sesgo posible es de **cobertura territorial**, no demográfico |
| ¿Se ha medido el rendimiento **por subgrupos** (grado, familia…)? | — | ◐ | | | El EDA mide la distribución por grado y familia, y el baseline ya se mide **por tipo de pregunta** (directa, varias fuentes, sin respuesta, engañosa) en `02_baseline.ipynb` §6. La métrica por grado y familia es tarea de S16 (H12) |
| ¿Se han aplicado y evaluado medidas de mitigación? | — | ◐ | | | Medida aplicada en S14: el asistente declara siempre el grado y la familia para que el usuario sepa qué alcance tiene la respuesta |

### A4. Transparencia y explicabilidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿El usuario sabe que interactúa con un sistema de IA? (obligatorio en chatbots) | — | ✔ | | | Requisito de diseño registrado en `ficha_proyecto.md` §8 y en el README §7 |
| ¿Se explica qué variables pesan (permutación / SHAP / Grad-CAM) y con qué límites? | — | ◐ | | | En S14 el «modelo» es una búsqueda léxica: se explica mostrando **qué registro** de la base de datos origina la respuesta y su enlace |
| ¿Se muestra la **incertidumbre** (probabilidad, intervalo, «no sé»)? | — | ✔ | | | Regla del baseline y del futuro RAG: si la cobertura no alcanza el umbral, responder **«no consta»**. El umbral se elige con el conjunto de desarrollo y su efecto está medido: la abstención baja la alucinación del 30,0 % al 5,0 % sobre las 40 preguntas |
| ¿Existe *model card* con usos previstos, límites y métricas? | — | ✘ | | | Prevista para S16 (`sprint-16/docs/model_card.md`) |

### A5. Supervisión humana y robustez
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay una persona que revisa las decisiones importantes y puede corregir? | — | ✔ | | | El uso previsto es informativo: la decisión de matricularse la toma la persona, con el enlace oficial delante |
| ¿Qué ocurre con entradas fuera de distribución, errores del usuario o eventos atípicos? | — | ✔ | | | El baseline devuelve «no consta» cuando no supera el umbral de coincidencia (`02_baseline.ipynb`) |
| ¿Se ha probado con datos reales distintos a los de entrenamiento (generalización)? | — | ✔ | | | Banco de 40 preguntas con **24 de desarrollo y 16 de test separados antes de medir**, partición **estratificada por tipo**, e incluye **8 preguntas sin respuesta en los datos y 4 con premisa falsa** |
| ¿Hay riesgo de sobreconfianza del usuario? ¿Cómo se avisa? | — | ✔ | | | Toda respuesta acompaña el enlace a la ficha oficial y, cuando existe, al BOE (R-01) |

### A6. Impacto y sostenibilidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Impacto social, laboral o ambiental (coste de cómputo, energía)? | — | ✔ | | | El baseline es **determinista y sin GPU**: coste de cómputo mínimo. Se anotará el coste si se incorporan embeddings (H10) |
| ¿Se ha elegido el modelo más simple que cumple el objetivo? | — | ✔ | | | Sí: en S14 **no se entrena ningún modelo**; se empieza por una regla léxica y solo se sube de complejidad si el baseline se queda corto |

## Parte B · Clasificación normativa preliminar

| Cuestión | Respuesta y justificación |
|---|---|
| ¿Trata datos personales? ¿De qué tipo? | **No.** Las 4 fuentes son catálogos públicos de títulos, módulos y normas |
| Base legal / finalidad (si aplica) | No aplica: sin datos personales no hay tratamiento que amparar |
| ¿Necesitaría una evaluación de impacto (EIPD)? | **No.** No hay datos personales, ni perfilado, ni decisiones automatizadas sobre personas |
| **Nivel de riesgo AI Act** | **Riesgo limitado** (obligaciones de transparencia). Es un sistema conversacional que informa a personas: debe quedar claro que se interactúa con una IA y de dónde sale cada dato |
| Obligaciones que se derivan | Transparencia (avisar de que es un sistema de IA), exactitud de la información mostrada con trazabilidad a la fuente oficial, y posibilidad de que la persona verifique el dato en el origen |
| ¿El sistema toma o apoya **decisiones sobre personas**? | **No directamente.** Informa, no evalúa ni barema. Es un riesgo de **uso indebido** (que alguien lo use para admisión), tratado en R-03 |

> Orientación general: un chatbot que informa a personas tiene obligaciones de **transparencia** (riesgo limitado); un sistema que evalúe o decida sobre el acceso de personas a la educación entraría en **alto riesgo**. Este proyecto se declara explícitamente en el primer grupo y prohíbe el segundo uso.

## Parte C · Registro de riesgos

**Probabilidad (P)** e **impacto (I)** de 1 (bajo) a 3 (alto). **Nivel = P × I:** 1-2 bajo · 3-4 medio · 6-9 alto.

| ID | Riesgo (qué puede ir mal y a quién afecta) | Tipo | P | I | Nivel | Medida de mitigación | Responsable | Estado | **Cómo se evaluó la mitigación** |
|---|---|---|---|---|---|---|---|---|---|
| R-01 | El asistente **inventa** un título, un requisito o una norma que no existe (alucinación) y la persona actúa sobre información falsa | modelo | 2 | 3 | **6 alto** | Responder solo con registros de la base; citar `url_ficha_oficial`; responder «no consta» si no hay coincidencia suficiente | Juanjo | **Medido en S14, pendiente de reevaluar en S15** | Métrica propia con umbral ≤ 10 % (`ficha_proyecto.md` §5.4) sobre 40 preguntas. Baseline: **12/40 (30,0 %) sin abstención frente a 2/40 (5,0 %) con abstención**; en test, **2/16 (12,5 %)**, por encima del umbral. La abstención reduce la alucinación, pero **no basta**: queda para S15 |
| R-02 | Se muestra un **requisito de acceso incompleto o desactualizado** y la persona se matricula sin cumplirlo | datos | 2 | 3 | **6 alto** | Mostrar el texto **literal** del requisito (`requisitos_acceso.texto`, 2501 registros) y enlazar a ficha oficial y BOE; no resumir requisitos con el modelo | Nauzet | Abierto | Comprobado: los 2501 requisitos son texto literal de la ficha oficial y el 100 % de los títulos enlaza a su fuente |
| R-03 | El asistente se usa para **decidir sobre personas** (admisión, baremo) en lugar de informar | uso | 1 | 3 | 3 medio | Uso no permitido declarado en README §7 y en el demostrador; el sistema no emite puntuaciones ni rankings | Juanjo | Abierto | En S14 no existe función de puntuación; el riesgo aparece cuando exista el demostrador (S16) |
| R-04 | La **cobertura incompleta** se presenta como completa (p. ej., dar por hecho que un título no tiene formación en empresa o que no hay normativa) | datos | 3 | 2 | **6 alto** | Declarar cobertura por campo en el plan de datos; no interpretar `incluye_fct`, `es_fct` ni `es_optativo` como ausencia real; usar «Norma oficial» cuando el título de la norma no es verificable | Nauzet | **Mitigado en S14** | Verificado con `scripts/08_control_calidad.py`: 0 de 200 títulos de normativa mostrarían una URL; las limitaciones están escritas en `plan_datos_licencias.md` §3 |
| R-05 | El asistente responde sobre el **catálogo estatal** y la persona lo interpreta como «este ciclo se imparte en mi ciudad» | uso | 3 | 2 | **6 alto** | Declarar el alcance en cada respuesta (catálogo estatal, no oferta autonómica) y enlazar a «Dónde estudiar» de la ficha oficial | Nauzet | Abierto | Limitación identificada en el EDA y escrita en el plan de datos §3 (sesgo de muestreo) |
| R-06 | Se almacenan **consultas de usuarios** con datos personales en el demostrador | legal | 1 | 3 | 3 medio | El demostrador no guarda preguntas ni identificadores; sin cuentas ni sesiones | Juanjo | Abierto (diseño) | Pendiente de verificar en el código del demostrador (S16) |
| R-07 | **Sesgo de cobertura por familia**: el asistente funciona peor en las familias con menos títulos y el usuario concluye que «no hay FP de eso» | datos | 2 | 2 | 4 medio | Medir la métrica **por familia** (H12) y avisar cuando una familia tenga pocos títulos | Nauzet | Abierto | El EDA muestra el desequilibrio (de 2 a 22 títulos por familia). La métrica por subgrupo es de S16 |

**Riesgos altos (nivel ≥ 6):** R-01, R-02, R-04, R-05. Todos tienen medida asignada; **R-04 ya está mitigado y evaluado** en S14. R-01, R-02 y R-05 se evalúan al construir el modelo y el demostrador (S15-S16).

## Parte D · Cierre (final del Sprint 16)

- ¿Qué riesgos altos quedaron mitigados y con qué evidencia? ______
- ¿Qué riesgos **residuales** aceptamos y se comunican al cliente? ______
- Limitaciones y usos no permitidos (pasan a la *model card* y a la memoria): ______
- Fecha y firmas del responsable de IA responsable y del equipo: ______
