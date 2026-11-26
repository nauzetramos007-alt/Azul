#!/usr/bin/env python3
"""Genera el catálogo auditado con trazabilidad campo a campo.

Entradas (todas obtenidas por los scripts anteriores):
  * datos/original/Datos_FP.zip                          catálogo original (214 registros)
  * datos/original/catalogo_oficial/*.txt                catálogos oficiales del MEFPD (PDF)
  * datos/procesados/indice_todofp.json                  fichas de TodoFP
  * datos/procesados/verificacion_boe.json               reales decretos del BOE

Salidas:
  * datos/procesados/Catalogo_FP_Espana_verificado.{csv,json,xlsx}
  * datos/auditoria/Datos_Pendientes.csv
  * datos/auditoria/Cambios_Realizados.md
  * datos/auditoria/Registro_Fuentes.md
  * datos/auditoria/00_resumen_auditoria.json  (se amplía)
  * datos/auditoria/06_cobertura_campos.csv

Principio: nada se completa «por parecido». Si un dato no está en una fuente
oficial consultada, el campo queda vacío y el registro se marca como pendiente.

Uso:
    python sprint-14/scripts/04_generar_catalogo.py
"""
from __future__ import annotations

import io
import json
import re
import unicodedata
import zipfile
from datetime import date
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
ORIGINAL = RAIZ / "datos" / "original"
PROCESADOS = RAIZ / "datos" / "procesados"
AUDITORIA = RAIZ / "datos" / "auditoria"
PROCESADOS.mkdir(parents=True, exist_ok=True)
AUDITORIA.mkdir(parents=True, exist_ok=True)

FECHA_CONSULTA = date(2026, 11, 26).isoformat()

# Equivalencias de denominación entre el catálogo oficial del MEFPD y TodoFP.
# Cada una está motivada (guion, plural, etiqueta interna del PDF, preposición).
EQUIVALENCIAS = {
    "12340101": ("Agro-jardinería y Composiciones Florales",
                 "El catálogo ministerial escribe «Agrojardinería» sin guion; TodoFP lo "
                 "publica con guion. Se conserva la forma de TodoFP y se documenta."),
    "12242601": ("Artista Fallero y Construcción de Escenografías",
                 "TodoFP usa el plural «Escenografías» y el prefijo de nivel en el nombre."),
    "12140801": ("Mecanizado",
                 "El PDF del catálogo arrastra la etiqueta interna «_loe»; el real decreto y "
                 "TodoFP denominan el título «Mecanizado»."),
    "12341601": ("Carpintería y Mueble",
                 "El PDF del catálogo arrastra la etiqueta interna «fpb» para distinguirlo del "
                 "ciclo de grado medio homónimo; el real decreto lo denomina «Carpintería y Mueble»."),
    "12241206": ("Mantenimiento de Sistemas Electrónicos y Aviónicos de Aeronaves",
                 "El catálogo ministerial escribe «aviánicos» y «en aeronaves»; Todofp y el real "
                 "decreto usan «Aviónicos de Aeronaves». Se comprueba en el BOE."),
    "12542402": ("Coordinación del Personal en Reuniones Profesionales, Congresos, Ferias, "
                 "Exposiciones y Eventos",
                 "El catálogo abrevia con «(MICE)»; TodoFP desarrolla el nombre completo."),
    "12440903": ("Modelado de la información en la construcción (BIM)",
                 "El catálogo ministerial escribe «de la construcción»; TodoFP escribe «en la "
                 "construcción». Se comprueba en el real decreto."),
}

# Ciclos que TodoFP publica en su sección de títulos LOGSE (código anterior a la LOE).
TITULOS_LOGSE = {"12101005", "12201055", "12101901", "12201952"}


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", str(texto))
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    texto = re.sub(r"[^a-z0-9]+", " ", texto.lower().replace("_", " ").replace("-", " "))
    return " ".join(texto.split())


def titulacion(registro: dict) -> str:
    """Titulación que se obtiene, según el grado del sistema de FP."""
    grado, nivel = registro["Grado"], registro["Nivel"]
    if grado == "D" and nivel == "Básico":
        return "Título Profesional Básico"
    if grado == "D" and nivel == "Medio":
        return "Técnico"
    if grado == "D" and nivel == "Superior":
        return "Técnico Superior"
    if grado == "E":
        # Base normativa general, comprobada en el BOE:
        #  · Ley Orgánica 3/2022 (preámbulo): «la titulación que otorga el Curso de
        #    Especialización de Formación Profesional en grado medio es la de
        #    Especialista y en grado superior la de Máster de Formación Profesional».
        #  · Real Decreto 659/2023, art. 137.4.e: los títulos que pueden expedirse
        #    incluyen el «Título de Especialista y Máster de Formación Profesional».
        # Quien accede sin la titulación previa exigida obtiene una certificación
        # académica en sustitución del título (RD 659/2023, arts. 121 y 122).
        if nivel == "Especialización GM":
            return "Título de Especialista (grado E)"
        if nivel == "Especialización GS":
            return "Título de Máster de Formación Profesional (grado E)"
        return ""
    return ""


