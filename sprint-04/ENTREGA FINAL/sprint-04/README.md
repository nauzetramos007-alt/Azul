# Herramientas internas · TurisData Canarias

**Equipo / autoría:** `<pendiente de confirmar: nombres de las personas del equipo>`

**Fecha:** 04/11/2025

**Reto:** Sprint 4 · «Herramientas internas» · `kpis.py`

## Qué hace

`kpis.py` lee el fichero de reservas `reservas_turisdata.csv` (6.000 filas), convierte cada
fila de texto a números y fechas, calcula **tres KPI** (ocupación aproximada, ingreso medio
por reserva confirmada y tasa de cancelación por canal) y guarda el resultado en
`salida.json`. Si el fichero no existe, si falta una columna o si una fila trae datos
imposibles, **no se rompe**: avisa con un mensaje claro y sigue con el resto de filas.

En una frase para el cliente: *«lo que antes se hacía a mano en la hoja de cálculo, ahora sale
de un comando en dos segundos, siempre igual y con un aviso si el fichero viene mal»*.

## Requisitos

- **Python 3.11 o superior** (comprobado con 3.12.4). Solo **biblioteca estándar**:
  `csv`, `json`, `argparse` y `datetime`. No hay que instalar nada.
- El fichero **`reservas_turisdata.csv`** en la misma carpeta que `kpis.py` (o en `data/` del
  repositorio del equipo).
- (Opcional, solo para `kpis_pandas.py`) `pip install pandas`.

## Cómo se ejecuta

Sitúate en la carpeta `sprint-04/`. El CSV ya está dentro, junto a `kpis.py`:

```
python kpis.py reservas_turisdata.csv salida.json --capacidad 40
```

Salida esperada:

```
OK: 6000 reservas analizadas, 0 descartadas -> salida.json
```

Y el `salida.json` que se genera (código de salida 0) es:

```json
{
  "reservas_analizadas": 6000,
  "ocupacion_proxy_pct": 42.0,
  "ingreso_medio_por_reserva": 576.04,
  "tasa_cancelacion_por_canal_pct": {
    "empresa": 43.3,
    "directo": 31.5,
    "web_intermediaria": 53.9,
    "agencia": 44.0
  },
  "calidad": {
    "filas_validas": 6000,
    "filas_descartadas": 0,
    "avisos": []
  }
}
```

> `--capacidad 40` se puede cambiar; si se omite, el programa usa 40 habitaciones por defecto.

> **En Windows.** Si algún mensaje con tildes o emojis sale raro o da `UnicodeEncodeError`,
> ejecuta con `python -X utf8 …` o escribe antes `chcp 65001`. `kpis.py` no tiene ese problema
> porque escribe el JSON en UTF-8 explícitamente.

## Cómo se prueban

```
python test_kpis.py
```

Resultado: **12 de 12 pruebas superadas** (dos de ellas son opcionales: la del CSV real y la
comparación con la versión pandas; si no están disponibles, se omiten y cuentan como superadas).

Pruebas por fases, tal como pide el reto:

```
python test_kpis.py 1    # 4 de 4  · solo las funciones que calculan (martes)
python test_kpis.py 2    # 8 de 8  · ficheros, errores y JSON (miércoles)
```

Pruebas propias del equipo (nivel extra, en un fichero aparte para no tocar las dadas):

```
python test_kpis_propios.py
```

Resultado: **10 de 10 pruebas propias superadas**.

Los **resultados esperados de todas las comprobaciones**, una por una y con la salida real, están
en [`../ENTREGABLE_SPRINT_4.md`](../ENTREGABLE_SPRINT_4.md), apartado «Cómo reproducirlo».

## KPIs y decisiones

| KPI | Definición | Decisión o limitación |
|---|---|---|
| **Ocupación (proxy)** `ocupacion_proxy_pct` | noches de reservas **no canceladas** ÷ (días del periodo × capacidad) × 100, con 1 decimal. El periodo va de la primera a la última `fecha_llegada`, contando los dos extremos (`(max − min).days + 1`). | Es un **proxy** (una medida aproximada): el fichero **no trae la capacidad real del hotel**, así que suponemos **40 habitaciones**. Además contamos todas las noches en la fecha de llegada, aunque la estancia se salga del periodo, y no descontamos habitaciones dobles ni mantenimiento. Resultado: **42,0 %**. |
| **Ingreso medio por reserva** `ingreso_medio_por_reserva` | media de `noches × precio_noche` de las reservas **no canceladas**, con 2 decimales (`0.0` si no hay ninguna). | Solo se cuentan las **confirmadas**: una reserva cancelada no genera ingreso. Es un **ingreso bruto** (no descuenta comisiones de agencia ni de intermediarios, que sí son distintos por canal). Resultado: **576,04 €**. |
| **Tasa de cancelación por canal** `tasa_cancelacion_por_canal_pct` | canceladas ÷ reservas de ese canal × 100, con 1 decimal. Devuelve `{}` si no hay reservas. | Mide el **riesgo de cada canal**, no la calidad del servicio: `web_intermediaria` (53,9 %) cancela casi el doble que `directo` (31,5 %). Con 1 decimal, dos canales con muy pocas reservas pueden quedar empatados; para decidir, hay que mirar también cuántas reservas tiene cada canal. |

