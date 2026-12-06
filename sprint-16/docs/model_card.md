# Model card · Asistente de FP `TFIDF_1_1+alcance_LR_C1.0` (versión S16)

> La «etiqueta nutricional» del modelo: para qué sirve, con qué datos se entrenó, cuánto vale y **cuándo no debe
> usarse**. Las cifras de esta ficha son las **mismas** que las de `memoria_tecnica.pdf`, el README y
> `experimentos/registro_s16.csv`. Si alguna no coincide, hay un fallo de entrega.
>
> **Versión de esta ficha:** 2 (revisión de cierre del Sprint 16). Incluye la **advertencia metodológica** sobre la
> cifra del 62,5 % (ver la nota de §5) y los resultados de la **medición de latencia** de la auditoría de cierre.

## 1 · Detalles del modelo

| Campo | Contenido |
|---|---|
| **Nombre y versión** | `TFIDF_1_1+alcance_LR_C1.0` · **versión evaluada en S16** = la congelada en S15 (`v1.0-entrega`) |
| **Equipo / responsables** | EQUIPO AZUL · Nauzet y Juanjo · curso IFCD107 (Brief 3) |
| **Fecha de entrenamiento** | Sprint 15 (artefacto del 28/11/2026, `metadatos.json`) · **evaluación**: Sprint 16 — medición ejecutada el **2026-11-29** (marca del sistema en `metadatos`/registro); **entrega**: 10/12/2026 |
| **Repositorio** | raíz de la entrega del Sprint 16; el artefacto viaja en `modelo/modelo_candidato.joblib` |
| **Tipo de modelo y librería** | Recuperador **TF-IDF de palabras** (n-gramas 1-1, `sublinear_tf`, similitud del coseno) + **clasificador de alcance** (regresión logística, `class_weight=balanced`) sobre **12 rasgos** de la pregunta · **scikit-learn 1.9.1**, Python 3.12.4 |
| **Requisitos de ejecución** | Python **3.12.4** (probado en Windows 10 10.0.19045 y Windows 11) · sin GPU · **carga del modelo 0,33 s** · **~2 s** hasta la primera pantalla · **29,8 ms** de mediana por consulta (p95 62 ms), medidos en 180 consultas |
| **Hiperparámetros** | `C = 1.0`, 12 rasgos, umbral de abstención **0,5221**, índice sobre **223 títulos × 9 campos**, BM25 auxiliar con `k1 = 1.5`, `b = 0.75` |
| **Semilla y reproducción** | `SEMILLA = 42` · `notebooks/04_evaluacion.ipynb` (reproduce el test y genera las métricas) · artefacto verificado por `sha256` |
| **Licencia** | Código y documentación del equipo: **MIT**. Datos: MEFPD (Catálogo Nacional de Ofertas, TodoFP) y BOE, con sus condiciones de reutilización (sin CC). No se redistribuye ningún modelo de lenguaje |

## 2 · Uso previsto

* **Uso principal:** responder preguntas sobre el **catálogo estatal de Formación Profesional** (Grados D y E:
  código oficial, denominación, nivel, duración, familia, número de módulos) **citando la ficha oficial**.
* **Usuarios previstos:** personas que quieren estudiar FP, orientadores educativos y familias.
* **Decisión que apoya (y cuál sigue siendo humana):** ayuda a **verificar** si un ciclo existe, qué pide y qué
  dura. La persona decide qué estudia; el sistema **no** recomienda, no ordena opciones y no puntúa a nadie.
* **Usos fuera de alcance / no permitidos:** resolver procesos de **admisión**, emitir **baremos**, decidir sobre el
  acceso de una persona a la educación, informar sobre **centros, plazas, notas de corte, precios o calendario**
  (no están en las fuentes), y responder **recuentos o listados** (no sabe hacerlo).

## 3 · Datos

| | Entrenamiento y ajuste (desarrollo) | Validación | Test |
|---|---|---|---|
| **Fuente y licencia** | Catálogo Nacional de Ofertas (MEFPD), fichas de TodoFP y reales decretos del BOE. **Sin licencia CC**: condiciones propias de reutilización citando la fuente | igual | igual |
| **Tamaño** | **223 títulos** (185 Grado D + 38 Grado E) · **40 preguntas** de banco: 24 de desarrollo | validación cruzada 5×3 sobre esas 24 | **16 preguntas**, reservadas hasta la medición |
| **Cómo se partió** | Partición estratificada por tipo, semilla 42, **fijada en S14 antes de medir** | `RepeatedStratifiedKFold(5×3)`, umbral elegido dentro del pliegue de entrenamiento | Se evaluó **una vez** en S15 y se ha **reproducido** en S16 |

