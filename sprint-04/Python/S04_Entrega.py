# -*- coding: utf-8 -*-
"""
SPRINT 4 · RETO «HERRAMIENTAS INTERNAS»
Versión ejecutable desde VS Code (Windows) como archivo .py.

INSTRUCCIONES
1. Guarda este archivo como S04_Entrega.py.
2. Ábrelo en VS Code.
3. Ejecuta:  python S04_Entrega.py
4. La primera ejecución descarga y prepara los archivos del reto.
5. Completa kpis.py dentro de la carpeta reto_herramientas.
6. Vuelve a ejecutar este archivo para comprobar tu trabajo.

Este archivo sustituye los comandos exclusivos de Google Colab:
    !wget, !unzip, !ls, !cat, !python3, !sed y %cd

No modifica test_kpis.py.
"""

from __future__ import annotations

import csv
import json
import os
import shutil
import subprocess
import sys
import textwrap
import urllib.request
import zipfile
from pathlib import Path


# ---------------------------------------------------------------------
# 1. CONFIGURACIÓN
# ---------------------------------------------------------------------

URL_ZIP = (
    "https://raw.githubusercontent.com/cCoolBoox/IFCD107-alumnado/"
    "main/sprints/S04/3_Reto/1_Trabajar/reto_herramientas.zip"
)

BASE_DIR = Path(__file__).resolve().parent
ZIP_PATH = BASE_DIR / "reto_herramientas.zip"
CARPETA_RETO = BASE_DIR / "reto_herramientas"

ARCHIVOS_NECESARIOS = [
    "kpis.py",
    "test_kpis.py",
    "demo_cliente.py",
    "reservas_demo.py",
    "mision_1_datos.py",
    "mision_2_decidir.py",
    "README_PLANTILLA.md",
    "reservas_turisdata.csv",
]


def titulo(texto: str) -> None:
    print("\n" + "=" * 72)
    print(texto)
    print("=" * 72)


def mostrar(texto: str) -> None:
    print(textwrap.dedent(texto).strip())


def ejecutar_python(archivo: str, *argumentos: str, cwd: Path | None = None) -> int:
    """Ejecuta otro archivo Python usando el mismo intérprete de este programa."""
    ruta = (cwd or CARPETA_RETO) / archivo
    if not ruta.exists():
        print(f"NO ENCONTRADO: {ruta}")
        return 1

    resultado = subprocess.run(
        [sys.executable, str(ruta), *argumentos],
        cwd=str(cwd or CARPETA_RETO),
        text=True,
        check=False,
    )
    return resultado.returncode


# ---------------------------------------------------------------------
# 2. DESCARGA Y PREPARACIÓN DE LOS ARCHIVOS
# ---------------------------------------------------------------------

def localizar_carpeta_reto() -> Path | None:
    """Localiza la carpeta que contiene kpis.py, aunque el ZIP tenga subcarpetas."""
    if not CARPETA_RETO.exists():
        return None

    candidatos = [CARPETA_RETO, *CARPETA_RETO.rglob("*")]
    for carpeta in candidatos:
        if carpeta.is_dir() and (carpeta / "kpis.py").is_file():
            return carpeta
    return None


def preparar_archivos() -> Path:
    """Descarga y descomprime el material si todavía no está preparado."""
    encontrada = localizar_carpeta_reto()
    if encontrada:
        print(f"Archivos del reto encontrados en: {encontrada}")
        return encontrada

    titulo("PREPARACIÓN DEL RETO")
    print("Descargando los archivos oficiales del reto...")

    try:
        urllib.request.urlretrieve(URL_ZIP, ZIP_PATH)
    except Exception as error:
        raise RuntimeError(
            "No se pudo descargar el ZIP. Comprueba la conexión a Internet "
            f"e inténtalo de nuevo.\nDetalle: {error}"
        ) from error

    print(f"ZIP descargado: {ZIP_PATH}")
    CARPETA_RETO.mkdir(parents=True, exist_ok=True)

    try:
        with zipfile.ZipFile(ZIP_PATH, "r") as archivo_zip:
            archivo_zip.extractall(CARPETA_RETO)
    except zipfile.BadZipFile as error:
        raise RuntimeError("El archivo descargado no es un ZIP válido.") from error

    encontrada = localizar_carpeta_reto()
    if not encontrada:
        raise FileNotFoundError(
            "Se ha descomprimido el ZIP, pero no aparece kpis.py. "
            "Revisa el contenido de la descarga."
        )

    print(f"Material preparado en: {encontrada}")
    return encontrada


