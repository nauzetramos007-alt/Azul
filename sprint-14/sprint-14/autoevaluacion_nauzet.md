# Autoevaluación y coevaluación · Nauzet

**Proyecto:** Asistente de FP (equipo AZUL) · **Sprint 14** · curso IFCD107 ·
**Roles en S14:** Scrum Master + Responsable de datos

> **Cómo está este documento.** Los apartados con datos, resultados y tareas son **hechos
> verificables del repositorio**. Los apartados marcados 🔴 son **personales** y se entregan como
> **BORRADOR PENDIENTE DE VALIDACIÓN**: la propuesta se apoya solo en hechos documentados, pero la
> valoración final la confirma Nauzet. Ninguna opinión de este documento está inventada.

---

## 1. Autoevaluación

### 1.1 · Repaso rápido (estado real del proyecto)

| Pregunta | Respuesta |
|---|---|
| ¿La ficha se entregó y tiene el **go** del docente? | La ficha está en `sprint-14/ficha_proyecto.md`. El **GO del docente está pendiente**: es la única aprobación externa del sprint |
| ¿Los datos son reales, con **fuente y licencia**, y la descarga funciona? | **Sí.** 4 fuentes oficiales documentadas en `plan_datos_licencias.md` §1; `descargar_datos.py` es reanudable y conserva los originales |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | **Sí.** `01_eda.ipynb` §11 y `plan_datos_licencias.md` §3 |
| ¿El baseline usa una métrica definida **antes** de mirar resultados? | **Sí.** Congelada en `02_baseline.ipynb` §1. Resultado: **17/24 (70,8 %) en desarrollo · 9/16 (56,2 %) en test**, por debajo del umbral del 80 % |
| ¿La partición evita fugas? | **Sí** en lo posible: no hay serie temporal, y el test se evaluó una sola vez. Limitación declarada: el reparto aleatorio dejó un test más difícil que el desarrollo |
| ¿Hay un backlog de 10–15 historias? | **Sí.** 15 historias y 36 tareas en `backlog_y_sprints.md`, con Sprint Backlog y estado |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | **Sí.** 7 riesgos con probabilidad × impacto, medida, responsable y evaluación (`riesgos_eticos.md`) |
| ¿El repositorio tiene README y `requirements.txt`? | **Sí**, ambos en la raíz. Los **commits por persona están pendientes**: el repositorio Git aún no se ha inicializado (ver `backlog_y_sprints.md` §9) |
| ¿Hemos hecho coevaluación y retro? | La **retrospectiva está registrada** (`backlog_y_sprints.md` §8). La coevaluación se completa en la review (§2 de este documento) |

### 1.2 · Resultados objetivos del Sprint 14

| Concepto | Valor |
|---|---|
| Enseñanzas catalogadas | **223** (185 de Grado D + 38 de Grado E) |
| Cobertura frente al catálogo oficial | **100 %** (223/223 códigos) |
| Módulos | 1 586 · Relaciones título–módulo: 3 053 |
| Requisitos de acceso | 2 501 |
| Relaciones de acceso a especializaciones | 281 (38/38 cursos) |
| Familias profesionales | 27 |
| Normas documentadas | 200 |
| Baseline · desarrollo | **17/24 (70,8 %)** |
| Baseline · test | **9/16 (56,2 %)** — por debajo del umbral del 80 % |
| Integridad de la base de datos | `integrity_check` ok · 0 violaciones de clave foránea · 0 duplicados |

### 1.3 · Tareas y responsabilidades documentadas

Como **Responsable de datos** y **Scrum Master**, las tareas registradas a mi nombre en el Sprint
Backlog son:

| Tarea | Qué se entregó | Estado |
|---|---|---|
| T14-01 Auditoría de las soluciones anteriores | Se comprobó que las dos soluciones previas eran idénticas (mismo SHA-256) y tenían 214 títulos | Hecha |
| T14-02 Localizar la fuente oficial | API del Catálogo Nacional de Ofertas (MEFPD) | Hecha |
| T14-03 Descarga reproducible | 238 fichas de TodoFP, 361 reales decretos, 3 catálogos PDF | Hecha |
| T14-04 Extracción del catálogo | 185 títulos D + 38 E | Hecha |
| T14-05 Modelo relacional y carga | 10 tablas con PK, FK, índices y trazabilidad | Hecha |
| T14-06 / T14-07 Fuentes y atribución | `plan_datos_licencias.md` §1 y §7 | Hecha |
| T14-11 / T14-12 EDA y huella del conjunto | `01_eda.ipynb` con 5 gráficos y SHA-256 | Hecha |
| T14-13 / T14-14 / T14-15 Validación, informe y control | `05_validar_db.py`, `informe_calidad_datos.md`, `08_control_calidad.py` | Hecha |
| T14-21 / T14-22 Banco de preguntas y partición | 40 preguntas en 6 tipos · 24/16 | Hecha |
| Gestión Scrum | `backlog_y_sprints.md`: Product Backlog, Sprint Backlog, tablero, seguimiento y retrospectiva | Hecha |

