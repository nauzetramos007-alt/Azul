#!/usr/bin/env python3
"""04_construir_db.py · Base de datos SQLite del Asistente de FP

Crea y puebla `datos/db/asistente_fp.sqlite` a partir de los datos ya extraídos
(fuentes originales -> CSV procesados -> SQLite). El proceso es reproducible:
borra el fichero si existe y lo vuelve a construir desde cero.

Modelo relacional
-----------------
  familias            Familia profesional (código oficial + denominación + fuente)
  fuentes             Fuente oficial documentada (organismo, URL, licencia, cobertura)
  normativas          Real decreto (identificador BOE, título, fecha, URL)
  ensenanzas          Título oficial: grado D (básico/medio/superior) o E (especialización)
  ensenanza_familia   Relación N:M título-familia (un título puede ofertarse en 2 familias)
  modulos             Módulo profesional (código + denominación + horas, si existen)
  ensenanza_modulo    Relación N:M título-módulo con el curso y el orden
  requisitos_acceso   Requisitos de acceso por título (texto oficial)
  acceso_especializacion  Relación ciclo -> curso de especialización al que da acceso
  continuacion_estudios   Qué se puede estudiar después de un título
  campo_valoracion    Soportes de la FASE 11 (inventario de campos)

Se respetan claves primarias, claves foráneas, integridad referencial, índices y
trazabilidad (tabla `fuentes` y columnas `fuente_id`).
"""
from __future__ import annotations

import csv
import html as H
import json
import re
import sqlite3
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
PROCESADOS = RAIZ / "datos" / "procesados"
DB = RAIZ / "datos" / "db" / "asistente_fp.sqlite"
DB.parent.mkdir(parents=True, exist_ok=True)

BASE_TODOFP = "https://www.todofp.es"
FECHA_CONSULTA = "2026-11-26"

# Casos que el emparejamiento automático por denominación no resuelve y que se
# enlazan aquí de forma explícita y documentada (código del catálogo -> clave de
# la ficha de TodoFP). Nunca se inventa una ficha: se apunta a la real.
ALIAS_FICHAS = {
    # Títulos LOGSE: TodoFP conserva la ficha bajo /que-estudiar/logse/... y el
    # catálogo los recoge con código antiguo (XXX19XX). La denominación es la
    # misma en ambas fuentes; aquí sólo se fija el enlace a la ficha.
    "12101005": ("fabricacion-mecanica/joyeria", "Joyería"),
    "12201055": ("fabricacion-mecanica/optica-anteojeria", "Óptica de anteojería"),
    "12101901": ("sanidad/cuidados-auxiliares-enfermeria", "Cuidados auxiliares de enfermería"),
    "12201952": ("sanidad/dietetica", "Dietética"),
    "12341601": ("madera-mueble-corcho/fpb-carpinteria-mueble", "Carpintería y mueble"),
    "12242601": ("artes-artesanias/artista-fallero", "Artista fallero y construcción de escenografía"),
    # Cursos de especialización cuyo rótulo en TodoFP no incluye el título completo
    "12442201": ("comercio-marketing/ce-posicionamiento-buscadores-comunicacion-rrss",
                 "Posicionamiento en buscadores (SEO/SEM) y comunicación en redes sociales"),
    "12442202": ("comercio-marketing/ce-redaccion-contenidos-marketing-ventas",
                 "Redacción de contenidos digitales para marketing y ventas"),
    "12442203": ("comercio-marketing/ce-comercio-electronico", "Comercio electrónico"),
    "12441004": ("electricidad-electronica/ce-desarrollo-equipos-sistemas-electronicos",
                 "Desarrollo de equipos y sistemas electrónicos"),
    "12542402": ("hosteleria-turismo/ce-coordinacion-personal-reuniones-profesionales",
                 "Coordinación del personal en reuniones profesionales (MICE)"),
    "12441204": ("transporte-mantenimiento-vehiculos/ce-inspeccion-tecnica-peritacion-siniestro",
                 "Inspección técnica y peritación de siniestros en vehículos"),
    "12440901": ("instalacion-mantenimiento/ce-digita-mante-industrial",
                 "Digitalización del mantenimiento industrial"),
}

# Familias profesionales oficiales: código (2 dígitos) del Catálogo Nacional
# de Cualificaciones + denominación del catálogo de ofertas de grado D.
FAMILIAS_OFICIALES = {
    "AFD": ("Actividades Físicas y Deportivas", "familias-profesionales/actividades-fisicas-deportivas"),
    "ADG": ("Administración y Gestión", "familias-profesionales/administracion-gestion"),
    "AGA": ("Agraria", "familias-profesionales/agraria"),
    "ARG": ("Artes Gráficas", "familias-profesionales/artes-graficas"),
    "ART": ("Artes y Artesanías", "familias-profesionales/artes-artesanias"),
    "COM": ("Comercio y Marketing", "familias-profesionales/comercio-marketing"),
    "EOC": ("Edificación y Obra Civil", "familias-profesionales/edificacion-obra-civil"),
    "ELE": ("Electricidad y Electrónica", "familias-profesionales/electricidad-electronica"),
    "ENA": ("Energía y Agua", "familias-profesionales/energia-agua"),
    "FME": ("Fabricación Mecánica", "familias-profesionales/fabricacion-mecanica"),
    "HOT": ("Hostelería y Turismo", "familias-profesionales/hosteleria-turismo"),
    "IMP": ("Imagen Personal", "familias-profesionales/imagen-personal"),
    "IMS": ("Imagen y Sonido", "familias-profesionales/imagen-sonido"),
    "INA": ("Industrias Alimentarias", "familias-profesionales/industrias-alimentarias"),
    "IEX": ("Industrias Extractivas", "familias-profesionales/industrias-extractivas"),
    "IFC": ("Informática y Comunicaciones", "familias-profesionales/informatica-comunicaciones"),
    "IAD": ("Inteligencia Artificial y Data", "familias-profesionales/inteligencia-artificial-data"),
    "IMA": ("Instalación y Mantenimiento", "familias-profesionales/instalacion-mantenimiento"),
    "MAM": ("Madera, Mueble y Corcho", "familias-profesionales/madera-mueble-corcho"),
    "MAP": ("Marítimo - Pesquera", "familias-profesionales/maritimo-pesquera"),
    "QUI": ("Química", "familias-profesionales/quimica"),
    "SAN": ("Sanidad", "familias-profesionales/sanidad"),
    "SEA": ("Seguridad y Medio Ambiente", "familias-profesionales/seguridad-medio-ambiente"),
    "SSC": ("Servicios Socioculturales y a la Comunidad", "familias-profesionales/servicios-socioculturales-comunidad"),
    "TCP": ("Textil, Confección y Piel", "familias-profesionales/textil-confeccion-piel"),
    "TMV": ("Transporte y Mantenimiento de Vehículos", "familias-profesionales/transporte-mantenimiento-vehiculos"),
    "VIC": ("Vidrio y Cerámica", "familias-profesionales/vidrio-ceramica"),
}

