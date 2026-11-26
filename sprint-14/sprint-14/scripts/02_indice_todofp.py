#!/usr/bin/env python3
"""Construye el índice oficial de ofertas de FP a partir de TodoFP (MEFPD).

Recorre las páginas de las familias profesionales de TodoFP y recoge TODAS las
ofertas que publica el Ministerio:

  * ciclos de grado D (Básico, Medio y Superior),
  * cursos de especialización de grado E (con su requisito de acceso GM o GS),
  * y los títulos LOGSE que TodoFP sigue mostrando en la misma tabla.

De cada oferta se guarda el enlace a su ficha individual y el enlace al real
decreto de establecimiento que la propia tabla del Ministerio publica.

Después descarga cada ficha individual y extrae, cuando la página lo muestra:
denominación, familia, grado, duración en horas, plan de formación (módulos),
nivel MECU y CINE-11, y los enlaces al real decreto, a su modificación y al
currículo del Ministerio.

Todo se guarda en caché local para poder repetir la auditoría sin volver a
descargar (y para dejar constancia de lo consultado).

Uso:
    python sprint-14/scripts/02_indice_todofp.py
"""
from __future__ import annotations

import html as H
import json
import re
import time
import unicodedata
import urllib.error
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CACHE = RAIZ / "datos" / "original" / "todofp_html"
CACHE.mkdir(parents=True, exist_ok=True)
PROCESADOS = RAIZ / "datos" / "procesados"
PROCESADOS.mkdir(parents=True, exist_ok=True)

BASE = "https://www.todofp.es"
INDICE_FAMILIAS = "/que-estudiar/familias-profesionales.html"
PAUSA = 0.30
CABECERAS = {"User-Agent": "IFCD107-equipo-azul/1.0 (auditoria catalogo FP; uso academico)"}


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", str(texto))
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"[^a-z0-9]+", " ", texto.lower())
    return " ".join(texto.split())


# --------------------------------------------------------------------------- #
# Descarga con caché
# --------------------------------------------------------------------------- #
def descargar(ruta: str) -> str | None:
    """Descarga una página de TodoFP y la cachea. Devuelve el HTML o None."""
    destino = CACHE / (ruta.strip("/").replace("/", "__") or "index.html")
    if destino.exists() and destino.stat().st_size > 500:
        return destino.read_text(encoding="utf-8", errors="replace")
    url = BASE + ruta
    try:
        peticion = urllib.request.Request(url, headers=CABECERAS)
        with urllib.request.urlopen(peticion, timeout=60) as respuesta:
            html = respuesta.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as error:
        print(f"    ERROR al descargar {url}: {error}")
        return None
    destino.write_text(html, encoding="utf-8")
    time.sleep(PAUSA)
    return html


def texto_plano(html: str) -> str:
    html = re.sub(r"(?s)<script.*?</script>", " ", html)
    html = re.sub(r"(?s)<style.*?</style>", " ", html)
    html = re.sub(r"<br\s*/?>", "\n", html)
    html = re.sub(r"</(p|div|li|h1|h2|h3|h4|tr|td)>", "\n", html)
    html = re.sub(r"<[^>]+>", " ", html)
    html = H.unescape(html)
    lineas = [" ".join(l.split()) for l in html.splitlines()]
    return "\n".join(l for l in lineas if l)


# --------------------------------------------------------------------------- #
# 1 · Familias
# --------------------------------------------------------------------------- #
def listar_familias() -> list[dict]:
    html = descargar(INDICE_FAMILIAS)
    if html is None:
        raise SystemExit("No se ha podido descargar el índice de familias de TodoFP")
    familias, vistos = [], set()
    for coincidencia in re.finditer(
            r'<a[^>]+href="(/que-estudiar/familias-profesionales/[a-z0-9\-]+\.html)"[^>]*>(.*?)</a>',
            html, re.S):
        ruta, etiqueta = coincidencia.group(1), coincidencia.group(2)
        if ruta in vistos or ruta.endswith("familias-profesionales.html"):
            continue
        if ruta.count("/") != 3:
            continue
        alternative = re.search(r'alt="([^"]+)"', etiqueta)
        nombre = (" ".join(H.unescape(alternative.group(1)).split()) if alternative
                  else ruta.strip("/").split("/")[-1].replace(".html", ""))
        nombre = re.sub(r"^Icono familia profesional\s*", "", nombre)
        vistos.add(ruta)
        familias.append({"familia": nombre, "slug": ruta.strip("/").split("/")[-1],
                         "url_familia": BASE + ruta})
    return familias