### 1.4 · Puntuación con la rúbrica 🔴 BORRADOR PENDIENTE DE VALIDACIÓN

| Criterio | Propuesta (1–4) | Fundamento (hecho documentado) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **3** | Los dos cuadernos se ejecutan de arriba abajo sin errores; la métrica y la partición se congelaron antes de medir; el informe de calidad cubre nulos, duplicados, valores raros y sesgos. El baseline **no** alcanza el umbral del 80 % | Llegar al 80 % en test con un modelo de S15 |
| Reproducibilidad | **3** | Hay `requirements.txt` con versiones fijas, script de descarga reanudable, semilla fija (42) y una huella SHA-256 del conjunto. **Falta** el historial de commits por persona | Inicializar el repositorio y que cada persona haga sus commits |
| Análisis y comunicación al cliente | **3** | La ficha define la decisión que se apoya y el umbral en términos del cliente; el EDA y el baseline se explican sin jerga. **No** se cuantifica el valor en euros u horas | Cuantificar el ahorro de tiempo de forma medible |
| IA responsable | **3** | 7 riesgos específicos con probabilidad × impacto, medida y responsable; clasificación AI Act justificada; el README explica qué se pidió a la IA y qué se comprobó a mano | Enlazar cada riesgo alto a una historia del backlog |

> **Nota:** estas puntuaciones son una **propuesta razonada**, no una autoevaluación firmada.
> Nauzet debe revisarlas, corregirlas y confirmarlas.

### 1.5 · Reflexión individual 🔴 BORRADOR PENDIENTE DE VALIDACIÓN

**Lo que más costó, según lo documentado:** la calidad del dato, no el volumen. La primera entrega
tenía 223 títulos correctos pero **78 títulos con módulos incompletos** y **202 con los perfiles
mezclados**, y no se detectó hasta la auditoría posterior. El trabajo real consistió en comparar la
base de datos contra las fichas oficiales una por una.

**Uso de IA, según lo documentado:** se usó IA como apoyo para escribir el código de extracción y
para revisar la estructura del proyecto. Lo comprobado a mano fueron las cuatro fuentes oficiales
(PDF del catálogo, fichas de TodoFP y reales decretos del BOE), y todas las cifras de los entregables
se obtuvieron con consultas SQL sobre la base de datos, no de la memoria del modelo. Se detectaron y
corrigieron dos errores que las entregas anteriores arrastraban: faltaban 9 cursos de especialización
y un título de FP Básica apuntaba a la ficha de Grado Medio.

> **Nauzet debe reescribir estos dos párrafos con su propia experiencia.** Lo que hay aquí son hechos
> del repositorio, no su vivencia personal.

---

## 2. Coevaluación (durante la review, unos 10 minutos) 🔴 BORRADOR PENDIENTE DE VALIDACIÓN

**Trabajo revisado de:** el equipo AZUL (compañero: Juanjo) · **Revisado por:** Nauzet

| Entregable | ¿Está y se entiende? | Comentario (hecho verificable) |
|---|---|---|
| `ficha_proyecto.md` | ✔ | Tiene pregunta de negocio, decisión, dos métricas, umbral y partición |
| `plan_datos_licencias.md` | ✔ | 4 fuentes con enlace, licencia y fecha; diccionario de variables; linaje |
| `01_eda.ipynb` | ✔ | 13 celdas, 5 gráficos, informe de calidad al final; ejecuta sin errores |
| `02_baseline.ipynb` | ✔ | Métrica y partición antes de medir; resultado 9/16 en test declarado sin adornos |
| `backlog_y_sprints.md` | ✔ | 15 historias, 36 tareas, tablero, seguimiento y retrospectiva |
| `riesgos_eticos.md` | ✔ | 7 riesgos con P×I, medida, responsable y evaluación |
| `README.md` + `requirements.txt` | ✔ | Se puede reproducir siguiendo el README |

| Criterio | Propuesta (1–4) | Comentario |
|---|---|---|
| Corrección técnica | **3** | Los cuadernos se ejecutan y la base de datos pasa las 9 comprobaciones de control |
| Reproducibilidad | **3** | Hay versiones fijas, semilla y huella; faltan los commits |
| Análisis y comunicación al cliente | **3** | Se entiende la pregunta y la métrica; falta cuantificar el valor en tiempo |
| IA responsable | **3** | 7 riesgos específicos y explicación del uso de IA |

- **Lo que está muy bien:** la trazabilidad. Cada título enlaza a su ficha oficial y cada norma a su
  documento del BOE, y el control automático impide publicar una norma con una URL como título.
- **Lo que yo cambiaría, y por qué:** estratificar la partición del banco de preguntas por tipo, porque
  el reparto aleatorio dejó un test más difícil que el desarrollo y eso hace menos comparables las cifras.

> Se valora el **trabajo**, no a la persona. Nauzet debe confirmar o corregir cada valoración.