* **Sesgos de muestreo conocidos:** el catálogo es **estatal** (sin oferta autonómica, centros ni plazas); hay
  familias con **2 títulos** frente a otras con **22**; las horas por módulo solo constan en el **2,1 %** de los
  módulos; el banco de 40 preguntas **no es una muestra aleatoria** de las preguntas reales.
* **Datos personales: no.** Ninguna tabla ni fichero contiene datos de personas, y el demostrador **no guarda
  consultas** (comprobado con una prueba automática).

## 4 · Factores relevantes

Grupos y condiciones que cambian el rendimiento, medidos en el Sprint 16:

* **Qué pide la pregunta:** `abstencion` y `correccion` **5/5** en test; `dato` **3/3**; `titulo` **2/4**;
  `agregado` (recuentos y listados) **0/4**.
* **Si la pregunta pide el código oficial:** fue el subgrupo con la brecha más grande (**1/5 = 20 %** antes de la
  mitigación, **3/5 = 60 %** después).
* **Grado del título:** Medio **6/7** · Superior **4/7** · Básico **0/2** (n = 2: **no analizable**).
* **Preguntas con vocabulario fuera de alcance** (centros, plazas, notas, precios): **3/3** acertadas por
  abstención. Es el mejor comportamiento del sistema.
* **Familia profesional:** **no analizable** por subgrupo (8 familias para 16 preguntas de test).

## 5 · Métricas

| Métrica | Baseline (S14, test) | Modelo en test (S15) | Modelo en test (S16, tras mitigación) | ¿Es comparable? | Comentario |
|---|---|---|---|---|---|
| **Acierto** (métrica congelada en S14) | 4/16 = 25,0 % | 7/16 = **43,8 %** | **10/16 = 62,5 %** | **43,8 %: referencia no sesgada** · **62,5 %: condicionada** (ver nota) | Mejora sobre el baseline, pero **no alcanza el umbral del cliente (≥ 80 %)** |
| **Alucinaciones** (contestar cuando tocaba abstenerse) | 2/16 = 12,5 % | 0/16 = **0,0 %** | **0/16 = 0,0 %** | Sí, mismas condiciones | **Cumple** el umbral del cliente (≤ 10 %) |
| **Recall@1 / MRR@5** (recuperación, sin umbral) | — | 1,000 / 1,000 | 1,000 / 1,000 | Sí | Encuentra el título; el problema es decidir y leer |
| **Desarrollo (en ajuste)** | 10/24 = 41,7 % | 18/24 = 75,0 % | 18/24 = 75,0 % | **No comparable con el test** | **Optimista por construcción** (el clasificador vio esas preguntas) |
| **Validación cruzada 5×3** | 0,373 ± 0,207 | 0,667 ± 0,177 | — | Sí (misma CV) | Estimación no sesgada de S15 |
| **Acierto solo en lo que contesta (precisión)** | — | 2/6 = 33,3 % | **5/6 = 83,3 %** | Condicionada, como la fila de acierto | Después de la mitigación se contesta **lo mismo** pero mejor |
| **Latencia de una consulta completa** | — | 0,026 s (en cuaderno) | **0,0298 s** de mediana · p95 0,062 s | **No comparable con S14** (medía solo la búsqueda léxica) | Medida en 180 consultas sobre el demostrador real |

> **Nota metodológica obligatoria (léase antes de usar la cifra del 62,5 %).** La mejora de **7/16 a 10/16** es una
> **comparación condicionada**: la corrección M-4 se diseñó a partir del **análisis de los fallos de ese mismo test**
> y **no pudo validarse en desarrollo**, porque el subtipo de pregunta que la motiva no existe en el conjunto de
> desarrollo. Es un **resultado medido en este test**, no una estimación de rendimiento futuro; **no debe usarse para
> prometer rendimiento**. La referencia **no sesgada** sigue siendo **43,8 %**. La validación independiente
> (preguntas nuevas, redactadas sin mirar el test) queda como trabajo pendiente y está prevista para el Sprint 17.

* **Incertidumbre:** el intervalo del 95 % del acierto en test es **[37,5 %, 87,5 %] después** y [18,8 %, 68,8 %]
  antes (bootstrap, 2 000 réplicas, semilla 42). **Los dos intervalos se solapan**: con 16 preguntas **no se puede
  afirmar significación estadística**, solo que se aciertan 3 más sin contestar ninguna pregunta adicional.
* **Límite del instrumento:** la métrica congelada **no puede acreditar un recuento** (`agregado` = fallo siempre),
  así que el **techo real es 30/40 = 75 %**, por debajo del umbral del cliente. No es un defecto del modelo: es el
  instrumento de medida.

## 6 · Rendimiento por subgrupos (test, 16 preguntas)

