#!/usr/bin/env python3
"""01_extraer_catalogo.py · Catálogo oficial de ofertas de FP (Grados D y E)

Extrae el inventario OFICIAL de títulos de los PDF publicados por la API del
Catálogo Nacional de Ofertas de FP (MEFPD). Usa los marcadores (bookmarks) del
PDF para asignar a cada título su familia profesional, y conserva el orden y las
repeticiones del original (un mismo título puede aparecer en dos familias).

Salida: datos/procesados/catalogo_oficial_registros.csv
        datos/procesados/catalogo_oficial_incidencias.csv

No inventa nada: la denominación se transcribe tal cual (se informa aparte de
las grafías anómalas del PDF, p. ej. «Mecanizado_loe»).
"""
from __future__ import annotations

import csv
import json
import re
import unicodedata
from pathlib import Path

import fitz  # PyMuPDF

RAIZ = Path(__file__).resolve().parents[1]
ORIGINAL = RAIZ / "datos" / "original" / "catalogo_oficial"
PROCESADOS = RAIZ / "datos" / "procesados"
PROCESADOS.mkdir(parents=True, exist_ok=True)

PDF_D = ORIGINAL / "catalogo-grados-d.pdf"
PDF_E = ORIGINAL / "catalogo-grados-e.pdf"

# Códigos válidos del catálogo. La tercera cifra es el nivel:
#   Grado D · 121 (nivel 1, básico) · 122 (nivel 2, medio) · 123 (nivel 3, superior)
#   Grado E · 124 (nivel 3) · 125 (nivel 2)
# Se usa para no confundir un código de título con otros números de 8 cifras
# (NIPO, código de página, etc.).
RE_CODIGO_D = re.compile(r"^12[123]\d{5}$")
RE_CODIGO_E = re.compile(r"^12[45]\d{5}$")

# Palabras con las que arranca la columna «Observaciones» del PDF
INICIO_OBSERVACION = re.compile(
    r"^(Oferta tambi\u00e9n|Tambi\u00e9n incluida|incluida en la siguiente familia|"
    r"Equivalente|V\u00e9ase|Ver |No confundir|Pendiente)", re.I)

FIN_DE_LINEA = {"todofp.es", "Observaciones", "Denominación", "Código"}
RE_PIE = re.compile(r"^(Catálogo de Grados [DE]|\d{1,3})$")


def normalizar(t: str) -> str:
    t = unicodedata.normalize("NFKD", str(t))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t.lower()).split())


def es_pie(linea: str) -> bool:
    return bool(RE_PIE.match(linea)) or linea in FIN_DE_LINEA


def familias_del_pdf(doc: fitz.Document) -> list[tuple[str, int, int]]:
    """Devuelve [(familia, pagina_inicio_1based, pagina_fin_1based)] desde el índice."""
    entradas = [(t, p) for lvl, t, p in doc.get_toc() if lvl == 1]
    familias = []
    for i, (titulo, pagina) in enumerate(entradas):
        if titulo in ("Portada", "Introducción", "Características"):
            continue
        fin = entradas[i + 1][1] - 1 if i + 1 < len(entradas) else doc.page_count
        familias.append((titulo, pagina, fin))
    return familias


def extraer_pagina(texto: str, familia: str, nivel_pagina: str | None,
                   grado: str, re_codigo: re.Pattern) -> tuple[list[dict], str | None]:
    lineas = [l.strip() for l in texto.splitlines()]
    registros: list[dict] = []
    i = 0
    while i < len(lineas):
        linea = lineas[i]
        # cabecera « / Nivel 2» que fija el nivel de la tabla de esta página
        m_nivel = re.search(r"/\s*Nivel\s*([123])", linea)
        if m_nivel:
            nivel_pagina = m_nivel.group(1)
        if re_codigo.match(linea):
            codigo = linea
            partes: list[str] = []
            observaciones: list[str] = []
            j = i + 1
            en_obs = False
            while j < len(lineas) and not re_codigo.match(lineas[j]):
                if es_pie(lineas[j]) or not lineas[j]:
                    j += 1
                    continue
                if not en_obs and INICIO_OBSERVACION.match(lineas[j]):
                    en_obs = True
                (observaciones if en_obs else partes).append(lineas[j])
                j += 1
            registros.append({
                "grado": grado,
                "nivel": nivel_pagina or "",
                "familia_catalogo": familia,
                "codigo_oficial": codigo,
                "denominacion_catalogo": " ".join(partes).strip(),
                "observaciones_catalogo": " ".join(observaciones).strip(),
            })
            i = j
            continue
        i += 1
    return registros, nivel_pagina