**Cómo se calcula, con los números reales** (para el cliente): el periodo va del **13/01/2024** al
**04/12/2026**, es decir **1.057 días**; en esos días hay **17.756 noches de reservas no
canceladas**. Entonces 17.756 ÷ (1.057 × 40) × 100 = **42,0 %**.

**Cómo cambia la ocupación si cambia la capacidad:** la fórmula divide entre
la capacidad, así que **es inversamente proporcional**: con 40 habitaciones sale **42,0 %**; con
**20** saldría el **doble (84,0 %)**, y con **80** la **mitad (21,0 %)**. Es decir, el 42 % no
dice «el hotel está medio vacío»: dice «con 40 habitaciones supuestas, las noches confirmadas
llenarían el 42 % de las plazas disponibles en ese periodo». **El número que hay que pedir al
cliente es la capacidad real**; en cuanto la sepamos, basta con cambiar `--capacidad`.

**Conclusión para el cliente:** el 42 % de ocupación es una cifra de trabajo, no una medida
contable; lo que sí es sólido del resultado es el **ingreso medio de 576,04 € por reserva
confirmada** y el **reparto de cancelaciones por canal**, que ya permite decidir dónde empujar
las ventas: `directo` cancela un 31,5 % frente al 53,9 % de `web_intermediaria`.

## Gestión de errores

El programa controla los tres fallos que el cliente puede provocar sin querer y **nunca muestra
un `Traceback`**: escribe un mensaje claro por `sys.stderr` y devuelve el código de salida que
corresponde (`0` = ha ido bien, `1` = ha fallado).

| Caso | Qué se ve | Código de salida |
|---|---|---|
| El fichero no existe | `ERROR: No se encuentra el fichero: no_existe.csv` | **1** |
| Falta una columna obligatoria | `ERROR: Faltan columnas obligatorias: ['precio_noche']` | **1** |
| Capacidad 0 o negativa | `ERROR: La capacidad debe ser mayor que 0` | **1** |
| Filas con datos imposibles (texto donde va un número, `noches` < 1, `precio_noche` ≤ 0, `cancelada` distinto de 0/1, canal vacío, fecha no válida) | El programa **no se rompe**: descarta la fila, la cuenta y la anota. `OK: 5998 reservas analizadas, 2 descartadas -> salida.json`, con `Fila 5 descartada: precio_noche no es un número: 'abc'` y `Fila 10 descartada: noches debe ser >= 1` dentro de `calidad.avisos` | **0** |
| No se puede escribir el JSON (permisos, ruta) | `ERROR: no se pudo escribir <ruta>: <motivo>` | **1** |

Las filas se numeran **como en el fichero**: la cabecera es la fila 1 y los datos empiezan en la 2.
La sección `calidad` del JSON informa de `filas_validas`, `filas_descartadas` y `avisos` (se
guardan como máximo los **20 primeros** avisos para no llenar el JSON; el **total** de descartadas
se cuenta siempre completo).

## Versión con pandas (opcional, nivel extra)

`kpis_pandas.py` calcula **exactamente los mismos KPIs** con pandas, en menos líneas: donde la
versión estándar recorre las filas con un `for` y un `try/except` por fila, pandas convierte la
columna entera (`pd.to_numeric(..., errors="coerce")`), filtra la tabla con una máscara y agrega
con `groupby`.

Diferencias que hemos encontrado:

- **Hay que convertir a tipos de Python** (`float(...)`, `int(...)`) antes de escribir el JSON:
  los números de pandas no los sabe serializar `json.dump`.
- **El JSON no sale de pandas**: `kpis_pandas.py` solo devuelve el diccionario de KPIs. Para
  entregar el `salida.json` se sigue usando `kpis.py`.
- **Lo que se gana y lo que se pierde**: pandas escribe menos código y se lee mejor, pero añade
  una dependencia externa (~30 MB) y esconde el detalle de qué fila se descarta y por qué. Para
  una herramienta que tiene que **explicar** los errores al cliente, la versión estándar es mejor;
  pandas sería la opción si la tabla creciera a millones de filas.
- La prueba `test_version_pandas_coincide_si_existe` comprueba que las dos dan el mismo resultado,
  y nuestra prueba propia lo verifica también **sobre el CSV real de 6.000 filas**.

## Uso de IA y límites

**Declaración:** en esta entrega **sí se ha usado un asistente de IA** (DeepSeek, a través de un
agente de programación) para escribir el código de `kpis.py`, `kpis_pandas.py`, las pruebas
propias y esta documentación, y también para repasar los mensajes de error.

**Qué se pidió.** «Implementa las funciones de la plantilla `kpis.py` respetando los docstrings y
los comentarios "Paso", sin tocar `test_kpis.py`, con solo la biblioteca estándar»; «escribe
pruebas propias para los casos límite que las dadas no cubren»; «redacta el README con la
definición de cada KPI, por qué la ocupación es un proxy y la gestión de errores».