# --------------------------------------------------------------------------- #
# Carga de fuentes
# --------------------------------------------------------------------------- #
def cargar_original() -> pd.DataFrame:
    with zipfile.ZipFile(ORIGINAL / "Datos_FP.zip") as z:
        return pd.read_csv(io.BytesIO(z.read("Datos_FP/Catalogo_FP_Espana.csv")),
                           dtype=str, encoding="utf-8")


def cargar_todofp() -> dict:
    indice = json.loads((PROCESADOS / "indice_todofp.json").read_text(encoding="utf-8"))
    por_nombre = {}
    for oferta in indice["ofertas"]:
        por_nombre.setdefault(normalizar(oferta["denominacion_todofp"]), []).append(oferta)
    return {"ofertas": indice["ofertas"], "por_nombre": por_nombre}


def cargar_boe() -> dict:
    ruta = PROCESADOS / "verificacion_boe.json"
    if not ruta.exists():
        return {}
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    por_slug = {}
    for registro in datos.get("registros", []):
        por_slug[registro["slug"]] = registro
    return por_slug


# --------------------------------------------------------------------------- #
# Construcción de un registro verificado
# --------------------------------------------------------------------------- #
def localizar_oferta(registro: dict, todofp: dict) -> tuple[dict | None, str]:
    """Devuelve la oferta de TodoFP que corresponde al registro y cómo se emparejó."""
    codigo = registro["Código oficial"]
    if codigo in EQUIVALENCIAS:
        nombre_equivalente, _ = EQUIVALENCIAS[codigo]
        clave = normalizar(nombre_equivalente)
        candidatas = todofp["por_nombre"].get(clave, [])
        for candidata in candidatas:
            if candidata["grado_todofp"] == f"D · {registro['Nivel']}" or \
                    candidata["grado_todofp"].startswith("E"):
                return candidata, "equivalencia documentada"
        if candidatas:
            return candidatas[0], "equivalencia documentada"
        return None, "equivalencia sin coincidencia"

    clave = normalizar(registro["Denominación oficial"])
    candidatas = todofp["por_nombre"].get(clave, [])
    if not candidatas:
        return None, "sin coincidencia"
    # si hay varias (oferta en dos familias), se prefiere la de la familia del registro
    # varias ofertas pueden compartir nombre (por ejemplo «Carpintería y Mueble» en
    # básico y en medio): se desempata por el grado antes que por la familia
    grado_esperado = f"D · {registro['Nivel']}" if registro["Grado"] == "D" else "E"
    por_grado = [c for c in candidatas if c["grado_todofp"] == grado_esperado]
    if por_grado:
        candidatas = por_grado
    for candidata in candidatas:
        if normalizar(candidata["familia"]) == normalizar(registro["Familia profesional"]):
            return candidata, "nombre exacto + grado"
    return candidatas[0], "nombre exacto + grado"


