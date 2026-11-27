# Autoevaluación y coevaluación · Juanjo

**Proyecto:** Asistente de FP (equipo AZUL) · **Sprint 14** · curso IFCD107 ·
**Roles en S14:** Responsable técnico + Responsable de IA responsable

> **Cómo está este documento.** Los apartados con datos, resultados y tareas son **hechos
> verificables del repositorio**. Los apartados marcados 🔴 son **personales** y se entregan como
> **BORRADOR PENDIENTE DE VALIDACIÓN**: la propuesta se apoya solo en hechos documentados, pero la
> valoración final la confirma Juanjo. Ninguna opinión de este documento está inventada.

---

## 1. Autoevaluación

### 1.1 · Repaso rápido (estado real del proyecto)

| Pregunta | Respuesta |
|---|---|
| ¿La ficha se entregó y tiene el **go** del docente? | La ficha está en `sprint-14/ficha_proyecto.md`. El **GO del docente está pendiente**: es la única aprobación externa del sprint |
| ¿Los datos son reales, con **fuente y licencia**, y la descarga funciona? | **Sí.** 4 fuentes oficiales; `descargar_datos.py` reanudable y conserva los originales |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | **Sí.** `01_eda.ipynb` §11 |
| ¿El baseline usa una métrica definida **antes** de mirar resultados? | **Sí.** Congelada en `02_baseline.ipynb` §1. Resultado: **17/24 (70,8 %) en desarrollo · 9/16 (56,2 %) en test**, por debajo del umbral del 80 % |
| ¿La partición evita fugas? | **Sí** en lo posible: no hay serie temporal y el test se evaluó una sola vez. Limitación declarada en `02_baseline.ipynb` §7.1 |
| ¿Hay un backlog de 10–15 historias? | **Sí.** 15 historias y 36 tareas con estado |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | **Sí.** 7 riesgos; R-04 (cobertura incompleta presentada como completa) está mitigado y evaluado con `scripts/08_control_calidad.py` |
| ¿El repositorio tiene README y `requirements.txt`? | **Sí**, ambos en la raíz. Los **commits por persona están pendientes**: repositorio Git sin inicializar |
| ¿Hemos hecho coevaluación y retro? | La **retrospectiva está registrada** (`backlog_y_sprints.md` §8). La coevaluación se completa en la review (§2) |

### 1.2 · Resultados objetivos del Sprint 14

| Concepto | Valor |
|---|---|
| Enseñanzas catalogadas | **223** (185 de Grado D + 38 de Grado E) |
| Cobertura frente al catálogo oficial | **100 %** (223/223 códigos) |
| Módulos | 1 586 · Relaciones título–módulo: 3 053 |
| Requisitos de acceso | 2 501 |
| Relaciones de acceso a especializaciones | 281 (38/38 cursos) |
| Familias profesionales | 27 |
| Normas documentadas | 200, de las cuales 187 con título legible y 178 con fecha |
| Baseline · desarrollo | **17/24 (70,8 %)** |
| Baseline · test | **9/16 (56,2 %)** — por debajo del umbral del 80 % |
| Integridad de la base de datos | `integrity_check` ok · 0 violaciones de clave foránea · 0 duplicados |

### 1.3 · Tareas y responsabilidades documentadas

Como **Responsable técnico** y **Responsable de IA responsable**, las tareas registradas a mi nombre
en el Sprint Backlog son:

| Tarea | Qué se entregó | Estado |
|---|---|---|
| T14-08 Enlace a la ficha oficial | 223/223 títulos con `url_ficha_oficial` | Hecha |
| T14-09 Normativa enlazada | Título, número y fecha desde el `<title>` del BOE; 187/200 con título legible | Hecha |
| T14-10 Regla de presentación de normativa | El control comprueba que 0 de 200 normas mostrarían una URL como título | Hecha |
| T14-16 Inventario de campos | 65 campos con tabla, tipo, cobertura, fuente y utilidad | Hecha |
| T14-17 Propuesta y aprobación de campos | Clasificación en grupos A / B / C aprobada por el cliente el 26/11 | Hecha |
| T14-18 Fijar métrica y partición | `aciertos/40`, umbral 80 %, partición 24/16, congeladas antes de medir | Hecha |
| T14-19 Recuperador léxico | Recuperador determinista con umbral de «no consta» | Hecha |
| T14-20 Evaluación del baseline | 17/24 en desarrollo · 9/16 en test | Hecha |
| Responsabilidad de IA responsable | `riesgos_eticos.md`: checklist ético, clasificación AI Act y 7 riesgos | Hecha |

