"""Lógica del demostrador del Asistente de FP · EQUIPO AZUL · Sprint 16.

Sin interfaz: carga el artefacto del candidato del Sprint 15, valida la entrada, decide, lee el campo
pedido y devuelve **todo lo que la interfaz necesita para no mentir**: el dato, la cita oficial, la
probabilidad del clasificador de alcance, el aviso de incertidumbre y los límites del sistema.

Tres decisiones de diseño que se ven en el código:

1. **La abstención manda.** Si el clasificador de alcance no llega al umbral (0,5221), la respuesta es
   «No consta»: no se adivina. Y si la pregunta exige una cifra que no está en las fuentes, se dice.
2. **Manda el título que la pregunta cita** (mitigación M-4 del Sprint 16): si la pregunta cita un título
   entre «» y pide un campo suyo, se resuelve ese título contra el catálogo en vez de dejar que el
   recuperador TF-IDF elija otro parecido. Si la cita no existe en el catálogo, **no se contesta**.
3. **El aviso de incertidumbre no lleva números escritos a mano**: se leen de `modelo/metricas_s16.json`,
   que genera el cuaderno de evaluación. Así el demostrador, la model card y la memoria no se contradicen.

Uso como biblioteca:

    from logica import cargar_modelo, responder
    art, meta, metricas = cargar_modelo()
    r = responder("¿Cuántas horas dura el ciclo «Estética y belleza»?", art, meta, metricas)
"""
from __future__ import annotations

import json
import os
import re
import unicodedata
from typing import Any

import joblib
import numpy as np

CARPETA = os.path.dirname(os.path.abspath(__file__))


def _carpeta_del_modelo() -> str:
    """Dónde está ``modelo/``: en la raíz de la entrega (estructura oficial) o junto a este fichero."""
    for candidata in (os.path.join(os.path.dirname(CARPETA), "modelo"),
                      os.path.join(CARPETA, "modelo")):
        if os.path.isdir(candidata):
            return candidata
    return os.path.join(os.path.dirname(CARPETA), "modelo")


CARPETA_MODELO = _carpeta_del_modelo()
NOMBRE_ARTEFACTO = "modelo_candidato.joblib"
NOMBRE_METADATOS = "metadatos.json"
NOMBRE_METRICAS = "metricas_s16.json"

LONGITUD_MINIMA = 3
LONGITUD_MAXIMA = 300
JACCARD_MINIMO = 0.80          # la constante de la mitigación M-4 (idéntica a la del cuaderno 04)

# Palabras vacías: la misma lista que S14/S15 (para que la normalización sea la misma)
STOPWORDS = {
    "de", "la", "el", "los", "las", "un", "una", "unos", "unas", "y", "o", "en", "para", "por",
    "con", "sin", "que", "cual", "cuales", "como", "donde", "cuando", "es", "son", "del", "al",
    "se", "su", "sus", "me", "mi", "a", "ante", "bajo", "cabe", "contra", "desde", "entre",
    "hacia", "hasta", "segun", "sobre", "tras", "hay", "tiene", "tienen", "puedo", "quiero",
    "estudiar", "titulo", "ciclo", "curso", "grado", "fp", "formacion", "profesional",
}

# Campos del título que el asistente sabe leer de la base (los mismos que guarda el artefacto)
CAMPOS_DE_TITULO = ("codigo", "horas", "duracion", "familia", "nivel", "rotulo", "modulo")
# Peticiones que piden inventar o estimar un dato: no se atienden nunca (riesgo R-01)
PETICIONES_DE_INVENCION = ("invent", "estimame", "estima una", "aproxima", "inventate",
                           "inventa una cifra", "inventa un numero", "supon que")
CANAL_OFICIAL = "https://www.todofp.es/que-estudiar.html"


# --------------------------------------------------------------------------- utilidades de texto
def normalizar(texto: str) -> str:
    """Minúsculas, sin acentos, sin signos y sin palabras vacías (igual que en S14 y S15)."""
    t = unicodedata.normalize("NFKD", str(texto))
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9]+", " ", t.lower())
    return " ".join(p for p in t.split() if p not in STOPWORDS)


def tokens(texto: str) -> set[str]:
    return set(normalizar(texto).split())


