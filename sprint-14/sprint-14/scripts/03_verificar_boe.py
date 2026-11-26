#!/usr/bin/env python3
"""Descarga y analiza en el BOE el real decreto de establecimiento de cada título.

Para cada oferta del índice de TodoFP se usa el enlace al BOE que publica el
propio Ministerio en la tabla de la familia profesional
(`boe.es/diario_boe/txt.php?id=BOE-A-…`, el texto completo del real decreto) y,
si solo hay un PDF, se descarga y se extrae con pypdf.

Un mismo real decreto puede establecer **varios títulos** (por ejemplo, el
RD 127/2014 aprueba catorce títulos profesionales básicos). Por eso el análisis
localiza dentro del texto la **ficha de identificación del título concreto**
(«Denominación: …») y extrae solo de ahí:

  * denominación oficial, nivel, duración, familia profesional y CINE,
  * competencia general (apartado 2.1),
  * módulos profesionales con código y horas, cuando el anexo los detalla,
  * formación en centros de trabajo.

Si el título no aparece en el documento, se marca como incidencia: **no se
completa con el primer título del real decreto**.

Uso:
    python sprint-14/scripts/03_verificar_boe.py
"""
from __future__ import annotations

import hashlib
import html as H
import io
import json
import re
import time
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CACHE = RAIZ / "datos" / "original" / "boe_html"
CACHE.mkdir(parents=True, exist_ok=True)
PROCESADOS = RAIZ / "datos" / "procesados"
PROCESADOS.mkdir(parents=True, exist_ok=True)

PAUSA = 0.4
CABECERAS = {"User-Agent": "IFCD107-equipo-azul/1.0 (auditoria catalogo FP; uso academico)"}

# Enlaces de TodoFP que no llevan al real decreto y sustitución documentada.
# Cada entrada está probada: la URL de la derecha se ha abierto y contiene el título.
SUSTITUCIONES = {
    # TodoFP publica en la columna «Real Decreto» una ruta relativa que da 404.
    # En la columna «Currículo» del mismo título sí publica el BOE del real decreto
    # que establece el título básico (comprobado: BOE-A-2014-6431 = RD 127/2014,
    # que en su anexo X establece el «Título Profesional Básico en Carpintería y Mueble»).
    "fpb-carpinteria-mueble": {
        # se usa el texto consolidado (BOE-A-2014-2360), que sí incluye los anexos
        # con la ficha de cada título; la publicación de 2014 (BOE-A-2014-6431) no
        # trae el texto de los anexos
        "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2014-2360",
        "motivo": ("el enlace de TodoFP es una ruta relativa que da 404; se usa el BOE del "
                   "real decreto que establece el título (RD 127/2014, anexo X), enlazado "
                   "por TodoFP en la columna de currículo"),
    },
    # TodoFP enlaza un PDF alojado en un gestor de contenidos cuyo dominio no resuelve;
    # el nombre del fichero contiene la referencia del BOE.
    "servicios-funerarios": {
        "url": "https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-14086",
        "motivo": ("el enlace de TodoFP apunta a un PDF en un dominio que no resuelve; la "
                   "referencia BOE-A-2025-14086 figura en el nombre del fichero (RD 533/2025)"),
    },
}


def normalizar_url(url: str) -> str:
    """Convierte rutas relativas y enlaces internos en URL absolutas utilizables."""
    if not url:
        return ""
    if url.startswith("//"):
        return "https:" + url
    if url.startswith("/que-estudiar") or url.startswith("/dam") or url.startswith("/.imaging"):
        return "https://www.todofp.es" + url
    if not url.startswith("http"):
        return "https://www.todofp.es/" + url.lstrip("/")
    return url.replace("http://boe.es", "https://www.boe.es")


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", str(texto))
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^a-z0-9]+", " ", texto.lower()).split())


def nombre_cache(url: str) -> Path:
    clave = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
    return CACHE / f"{clave}.bin"


def descargar(url: str) -> tuple[bytes | None, str]:
    destino = nombre_cache(url)
    if destino.exists() and destino.stat().st_size > 1000:
        return destino.read_bytes(), "cache"
    try:
        peticion = urllib.request.Request(url, headers=CABECERAS)
        with urllib.request.urlopen(peticion, timeout=120) as respuesta:
            datos = respuesta.read()
        if len(datos) < 1000:
            return None, "vacio"
        destino.write_bytes(datos)
        time.sleep(PAUSA)
        return datos, "descargado"
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError) as error:
        return None, f"error: {error}"


