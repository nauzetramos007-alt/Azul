#!/usr/bin/env python3
"""Versión OPCIONAL con pandas de los KPIs de reservas de TurisData.

Obtiene exactamente los mismos KPIs que `kpis.calcular_kpis`, con menos código:
aquí el bucle `for`, los contadores y el `try/except` por fila los sustituye pandas
(operaciones sobre una tabla completa).

Se comprueba con `test_version_pandas_coincide_si_existe` de `test_kpis.py`.

Uso (no sustituye a kpis.py, lo acompaña):
    python -c "import kpis_pandas as k; print(k.calcular_kpis_pandas('reservas_turisdata.csv', 40))"

Requiere pandas instalado (`pip install pandas`); es la única dependencia externa
del reto y solo para este fichero opcional.
"""
import pandas as pd

COLUMNAS_OBLIGATORIAS = ["fecha_llegada", "noches", "precio_noche", "canal", "cancelada"]


def _leer_filas_validas(ruta):
    """Lee el CSV y devuelve solo las filas válidas, ya con los tipos buenos.

    Es el equivalente pandas de `leer_reservas` + `_convertir_fila`: las filas que no
    se pueden convertir o que tienen valores imposibles se quedan fuera de la tabla.
    """
    tabla = pd.read_csv(ruta, dtype=str, keep_default_na=False)

    faltan = [columna for columna in COLUMNAS_OBLIGATORIAS if columna not in tabla.columns]
    if faltan:
        raise ValueError(f"Faltan columnas obligatorias: {faltan}")

    datos = pd.DataFrame({
        "fecha_llegada": pd.to_datetime(tabla["fecha_llegada"], errors="coerce"),
        "noches": pd.to_numeric(tabla["noches"], errors="coerce"),
        "precio_noche": pd.to_numeric(tabla["precio_noche"], errors="coerce"),
        "canal": tabla["canal"].str.strip(),
        "cancelada": pd.to_numeric(tabla["cancelada"], errors="coerce"),
    })

    validas = (
        datos["fecha_llegada"].notna()
        & datos["noches"].notna()
        & datos["precio_noche"].notna()
        & datos["cancelada"].notna()
        & (datos["noches"] >= 1)
        & (datos["precio_noche"] > 0)
        & datos["cancelada"].isin([0, 1])
        & (datos["canal"] != "")
    )
    return datos[validas]


def calcular_kpis_pandas(ruta, capacidad_habitaciones):
    """Devuelve un diccionario con las mismas claves y valores que `kpis.calcular_kpis`.

    - reservas_analizadas: filas válidas de la tabla.
    - ocupacion_proxy_pct: noches no canceladas / (días del periodo x capacidad) x 100.
    - ingreso_medio_por_reserva: media de noches x precio_noche de las no canceladas.
    - tasa_cancelacion_por_canal_pct: % de canceladas por canal, 1 decimal.
    """
    if capacidad_habitaciones <= 0:
        raise ValueError("La capacidad debe ser mayor que 0")

    datos = _leer_filas_validas(ruta)
    confirmadas = datos[datos["cancelada"] == 0]

    if len(confirmadas) == 0 or len(datos) == 0:
        ocupacion = 0.0
    else:
        fechas = datos["fecha_llegada"]
        dias = (fechas.max() - fechas.min()).days + 1
        noches = float(confirmadas["noches"].sum())
        ocupacion = round(100 * noches / (dias * capacidad_habitaciones), 1)

    if len(confirmadas) == 0:
        ingreso = 0.0
    else:
        ingreso = round(float((confirmadas["noches"] * confirmadas["precio_noche"]).mean()), 2)

    if len(datos) == 0:
        tasas = {}
    else:
        tasas = {
            str(canal): float(valor)
            for canal, valor in (datos.groupby("canal")["cancelada"].mean() * 100).round(1).items()
        }

    return {
        "reservas_analizadas": int(len(datos)),
        "ocupacion_proxy_pct": ocupacion,
        "ingreso_medio_por_reserva": ingreso,
        "tasa_cancelacion_por_canal_pct": tasas,
    }