# --------------------------------------------------------------------------- #
# 2 · Ofertas de una familia (tabla oficial)
# --------------------------------------------------------------------------- #
# El Ministerio titula cada oferta con un prefijo que indica el grado. Se
# reconoce con expresiones regulares tolerantes a tildes y mayúsculas.
PREFIJOS = [
    (r"^T[íi]tulo\s+Profesional\s+B[áa]sico(?:\s+(?:en|de))?\s+(.+)$", "D · Básico"),
    (r"^T[ée]cnico\s+Superior(?:\s+(?:en|de))?\s+(.+)$", "D · Superior"),
    (r"^T[ée]cnico(?:\s+(?:en|de))?\s+(.+)$", "D · Medio"),
    (r"^Curso\s+de\s+[Ee]specializaci[óo]n(?:\s+(?:en|de))?\s+(.+)$", "E"),
    (r"^Maestr[íi]a\s+de\s+(.+)$", "E"),
]


def interpretar_nombre(nombre: str) -> tuple[str, str, str]:
    """Devuelve (denominación, grado, requisito de acceso) a partir del texto del enlace."""
    acceso = ""
    coincidencia = re.search(r"\((acceso\s+(?:gm|gs|gm/gs)[^)]*)\)\s*$", nombre, re.I)
    if coincidencia:
        acceso = coincidencia.group(1).strip()
        nombre = nombre[:coincidencia.start()].strip()
    for patron, grado in PREFIJOS:
        coincidencia = re.match(patron, nombre, re.I)
        if coincidencia:
            return coincidencia.group(1).strip(), grado, acceso
    return nombre.strip(), "", acceso


def listar_ofertas_de_familia(familia: dict) -> list[dict]:
    ruta = familia["url_familia"].replace(BASE, "")
    html = descargar(ruta)
    if html is None:
        return []
    titulo = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.S)
    if titulo:
        nombre_h1 = " ".join(H.unescape(re.sub(r"<[^>]+>", " ", titulo.group(1))).split())
        if nombre_h1:
            familia["familia"] = nombre_h1

    ofertas, vistos = [], set()
    for coincidencia in re.finditer(
            r'<a[^>]*id="tit-([a-z0-9\-]+)"[^>]*href="([^"]+)"[^>]*>(.*?)</a>', html, re.S):
        slug, href, etiqueta = coincidencia.group(1), coincidencia.group(2), coincidencia.group(3)
        if slug in vistos:
            continue
        vistos.add(slug)
        nombre = " ".join(H.unescape(re.sub(r"<[^>]+>", " ", etiqueta)).split())
        denominacion, grado, acceso = interpretar_nombre(nombre)
        es_logse = "/logse/" in href
        rd = re.search(
            rf'aria-labelledby="real-decreto tit-{re.escape(slug)}"[^>]*href="([^"]+)"', html)
        curriculo = re.search(
            rf'aria-labelledby="curriculo[^"]*tit-{re.escape(slug)}"[^>]*href="([^"]+)"', html)
        ofertas.append({
            "familia": familia["familia"],
            "slug": slug,
            "denominacion_todofp": denominacion,
            "nombre_completo_todofp": nombre,
            "grado_todofp": grado,
            "acceso_curso": acceso,
            "es_logse": es_logse,
            "url_ficha": href if href.startswith("http") else BASE + href,
            "url_real_decreto_tabla": rd.group(1) if rd else "",
            "url_curriculo_tabla": curriculo.group(1) if curriculo else "",
        })
    return ofertas