def comprobar_archivos(carpeta: Path) -> bool:
    titulo("COMPROBACIÓN DE ARCHIVOS")
    faltan = []

    for nombre in ARCHIVOS_NECESARIOS:
        existe = (carpeta / nombre).is_file()
        print(f"{'OK' if existe else 'FALTA'}  {nombre}")
        if not existe:
            faltan.append(nombre)

    if faltan:
        print("\nFaltan estos archivos:")
        for nombre in faltan:
            print(f" - {nombre}")
        return False

    print("\nTodos los archivos necesarios están disponibles.")
    return True


# ---------------------------------------------------------------------
# 3. MISIÓN 0: COMPRENDER EL CÓDIGO DEL CLIENTE
# ---------------------------------------------------------------------

def mision_0(carpeta: Path) -> None:
    titulo("MISIÓN 0 · COMPRENDER EL CÓDIGO DEL CLIENTE")

    archivo = carpeta / "demo_cliente.py"
    print("Contenido de demo_cliente.py:\n")
    print(archivo.read_text(encoding="utf-8"))

    print("\nEjecución de demo_cliente.py:\n")
    ejecutar_python("demo_cliente.py", cwd=carpeta)

    mostrar("""
    PREGUNTAS DE CONTROL

    1. ¿Qué variable cuenta el número de reservas?
    2. ¿Qué estructura permite agrupar reservas por canal?
    3. ¿Qué habría que cambiar para mostrar otro dato?
    4. ¿Qué significa :.1f en un formato de texto?
    5. ¿Por qué conviene comprobar si una lista está vacía antes de dividir?
    """)


# ---------------------------------------------------------------------
# 4. INSPECCIÓN DEL CSV
# ---------------------------------------------------------------------

def inspeccionar_csv(carpeta: Path) -> None:
    titulo("DATOS DE PARTIDA · reservas_turisdata.csv")

    ruta = carpeta / "reservas_turisdata.csv"
    with ruta.open("r", encoding="utf-8-sig", newline="") as fichero:
        lector = csv.DictReader(fichero)
        print("Columnas:")
        print(lector.fieldnames)

        print("\nPrimeras tres filas:")
        for numero, fila in enumerate(lector, start=1):
            print(f"{numero}: {fila}")
            if numero == 3:
                break

    mostrar("""
    Observa los nombres de las columnas y los tipos de datos.
    El CSV contiene reservas. Cada fila representa una reserva.
    Antes de calcular indicadores hay que validar y convertir sus valores.
    """)


# ---------------------------------------------------------------------
# 5. EXPLICACIÓN DE LOS TRES KPI QUE DEBES IMPLEMENTAR EN kpis.py
# ---------------------------------------------------------------------

def explicar_kpis() -> None:
    titulo("MISIÓN 1 · IMPLEMENTAR LOS KPI EN kpis.py")

    mostrar("""
    Debes completar las tres funciones del archivo kpis.py.
    No escribas estas funciones en S04_Entrega.py: el archivo que debes
    completar es reto_herramientas/kpis.py.

    KPI 1 · tasa_cancelacion_por_canal(reservas)
    - Recibe una lista de reservas.
    - Agrupa las reservas por canal.
    - Calcula: canceladas del canal / total del canal * 100.
    - Devuelve un diccionario con porcentajes redondeados a 1 decimal.
    - Si no hay reservas, devuelve {}.

    PISTA: utiliza un diccionario para contar el total y las canceladas
    de cada canal. El método dict.get(clave, valor_inicial) puede ayudarte.

    KPI 2 · ingreso_medio_por_reserva(reservas)
    - Solo cuenta reservas NO canceladas.
    - Ingreso de cada reserva = noches * precio_noche.
    - Devuelve la media, redondeada a 2 decimales.
    - Si no hay reservas confirmadas, devuelve 0.0.

    KPI 3 · ocupacion_proxy(reservas, capacidad_habitaciones)
    - Solo cuenta las noches de reservas NO canceladas.
    - Días del periodo = (fecha máxima - fecha mínima).days + 1.
    - Porcentaje = noches confirmadas / (días del periodo *
      capacidad_habitaciones) * 100.
    - Redondea a 1 decimal.
    - Si la capacidad es 0 o negativa, lanza:
      ValueError("La capacidad debe ser mayor que 0")
    - Si no hay reservas, devuelve 0.0.

    IMPORTANTE: guarda kpis.py antes de volver a ejecutar las pruebas.
    """)