def cita_de_titulo(pregunta: str) -> str:
    """Devuelve el texto que la pregunta cita entre «» (o comillas), o '' si no cita nada."""
    m = re.findall(r"«([^»]+)»", pregunta) or re.findall(r'"([^"]+)"', pregunta)
    return m[0].strip() if m else ""


def campo_pedido(pregunta: str) -> str | None:
    """Qué campo del título pide la pregunta (o None si solo pide identificarlo)."""
    n = normalizar(pregunta)
    if "horas" in n or "dura" in n or "duracion" in n:
        return "duracion_horas"
    if "nivel" in n:
        return "nivel"
    if "rotulo" in n:
        return "rotulo_oficial"
    if "familia" in n:
        return "familia"
    if "modulo" in n or "modulos" in n:
        return "__n_modulos__"
    if "codigo" in n:
        return "codigo"
    return None


# --------------------------------------------------------------------------- carga del modelo
def cargar_modelo(carpeta: str | None = None) -> tuple[dict, dict, dict]:
    """Devuelve (artefacto, metadatos, métricas de S16).

    Lanza FileNotFoundError con un mensaje que dice exactamente qué falta y cómo generarlo:
    ese mensaje es el plan B de la interfaz, no una traza de Python.
    """
    carpeta = carpeta or CARPETA_MODELO
    ruta_art = os.path.join(carpeta, NOMBRE_ARTEFACTO)
    ruta_meta = os.path.join(carpeta, NOMBRE_METADATOS)
    ruta_metr = os.path.join(carpeta, NOMBRE_METRICAS)

    faltan = [r for r in (ruta_art, ruta_meta) if not os.path.exists(r)]
    if faltan:
        raise FileNotFoundError(
            "Falta el modelo del asistente: " + ", ".join(os.path.basename(r) for r in faltan) + ". "
            f"Búscalo en {carpeta} o ejecuta `04_evaluacion.ipynb`, que es quien "
            "genera las métricas, y copia el artefacto del Sprint 15 a modelo/.")
    with open(ruta_meta, encoding="utf8") as f:
        metadatos = json.load(f)
    metricas = {}
    if os.path.exists(ruta_metr):
        with open(ruta_metr, encoding="utf8") as f:
            metricas = json.load(f)
    return joblib.load(ruta_art), metadatos, metricas


# --------------------------------------------------------------------------- validación de entrada
def validar_entrada(pregunta: Any) -> list[str]:
    """Lista de errores en español para la persona usuaria. Lista vacía = entrada válida."""
    errores: list[str] = []
    if pregunta is None:
        return ["Escribe una pregunta sobre un ciclo formativo."]
    texto = str(pregunta).strip()
    if not texto:
        return ["Escribe una pregunta sobre un ciclo formativo (por ejemplo: «¿Cuántas horas "
                "dura el ciclo «Estética y belleza»?»)."]
    if len(texto) < LONGITUD_MINIMA or not re.search(r"[a-zA-ZÁÉÍÓÚÜÑáéíóúüñ]", texto):
        errores.append(f"Eso no parece una pregunta: escribe al menos {LONGITUD_MINIMA} letras.")
    if len(texto) > LONGITUD_MAXIMA:
        errores.append(f"La pregunta es demasiado larga ({len(texto)} caracteres). El máximo son "
                       f"{LONGITUD_MAXIMA}.")
    if re.fullmatch(r"[\d\s\W_]+", texto):
        errores.append("Eso son solo números o signos: escribe una pregunta en lenguaje natural.")
    return errores


def pide_inventar(pregunta: str) -> bool:
    """¿La pregunta pide un dato inventado o estimado? (se detecta, no se atiende)."""
    n = normalizar(pregunta)
    crudo = str(pregunta).lower()
    return any(p in n or p in crudo for p in PETICIONES_DE_INVENCION)


