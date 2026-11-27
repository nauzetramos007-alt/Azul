#!/usr/bin/env python3
"""02_extraer_todofp.py · Fichas de título de TodoFP (MEFPD)

Lee las fichas individuales de cada título descargadas por `descargar_datos.py`
y extrae, con reglas explícitas, los campos que publica el Ministerio:

  denominación oficial · familia · grado/nivel · horas · requisitos de acceso
  (y, en los cursos de especialización, los ciclos que dan acceso) · perfiles
  profesionales · competencia general (resumen) · plan de formación (módulos)
  · formación en empresa · salidas / continuación de estudios · normativa (BOE)

Cada valor se acompaña de la ficha de la que procede, de modo que todo el
contenido es trazable hasta una URL oficial.

Salida:
  datos/procesados/todofp_fichas.csv        (una fila por ficha)
  datos/procesados/todofp_modulos.csv        (una fila por módulo)
  datos/procesados/todofp_requisitos.csv     (una fila por requisito)
  datos/procesados/todofp_continuacion.csv   (qué se puede estudiar después)
"""
from __future__ import annotations

import csv
import html as H
import json
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
TODOFP = RAIZ / "datos" / "original" / "todofp_html"
PROCESADOS = RAIZ / "datos" / "procesados"
PROCESADOS.mkdir(parents=True, exist_ok=True)
BASE_URL = "https://www.todofp.es"

GRADOS = ("FP Básica", "Grado Medio", "Grado Superior", "Curso de especialización")

CABECERAS_SECCION = {
    "Requisitos de acceso", "Salidas profesionales", "Qué voy a aprender", "Plan de formación",
    "Dónde estudiar", "Seguir estudiando", "Tus estudios en Europa", "Más información",
    "Perfiles Profesionales", "Ficha de inserción laboral", "Trabajar como",
    "Suplemento Europass Español", "Equivalencias",
}


def normalizar(t: str) -> str:
    t = unicodedata.normalize("NFKD", str(t))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t.lower()).split())


def a_texto(html: str) -> list[str]:
    h = re.sub(r"(?s)<script.*?</script>", " ", html)
    h = re.sub(r"(?s)<style.*?</style>", " ", h)
    h = re.sub(r"</(p|div|li|h1|h2|h3|h4|tr|td|th|br)>", "\n", h)
    h = re.sub(r"<[^>]+>", " ", h)
    h = H.unescape(h)
    return [" ".join(l.split()) for l in h.splitlines() if " ".join(l.split())]


def trozo(lineas: list[str], desde: int, fin: tuple[str, ...]) -> list[str]:
    """Líneas entre la posición `desde` y la primera que coincida con `fin`."""
    out = []
    for l in lineas[desde:]:
        if l in fin:
            break
        out.append(l)
    return out


def indice_de(lineas: list[str], etiqueta: str, desde: int = 0) -> int | None:
    for k in range(desde, len(lineas)):
        if lineas[k] == etiqueta:
            return k
    return None


