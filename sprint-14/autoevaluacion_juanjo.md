# Autoevaluación y coevaluación · Juanjo

**Proyecto:** Asistente de FP · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo
**Sprint 14** · curso IFCD107 · **Roles en S14:** Responsable técnico · Responsable de IA responsable
**Mi cuenta de GitHub:** `JamesBond007USA` (es la única otra cuenta con commits en `sprint-14/`; el equipo la
asigna a Juanjo por descarte, porque somos dos personas, y conviene dejarlo escrito)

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
| ¿Los datos tienen fuente y licencia comprobadas? | Sí. **3 fuentes oficiales** (Catálogo del MEFPD, TodoFP y BOE) y **5 conjuntos de datos** (D1–D5), con las licencias leídas en la propia web |
| ¿Hay EDA e informe de calidad? | Sí. `01_eda.ipynb`, con 5 gráficos y el informe de calidad al final |
| ¿El baseline tiene métrica fijada antes de medir? | Sí. En `02_baseline.ipynb` §1 se fijan la métrica, el umbral de aciertos, el umbral de alucinaciones y la partición, antes de ver resultados |
| ¿Se miden las alucinaciones? | Sí. 12,5 % en test, por encima del 10 % que nos habíamos puesto |
| ¿El banco de preguntas está completo? | Sí. 40 preguntas: 20 directas, 8 de varias fuentes, 8 sin respuesta y 4 engañosas |
| ¿Hay backlog y registro de riesgos? | Sí. 15 historias y 42 tareas con su evidencia; 7 riesgos con probabilidad, impacto y medida |
| ¿El repositorio está publicado? | **Sí.** `https://github.com/nauzetramos007-alt/Azul`, público y con commits de las dos cuentas |
| ¿Está resuelto el tiempo de partida? | **Sí, medido con cronómetro** el 30/11/2026 con 7 consultas (`ficha_proyecto.md` §5.1 A): media **1,70 min** → objetivo **1,19 min** (−30 %). La estimación previa (3,37 → 2,36 min) queda solo como referencia |
| ¿El control de calidad pasa entero en un clon limpio? | **No.** Las comprobaciones 1 a 8 sí; la 9 falla por la copia de seguridad ausente (deuda anotada para el S15) |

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
| Alucinaciones sin abstención / con abstención (40 preguntas) | 12/40 (30,0 %) frente a 2/40 (5,0 %) — dato de apoyo, mezcla desarrollo y test |
| Integridad de la base de datos | correcta · 0 claves foráneas rotas · 0 duplicados |
| **Tiempo de partida humano** (medido con cronómetro el 30/11/2026, 7 consultas) | **1,70 min** por consulta → objetivo **1,19 min** (−30 %) · estimación previa, solo como referencia: 3,37 → 2,36 min (`ficha_proyecto.md` §5.1 A) |
| *Dato aparte:* tiempo de trabajo del equipo buscando y comprobando los datos | 3 horas (coste del trabajo ya hecho, no el tiempo de una consulta) |
| *Dato aparte:* tiempo de ejecución del sistema (8 consultas, ficheros ya descargados) | media 0,0047 s (tiempo de máquina) |

### 1.3 · Tareas que están a mi nombre en el backlog

| Tarea | Qué entregué |
|---|---|
| T14-08 a T14-10 (H3) · Trazabilidad | 223 de 223 títulos con `url_ficha_oficial`; 187 de 200 normas con título legible; regla de no mostrar una URL como título |
| T14-16 y T14-17 (H6) · Campos del asistente | 65 campos clasificados en tres grupos A/B/C, con la regla de presentación |
| T14-18 (H7) · Métrica y partición | Métrica, umbral del 80 %, umbral del 10 % y partición estratificada 24/16 con semilla 42, todo fijado antes de medir |
| T14-19 (H7) · Recuperador con abstención | Recuperador léxico con umbral de abstención elegido **solo** con el desarrollo (0,6) |
| T14-20 (H7) · Evaluación del baseline | 10/24 en desarrollo, 4/16 en test y 2/16 de alucinaciones, con el análisis de los 26 errores por causa |
| T14-39 · Control de calidad | **No cerrada.** Las comprobaciones 1 a 8 se superan, pero la 9 sigue devolviendo fallo en un clon limpio (ver §1.5) |
| T14-40 · Cuadernos fuera de Colab | Los dos cuadernos abren la base desde rutas del repositorio y se ejecutan enteros en local |
| IA responsable | `riesgos_eticos.md`: checklist ético, clasificación RGPD / AI Act y 7 riesgos con probabilidad, impacto, medida y responsable |

### 1.4 · Qué aprendí

- A **fijar la métrica, los umbrales y la partición antes de mirar resultados**. Si se eligen después, la
  cifra siempre sale favorecida y deja de servir para comparar modelos.
- Que un **recuperador léxico no sabe contar ni listar**: las 10 preguntas de recuento fallan siempre. Eso no
  es un fallo del banco, es el techo de esa configuración y marca qué tiene que resolver el S15.