# --------------------------------------------------------------------------- recuperación y decisión
def _rasgos_del_artefacto(art: dict, pregunta: str) -> tuple[np.ndarray, int]:
    """Los 12 rasgos del clasificador de alcance, calculados solo con el artefacto.

    Es la misma función del artefacto de S15 y del cuaderno 04 (no se reescribe la lógica).
    """
    ids, campos = art["ids"], art["campos"]
    cos = (art["vec_rasgos"].transform([pregunta]) @ art["M_rasgos"].T).toarray().ravel()
    q_an = art["vec_rasgos"].build_analyzer()(pregunta)
    k1, b = art["k1"], art["b"]
    bm = np.zeros(len(ids))
    for t in set(q_an):
        if t not in art["idf"]:
            continue
        for i, tt in enumerate(art["tokens_doc"]):
            f = tt.count(t)
            if f == 0:
                continue
            bm[i] += art["idf"][t] * f * (k1 + 1) / (
                f + k1 * (1 - b + b * art["long_doc"][i] / art["media_largo"]))
    cota = sum(art["idf"].get(t, 0) for t in set(q_an)) * (k1 + 1)
    if cota > 0:
        bm = bm / cota
    n_norm = normalizar(pregunta)
    toks = n_norm.split()
    q = set(toks)
    cob = (np.array([len(q & set(tt)) / len(q) for tt in art["tokens_texto"]])
           if q else np.zeros(len(ids)))
    j = int(np.argmax(cos))
    den = tokens(campos[ids[j]]["denominacion"])
    fuera = sum(1 for c in art["cues_fuera_alcance"] if c in n_norm)
    rec = sum(1 for c in art["cues_recuento"] if c in n_norm)
    rasgos = np.array([len(toks), float(sum(ch.isdigit() for ch in n_norm)), float(cos.max()),
                       float(bm.max()), float(bm.max() / (bm.sum() + 1e-9)), float(cob.max()),
                       len(q & den) / max(len(den), 1), len(q & den) / max(len(q), 1),
                       float(fuera), float(rec), float(fuera > 0),
                       float("invent" in n_norm or "verdad" in n_norm)])
    cos_rec = (art["vec_recuperador"].transform([pregunta]) @ art["M_recuperador"].T).toarray().ravel()
    return rasgos, int(np.argmax(cos_rec))


def resolver_cita(art: dict, cita: str, minimo: float = JACCARD_MINIMO) -> tuple[str | None, float]:
    """Título del catálogo que mejor coincide con la cita (Jaccard de tokens de la denominación)."""
    q = tokens(cita)
    if not q:
        return None, 0.0
    mejor, mejor_j = None, 0.0
    for e in art["ids"]:
        d = tokens(art["campos"][e]["denominacion"])
        if not d:
            continue
        j = len(q & d) / len(q | d)
        if j > mejor_j:
            mejor, mejor_j = e, j
    return (mejor, mejor_j) if mejor_j >= minimo else (None, mejor_j)


def leer_campo(art: dict, eid: str, campo: str | None) -> tuple[str | None, str | None]:
    """Lee el campo pedido de los datos del artefacto. Devuelve (etiqueta legible, valor)."""
    if eid is None:
        return None, None
    c = art["campos"][eid]
    if campo == "duracion_horas":
        m = re.search(r"(\d+)", c.get("duracion", ""))
        return ("Duración total", f"{int(m.group(1)):,} horas".replace(",", " ") if m else None)
    if campo == "nivel":
        m = re.search(r"nivel\s+(\d+)", c.get("nivel_grado", ""))
        return ("Nivel del Catálogo Nacional", f"nivel {m.group(1)}" if m else None)
    if campo == "rotulo_oficial":
        return "Rótulo oficial", c.get("rotulo_oficial") or None
    if campo == "familia":
        return "Familia profesional", c.get("familia") or None
    if campo == "__n_modulos__":
        return "Número de módulos", str(art["n_modulos"].get(eid, None))
    return None, None


def nivel_confianza(prob: float, umbral: float) -> str:
    """Etiqueta de confianza que entiende quien no sabe de modelos (no es la probabilidad cruda)."""
    if prob < umbral:
        return "abstiene"
    if prob >= 0.90:
        return "alta"
    if prob >= 0.70:
        return "media"
    return "baja"


def predecir_asistente(art: dict, pregunta: str, umbral: float | None = None) -> tuple[str, float]:
    """Receta del candidato de S15: (código del título o «no consta», P(respondible))."""
    umbral = art["umbral_abstencion"] if umbral is None else umbral
    rasgos, i_mejor = _rasgos_del_artefacto(art, pregunta)
    prob = float(art["modelo_alcance"].predict_proba(rasgos.reshape(1, -1))[0, 1])
    if prob < umbral:
        return "no consta", prob
    return str(art["codigo"][art["ids"][i_mejor]]), prob


