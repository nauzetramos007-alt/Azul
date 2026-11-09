"""Ensambla y valida el manual de conceptos (un único HTML autocontenido)."""
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(BASE, "Solucion")):
    BASE = os.path.dirname(BASE)
FUENTES = os.path.join(BASE, "Solucion", "niveles", "_herramientas", "fuentes")
SALIDA = os.path.join(BASE, "Solucion", "estudio_S06_conceptos.html")

PARTES = ["conceptos_p1.html", "conceptos_p2.html", "conceptos_p3.html", "conceptos_p4.html"]

trozos = []
for parte in PARTES:
    ruta = os.path.join(FUENTES, parte)
    if not os.path.exists(ruta):
        raise SystemExit(f"FALTA {ruta}")
    with open(ruta, encoding="utf-8") as f:
        trozos.append(f.read())

html = "\n".join(trozos)
with open(SALIDA, "w", encoding="utf-8") as f:
    f.write(html)

print(f"Escrito: {SALIDA}")
print(f"Tamaño : {len(html) / 1024:.1f} KB · {len(html.splitlines())} líneas\n")

print("--- VALIDACIONES ---")
comprobaciones = {}

comprobaciones["un solo <!DOCTYPE"] = html.count("<!DOCTYPE") == 1
comprobaciones["un solo </html>"] = html.count("</html>") == 1
comprobaciones["<head> y </head>"] = html.count("<head>") == 1 and html.count("</head>") == 1
comprobaciones["<body> y </body>"] = html.count("<body>") == 1 and html.count("</body>") == 1
comprobaciones["<style> y </style>"] = html.count("<style>") == 1 and html.count("</style>") == 1
comprobaciones["<script> y </script>"] = html.count("<script>") == 1 and html.count("</script>") == 1

# sin dependencias externas
externos = re.findall(r'(?:src|href)\s*=\s*["\']https?://', html)
comprobaciones["sin recursos http(s) externos"] = len(externos) == 0
comprobaciones["sin <link> (CSS externo)"] = "<link" not in html
comprobaciones["sin @import"] = "@import" not in html
comprobaciones["sin <script src>"] = not re.search(r"<script[^>]*\ssrc=", html)
comprobaciones["sin url() externa en CSS"] = not re.search(r"url\(\s*['\"]?https?:", html)

# estructura
temas = len(re.findall(r'<section class="tema" id="t\d\d"', html))
conceptos = html.count('<details class="concepto"')
# los niveles solo existen en los 9 temas (las 2 secciones especiales no los llevan)
niveles_temas = len(re.findall(r'class="nivel basico"', html))
medio_temas = len(re.findall(r'class="nivel medio"', html))
avanzado_temas = len(re.findall(r'class="nivel avanzado"', html))
conceptos_temas = len(re.findall(r'<details class="concepto" id="c\d+"', html))
ids = re.findall(r'<details class="concepto" id="(c\d+)"', html)
anclas = re.findall(r'<a href="#(c\d+)"', html)

comprobaciones["9 secciones de tema"] = temas == 9
comprobaciones[f"conceptos en los temas: {conceptos_temas} (≥36)"] = conceptos_temas >= 36
comprobaciones["todos los conceptos con nivel básico"] = niveles_temas == conceptos_temas
comprobaciones["todos los conceptos con nivel medio"] = medio_temas == conceptos_temas
comprobaciones["todos los conceptos con nivel avanzado"] = avanzado_temas == conceptos_temas
comprobaciones["todas las anclas del índice existen"] = all(a in ids for a in anclas)
comprobaciones["sin ids duplicados"] = len(set(ids)) == len(ids)

# código y resultados
comprobaciones["bloques <pre>"] = html.count("<pre>") > 40
comprobaciones["bloques de resultado"] = html.count('class="salida"') > 30
comprobaciones["fórmulas"] = html.count('class="formula"') >= 6
comprobaciones["glosario con ≥ 35 términos"] = html.count("#listaGlosario") >= 1 and html.count('<dt>') >= 35

# equilibrio de etiquetas clave
for etiqueta in ["details", "section", "table", "pre"]:
    abre = len(re.findall(rf"<{etiqueta}[\s>]", html))
    cierra = html.count(f"</{etiqueta}>")
    comprobaciones[f"<{etiqueta}> equilibrado ({abre}/{cierra})"] = abre == cierra

for nombre, ok in comprobaciones.items():
    print(f"  {'OK   ' if ok else 'FALLO'} {nombre}")

print(f"\n--- CONTENIDO ---")
print(f"  temas: {temas} · conceptos con niveles: {conceptos_temas} "
      f"(+2 secciones especiales = {conceptos})")
print(f"  niveles: {niveles_temas} básicos / {medio_temas} medios / {avanzado_temas} avanzados")
print(f"  bloques de código: {html.count('<pre>')} · "
      f"bloques de resultado: {html.count('class=' + chr(34) + 'salida' + chr(34))}")
print(f"  fórmulas: {html.count('class=' + chr(34) + 'formula' + chr(34))} · "
      f"términos del glosario: {html.count('<dt>')}")
print(f"  tamaño: {len(html)/1024:.1f} KB")

fallos = [n for n, ok in comprobaciones.items() if not ok]
print("\n" + ("TODO CORRECTO" if not fallos else f"REVISAR: {fallos}"))
