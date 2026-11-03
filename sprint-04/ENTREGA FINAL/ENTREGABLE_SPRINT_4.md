# ENTREGABLE · Sprint 4 · Reto «Herramientas internas» (TurisData)

**Proyecto:** Python para IA (IFCD107) · **Sprint 4** · 3–4 de noviembre de 2025
**Entrega:** carpeta `ENTREGA FINAL/` · **Python 3.11 o superior** (comprobado con 3.12.4)

---

## 1 · En qué consiste el proyecto

El equipo de reservas de **TurisData Canarias** calculaba cada semana sus cifras **a mano en una
hoja de cálculo**: tardaba y cada persona lo hacía de forma distinta. Lo que se entrega es la
**herramienta interna** que sustituye a esa hoja de cálculo: un programa en Python (`kpis.py`) que

1. **lee** el fichero de reservas `reservas_turisdata.csv` (6.000 filas, 18 columnas);
2. **convierte** cada fila de texto a números y fechas y **descarta las filas defectuosas** (sin
   romperse: las cuenta y las avisa);
3. **calcula tres KPI** (cifras que resumen el negocio): ocupación aproximada, ingreso medio por
   reserva confirmada y tasa de cancelación por canal;
4. **avisa con un mensaje claro** si el fichero no existe o si le falta una columna, y termina con
   código de salida 1 en vez de mostrar un error rojo de Python;
5. **guarda el resultado** en `salida.json`, un fichero de texto que otros sistemas pueden leer.

Se ha hecho con **solo la biblioteca estándar de Python** (`csv`, `json`, `argparse`, `datetime`),
tal como pide el reto. Todo está comprobado con **pruebas automáticas**.

## 2 · Qué resultados obtiene

Con el CSV real y las 40 habitaciones que se suponen por defecto (`--capacidad 40`):

| KPI | Resultado | Qué significa en lenguaje llano |
|---|---|---|
| Reservas analizadas | **6.000** | Se han leído las 6.000 filas sin descartar ninguna (0 filas defectuosas). |
| Ocupación (proxy) | **42,0 %** | Con 40 habitaciones supuestas, las noches confirmadas llenarían el 42 % de las plazas disponibles entre el 13/01/2024 y el 04/12/2026. Es una medida **aproximada** (el fichero no trae la capacidad real del hotel). |
| Ingreso medio por reserva | **576,04 €** | Lo que deja de media cada reserva **no cancelada** (noches × precio por noche). |
| Cancelación **empresa** | **43,3 %** | De cada 100 reservas de ese canal, unas 43 se cancelan. |
| Cancelación **directo** | **31,5 %** | El canal que menos cancela: es el más fiable. |
| Cancelación **web_intermediaria** | **53,9 %** | El que más cancela: más de la mitad. |
| Cancelación **agencia** | **44,0 %** | En línea con la media del negocio (45,9 % global). |

`salida.json` (el fichero que se entrega) contiene exactamente esto:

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

**Conclusión para el cliente:** lo que antes se hacía a mano ahora sale de un comando, siempre
igual y con aviso si el fichero viene mal. Y de los números se saca una decisión: `directo` cancela
un 31,5 % frente al 53,9 % de `web_intermediaria`, así que ahí es donde conviene empujar las ventas.

---

## 3 · Reto

**«Herramientas internas»** (Sprint 4 · Reto «Herramientas internas», cliente TurisData Canarias).

- Ficha oficial del reto: `3_Reto/3_Consultar/Reto_Sprint_04.md`
- Entrega y rúbrica: `3_Reto/2_Entregar/entrega_y_rubrica.md`
- Se trabajó en **seis misiones**: mirar la demo del cliente, datos en memoria, decidir y repetir,
  funciones que calculan, leer el CSV, y guardar y entregar.

## 4 · Qué se entrega

Todos los archivos están en la carpeta **`sprint-04/`**, que es la que se sube al repositorio del
equipo. Es una carpeta **ejecutable tal cual**: no hay que instalar nada ni copiar ficheros.

