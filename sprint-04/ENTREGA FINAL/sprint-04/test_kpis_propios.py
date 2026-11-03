#!/usr/bin/env python3
"""Pruebas PROPIAS del equipo (nivel extra) · Reto «Herramientas internas».

Complementan a `test_kpis.py` (que no se modifica): aquí comprobamos los casos
límite que las pruebas dadas no cubren — lista vacía, capacidad 0, un CSV sin
datos, filas incompletas, muchos avisos, tildes en el JSON y acuerdo con la
versión pandas.

Ejecuta:   python test_kpis_propios.py
"""
import json
import os
import tempfile
from datetime import date

import kpis

CSV_SOLO_CABECERA = "fecha_llegada,noches,precio_noche,canal,cancelada\n"

CSV_FILA_INCOMPLETA = """fecha_llegada,noches,precio_noche,canal,cancelada
2025-01-01,2,100.0,directo,0
2025-01-02,3,80.0
"""


def _r(dia, noches, precio, canal, cancelada):
    """Una reserva ya convertida, como las que devuelve `kpis.leer_reservas`."""
    return {"fecha_llegada": date(2025, 1, dia), "noches": noches, "precio_noche": precio,
            "canal": canal, "cancelada": cancelada}


def _escribir(texto, nombre="reservas.csv"):
    """Crea un CSV temporal con `texto` y devuelve su ruta."""
    carpeta = tempfile.mkdtemp()
    ruta = os.path.join(carpeta, nombre)
    with open(ruta, "w", encoding="utf8", newline="") as fichero:
        fichero.write(texto)
    return ruta


# ───────────────────────────── Casos límite de los KPIs ─────────────────────────────

def test_kpis_con_lista_vacia():
    """Sin reservas: nada de divisiones entre cero y todo a cero."""
    resultado = kpis.calcular_kpis([], 40)
    assert resultado["reservas_analizadas"] == 0
    assert resultado["ocupacion_proxy_pct"] == 0.0
    assert resultado["ingreso_medio_por_reserva"] == 0.0
    assert resultado["tasa_cancelacion_por_canal_pct"] == {}


def test_capacidad_imposible_lanza_error():
    """Capacidad 0 o negativa: ValueError con un mensaje que se pueda leer."""
    for capacidad in (0, -5):
        try:
            kpis.ocupacion_proxy([_r(1, 2, 100.0, "directo", 0)], capacidad_habitaciones=capacidad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"La capacidad {capacidad} debe lanzar ValueError")


def test_todo_cancelado_no_genera_ingreso_ni_ocupacion():
    """Si todas las reservas están canceladas, no hay noches confirmadas: 0.0 y 0.0."""
    reservas = [_r(1, 2, 100.0, "web", 1), _r(2, 5, 60.0, "web", 1)]
    assert kpis.ingreso_medio_por_reserva(reservas) == 0.0
    assert kpis.ocupacion_proxy(reservas, 40) == 0.0
    assert kpis.tasa_cancelacion_por_canal(reservas) == {"web": 100.0}


def test_una_sola_reserva_ocupa_lo_que_debe():
    """1 reserva de 3 noches en un periodo de 1 día y 3 habitaciones: 3 / 3 = 100 %."""
    assert kpis.ocupacion_proxy([_r(1, 3, 90.0, "directo", 0)], 3) == 100.0


# ───────────────────────────── Casos límite de la lectura ─────────────────────────────

def test_csv_solo_con_cabecera():
    """Un CSV sin filas de datos no es un error: 0 reservas y 0 avisos."""
    reservas, avisos = kpis.leer_reservas(_escribir(CSV_SOLO_CABECERA))
    assert reservas == [] and avisos == [], "Un CSV vacío es válido pero no trae reservas"


def test_fila_incompleta_se_descarta_sin_romperse():
    """Si a una fila le faltan columnas, se descarta con aviso (no debe lanzar TypeError)."""
    reservas, avisos = kpis.leer_reservas(_escribir(CSV_FILA_INCOMPLETA))
    assert len(reservas) == 1, "Solo la fila completa es válida"
    assert len(avisos) == 1 and "Fila 3" in avisos[0], "La fila incompleta es la 3 y debe avisarse"