ESQUEMA = """
PRAGMA foreign_keys = ON;

CREATE TABLE fuentes (
    fuente_id          TEXT PRIMARY KEY,
    organismo          TEXT NOT NULL,
    nombre             TEXT NOT NULL,
    url                TEXT NOT NULL,
    tipo               TEXT NOT NULL,          -- oficial / oficial_derivada / secundaria
    formato            TEXT,
    fecha_publicacion  TEXT,
    fecha_consulta     TEXT,
    licencia           TEXT,
    cobertura          TEXT,
    limitaciones       TEXT
);

CREATE TABLE familias (
    familia_id         INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo             TEXT NOT NULL UNIQUE,
    codigo_catalogo    TEXT,                   -- código oficial de familia cuando existe
    denominacion       TEXT NOT NULL,
    slug_todofp        TEXT,
    url_oficial        TEXT,
    fuente_id          TEXT NOT NULL REFERENCES fuentes(fuente_id)
);

CREATE TABLE normativas (
    normativa_id       INTEGER PRIMARY KEY AUTOINCREMENT,
    id_boe             TEXT,
    numero_norma       TEXT,
    titulo             TEXT NOT NULL,
    fecha              TEXT,
    url_oficial        TEXT,
    tipo_norma         TEXT,                   -- real_decreto_establecimiento / modificacion
    fuente_id          TEXT NOT NULL REFERENCES fuentes(fuente_id),
    UNIQUE(id_boe)
);

CREATE TABLE ensenanzas (
    ensenanza_id       INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo_oficial     TEXT NOT NULL UNIQUE,
    denominacion       TEXT NOT NULL,
    denominacion_catalogo TEXT,                -- grafía literal del catálogo oficial
    rotulo_oficial     TEXT,                   -- «Técnico Superior en ...»
    grado              TEXT NOT NULL CHECK (grado IN ('D','E')),
    nivel              INTEGER NOT NULL CHECK (nivel IN (1,2,3)),
    nivel_etiqueta     TEXT NOT NULL,          -- Básico / Medio / Superior / Especialización
    tipo_ensenanza     TEXT NOT NULL,          -- ciclo_formativo / curso_especializacion
    titulacion_obtenida TEXT,
    duracion_horas     INTEGER,
    incluye_fct        INTEGER NOT NULL DEFAULT 0 CHECK (incluye_fct IN (0,1)),
    estado_vigencia    TEXT NOT NULL DEFAULT 'vigente',
    competencia_general TEXT,
    perfiles_profesionales TEXT,
    descripcion_sector TEXT,
    familia_principal_id INTEGER REFERENCES familias(familia_id),
    normativa_id       INTEGER REFERENCES normativas(normativa_id),
    url_ficha_oficial  TEXT,
    url_normativa      TEXT,
    url_modificacion_norma TEXT,
    url_curriculo      TEXT,
    fuente_id          TEXT NOT NULL REFERENCES fuentes(fuente_id),
    observaciones      TEXT
);

CREATE TABLE ensenanza_familia (
    ensenanza_id       INTEGER NOT NULL REFERENCES ensenanzas(ensenanza_id) ON DELETE CASCADE,
    familia_id         INTEGER NOT NULL REFERENCES familias(familia_id),
    es_principal       INTEGER NOT NULL DEFAULT 0 CHECK (es_principal IN (0,1)),
    PRIMARY KEY (ensenanza_id, familia_id)
);

CREATE TABLE modulos (
    modulo_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo             TEXT,
    denominacion       TEXT NOT NULL,
    denominaciones_alternativas TEXT,          -- otras grafías del mismo módulo
    horas              INTEGER,
    es_fct             INTEGER NOT NULL DEFAULT 0,
    es_optativo        INTEGER NOT NULL DEFAULT 0,
    fuente_id          TEXT REFERENCES fuentes(fuente_id)
);

CREATE TABLE ensenanza_modulo (
    ensenanza_id       INTEGER NOT NULL REFERENCES ensenanzas(ensenanza_id) ON DELETE CASCADE,
    modulo_id          INTEGER NOT NULL REFERENCES modulos(modulo_id),
    curso              TEXT,
    orden              INTEGER NOT NULL,
    horas              INTEGER,
    PRIMARY KEY (ensenanza_id, modulo_id)
);

CREATE TABLE requisitos_acceso (
    requisito_id       INTEGER PRIMARY KEY AUTOINCREMENT,
    ensenanza_id       INTEGER NOT NULL REFERENCES ensenanzas(ensenanza_id) ON DELETE CASCADE,
    orden              INTEGER NOT NULL,
    texto              TEXT NOT NULL,
    tipo               TEXT,                   -- titulacion_concreta / requisito_general
    fuente_id          TEXT REFERENCES fuentes(fuente_id)
);

CREATE TABLE acceso_especializacion (
    acceso_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    curso_id           INTEGER NOT NULL REFERENCES ensenanzas(ensenanza_id) ON DELETE CASCADE,
    ciclo_id           INTEGER NOT NULL REFERENCES ensenanzas(ensenanza_id) ON DELETE CASCADE,
    nivel_ciclo        TEXT,                   -- Técnico / Técnico Superior
    texto_fuente       TEXT,
    fuente_id          TEXT REFERENCES fuentes(fuente_id),
    UNIQUE(curso_id, ciclo_id)
);

CREATE TABLE continuacion_estudios (
    continuacion_id    INTEGER PRIMARY KEY AUTOINCREMENT,
    ensenanza_id       INTEGER NOT NULL REFERENCES ensenanzas(ensenanza_id) ON DELETE CASCADE,
    orden              INTEGER NOT NULL,
    texto              TEXT NOT NULL,
    fuente_id          TEXT REFERENCES fuentes(fuente_id)
);

CREATE INDEX idx_ensenanzas_grado ON ensenanzas(grado, nivel);
CREATE INDEX idx_ensenanzas_familia ON ensenanzas(familia_principal_id);
CREATE INDEX idx_ensenanzas_codigo ON ensenanzas(codigo_oficial);
CREATE INDEX idx_modulos_codigo ON modulos(codigo);
CREATE INDEX idx_acceso_curso ON acceso_especializacion(curso_id);
CREATE INDEX idx_acceso_ciclo ON acceso_especializacion(ciclo_id);
"""


