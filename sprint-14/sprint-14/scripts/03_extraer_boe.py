#!/usr/bin/env python3
"""03_extraer_boe.py · Reales decretos del BOE (normativa y módulos)

Lee los reales decretos de establecimiento descargados desde las fichas de
TodoFP y extrae:

  * la referencia de la norma (identificador BOE, título y fecha de la norma),
  * la duración total del ciclo,
  * la relación oficial de módulos profesionales (código + denominación),
  * la duración de cada módulo cuando el decreto la permite emparejar sin
    ambigüedad (se empareja por orden solo si el número de duraciones coincide
    exactamente con el de módulos; si no, queda vacío y se documenta).

A diferencia de otras fuentes, aquí el código de módulo es OFICIAL: es el que
la norma publica en su artículo de módulos profesionales.

Salida:
  datos/procesados/boe_normas.csv
  datos/procesados/boe_modulos.csv
"""
from __future__ import annotations

import csv
import glob
import html as H
import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
BOE = RAIZ / "datos" / "original" / "boe_html"
TODOFP = RAIZ / "datos" / "original" / "todofp_html"
PROCESADOS = RAIZ / "datos" / "procesados"

RE_MODULO = re.compile(r"^(\d{4})\.\s*(.+)$")
RE_DURACION = re.compile(r"^Duraci[oó]n:\s*([\d.]+)\s*horas?\.?$", re.I)
RE_DURACION_CICLO = re.compile(r"^Duraci[oó]n:\s*([\d.]+)\s*horas?\.?$", re.I)
RE_BOE_ID = re.compile(r"(BOE-[AB]-\d{4}-\d+)")
RE_TITULO_NORMA = re.compile(
    r"Real Decreto \d+/\d{4}, de .+?, por el que se (?:establece|fijan?|regulan?)", re.I)


