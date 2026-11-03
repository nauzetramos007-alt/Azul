#!/usr/bin/env python3
"""Herramientas internas de TurisData: KPIs de reservas a partir de un CSV.

Uso:
    python kpis.py reservas_turisdata.csv salida.json --capacidad 40

Lee el fichero de reservas, calcula tres KPI (ocupación proxy, ingreso medio por
reserva confirmada y tasa de cancelación por canal), descarta y cuenta las filas
defectuosas sin romperse y guarda el resultado en un JSON en UTF-8 para que otros
sistemas puedan leerlo.

Solo se usa la biblioteca estándar (csv, json, argparse y datetime).

Estructura del trabajo (dos fases del reto):
    FASE 1 · funciones que calculan, con los datos ya en memoria
             (tasa_cancelacion_por_canal, ingreso_medio_por_reserva, ocupacion_proxy)
    FASE 2 · ficheros, errores y JSON
             (_convertir_fila, leer_reservas, exportar_json, main)

Una reserva es un diccionario:
    {"fecha_llegada": date, "noches": int, "precio_noche": float,
     "canal": str, "cancelada": 0 o 1}
"""
import argparse
import csv
import json
import sys
from datetime import date

COLUMNAS_OBLIGATORIAS = ["fecha_llegada", "noches", "precio_noche", "canal", "cancelada"]


# ════════════════════════════════════════════════════════════════════════════
#  FASE 1 · Funciones que calculan   (las reservas ya están en memoria)
# ════════════════════════════════════════════════════════════════════════════

def tasa_cancelacion_por_canal(reservas):
    """Devuelve {canal: porcentaje de reservas canceladas, con 1 decimal}. Sin reservas: {}.

    Ejemplo: 3 reservas del canal "web", 1 cancelada  ->  {"web": 33.3}
    """
    total = {}        # reservas por canal
    canceladas = {}   # canceladas por canal

    for reserva in reservas:
        canal = reserva["canal"]
        total[canal] = total.get(canal, 0) + 1
        if reserva["cancelada"] == 1:
            canceladas[canal] = canceladas.get(canal, 0) + 1

    return {
        canal: round(100 * canceladas.get(canal, 0) / cantidad, 1)
        for canal, cantidad in total.items()
    }


def ingreso_medio_por_reserva(reservas):
    """Ingreso medio (noches x precio_noche) de las reservas NO canceladas, con 2 decimales.

    Si no hay ninguna reserva confirmada devuelve 0.0 (sin dividir entre cero).
    """
    ingresos = [
        reserva["noches"] * reserva["precio_noche"]
        for reserva in reservas
        if reserva["cancelada"] == 0
    ]
    if not ingresos:
        return 0.0
    return round(sum(ingresos) / len(ingresos), 2)


def ocupacion_proxy(reservas, capacidad_habitaciones):
    """Ocupación APROXIMADA en %, con 1 decimal:

        noches de reservas no canceladas / (días del periodo x capacidad_habitaciones) x 100

    - El periodo va de la primera a la última fecha_llegada, ambas incluidas.
    - Es un proxy: todas las noches se cuentan en el periodo aunque la estancia lo desborde.
    - Sin reservas devuelve 0.0. Si la capacidad es <= 0 lanza ValueError.
    """
    if capacidad_habitaciones <= 0:
        raise ValueError("La capacidad debe ser mayor que 0")
    if not reservas:
        return 0.0

    fechas = [reserva["fecha_llegada"] for reserva in reservas]
    dias_periodo = (max(fechas) - min(fechas)).days + 1
    noches_confirmadas = sum(
        reserva["noches"] for reserva in reservas if reserva["cancelada"] == 0
    )
    return round(100 * noches_confirmadas / (dias_periodo * capacidad_habitaciones), 1)


def calcular_kpis(reservas, capacidad_habitaciones):
    """Reúne los KPIs en un diccionario con estas claves."""
    return {
        "reservas_analizadas": len(reservas),
        "ocupacion_proxy_pct": ocupacion_proxy(reservas, capacidad_habitaciones),
        "ingreso_medio_por_reserva": ingreso_medio_por_reserva(reservas),
        "tasa_cancelacion_por_canal_pct": tasa_cancelacion_por_canal(reservas),
    }


# ════════════════════════════════════════════════════════════════════════════
#  FASE 2 · Leer el CSV
# ════════════════════════════════════════════════════════════════════════════

def _texto(fila, campo):
    """Devuelve el valor de `campo` como texto sin espacios; ValueError si no está."""
    valor = fila.get(campo)
    if valor is None:
        raise ValueError(f"falta el valor de {campo}")
    return str(valor).strip()


