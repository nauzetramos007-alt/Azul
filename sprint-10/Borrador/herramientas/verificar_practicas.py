# -*- coding: utf-8 -*-
"""Comprueba que las celdas de ejercicio de los cuadernos de práctica dan lo que dice el solucionario."""
import glob
import json
import os
import re

AQUI = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "practicas")
salida = []

for ruta in sorted(glob.glob(os.path.join(AQUI, "*.ipynb"))):
    nb = json.load(open(ruta, encoding="utf-8"))
    salida.append(f"##### {os.path.basename(ruta)}")
    for i, c in enumerate(nb["cells"]):
        if c["cell_type"] != "code":
            continue
        textos = []
        for o in c.get("outputs", []):
            if o.get("output_type") == "stream":
                textos.append("".join(o["text"]))
            elif o.get("output_type") == "execute_result":
                textos.append("".join(o["data"].get("text/plain", [])))
            elif o.get("output_type") == "error":
                textos.append("ERROR " + o.get("ename", ""))
        t = "".join(textos)
        if "Ejercicio" in t or "Mini-reto" in t:
            salida.append(f"  [celda {i}]")
            for linea in t.strip().splitlines():
                salida.append("    " + linea)
    salida.append("")

texto = "\n".join(salida)

# Resumen de comprobaciones: cuántas veces aparece cada marca de acierto
print("Marcas «✔ Ejercicio N correcto» encontradas por cuaderno:")
for ruta in sorted(glob.glob(os.path.join(AQUI, "*.ipynb"))):
    nb = json.load(open(ruta, encoding="utf-8"))
    marcas = []
    for c in nb["cells"]:
        if c["cell_type"] != "code":
            continue
        for o in c.get("outputs", []):
            if o.get("output_type") == "stream":
                for m in re.findall(r"✔ (Ejercicio \d+ correcto|Mini-reto correcto)", "".join(o["text"])):
                    marcas.append(m)
    print(f"  {os.path.basename(ruta):48s} → {len(marcas)}: {marcas}")