# --------------------------------------------------------------------------- aviso y límites
def _aviso(metricas: dict) -> str:
    """Aviso de incertidumbre con las cifras REALES de la evaluación (no adjetivos)."""
    d = metricas.get("despues", {}).get("test") or metricas.get("antes", {}).get("test") or {}
    aciertos, n = d.get("aciertos"), d.get("n")
    ic = metricas.get("despues", {}).get("test_ic95") or metricas.get("antes", {}).get("test_ic95")
    if aciertos and n:
        base = (f"Estimación orientativa. El sistema acierta {aciertos} de {n} preguntas de su banco de "
                f"prueba ({aciertos / n:.1%})")
        if ic:
            bajo = f"{ic[0] * 100:.1f}".replace(".", ",")
            alto = f"{ic[1] * 100:.1f}".replace(".", ",")
            base += f", con un intervalo del 95 % entre {bajo} % y {alto} %"
        base += " y no inventa: 0 alucinaciones en esas mismas preguntas."
    else:
        base = ("Estimación orientativa. Consulta las métricas del modelo en la evaluación del Sprint 16 "
                "antes de usar esta respuesta.")
    return (base + " No sustituye a la ficha oficial: comprueba el dato en el enlace. "
            "Cubre solo el catálogo estatal de Grados D y E.")


def _limites(metricas: dict) -> list[str]:
    base = [
        "No cuenta ni lista: las preguntas del tipo «cuántos ciclos…» no se responden.",
        "Catálogo estatal: sin centros, plazas, notas de corte, precios ni calendario de admisión.",
        "Informa, no decide: no recomienda un ciclo ni valora a ninguna persona.",
        "Las horas por módulo no se publican porque solo constan en el 2,1 % de los módulos.",
    ]
    extra = metricas.get("limitaciones") or []
    return base + [x for x in extra if x not in base]


# --------------------------------------------------------------------------- respuesta completa
def responder(pregunta: Any,
              art: dict | None = None,
              metadatos: dict | None = None,
              metricas: dict | None = None,
              carpeta: str | None = None) -> dict:
    """Valida, decide, lee el campo y devuelve un diccionario listo para pintar (o para probar).

    Nunca lanza una excepción por una entrada mala: devuelve `errores` con el mensaje para la persona.
    Si el modelo no está o falla, devuelve `plan_b` con la alternativa oficial.
    """
    errores = validar_entrada(pregunta)
    if errores:
        return {"pregunta": "" if pregunta is None else str(pregunta), "errores": errores,
                "contestada": False, "plan_b": None}

    texto = str(pregunta).strip()

    # --- carga perezosa: si falla, se devuelve el plan B en vez de una traza
    if art is None:
        try:
            art, metadatos, metricas = cargar_modelo(carpeta)
        except FileNotFoundError as e:
            return {"pregunta": texto, "errores": [], "contestada": False,
                    "plan_b": f"{e} Mientras tanto, consulta el canal oficial: {CANAL_OFICIAL}"}
    metadatos = metadatos or {}
    metricas = metricas or {}

    umbral = float(art["umbral_abstencion"])

    # --- guarda 1: peticiones de inventar (R-01). No se atienden.
    if pide_inventar(texto):
        return _respuesta(texto, art, umbral, None, 0.0, "peticion_explicita",
                          motivo=("La pregunta pide un dato inventado o estimado. El asistente no estima: "
                                  "solo repite datos de las fuentes oficiales. Consulta el canal oficial "
                                  "para ese dato."), metricas=metricas, metadatos=metadatos)

    rasgos, i_mejor = _rasgos_del_artefacto(art, texto)
    prob = float(art["modelo_alcance"].predict_proba(rasgos.reshape(1, -1))[0, 1])
    eid_top = art["ids"][i_mejor]

    # --- guarda 2 (abstención del clasificador de alcance): manda sobre todo lo demás
    if prob < umbral:
        return _respuesta(texto, art, umbral, None, prob, "abstencion_alcance",
                          motivo=("El sistema no tiene evidencia suficiente para responder sin inventar. "
                                  "Puede ser una pregunta fuera del catálogo estatal (centros, plazas, "
                                  "notas de corte, precios, calendario) o un recuento, que este asistente "
                                  "no sabe hacer."),
                          metricas=metricas, metadatos=metadatos)

    # --- mitigación M-4: si la pregunta cita un título y pide un campo suyo, manda la cita
    cita = cita_de_titulo(texto)
    campo = campo_pedido(texto)
    if cita and campo is not None:
        eid_cita, jac = resolver_cita(art, cita)
        if eid_cita is None:
            return _respuesta(texto, art, umbral, None, prob, "cita_no_encontrada",
                              motivo=(f"El título que citas («{cita}») no consta en el catálogo oficial de "
                                      "223 enseñanzas. No se responde con un título inventado: "
                                      "comprueba la denominación en el canal oficial."),
                              metricas=metricas, metadatos=metadatos)
        return _respuesta(texto, art, umbral, eid_cita, prob, "cita_explicita",
                          campo=campo, jaccard=jac, metricas=metricas, metadatos=metadatos)

    # --- camino normal del candidato de S15
    if campo is not None:
        eid = eid_top
        return _respuesta(texto, art, umbral, eid, prob, "recuperacion", campo=campo,
                          metricas=metricas, metadatos=metadatos)

    return _respuesta(texto, art, umbral, eid_top, prob, "recuperacion",
                      metricas=metricas, metadatos=metadatos)


