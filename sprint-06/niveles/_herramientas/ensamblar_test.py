"""Ensambla y valida el test de autoevaluación (un único HTML autocontenido)."""
import json
import os
import re
import subprocess

BASE = os.path.dirname(os.path.abspath(__file__))
while not os.path.isdir(os.path.join(BASE, "Solucion")):
    BASE = os.path.dirname(BASE)
FUENTES = os.path.join(BASE, "Solucion", "niveles", "_herramientas", "fuentes")
SALIDA = os.path.join(BASE, "Solucion", "estudio_S06_test.html")

with open(os.path.join(FUENTES, "test_a.html"), encoding="utf-8") as f:
    cabecera = f.read()
with open(os.path.join(FUENTES, "test_b.js"), encoding="utf-8") as f:
    preguntas_1 = f.read()
with open(os.path.join(FUENTES, "test_c.js"), encoding="utf-8") as f:
    preguntas_2 = f.read()
with open(os.path.join(FUENTES, "test_d.html"), encoding="utf-8") as f:
    logica = f.read()

html = cabecera + preguntas_1 + preguntas_2 + logica
with open(SALIDA, "w", encoding="utf-8") as f:
    f.write(html)

print(f"Escrito: {SALIDA}")
print(f"Tamaño : {len(html) / 1024:.1f} KB · {len(html.splitlines())} líneas\n")

# ------------------------------------------------------------------ validar
print("--- VALIDACIONES DE ESTRUCTURA ---")
comp = {}
comp["un solo <!DOCTYPE"] = html.count("<!DOCTYPE") == 1
comp["un solo </html>"] = html.count("</html>") == 1
comp["<script> y </script>"] = html.count("<script>") == 1 and html.count("</script>") == 1
comp["sin recursos http(s)"] = not re.search(r'(?:src|href)\s*=\s*["\']https?://', html)
comp["sin <link>"] = "<link" not in html
comp["sin @import"] = "@import" not in html
comp["sin <script src>"] = not re.search(r"<script[^>]*\ssrc=", html)
comp["sin fetch/XHR"] = not re.search(r"\b(fetch|XMLHttpRequest)\s*\(", html)

# --------------------------------------------------- validar el banco con node
carpeta_tmp = os.path.join(FUENTES, "_tmp")
os.makedirs(carpeta_tmp, exist_ok=True)
ruta_banco = os.path.join(carpeta_tmp, "banco.js")
ruta_validador = os.path.join(carpeta_tmp, "validar.js")
ruta_js_completo = os.path.join(carpeta_tmp, "completo.js")

with open(ruta_banco, "w", encoding="utf-8") as f:
    f.write("const PREGUNTAS = [\n" + preguntas_1 + preguntas_2
            + "\nmodule.exports = PREGUNTAS;\n")

# JS completo extraído del HTML final
m = re.search(r"<script>(.*?)</script>", html, re.S)
with open(ruta_js_completo, "w", encoding="utf-8") as f:
    f.write(m.group(1))

