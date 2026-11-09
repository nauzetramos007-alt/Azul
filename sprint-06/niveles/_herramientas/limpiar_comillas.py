"""Corrige comillas tipográficas que se cuelan en los bloques de código HTML."""
import os
import pathlib

BASE = os.path.dirname(os.path.abspath(__file__))
FUENTES = os.path.join(BASE, "fuentes")

SUSTITUCIONES = [
    (chr(0x201C), '"'),   # comilla doble de apertura tipográfica
    (chr(0x201D), '"'),   # comilla doble de cierre tipográfica
]

total = 0
for nombre in sorted(os.listdir(FUENTES)):
    if not nombre.endswith(".html"):
        continue
    ruta = pathlib.Path(FUENTES) / nombre
    texto = ruta.read_text(encoding="utf-8")

    # solo dentro de bloques <pre>...</pre>
    partes = texto.split("<pre>")
    cambiado = False
    for i in range(1, len(partes)):
        if "</pre>" not in partes[i]:
            continue
        codigo, resto = partes[i].split("</pre>", 1)
        original = codigo
        for malo, bueno in SUSTITUCIONES:
            codigo = codigo.replace(malo, bueno)
        if codigo != original:
            cambiado = True
            total += 1
            print(f"  corregido en {nombre}")
        partes[i] = codigo + "</pre>" + resto

    if cambiado:
        ruta.write_text("<pre>".join(partes), encoding="utf-8")

print(f"\nbloques corregidos: {total}")

# comprobación: no debe quedar ninguna comilla tipográfica dentro de <pre>
print("\nverificación:")
for nombre in sorted(os.listdir(FUENTES)):
    if not nombre.endswith(".html"):
        continue
    texto = pathlib.Path(FUENTES, nombre).read_text(encoding="utf-8")
    for i, trozo in enumerate(texto.split("<pre>")):
        if i == 0 or "</pre>" not in trozo:
            continue
        codigo = trozo.split("</pre>", 1)[0]
        raras = [c for c in codigo if c in (chr(0x201C), chr(0x201D), chr(0x2018), chr(0x2019))]
        if raras:
            print(f"  PENDIENTE en {nombre}: {len(raras)} comillas tipográficas")
print("  hecho")