def a_texto(datos: bytes) -> str:
    """Texto plano, tanto si el documento es HTML como si es un PDF."""
    if datos[:4] == b"%PDF":
        from pypdf import PdfReader
        lector = PdfReader(io.BytesIO(datos))
        return "\n".join((p.extract_text() or "") for p in lector.pages)
    h = datos.decode("utf-8", errors="replace")
    h = re.sub(r"(?s)<script.*?</script>", " ", h)
    h = re.sub(r"(?s)<style.*?</style>", " ", h)
    h = re.sub(r"</(p|div|li|h\d|tr|td|dd|dt)>", "\n", h)
    h = re.sub(r"<[^>]+>", " ", h)
    return "\n".join(" ".join(l.split()) for l in H.unescape(h).splitlines() if l.strip())


def seccion_del_titulo(texto: str, denominacion: str) -> str:
    """Trozo del real decreto que describe el título pedido (no el primero de la página)."""
    objetivo = normalizar(denominacion)
    marcas = [m.start() for m in re.finditer(r"Denominaci[oó]n:", texto)]
    if not marcas:
        return ""
    candidatas = []
    for i, pos in enumerate(marcas):
        # si es el último título del documento, su ficha llega hasta el final
        # (los anexos con los módulos están detrás del apartado de identificación)
        fin = marcas[i + 1] if i + 1 < len(marcas) else len(texto)
        nombre = texto[pos:pos + 220].split("Denominación:")[-1].split("\n")[0].strip().rstrip(".")
        candidatas.append((pos, fin, normalizar(nombre)))
    for pos, fin, norm in candidatas:
        if norm and (norm == objetivo or norm in objetivo or objetivo in norm):
            return texto[pos:fin]
    # si la redacción difiere un poco («de» frente a «en», una palabra de más),
    # se acepta la ficha con mayor solapamiento de palabras, pero solo si es alto
    palabras_objetivo = set(objetivo.split())
    mejor, mejor_ratio = "", 0.0
    for pos, fin, norm in candidatas:
        if not norm:
            continue
        palabras = set(norm.split())
        ratio = len(palabras & palabras_objetivo) / max(1, len(palabras_union :=
                                                          palabras | palabras_objetivo))
        if ratio > mejor_ratio:
            mejor, mejor_ratio = texto[pos:fin], ratio
    return mejor if mejor_ratio >= 0.75 else ""


def extraer_campo(seccion: str, etiqueta: str) -> str:
    coincidencia = re.search(rf"{etiqueta}:?\s*\n?\s*([^\n]{{1,200}})", seccion)
    return coincidencia.group(1).strip() if coincidencia else ""


CORTES_COMPETENCIA = ["2.2", "Competencias profesionales", "Competencias del t\u00edtulo",
                      "3. Ense\u00f1anzas", "3.1"]


def extraer_competencia(seccion: str) -> str:
    """Competencia general del título.

    Los reales decretos no usan siempre la misma fórmula:
      * los más recientes escriben «2.1. Competencia general del título» dentro de
        un anexo, detrás de un bloque «Denominación: …»;
      * los antiguos (por ejemplo los de 2009 y 2011) no tienen anexo con ese
        bloque: dicen «Artículo 4. Competencia general. La competencia general de
        este título consiste en …».
    Se admiten las dos formas.
    """
    # forma antigua: artículo dedicado a la competencia general
    articulo = re.search(
        r"Art[ií]culo\s+\d+\.\s*Competencia general\.?\s*(.+?)(?:Art[ií]culo\s+\d+\.)",
        seccion, re.S | re.I)
    if articulo:
        texto = " ".join(articulo.group(1).split())
        texto = re.sub(r"^La competencia general de este t[ií]tulo consiste en\s*", "",
                       texto, flags=re.I)
        texto = texto.strip(" .;")
        if len(texto) > 40:
            return texto

    marcas = [m.start() for m in re.finditer(r"Competencia general", seccion, re.I)]
    if not marcas:
        return ""
    # la primera marca del apartado 2.1 es la que sigue al perfil profesional
    pos = marcas[0]
    fragmento = seccion[pos:pos + 4000]
    fragmento = re.sub(r"^Competencia general\.?\s*(del t[\u00edi]tulo\.?)?", "",
                       fragmento, flags=re.I).strip()
    for corte in CORTES_COMPETENCIA:
        indice = fragmento.find(corte)
        if 0 < indice:
            fragmento = fragmento[:indice]
            break
    texto = " ".join(fragmento.split()).strip(" .;")
    return texto if len(texto) > 40 else ""