with open(ruta_validador, "w", encoding="utf-8") as f:
    f.write(r"""
const P = require("./banco.js");
const problemas = [];
const ids = new Set();

const cuenta = { basico: 0, medio: 0, avanzado: 0 };
const temas = {};

P.forEach(function (q, i) {
  if (!q.id) problemas.push("pregunta " + (i+1) + ": sin id");
  if (ids.has(q.id)) problemas.push("id duplicado: " + q.id);
  ids.add(q.id);

  if (!["basico","medio","avanzado"].includes(q.nivel))
    problemas.push(q.id + ": nivel inválido (" + q.nivel + ")");
  else cuenta[q.nivel]++;

  if (!q.tema) problemas.push(q.id + ": sin tema");
  else temas[q.tema] = (temas[q.tema] || 0) + 1;

  if (!q.p || q.p.length < 15) problemas.push(q.id + ": enunciado demasiado corto");
  if (!Array.isArray(q.ops) || q.ops.length !== 4)
    problemas.push(q.id + ": no tiene exactamente 4 opciones");
  else {
    q.ops.forEach(function (o, j) {
      if (!o.t || o.t.length < 3) problemas.push(q.id + " opción " + j + ": texto vacío");
      if (!o.e || o.e.length < 15) problemas.push(q.id + " opción " + j + ": sin explicación");
    });
    const textos = q.ops.map(function (o) { return o.t.trim().toLowerCase(); });
    if (new Set(textos).size !== 4) problemas.push(q.id + ": opciones repetidas");
  }
  if (typeof q.c !== "number" || q.c < 0 || q.c > 3)
    problemas.push(q.id + ": índice correcto inválido (" + q.c + ")");
});

const total = P.length;
console.log("  preguntas totales: " + total);
console.log("  por nivel -> básico: " + cuenta.basico + " · medio: " + cuenta.medio +
            " · avanzado: " + cuenta.avanzado);
const nTemas = Object.keys(temas).length;
console.log("  temas cubiertos: " + nTemas);
Object.keys(temas).sort().forEach(function (t) {
  console.log("    · " + t + ": " + temas[t]);
});
const opciones = P.reduce(function (a, q) { return a + (q.ops ? q.ops.length : 0); }, 0);
console.log("  opciones totales: " + opciones);
const explicaciones = P.reduce(function (a, q) {
  return a + (q.ops ? q.ops.filter(function (o) { return o.e; }).length : 0); }, 0);
console.log("  explicaciones por opción: " + explicaciones);

if (problemas.length) {
  console.log("\n  PROBLEMAS: " + problemas.length);
  problemas.slice(0, 20).forEach(function (p) { console.log("    ! " + p); });
  process.exit(1);
} else {
  console.log("\n  el banco de preguntas es correcto");
}
""")

print()
resultado = subprocess.run(["node", ruta_validador], capture_output=True, text=True,
                           encoding="utf-8", cwd=carpeta_tmp)
print("--- VALIDACIÓN DEL BANCO DE PREGUNTAS (node) ---")
print(resultado.stdout.rstrip())
if resultado.returncode != 0:
    print(resultado.stderr.rstrip())
    comp["banco de preguntas válido"] = False
else:
    comp["banco de preguntas válido"] = True

# sintaxis del JavaScript completo de la página
sintaxis = subprocess.run(["node", "--check", ruta_js_completo],
                          capture_output=True, text=True, encoding="utf-8")
comp["JavaScript de la página sin errores de sintaxis"] = sintaxis.returncode == 0
if sintaxis.returncode != 0:
    print(sintaxis.stderr.rstrip()[:800])

# conteos en el HTML
n_basico = len(re.findall(r'nivel:"basico"', html))
n_medio = len(re.findall(r'nivel:"medio"', html))
n_avanzado = len(re.findall(r'nivel:"avanzado"', html))
comp[f"60 preguntas en el HTML ({n_basico}+{n_medio}+{n_avanzado})"] = (
    n_basico + n_medio + n_avanzado == 60)
comp["20 por nivel en el HTML"] = (n_basico, n_medio, n_avanzado) == (20, 20, 20)
comp["botón repetir examen"] = html.count("btnRepetir") >= 2
comp["revisión de respuestas"] = "btnRevisar" in html and "pintarRevision" in html
comp["puntuación sobre 10"] = "* 10 * 10" in html
comp["resultados por nivel"] = "pintarTablaNiveles" in html
comp["temas a reforzar"] = "pintarTemasDebiles" in html
comp["barra de progreso"] = "barraProg" in html
comp["contador de preguntas"] = "contador" in html
comp["selección de nivel"] = html.count('data-modo=') == 4
comp["corrección inmediata"] = "confirmarRespuesta" in html
comp["explicación de las incorrectas"] = "op.e" in html

print("\n--- RESULTADO DE LAS VALIDACIONES ---")
for nombre, ok in comp.items():
    print(f"  {'OK   ' if ok else 'FALLO'} {nombre}")

fallos = [n for n, ok in comp.items() if not ok]
print("\n" + ("TODO CORRECTO" if not fallos else f"REVISAR: {fallos}"))