ALIAS_ACCESO = {
    # Erratas y variantes de las fichas oficiales de TodoFP, documentadas en el
    # informe de calidad (la denominación correcta es la del catálogo oficial).
    "mecatronicaindustria": "Mecatrónica Industrial",
    "eficienciaenergeticaeficienciasolartermica": "Eficiencia energética y energía solar térmica",
}


def norm(t: str) -> str:
    t = unicodedata.normalize("NFKD", str(t))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", t.lower()).split())


def clave_titulo(texto: str) -> str:
    """Clave de emparejamiento entre el catálogo y TodoFP.

    Normaliza lo que cambia de una fuente a otra: el sufijo «_loe»/«fpb» del PDF,
    la etiqueta de grado del rótulo («Técnico Superior en…», «Curso de
    especialización de/en …»), el nivel de acceso «(Acceso GM/GS)», las palabras
    vacías de enlace y la puntuación. Así «Joyería» (LOGSE en TodoFP) y «Joyería»
    (catálogo) producen la misma clave.
    """
    t = str(texto)
    t = re.sub(r"[_ ](loe|fpb)\s*$", "", t, flags=re.I)
    t = re.sub(r"\(?\s*acceso\s+(?:gm|gs)\s*\)?", " ", t, flags=re.I)
    t = re.sub(r"^(?:"
               r"Curso\s+de\s+especializaci[oó]n\s*(?:de|en)?\s*|"
               r"T[íi]tulo\s+Profesional\s+B[áa]sico\s+(?:en\s+)?|"
               r"T[eé]cnico\s+Superior\s+(?:de\s+Artes\s+Pl[áa]sticas\s+y\s+Dise[ñn]o\s+)?(?:en\s+)?|"
               r"T[eé]cnico\s+(?:de\s+Artes\s+Pl[áa]sticas\s+y\s+Dise[ñn]o\s+)?(?:en\s+)?"
               r")", "", t, flags=re.I)
    t = norm(t.strip(" .;,–-"))
    stop = {"en", "de", "del", "la", "el", "los", "las", "y", "para", "con", "por"}
    return "".join(p for p in t.split() if p not in stop)


def nivel_de_ficha(ficha: dict) -> str:
    """Clave de nivel de una ficha de TodoFP, con el mismo formato que el
    catálogo oficial: D1 (básico), D2 (medio), D3 (superior), E2 (especialización
    con acceso desde grado medio), E3 (con acceso desde grado superior).

    Es imprescindible para no confundir dos títulos con la misma denominación en
    niveles distintos (existe el caso «Carpintería y mueble» en D1 y en D2).
    """
    grado = (ficha.get("grado_todofp") or "").strip()
    if grado == "FP Básica":
        return "D1"
    if grado == "Grado Medio":
        return "D2"
    if grado == "Grado Superior":
        return "D3"
    if grado == "Curso de especialización":
        acceso = (ficha.get("acceso_nivel") or "").strip().upper()
        return "E2" if acceso == "GM" else "E3"
    return "?"


_MESES = {"enero": 1, "febrero": 2, "marzo": 3, "abril": 4, "mayo": 5, "junio": 6,
          "julio": 7, "agosto": 8, "septiembre": 9, "setiembre": 9, "octubre": 10,
          "noviembre": 11, "diciembre": 12}
RE_NORMA = re.compile(
    r"^(?P<tipo>Real Decreto Legislativo|Real Decreto|Ley Org[áa]nica|Ley|Orden|Resoluci[óo]n)"
    r"\s+(?P<num>[A-Za-z]*/?\d+/\d{4})\s*,\s*de\s+(?P<dia>\d{1,2})\s+de\s+(?P<mes>[a-záéíóú]+)",
    re.I)
_indice_boe: dict[str, tuple[str, str, str]] | None = None


def _partir_norma(texto: str) -> tuple[str, str]:
    """Devuelve (número de norma, fecha ISO) a partir del título oficial."""
    m = RE_NORMA.match(texto)
    if not m:
        return "", ""
    numero = m.group("num")
    anio = numero.split("/")[-1]
    mes = _MESES.get(m.group("mes").lower())
    if not mes or not anio.isdigit():
        return numero, ""
    return numero, f"{anio}-{mes:02d}-{int(m.group('dia')):02d}"