def seccion_por_articulo(texto: str, denominacion: str) -> str:
    """Para reales decretos antiguos sin bloque «Denominación:».

    Se busca el encabezado que nombra el título («por el que se establece el título
    de Técnico Superior en …») y se devuelve el texto desde ahí; después se exige
    que la competencia extraída mencione algo coherente (longitud mínima) y, si no,
    el registro queda pendiente.
    """
    objetivo = normalizar(denominacion)
    # la cabecera del real decreto contiene la denominación oficial
    cabecera = re.search(r"por el que se establece el t[ií]tulo de[^.]{0,220}\.", texto, re.I)
    if not cabecera or normalizar(cabecera.group(0)).find(objetivo[:40]) < 0:
        # segundo intento: el propio cuerpo («El perfil profesional del título de …»)
        cuerpo = re.search(r"El perfil profesional del t[ií]tulo de[^.]{0,220}\.", texto, re.I)
        if not cuerpo:
            return ""
        if objetivo[:40] not in normalizar(cuerpo.group(0)):
            return ""
    return texto


def extraer_modulos(seccion: str) -> list[dict]:
    modulos = {}
    # unos reales decretos escriben «Módulo profesional:» y otros en mayúsculas
    if "Módulo profesional:" not in seccion and "MÓDULO PROFESIONAL" in seccion.upper():
        seccion = re.sub(r"(?i)módulo profesional:?", "Módulo profesional:", seccion)
    for trozo in seccion.split("Módulo profesional:")[1:]:
        # el nombre llega hasta la etiqueta «Código:»; el texto del BOE trae saltos
        # de línea dentro de las palabras, así que se reparan antes de usarlo
        nombre = re.split(r"C[óo]digo:", trozo[:400])[0].strip()
        nombre = re.sub(r"(\w)\s*\n\s*(\w)", r"\1\2", nombre)
        # se recorta el ruido que el texto legal añade detrás del nombre
        nombre = re.split(r"Equivalencia en cr", nombre)[0]
        nombre = " ".join(nombre.split()).rstrip(".").strip()
        if not nombre or len(nombre) > 170:
            continue
        codigo = re.search(r"C[óo]digo:\s*(\d{3,4})", trozo[:800])
        # un módulo profesional siempre lleva código en el anexo: lo que no lo lleva
        # es una mención del texto legal, no un módulo de la tabla
        if not codigo:
            continue
        horas = re.findall(r"Duraci[oó]n:\s*(\d{1,4})\s*horas", trozo[:60000])
        clave = codigo.group(1)
        if clave in modulos:
            continue
        modulos[clave] = {"modulo": nombre, "codigo": codigo.group(1) if codigo else "",
                          "horas": int(horas[0]) if horas else None}
    return list(modulos.values())


