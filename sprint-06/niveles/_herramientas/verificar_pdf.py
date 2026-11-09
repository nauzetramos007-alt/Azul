"""Verificación estructural de un PDF generado por Chrome.

Como el texto va con fuentes CID (glifos), no se puede buscar en ASCII.
Se comprueba en su lugar:
  · que es un PDF válido y cierra correctamente
  · nº de páginas
  · el tamaño del flujo de contenido de CADA página -> detecta páginas en blanco
  · que cada página tiene operadores de dibujo de texto o de gráfico
"""
import os
import re
import sys
import zlib

BASE = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(BASE, "Solucion")):
    BASE = os.path.dirname(BASE)


def objetos(datos):
    """Devuelve {num_objeto: bytes_del_objeto} (incluye el stream si lo hay)."""
    salida = {}
    for m in re.finditer(rb"(\d+)\s+0\s+obj(.*?)endobj", datos, re.S):
        salida[int(m.group(1))] = m.group(2)
    return salida


def flujo(obj):
    """Extrae y descomprime el stream de un objeto."""
    m = re.search(rb"stream\r?\n(.*?)\r?\nendstream", obj, re.S)
    if not m:
        m = re.search(rb"stream\r?\n(.*?)endstream", obj, re.S)
    if not m:
        return b""
    crudo = m.group(1)
    try:
        return zlib.decompress(crudo)
    except Exception:
        return crudo


def analizar(ruta):
    with open(ruta, "rb") as f:
        datos = f.read()

    r = {
        "fichero": os.path.basename(ruta),
        "tamano_kb": round(len(datos) / 1024, 1),
        "es_pdf": datos.startswith(b"%PDF"),
        "cabecera": datos[:8].decode("latin-1", "replace"),
        "cierra": b"%%EOF" in datos[-2048:],
    }

    objs = objetos(datos)

    # páginas: objetos con /Type /Page (no /Pages)
    paginas = []
    for num, obj in objs.items():
        if re.search(rb"/Type\s*/Page[^s]", obj):
            m = re.search(rb"/Contents\s+(\d+)\s+0\s+R", obj)
            if m:
                paginas.append((num, int(m.group(1))))
            else:
                m = re.search(rb"/Contents\s*\[(.*?)\]", obj, re.S)
                if m:
                    refs = re.findall(rb"(\d+)\s+0\s+R", m.group(1))
                    paginas.append((num, int(refs[0]) if refs else None))

    paginas.sort()
    r["paginas"] = len(paginas)

    tamanos = []
    con_texto = 0
    for _, ref in paginas:
        if ref is None or ref not in objs:
            tamanos.append(0)
            continue
        contenido = flujo(objs[ref])
        tamanos.append(len(contenido))
        if re.search(rb"\bT[Jj]\b", contenido) or re.search(rb"\bDo\b", contenido):
            con_texto += 1

    r["tamanos"] = tamanos
    r["paginas_con_contenido"] = con_texto
    r["paginas_vacias"] = [i + 1 for i, t in enumerate(tamanos) if t < 300]
    r["min"] = min(tamanos) if tamanos else 0
    r["max"] = max(tamanos) if tamanos else 0
    r["media"] = round(sum(tamanos) / len(tamanos)) if tamanos else 0
    return r


def informe(ruta):
    r = analizar(ruta)
    print("=" * 72)
    print(f"  {r['fichero']}")
    print("=" * 72)
    ok = True

    print(f"  {'OK   ' if r['es_pdf'] else 'FALLO'} PDF válido (cabecera {r['cabecera']})")
    ok &= r["es_pdf"]
    print(f"  {'OK   ' if r['cierra'] else 'FALLO'} termina con %%EOF (se abre sin error)")
    ok &= r["cierra"]
    print(f"  {'OK   ' if r['paginas'] >= 10 else 'FALLO'} páginas: {r['paginas']}")
    ok &= r["paginas"] >= 10
    print(f"  {'OK   ' if r['tamano_kb'] > 100 else 'FALLO'} tamaño: {r['tamano_kb']} KB")
    ok &= r["tamano_kb"] > 100

    print(f"\n  contenido por página (bytes del flujo, descomprimido):")
    print(f"    mínimo {r['min']} · media {r['media']} · máximo {r['max']}")

    vacias = r["paginas_vacias"]
    if vacias:
        print(f"  FALLO páginas en blanco o casi vacías: {vacias}")
        ok = False
    else:
        print(f"  OK    ninguna página en blanco (todas con más de 300 bytes de contenido)")

    print(f"  {'OK   ' if r['paginas_con_contenido'] == r['paginas'] else 'FALLO'} "
          f"páginas con texto o gráficos: {r['paginas_con_contenido']} de {r['paginas']}")
    ok &= r["paginas_con_contenido"] == r["paginas"]

    print("\n  " + ("PDF CORRECTO" if ok else "REVISAR EL PDF"))
    return ok


if __name__ == "__main__":
    rutas = sys.argv[1:] or [
        os.path.join(BASE, "Solucion", "estudio_S06_resumen.pdf"),
        os.path.join(BASE, "Solucion", "estudio_S06_desarrollo.pdf"),
    ]
    todo = True
    for ruta in rutas:
        if not os.path.exists(ruta):
            print(f"FALTA {ruta}")
            todo = False
            continue
        todo &= informe(ruta)
        print()
    sys.exit(0 if todo else 1)
