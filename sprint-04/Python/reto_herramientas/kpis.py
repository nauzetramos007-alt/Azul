#!/usr/bin/env python3
"""Herramientas internas de TurisData: KPIs de reservas a partir de un CSV."""

import argparse
import csv
import json
import sys
import math
from datetime import date

COLUMNAS_OBLIGATORIAS = [
    "fecha_llegada",
    "noches",
    "precio_noche",
    "canal",
    "cancelada"
]


# ═══════════════════════════════════════════════════════════════════════
# FASE 1 · MISIÓN 3 · CÁLCULO DE KPIs
# ═══════════════════════════════════════════════════════════════════════

def tasa_cancelacion_por_canal(reservas):
    """Devuelve el porcentaje de cancelaciones por canal, con 1 decimal."""

    total = {}
    canceladas = {}

    for reserva in reservas:
        canal = reserva["canal"]

        total[canal] = total.get(canal, 0) + 1

        if reserva["cancelada"] == 1:
            canceladas[canal] = canceladas.get(canal, 0) + 1

    resultado = {}

    for canal in total:
        resultado[canal] = round(
            100 * canceladas.get(canal, 0) / total[canal],
            1
        )

    return resultado


def ingreso_medio_por_reserva(reservas):
    """Calcula el ingreso medio de las reservas no canceladas."""

    ingresos = []

    for reserva in reservas:
        if reserva["cancelada"] == 0:
            ingreso = reserva["noches"] * reserva["precio_noche"]
            ingresos.append(ingreso)

    if not ingresos:
        return 0.0

    return round(sum(ingresos) / len(ingresos), 2)


def ocupacion_proxy(reservas, capacidad_habitaciones):
    """Calcula la ocupación aproximada en porcentaje."""

    if capacidad_habitaciones <= 0:
        raise ValueError("La capacidad debe ser mayor que 0")

    if not reservas:
        return 0.0

    primera_fecha = min(
        reserva["fecha_llegada"] for reserva in reservas
    )

    ultima_fecha = max(
        reserva["fecha_llegada"] for reserva in reservas
    )

    dias_periodo = (ultima_fecha - primera_fecha).days + 1

    noches_confirmadas = sum(
        reserva["noches"]
        for reserva in reservas
        if reserva["cancelada"] == 0
    )

    ocupacion = (
        noches_confirmadas /
        (dias_periodo * capacidad_habitaciones)
    ) * 100

    return round(ocupacion, 1)


def calcular_kpis(reservas, capacidad_habitaciones):
    """Reúne todos los indicadores."""

    return {
        "reservas_analizadas": len(reservas),
        "ocupacion_proxy_pct": ocupacion_proxy(
            reservas,
            capacidad_habitaciones
        ),
        "ingreso_medio_por_reserva": ingreso_medio_por_reserva(
            reservas
        ),
        "tasa_cancelacion_por_canal_pct": tasa_cancelacion_por_canal(
            reservas
        ),
    }


# ═══════════════════════════════════════════════════════════════════════
# FASE 2 · MISIÓN 4 · LECTURA Y VALIDACIÓN DEL CSV
# ═══════════════════════════════════════════════════════════════════════

def _convertir_fila(fila):
    """Convierte y valida una fila del CSV."""

    try:
        fecha = date.fromisoformat(fila["fecha_llegada"].strip())
        noches = int(fila["noches"])
        precio = float(fila["precio_noche"])
        canal = fila["canal"].strip()
        cancelada = int(fila["cancelada"])

    except (ValueError, TypeError, AttributeError) as error:
        raise ValueError(
            f"Error de conversión de datos: {error}"
        ) from error

    if noches < 1:
        raise ValueError("noches debe ser >= 1")

    if not math.isfinite(precio) or precio <= 0:
        raise ValueError("precio_noche debe ser mayor que 0")

    if not canal:
        raise ValueError("canal no puede estar vacío")

    if cancelada not in (0, 1):
        raise ValueError("cancelada debe ser 0 o 1")

    return {
        "fecha_llegada": fecha,
        "noches": noches,
        "precio_noche": precio,
        "canal": canal,
        "cancelada": cancelada
    }