def parsear(html: str) -> dict:
    lineas = a_texto(html)
    d: dict = {}

    # ---- cabecera ------------------------------------------------------ #
    i_ini = indice_de(lineas, "Inicio") or 0
    cab = lineas[i_ini + 1: i_ini + 14]    # La ficha publica, entre las migas de pan, un rótulo que empieza por el
    # tipo de título («Técnico Superior en …», «Título Profesional Básico en …»,
    # «Curso de especialización …»). Se localiza ese rótulo y, a partir de él,
    # la familia (línea anterior), el grado (línea posterior) y las horas.
    # La cabecera (migas de pan) es:
    #   Inicio · Qué estudiar · Ciclos Formativos… · <familia> · <título> ·
    #   <rótulo> · <familia> · <grado> · <horas>
    # El rótulo completo puede ser «Técnico [Superior] en X», «Título Profesional
    # Básico en X», «Técnico Superior X» o «Curso de especialización de/en X»
    # (y en algún caso sólo «Curso de especialización»).
    k_grado = next((k for k, l in enumerate(cab) if l in GRADOS), None)
    k_rot = k_grado - 2 if k_grado is not None and k_grado >= 2 else None
    rotulo = cab[k_rot] if k_rot is not None else ""
    familia = cab[k_rot - 2] if k_rot is not None and k_rot >= 2 else ""
    cola = cab[k_grado + 1:] if k_grado is not None else cab
    grado = cab[k_grado] if k_grado is not None else ""
    # En los cursos de especialización el nivel de acceso va en el rótulo
    m_acc = re.search(r"\(Acceso\s+(GM|GS)\)", rotulo, re.I)
    acceso_nivel = m_acc.group(1).upper() if m_acc else ""
    if m_acc:
        rotulo = (rotulo[:m_acc.start()] + rotulo[m_acc.end():]).strip()
    rotulo = re.sub(r"\s{2,}", " ", rotulo)
    horas = next((int(re.match(r"([\d.]+)\s*h", l).group(1).replace(".", ""))
                  for l in cola if re.fullmatch(r"[\d.]+\s*h", l)), None)
    d.update({"horas": horas, "grado_todofp": grado, "familia_todofp": familia,
              "rotulo_todofp": rotulo, "acceso_nivel": acceso_nivel})

    # ---- requisitos de acceso ------------------------------------------ #
    i_req = indice_de(lineas, "Requisitos de acceso")
    requisitos: list[str] = []
    if i_req is not None:
        requisitos = trozo(lineas, i_req + 1, ("Salidas profesionales", "Ramos profesionales",
                                               "Plan de formación", "Qué voy a aprender"))
    d["requisitos"] = [r for r in requisitos if r]

    # ---- perfiles profesionales / trabajar como ------------------------ #
    perfiles: list[str] = []
    i_per = indice_de(lineas, "Perfiles Profesionales")
    if i_per is not None:
        fin_per = ("Qué voy a aprender", "Plan de formación")
        bloque = trozo(lineas, i_per + 1, fin_per)
        if "Trabajar como:" in bloque:
            k = bloque.index("Trabajar como:")
            bloque = bloque[k + 1:]
        # El bloque mezcla los PUESTOS de trabajo con una frase descriptiva del
        # sector («Puedes trabajar por cuenta ajena en…»). Se separan: la lista
        # queda solo con puestos y el párrafo va al campo de descripción del
        # sector. No se descarta nada.
        puestos: list[str] = []
        sector: list[str] = []
        RE_SECTOR = re.compile(
            r"^(puedes\s|podr[áa]s\s|trabajar\s*(como|:)|este profesional|esta profesional)", re.I)
        for linea in bloque:
            if linea in CABECERAS_SECCION or linea.startswith("Ficha de inserción"):
                continue
            if RE_SECTOR.match(linea.lstrip("\u2022- ").strip()):
                sector.append(linea)
            else:
                puestos.append(linea)
        perfiles = puestos
    else:
        sector = []
    d["perfiles"] = perfiles
    d["sector_profesional"] = " ".join(sector)

    # ---- competencia general (resumen del "Qué voy a aprender") -------- #
    i_apr = indice_de(lineas, "Qué voy a aprender")
    competencia: list[str] = []
    if i_apr is not None:
        competencia = [l for l in trozo(lineas, i_apr + 1, ("Plan de formación",))
                       if not l.startswith("Consulta el resto")
                       # cola administrativa del BOE, no es competencia
                       and not re.match(r"^Consult[ae]\b.*Art[ií]culo", l, re.I)
                       and not re.match(r"^Consult[ae]\s+el\s+Art", l, re.I)]
    d["competencia"] = competencia

    # ---- plan de formación (módulos) ----------------------------------- #
    i_plan = indice_de(lineas, "Plan de formación")
    modulos: list[dict] = []
    incluye_fct = False
    if i_plan is not None:
        bloque = trozo(lineas, i_plan + 1, ("Dónde estudiar", "Seguir estudiando"))
        curso = ""
        for l in bloque:
            low = l.lower()
            if low.startswith("si estudias 1") or low.startswith("vas a cursar"):
                curso = "1"
                continue
            if low.startswith("si estudias 2"):
                curso = "2"
                continue
            if low.startswith("incluye una fase de formación en empresa"):
                incluye_fct = True
                continue
            if low.startswith("módulo profesional optativo"):
                modulos.append({"orden": len(modulos) + 1, "curso": curso, "codigo": "",
                                "denominacion": l.rstrip(".").strip(), "optativo": 1, "es_fct": 0})
                continue
            if low.startswith("los módulos profesionales"):
                continue
            if l.lstrip().startswith("*"):      # nota al pie, no es un módulo
                continue
            m = re.match(r"^(\d{4})\.\s*(.+)$", l)
            if m:
                texto = m.group(2).strip().rstrip(".").strip()
                modulos.append({"orden": len(modulos) + 1, "curso": curso, "codigo": m.group(1),
                                "denominacion": texto, "optativo": 0,
                                "es_fct": 1 if "centros de trabajo" in texto.lower() else 0})
                continue
            # Nombre de módulo SIN código y, muchas veces, SIN punto final
            # («Ámbito de Ciencias Aplicadas I», «Instalaciones de radiocomunicaciones»).
            # Se descartan solo las líneas que son prosa o instrucciones.
            if len(l) < 4 or len(l) > 170:
                continue
            if ". " in l.rstrip("."):            # varias frases -> prosa, no módulo
                continue
            if low.startswith(("en el centro educativo", "en empresas,",
                               "este profesional", "si estudias")):
                continue
            modulos.append({"orden": len(modulos) + 1, "curso": curso, "codigo": "",
                            "denominacion": l.rstrip(".").strip(), "optativo": 0,
                            "es_fct": 1 if "centros de trabajo" in low else 0})
    d["modulos"] = modulos
    d["incluye_formacion_empresa"] = int(incluye_fct or any(m["es_fct"] for m in modulos))

    # ---- seguir estudiando --------------------------------------------- #
    i_seg = indice_de(lineas, "Seguir estudiando")
    seguir: list[str] = []
    if i_seg is not None:
        seguir = trozo(lineas, i_seg + 1, ("Tus estudios en Europa", "Más información",
                                           "Suplemento Europass Español", "Preguntas frecuentes"))
        seguir = [s for s in seguir if s.lower() != "seguir estudiando:"]
    d["continuacion"] = seguir

    # ---- normativa (BOE) ------------------------------------------------ #
    enlaces: dict[str, str] = {}
    for m in re.finditer(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', html, re.S):
        href = m.group(1).strip()
        t = " ".join(H.unescape(re.sub(r"<[^>]+>", " ", m.group(2))).split())
        if t in ("Real Decreto", "Modificación Real Decreto", "Currículo Ministerio"):
            enlaces.setdefault(t, href)
    d["url_real_decreto"] = enlaces.get("Real Decreto", "")
    d["url_modificacion_rd"] = enlaces.get("Modificación Real Decreto", "")
    d["url_curriculo_ministerio"] = enlaces.get("Currículo Ministerio", "")
    # Texto de la norma tal como lo publica la ficha
    i_mas = indice_de(lineas, "Más información")
    norma_txt = ""
    if i_mas is not None:
        for l in trozo(lineas, i_mas + 1, ("Si quieres trabajar", "Preguntas frecuentes",
                                           "Equivalencias", "Apoyo al Pueblo Ucraniano")):
            if re.match(r"^Real Decreto \d+/\d{4}", l):
                norma_txt = l
                break
    d["norma_texto"] = norma_txt
    return d


# Títulos que dan acceso (para cursos de especialización).
# TodoFP los publica con varias formas:
#   «Técnico Superior en X.»
#   «a) Técnico en X, establecido en el Real Decreto …»
#   «Título de Técnico en X»
#   «El título que da acceso … es el de Técnico en X.»
RE_TITULO_ACCESO = re.compile(
    r"(?:^|[:\u2013-]\s*|\bde la\s+|\bde\s+|\bel\s+|\blos\s+|\bla\s+)"
    r"(T\u00e9cnico(?: Superior)?(?:\s+de\s+Artes\s+Pl\u00e1sticas\s+y\s+Dise\u00f1o)?)"
    r"\s+en\s+(.+)$", re.I)


def ciclo_de_acceso(linea: str) -> tuple[str, str] | None:
    """Si la línea nombra un ciclo formativo concreto que da acceso, devuelve
    (nivel, denominación). El nivel es «Técnico» (grado medio) o
    «Técnico Superior» (grado superior)."""
    m = RE_TITULO_ACCESO.search(linea.strip())
    if not m:
        return None
    nivel = re.sub(r"\s+", " ", m.group(1)).strip()
    denominacion = m.group(2)
    # Se corta en cuanto empieza el aparato administrativo de la norma
    # («… y se fijan sus enseñanzas mínimas», «, establecido en el …»).
    denominacion = re.split(
        r",\s*establecid[oa]|\s+y\s+se\s+fijan?|\s+establecido\s+en\s+el|\s*\|\s*", denominacion)[0]
    denominacion = denominacion.strip(" .;,–-\u2013")
    # Descarta fragmentos que no son denominaciones de ciclo
    if len(denominacion) < 4 or denominacion.lower().startswith(("formaci", "artes pl")):
        return None
    return nivel, denominacion


def main() -> int:
    fichas = sorted(TODOFP.glob("que-estudiar__familias-profesionales__*.html"))
    # Fichas de títulos LOGSE (antiguos) que TodoFP sigue publicando
    fichas += sorted(TODOFP.glob("que-estudiar__logse__*.html"))
    # solo fichas de título: el nombre debe tener familia + título (dos bloques tras el prefijo)
    seleccion = []
    for f in fichas:
        nombre = f.name
        if nombre.startswith("que-estudiar__logse__"):
            # que-estudiar__logse__<familia>__<titulo>.html
            if nombre.count("__") != 3:
                continue
        else:
            resto = nombre.replace("que-estudiar__familias-profesionales__", "")
            if resto.count("__") != 1:      # descarta subpáginas (currículos, etc.)
                continue
        seleccion.append(f)

    filas: list[dict] = []
    modulos_out: list[dict] = []
    requisitos_out: list[dict] = []
    continuacion_out: list[dict] = []

    for f in seleccion:
        html = f.read_text(encoding="utf-8", errors="replace")
        d = parsear(html)
        if f.name.startswith("que-estudiar__logse__"):
            familia_slug, titulo_slug = f.name.replace(
                "que-estudiar__logse__", "").replace(".html", "").split("__")
            url = f"{BASE_URL}/que-estudiar/logse/{familia_slug}/{titulo_slug}.html"
        else:
            familia_slug, titulo_slug = f.name.replace(
                "que-estudiar__familias-profesionales__", "").replace(".html", "").split("__")
            url = f"{BASE_URL}/que-estudiar/familias-profesionales/{familia_slug}/{titulo_slug}.html"
        clave = f"{familia_slug}/{titulo_slug}"
        filas.append({
            "clave_ficha": clave,
            "url_ficha": url,
            "familia_slug": familia_slug,
            "titulo_slug": titulo_slug,
            "familia_todofp": d["familia_todofp"],
            "grado_todofp": d["grado_todofp"],
            "rotulo_todofp": d["rotulo_todofp"],
            "acceso_nivel": d["acceso_nivel"],
            "horas": d["horas"] if d["horas"] is not None else "",
            "incluye_formacion_empresa": d["incluye_formacion_empresa"],
            "num_modulos": len(d["modulos"]),
            "norma_texto": d["norma_texto"],
            "url_real_decreto": d["url_real_decreto"],
            "url_modificacion_rd": d["url_modificacion_rd"],
            "url_curriculo_ministerio": d["url_curriculo_ministerio"],
            "competencia_general": " ".join(d["competencia"]),
            "perfiles_profesionales": " | ".join(d["perfiles"]),
            "sector_profesional": d["sector_profesional"],
            "continuacion_estudios": " | ".join(d["continuacion"]),
        })
        for m in d["modulos"]:
            modulos_out.append({"clave_ficha": clave, **m})
        for k, r in enumerate(d["requisitos"], 1):
            acceso = ciclo_de_acceso(r)
            requisitos_out.append({
                "clave_ficha": clave, "orden": k, "texto": r,
                "acceso_nivel": acceso[0] if acceso else "",
                "acceso_denominacion": acceso[1] if acceso else "",
            })
        for k, c in enumerate(d["continuacion"], 1):
            continuacion_out.append({"clave_ficha": clave, "orden": k, "texto": c})

    def escribir(nombre: str, filas_: list[dict]) -> None:
        if not filas_:
            return
        with (PROCESADOS / nombre).open("w", encoding="utf-8-sig", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas_[0].keys()))
            w.writeheader()
            w.writerows(filas_)

    escribir("todofp_fichas.csv", filas)
    escribir("todofp_modulos.csv", modulos_out)
    escribir("todofp_requisitos.csv", requisitos_out)
    escribir("todofp_continuacion.csv", continuacion_out)

    sin_horas = [f["clave_ficha"] for f in filas if f["horas"] == ""]
    con_rd = sum(1 for f in filas if f["url_real_decreto"])
    resumen = {
        "fichas_procesadas": len(filas),
        "modulos_extraidos": len(modulos_out),
        "requisitos_extraidos": len(requisitos_out),
        "lineas_continuacion": len(continuacion_out),
        "fichas_con_horas": len(filas) - len(sin_horas),
        "fichas_sin_horas": len(sin_horas),
        "fichas_con_real_decreto": con_rd,
        "requisitos_con_ciclo_concreto": sum(1 for r in requisitos_out if r["acceso_denominacion"]),
        "por_grado": {},
    }
    for f in filas:
        g = f["grado_todofp"] or "(sin grado)"
        resumen["por_grado"][g] = resumen["por_grado"].get(g, 0) + 1
    (PROCESADOS / "todofp_resumen.json").write_text(
        json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(resumen, ensure_ascii=False, indent=2))
    if sin_horas:
        print("\nfichas sin horas:", sin_horas)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