def _cargar_indice_boe() -> dict[str, tuple[str, str, str]]:
    """Indexa los documentos del BOE por identificador.

    El título legible se toma del <title> del documento, que es la fuente
    oficial; de él se derivan el número de norma y la fecha.
    """
    global _indice_boe
    if _indice_boe is not None:
        return _indice_boe
    idx: dict[str, tuple[str, str, str]] = {}
    carpeta = RAIZ / "datos" / "original" / "boe_html"
    for f in sorted(carpeta.glob("*.bin")):
        raw = f.read_bytes().decode("utf-8", "replace")
        m = re.search(r"<title>(.*?)</title>", raw, re.S | re.I)
        if not m:
            continue
        titulo = " ".join(H.unescape(m.group(1)).split())
        mb = re.match(r"^(BOE-[AB]-\d{4}-\d+)\s+(.*)$", titulo)
        if mb:
            idb, texto = mb.group(1), mb.group(2)
        else:
            idb, texto = "", titulo
        numero, fecha = _partir_norma(texto)
        # se indexa por id y también por el nombre del fichero (que lo contiene)
        idx[idb or f.name] = (texto, numero, fecha)
        idx.setdefault(f.name, (texto, numero, fecha))
    _indice_boe = idx
    return idx


def datos_norma_boe(id_boe: str, url: str) -> tuple[str, str, str]:
    """Título legible, número y fecha de la norma según el BOE.

    Devuelve ("", "", "") si la norma no está entre las descargadas: en ese caso
    no se inventa nada y se conserva el texto de la ficha.
    """
    idx = _cargar_indice_boe()
    if id_boe and id_boe in idx:
        return idx[id_boe]
    if url:
        m = re.search(r"(BOE-[AB]-\d{4}-\d+)", url)
        if m and m.group(1) in idx:
            return idx[m.group(1)]
        for k, v in idx.items():
            if k and k in url:
                return v
    return "", "", ""


def leer(nombre: str) -> list[dict]:
    p = PROCESADOS / nombre
    if not p.exists():
        return []
    with p.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def insertar_fuentes(con: sqlite3.Connection) -> None:
    fuentes = [
        ("F1_CATALOGO", "MEFPD · Secretaría General de Formación Profesional",
         "Catálogo de ofertas formativas de grado D y grado E del Sistema de Formación Profesional (edición 2026)",
         "https://wsext.educacion.gob.es/gencatalogosfpwsr/v1/api/catalogos/catalogo-grados-d.pdf",
         "oficial", "PDF", "2026", FECHA_CONSULTA,
         "Reutilización con cita de la fuente (administración pública). Sin datos personales.",
         "Inventario completo de títulos de grado D (185) y grado E (38)", ""),
        ("F2_TODOFP", "MEFPD · TodoFP",
         "Fichas oficiales de cada título de FP (familias profesionales, grados D y E)",
         BASE_TODOFP + "/que-estudiar/familias-profesionales.html",
         "oficial", "HTML", "2026", FECHA_CONSULTA,
         "Reutilización con cita de la fuente. Sin datos personales.",
         "Duración, requisitos de acceso, módulos, perfiles y enlaces normativos de cada título",
         "Los módulos no siempre publican su código; las horas por módulo no se publican"),
        ("F3_BOE", "Boletín Oficial del Estado",
         "Reales decretos de establecimiento de los títulos de FP",
         "https://www.boe.es", "oficial", "HTML/PDF", "varias", FECHA_CONSULTA,
         "Reutilización con cita (BOE, datos abiertos). Sin datos personales.",
         "Código y denominación de cada módulo profesional, duración total del ciclo",
         "Acceso automatizado limitado; se conservan las páginas descargadas"),
        ("F4_TODOFP_LOGSE", "MEFPD · TodoFP",
         "Títulos LOGSE (anteriores a la LOE) que TodoFP sigue mostrando",
         BASE_TODOFP + "/que-estudiar/antiguos-titulos.html",
         "oficial", "HTML", "2026", FECHA_CONSULTA,
         "Reutilización con cita de la fuente.",
         "Títulos históricos; FUERA del alcance del catálogo de grados D y E",
         "No se incorporan a esta versión por decisión de alcance"),
    ]
    con.executemany(
        "INSERT INTO fuentes (fuente_id, organismo, nombre, url, tipo, formato, "
        "fecha_publicacion, fecha_consulta, licencia, cobertura, limitaciones) "
        "VALUES (?,?,?,?,?,?,?,?,?,?,?)", fuentes)


def insertar_familias(con: sqlite3.Connection, catalogo: list[dict]) -> dict[str, int]:
    """Crea las 27 familias oficiales y devuelve {denominacion_normalizada: familia_id}."""
    existentes = {norm(d) for d in
                  {r["familia_catalogo"] for r in catalogo}}
    ids: dict[str, int] = {}
    for codigo, (denominacion, slug) in FAMILIAS_OFICIALES.items():
        cur = con.execute(
            "INSERT INTO familias (codigo, denominacion, slug_todofp, url_oficial, fuente_id) "
            "VALUES (?,?,?,?,?)",
            (codigo, denominacion, slug, f"{BASE_TODOFP}/que-estudiar/{slug}.html", "F2_TODOFP"))
        ids[norm(denominacion)] = cur.lastrowid
    # Familias que aparezcan en el catálogo pero no en la lista oficial -> se añaden
    for r in catalogo:
        denominacion = r["familia_catalogo"].strip()
        if norm(denominacion) in ids:
            continue
        cur = con.execute(
            "INSERT INTO familias (codigo, denominacion, fuente_id) VALUES (?,?,?)",
            (f"F{len(ids)+1:02d}", denominacion, "F1_CATALOGO"))
        ids[norm(denominacion)] = cur.lastrowid
        print(f"  aviso: familia no prevista en la lista oficial: {denominacion!r}")
    return ids