def procesar_pdf(ruta: Path, grado: str, re_codigo: re.Pattern) -> list[dict]:
    doc = fitz.open(ruta)
    todos: list[dict] = []
    familias = familias_del_pdf(doc)
    # Solo se recorren las páginas que contienen tablas de títulos (las que van
    # desde la primera familia hasta el final). Las páginas de portada,
    # introducción y características no llevan códigos de título.
    primera_pagina = min(p for _, p, _ in familias) if familias else 1
    for familia, ini, fin in familias:
        nivel_pagina = None
        for n in range(max(ini - 1, primera_pagina - 1), min(fin, doc.page_count)):
            regs, nivel_pagina = extraer_pagina(doc[n].get_text(), familia, nivel_pagina,
                                                grado, re_codigo)
            for r in regs:
                r["pagina_pdf"] = n + 1
            todos.extend(regs)
    doc.close()
    return todos


def main() -> int:
    registros = procesar_pdf(PDF_D, "D", RE_CODIGO_D) + procesar_pdf(PDF_E, "E", RE_CODIGO_E)

    # Incidencias de calidad del propio PDF (no se corrige: se documenta)
    incidencias = []
    for r in registros:
        den = r["denominacion_catalogo"]
        if re.search(r"_(loe|fpb)\b|\bfpb\b", den, re.I):
            incidencias.append({**r, "tipo": "grafemacion_anomala",
                                "detalle": "la denominación del PDF lleva una etiqueta interna"})
        if not den:
            incidencias.append({**r, "tipo": "denominacion_vacia", "detalle": "sin texto"})

    csv_reg = PROCESADOS / "catalogo_oficial_registros.csv"
    with csv_reg.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["grado", "nivel", "familia_catalogo", "codigo_oficial",
                                          "denominacion_catalogo", "observaciones_catalogo",
                                          "pagina_pdf"])
        w.writeheader()
        w.writerows(registros)

    csv_inc = PROCESADOS / "catalogo_oficial_incidencias.csv"
    campos = ["tipo", "detalle", "grado", "nivel", "familia_catalogo", "codigo_oficial",
              "denominacion_catalogo", "pagina_pdf"]
    with csv_inc.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        for inc in incidencias:
            w.writerow({k: inc.get(k, "") for k in campos})

    # Resumen
    codigos_d = {r["codigo_oficial"] for r in registros if r["grado"] == "D"}
    codigos_e = {r["codigo_oficial"] for r in registros if r["grado"] == "E"}
    familias = sorted({r["familia_catalogo"] for r in registros})
    resumen = {
        "filas_extraidas": len(registros),
        "titulos_unicos_D": len(codigos_d),
        "titulos_unicos_E": len(codigos_e),
        "titulos_unicos_total": len(codigos_d | codigos_e),
        "familias": len(familias),
        "repeticiones_misma_titulo_varias_familias": len(registros) - len(codigos_d | codigos_e),
        "por_nivel": {},
    }
    for r in registros:
        k = f"{r['grado']}-N{r['nivel']}"
        resumen["por_nivel"][k] = resumen["por_nivel"].get(k, 0) + 1

    (PROCESADOS / "catalogo_oficial_resumen.json").write_text(
        json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(resumen, ensure_ascii=False, indent=2))
    print(f"\nGuardado: {csv_reg}")
    print(f"Guardado: {csv_inc}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
