# Autoevaluación y coevaluación · Juanjo

**Proyecto:** Asistente de FP · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo
**Sprint 14** · curso IFCD107 · **Roles en S14:** Responsable técnico · Responsable de IA responsable

> Los datos, tareas y resultados de este documento están sacados del repositorio y comprobados. La
> reflexión final es del equipo y se escribe en primera persona del plural, porque el trabajo del
> Sprint 14 se ha hecho de forma conjunta.

---

## 1. Autoevaluación

### 1.1 · Estado del proyecto

| Pregunta | Respuesta |
|---|---|
| ¿La ficha está entregada y corregida? | Sí. `sprint-14/ficha_proyecto.md`, versión 2, con las correcciones del informe del profesor ya aplicadas |
| ¿Los datos tienen fuente y licencia comprobadas? | Sí. Cuatro fuentes oficiales, con las licencias leídas en la propia web y copiadas en `plan_datos_licencias.md` |
| ¿Hay EDA e informe de calidad? | Sí. `01_eda.ipynb`, con 5 gráficos y el informe de calidad al final |
| ¿El baseline tiene métrica fijada antes de medir? | Sí. En `02_baseline.ipynb` §1 se fijan la métrica, el umbral de aciertos, el umbral de alucinaciones y la partición, antes de ver resultados |
| ¿Se miden las alucinaciones? | Sí. Es lo que faltaba y ya está resuelto: 12,5 % en test, por encima del 10 % que nos habíamos puesto |
| ¿El banco de preguntas está completo? | Sí. 40 preguntas: 20 directas, 8 de varias fuentes, 8 sin respuesta y 4 engañosas |
| ¿Hay backlog y registro de riesgos? | Sí. 15 historias y 42 tareas con su evidencia; 7 riesgos con probabilidad, impacto y medida |
| ¿El repositorio está publicado? | No. Los archivos están preparados, pero los commits tiene que hacerlos cada uno con su cuenta |

### 1.2 · Resultados del Sprint 14

| Concepto | Valor |
|---|---|
| Enseñanzas catalogadas | 223 (185 de Grado D + 38 de Grado E) |
| Cobertura frente al catálogo oficial | 100 % (223 de 223) |
| Módulos / relaciones título–módulo | 1 586 / 3 053 |
| Requisitos de acceso | 2 501 |
| Familias profesionales | 27 |
| Normas documentadas | 200 |
| Banco de evaluación | 40 preguntas (20 / 8 / 8 / 4) |
| Aciertos en desarrollo | 10/24 (41,7 %) |
| Aciertos en test | 4/16 (25,0 %) — no llega al 80 % |
| Alucinaciones en test | 2/16 (12,5 %) — no baja del 10 % |
| Alucinaciones sin abstención / con abstención | 12/40 (30,0 %) frente a 2/40 (5,0 %) |
| Tiempo de trabajo del equipo (buscar y comprobar los datos) | **3 horas** |
| Tiempo de ejecución del sistema (8 consultas) | media **0,0047 s** · objetivo (media × 0,70) = **0,0033 s** |
| Integridad de la base de datos | correcta · 0 claves foráneas rotas · 0 duplicados |

### 1.3 · Tareas registradas a mi nombre

| Tarea | Qué se entregó |
|---|---|
| T14-08 Enlace a la ficha oficial | 223 de 223 títulos con su enlace de verificación |
| T14-09 y T14-10 Normativa enlazada y regla de presentación | 187 de 200 normas con título legible; ninguna dirección web como título |
| T14-16 y T14-17 Inventario y aprobación de campos | 65 campos clasificados en tres grupos |
| T14-18 Fijar métrica, umbrales y partición | Métrica, umbral del 80 %, umbral del 10 % y partición 24/16 |
| T14-19 Recuperador con abstención | Recuperador léxico con umbral elegido solo con desarrollo |
| T14-20 Evaluación del baseline | 10/24 en desarrollo, 4/16 en test y 12,5 % de alucinaciones |
| T14-39 Corrección del control de calidad | El script de control termina con todas las comprobaciones superadas |
| T14-40 Corrección de los cuadernos | Los dos cuadernos se abren fuera de Google Colab y se ejecutan enteros |
| Responsabilidad de IA responsable | `riesgos_eticos.md`: lista ética, clasificación del AI Act y 7 riesgos |