def leer_reservas(ruta):
    """Lee el CSV y devuelve las reservas válidas y los avisos."""

    reservas = []
    avisos = []

    try:
        with open(ruta, "r", encoding="utf8", newline="") as fichero:

            lector = csv.DictReader(fichero)

            if lector.fieldnames is None:
                raise ValueError("El CSV no contiene una cabecera.")

            columnas_faltantes = [
                columna
                for columna in COLUMNAS_OBLIGATORIAS
                if columna not in lector.fieldnames
            ]

            if columnas_faltantes:
                raise ValueError(
                    "Faltan columnas obligatorias: "
                    + ", ".join(columnas_faltantes)
                )

            for numero_fila, fila in enumerate(lector, start=2):

                try:
                    reserva = _convertir_fila(fila)
                    reservas.append(reserva)

                except ValueError as error:
                    avisos.append(
                        f"Fila {numero_fila} descartada: {error}"
                    )

    except FileNotFoundError:
        raise FileNotFoundError(
            f"No se encuentra el archivo: {ruta}"
        ) from None

    return reservas, avisos


# ═══════════════════════════════════════════════════════════════════════
# FASE 2 · MISIÓN 5 · EXPORTACIÓN JSON
# ═══════════════════════════════════════════════════════════════════════

def exportar_json(datos, ruta):
    """Guarda los resultados en formato JSON UTF-8."""

    with open(ruta, "w", encoding="utf8") as fichero:
        json.dump(
            datos,
            fichero,
            ensure_ascii=False,
            indent=2
        )


# ═══════════════════════════════════════════════════════════════════════
# FASE 2 · MISIÓN 5 · PROGRAMA PRINCIPAL
# ═══════════════════════════════════════════════════════════════════════

def main(argumentos=None):
    """Lee, calcula, exporta y controla los errores."""

    parser = argparse.ArgumentParser(
        description="KPIs de reservas de TurisData"
    )

    parser.add_argument(
        "entrada",
        help="CSV de reservas"
    )

    parser.add_argument(
        "salida",
        help="JSON de salida"
    )

    parser.add_argument(
        "--capacidad",
        type=int,
        default=40,
        help="Habitaciones disponibles (proxy de ocupación)"
    )

    args = parser.parse_args(argumentos)

    try:
        # 1. Leer las reservas.
        reservas, avisos = leer_reservas(args.entrada)

        # 2. Calcular los indicadores.
        kpis = calcular_kpis(
            reservas,
            args.capacidad
        )

        # 3. Incorporar información sobre la calidad de los datos.
        kpis["calidad"] = {
            "filas_validas": len(reservas),
            "filas_descartadas": len(avisos),
            "avisos": avisos[:20]
        }

        # 4. Exportar los resultados.
        exportar_json(kpis, args.salida)

        # 5. Mostrar el resultado.
        print("=" * 65)
        print("INFORME KPI · TURISDATA")
        print("=" * 65)

        print(f"Reservas analizadas: {len(reservas)}")
        print(f"Filas descartadas: {len(avisos)}")

        print(
            f"Ocupación aproximada: "
            f"{kpis['ocupacion_proxy_pct']} %"
        )

        print(
            f"Ingreso medio por reserva: "
            f"{kpis['ingreso_medio_por_reserva']} €"
        )

        print("Cancelaciones por canal:")

        for canal, porcentaje in (
            kpis["tasa_cancelacion_por_canal_pct"].items()
        ):
            print(f"  {canal}: {porcentaje} %")

        print("-" * 65)
        print(f"Archivo JSON generado: {args.salida}")
        print("Ejecución completada correctamente.")

        if avisos:
            print("\nPrimeros avisos:")

            for aviso in avisos[:20]:
                print(f"  - {aviso}")

            if len(avisos) > 20:
                print(
                    f"  ... y {len(avisos) - 20} avisos más."
                )

        return 0

    except (FileNotFoundError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


# ═══════════════════════════════════════════════════════════════════════
# PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    sys.exit(main())