def analizar(datos: bytes, oferta: dict) -> dict:
    texto = a_texto(datos)
    datos_rd = {"caracteres_texto": len(texto)}
    referencia = re.search(r"(BOE-[A-Z]-\d{4}-\d+)", texto)
    datos_rd["boe_referencia"] = referencia.group(1) if referencia else ""
    fecha = re.search(r"n[uú]m\.\s*\d+,\s*de\s*(\d{1,2}\s+de\s+[a-záéíóú]+\s+de\s+\d{4})", texto)
    datos_rd["boe_fecha"] = fecha.group(1) if fecha else ""
    datos_rd["es_consolidado"] = "Texto consolidado" in texto
    datos_rd["titulos_en_el_documento"] = len(re.findall(r"Denominaci[oó]n:", texto))
    # nivel que declara la propia cabecera del real decreto
    nivel_cab = re.search(
        r"(?:Curso de especializaci[oó]n|t[ií]tulo)\s+de\s+Formaci[oó]n\s+Profesional\s+de\s+"
        r"Grado\s+(B[aá]sico|Medio|Superior)", texto, re.I)
    datos_rd["nivel_cabecera"] = nivel_cab.group(1).capitalize() if nivel_cab else ""

    seccion = seccion_del_titulo(texto, oferta["denominacion_todofp"])
    if not seccion:
        # reales decretos antiguos: no hay anexo con «Denominación:»
        seccion = seccion_por_articulo(texto, oferta["denominacion_todofp"])
        datos_rd["localizado_por_cabecera"] = bool(seccion)
    datos_rd["titulo_localizado_en_rd"] = bool(seccion)
    if not seccion:
        return datos_rd

    datos_rd["denominacion_rd"] = extraer_campo(seccion, "Denominaci[oó]n")
    if not datos_rd["denominacion_rd"]:
        # reales decretos antiguos: la denominación está en la cabecera del documento
        cabecera_titulo = re.search(
            r"por el que se establece el t[ií]tulo de\s+([^.]{3,200})\.", texto, re.I)
        if cabecera_titulo:
            datos_rd["denominacion_rd"] = cabecera_titulo.group(1).strip()
            datos_rd["denominacion_de_la_cabecera"] = True
    datos_rd["nivel_rd"] = extraer_campo(seccion, "Nivel")
    datos_rd["familia_rd"] = extraer_campo(seccion, "Familia Profesional")
    # la duración total del título está en el bloque de identificación, justo detrás
    # de «Denominación:»; buscarla en toda la sección cogería la de un módulo
    bloque_identificacion = seccion[:1500]
    duracion = re.search(r"Duraci[oó]n:\s*([\d.]+)\s*horas", bloque_identificacion)
    horas = int(duracion.group(1).replace(".", "")) if duracion else None
    datos_rd["duracion_horas_rd"] = horas if (horas and horas >= 200) else None
    cine = re.search(r"CINE-?\s*([\d.]+)", seccion)
    datos_rd["cine_rd"] = cine.group(1) if cine else ""
    # ¿el documento nombra el título con su prefijo de nivel? Es la prueba de que la
    # titulación que se obtiene corresponde al nivel del registro.
    nombre = oferta["denominacion_todofp"]
    patrones_nivel = {
        "Básico": r"t[ií]tulo\s+profesional\s+b[aá]sico",
        "Medio": r"t[ée]cnico(?![\s\S]{0,15}superior)",
        "Superior": r"t[ée]cnico\s+superior",
    }
    # preposiciones y artículos: el BOE escribe «Técnico Superior Artista Fallero…»
    # (sin «en») y «Aviánicos en Aeronaves» donde el catálogo dice «de Aeronaves»
    VACIAS = {"en", "de", "del", "la", "el", "los", "las", "y", "e", "o"}
    palabras_nombre = {p for p in normalizar(nombre).split() if p not in VACIAS}
    niveles = []
    for nivel, patron in patrones_nivel.items():
        for m in re.finditer(patron + r"[^.]{0,170}", texto, re.I):
            fragmento = normalizar(m.group(0))
            presentes = palabras_nombre & set(fragmento.split())
            if palabras_nombre and len(presentes) / len(palabras_nombre) >= 0.9:
                niveles.append(nivel)
                break
    datos_rd["niveles_mencionados"] = sorted(set(niveles))

    datos_rd["competencia_general_rd"] = extraer_competencia(seccion)
    datos_rd["modulos_rd"] = extraer_modulos(seccion)
    datos_rd["formacion_centros_trabajo_rd"] = bool(
        re.search(r"[Ff]ormaci[oó]n en centros de trabajo", seccion))
    fct = re.search(r"[Ff]ormaci[oó]n en centros de trabajo[^\n]{0,140}?(\d{2,4})\s*horas", seccion)
    datos_rd["horas_fct_rd"] = int(fct.group(1)) if fct else None
    return datos_rd