**Qué se revisó y se comprobó ejecutando** (no «a ojo»):

| Comprobación | Resultado |
|---|---|
| `python test_kpis.py` | 12 de 12 pruebas superadas |
| `python test_kpis_propios.py` | 10 de 10 pruebas propias superadas |
| `python kpis.py reservas_turisdata.csv salida.json --capacidad 40` | `OK: 6000 reservas analizadas, 0 descartadas` y el JSON con 42.0 / 576.04 / las cuatro tasas |
| Los tres errores provocados (fichero inexistente, columna cambiada, `abc` y `0` en dos filas) | mensaje claro y código 1, 1 y 0; 2 filas descartadas con su aviso |
| `kpis_pandas.py` frente a `kpis.py` sobre el CSV real | mismos cuatro KPIs |

**Qué se cambió respecto a lo que propuso la IA.** (1) El acceso a los campos se hace con un
ayudante `_texto()` que lanza `ValueError` si la fila viene incompleta: sin él, una fila corta
lanzaría `TypeError`/`AttributeError`, que `except ValueError` **no** recoge, y el programa se
rompería en mitad de la lectura en vez de descartar la fila con un aviso (lo comprueba la prueba
propia `test_fila_incompleta_se_descarta_sin_romperse`). (2) Se añadió un `except OSError` aparte
para los errores al **escribir** el JSON, que no son `ValueError` y habrían dado un `Traceback`.
(3) `calidad.avisos` se recorta a los 20 primeros avisos, como pide la ficha, pero
`filas_descartadas` cuenta **todas**.

**Un fallo concreto detectado por las pruebas (y qué aprendimos).** En la primera ejecución
completa el resumen dio **7 de 12**: cinco pruebas fallaban con
`PermissionError: ...reservas.csv`. No era un fallo de `kpis.py` —la prueba escribe un CSV
temporal en la carpeta temporal del sistema, y ese entorno la tenía bloqueada—: al ejecutar las
mismas pruebas desde otra carpeta salieron **12 de 12**. La lección es la que repite la tarjeta de
la misión 3: **leer qué esperaba y qué recibió cada prueba antes de tocar el código**. *Nota
honesta para la revisión: en esta entrega las pruebas no han llegado a pillar un error de lógica
en el código generado por la IA; si durante la revisión del equipo aparece uno, hay que anotarlo
aquí (es lo que la rúbrica pide para el nivel 4 de este criterio).*

**Límites que asumimos:** los datos son **sintéticos** (generados para el curso) y **no contienen
datos personales** ni claves; no se ha enviado a la IA ningún dato real de cliente. Todo el código
se ha ejecutado en local y cualquiera del equipo debe poder explicar cualquier línea: el docente
puede preguntar por cualquiera.

## Revisión con la rúbrica

Rúbrica completa en `3_Reto/2_Entregar/entrega_y_rubrica.md`, apartado 3. La revisión la hace
**alguien que no escribió esa parte**: ejecutar en una carpeta limpia, leer el README como si
fuera el cliente, mirar el código y poner un nivel por criterio **con una frase de prueba**.

**Revisado por:** `<pendiente de confirmar: nombre de quien revisa, distinto de quien escribió>`
· **Fecha:** `<dd/mm/aaaa>`

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---|---|
| Corrección técnica | **4** | `python test_kpis.py` da 12 de 12; la ocupación (42,0) y `calidad` salen bien con el CSV real; todas las funciones tienen docstring; y además pasan 10 pruebas propias (lista vacía, capacidad 0, CSV sin filas, avisos limitados a 20) y la versión pandas coincide con la estándar. |
| Reproducibilidad | **3** | En una carpeta limpia, copiando el CSV y siguiendo solo este README, salen el mismo `salida.json` y las pruebas en verde (8 de 8 comprobaciones del script de verificación); el README indica la versión de Python (3.11+), la estructura de carpetas y el comando exacto. Se queda en 3 y no en 4 porque **todavía no están los 3 commits de personas distintas** en GitHub. |
| Análisis y comunicación al cliente | **4** | Define los tres KPI sin jerga, explica por qué la ocupación es un proxy (suponemos 40 habitaciones), dice cómo cambia si cambia la capacidad (20 → 84,0 %; 80 → 21,0 %) y qué conclusión saca el cliente (dónde empujar las ventas según el canal). |
| IA responsable | **3** | Declara que se ha usado IA, qué se pidió, qué se revisó ejecutando, qué se cambió (`_texto`, `except OSError`, avisos a 20) y que los datos son sintéticos sin datos personales. Para el 4 falta un fallo de lógica de la IA detectado por las pruebas. |

**Lo primero que mejoraríamos:** unificar la lectura del CSV en una sola función reutilizada por
`kpis.py` y `kpis_pandas.py` para que las dos versiones no puedan divergir al validar filas, y
añadir el argumento `--por-mes` del nivel extra.

---

*Reto «Herramientas internas» · Sprint 4 · Python para IA. Material del curso IFCD107.*