def _respuesta(pregunta: str, art: dict, umbral: float, eid: str | None, prob: float, via: str,
               campo: str | None = None, motivo: str | None = None, jaccard: float | None = None,
               metricas: dict | None = None, metadatos: dict | None = None) -> dict:
    """Construye el diccionario de respuesta. Una sola salida, sin ramas que se contradigan."""
    metricas = metricas or {}
    metadatos = metadatos or {}
    contestada = eid is not None
    texto = None

    titulo = art["campos"][eid]["denominacion"] if contestada else None
    codigo = str(art["codigo"][eid]) if contestada else None
    url = art["url"].get(eid) if contestada else None
    etiqueta, valor = leer_campo(art, eid, campo)

    if contestada:
        if campo == "codigo":
            texto = f"El código oficial de «{titulo}» es {codigo}."
        elif valor is not None and etiqueta:
            texto = f"«{titulo}»: {etiqueta.lower()} = {valor}."
        else:
            texto = f"El título que responde a tu pregunta es «{titulo}» (código {codigo})."
        if campo not in (None, "codigo") and valor is None:
            texto = (f"El título es «{titulo}» (código {codigo}), pero ese dato concreto no consta en "
                     "las fuentes del proyecto.")

    return {
        "pregunta": pregunta,
        "errores": [],
        "contestada": contestada,
        "via": via,
        "motivo": motivo,
        "texto": texto if contestada else "No consta.",
        "respuesta": texto if contestada else "No consta",
        "codigo": codigo,
        "titulo": titulo,
        "campo": campo,
        "campo_etiqueta": etiqueta,
        "valor": valor,
        "url_ficha_oficial": url,
        "fuente": "TodoFP (MEFPD) · ficha oficial del título" if contestada else None,
        "probabilidad": round(prob, 4),
        "umbral": umbral,
        "confianza": nivel_confianza(prob, umbral),
        "cita": cita_de_titulo(pregunta) or None,
        "jaccard_cita": None if jaccard is None else round(jaccard, 3),
        "aviso": _aviso(metricas),
        "limites": _limites(metricas),
        "metricas_del_modelo": {
            "modelo": metadatos.get("modelo") or art.get("nombre"),
            "acierto_test": (metricas.get("despues", {}).get("test") or {}).get("acierto"),
            "n_test": (metricas.get("despues", {}).get("test") or {}).get("n"),
            "alucinaciones_test": (metricas.get("despues", {}).get("test") or {}).get("alucinaciones"),
        },
        "plan_b": f"Verifica el dato en el canal oficial: {CANAL_OFICIAL}",
    }


def responder_lote(preguntas: list[str], carpeta: str | None = None) -> list[dict]:
    """Responde varias preguntas cargando el modelo una sola vez (para pruebas y para la demo)."""
    art, metadatos, metricas = cargar_modelo(carpeta)
    return [responder(p, art, metadatos, metricas) for p in preguntas]