- Que **abstenerse es parte del modelo**: sin abstención, el baseline contesta las 12 preguntas cuya
  respuesta es «No consta» y la métrica de alucinaciones se dispara al 30 %; con abstención baja al 5 %.
- Que **leer el código no es ejecutarlo**. Di la comprobación 9 del control por arreglada leyendo el script,
  y en un clon limpio el script sigue terminando en fallo.
- Que los cuadernos tienen que abrir la base **desde el repositorio** y no solo desde Colab, o el README no
  es reproducible para otra persona.

### 1.5 · Qué mejoraría

- **Terminar T14-39 de verdad:** cambiar la comprobación 9 para que la ausencia de la copia de seguridad sea
  un aviso y no un fallo, y probarlo **en un clon limpio**, no leyendo el código.
- **Ampliar o repartir mejor el banco:** en test hay 16 preguntas, así que un solo acierto mueve la métrica
  más de 6 puntos; con 8–12 preguntas de desarrollo nuevas el test quedaría más limpio para el S15.
- **Quitar las rutas fijas de los cuadernos**, para que mover una carpeta no obligue a editar el cuaderno.
- **Cronometrar el tiempo de partida antes de estimarlo.** El apartado se resolvió primero con una
  estimación (3,37 min → 2,36 min) y solo después con la prueba de 7 consultas cronometradas a mano
  (1,70 → 1,19 min, `ficha_proyecto.md` §5.1 A): la medición va primero.
- **Probar siempre desde una carpeta limpia** antes de decir que algo funciona.

### 1.6 · Valoración con la rúbrica

| Criterio | Nivel (1–4) | Prueba |
|---|---|---|
| Corrección técnica | **3** | Los dos cuadernos se ejecutan enteros sin errores en un clon limpio; la métrica y los dos umbrales se fijaron antes de medir; la base pasa el control de integridad. No llega a 4 porque no alcanzamos ninguno de los dos umbrales |
| Reproducibilidad | **3** | `requirements.txt` con versiones fijas probadas en el entorno real (Python 3.12.4), semilla 42, script de descarga reanudable y commits de las dos cuentas en el repositorio público. No llega a 4 porque el tiempo de partida humano son 7 consultas de una sola sesión |
| Análisis y comunicación al cliente | **3** | La ficha explica el problema, la decisión, el alcance en tres listas y los umbrales; los resultados malos se dicen tal cual. No llega a 4 porque el ahorro de tiempo se midió con 7 consultas de una sola sesión |
| IA responsable | **3** | 7 riesgos con medida y responsable, clasificación del AI Act y el riesgo principal, que son las respuestas inventadas, medido con su umbral. No llega a 4 porque las medidas todavía no se han probado sobre el modelo final |

---

## 2. Coevaluación

**Trabajo revisado:** Nauzet (mi compañero) · **Revisado por:** Juanjo · **Cuándo:** review del S14, 30/11/2026

Reviso las piezas que están a su nombre en `backlog_y_sprints.md` §3.1, §3.2, §3.4, §3.5 y §3.8, que son las
que **yo no escribí**.

| Entregable | ¿Está y se entiende? | Comentario |
|---|---|---|
| `plan_datos_licencias.md` (H2) | Sí | Tres fuentes con URL, fecha, procedimiento y el texto literal de cada aviso legal; deja claro que «CC BY 4.0» no es la licencia de estos datos |
| `01_eda.ipynb` (H4 y H5) | Sí | 5 gráficos y un informe de calidad con denominadores explícitos; el hallazgo de que las horas por módulo solo constan en 33 de 1 586 (2,1 %) cambia el alcance y está aplicado en la ficha |
| `banco_preguntas.csv` (H8) | Casi | 40 preguntas con el reparto 20/8/8/4 y columnas que permiten evaluar por máquina. Pero dos respuestas esperadas no coincidían con la base |
| `backlog_y_sprints.md` (Scrum Master) | Sí | 15 historias, 42 tareas con su evidencia, tres listas de alcance y retrospectiva; cuesta encontrar el estado por su extensión |

**Lo que está muy bien:** la parte de licencias. Comprobar el texto literal en la propia web y concluir que la
CC BY-NC-ND 4.0 del BOE solo afecta a su Biblioteca Jurídica Digital —y que por tanto no se cita— es lo que
permite usar los datos sin riesgo y es de lo más sólido del sprint. Y el hallazgo del 2,1 % de horas es un
EDA que sirve para decidir, no para decorar.

**Lo que cambiaría, y por qué:** de las 31 respuestas contrastables del banco, 29 coincidían con la base y 2
no: P16 decía «0 requisitos concretos» cuando hay 281, y P28 no daba el número de registros cuando son 14.
Las dos están corregidas, pero la comprobación tenía que haber sido automática **antes** de entregar, no
después de que la detectara el docente. Y el tiempo de la ficha §5.1 medía la ejecución del sistema (0,0047 s)
en lugar del tiempo de una persona buscando, que es lo que pide el objetivo del 30 %.

> Se valora el trabajo, no a la persona.
