# -*- coding: utf-8 -*-
"""
Ejecuta `reto_vale_la_pena.ipynb` de arriba abajo (como «Reiniciar y ejecutar todo»)
y guarda el cuaderno con las salidas y las gráficas visibles.

Se ejecuta desde la carpeta de la entrega (`Solucion_010`), así que el cuaderno
encuentra `data/reservas_turisdata.csv` y deja aquí `curvas_aprendizaje.png`,
`mlp_final.keras` y las tablas de `resultados/`.

Uso:  python _ejecutar_reto.py
"""
import asyncio
import os
import sys
import time

import nbformat
from nbclient import NotebookClient

if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # carpeta Solucion_010
CUADERNO = os.path.join(AQUI, "reto_vale_la_pena.ipynb")

nb = nbformat.read(CUADERNO, as_version=4)
cliente = NotebookClient(
    nb,
    timeout=1800,
    kernel_name="python3",
    resources={"metadata": {"path": AQUI}},
    allow_errors=False,          # si una celda falla, el script se para: no se tapan errores
    record_timing=True,
)

t0 = time.time()
cliente.execute()
print(f"Cuaderno ejecutado en {time.time() - t0:.0f} s")

nbformat.write(nb, CUADERNO)

errores = [o for c in nb.cells if c.cell_type == "code"
           for o in c.get("outputs", []) if o.get("output_type") == "error"]
print(f"Celdas de código: {sum(1 for c in nb.cells if c.cell_type == 'code')} · errores: {len(errores)}")
for e in errores:
    print("  ", e.get("ename"), e.get("evalue"))