def _convertir_fila(fila):
    """Convierte una fila (diccionario de textos) a tipos Python y valida sus valores.

    Devuelve {"fecha_llegada": date, "noches": int, "precio_noche": float,
    "canal": str, "cancelada": int}.
    Lanza ValueError con el motivo si la fila no es válida: canal vacío, noches < 1,
    precio <= 0, cancelada distinto de 0/1, o números/fecha que no se pueden convertir.
    """
    canal = _texto(fila, "canal")
    if not canal:
        raise ValueError("canal vacío")

    texto_noches = _texto(fila, "noches")
    try:
        noches = int(texto_noches)
    except ValueError:
        raise ValueError(f"noches no es un número entero: {texto_noches!r}") from None
    if noches < 1:
        raise ValueError("noches debe ser >= 1")

    texto_precio = _texto(fila, "precio_noche")
    try:
        precio_noche = float(texto_precio)
    except ValueError:
        raise ValueError(f"precio_noche no es un número: {texto_precio!r}") from None
    if precio_noche <= 0:
        raise ValueError("precio_noche debe ser > 0")

    texto_cancelada = _texto(fila, "cancelada")
    try:
        cancelada = int(texto_cancelada)
    except ValueError:
        raise ValueError(f"cancelada no es 0 ni 1: {texto_cancelada!r}") from None
    if cancelada not in (0, 1):
        raise ValueError("cancelada debe ser 0 o 1")

    texto_fecha = _texto(fila, "fecha_llegada")
    try:
        fecha_llegada = date.fromisoformat(texto_fecha)
    except ValueError:
        raise ValueError(f"fecha_llegada no es una fecha AAAA-MM-DD: {texto_fecha!r}") from None

    return {
        "fecha_llegada": fecha_llegada,
        "noches": noches,
        "precio_noche": precio_noche,
        "canal": canal,
        "cancelada": cancelada,
    }


def leer_reservas(ruta):
    """Lee el CSV y devuelve (reservas, avisos).

    - reservas: lista de diccionarios ya convertidos (usa _convertir_fila).
    - avisos: un texto por fila descartada, con el formato "Fila 3 descartada: <motivo>".
      Numera las filas como en el fichero: la cabecera es la fila 1 y los datos empiezan en la 2.
    - Lanza FileNotFoundError (con la ruta en el mensaje) si el fichero no existe.
    - Lanza ValueError nombrando las columnas que falten de COLUMNAS_OBLIGATORIAS.
    """
    reservas = []
    avisos = []

    try:
        fichero = open(ruta, encoding="utf8", newline="")
    except FileNotFoundError:
        raise FileNotFoundError(f"No se encuentra el fichero: {ruta}") from None

    with fichero:
        lector = csv.DictReader(fichero)
        cabecera = lector.fieldnames or []
        faltan = [columna for columna in COLUMNAS_OBLIGATORIAS if columna not in cabecera]
        if faltan:
            raise ValueError(f"Faltan columnas obligatorias: {faltan}")

        for numero, fila in enumerate(lector, start=2):
            try:
                reservas.append(_convertir_fila(fila))
            except ValueError as error:
                avisos.append(f"Fila {numero} descartada: {error}")

    return reservas, avisos


# ════════════════════════════════════════════════════════════════════════════
#  FASE 2 · Guardar el resultado y ponerlo en marcha
# ════════════════════════════════════════════════════════════════════════════

def exportar_json(datos, ruta):
    """Guarda `datos` en un JSON con UTF-8 (ensure_ascii=False) y sangría de 2 espacios."""
    with open(ruta, "w", encoding="utf8") as fichero:
        json.dump(datos, fichero, ensure_ascii=False, indent=2)


def main(argumentos=None):
    """Punto de entrada: devuelve 0 si todo va bien y 1 si hay un error (mensaje por stderr).

    Pasos: leer -> calcular KPIs -> añadir al resultado la clave "calidad" con
    {"filas_validas", "filas_descartadas", "avisos"} -> exportar.
    Captura FileNotFoundError y ValueError (y los errores al escribir el JSON).
    """
    parser = argparse.ArgumentParser(description="KPIs de reservas de TurisData")
    parser.add_argument("entrada", help="CSV de reservas")
    parser.add_argument("salida", help="JSON de salida")
    parser.add_argument("--capacidad", type=int, default=40,
                        help="habitaciones disponibles (proxy de ocupación)")
    args = parser.parse_args(argumentos)

    try:
        reservas, avisos = leer_reservas(args.entrada)
        kpis = calcular_kpis(reservas, args.capacidad)
        kpis["calidad"] = {
            "filas_validas": len(reservas),
            "filas_descartadas": len(avisos),
            "avisos": avisos[:20],
        }
        exportar_json(kpis, args.salida)
    except (FileNotFoundError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    except OSError as error:
        print(f"ERROR: no se pudo escribir {args.salida}: {error}", file=sys.stderr)
        return 1

    print(f"OK: {len(reservas)} reservas analizadas, {len(avisos)} descartadas -> {args.salida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
