# Autoevaluación y coevaluación · Nauzet

**Proyecto:** Asistente de FP · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo
**Sprint 14** · curso IFCD107 · **Roles en S14:** Scrum Master · Responsable de datos
**Mi cuenta de GitHub:** `nauzetramos007-alt` (cuenta propietaria del repositorio)

> Este documento habla de **una persona**: lo que hice **yo** en el Sprint 14, lo que aprendí, lo que
> mejoraría y cómo valoro el trabajo de mi compañero. La coevaluación va **dentro de este mismo fichero**
> (§2). Todo lo que se afirma aquí está sacado del repositorio: el reparto de tareas de
> `backlog_y_sprints.md` §3 y el historial de commits. No se atribuye nada que no esté registrado.

---

## 1. Autoevaluación

### 1.1 · Estado del proyecto

| Pregunta | Respuesta |
|---|---|
| ¿La ficha está entregada y corregida? | Sí. `sprint-14/ficha_proyecto.md`, versión 2, con las correcciones del dictamen aplicadas |
| ¿Los datos tienen fuente y licencia comprobadas? | Sí. **3 fuentes oficiales** (Catálogo del MEFPD, TodoFP y BOE) y **5 conjuntos de datos** (D1–D5), con las licencias leídas en la propia web y copiadas en `plan_datos_licencias.md` |
| ¿Hay EDA e informe de calidad? | Sí. `01_eda.ipynb`, con 5 gráficos y el informe de calidad al final |
| ¿El baseline tiene métrica fijada antes de medir? | Sí. En `02_baseline.ipynb` §1 se fijan la métrica, el umbral de aciertos, el umbral de alucinaciones y la partición, antes de ver resultados |
| ¿Se miden las alucinaciones? | Sí. 12,5 % en test, por encima del 10 % que nos habíamos puesto |
| ¿El banco de preguntas está completo? | Sí. 40 preguntas: 20 directas, 8 de varias fuentes, 8 sin respuesta y 4 engañosas. P16 y P28 ya coinciden con la base de datos |
| ¿Hay backlog y registro de riesgos? | Sí. 15 historias y 42 tareas con su evidencia; 7 riesgos con probabilidad, impacto y medida |
| ¿El repositorio está publicado? | **Sí.** `https://github.com/nauzetramos007-alt/Azul`, público y con commits de las dos cuentas |
| ¿Está resuelto el tiempo de partida? | **Sí, medido con cronómetro** el 30/11/2026 con 7 consultas (`ficha_proyecto.md` §5.1 A): media **1,70 min** → objetivo **1,19 min** (−30 %). La estimación previa (3,37 → 2,36 min) queda solo como referencia |

### 1.2 · Resultados del Sprint 14

| Concepto | Valor |
|---|---|
| Enseñanzas catalogadas | 223 (185 de Grado D + 38 de Grado E) |
| Cobertura frente al catálogo oficial | 100 % (223 de 223) |
| Módulos / relaciones título–módulo | 1 586 / 3 053 |
| Requisitos de acceso | 2 501 (2 220 `requisito_general` + 281 `titulacion_concreta`) |
| Familias profesionales | 27 |
| Normas documentadas | 200 |
| Banco de evaluación | 40 preguntas (20 / 8 / 8 / 4) |
| Aciertos en desarrollo | 10/24 (41,7 %) |
| Aciertos en test | 4/16 (25,0 %) — no llega al 80 % |
| Alucinaciones en test | 2/16 (12,5 %) — no baja del 10 % |
| Integridad de la base de datos | correcta · 0 claves foráneas rotas · 0 duplicados |
| **Tiempo de partida humano** (medido con cronómetro el 30/11/2026, 7 consultas) | **1,70 min** por consulta → objetivo **1,19 min** (−30 %) · estimación previa, solo como referencia: 3,37 → 2,36 min (`ficha_proyecto.md` §5.1 A) |
| *Dato aparte:* tiempo de trabajo del equipo buscando y comprobando los datos | 3 horas (coste del trabajo ya hecho, no el tiempo de una consulta) |
| *Dato aparte:* tiempo de ejecución del sistema (8 consultas, ficheros ya descargados) | media 0,0047 s (tiempo de máquina) |

### 1.3 · Tareas que están a mi nombre en el backlog

| Tarea | Qué entregué |
|---|---|
| T14-01 a T14-05 (H1) · Inventario oficial | Auditoría de las soluciones anteriores; localización del catálogo oficial; `descargar_datos.py`; extracción de 185 D + 38 E; base SQLite de 10 tablas |
| T14-06, T14-07 y T14-07b (H2) · Fuentes y licencias | `plan_datos_licencias.md`: URL, fecha, procedimiento y licencia con el texto literal de cada fuente |
| T14-11 y T14-12 (H4) · EDA | `01_eda.ipynb`: 5 gráficos e informe de calidad |
| T14-13 a T14-15 (H5) · Calidad del dato | Validación, informe de calidad e inventario de campos |
| T14-21 y T14-22 (H8) · Banco de preguntas | `banco_preguntas.csv` con 40 preguntas y la partición 24/16 |
| T14-37 y T14-38 · Dictamen | Banco de 40 preguntas con métrica de alucinaciones y umbral del 10 % |
| Gestión Scrum | `backlog_y_sprints.md`: historias, tareas con evidencia, tres listas de alcance y retrospectiva |