# --------------------------------------------------------------------------- #
# 3 · Ficha individual
# --------------------------------------------------------------------------- #
def extraer_ficha(oferta: dict) -> dict:
    ruta = oferta["url_ficha"].replace(BASE, "")
    html = descargar(ruta)
    datos = dict(oferta)
    if html is None:
        datos["estado_descarga"] = "ERROR"
        return datos
    datos["estado_descarga"] = "OK"
    texto = texto_plano(html)

    horas = re.search(r"\b(\d{3,4})\s*h\b", texto)
    datos["horas_todofp"] = int(horas.group(1)) if horas else None

    datos["grado_etiqueta_todofp"] = ""
    for etiqueta in ("FP Básica", "Grado Medio", "Grado Superior", "Curso de Especialización"):
        if etiqueta in texto[:8000]:
            datos["grado_etiqueta_todofp"] = etiqueta
            break

    mecu = re.search(r"Marco Español de Cualificaciones[^\n]*?Nivel\s*([0-9A-Z/]+)", texto)
    cine = re.search(r"CINE-11\)?:\s*Nivel\s*([0-9.]+)", texto)
    datos["nivel_mecu"] = mecu.group(1) if mecu else ""
    datos["nivel_cine"] = cine.group(1) if cine else ""

    modulos = []
    bloque = re.search(
        r"(?s)Plan de formaci[oó]n(.*?)(D[oó]nde estudiar|Seguir estudiando|Niveles)", texto)
    if bloque:
        for linea in bloque.group(1).splitlines():
            linea = linea.strip()
            if (not linea or linea.startswith("Si estudias")
                    or linea.startswith("Incluye una fase") or len(linea) < 4
                    or len(linea) > 170):
                continue
            modulos.append(linea)
    datos["modulos_todofp"] = modulos
    datos["incluye_formacion_empresa"] = "formación en empresa" in texto.lower()

    enlaces = {}
    for coincidencia in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', html, re.S):
        href, etiqueta = coincidencia.group(1), coincidencia.group(2)
        texto_enlace = " ".join(H.unescape(re.sub(r"<[^>]+>", " ", etiqueta)).split())
        for clave in ("Real Decreto", "Modificación Real Decreto", "Currículo Ministerio",
                      "Currículos CCAA"):
            if texto_enlace == clave and clave not in enlaces:
                enlaces[clave] = href
    datos["url_real_decreto"] = (enlaces.get("Real Decreto", "")
                                 or datos.get("url_real_decreto_tabla", ""))
    datos["url_modificacion_rd"] = enlaces.get("Modificación Real Decreto", "")
    datos["url_curriculo_ministerio"] = (enlaces.get("Currículo Ministerio", "")
                                         or datos.get("url_curriculo_tabla", ""))
    datos["url_curriculos_ccaa"] = enlaces.get("Currículos CCAA", "")
    return datos


# --------------------------------------------------------------------------- #
# Programa principal
# --------------------------------------------------------------------------- #
def main() -> int:
    print("1 · Índice de familias profesionales de TodoFP")
    familias = listar_familias()
    print(f"   familias encontradas: {len(familias)}")

    print("\n2 · Ofertas publicadas en cada familia")
    ofertas = []
    for familia in familias:
        encontradas = listar_ofertas_de_familia(familia)
        print(f"   {familia['familia']}: {len(encontradas)} ofertas")
        ofertas.extend(encontradas)
    print(f"   TOTAL de ofertas publicadas en TodoFP: {len(ofertas)}")

    print("\n3 · Descargando y extrayendo cada ficha individual")
    fichas = []
    for i, oferta in enumerate(ofertas, 1):
        fichas.append(extraer_ficha(oferta))
        if i % 30 == 0 or i == len(ofertas):
            print(f"   {i}/{len(ofertas)} fichas procesadas")

    con_horas = sum(1 for f in fichas if f.get("horas_todofp"))
    con_rd = sum(1 for f in fichas if f.get("url_real_decreto"))
    con_modulos = sum(1 for f in fichas if f.get("modulos_todofp"))
    logse = sum(1 for f in fichas if f.get("es_logse"))
    print(f"   con horas: {con_horas} · con real decreto: {con_rd} · "
          f"con plan de formación: {con_modulos} · títulos LOGSE: {logse}")

    salida = PROCESADOS / "indice_todofp.json"
    salida.write_text(json.dumps({"familias": familias, "ofertas": fichas},
                                 ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nGuardado: {salida}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