| Subgrupo | n | Acierto antes | Acierto después | Diferencia con el global (después) | ¿Es aceptable? |
|---|---|---|---|---|---|
| `abstencion` (debe decir «No consta») | 3 | 3/3 | 3/3 | +37,5 pp | Sí |
| `correccion` (premisa falsa) | 2 | 2/2 | 2/2 | +37,5 pp | Sí (n = 2, anécdota) |
| `dato` (horas, nivel, rótulo, familia) | 3 | 2/3 | **3/3** | +37,5 pp | Sí |
| `titulo` (código oficial) | 4 | 0/4 | **2/4** | −12,5 pp | **Parcial**: quedan 2 abstenciones |
| `agregado` (recuentos y listados) | 4 | 0/4 | 0/4 | −62,5 pp | **No**: fuera de alcance declarado |
| Pide el código oficial | 5 | 1/5 | **3/5** | — | Parcial |
| Grado Medio · Superior · Básico | 7·7·2 | 4·3·0 | **6·4·0** | — | Básico no analizable (n = 2) |

## 7 · Análisis ético y de riesgos

* **Clasificación AI Act / RGPD:** **riesgo limitado** (obligaciones de transparencia); **sin datos personales**, por
  lo que no hay base legal que amparar ni evaluación de impacto. Justificación completa en `riesgos_eticos.md` §2.
  No es alto riesgo porque **no evalúa ni decide** sobre el acceso de personas a la educación, y ese uso está
  prohibido por diseño.
* **Riesgos principales y mitigaciones aplicadas** (registro cerrado, **16 riesgos**): invención de datos (R-01)
  — **cerrado**, 0 alucinaciones y cuatro guardas en el código; requisitos incompletos (R-02) — se lee el texto
  literal y se enlaza la fuente; uso para decidir sobre personas (R-03) — prohibido y declarado; cobertura
  presentada como completa (R-04) y confusión con la oferta autonómica (R-05) — cerrados con avisos explícitos;
  acierto insuficiente (R-08) y recuentos fuera de alcance (R-09) — **abiertos, medidos y comunicados**;
  efecto colateral de la mitigación (R-14) — medido y acotado; **mejora condicionada por el análisis del test
  (R-16) — abierto y declarado**: la cifra del 62,5 % no se presenta como expectativa de rendimiento.
* **Supervisión humana:** el sistema informa; la decisión de matricularse la toma la persona con la ficha oficial
  delante. No hay decisiones automatizadas sobre personas.
* **Transparencia hacia el usuario:** el demostrador avisa de que es un sistema de IA, cita la fuente oficial de
  cada respuesta y muestra en cada respuesta la probabilidad del clasificador frente al umbral, la etiqueta de
  confianza y las métricas reales del modelo (62,5 % de acierto, 0 alucinaciones, intervalo del 95 %). El propio
  aviso indica que la cifra **no sustituye** a la ficha oficial.
* **Cómo se ha revisado este proyecto (para que no se confunda con una verificación externa):** la revisión con la
  rúbrica del Sprint 16 es **interna y documental**, hecha por el propio EQUIPO AZUL. **No la ha realizado una
  persona ajena** y **no hay prueba en limpio externa**: el repositorio del equipo aún no está publicado. La
  auditoría de cierre (metodología, latencia y revisión con la rúbrica) está en la carpeta de trabajo de la
  auditoría de cierre, que **no forma parte** de esta entrega.

## 8 · Limitaciones y recomendaciones

* **Cuándo no fiarse del modelo:** preguntas de **recuento o listado** («cuántos ciclos…», «qué títulos hay en…»);
  preguntas sobre **centros, plazas, notas de corte, precios o calendario**; preguntas que pidan el **código oficial**
  (acierta 3 de 5); cualquier pregunta sobre un título que **no esté en el catálogo**; y cuando la interfaz muestre
  **confianza baja** o una abstención.
* **La explicación no es causal:** la importancia por permutación dice **qué usa** el modelo, no **qué provoca** el
  acierto, y los campos del índice son redundantes entre sí.
* **Recomendaciones para quien lo use:** verificar siempre el dato en la ficha oficial enlazada; usarlo para
  orientar y localizar, no para resolver una admisión; y no presentarlo como un sistema que «sabe contar».
* **Antes de un despliegue real habría que:** ampliar el banco con el **subtipo «código oficial» en desarrollo**,
  construir un **lector de recuentos** y **redefinir la métrica** para que pueda acreditarlos, añadir la **oferta
  autonómica**, y repetir la evaluación con un test más grande (el intervalo actual es de 50 puntos).

## 9 · Contacto y mantenimiento

**Responsable:** Nauzet (IA responsable en S16) y Juanjo (Scrum Master) · **Reevaluación:** en cada sprint con
cambios en el catálogo o en el banco; **obligatoria** si cambia el catálogo oficial, porque el artefacto es de S15 y
**no** se ha reentrenado en S16. Los datos se consultaron el 26/11/2026.