def main() -> int:
    catalogo = leer("catalogo_oficial_registros.csv")
    fichas = {f["clave_ficha"]: f for f in leer("todofp_fichas.csv")}
    modulos_todofp = leer("todofp_modulos.csv")
    requisitos = leer("todofp_requisitos.csv")
    continuacion = leer("todofp_continuacion.csv")
    boe_modulos = leer("boe_modulos.csv")

    if DB.exists():
        DB.unlink()
    con = sqlite3.connect(DB)
    con.executescript(ESQUEMA)
    insertar_fuentes(con)
    fam_ids = insertar_familias(con, catalogo)

    # ---------- Mapa ficha TodoFP -> título del catálogo ----------------- #
    # Por clave de título normalizada (se quita la etiqueta de grado y el
    # sufijo «_loe»/«fpb» que arrastra el PDF del catálogo).
    por_nombre = {}
    for r in catalogo:
        por_nombre.setdefault(clave_titulo(r["denominacion_catalogo"]), r)

    fichas_por_nombre = {}
    for clave, f in fichas.items():
        clave_nivel = nivel_de_ficha(f)
        fichas_por_nombre.setdefault((clave_nivel, clave_titulo(f["rotulo_todofp"])), f)
        # Respaldo: si el rótulo es genérico («Curso de especialización»), la
        # propia URL de la ficha contiene el título.
        if clave_titulo(f["rotulo_todofp"]) == "":
            cola = clave.split("/")[-1].replace("ce-", "").replace("-", " ")
            fichas_por_nombre.setdefault((clave_nivel, clave_titulo(cola)), f)
    # Fichas enlazadas de forma explícita (ver ALIAS_FICHAS)

    ETIQUETA = {1: "Nivel 1", 2: "Nivel 2", 3: "Nivel 3"}
    GRADO_TXT = {"D": "ciclo_formativo", "E": "curso_especializacion"}
    NIVEL_TXT = {1: "Básico", 2: "Medio", 3: "Superior"}

    ens_ids: dict[str, int] = {}       # codigo_oficial -> ensenanza_id
    ficha_de_codigo: dict[str, str] = {}
    incidencias = []

    for r in catalogo:
        codigo = r["codigo_oficial"]
        if codigo in ens_ids:
            continue                      # el mismo título listado en otra familia
        grado = r["grado"]
        nivel = int(r["nivel"])
        clave = clave_titulo(r["denominacion_catalogo"])
        ficha = fichas_por_nombre.get((f"{grado}{nivel}", clave))
        if ficha is None and codigo in ALIAS_FICHAS:
            objetivo = ALIAS_FICHAS[codigo][0]
            ficha = fichas.get(objetivo)
            if ficha is None:
                ficha = next((f for k, f in fichas.items()
                              if k.endswith(objetivo) or k.endswith(objetivo + ".html")), None)
        fam_principal = fam_ids.get(norm(r["familia_catalogo"]))

        # Denominación «limpia»: se corrige la grafía anómala del PDF y se usa la
        # del rótulo oficial de TodoFP cuando existe.
        denominacion = r["denominacion_catalogo"].strip()
        denominacion = re.sub(r"[_ ]loe$", "", denominacion, flags=re.I)
        denominacion = re.sub(r"\s+fpb$", "", denominacion, flags=re.I)
        denominacion = denominacion[0].upper() + denominacion[1:] if denominacion else denominacion
        # Corrección de errata detectada en el catálogo oficial («sinietros»)
        if "sinietros" in denominacion.lower():
            denominacion = re.sub(r"sinietros", "siniestros", denominacion, flags=re.I)
            incidencias.append((codigo, "errata_catalogo", "sinietros -> siniestros"))

        rotulo = ""
        titulacion = ""
        duracion = None
        incluye_fct = 0
        competencia = ""
        perfiles = ""
        sector = ""
        url_ficha = ""
        url_rd = ""
        url_mod = ""
        url_cur = ""
        norma_txt = ""
        familia_todofp = r["familia_catalogo"]
        if ficha:
            ficha_de_codigo[codigo] = ficha["clave_ficha"]
            rotulo = ficha["rotulo_todofp"]
            duracion = int(ficha["horas"]) if ficha["horas"] else None
            incluye_fct = int(ficha["incluye_formacion_empresa"] or 0)
            competencia = ficha["competencia_general"]
            perfiles = ficha["perfiles_profesionales"]
            sector = ficha.get("sector_profesional", "") or ""
            url_ficha = ficha["url_ficha"]
            url_rd = ficha["url_real_decreto"]
            url_mod = ficha["url_modificacion_rd"]
            url_cur = ficha["url_curriculo_ministerio"]
            norma_txt = ficha["norma_texto"]
            if ficha["familia_todofp"]:
                familia_todofp = ficha["familia_todofp"]
        else:
            incidencias.append((codigo, "sin_ficha_todofp", denominacion))

        if rotulo.upper().startswith("TÍTULO PROFESIONAL BÁSICO"):
            titulacion = "Título Profesional Básico"
        elif rotulo.upper().startswith("TÉCNICO SUPERIOR"):
            titulacion = "Técnico Superior"
        elif rotulo.upper().startswith("TÉCNICO"):
            titulacion = "Técnico"
        elif rotulo.lower().startswith("curso de especializaci"):
            titulacion = "Especialista" if nivel == 2 else "Máster de Formación Profesional"
        elif grado == "E":
            titulacion = "Especialista" if nivel == 2 else "Máster de Formación Profesional"

        cur = con.execute(
            """INSERT INTO ensenanzas (codigo_oficial, denominacion, denominacion_catalogo,
                   rotulo_oficial, grado, nivel, nivel_etiqueta, tipo_ensenanza,
                   titulacion_obtenida, duracion_horas, incluye_fct, estado_vigencia,
                   competencia_general, perfiles_profesionales, descripcion_sector,
                   familia_principal_id,
                   url_ficha_oficial, url_normativa, url_modificacion_norma, url_curriculo,
                   fuente_id, observaciones)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,'vigente',?,?,?,?,?,?,?,?,?,?)""",
            (codigo, denominacion, r["denominacion_catalogo"], rotulo, grado, nivel,
             NIVEL_TXT.get(nivel, ETIQUETA.get(nivel, "")), GRADO_TXT[grado], titulacion,
             duracion, incluye_fct, competencia, perfiles, sector, fam_principal,
             url_ficha, url_rd, url_mod, url_cur, "F2_TODOFP" if ficha else "F1_CATALOGO",
             r.get("observaciones_catalogo", "")))
        ens_ids[codigo] = cur.lastrowid
        con.execute("INSERT INTO ensenanza_familia (ensenanza_id, familia_id, es_principal) "
                    "VALUES (?,?,1)", (cur.lastrowid, fam_principal))
        # Familias adicionales indicadas en las observaciones del catálogo
        obs = r.get("observaciones_catalogo", "")
        m = re.search(r"incluida en la siguiente familia profesional:\s*(.+)$", obs, re.I)
        if m:
            otra = fam_ids.get(norm(m.group(1)))
            if otra and otra != fam_principal:
                con.execute("INSERT OR IGNORE INTO ensenanza_familia "
                            "(ensenanza_id, familia_id, es_principal) VALUES (?,?,0)",
                            (cur.lastrowid, otra))

    print(f"  ensenanzas insertadas: {len(ens_ids)}")

    # ---------- Enseñanza a la que pertenece cada ficha -------------------- #
    # Se resuelve una sola vez y de forma completa: incluye los títulos
    # enlazados por ALIAS_FICHAS y los títulos que el catálogo lista en varias
    # familias (cada familia tiene su propia ficha en TodoFP).
    ficha_a_codigo: dict[str, str] = {}
    ficha_de_codigo_inverso = {cf: cod for cod, cf in ficha_de_codigo.items()}
    codigo_de_clave = {clave_titulo(r["denominacion_catalogo"]): r["codigo_oficial"]
                       for r in catalogo}
    codigo_por_cola: dict[str, str] = {}
    for cod, cf in ficha_de_codigo.items():
        codigo_por_cola.setdefault(cf.split("/")[-1], cod)
    fichero_alias_a_codigo = {fichero.replace(".html", ""): cod
                              for cod, (fichero, _n) in ALIAS_FICHAS.items()}
    # Fichas de títulos LOGSE: se reconocen por su URL (/que-estudiar/logse/...).
    # Sólo pueden enlazarse mediante ALIAS_FICHAS explícito. Nunca por el respaldo
    # de coincidencia de URL, porque una ficha LOGSE y una LOE pueden compartir
    # slug (caso «prevencion-riesgos-profesionales») y sumarían sus módulos.
    claves_logse = {k for k, f in fichas.items()
                    if "/que-estudiar/logse/" in (f.get("url_ficha") or "")}
    for clave_ficha, f in fichas.items():
        codigo = ficha_de_codigo_inverso.get(clave_ficha)
        if codigo is None:
            codigo = codigo_de_clave.get(clave_titulo(f["rotulo_todofp"]))
        if codigo is None:
            codigo = fichero_alias_a_codigo.get(clave_ficha)
        if codigo is None and clave_ficha not in claves_logse:
            codigo = codigo_por_cola.get(clave_ficha.split("/")[-1])
        if codigo:
            ficha_a_codigo[clave_ficha] = codigo

    def eid_de_ficha(clave_ficha: str) -> int | None:
        codigo = ficha_a_codigo.get(clave_ficha)
        return ens_ids.get(codigo) if codigo else None

    # ---------- Normativas ------------------------------------------------- #
    normas = {}
    for r in catalogo:
        codigo = r["codigo_oficial"]
        ficha = fichas.get(ficha_de_codigo.get(codigo, ""), {})
        url_rd = ficha.get("url_real_decreto", "") if ficha else ""
        # Algunas fichas enlazan la norma con una ruta relativa del gestor de
        # contenidos de TodoFP; se convierte en URL absoluta para que el enlace
        # sea utilizable (no se altera el destino).
        if url_rd.startswith("/"):
            url_rd = BASE_TODOFP + url_rd
        if not url_rd:
            continue
        id_boe = ""
        m = re.search(r"BOE-([AB])-(\d{4})-(\d+)", url_rd)
        if m:
            id_boe = f"BOE-{m.group(1)}-{m.group(2)}-{m.group(3)}"
        norma_txt = ficha.get("norma_texto", "")
        num = ""
        mn = re.match(r"^Real Decreto (\d+/\d{4})", norma_txt)
        if mn:
            num = mn.group(1)
        clave = id_boe or url_rd
        if clave not in normas:
            # El título legible, el número y la fecha se toman del <title> del
            # documento del BOE, que es la fuente oficial. Si la norma no está
            # entre las descargadas, se conserva el texto de la ficha y no se
            # inventa nada.
            boe_titulo, boe_numero, boe_fecha = datos_norma_boe(id_boe, url_rd)
            num = boe_numero or num
            titulo_norma = boe_titulo or norma_txt or url_rd
            fecha = boe_fecha
            if not fecha:
                mf = re.search(r"de (\d+) de (\w+) de (\d{4})", norma_txt)
                if mf:
                    fecha = f"{mf.group(3)}-{mf.group(2)}-{int(mf.group(1)):02d}"
            cur = con.execute(
                "INSERT INTO normativas (id_boe, numero_norma, titulo, fecha, url_oficial, "
                "tipo_norma, fuente_id) VALUES (?,?,?,?,?,'real_decreto_establecimiento','F3_BOE')",
                (id_boe or None, num, titulo_norma, fecha, url_rd))
            normas[clave] = cur.lastrowid
        con.execute("UPDATE ensenanzas SET normativa_id=? WHERE codigo_oficial=?",
                    (normas[clave], codigo))

    # ---------- Módulos ----------------------------------------------------- #
    # Los códigos oficiales de módulo los publica el BOE. TodoFP sólo los
    # muestra en algunos módulos, así que se completan así:
    #   1) por denominación normalizada exacta,
    #   2) por coincidencia posicional cuando el título tiene el mismo número
    #      de módulos en el BOE y en TodoFP,
    #   3) por similitud de denominación (>= 0,85).
    boe_por_id: dict[str, list[dict]] = {}
    for m in boe_modulos:
        boe_por_id.setdefault(m["id_boe"], []).append(m)

    normas_por_titulo: dict[str, str] = {}
    for r in catalogo:
        codigo = r["codigo_oficial"]
        ficha = fichas.get(ficha_de_codigo.get(codigo, ""), {})
        url_rd = ficha.get("url_real_decreto", "") if ficha else ""
        mn = re.search(r"(BOE-[AB]-\d{4}-\d+)", url_rd)
        if mn:
            normas_por_titulo[codigo] = mn.group(1)

    codigo_por_nombre: dict[str, str] = {}
    for m in boe_modulos:
        codigo_por_nombre.setdefault(norm(m["denominacion"]), m["codigo"])

    def codigo_boe(codigo: str, denominacion: str) -> str:
        """Devuelve el código oficial del módulo según el BOE.

        Sólo se acepta la coincidencia por denominación (exacta o muy parecida).
        NO se usa la coincidencia por posición: casi todos los ciclos tienen
        12-14 módulos, así que emparejar por orden asigna códigos de otro título
        y produce datos falsos.
        """
        nombre_norm = norm(denominacion)
        if nombre_norm in codigo_por_nombre:
            return codigo_por_nombre[nombre_norm]
        mods = boe_por_id.get(normas_por_titulo.get(codigo, ""), [])
        if not mods:
            return ""
        mejor, punt = "", 0.0
        objetivo = set(nombre_norm.split())
        for m in mods:
            candidato = set(norm(m["denominacion"]).split())
            if not candidato or not objetivo:
                continue
            comun = len(objetivo & candidato)
            p = comun / max(len(objetivo), len(candidato))
            if p > punt:
                mejor, punt = m["codigo"], p
        return mejor if punt >= 0.9 else ""

    modulo_ids: dict[tuple, int] = {}
    modulo_por_nombre: dict[str, int] = {}      # nombre normalizado -> modulo_id
    n_rel = 0
    for m in modulos_todofp:
        clave_ficha = m["clave_ficha"]
        codigo = m["codigo"]
        den = m["denominacion"]
        nombre_norm = norm(den)
        eid = eid_de_ficha(clave_ficha)
        # Si la ficha no corresponde a ninguna enseñanza del catálogo (p. ej. una
        # ficha LOGSE que comparte slug con una LOE), sus módulos no se cargan:
        # así no se crean registros huérfanos ni se contaminan otros títulos.
        if eid is None:
            continue
        cod_en = ficha_a_codigo.get(clave_ficha, "")
        if not codigo:
            codigo = codigo_boe(cod_en, den)
        # Un módulo genérico (p. ej. «Formación en centros de trabajo») se comparte
        # entre títulos. Si el módulo tiene código oficial, ese código identifica
        # el módulo de forma inequívoca: dos grafías distintas con el mismo código
        # son el MISMO módulo y se unifican en un solo registro. La grafía que no
        # se usa como principal se conserva en `denominaciones_alternativas`.
        clave = ("c", codigo) if codigo else ("n", nombre_norm)
        # Si el módulo llega sin código pero ya existe otro registro con la misma
        # denominación (que sí tiene código), se reutiliza ese registro en lugar
        # de crear un duplicado por la diferencia de código.
        if not codigo and nombre_norm in modulo_por_nombre:
            clave = next((k for k, v in modulo_ids.items()
                          if v == modulo_por_nombre[nombre_norm]), clave)
        if clave not in modulo_ids:
            cur = con.execute(
                "INSERT INTO modulos (codigo, denominacion, horas, es_fct, es_optativo, fuente_id) "
                "VALUES (?,?,?,?,?,?)",
                (codigo or None, den, None, int(m["es_fct"] or 0),
                 int(m["optativo"] or 0), "F2_TODOFP" if m["codigo"] else "F3_BOE"))
            modulo_ids[clave] = cur.lastrowid
        else:
            mid = modulo_ids[clave]
            actual = con.execute("SELECT denominacion, denominaciones_alternativas FROM modulos "
                                 "WHERE modulo_id=?", (mid,)).fetchone()
            if actual and norm(actual[0]) != nombre_norm:
                alts = [a for a in (actual[1] or "").split(" ; ") if a]
                if den not in alts and norm(den) != norm(actual[0]):
                    alts.append(den)
                # la denominación más completa se queda como principal
                principal = den if len(den) > len(actual[0]) else actual[0]
                otras = [x for x in alts if norm(x) != norm(principal)]
                con.execute("UPDATE modulos SET denominacion=?, denominaciones_alternativas=? "
                            "WHERE modulo_id=?", (principal, " ; ".join(otras) or None, mid))
        if codigo and not m["codigo"]:
            con.execute("UPDATE modulos SET codigo=? WHERE modulo_id=? AND "
                        "(codigo IS NULL OR codigo='')", (codigo, modulo_ids[clave]))
        mid = modulo_ids[clave]
        modulo_por_nombre[nombre_norm] = mid
        if eid is None:
            continue
        con.execute(
            "INSERT OR IGNORE INTO ensenanza_modulo (ensenanza_id, modulo_id, curso, orden, horas) "
            "VALUES (?,?,?,?,?)",
            (eid, mid, m["curso"] or "", int(m["orden"]), None))
        n_rel += 1
    print(f"  módulos: {len(modulo_ids)} · relaciones título-módulo: {n_rel}")

    # ---------- Horas por módulo (BOE) ------------------------------------- #
    # El BOE publica la duración de cada módulo en su Anexo I, pero el texto
    # plano solo permite emparejarlas con los módulos de forma fiable cuando la
    # SUMA de esas duraciones coincide con la duración total documentada del
    # ciclo. Esa es la condición que se exige aquí. En los demás casos se deja
    # vacío: es preferible un hueco a un dato falso.
    modulos_con_horas = 0
    normas_por_id = {r["id_boe"]: r for r in leer("boe_normas.csv")}
    horas_por_norma: dict[str, list[dict]] = {}
    for m in boe_modulos:
        if m.get("horas_modulo"):
            horas_por_norma.setdefault(m["id_boe"], []).append(m)
    normas_validadas = set()
    for id_boe, lista in horas_por_norma.items():
        norma = normas_por_id.get(id_boe, {})
        total = norma.get("duracion_total_horas") or ""
        suma = sum(int(m["horas_modulo"]) for m in lista)
        mods_norma = [m for m in boe_modulos if m["id_boe"] == id_boe]
        if str(total) and suma == int(total) and len(lista) == len(mods_norma):
            normas_validadas.add(id_boe)
    for m in boe_modulos:
        if m["id_boe"] not in normas_validadas:
            continue
        clave = norm(m["denominacion"])
        mid = modulo_por_nombre.get(clave)
        if mid is None:
            # el módulo pudo unificarse con otra grafía: se busca también entre
            # las denominaciones alternativas conservadas
            fila_alt = con.execute(
                "SELECT modulo_id FROM modulos WHERE denominaciones_alternativas IS NOT NULL "
                "AND denominaciones_alternativas <> ''").fetchall()
            for (cand_id,) in fila_alt:
                alts = con.execute("SELECT denominaciones_alternativas FROM modulos "
                                   "WHERE modulo_id=?", (cand_id,)).fetchone()[0]
                if clave in {norm(a) for a in alts.split(" ; ") if a}:
                    mid = cand_id
                    break
        if mid is None:
            continue
        con.execute("UPDATE modulos SET horas=? WHERE modulo_id=? AND horas IS NULL",
                    (int(m["horas_modulo"]), mid))
        modulos_con_horas += 1
    print(f"  módulos con horas del BOE validadas: {modulos_con_horas} "
          f"({len(normas_validadas)} normas con suma coherente)")

    # ---------- Requisitos ------------------------------------------------ #
    n_req = 0
    for r in requisitos:
        eid = eid_de_ficha(r["clave_ficha"])
        if eid is None:
            continue
        tipo = "titulacion_concreta" if r["acceso_denominacion"] else "requisito_general"
        con.execute("INSERT INTO requisitos_acceso (ensenanza_id, orden, texto, tipo, fuente_id) "
                    "VALUES (?,?,?,?, 'F2_TODOFP')",
                    (eid, int(r["orden"]), r["texto"], tipo))
        n_req += 1
    print(f"  requisitos de acceso: {n_req}")

    # ---------- Acceso a cursos de especialización ------------------------ #
    # índice: denominación normalizada (+nivel) -> código de ciclo
    indice_ciclos: dict[str, str] = {}
    tokens_ciclos: list[tuple[set[str], str]] = []
    for r in catalogo:
        if r["grado"] != "D":
            continue
        clave = clave_titulo(r["denominacion_catalogo"])
        indice_ciclos.setdefault(clave, r["codigo_oficial"])
        tokens_ciclos.append((set(norm(clave_titulo(r["denominacion_catalogo"])).split()),
                              r["codigo_oficial"]))

    def buscar_ciclo(texto: str) -> tuple[str | None, str]:
        """Busca el ciclo por clave exacta y, si no, por solapamiento de palabras
        (cubre erratas de la ficha oficial como «Mecatrónica Industria»)."""
        exacto = indice_ciclos.get(clave_titulo(texto))
        if exacto:
            return exacto, "exacta"
        alias = ALIAS_ACCESO.get(clave_titulo(texto))
        if alias:
            exacto = indice_ciclos.get(clave_titulo(alias))
            if exacto:
                return exacto, "alias"
        objetivo = set(norm(clave_titulo(texto)).split())
        if not objetivo:
            return None, ""
        mejor, mejor_punt = None, 0.0
        for tokens, codigo in tokens_ciclos:
            if not tokens:
                continue
            comun = len(objetivo & tokens)
            # Cobertura del título corto y del catálogo: tolera que una de las
            # dos grafías repita o añada alguna palabra (p. ej. «Eficiencia
            # Energética y Eficiencia Solar Térmica» frente a «… y Energía …»).
            punt = max(comun / len(objetivo), comun / len(tokens))
            if punt > mejor_punt:
                mejor, mejor_punt = codigo, punt
        if mejor_punt >= 0.75:
            return mejor, "aproximada"
        return None, ""
    n_acc = 0
    sin_emparejar: list[str] = []
    for r in requisitos:
        if not r["acceso_denominacion"]:
            continue
        eid = eid_de_ficha(r["clave_ficha"])
        if eid is None:
            continue
        objetivo, modo = buscar_ciclo(r["acceso_denominacion"])
        if objetivo is None:
            sin_emparejar.append(r["acceso_denominacion"])
            continue
        con.execute(
            "INSERT OR IGNORE INTO acceso_especializacion "
            "(curso_id, ciclo_id, nivel_ciclo, texto_fuente, fuente_id) VALUES (?,?,?,?, 'F2_TODOFP')",
            (eid, ens_ids[objetivo], r["acceso_nivel"], r["texto"]))
        n_acc += 1
    print(f"  relaciones de acceso ciclo -> curso de especialización: {n_acc}")
    if sin_emparejar:
        print(f"  aviso: {len(set(sin_emparejar))} denominaciones de acceso no emparejadas")

    # ---------- Continuación ---------------------------------------------- #
    n_cont = 0
    for r in continuacion:
        eid = eid_de_ficha(r["clave_ficha"])
        if eid is None:
            continue
        con.execute("INSERT INTO continuacion_estudios (ensenanza_id, orden, texto, fuente_id) "
                    "VALUES (?,?,?, 'F2_TODOFP')", (eid, int(r["orden"]), r["texto"]))
        n_cont += 1
    print(f"  líneas de continuación de estudios: {n_cont}")

    con.commit()

    # ---------- Verificación rápida de integridad -------------------------- #
    fk = con.execute("PRAGMA foreign_key_check").fetchall()
    print(f"  violaciones de clave foránea: {len(fk)}")
    con.execute("PRAGMA optimize")
    con.close()

    (PROCESADOS / "db_construccion.json").write_text(json.dumps(
        {"ensenanzas": len(ens_ids), "modulos": len(modulo_ids), "relaciones_modulo": n_rel,
         "requisitos": n_req, "accesos_especializacion": n_acc,
         "continuacion": n_cont, "normativas": len(normas),
         "violaciones_fk": len(fk),
         "incidencias": [list(i) for i in incidencias]},
        ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nBase de datos: {DB}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