def ejecutar_pruebas_fase_1(carpeta: Path) -> None:
    titulo("COMPROBACIÓN · FASE 1")
    print("Se ejecuta: test_kpis.py 1\n")
    ejecutar_python("test_kpis.py", "1", cwd=carpeta)


# ---------------------------------------------------------------------
# 6. MISIÓN 2 · LECTURA Y VALIDACIÓN DE DATOS
# ---------------------------------------------------------------------

def explicar_mision_2() -> None:
    titulo("MISIÓN 2 · LEER Y VALIDAR EL CSV")

    mostrar("""
    En kpis.py debes implementar también estas funciones:

    _convertir_fila(fila)
    - Convierte fecha a datetime.date.
    - Convierte noches a int.
    - Convierte precio_noche a float.
    - Convierte canal a str.
    - Convierte cancelada a int.
    - Comprueba que noches >= 1 y precio_noche > 0.
    - cancelada solo puede ser 0 o 1.
    - canal no puede estar vacío.
    - Si los datos no son válidos, lanza ValueError.

    leer_reservas(ruta)
    - Lee el CSV con csv.DictReader.
    - Comprueba que existen las columnas obligatorias.
    - Convierte cada fila mediante _convertir_fila.
    - Las filas incorrectas se descartan, pero no detienen la lectura.
    - Devuelve una tupla: (reservas_validas, avisos).
    - Cada aviso debe indicar la fila y el motivo.
    - Si el fichero no existe, lanza FileNotFoundError.
    - Si faltan columnas, lanza ValueError.

    Los avisos deben tener este formato orientativo:
    "Fila 3 descartada: <motivo>"
    """)


def ejecutar_pruebas_fase_2(carpeta: Path) -> None:
    titulo("COMPROBACIÓN · FASE 2")
    print("Se ejecuta: test_kpis.py 2\n")
    ejecutar_python("test_kpis.py", "2", cwd=carpeta)


# ---------------------------------------------------------------------
# 7. EXPORTACIÓN JSON Y PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------

def explicar_exportacion_y_main() -> None:
    titulo("MISIÓN 3 · EXPORTAR RESULTADOS A JSON")

    mostrar("""
    En kpis.py debes implementar:

    exportar_json(datos, ruta)
    - Guarda datos en formato JSON.
    - Usa UTF-8 para conservar tildes y caracteres especiales.
    - Usa ensure_ascii=False e indent=2.

    main(argumentos=None)
    - Recibe los argumentos de la línea de comandos.
    - Debe aceptar el CSV de entrada, el JSON de salida y --capacidad.
    - Lee y valida las reservas.
    - Calcula los KPI.
    - Añade un bloque "calidad" con:
        filas_validas
        filas_descartadas
        avisos
    - Exporta el resultado a JSON.
    - Si todo va bien, devuelve 0.
    - Si hay FileNotFoundError o ValueError, muestra ERROR y devuelve 1.

    Cuando esté terminado, ejecuta las pruebas completas:
        python test_kpis.py
    """)


def ejecutar_pruebas_completas(carpeta: Path) -> None:
    titulo("PRUEBAS COMPLETAS · 12 COMPROBACIONES")
    ejecutar_python("test_kpis.py", cwd=carpeta)


# ---------------------------------------------------------------------
# 8. EJECUCIÓN REAL DEL PROGRAMA
# ---------------------------------------------------------------------

def ejecutar_analisis_real(carpeta: Path) -> None:
    titulo("EJECUCIÓN REAL · 6.000 RESERVAS")

    print("Comando equivalente en Windows:")
    print("python kpis.py reservas_turisdata.csv salida.json --capacidad 40\n")

    codigo = ejecutar_python(
        "kpis.py",
        "reservas_turisdata.csv",
        "salida.json",
        "--capacidad",
        "40",
        cwd=carpeta,
    )

    if codigo == 0:
        ruta_json = carpeta / "salida.json"
        if ruta_json.exists():
            print("\nContenido de salida.json:\n")
            print(ruta_json.read_text(encoding="utf-8"))
    else:
        print(f"\nEl programa terminó con código {codigo}. Revisa kpis.py.")


# ---------------------------------------------------------------------
# 9. COMPROBACIÓN DE ERRORES
# ---------------------------------------------------------------------