| Archivo | Tipo | Qué es |
|---|---|---|
| `sprint-04/kpis.py` | Programa Python | **La herramienta.** Lee el CSV, calcula los 3 KPI, gestiona los errores y exporta el JSON. 9 funciones, todas con docstring. |
| `sprint-04/test_kpis.py` | Pruebas | Las **12 pruebas oficiales** del reto, **sin modificar** (se entregan tal cual: comprueban la lectura, los KPI, los errores, el JSON y los datos reales). |
| `sprint-04/salida.json` | Datos (JSON) | **El resultado** generado por la herramienta con el CSV real. |
| `sprint-04/README.md` | Documento | El README del equipo: qué hace, cómo se ejecuta y se prueba, definición de cada KPI, por qué la ocupación es un proxy, gestión de errores, uso de IA y revisión con la rúbrica. |
| `sprint-04/reservas_turisdata.csv` | Datos (CSV) | **Los datos** con los que se ejecuta: 6.000 reservas sintéticas (sin datos personales). |
| `sprint-04/kpis_pandas.py` | Programa Python | **Trabajo adicional 1** (nivel extra): los mismos KPI calculados con pandas, en menos líneas. |
| `sprint-04/test_kpis_propios.py` | Pruebas | **Trabajo adicional 2** (nivel extra): **10 pruebas propias** para casos límite que las oficiales no cubren (lista vacía, capacidad 0, CSV sin filas, fila incompleta, avisos limitados a 20, tildes en el JSON…). |
| `sprint-04/autoevaluacion_NOMBRE.md` | Documento | **La autoevaluación y coevaluación** con la rúbrica (1–4). Cada persona copia el archivo, lo renombra con su nombre (`autoevaluacion_marta.md`) y lo completa. |
| `ENTREGABLE_SPRINT_4.md` | Documento | Este documento. |

**En el repositorio del equipo**, los cuatro primeros (`kpis.py`, `test_kpis.py`, `README.md`,
`salida.json`) van a `sprint-04/`, el CSV a `data/`, cada persona sube su autoevaluación y los dos
extras también a `sprint-04/`. Aquí el CSV se incluye junto al código para que todo funcione sin
copiar nada.

## 5 · Quién hizo qué

> ⚠️ **Pendiente de confirmar.** En la documentación del Sprint 4 (README, ficha del reto, tarjetas,
> entrega y rúbrica, apuntes) **no aparece ningún nombre ni el reparto real de tareas**, así que no se
> inventan. Solo se indica lo que sí está documentado.

- **Persona 1:** `<pendiente de confirmar: nombre y tareas>`.
  Lo documentado para el trabajo en parejas: papel de **piloto** («teclea»).
- **Persona 2:** `<pendiente de confirmar: nombre y tareas>`.
  Lo documentado: papel de **copiloto** («lee en voz alta lo que pide la tarjeta y comprueba»),
  cambiando de papel en cada misión.
- **Persona 3:** `<pendiente de confirmar: nombre y tareas>`.
  Lo documentado en equipos de 3: **revisión** (ejecutar las pruebas, leer los docstrings y pasar la
  rúbrica). Si el equipo tiene 2 personas, esta fila no aplica.

**Pendiente de confirmar también** (lo pide la rúbrica y no se puede rellenar sin el equipo):

| Qué | Dónde se anota |
|---|---|
| Nombres y reparto de misiones (piloto / copiloto / revisión) | `sprint-04/README.md` («Equipo / autoría») y tabla «Para el equipo» |
| Nombre de quien **revisa con la rúbrica** (no debe ser quien escribió esa parte) | `sprint-04/README.md`, sección «Revisión con la rúbrica» |
| Al menos **3 commits** de personas distintas en GitHub | Historial del repositorio |
| Autoevaluación por persona (renombrar y completar) y coevaluación | `sprint-04/autoevaluacion_NOMBRE.md` |
| Katas 1 y 2 (¿salió? ¿cuántas pistas?) | Tabla de katas del README de misiones |

## 6 · Cómo reproducirlo

### 6.1 · Requisitos

- **Python 3.11 o superior** en el ordenador. Comprobar con `python --version`
  (si no aparece, probar `python3 --version` y usar `python3` en todos los comandos).
- **No hay que instalar nada**: la herramienta usa solo la biblioteca estándar.
- `pandas` **solo** si se quiere ejecutar el trabajo adicional `kpis_pandas.py` (`pip install pandas`).

### 6.2 · Paso a paso

1. Abre una terminal y **sitúate dentro de la carpeta `sprint-04/`**.
2. Comprueba la versión de Python:
   ```
   python --version
   ```
3. **Ejecuta la herramienta con los datos reales:**
   ```
   python kpis.py reservas_turisdata.csv salida.json --capacidad 40
   ```
   Debe escribir:
   ```
   OK: 6000 reservas analizadas, 0 descartadas -> salida.json
   ```