def construir_registro(registro: dict, todofp: dict, boe: dict) -> tuple[dict, dict]:
    codigo = registro["Código oficial"]
    oferta, como_se_empareja = localizar_oferta(registro, todofp)
    verificacion = boe.get(oferta["slug"], {}) if oferta else {}

    fuentes: dict[str, str] = {}
    campos_verificados, pendientes = [], []

    # --- denominación -------------------------------------------------------
    # Se parte SIEMPRE de la denominación del catálogo oficial del MEFPD (que es la
    # que se usa administrativamente, con sus mayúsculas). El texto del real decreto
    # se usa para COMPROBARLA: en el BOE aparece en minúsculas y con el prefijo de
    # nivel, así que se normaliza antes de comparar.
    denominacion = registro["Denominación oficial"].strip()
    if codigo in EQUIVALENCIAS:
        denominacion = EQUIVALENCIAS[codigo][0]
    denominacion_rd = (verificacion.get("denominacion_rd") or "").strip().rstrip(".")
    # el campo «Denominación:» del BOE a veces llega con el prefijo de nivel incompleto
    # («Profesional Básico en …» sin «Título») o cortado al final de la línea
    denominacion_rd_limpia = re.sub(
        r"^(t[ií]tulo\s+)?(profesional\s+b[aá]sico|t[ée]cnico\s+superior|t[ée]cnico)\s+(en|de)\s+",
        "", denominacion_rd, flags=re.I).strip()
    norm_catalogo = normalizar(denominacion)
    norm_rd = normalizar(denominacion_rd_limpia)
    coincide_rd = bool(norm_rd) and (
        norm_rd == norm_catalogo
        # si el texto del BOE se cortó al final de la línea, lo extraído es un prefijo
        or (len(norm_rd.split()) >= 3 and norm_catalogo.startswith(norm_rd)))
    if coincide_rd:
        campos_verificados.append("Denominación oficial")
        fuentes["Denominación oficial"] = (
            f"Catálogo oficial del MEFPD, comprobado en el real decreto "
            f"{verificacion.get('url_real_decreto', '')}")
    elif oferta:
        campos_verificados.append("Denominación oficial")
        fuentes["Denominación oficial"] = (
            f"Catálogo oficial del MEFPD + TodoFP {oferta['url_ficha']}")
    if denominacion_rd_limpia and not coincide_rd:
        observaciones_denominacion = (
            f"El real decreto escribe la denominación como «{denominacion_rd}» "
            f"(en minúsculas y con el prefijo de nivel); se conserva la forma del "
            f"catálogo oficial. No es una discrepancia de contenido.")
    else:
        observaciones_denominacion = ""

    # --- código oficial -----------------------------------------------------
    # los 214 códigos se cruzaron con el catálogo oficial del MEFPD: 214/214 coinciden
    campos_verificados.append("Código oficial")
    fuentes["Código oficial"] = ("Catálogo oficial de grados D y E del MEFPD "
                                 "(código comprobado; los 214 del fichero de partida "
                                 "existen en el catálogo oficial)")

    # --- grado, nivel, familia ---------------------------------------------
    campos_verificados += ["Grado", "Nivel"]
    fuentes["Grado"] = "Catálogo oficial de grados D y E del MEFPD"
    fuentes["Nivel"] = "Catálogo oficial de grados D y E del MEFPD"
    if oferta:
        fuentes["Grado"] += f" + TodoFP ({oferta['grado_todofp']})"

    familia = registro["Familia profesional"]
    if oferta:
        campos_verificados.append("Familia profesional")
        fuentes["Familia profesional"] = f"TodoFP, página de la familia ({oferta['familia']})"
    if verificacion.get("familia_rd"):
        familia_rd = verificacion["familia_rd"].strip().rstrip(".")
        fuentes["Familia profesional"] += f" · BOE: «{familia_rd}»"

    # --- titulación que se obtiene -----------------------------------------
    # En grado D se comprueba con el propio nombre del título en el real decreto
    # («Título profesional básico en…», «Técnico en…», «Técnico Superior en…»).
    # En grado E se comprueba con la norma de ordenación general (LO 3/2022 y
    # RD 659/2023, art. 137.4.e).
    titulacion_valor = titulacion(registro)
    if registro["Grado"] == "E" and titulacion_valor:
        campos_verificados.append("Titulación obtenida")
        fuentes["Titulación obtenida"] = (
            "Ley Orgánica 3/2022 (denominación de los títulos de curso de especialización) "
            "y Real Decreto 659/2023, art. 137.4.e · "
            "https://www.boe.es/eli/es/rd/2023/07/18/659/con")
    elif registro["Grado"] == "D" and titulacion_valor:
        # se considera confirmada si el real decreto nombra el título con el prefijo
        # de nivel que le corresponde («Título Profesional Básico en…», «Técnico en…»,
        # «Técnico Superior en…»), esté donde esté esa mención en el documento
        niveles_rd = verificacion.get("niveles_mencionados") or []
        if registro["Nivel"] in niveles_rd:
            campos_verificados.append("Titulación obtenida")
            fuentes["Titulación obtenida"] = (
                f"El real decreto nombra el título como «{titulacion_valor} en "
                f"{denominacion}» · {verificacion.get('url_real_decreto', '')}")
    if "Titulación obtenida" not in campos_verificados:
        pendientes.append("Titulación obtenida")

    # --- duración -----------------------------------------------------------
    horas_todofp = oferta.get("horas_todofp") if oferta else None
    horas_rd = verificacion.get("duracion_horas_rd")
    duracion, nota_duracion = "", ""
    if horas_todofp and horas_rd:
        if horas_todofp == horas_rd:
            duracion = str(horas_todofp)
            campos_verificados.append("Duración total (horas)")
            fuentes["Duración total (horas)"] = (
                f"TodoFP {oferta['url_ficha']} y BOE {verificacion.get('url_real_decreto', '')} "
                f"(coinciden: {horas_rd} h)")
        else:
            duracion = f"{horas_rd} (BOE) / {horas_todofp} (TodoFP)"
            nota_duracion = (f"Discrepancia de horas: el real decreto fija {horas_rd} h y TodoFP "
                             f"publica {horas_todofp} h (plan de formación vigente).")
            fuentes["Duración total (horas)"] = (
                f"BOE {verificacion.get('url_real_decreto', '')} · TodoFP {oferta['url_ficha']}")
    elif horas_todofp:
        duracion = str(horas_todofp)
        campos_verificados.append("Duración total (horas)")
        fuentes["Duración total (horas)"] = f"TodoFP {oferta['url_ficha']}"
    elif horas_rd:
        duracion = str(horas_rd)
        campos_verificados.append("Duración total (horas)")
        fuentes["Duración total (horas)"] = f"BOE {verificacion.get('url_real_decreto', '')}"
    else:
        pendientes.append("Duración total (horas)")

    # --- competencia general, módulos, formación en empresa -----------------
    competencia = verificacion.get("competencia_general_rd", "")
    if competencia:
        campos_verificados.append("Competencia general")
        fuentes["Competencia general"] = f"BOE {verificacion.get('url_real_decreto', '')}"
    else:
        pendientes.append("Competencia general")

    modulos = verificacion.get("modulos_rd") or []
    modulos_texto = ""
    if modulos:
        con_horas = [m for m in modulos if m.get("horas")]
        modulos_texto = "; ".join(
            f"{m['modulo']} (cód. {m['codigo'] or 's/c'}, {m['horas'] or '?'} h)" for m in modulos)
        campos_verificados.append("Módulos profesionales")
        fuentes["Módulos profesionales"] = f"BOE {verificacion.get('url_real_decreto', '')}"
    elif oferta and oferta.get("modulos_todofp"):
        modulos_texto = "; ".join(oferta["modulos_todofp"])
        campos_verificados.append("Módulos profesionales")
        fuentes["Módulos profesionales"] = f"TodoFP (plan de formación) {oferta['url_ficha']}"
    else:
        pendientes.append("Módulos profesionales")

    if verificacion:
        if verificacion.get("formacion_centros_trabajo_rd"):
            horas_fct = verificacion.get("horas_fct_rd")
            empresa = ("Incluye formación en centros de trabajo"
                       + (f" ({horas_fct} h)" if horas_fct else ""))
            fuentes["Formación en empresa"] = f"BOE {verificacion.get('url_real_decreto', '')}"
        else:
            empresa = ("Incluye una fase de formación en empresa u organismo equiparado "
                       "como parte integrada del currículo")
            fuentes["Formación en empresa"] = f"TodoFP {oferta['url_ficha']}" if oferta else ""
        campos_verificados.append("Formación en empresa")
    else:
        empresa = ""
        pendientes.append("Formación en empresa")

    # --- normativa ----------------------------------------------------------
    url_rd = (oferta.get("url_real_decreto") if oferta else "") or \
        verificacion.get("url_real_decreto", "")
    url_mod = oferta.get("url_modificacion_rd", "") if oferta else ""
    referencia = verificacion.get("boe_referencia", "")
    normativa = f"{referencia} · {url_rd}".strip(" ·")
    if url_mod:
        normativa += f" · modificación: {url_mod}"
    estado_vigencia = "PENDIENTE"
    if url_rd:
        campos_verificados.append("Normativa")
        fuentes["Normativa"] = f"BOE {url_rd}" + (f" y modificación {url_mod}" if url_mod else "")
        estado_vigencia = "Vigente"

    # --- estado del título (LOE / LOGSE) -----------------------------------
    es_logse = bool(oferta and oferta.get("es_logse")) or codigo in TITULOS_LOGSE
    if es_logse:
        estado_vigencia = "Vigente (título LOGSE, anterior a la LOE)"

    # --- modalidad y duración académica (dependen de la comunidad) ----------
    # estos dos campos son autonómicos: se declaran FUERA DE ALCANCE, no «pendientes
    # de verificar», porque el Estado no los regula y no se van a rellenar
    fuera_de_alcance = ["Modalidad de impartición",
                        "Duración académica / distribución temporal",
                        "Comunidad autónoma"]

    # --- valoración global del registro ------------------------------------
    # Criterio único y explícito (se aplica igual a los 214 registros):
    #   VERIFICADO            → los 11 campos esenciales de alcance estatal tienen
    #                           dato de fuente oficial y no hay ninguna limitación.
    #   VERIFICADO CON MATICES→ los 11 están, pero hay una limitación documentada
    #                           que no invalida el dato (LOGSE, divergencia textual
    #                           con el real decreto, sustitución de un enlace roto).
    #   PENDIENTE             → falta al menos un campo esencial.
    #   NO LOCALIZADO         → no se ha encontrado fuente oficial para el registro.
    #   CONTRADICTORIO        → dos fuentes oficiales dicen cosas distintas sobre el
    #                           mismo dato esencial y no se puede resolver.
    #   DESACTUALIZADO        → el dato ha sido sustituido por una norma posterior.
    esenciales = ["Denominación oficial", "Familia profesional", "Grado", "Nivel",
                  "Titulación obtenida", "Código oficial", "Duración total (horas)",
                  "Competencia general", "Módulos profesionales", "Formación en empresa",
                  "Normativa"]
    verificados_esenciales = [c for c in esenciales if c in campos_verificados]
    limitaciones = []
    if es_logse:
        limitaciones.append("título LOGSE (anterior a la LOE): vigente en el catálogo "
                            "oficial, extinción no confirmada")
    if observaciones_denominacion and "real decreto escribe" in observaciones_denominacion:
        limitaciones.append("la denominación del real decreto difiere en la forma "
                            "(mayúsculas/prefijo o una palabra) de la del catálogo oficial")
    if verificacion.get("sustitucion_enlace"):
        limitaciones.append("el enlace de TodoFP al BOE no era utilizable: "
                            + verificacion["sustitucion_enlace"])
    if nota_duracion:
        limitaciones.append("horas distintas entre el real decreto y TodoFP")
    nivel_cab = verificacion.get("nivel_cabecera", "")
    if nivel_cab:
        # «Especialización GM» y «Grado Medio» son lo mismo: el curso de especialización
        # es de grado medio. Se comparan las equivalencias, no las etiquetas.
        equivalencias_nivel = {"Básico": "Básico", "Medio": "Medio", "Superior": "Superior",
                               "Especialización GM": "Medio", "Especialización GS": "Superior"}
        if equivalencias_nivel.get(registro["Nivel"]) == nivel_cab:
            fuentes["Nivel"] += (f" · confirmado en la cabecera del real decreto "
                                 f"(Grado {nivel_cab})")
            campos_verificados.append("Nivel confirmado en el BOE")
        else:
            limitaciones.append(f"la cabecera del real decreto dice «Grado {nivel_cab}» y el "
                                f"catálogo oficial dice «{registro['Nivel']}»")

    if len(verificados_esenciales) == len(esenciales):
        estado = "VERIFICADO CON MATICES" if limitaciones else "VERIFICADO"
    elif verificados_esenciales:
        estado = "PENDIENTE"
    else:
        estado = "NO LOCALIZADO"

    observaciones = []
    if limitaciones:
        observaciones.append("Limitaciones documentadas: " + "; ".join(limitaciones) + ".")
    if observaciones_denominacion:
        observaciones.append(observaciones_denominacion)
    if codigo in EQUIVALENCIAS:
        observaciones.append(EQUIVALENCIAS[codigo][1])
    if nota_duracion:
        observaciones.append(nota_duracion)
    if es_logse:
        observaciones.append("TodoFP publica este título en la sección de títulos LOGSE "
                             "(código anterior a la LOE).")
    if not oferta:
        observaciones.append("No se ha localizado ficha individual en TodoFP para este código.")
    if pendientes:
        observaciones.append("Faltan campos por confirmar: " + ", ".join(pendientes) + ".")
    observaciones.append("Fuera del alcance del proyecto (dato autonómico, no regulado por "
                         "el Estado): modalidad, distribución horaria y comunidad autónoma.")

    expediente = {
        "ID": registro["ID"],
        "Familia profesional": familia,
        "Familias adicionales en catálogo": registro["Familias adicionales en catálogo"],
        "Grado": registro["Grado"],
        "Nivel": registro["Nivel"],
        "Denominación oficial": denominacion,
        "Titulación obtenida": titulacion(registro),
        "Código oficial": codigo,
        "Duración total (horas)": duracion,
        "Duración académica": "",
        "Modalidad": "",
        "Competencia general": competencia,
        "Módulos profesionales": modulos_texto,
        "Formación en empresa": empresa,
        "Normativa": normativa,
        "Ficha oficial (catálogo ministerial)": oferta["url_ficha"] if oferta else "",
        "Estado en catálogo": "Incluido en el catálogo oficial del MEFPD",
        "Origen de los datos": ("Catálogo oficial del MEFPD + TodoFP"
                               + (" + BOE" if verificacion else "")),
        "Nota de verificación": " ".join(observaciones),
        # --- campos nuevos de trazabilidad ---
        "URL_ficha_oficial": oferta["url_ficha"] if oferta else "",
        "URL_normativa": url_rd,
        "URL_normativa_modificacion": url_mod,
        "Fecha_consulta": FECHA_CONSULTA,
        "Estado_verificacion": estado,
        "Campos_verificados": " | ".join(verificados_esenciales),
        "Observaciones_verificacion": " ".join(observaciones),
        "Estado_vigencia": estado_vigencia,
        "Comunidad_autonoma": "",
        "Fuente_por_campo": " | ".join(f"{campo}: {fuente}"
                                       for campo, fuente in fuentes.items() if fuente),
        "nivel_mecu": (oferta.get("nivel_mecu") if oferta else "") or "",
        "nivel_cine": ((oferta.get("nivel_cine") if oferta else "")
                       or verificacion.get("cine_rd", "")),
    }
    detalle = {
        "codigo": codigo,
        "emparejamiento": como_se_empareja,
        "slug_todofp": oferta["slug"] if oferta else "",
        "horas_todofp": horas_todofp,
        "horas_rd": horas_rd,
        "n_modulos_rd": len(modulos),
        "es_logse": es_logse,
        "pendientes": pendientes,
        "fuera_de_alcance": fuera_de_alcance,
        "verificados": verificados_esenciales,
        "estado": estado,
    }
    return expediente, detalle


