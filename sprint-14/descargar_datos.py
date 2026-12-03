#!/usr/bin/env python3
"""descargar_datos.py · Asistente de FP (IFCD107 · Sprint 14)

Descarga y conserva los datos ORIGINALES de las fuentes oficiales de Formación
Profesional (Grados D y E) sin modificarlos. Todo queda en `sprint-14/sprint-14/datos/original/`.

Fuentes oficiales:
  F1 · catálogo-grados-d.pdf, catalogo-grados-e.pdf y catalogo-familias.pdf
       API del Catálogo Nacional de Ofertas de FP (MEFPD, edición 2026).
       https://wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/
  F2 · Fichas de cada título publicadas en TodoFP (MEFPD).
       Índices: /que-estudiar/grados-d/{fp-grado-basico,grado-medio,grado-superior}.html
                /que-estudiar/grados-e/curso-especializacion.html
                /que-estudiar/antiguos-titulos.html          (títulos LOGSE, históricos)
       Ficha:   /que-estudiar/familias-profesionales/<familia>/<titulo>.html
  F3 · Reales decretos (BOE) de establecimiento de cada título, enlazados desde F2.

El script es reanudable: si un fichero ya está descargado y no está vacío, no se
vuelve a pedir (así la auditoría se puede repetir sin castigar al servidor).

Uso (desde la raíz del repositorio):
    python sprint-14/sprint-14/descargar_datos.py               # descarga lo que falte
    python sprint-14/sprint-14/descargar_datos.py --refrescar   # vuelve a descargar todo
"""
from __future__ import annotations

import argparse
import html as H
import json
import re
import ssl
import time
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
DATOS = RAIZ / "datos" / "original"
DIR_CATALOGO = DATOS / "catalogo_oficial"
DIR_TODOFP = DATOS / "todofp_html"
DIR_BOE = DATOS / "boe_html"
for d in (DIR_CATALOGO, DIR_TODOFP, DIR_BOE):
    d.mkdir(parents=True, exist_ok=True)

TODOFP = "https://www.todofp.es"
API = "https://wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos"
UA = "IFCD107-AsistenteFP/1.0 (auditoria academica del catalogo de FP; uso educativo)"
PAUSA = 0.35

# Páginas índice que enumeran todos los títulos por grado
INDICES = {
    "grado_basico": "/que-estudiar/grados-d/fp-grado-basico.html",
    "grado_medio": "/que-estudiar/grados-d/grado-medio.html",
    "grado_superior": "/que-estudiar/grados-d/grado-superior.html",
    "especializacion": "/que-estudiar/grados-e/curso-especializacion.html",
    "logse": "/que-estudiar/antiguos-titulos.html",
}

# Fichas LOGSE concretas: son títulos que TodoFP sigue publicando y que en el
# catálogo oficial de grados D aparecen con código antiguo (XXX19XX). Se
# descargan para poder verificar su denominación, pero NO se incorporan como
# ofertas nuevas (decisión de alcance: primero los títulos vigentes LOE).
FICHAS_LOGSE = [
    "/que-estudiar/logse/fabricacion-mecanica/joyeria.html",
    "/que-estudiar/logse/fabricacion-mecanica/optica-anteojeria.html",
    "/que-estudiar/logse/sanidad/cuidados-auxiliares-enfermeria.html",
    "/que-estudiar/logse/sanidad/dietetica.html",
    "/que-estudiar/logse/mantenimiento-servicios-produccion/prevencion-riesgos-profesionales.html",
]
CATALOGOS = {
    "catalogo-grados-d.pdf": f"{API}/catalogo-grados-d.pdf",
    "catalogo-grados-e.pdf": f"{API}/catalogo-grados-e.pdf",
    "catalogo-familias.pdf": f"{API}/catalogo-familias.pdf",
}

_CTX = ssl.create_default_context()
_CTX.check_hostname = False
_CTX.verify_mode = ssl.CERT_NONE


def _get(url: str, timeout: int = 90) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout, context=_CTX) as r:
        return r.read()


def descargar(destino: Path, url: str, refrescar: bool = False) -> bool:
    """Descarga `url` en `destino` si aún no existe. Devuelve True si descargó."""
    if not refrescar and destino.exists() and destino.stat().st_size > 800:
        return False
    try:
        datos = _get(url)
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as e:
        print(f"    ERROR {url} -> {type(e).__name__}: {e}")
        return False
    destino.write_bytes(datos)
    time.sleep(PAUSA)
    return True


def nombre_cache(ruta: str) -> str:
    """Convierte una ruta de TodoFP en un nombre de fichero estable."""
    limpio = ruta.strip("/").replace("/", "__")
    return limpio if limpio.endswith(".html") else limpio + ".html"


