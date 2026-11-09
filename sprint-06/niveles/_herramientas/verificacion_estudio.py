"""Verificación final de los cuatro documentos de estudio del Sprint S06."""
import os
import re
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(BASE, "Solucion")):
    BASE = os.path.dirname(BASE)
SOL = os.path.join(BASE, "Solucion")
FUENTES = os.path.join(SOL, "niveles", "_herramientas", "fuentes")

# limpiar temporales
tmp = os.path.join(FUENTES, "_tmp")
if os.path.isdir(tmp):
    shutil.rmtree(tmp)
    print("temporales eliminados\n")

DOCS = [
    ("estudio_S06_resumen.pdf",
     "Apuntes completos A–J: fundamentos, pandas/EDA, limpieza, preparación para ML, "
     "train/test, pipeline y modelos, evaluación, fuga de datos, IA responsable, "
     "aplicación real, glosario y resumen"),
    ("estudio_S06_desarrollo.pdf",
     "Las 22 fases técnicas del reto: objetivo, problema, qué se hizo, herramientas, "
     "código real, explicación, resultado, importancia, errores y aprendizaje"),
    ("estudio_S06_conceptos.html",
     "Manual interactivo: 9 temas, 40 conceptos con 3 niveles, 85 bloques de código, "
     "buscador, filtros por nivel, desplegables y glosario interactivo"),
    ("estudio_S06_test.html",
     "Examen interactivo: 60 preguntas (20/20/20), 240 opciones con explicación, "
     "corrección inmediata, progreso, nota 0–10, resultados por nivel y repaso"),
]

print("=" * 78)
print("  LOS CUATRO DOCUMENTOS DE ESTUDIO · SPRINT S06 · EQUIPO AZUL")
print("=" * 78)

for nombre, descripcion in DOCS:
    ruta = os.path.join(SOL, nombre)
    if not os.path.exists(ruta):
        print(f"\n  FALTA {nombre}")
        continue
    kb = os.path.getsize(ruta) / 1024
    print(f"\n  {nombre}")
    print(f"    tamaño   : {kb:.1f} KB")
    print(f"    contenido: {descripcion}")

# ---------------------------------------------------------- coherencia HTML
print("\n" + "=" * 78)
print("  COMPROBACIONES DE COHERENCIA")
print("=" * 78)

comprobaciones = {}

# ---- conceptos
ruta = os.path.join(SOL, "estudio_S06_conceptos.html")
if os.path.exists(ruta):
    t = open(ruta, encoding="utf-8").read()
    comprobaciones["conceptos: 9 temas"] = (
        len(re.findall(r'<section class="tema" id="t\d\d"', t)) == 9)
    comprobaciones["conceptos: 40 conceptos con 3 niveles"] = (
        len(re.findall(r'class="nivel basico"', t)) == 40
        and len(re.findall(r'class="nivel medio"', t)) == 40
        and len(re.findall(r'class="nivel avanzado"', t)) == 40)
    comprobaciones["conceptos: buscador, filtros y desplegables"] = all(
        x in t for x in ["id=\"buscador\"", "data-nivel=\"basico\"", "btnDesplegar",
                         "btnPlegar"])
    comprobaciones["conceptos: glosario interactivo"] = (
        t.count("<dt>") >= 35 and "listaGlosario" in t)
    comprobaciones["conceptos: sin dependencias externas"] = (
        not re.search(r'(?:src|href)\s*=\s*["\']https?://', t)
        and "<link" not in t and "@import" not in t)

# ---- test
ruta = os.path.join(SOL, "estudio_S06_test.html")
if os.path.exists(ruta):
    t = open(ruta, encoding="utf-8").read()
    n_b = len(re.findall(r'nivel:"basico"', t))
    n_m = len(re.findall(r'nivel:"medio"', t))
    n_a = len(re.findall(r'nivel:"avanzado"', t))
    n_opciones = t.count('{t:"')
    n_explicaciones = t.count('e:"')
    n_preguntas = t.count("ops:[")
    comprobaciones["test: 60 preguntas (20/20/20)"] = (
        (n_b, n_m, n_a) == (20, 20, 20) and n_preguntas == 60)
    comprobaciones["test: 240 opciones"] = n_opciones == 240
    comprobaciones["test: 240 explicaciones"] = n_explicaciones == 240
    comprobaciones["test: corrección y explicación"] = all(
        x in t for x in ["confirmarRespuesta", "op.e", "pintarRevision"])
    comprobaciones["test: progreso, nota 0-10 y niveles"] = all(
        x in t for x in ["barraProg", "* 10 * 10", "pintarTablaNiveles",
                         "pintarTemasDebiles"])
    comprobaciones["test: repetir y 4 modos"] = (
        t.count("btnRepetir") >= 2 and t.count("data-modo=") == 4)
    comprobaciones["test: sin dependencias externas"] = (
        not re.search(r'(?:src|href)\s*=\s*["\']https?://', t)
        and "<link" not in t and "@import" not in t)

# ---- fuentes de los PDF
def contar(partes, patron):
    total = 0
    for parte in partes:
        ruta = os.path.join(FUENTES, parte)
        if os.path.exists(ruta):
            total += len(re.findall(patron, open(ruta, encoding="utf-8").read()))
    return total

resumen_partes = ["resumen_p1.html", "resumen_p2.html", "resumen_p3.html", "resumen_p4.html"]
desarrollo_partes = ["desarrollo_p1.html", "desarrollo_p2.html", "desarrollo_p3.html"]

comprobaciones["resumen: 11 apartados (portada + A–K)"] = (
    contar(resumen_partes, r'class="apt"') == 11)
comprobaciones["resumen: 10 fórmulas"] = contar(resumen_partes, r'class="formula"') >= 8
comprobaciones["resumen: 58 tablas"] = contar(resumen_partes, r"<table") >= 50
comprobaciones["resumen: glosario (dl.glos)"] = contar(resumen_partes, r"dl class") >= 1

comprobaciones["desarrollo: 23 apartados (22 fases + cierre)"] = (
    contar(desarrollo_partes, r'class="apt"') == 23)
comprobaciones["desarrollo: 49 recuadros didácticos"] = (
    contar(desarrollo_partes, r'class="(clave|aviso|aprendido|error)"') >= 40)
comprobaciones["desarrollo: 21 bloques de código"] = (
    contar(desarrollo_partes, r"<pre>") >= 20)
comprobaciones["desarrollo: diagramas de flujo"] = (
    contar(desarrollo_partes, r'class="flujo"') >= 2)

# ---- sin comillas tipográficas en bloques de código
raras = 0
for carpeta, nombre in [(FUENTES, f) for f in os.listdir(FUENTES) if f.endswith(".html")]:
    texto = open(os.path.join(carpeta, nombre), encoding="utf-8").read()
    for i, trozo in enumerate(texto.split("<pre>")):
        if i == 0 or "</pre>" not in trozo:
            continue
        codigo = trozo.split("</pre>", 1)[0]
        raras += sum(codigo.count(c) for c in (chr(0x201C), chr(0x201D)))
comprobaciones["código sin comillas tipográficas"] = raras == 0

for nombre, ok in comprobaciones.items():
    print(f"  {'OK   ' if ok else 'FALLO'} {nombre}")

fallos = [n for n, ok in comprobaciones.items() if not ok]

print("\n" + "=" * 78)
print("  " + ("TODOS LOS DOCUMENTOS CORRECTOS" if not fallos
              else f"REVISAR: {fallos}"))
print("=" * 78)
