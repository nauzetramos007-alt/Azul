"""Verificación final de todos los entregables del Sprint S06."""
import os
import nbformat

BASE = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(BASE, "Solucion")):
    BASE = os.path.dirname(BASE)
    if BASE in ("", os.path.dirname(BASE)):
        raise RuntimeError("No encuentro la carpeta Solucion")
SOL = os.path.join(BASE, "Solucion")

print("=" * 70)
print("VERIFICACIÓN FINAL · SPRINT S06 · EQUIPO AZUL")
print("=" * 70)

print("\n--- 1. CUADERNOS ---")
for nombre, ruta in [("reto_S06", os.path.join(SOL, "reto_S06.ipynb")),
                     ("cuaderno_3niveles", os.path.join(SOL, "niveles", "cuaderno_3niveles.ipynb"))]:
    nb = nbformat.read(ruta, as_version=4)
    nbformat.validate(nb)
    celdas = [x for x in nb.cells if x.cell_type == "code"]
    ejecutadas = sum(1 for x in celdas if x.execution_count)
    errores = sum(1 for x in celdas for o in x.outputs if o.output_type == "error")
    print(f"  {nombre:20s} celdas={len(nb.cells):4d}  codigo={len(celdas):4d}  "
          f"ejecutadas={ejecutadas:4d}  errores={errores}")

print("\n--- 2. ENTREGABLES OFICIALES ---")
obligatorios = ["reto_S06.ipynb", "informe_calidad.md", "README.md",
                "autoevaluacion_nauzet.md", "autoevaluacion_juanjo.md",
                os.path.join("datos", "reservas_sucio.csv")]
for fichero in obligatorios:
    ruta = os.path.join(SOL, fichero)
    if os.path.exists(ruta):
        print(f"  OK   {fichero:32s} {os.path.getsize(ruta):>8d} bytes")
    else:
        print(f"  FALTA {fichero}")

print("\n--- 3. MATERIAL EN TRES NIVELES ---")
carpeta = os.path.join(SOL, "niveles")
documentos = sorted(f for f in os.listdir(carpeta) if f.endswith(".md"))
for documento in documentos:
    ruta = os.path.join(carpeta, documento)
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    niveles = sum(1 for n in ["NIVEL BÁSICO", "NIVEL MEDIO", "NIVEL AVANZADO"]
                  if n in texto)
    ejercicios = texto.count("**Ejercicio ")
    soluciones = texto.count("### Solución ")
    resumen = "Resumen de los conceptos" in texto or "Resumen del Tema" in texto
    print(f"  {documento:38s} niveles={niveles}/3  ejercicios={ejercicios:2d}  "
          f"soluciones={soluciones:2d}  resumen={'sí' if resumen else 'NO'}")

print("\n--- 4. COHERENCIA DE CIFRAS CLAVE ---")
with open(os.path.join(SOL, "informe_calidad.md"), encoding="utf-8") as f:
    informe = f.read()
comprobaciones = {
    "705 filas con defecto (45,6 %)": "705" in informe and "45,6" in informe,
    "10 defectos en la tabla": informe.count("| 10 |") >= 1,
    "7 preguntas al cliente": informe.count("| 7 |") >= 1,
    "AUC 0,758 ± 0,025": "0,758" in informe and "0,025" in informe,
    "modelo tonto 0,500": "0,500" in informe,
    "revisión con la rúbrica rellena": "Revisión con la rúbrica" in informe
                                        and "**4**" in informe,
    "no queda ningún '⏳ Pendiente'": "⏳" not in informe,
}
for nombre, cumple in comprobaciones.items():
    print(f"  {'OK   ' if cumple else 'REVISAR'} {nombre}")

print("\n--- 5. AUTOEALUACIONES ---")
for persona in ["nauzet", "juanjo"]:
    ruta = os.path.join(SOL, f"autoevaluacion_{persona}.md")
    with open(ruta, encoding="utf-8") as f:
        texto = f.read()
    pendientes = texto.count("……")
    print(f"  autoevaluacion_{persona}.md: {pendientes} campos personales para completar "
          f"(a propósito)")

print("\n" + "=" * 70)