def test_avisos_se_guardan_limitados_en_el_json():
    """Con muchas filas malas, `calidad` cuenta todas pero guarda solo los 20 primeros avisos."""
    filas = "fecha_llegada,noches,precio_noche,canal,cancelada\n"
    filas += "2025-01-01,0,100.0,directo,0\n" * 30
    entrada = _escribir(filas)
    salida = os.path.join(os.path.dirname(entrada), "kpis.json")
    assert kpis.main([entrada, salida, "--capacidad", "40"]) == 0
    with open(salida, encoding="utf8") as fichero:
        datos = json.load(fichero)
    assert datos["calidad"]["filas_descartadas"] == 30, "Se cuentan las 30 descartadas"
    assert len(datos["calidad"]["avisos"]) == 20, "Pero solo se guardan 20 avisos"
    assert datos["reservas_analizadas"] == 0


def test_json_conserva_las_tildes():
    """`ensure_ascii=False`: el canal con tilde se guarda tal cual, no como \\u00f1."""
    entrada = _escribir("fecha_llegada,noches,precio_noche,canal,cancelada\n"
                        "2025-01-01,2,100.0,gestión_propia,0\n")
    salida = os.path.join(os.path.dirname(entrada), "kpis.json")
    assert kpis.main([entrada, salida, "--capacidad", "10"]) == 0
    with open(salida, encoding="utf8") as fichero:
        texto = fichero.read()
    assert "gestión_propia" in texto, "La tilde debe escribirse tal cual en el fichero"
    assert "\\u00f3" not in texto, "No debe escaparse como secuencia unicode"


def test_precio_entero_se_acepta_como_float():
    """`100` (sin decimales) es un precio válido: float('100') == 100.0."""
    reservas, avisos = kpis.leer_reservas(_escribir(
        "fecha_llegada,noches,precio_noche,canal,cancelada\n2025-01-01,2,100,directo,0\n"))
    assert avisos == []
    assert reservas[0]["precio_noche"] == 100.0
    assert isinstance(reservas[0]["precio_noche"], float)


# ───────────────────────── Versión pandas (si pandas está instalado) ─────────────────────────

def test_pandas_coincide_con_la_version_estandar_en_el_csv_real():
    """La versión con pandas y la estándar deben dar los mismos KPIs con el CSV real."""
    try:
        import kpis_pandas
    except ImportError:
        print("   (omitida: no hay kpis_pandas.py o falta pandas)")
        return
    ruta = next((c for c in ("reservas_turisdata.csv",
                             os.path.join("datos", "reservas_turisdata.csv"))
                 if os.path.exists(c)), None)
    if ruta is None:
        print("   (omitida: no se encuentra reservas_turisdata.csv)")
        return
    esperado = kpis.calcular_kpis(kpis.leer_reservas(ruta)[0], 40)
    obtenido = kpis_pandas.calcular_kpis_pandas(ruta, 40)
    for clave in ("reservas_analizadas", "ocupacion_proxy_pct", "ingreso_medio_por_reserva",
                  "tasa_cancelacion_por_canal_pct"):
        assert obtenido[clave] == esperado[clave], (
            f"pandas y la versión estándar no coinciden en {clave}: "
            f"{obtenido[clave]} frente a {esperado[clave]}")


if __name__ == "__main__":
    import sys
    pruebas = [(nombre, funcion) for nombre, funcion in sorted(globals().items())
               if nombre.startswith("test_") and callable(funcion)]
    print("--- PRUEBAS PROPIAS DEL EQUIPO (nivel extra) ---")
    fallos = 0
    for nombre, funcion in pruebas:
        try:
            funcion()
            print(f"[OK]    {nombre}")
        except AssertionError as error:
            fallos += 1
            print(f"[FALLO] {nombre}: {error}")
        except Exception as error:          # cualquier otro error también cuenta
            fallos += 1
            print(f"[ERROR] {nombre}: {type(error).__name__}: {error}")
    print(f"\n{len(pruebas) - fallos} de {len(pruebas)} pruebas propias superadas")
    raise SystemExit(1 if fallos else 0)