def lineas_de(f: Path) -> list[str]:
    raw = f.read_bytes().decode("utf-8", "replace")
    t = re.sub(r"(?s)<script.*?</script>", " ", raw)
    t = re.sub(r"(?s)<style.*?</style>", " ", t)
    t = re.sub(r"</(p|div|li|h1|h2|h3|h4|tr|td|th|br)>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return [" ".join(l.split()) for l in H.unescape(t).splitlines() if " ".join(l.split())]


def parsear_norma(raw: str, L: list[str]) -> dict:
    d: dict = {}
    m = RE_BOE_ID.search(raw[:4000])
    d["id_boe"] = m.group(1) if m else ""
    # Título de la norma: primera línea del documento que empiece por "Real Decreto"
    titulo = next((l for l in L[:80] if re.match(r"^Real Decreto \d+/\d{4}, de ", l)), "")
    d["titulo_norma"] = titulo
    m = re.search(r"(\d+)\s+de\s+(\w+)\s+de\s+(\d{4})", titulo)
    d["fecha_norma"] = f"{m.group(3)}" if m else ""
    # Duración total del ciclo: la primera "Duración: N horas"
    dur = next((RE_DURACION_CICLO.match(l) for l in L if RE_DURACION_CICLO.match(l)), None)
    d["duracion_total_horas"] = int(dur.group(1).replace(".", "")) if dur else None
    # Competencia general (texto del artículo 4)
    comp = ""
    for i, l in enumerate(L):
        if re.match(r"^Art[ií]culo 4\.\s*Competencia general", l) or \
           re.match(r"^Art[ií]culo 3\.\s*Competencia general", l):
            partes = []
            for x in L[i + 1: i + 12]:
                if re.match(r"^Art[ií]culo ", x) or x.startswith("ANEXO"):
                    break
                partes.append(x)
            comp = " ".join(partes)
            break
    d["competencia_general_boe"] = comp
    return d


def modulos_del_articulo(L: list[str]) -> list[dict]:
    """Módulos listados en el artículo «Módulos profesionales» (lista oficial).

    Se admiten varias formas de encabezado que usan los reales decretos:
    «Artículo 10. Módulos profesionales.», «Artículo 6. Módulos profesionales»,
    «Artículo 8. Módulos del ciclo formativo.»…
    """
    inicio = None
    for i, l in enumerate(L):
        if re.match(r"^Art[ií]culo \d+\.\s*M[oó]dulos\b", l):
            inicio = i
            break
    if inicio is None:
        return []
    mods = []
    for l in L[inicio + 1: inicio + 200]:
        if re.match(r"^Art[ií]culo \d+\.", l) or l.startswith("ANEXO"):
            break
        m = RE_MODULO.match(l)
        if m:
            mods.append({"codigo": m.group(1), "denominacion": m.group(2).strip(" .")})
    return mods


def duraciones_anexo(L: list[str]) -> list[int]:
    """Duraciones que el Anexo I publica, en orden, para cada módulo."""
    ini = next((i for i, l in enumerate(L) if l.startswith("ANEXO I")), 0)
    fin = next((i for i, l in enumerate(L) if l.startswith("ANEXO II")), len(L))
    durs = []
    for l in L[ini:fin]:
        m = RE_DURACION.match(l)
        if m:
            durs.append(int(m.group(1).replace(".", "")))
    return durs


def main() -> int:
    fichas = sorted(glob.glob(str(BOE / "*.bin")))
    if not fichas:
        print("No hay ficheros .bin en datos/original/boe_html. Ejecuta antes descargar_datos.py")
        return 1

    # Mapa url -> ficha TodoFP para poder relacionar la norma con el título
    relaciones = []
    for f in sorted(TODOFP.glob("que-estudiar__familias-profesionales__*.html")):
        raw = f.read_text(encoding="utf-8", errors="replace")
        m = re.search(r'<a[^>]+href="([^"]*boe\.es[^"]*)"[^>]*>\s*Real Decreto\s*</a>', raw)
        if m:
            relaciones.append((m.group(1).strip(), f.name))

    normas = []
    modulos = []
    for f in fichas:
        fpath = Path(f)
        raw = fpath.read_bytes().decode("utf-8", "replace")
        L = lineas_de(fpath)
        d = parsear_norma(raw, L)
        mods = modulos_del_articulo(L)
        durs = duraciones_anexo(L)
        # Solo se asignan horas por módulo cuando la correspondencia es inequívoca
        asignable = len(durs) == len(mods) and len(mods) > 0
        if asignable:
            for m, h in zip(mods, durs):
                m["horas"] = h
        else:
            for m in mods:
                m["horas"] = None
        d["num_modulos_boe"] = len(mods)
        d["duraciones_en_anexo"] = len(durs)
        d["horas_por_modulo_asignables"] = int(asignable)
        d["fichero_origen"] = Path(f).name
        normas.append(d)
        for k, m in enumerate(mods, 1):
            modulos.append({"fichero_origen": Path(f).name, "id_boe": d["id_boe"],
                            "orden": k, "codigo": m["codigo"],
                            "denominacion": m["denominacion"],
                            "horas_modulo": m["horas"] if m["horas"] is not None else ""})

    def escribir(nombre: str, filas: list[dict]) -> None:
        if not filas:
            return
        with (PROCESADOS / nombre).open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0].keys()))
            w.writeheader()
            w.writerows(filas)

    escribir("boe_normas.csv", normas)
    escribir("boe_modulos.csv", modulos)

    resumen = {
        "normas_procesadas": len(normas),
        "normas_con_id_boe": sum(1 for n in normas if n["id_boe"]),
        "normas_con_duracion": sum(1 for n in normas if n["duracion_total_horas"]),
        "normas_con_modulos": sum(1 for n in normas if n["num_modulos_boe"] > 0),
        "normas_con_horas_por_modulo": sum(1 for n in normas if n["horas_por_modulo_asignables"]),
        "modulos_extraidos": len(modulos),
        "modulos_con_horas": sum(1 for m in modulos if m["horas_modulo"] != ""),
    }
    (PROCESADOS / "boe_resumen.json").write_text(
        json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resumen, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