### 1.4 · Lo que hemos aprendido

- Hemos aprendido a buscar información en fuentes oficiales y a comprobar siempre de dónde sale cada dato.
- Hemos conseguido reunir en una sola base de datos SQLite la información de FP que antes estaba repartida entre tres sitios distintos.
- Tuvimos problemas con GitHub y con Google Colab, y buscamos alternativas para poder guardar y abrir la base de datos.
- Hemos mejorado el README, las instrucciones de instalación y la organización de los archivos.
- Hemos preparado un banco de 40 preguntas para evaluar al asistente y detectar respuestas inventadas.
- Hemos comprobado que solo vale la información que se puede verificar en la fuente oficial.
- Nos queda mejorar la evaluación y medir bien los tiempos de respuesta.

### 1.5 · Lo que tenemos que mejorar

- **La evaluación.** El baseline acierta 4 de 16 preguntas y tiene un 12,5 % de alucinaciones. Las dos cifras están por debajo de lo que nos habíamos propuesto.
- **Los tiempos de respuesta.** Ya sabemos lo que cuesta el trabajo manual (**3 horas de equipo** buscando
  y comprobando los datos) y lo que tarda el sistema (**0,0047 s** de media). Tenemos que volver a medirlo
  con el modelo de S15 para comprobar de verdad la mejora del 30 %.
- **El repositorio.** Los archivos están listos, pero faltan los commits de cada uno con su cuenta.

### 1.6 · Valoración con la rúbrica

| Criterio | Nivel (1–4) | Prueba |
|---|---|---|
| Corrección técnica | **3** | Los dos cuadernos se ejecutan enteros sin errores; la métrica y los dos umbrales se fijaron antes de medir; la base de datos pasa el control de integridad. No llega a 4 porque no alcanzamos ninguno de los dos umbrales |
| Reproducibilidad | **3** | `requirements.txt` con versiones fijas, semilla 42, script de descarga reanudable y cuadernos que se abren en local. No llega a 4 porque falta el historial de commits |
| Análisis y comunicación al cliente | **3** | La ficha explica el problema, la decisión, el alcance en tres listas y los umbrales; los resultados malos se dicen tal cual. No llega a 4 porque el ahorro de tiempo no está medido a mano |
| IA responsable | **3** | 7 riesgos con medida y responsable, clasificación del AI Act y el riesgo principal, que son las respuestas inventadas, medido con su umbral. No llega a 4 porque las medidas todavía no se han probado sobre el modelo final |

---

## 2. Coevaluación

**Trabajo revisado:** el equipo AZUL · **Revisado por:** Juanjo

| Entregable | ¿Está y se entiende? | Comentario |
|---|---|---|
| `ficha_proyecto.md` | Sí | Pregunta reformulada, decisión, tres métricas, dos umbrales y alcance en tres listas |
| `plan_datos_licencias.md` | Sí | Cuatro fuentes con URL, fecha, procedimiento y licencia comprobada en la web |
| `01_eda.ipynb` | Sí | 13 celdas y 5 gráficos, con el informe de calidad al final |
| `02_baseline.ipynb` | Sí | Carga el banco desde el fichero, fija los umbrales, prueba varios umbrales solo en desarrollo y evalúa el test una vez |
| `banco_preguntas.csv` | Sí | 40 preguntas con respuesta esperada, fuente y tipo |
| `backlog_y_sprints.md` | Sí | 15 historias, 42 tareas con evidencia y la retrospectiva |
| `riesgos_eticos.md` | Sí | 7 riesgos con probabilidad, impacto y medida |
| `README.md` y `requirements.txt` | Sí | Se puede seguir de principio a fin |

**Lo que está muy bien:** el control automático de calidad, porque impide publicar una norma con una
dirección web en lugar de un título y comprueba que ningún título se quede sin módulos.

**Lo que cambiaría:** el banco tiene 40 preguntas pero en test solo hay 16, así que un solo acierto mueve
la nota más de 6 puntos. Antes de comparar modelos habría que ampliarlo para que las diferencias no sean
solo casualidad.

> Se valora el trabajo, no a la persona.