4. **Abre `salida.json`** y comprueba que tiene los tres KPI (`reservas_analizadas: 6000`,
   `ocupacion_proxy_pct: 42.0`, `ingreso_medio_por_reserva: 576.04`, las cuatro tasas por canal) y la
   sección `calidad`. Son los mismos valores de la tabla del apartado 2.
5. **Ejecuta las pruebas oficiales:**
   ```
   python test_kpis.py
   ```
   Debe terminar con: **`12 de 12 pruebas superadas`**.
   Por fases: `python test_kpis.py 1` → `4 de 4` · `python test_kpis.py 2` → `8 de 8`.
6. **Ejecuta las pruebas propias:**
   ```
   python test_kpis_propios.py
   ```
   Debe terminar con: **`10 de 10 pruebas propias superadas`**.
7. **(Opcional) Trabajo adicional con pandas:**
   ```
   python -c "import kpis_pandas as k; print(k.calcular_kpis_pandas('reservas_turisdata.csv', 40))"
   ```
   Devuelve los mismos cuatro KPI que `kpis.py`. Si no hay pandas instalado, se omite.

### 6.3 · Comprobar que avisa bien (los tres errores, a propósito)

Se hacen sobre **copias** del CSV, y luego se borran:

| Caso | Comando | Qué debe verse | Código de salida |
|---|---|---|---|
| 1. El fichero no existe | `python kpis.py no_existe.csv salida.json` | `ERROR: No se encuentra el fichero: no_existe.csv` | **1** |
| 2. Falta una columna | Copia el CSV como `sin_col.csv`, cambia `precio_noche` por `precio` en la primera línea y ejecuta `python kpis.py sin_col.csv salida.json` | `ERROR: Faltan columnas obligatorias: ['precio_noche']` | **1** |
| 3. Datos imposibles | Copia el CSV como `con_error.csv`, escribe `abc` como precio de la fila 5 y `0` como noches de la fila 10; ejecuta `python kpis.py con_error.csv salida_error.json` | **No se rompe**: `OK: 5998 reservas analizadas, 2 descartadas -> salida_error.json`, y en `calidad.avisos`: `Fila 5 descartada: …` y `Fila 10 descartada: noches debe ser >= 1` | **0** |

El código de salida se mira justo después: `echo %errorlevel%` (cmd), `echo $LASTEXITCODE`
(PowerShell) o `echo $?` (Linux/macOS).

### 6.4 · Si no hay Python instalado (Google Colab)

1. Abre <https://colab.research.google.com> → **Nuevo cuaderno**.
2. Sube los archivos de `sprint-04/` al panel de ficheros (carpeta `/content`).
3. Ejecuta los mismos comandos con `!` delante y con `python3`:
   ```
   !python3 kpis.py reservas_turisdata.csv salida.json --capacidad 40
   !python3 test_kpis.py
   ```

### 6.5 · Todo comprobado (resultado de la verificación)

Estas son las comprobaciones que se han ejecutado en esta entrega, todas correctas:

| Comprobación | Resultado |
|---|---|
| `python test_kpis.py` | ✅ **12 de 12** pruebas superadas |
| `python test_kpis_propios.py` | ✅ **10 de 10** pruebas propias superadas |
| `python kpis.py reservas_turisdata.csv salida.json --capacidad 40` | ✅ `OK: 6000 reservas analizadas, 0 descartadas` |
| ¿El JSON generado es idéntico al entregado? | ✅ sí, mismos valores |
| ¿Coinciden las cifras con las de la ficha del reto (42.0 / 576.04 / tasas)? | ✅ sí |
| Los tres errores provocados | ✅ mensaje claro y códigos 1, 1 y 0 |
| `test_kpis.py` sin modificar | ✅ idéntico al original (mismo SHA-256) |

---

## 7 · Notas honestas

- **Datos:** son **sintéticos**, generados para el curso. **No contienen datos personales ni claves.**
- **Uso de IA:** se ha usado un asistente de IA para escribir el código y la documentación. Está
  declarado, con qué se pidió, qué se revisó y qué se cambió, en la sección «Uso de IA y límites»
  de `sprint-04/README.md`.
- **La ocupación es un proxy:** el fichero no trae la capacidad real del hotel, así que se suponen
  40 habitaciones; con 20 saldría el doble (84,0 %) y con 80 la mitad (21,0 %). Se explica en el
  README.
- **Carpeta `data/`:** en el repositorio del equipo el CSV va a `data/`; aquí está junto al código
  para poder ejecutar sin copiar nada.

*Sprint 4 · Python para IA · Reto «Herramientas internas» · TurisData Canarias.*