def urls_de_indices() -> list[str]:
    """Lee las páginas índice y devuelve todas las rutas de ficha de título."""
    rutas: list[str] = []
    vistos: set[str] = set()
    for clave, ruta in INDICES.items():
        fichero = DIR_TODOFP / nombre_cache(ruta)
        if not descargar(fichero, TODOFP + ruta):
            if not fichero.exists():
                print(f"  aviso: no se pudo leer el índice {clave}")
                continue
        html = fichero.read_text(encoding="utf-8", errors="replace")
        pares = re.findall(r'<a[^>]*id="tit-[a-z0-9\-]+"[^>]*href="([^"]+)"', html)
        for href in pares:
            if href not in vistos:
                vistos.add(href)
                rutas.append(href)
        print(f"  índice {clave:18s} -> {len(pares):3d} títulos")
    for href in FICHAS_LOGSE:
        if href not in vistos:
            vistos.add(href)
            rutas.append(href)
    print(f"  fichas LOGSE añadidas: {len(FICHAS_LOGSE)}")
    return rutas


def enlaces_boe(html: str) -> list[str]:
    """Extrae de una ficha TodoFP los enlaces al BOE (real decreto y currículo)."""
    encontrados: list[str] = []
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', html, re.S):
        href = m.group(1).strip()
        texto = " ".join(H.unescape(re.sub(r"<[^>]+>", " ", m.group(2))).split())
        if "boe.es" in href and texto in ("Real Decreto", "Modificación Real Decreto", "Currículo Ministerio"):
            if href not in encontrados:
                encontrados.append(href)
    return encontrados


def main() -> int:
    ap = argparse.ArgumentParser(description="Descarga los datos oficiales de FP (Grados D y E).")
    ap.add_argument("--refrescar", action="store_true", help="vuelve a descargar aunque exista")
    args = ap.parse_args()

    print("1 · Catálogos oficiales en PDF (API del Catálogo Nacional de Ofertas)")
    for nombre, url in CATALOGOS.items():
        nuevo = descargar(DIR_CATALOGO / nombre, url, args.refrescar)
        print(f"   {'descargado' if nuevo else 'ya estaba'} · {nombre}")

    print("\n2 · Páginas índice de TodoFP")
    rutas = urls_de_indices()
    print(f"   títulos distintos a descargar: {len(rutas)}")

    print("\n3 · Fichas individuales de cada título (TodoFP)")
    fallos = 0
    for i, ruta in enumerate(rutas, 1):
        fichero = DIR_TODOFP / nombre_cache(ruta)
        if not descargar(fichero, TODOFP + ruta, args.refrescar) and not fichero.exists():
            fallos += 1
        if i % 40 == 0:
            print(f"   {i}/{len(rutas)} fichas")

    print("\n4 · Reales decretos del BOE enlazados desde las fichas")
    urls_boe: list[str] = []
    vistos: set[str] = set()
    for ruta in rutas:
        fichero = DIR_TODOFP / nombre_cache(ruta)
        if not fichero.exists():
            continue
        for url in enlaces_boe(fichero.read_text(encoding="utf-8", errors="replace")):
            url = url.strip()
            if url not in vistos:
                vistos.add(url)
                urls_boe.append(url)
    print(f"   enlaces BOE distintos: {len(urls_boe)}")

    # El BOE no admite bien peticiones automatizadas: se intenta y se registra el fallo.
    descargados = 0
    for i, url in enumerate(urls_boe, 1):
        ident = re.sub(r"[^A-Za-z0-9]+", "_", url)[-80:]
        destino = DIR_BOE / f"{ident}.bin"
        if descargar(destino, url, args.refrescar):
            descargados += 1
        if i % 40 == 0:
            print(f"   {i}/{len(urls_boe)} reales decretos · {descargados} nuevos")

    manifiesto = {
        "fecha_descarga": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "fuentes": {
            "F1_catalogo_nacional_ofertas": {"organismo": "MEFPD · Secretaría General de FP",
                                             "url": API, "ficheros": list(CATALOGOS)},
            "F2_todofp": {"organismo": "MEFPD · TodoFP", "url": TODOFP,
                          "indices": INDICES, "fichas": len(rutas)},
            "F3_boe": {"organismo": "Boletín Oficial del Estado", "url": "https://www.boe.es",
                       "enlaces": len(urls_boe), "descargados": descargados},
        },
        "rutas_ficha_todofp": rutas,
        "urls_boe": urls_boe,
    }
    (DATOS / "manifiesto_descargas.json").write_text(
        json.dumps(manifiesto, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\nListo. Fichas TodoFP: {len(rutas)} · enlaces BOE: {len(urls_boe)} · "
          f"BOE descargados en esta pasada: {descargados} · fallos de ficha: {fallos}")
    print(f"Manifiesto: {DATOS / 'manifiesto_descargas.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