### 1.4 · Puntuación con la rúbrica 🔴 BORRADOR PENDIENTE DE VALIDACIÓN

| Criterio | Propuesta (1–4) | Fundamento (hecho documentado) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **3** | Los cuadernos se ejecutan sin errores; métrica y partición congeladas antes de medir; el baseline es el modelo más simple posible (sin entrenamiento). **No** se alcanza el umbral del 80 % | Superar el 56,2 % con TF-IDF o embeddings en S15 |
| Reproducibilidad | **3** | Versiones fijas en `requirements.txt`, semilla 42, huella SHA-256 y script de descarga reanudable. **Faltan** los commits de cada persona | Publicar el repositorio con el historial real de cada integrante |
| Análisis y comunicación al cliente | **3** | La ficha define la decisión y el umbral en términos del cliente; el resultado del baseline se declara sin adornos (50 % → 56,2 % tras mejorar los datos) | Cuantificar horas o errores evitados |
| IA responsable | **3** | 7 riesgos con probabilidad × impacto, medida, responsable y evaluación; clasificación de riesgo AI Act justificada; R-04 mitigado y verificado | Enlazar cada riesgo alto con una historia del backlog |

> **Nota:** estas puntuaciones son una **propuesta razonada**, no una autoevaluación firmada.
> Juanjo debe revisarlas, corregirlas y confirmarlas.

### 1.5 · Reflexión individual 🔴 BORRADOR PENDIENTE DE VALIDACIÓN

**Lo que más costó, según lo documentado:** que las cifras fueran honestas. En la primera medición el
baseline daba **8/16 (50 %)** y, al corregir la extracción de módulos, subió a **9/16 (56,2 %)**
sencillamente porque el índice tenía más información. Hubo que resistir la tentación de presentarlo
como un avance del modelo: la métrica, el umbral y la partición no se tocaron.

**Uso de IA, según lo documentado:** se usó IA como apoyo para escribir código y revisar la
estructura. Lo comprobado a mano fueron las fuentes oficiales, y el propio proceso dejó dos lecciones
verificables: `normativas.titulo` tenía una URL en 166 de 200 normas (cobertura del 17 %, no del
100 %), y el título 12240704 tenía 9 módulos de una ficha LOGSE que comparte nombre con la LOE.

> **Juanjo debe reescribir estos dos párrafos con su propia experiencia.** Lo que hay aquí son hechos
> del repositorio, no su vivencia personal.

---

## 2. Coevaluación (durante la review, unos 10 minutos) 🔴 BORRADOR PENDIENTE DE VALIDACIÓN

**Trabajo revisado de:** el equipo AZUL (compañero: Nauzet) · **Revisado por:** Juanjo

| Entregable | ¿Está y se entiende? | Comentario (hecho verificable) |
|---|---|---|
| `ficha_proyecto.md` | ✔ | Pregunta de negocio en una frase, decisión, dos métricas y umbral |
| `plan_datos_licencias.md` | ✔ | 4 fuentes con licencia, diccionario de variables con denominadores explícitos y linaje |
| `01_eda.ipynb` | ✔ | 13 celdas y 5 gráficos; cada cobertura indica su denominador |
| `02_baseline.ipynb` | ✔ | El diagnóstico de errores explica por qué falla (palabras meta, relaciones de acceso, test más difícil) |
| `backlog_y_sprints.md` | ✔ | Sprint Backlog con 36 tareas y evidencia por tarea; trabajo futuro en S15 sin ejecutar |
| `riesgos_eticos.md` | ✔ | 7 riesgos; el riesgo de cobertura incompleta está marcado como mitigado con prueba |
| `README.md` + `requirements.txt` | ✔ | Reproducible siguiendo el README, con versiones fijas y semilla |

| Criterio | Propuesta (1–4) | Comentario |
|---|---|---|
| Corrección técnica | **3** | 9 comprobaciones de control superadas; los cuadernos se ejecutan de principio a fin |
| Reproducibilidad | **3** | Todo reproducible salvo el historial de commits, que aún no existe |
| Análisis y comunicación al cliente | **3** | El baseline se explica sin jerga y con su límite declarado |
| IA responsable | **3** | Registro de riesgos específico y uso de IA documentado en el README |

- **Lo que está muy bien:** el control automático de calidad. Impide publicar una norma con una URL
  como título y verifica que ningún título se quede sin módulos.
- **Lo que yo cambiaría, y por qué:** añadir más preguntas al banco antes de S15, porque con 16 en test
  cada acierto mueve la métrica más de 6 puntos y eso la hace frágil.

> Se valora el **trabajo**, no a la persona. Juanjo debe confirmar o corregir cada valoración.
