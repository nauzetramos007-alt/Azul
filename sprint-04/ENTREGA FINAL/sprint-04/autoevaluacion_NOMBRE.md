# Autoevaluación y coevaluación · «Herramientas internas»

> **Archivo modelo.** Cada persona copia este fichero, **lo renombra con su nombre**
> (`autoevaluacion_marta.md`: minúsculas, sin espacios ni tildes) y lo sube a `sprint-04/` con su
> cuenta de GitHub. Los campos `<...>` son lo único que hay que escribir; lo que ya está relleno se
> puede corregir si tu experiencia fue distinta. La **coevaluación** va dentro de este mismo fichero.

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** `<Nauzet y Juanjo>`

**Repaso rápido** (son las comprobaciones de «Antes de cerrar el sprint» del README del sprint):

| Pregunta | Mi respuesta |
|---|---|
| ¿`python test_kpis.py` termina con todas las pruebas superadas? | **Sí** · 12 de 12 |
| ¿`python kpis.py reservas_turisdata.csv salida.json` genera el JSON con los tres KPIs y la sección `calidad`? | **Sí** · `OK: 6000 reservas analizadas, 0 descartadas` y ocupación 42.0 / ingreso 576.04 / tasas por canal |
| ¿El programa informa con claridad si falta el fichero o una columna? | **Sí** · `ERROR: No se encuentra el fichero: no_existe.csv` y `ERROR: Faltan columnas obligatorias: ['precio_noche']`, ambos con código de salida 1 |
| ¿Todas las funciones tienen docstring y siguen PEP 8? | **Sí** · docstring en las 8 funciones y nombres en minúsculas con guion bajo |
| ¿El README explica cómo ejecutar, cómo probar y qué significa cada KPI? | **Sí** · incluye los comandos, la tabla de KPIs y por qué la ocupación es un proxy |
| ¿Hay al menos 3 commits con mensajes claros y sin claves ni datos personales? | `<pendiente: se sube en tres o más subidas, cada una por una persona distinta>` |
| ¿Otra persona ha revisado el código con la rúbrica? | `<pendiente: lo rellena quien revisa y no escribió esa parte>` |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | 12 de 12 pruebas dadas, las 10 propias en verde, la ocupación y `calidad` bien con el CSV real, y la versión pandas coincide con la estándar. | Nada obligatorio; como extra, añadiría `--por-mes` y `@dataclass` para `Reserva`. |
| Reproducibilidad | **3** | Siguiendo el README se obtiene el mismo JSON y las pruebas en verde desde una carpeta limpia, con versión de Python y estructura de carpetas indicadas. | Subir los ficheros en **3 commits de personas distintas** (hoy es lo que falta para el 4). |
| Análisis y comunicación al cliente | **4** | El README define cada KPI sin jerga, explica el proxy, calcula con las cifras reales y dice cómo cambia la ocupación con la capacidad (20 → 84,0 %). | Nada; ya explica la conclusión para el cliente. |
| IA responsable | **3** | Está declarado qué pidió, qué se revisó ejecutando y qué se cambió (`_texto`, `except OSError`, avisos a 20), y que los datos son sintéticos. | Contar un fallo de lógica concreto de la IA **detectado por las pruebas** (todavía no ha ocurrido en esta entrega). |

- **Lo que más me costó fue** `<pendiente: por ejemplo, explicar por qué la ocupación es solo un proxy>`, porque `<...>`
- **He usado IA para** `<pendiente: indicar si has usado un asistente, para qué y qué comprobaste a mano>`, y lo que he comprobado a mano es `<...>`

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** `<pendiente: lo indica el docente>`
**Revisado por (yo):** `<pendiente: tu nombre>`

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `kpis.py` con las 8 funciones y docstrings | `<✔ / ✘ / —>` | `<Código a completar y probar>` |
| `test_kpis.py` sin modificar (12 de 12) | `<✔ / ✘ / —>` | `<Es quien comprueba el codigo>` |
| `salida.json` con los 3 KPIs y `calidad` | `<✔ / ✘ / —>` | `<Es un listado de los registros afectados>` |
| `README.md` con cómo ejecutar, KPIs y errores | `<✔ / ✘ / —>` | `<Es la guía de uso del proyecto>` |
| Autoevaluación de cada persona | `<✔ / ✘ / —>` | `<Reflexion del trabajo hecho>` |

**Puntuación (1–4) de quien revisa:**
Nauzet y Juanjo

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | `<1–4>` | `<4>` | `<Es fundamental que sea correcta>` |
| Reproducibilidad | `<1–4>` | `<3>` |`<Todas las pruebas han salido con exito>` |
| Análisis y comunicación al cliente | `<1–4>` | `<4>` | `<Cuanto mas seguro estés la confianza del cliente aumenta>` |
| IA responsable | `<1–4>` | `<4>` | `<Siempre>` |

- **Lo que está muy bien:** `<A pesar de las dificultades vamos avanzando bien>`
- **Lo que yo cambiaría, y por qué:** `<Mas necesidad de tiempo>`

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».
