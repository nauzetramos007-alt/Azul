# Informe de cierre · Sprint 14 · Azul

- **Curso:** IFCD107 Especialista en IA · **Proyecto:** Asistente FP (brief 3) · **Equipo:** Nauzet y Juanjo
- **Revisión:** lunes 30/11/2026 sobre vuestro repositorio a las 13:16 (último commit: «Delete sprint-14/sprint-14/datos/tools directory»)
- **Cierre del S14:** hoy, 14:00

## Lo primero
- Vuestro trabajo está muy bien encaminado. Cinco de las seis correcciones del dictamen del 26/11 están hechas, la base de datos cubre todo el catálogo oficial y los cuadernos dan las cifras que contáis.
- Desde el recorrido de esta mañana habéis hecho sobre todo **limpieza del repositorio**. Se nota y se agradece: ya no hay carpetas de 142 MB ni ficheros viejos.
- Lo que queda es corto. Son **6 puntos** que se pueden cerrar antes de las 14:00. Cuando acabéis, avisadme.

## Lo que habéis corregido desde esta mañana
- **Repositorio más ligero:** habéis quitado `datos/original/` (unos 142 MB), los dos `.rar` antiguos y `datos/tools/`.
- **`aux_entrega_sprint14.md` retirado:** ya no contradice el baseline (10/24 en desarrollo y 4/16 en test).
- **Una sola cifra de tiempo:** 0,0047 s de ejecución del sistema.
- **`requirements.txt` creado** (pandas, numpy, scikit-learn, matplotlib y PyMuPDF).
- **`plan_datos_licencias.md` y el README de `sprint-14/` revisados** y marcados con la fecha.

## Para cerrar el S14 antes de las 14:00

### 1. Medir el tiempo de partida (corrección 5 del dictamen)
- **Qué veo:** la ficha §5.1 sigue con dos cifras: 3 horas de trabajo del equipo y 0,0047 s de lo que tarda el programa. Ninguna es el tiempo de una persona buscando una respuesta, que es lo que el objetivo de «reducir un 30 %» necesita.
- **Qué hacer (unos 30 min):**
  1. Elegid 5–8 consultas como las que haría una persona (por ejemplo, las de P03, P08, P13, P17 y P24, con otras palabras).
  2. Cronometradlas a mano: catálogo en PDF, ficha de TodoFP y real decreto del BOE.
  3. Calculad la media y el objetivo (el 70 % de la media).
  4. Escribid en §5.1: «de [media] a [objetivo] minutos». Dejad las 3 horas y los 0,0047 s como datos aparte, con su nombre.

### 2. Corregir P16 en `banco_preguntas.csv`
- **Qué veo:** la respuesta dice «2501 registros… de los cuales 0 son requisitos concretos».
- **Qué hay en la base:** 2.501 registros, 281 de tipo `titulacion_concreta` y 2.220 `requisito_general`.
- **Qué hacer:** corregid la respuesta con esas cifras. Si preferís sustituir la pregunta por una que haría una persona («¿Qué necesito para entrar en Integración social?»), hacedlo ahora, antes de medir nada con ella, y anotad la fecha.

### 3. Completar P28
- **Qué veo:** la pregunta pide la norma y cuántos registros de requisitos tiene «Integración social», pero la respuesta solo cita el real decreto.
- **Qué hacer:** añadid el número de registros: **14**.

### 4. README y `requirements.txt` en la raíz del repositorio
- **Qué veo:** los de la raíz siguen siendo la plantilla («Nombre de la consultora», tabla de equipo vacía). Los buenos están en `sprint-14/`.
- **Qué hacer:**
  1. Subid el README de `sprint-14/` a la raíz, con las rutas correctas.
  2. Rellenad la tabla de equipo con nombre, usuario de GitHub y rol. Hoy hay dos cuentas con commits (`nauzetramos007-alt` y `JamesBond007USA`) y tiene que quedar escrito quién es quién.
  3. Subid también el `requirements.txt` a la raíz y fijad las versiones (`pip freeze`). El README dice «versiones fijas» y ahora no lo son.

### 5. Poner al día los textos antiguos
- **`backlog_y_sprints.md` (§4 y §9):** sigue diciendo «publicar el repositorio» y «aplanar» la carpeta, y habla de «Bloqueado externo: visto bueno del docente», que ya se dio el 26/11.
- **Las dos autoevaluaciones:** siguen con «¿El repositorio está publicado? No».
- **Qué hacer:** cambiad esas frases por la realidad de hoy.

### 6. Autoevaluaciones de una persona
- **Qué veo:** `autoevaluacion_nauzet.md` y `autoevaluacion_juanjo.md` son casi idénticas y están escritas en «nosotros».
- **Qué hacer:** cada una habla de una persona: qué hizo, qué aprendió, qué mejoraría y cómo valora el trabajo de la otra (la coevaluación va dentro del mismo fichero).

## Atención: lo que ha cambiado con la limpieza
Habéis borrado `datos/original/` y `datos/tools/`, pero varios documentos siguen contando que están en el repositorio:
- La tabla de licencias del README y `plan_datos_licencias.md` dicen «Sí» donde indican `datos/original/...`.
- El README, el plan de datos y `03_extraer_boe.py` mandan ejecutar `descargar_datos.py`, que se ha borrado con `datos/tools/`.
- La sección 9 de `02_baseline.ipynb` necesita `datos/original/` y ya no se puede ejecutar entera.

**Qué hacer:**
1. Escribid en el README y en el plan de datos que `datos/original/` **no está** en el repositorio y de dónde se descarga.
2. Devolved `descargar_datos.py` a `scripts/` (o subidlo con su nombre) y actualizad los textos que lo citan.
3. Si queréis conservar las fuentes, subidlas en **un solo `.zip`** (vuestro backlog dice que subir más de 100 archivos da problemas).

## Para el Sprint 15 (no bloquea el cierre)
- **Carpeta anidada `sprint-14/sprint-14/`:** aplanadla con `git mv` desde un clon, en un solo commit. Cambiad después la ruta fija del cuaderno `01_eda` (`.../blob/main/sprint-14/sprint-14/datos/db/...`).
- **Base de datos duplicada:** `asistente_fp.sqlite` está igual en `datos/db/` y `descargas/`. Dejad una.
- **El test:** el plan de datos §9 dice que el test «no se toca hasta tener un candidato», pero el baseline ya lo midió. Escribid: «el test se consultó en el S14 para medir el baseline; en el S15 se elige con el desarrollo y se vuelve a medir una sola vez». Dad como cifra principal los 2/16 de test.
- **Preguntas:** «Integración social» está en 7 de las 40 y cuatro títulos aparecen en desarrollo y en test. Variad los títulos y cambiad algunos recuentos por preguntas de persona.
- **`08_control_calidad.py`:** en un clon limpio falla por la copia de seguridad que excluye el `.gitignore`. Hacedlo un aviso.
- **Backlog:** poned al principio una tabla de una pantalla con las 15 historias y su estado, y anotad la review y la retro del S14 con fecha, quién estuvo y qué se decidió.

## Cómo seguir
- Cerrad los 6 puntos y el apartado de la limpieza antes de las 14:00 si podéis. Lo que no entre, anotadlo en el backlog del S15 con fecha.
- Subid con mensajes de commit claros (`docs: corregir P16`) y, si movéis carpetas, en un solo commit.
- Cuando terminéis, avisadme y lo reviso.