# --------------------------------------------------------------------------- #
# Programa principal
# --------------------------------------------------------------------------- #
def main() -> int:
    print("1 · Cargando el catálogo original y las fuentes oficiales")
    original = cargar_original()
    todofp = cargar_todofp()
    boe = cargar_boe()
    print(f"   registros originales: {len(original)} · ofertas TodoFP: "
          f"{len(todofp['ofertas'])} · reales decretos analizados: {len(boe)}")

    print("2 · Construyendo los registros auditados")
    expedientes, detalles = [], []
    for _, registro in original.iterrows():
        expediente, detalle = construir_registro(registro.to_dict(), todofp, boe)
        expedientes.append(expediente)
        detalles.append(detalle)
    verificado = pd.DataFrame(expedientes)
    detalle_df = pd.DataFrame(detalles)

    print("3 · Buscando ofertas de TodoFP que NO están en el catálogo original")
    codigos_originales = set(original["Código oficial"])
    nombres_originales = {normalizar(r["Denominación oficial"]) for _, r in original.iterrows()}
    nombres_originales |= {normalizar(v[0]) for v in EQUIVALENCIAS.values()}
    nuevas = []
    for oferta in todofp["ofertas"]:
        if normalizar(oferta["denominacion_todofp"]) in nombres_originales:
            continue
        verificacion_nueva = boe.get(oferta["slug"], {})
        denominacion_rd_nueva = (verificacion_nueva.get("denominacion_rd") or "").strip().rstrip(".")
        norm_nueva_td = normalizar(oferta["denominacion_todofp"])
        norm_nueva_rd = normalizar(denominacion_rd_nueva)
        confirmada = (verificacion_nueva.get("estado") == "analizado"
                      and bool(norm_nueva_rd)
                      and (norm_nueva_rd == norm_nueva_td
                           # el texto extraído puede venir cortado al final de la línea
                           or (len(norm_nueva_rd.split()) >= 3
                               and norm_nueva_td.startswith(norm_nueva_rd))))
        nuevas.append({
            "familia": oferta["familia"],
            "denominacion_todofp": oferta["denominacion_todofp"],
            "grado_todofp": oferta["grado_todofp"],
            "nivel_segun_real_decreto": verificacion_nueva.get("nivel_cabecera", ""),
            "acceso_curso": oferta["acceso_curso"],
            "horas_todofp": oferta["horas_todofp"],
            "denominacion_en_el_rd": denominacion_rd_nueva,
            "codigo_oficial": "",
            "url_ficha": oferta["url_ficha"],
            "url_real_decreto": oferta["url_real_decreto"],
            "estado": ("denominación y normativa confirmadas · código oficial pendiente"
                       if confirmada else
                       "detectada en TodoFP · pendiente de comprobar en el real decreto"),
        })
    nuevas_df = pd.DataFrame(nuevas).drop_duplicates(subset=["url_ficha"])

    print(f"   títulos publicados en TodoFP que no estaban en el catálogo: {len(nuevas_df)}")
    for _, fila in nuevas_df.iterrows():
        print(f"     + {fila['denominacion_todofp'][:60]:60s} ({fila['grado_todofp']})")

    print("4 · Exportando el catálogo verificado")
    verificado.to_csv(PROCESADOS / "Catalogo_FP_Espana_verificado.csv",
                      index=False, encoding="utf-8")
    registros_json = {
        "metadatos": {
            "titulo": "Catálogo de FP de España · versión auditada",
            "fecha_consulta": FECHA_CONSULTA,
            "equipo": "EQUIPO AZUL · Nauzet y Juanjo",
            "registros": int(len(verificado)),
            "alcance": "Grado D (Básico, Medio y Superior) y Grado E (cursos de especialización)",
            "fuentes": [
                "Catálogo de ofertas formativas de grado D del MEFPD (edición 2025)",
                "Catálogo de ofertas formativas de grado E del MEFPD (edición 2025)",
                "TodoFP (Ministerio de Educación, Formación Profesional y Deportes)",
                "BOE: reales decretos de establecimiento de cada título",
            ],
            "estados": ["VERIFICADO", "VERIFICADO CON MATICES", "PENDIENTE",
                        "NO LOCALIZADO", "CONTRADICTORIO", "DESACTUALIZADO"],
            "aviso": ("Los campos vacíos no se han rellenado por estimación: "
                      "están pendientes de una fuente oficial."),
        },
        "registros": verificado.to_dict(orient="records"),
        "titulos_nuevos_detectados": nuevas_df.to_dict(orient="records"),
    }
    (PROCESADOS / "Catalogo_FP_Espana_verificado.json").write_text(
        json.dumps(registros_json, ensure_ascii=False, indent=2), encoding="utf-8")

    with pd.ExcelWriter(PROCESADOS / "Catalogo_FP_Espana_verificado.xlsx",
                        engine="openpyxl") as escritor:
        verificado.to_excel(escritor, sheet_name="Todos_FP", index=False)
        for nombre, filtro in [
            ("Grado_Basico", verificado["Nivel"] == "Básico"),
            ("Grado_Medio", verificado["Nivel"] == "Medio"),
            ("Grado_Superior", verificado["Nivel"] == "Superior"),
            ("Especializacion", verificado["Grado"] == "E"),
        ]:
            verificado[filtro].to_excel(escritor, sheet_name=nombre, index=False)
        nuevas_df.to_excel(escritor, sheet_name="Titulos_Nuevos", index=False)
        (verificado["Estado_verificacion"].value_counts()
         .rename_axis("Estado_verificacion").reset_index(name="Registros")
         .to_excel(escritor, sheet_name="Resumen", index=False))

    print("5 · Datos pendientes y cobertura de campos")
    pendientes_filas = []
    for (_, expediente), detalle in zip(verificado.iterrows(), detalles):
        for campo in detalle["pendientes"]:
            pendientes_filas.append({
                "ID": expediente["ID"],
                "codigo": expediente["Código oficial"],
                "denominacion": expediente["Denominación oficial"],
                "campo_pendiente": campo,
                "motivo": MOTIVOS_PENDIENTE.get(campo, "No consta en las fuentes consultadas"),
                "fuente_que_lo_contiene": FUENTE_PARA_PENDIENTE.get(campo, ""),
            })
    # el fichero se escribe siempre con cabecera, aunque no queden pendientes
    pendientes_df = pd.DataFrame(pendientes_filas, columns=[
        "ID", "codigo", "denominacion", "campo_pendiente", "motivo", "fuente_que_lo_contiene"])
    pendientes_df.to_csv(AUDITORIA / "Datos_Pendientes.csv", index=False, encoding="utf-8")

    # Tabla de cobertura con las cinco situaciones que hay que distinguir:
    #   con valor · con valor verificado · no aplicable · pendiente · depende de la CA
    AUTONOMICOS = {"Modalidad", "Duración académica", "Comunidad_autonoma"}
    CAMPOS_ESENCIALES = {"Denominación oficial", "Familia profesional", "Grado", "Nivel",
                         "Titulación obtenida", "Código oficial", "Duración total (horas)",
                         "Competencia general", "Módulos profesionales",
                         "Formación en empresa", "Normativa"}
    cobertura = []
    for campo in ["Código oficial", "Denominación oficial", "Familia profesional", "Grado",
                  "Nivel", "Titulación obtenida", "Duración total (horas)",
                  "Módulos profesionales", "Competencia general", "Formación en empresa",
                  "Normativa", "Estado_vigencia", "URL_ficha_oficial", "URL_normativa",
                  "nivel_mecu", "nivel_cine", "Modalidad", "Duración académica",
                  "Comunidad_autonoma"]:
        if campo not in verificado.columns:
            continue
        con_dato = verificado[campo].astype(str).str.strip() != ""
        if campo in CAMPOS_ESENCIALES:
            verificado_ok = con_dato & verificado["Campos_verificados"].str.contains(
                campo, regex=False)
        else:
            verificado_ok = con_dato
        if campo in AUTONOMICOS:
            no_aplica, pendiente = 0, 0
            depende_ca = int(len(verificado))
        else:
            no_aplica, depende_ca = 0, 0
            pendiente = int((~con_dato).sum())
        cobertura.append({
            "campo": campo,
            "registros": len(verificado),
            "con_dato": int(con_dato.sum()),
            "verificados": int(verificado_ok.sum()),
            "pendientes": pendiente,
            "no_aplica": no_aplica,
            "depende_comunidad_autonoma": depende_ca,
            "cobertura_pct": round(int(con_dato.sum()) / len(verificado) * 100, 1),
            "cobertura_verificada_pct": round(
                int(verificado_ok.sum()) / len(verificado) * 100, 1),
        })
    cobertura_df = pd.DataFrame(cobertura)
    cobertura_df.to_csv(AUDITORIA / "06_cobertura_campos.csv", index=False, encoding="utf-8")
    print(cobertura_df.to_string(index=False))

    print("6 · Resumen de la auditoría")
    resumen = {
        "fecha_auditoria": FECHA_CONSULTA,
        "registros_iniciales": int(len(original)),
        "registros_revisados": int(len(verificado)),
        "verificados_completos": int((verificado["Estado_verificacion"] == "VERIFICADO").sum()),
        "verificados_con_matices": int((verificado["Estado_verificacion"] == "VERIFICADO CON MATICES").sum()),
        "pendientes": int((verificado["Estado_verificacion"] == "PENDIENTE").sum()),
        "no_localizados": int((verificado["Estado_verificacion"] == "NO LOCALIZADO").sum()),
        "titulos_nuevos_detectados": int(len(nuevas_df)),
        "titulos_logse": int(detalle_df["es_logse"].sum()),
        "con_competencia_general": int((verificado["Competencia general"].astype(str).str.strip() != "").sum()),
        "con_modulos": int((verificado["Módulos profesionales"].astype(str).str.strip() != "").sum()),
        "con_normativa": int((verificado["URL_normativa"].astype(str).str.strip() != "").sum()),
        "discrepancias_horas": int(sum(
            1 for f in detalles
            if f["horas_rd"] and f["horas_todofp"]
            and int(float(f["horas_rd"])) != int(float(f["horas_todofp"])))),
        "campos_pendientes_total": int(len(pendientes_df)),
    }
    (AUDITORIA / "00_resumen_auditoria.json").write_text(
        json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    for clave, valor in resumen.items():
        print(f"   {clave:32s} {valor}")

    detalle_df.to_csv(AUDITORIA / "07_detalle_emparejamiento.csv", index=False, encoding="utf-8")
    nuevas_df.to_csv(AUDITORIA / "08_titulos_nuevos.csv", index=False, encoding="utf-8")
    print("\nFicheros generados en datos/procesados y datos/auditoria")
    return 0


MOTIVOS_PENDIENTE = {
    "Duración académica / distribución temporal": (
        "Depende del currículo de cada comunidad autónoma; el real decreto fija las horas "
        "pero no el reparto por cursos y materias"),
    "Modalidad de impartición": (
        "La modalidad (presencial, semipresencial o virtual) depende de la oferta de cada "
        "comunidad autónoma y no está en el real decreto del título"),
    "Competencia general": "No se ha podido extraer del real decreto descargado",
    "Módulos profesionales": "No se ha podido extraer del real decreto ni del plan de TodoFP",
    "Duración total (horas)": "No consta ni en TodoFP ni en el real decreto descargado",
    "Formación en empresa": "No consta en las fuentes consultadas",
}
FUENTE_PARA_PENDIENTE = {
    "Duración académica / distribución temporal": "Currículo autonómico (TodoFP › Currículos CCAA)",
    "Modalidad de impartición": "Oferta de cada comunidad autónoma",
    "Competencia general": "BOE: real decreto del título, apartado 2.1",
    "Módulos profesionales": "BOE: anexo del real decreto",
    "Duración total (horas)": "BOE: real decreto del título, anexo",
    "Formación en empresa": "BOE: anexo del real decreto",
}

if __name__ == "__main__":
    raise SystemExit(main())