def comprobar_errores(carpeta: Path) -> None:
    titulo("COMPROBACIÓN DE ERRORES")

    print("CASO 1 · Fichero inexistente")
    resultado = subprocess.run(
        [
            sys.executable,
            str(carpeta / "kpis.py"),
            "no_existe.csv",
            "salida_error.json",
            "--capacidad",
            "40",
        ],
        cwd=str(carpeta),
        text=True,
        capture_output=True,
        check=False,
    )
    print((resultado.stdout + resultado.stderr).strip())
    print(f"Código de salida esperado: 1 | Obtenido: {resultado.returncode}")

    print("\nCASO 2 · Columna obligatoria ausente")
    print(
        "Este caso se comprueba con test_kpis.py. "
        "No se modifica el CSV original."
    )

    print("\nCASO 3 · Filas con datos incorrectos")
    print(
        "Este caso también se comprueba con test_kpis.py. "
        "Las filas inválidas deben descartarse y generar avisos."
    )


# ---------------------------------------------------------------------
# 10. README Y ENTREGA
# ---------------------------------------------------------------------

def mostrar_entrega(carpeta: Path) -> None:
    titulo("ENTREGA DEL SPRINT 4")

    mostrar("""
    Antes de entregar, comprueba:

    [ ] kpis.py implementado.
    [ ] test_kpis.py permanece sin modificar.
    [ ] Las 12 pruebas terminan correctamente.
    [ ] El análisis real genera salida.json.
    [ ] Se han comprobado los errores de entrada.
    [ ] Las funciones tienen nombres claros y docstrings.
    [ ] README.md está cumplimentado a partir de README_PLANTILLA.md.
    [ ] Los archivos están organizados en sprint-04/ en el repositorio.

    Archivos principales de la entrega:
    - kpis.py
    - salida.json
    - README.md

    Conserva también los archivos de apoyo que exija la actividad.
    No entregues este archivo S04_Entrega.py como sustituto de kpis.py.
    """)

    plantilla = carpeta / "README_PLANTILLA.md"
    if plantilla.exists():
        print("\nLa plantilla README está en:")
        print(plantilla)


# ---------------------------------------------------------------------
# 11. PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------

def main() -> int:
    titulo("SPRINT 4 · RETO HERRAMIENTAS INTERNAS")
    print("Versión para Python y VS Code (Windows)")
    print(f"Carpeta de trabajo: {BASE_DIR}")

    try:
        carpeta = preparar_archivos()
    except (RuntimeError, FileNotFoundError) as error:
        print(f"\nERROR: {error}")
        return 1

    if not comprobar_archivos(carpeta):
        print("\nNo se puede continuar: faltan archivos del material.")
        return 1

    print(f"\nCarpeta del reto: {carpeta}")

    # El usuario puede ejecutar el archivo repetidamente mientras completa
    # kpis.py. Las pruebas se ejecutan solo cuando el usuario las solicita.
    while True:
        titulo("MENÚ DE TRABAJO")
        print("1. Misión 0: comprender el código del cliente")
        print("2. Inspeccionar el CSV")
        print("3. Explicación de los KPI que debes implementar")
        print("4. Ejecutar pruebas de la fase 1")
        print("5. Explicación de lectura y validación del CSV")
        print("6. Ejecutar pruebas de la fase 2")
        print("7. Explicación de exportación JSON y main")
        print("8. Ejecutar las 12 pruebas completas")
        print("9. Ejecutar el análisis real de 6.000 reservas")
        print("10. Comprobar errores")
        print("11. Mostrar lista de entrega")
        print("0. Salir")

        opcion = input("\nElige una opción: ").strip()

        if opcion == "1":
            mision_0(carpeta)
        elif opcion == "2":
            inspeccionar_csv(carpeta)
        elif opcion == "3":
            explicar_kpis()
        elif opcion == "4":
            ejecutar_pruebas_fase_1(carpeta)
        elif opcion == "5":
            explicar_mision_2()
        elif opcion == "6":
            ejecutar_pruebas_fase_2(carpeta)
        elif opcion == "7":
            explicar_exportacion_y_main()
        elif opcion == "8":
            ejecutar_pruebas_completas(carpeta)
        elif opcion == "9":
            ejecutar_analisis_real(carpeta)
        elif opcion == "10":
            comprobar_errores(carpeta)
        elif opcion == "11":
            mostrar_entrega(carpeta)
        elif opcion == "0":
            print("\nFin del trabajo. Los archivos se conservan en disco.")
            return 0
        else:
            print("Opción no válida. Escribe un número del 0 al 11.")

        input("\nPulsa INTRO para volver al menú...")


if __name__ == "__main__":
    raise SystemExit(main())