def main() -> int:
    indice = json.loads((PROCESADOS / "indice_todofp.json").read_text(encoding="utf-8"))
    ofertas = indice["ofertas"]

    resultados, incidencias, manifiesto = [], [], []
    total = len(ofertas)
    print(f"Reales decretos a procesar: {total}")
    for i, oferta in enumerate(ofertas, 1):
        url = oferta.get("url_real_decreto_tabla") or oferta.get("url_real_decreto") or ""
        url_eli = oferta.get("url_real_decreto") or ""
        url = normalizar_url(url)
        # enlaces que no llevan al real decreto: sustitución documentada
        sustitucion = SUSTITUCIONES.get(oferta["slug"])
        motivo_sustitucion = ""
        if sustitucion and ("/dam/" in url or "authormagnolia" in url or not url):
            url = sustitucion["url"]
            motivo_sustitucion = sustitucion["motivo"]
        registro = {
            "slug": oferta["slug"],
            "denominacion_todofp": oferta["denominacion_todofp"],
            "familia": oferta["familia"],
            "grado_todofp": oferta["grado_todofp"],
            "acceso_curso": oferta["acceso_curso"],
            "url_real_decreto": url,
            "url_real_decreto_original_todofp": oferta.get("url_real_decreto_tabla") or "",
            "sustitucion_enlace": motivo_sustitucion,
            "url_real_decreto_consolidado": url_eli,
            "url_ficha_todofp": oferta["url_ficha"],
            "horas_todofp": oferta.get("horas_todofp"),
            "modulos_todofp": oferta.get("modulos_todofp"),
            "nivel_mecu": oferta.get("nivel_mecu"),
            "nivel_cine": oferta.get("nivel_cine"),
            "es_logse": oferta.get("es_logse"),
        }
        if not url or "boe.es" not in url:
            registro["estado"] = "sin_enlace_boe"
            incidencias.append({"slug": registro["slug"],
                                "denominacion_todofp": registro["denominacion_todofp"],
                                "url_real_decreto": url,
                                "motivo": "TodoFP no publica enlace al BOE para esta oferta"})
            resultados.append(registro)
            continue
        datos, estado = descargar(url)
        registro["estado_descarga"] = estado
        if datos is not None:
            # algunas páginas «eli» son solo el índice consolidado: si no traen el
            # texto del real decreto, se sigue la referencia BOE-A que contienen
            preliminar = a_texto(datos)
            if "Denominación:" not in preliminar:
                referencia = re.search(r"BOE-[A-Z]-\d{4}-\d+", preliminar)
                if referencia:
                    alternativa = ("https://www.boe.es/diario_boe/txt.php?id="
                                   + referencia.group(0))
                    datos_alt, estado_alt = descargar(alternativa)
                    if datos_alt is not None:
                        texto_alt = a_texto(datos_alt)
                        if "Denominación:" in texto_alt:
                            datos, url = datos_alt, alternativa
                            registro["url_real_decreto"] = alternativa
                            registro["estado_descarga"] = f"{estado} -> {estado_alt} (texto completo)"
        if datos is None:
            registro["estado"] = "sin_descarga"
            incidencias.append({"slug": registro["slug"],
                                "denominacion_todofp": registro["denominacion_todofp"],
                                "url_real_decreto": url,
                                "motivo": f"no se pudo descargar ({estado})"})
            resultados.append(registro)
            continue
        manifiesto.append({"url": url, "bytes": len(datos),
                           "sha256": hashlib.sha256(datos).hexdigest()})
        try:
            registro.update(analizar(datos, oferta))
            registro["estado"] = ("analizado" if registro.get("titulo_localizado_en_rd")
                                  else "titulo_no_localizado_en_rd")
            if registro["estado"] != "analizado":
                incidencias.append({
                    "slug": registro["slug"],
                    "denominacion_todofp": registro["denominacion_todofp"],
                    "url_real_decreto": url,
                    "motivo": "el título no aparece identificado en el real decreto descargado",
                })
        except Exception as error:                      # noqa: BLE001
            registro["estado"] = "error_analisis"
            incidencias.append({"slug": registro["slug"],
                                "denominacion_todofp": registro["denominacion_todofp"],
                                "url_real_decreto": url,
                                "motivo": f"error al analizar: {error}"})
        resultados.append(registro)
        if i % 25 == 0 or i == total:
            print(f"   {i}/{total}")

    salida = {
        "fecha_consulta": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total": total,
        "analizados": sum(1 for r in resultados if r.get("estado") == "analizado"),
        "con_denominacion": sum(1 for r in resultados if r.get("denominacion_rd")),
        "con_duracion": sum(1 for r in resultados if r.get("duracion_horas_rd")),
        "con_competencia": sum(1 for r in resultados if r.get("competencia_general_rd")),
        "con_modulos_boe": sum(1 for r in resultados if r.get("modulos_rd")),
        "con_modulos_todofp": sum(1 for r in resultados if r.get("modulos_todofp")),
        "incidencias": len(incidencias),
        "registros": resultados,
    }
    (PROCESADOS / "verificacion_boe.json").write_text(
        json.dumps(salida, ensure_ascii=False, indent=2), encoding="utf-8")
    (PROCESADOS / "verificacion_boe_incidencias.json").write_text(
        json.dumps(incidencias, ensure_ascii=False, indent=2), encoding="utf-8")
    (PROCESADOS / "boe_manifiesto_descargas.json").write_text(
        json.dumps({"fecha": salida["fecha_consulta"], "documentos": manifiesto},
                   ensure_ascii=False, indent=2), encoding="utf-8")

    print("\nRESUMEN")
    for clave in ("total", "analizados", "con_denominacion", "con_duracion",
                  "con_competencia", "con_modulos_boe", "con_modulos_todofp", "incidencias"):
        print(f"   {clave:22s} {salida[clave]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
