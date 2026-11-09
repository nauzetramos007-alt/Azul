"""Ensambla un HTML de estudio y lo convierte a PDF con Chrome, verificando el resultado."""
import os
import re
import subprocess
import sys
import time
import zlib

BASE = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(BASE, "Solucion")):
    BASE = os.path.dirname(BASE)
FUENTES = os.path.join(BASE, "Solucion", "niveles", "_herramientas", "fuentes")
PERFIL = os.path.join(os.environ["TEMP"], "chrome_s06_pdf")
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def ensamblar(partes, destino_html):
    trozos = []
    for parte in partes:
        ruta = os.path.join(FUENTES, parte)
        if not os.path.exists(ruta):
            raise SystemExit(f"FALTA {ruta}")
        with open(ruta, encoding="utf-8") as f:
            trozos.append(f.read())
    html = "\n".join(trozos)
    with open(destino_html, "w", encoding="utf-8") as f:
        f.write(html)
    return html


def convertir_a_pdf(ruta_html, ruta_pdf, espera_max=90):
    if os.path.exists(ruta_pdf):
        os.remove(ruta_pdf)
    os.makedirs(PERFIL, exist_ok=True)
    url = "file:///" + ruta_html.replace("\\", "/")
    subprocess.run([
        CHROME, "--headless=new", "--disable-gpu", "--no-sandbox", "--no-first-run",
        f"--user-data-dir={PERFIL}", f"--print-to-pdf={ruta_pdf}",
        "--virtual-time-budget=20000", url,
    ], capture_output=True)
    inicio = time.time()
    while not os.path.exists(ruta_pdf) and time.time() - inicio < espera_max:
        time.sleep(0.5)
    if not os.path.exists(ruta_pdf):
        return False
    # esperar a que el tamaño se estabilice (Chrome escribe de forma asíncrona)
    anterior = -1
    while time.time() - inicio < espera_max:
        actual = os.path.getsize(ruta_pdf)
        if actual == anterior and actual > 1000:
            break
        anterior = actual
        time.sleep(0.7)
    return True


def analizar_pdf(ruta_pdf, frases_clave):
    with open(ruta_pdf, "rb") as f:
        datos = f.read()

    info = {}
    info["tamano_kb"] = round(len(datos) / 1024, 1)
    info["cabecera"] = datos[:8].decode("latin-1", "replace")
    info["es_pdf"] = datos.startswith(b"%PDF")
    info["termina_bien"] = b"%%EOF" in datos[-2048:]

    # páginas
    paginas = len(re.findall(rb"/Type\s*/Page[^s]", datos))
    info["paginas"] = paginas

    # texto: descomprimir los streams Flate y buscar frases
    texto = []
    for m in re.finditer(rb"stream\r?\n(.*?)endstream", datos, re.S):
        crudo = m.group(1)
        try:
            descomprimido = zlib.decompress(crudo)
        except Exception:
            continue
        texto.append(descomprimido)
    contenido = b"\n".join(texto)

    encontradas = {}
    for frase in frases_clave:
        # el texto va dentro de paréntesis o arrays en los operadores Tj/TJ
        patron = re.escape(frase.encode("latin-1", "replace"))
        encontradas[frase] = patron in contenido

    info["frases"] = encontradas
    info["bytes_texto_descomprimido"] = len(contenido)
    return info


def procesar(nombre_salida, partes, frases_clave):
    print("=" * 72)
    print(f"  {nombre_salida}")
    print("=" * 72)

    ruta_html = os.path.join(FUENTES, "_tmp", nombre_salida.replace(".pdf", ".html"))
    os.makedirs(os.path.dirname(ruta_html), exist_ok=True)
    ruta_pdf = os.path.join(BASE, "Solucion", nombre_salida)

    html = ensamblar(partes, ruta_html)
    print(f"HTML ensamblado : {len(html)/1024:.1f} KB · {len(html.splitlines())} líneas")
    print(f"  · apartados <h1 class=apt> : {html.count('class=' + chr(34) + 'apt' + chr(34))}")
    print(f"  · tablas                    : {html.count('<table')}")
    print(f"  · bloques de código         : {html.count('<pre>')}")
    print(f"  · recuadros                 : "
          f"{html.count('class=' + chr(34) + 'clave' + chr(34)) + html.count('class=' + chr(34) + 'aviso' + chr(34)) + html.count('class=' + chr(34) + 'error' + chr(34))}")
    print(f"  · fórmulas                  : {html.count('class=' + chr(34) + 'formula' + chr(34))}")

    print("\nGenerando PDF con Chrome…")
    if not convertir_a_pdf(ruta_html, ruta_pdf):
        print("  FALLO: no se generó el PDF")
        return False

    info = analizar_pdf(ruta_pdf, frases_clave)
    print(f"\n--- VERIFICACIÓN DEL PDF ---")
    print(f"  {'OK   ' if info['es_pdf'] else 'FALLO'} es un PDF válido (cabecera {info['cabecera']})")
    print(f"  {'OK   ' if info['termina_bien'] else 'FALLO'} termina con %%EOF")
    print(f"  {'OK   ' if info['paginas'] > 5 else 'FALLO'} páginas: {info['paginas']}")
    print(f"  {'OK   ' if info['tamano_kb'] > 50 else 'FALLO'} tamaño: {info['tamano_kb']} KB")
    print(f"  texto descomprimido: {info['bytes_texto_descomprimido']/1024:.0f} KB")

    faltan = [f for f, ok in info["frases"].items() if not ok]
    for frase, ok in info["frases"].items():
        print(f"  {'OK   ' if ok else 'FALLO'} el PDF contiene: «{frase}»")

    correcto = (info["es_pdf"] and info["termina_bien"] and info["paginas"] > 5
                and not faltan)
    print("\n" + ("  PDF CORRECTO" if correcto else "  REVISAR EL PDF"))
    return correcto


if __name__ == "__main__":
    cual = sys.argv[1] if len(sys.argv) > 1 else "resumen"

    if cual == "resumen":
        ok = procesar(
            "estudio_S06_resumen.pdf",
            ["resumen_p1.html", "resumen_p2.html", "resumen_p3.html", "resumen_p4.html"],
            ["Fundamentos del", "pandas y an", "Fuga de datos", "Inteligencia Artificial",
             "Regresi", "DummyClassifier", "Glosario", "reservas_sucio"],
        )
    else:
        ok = procesar(
            "estudio_S06_desarrollo.pdf",
            ["desarrollo_p1.html", "desarrollo_p2.html", "desarrollo_p3.html"],
            ["Planteamiento", "ColumnTransformer", "Pipeline", "Validaci", "fuga",
             "temporal", "informe", "reservas_sucio"],
        )
    sys.exit(0 if ok else 1)