### 1.4 · Qué aprendí

- A **comprobar la licencia en la propia web y copiar el texto literal**. Ahí descubrí que «CC BY 4.0» no
  era la licencia de estos datos: la única mención a Creative Commons en el BOE es la CC BY-NC-ND 4.0 de su
  Biblioteca Jurídica Digital, que no usamos.
- A **no dar una cifra sin su denominador**. El dictamen nos hizo ver que mezclábamos campos de 223 títulos
  con 1 586 módulos; desde entonces cada cifra del proyecto lleva el suyo.
- Que un **banco de preguntas mal redactado mide mal**. P16 decía «0 requisitos concretos» y P28 no daba el
  número de registros; las dos respuestas no coincidían con la base y lo detectó la revisión del docente,
  no nosotros.
- Que **subir archivos desde la web no es lo mismo que usar git**: mover ficheros carpeta a carpeta dejó la
  entrega una carpeta más abajo de lo debido.
- Que una autoevaluación **no se escribe en plural**: si el documento no dice qué hice yo, no sirve como
  evidencia individual.

### 1.5 · Qué mejoraría

- **Cronometrar el tiempo de partida, y hacerlo antes.** Lo resolví primero con una estimación de modelo
  explícito (3,37 min → 2,36 min) y solo después con la prueba de 7 consultas cronometradas a mano
  (1,70 → 1,19 min, `ficha_proyecto.md` §5.1 A). La medición tenía que haber sido el primer paso, no el
  último.
- **Revisar las respuestas del banco contra la base** antes de entregar, y no después. Las 31 respuestas
  contrastables se comprobaron con SQL: 29 coincidían y 2 no (P16 y P28, ya corregidas).
- **Reducir el backlog a una tabla de una pantalla** al principio, porque con 40 KB cuesta encontrar el estado.
- **Mover carpetas con `git mv` desde un clon**, en un solo commit, y no archivo a archivo desde la web.

### 1.6 · Valoración con la rúbrica

| Criterio | Nivel (1–4) | Prueba |
|---|---|---|
| Corrección técnica | **3** | Los dos cuadernos se ejecutan enteros sin errores en un clon limpio; la métrica y los dos umbrales se fijaron antes de medir; la base pasa el control de integridad. No llega a 4 porque no alcanzamos ninguno de los dos umbrales |
| Reproducibilidad | **3** | `requirements.txt` con versiones fijas probadas en el entorno real (Python 3.12.4), semilla 42, script de descarga reanudable y commits de las dos cuentas en el repositorio público. No llega a 4 porque el tiempo de partida humano son 7 consultas de una sola sesión |
| Análisis y comunicación al cliente | **3** | La ficha explica el problema, la decisión, el alcance en tres listas y los umbrales; los resultados malos se dicen tal cual. No llega a 4 porque el ahorro de tiempo se midió con 7 consultas de una sola sesión |
| IA responsable | **3** | 7 riesgos con medida y responsable, clasificación del AI Act y el riesgo principal, que son las respuestas inventadas, medido con su umbral. No llega a 4 porque las medidas todavía no se han probado sobre el modelo final |

---

## 2. Coevaluación

**Trabajo revisado:** Juanjo (mi compañero) · **Revisado por:** Nauzet · **Cuándo:** review del S14, 30/11/2026

Reviso las piezas que están a su nombre en `backlog_y_sprints.md` §3.3, §3.6 y §3.7, que son las que
**yo no escribí**.

| Entregable | ¿Está y se entiende? | Comentario |
|---|---|---|
| Trazabilidad de la base (T14-08 a T14-10) | Sí | 223/223 títulos con `url_ficha_oficial`; 187 de 200 normas con título legible y ninguna URL mostrada como título |
| `informes/inventario_campos.md` (T14-16 y T14-17) | Sí | 65 campos en tres grupos A/B/C, con la regla de qué se muestra y qué no |
| `02_baseline.ipynb` (T14-18 a T14-20) | Sí | Métrica, umbrales y partición congelados en §1 antes de medir; el umbral de abstención (0,6) se elige solo con desarrollo y el test se evalúa una vez |
| `riesgos_eticos.md` (IA responsable) | Sí | 7 riesgos con probabilidad, impacto, medida y responsable, más la clasificación del AI Act |

**Lo que está muy bien:** el baseline. La métrica, los dos umbrales y la partición están escritos **antes**
de ver resultados, y el análisis de los 26 errores por causa (10 por abstenerse de más, 10 por preguntas de
recuento, 4 por recuperar otro título y 2 por no abstenerse) es lo que de verdad permite saber qué arreglar
en el S15.

**Lo que cambiaría, y por qué:** la tarea **T14-39** figuraba como hecha («la ausencia de copia de seguridad
pasa a aviso»), pero en un clon limpio `08_control_calidad.py` sigue devolviendo `[FALLO] no existe la copia
de seguridad` y código de salida 1: la línea 156 del script sigue llamando a `fallo()`. Hay que convertirlo en
aviso de verdad y probarlo en un clon limpio, no solo leer el código. Además, los cuadernos llevaban rutas
fijas a `sprint-14/sprint-14/`, así que mover una carpeta obligaba a tocar dos sitios.

> Se valora el trabajo, no a la persona.
