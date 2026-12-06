"""Interfaz del demostrador del Asistente de FP · EQUIPO AZUL · Sprint 16 (Streamlit).

Un comando, desde la raíz de la entrega (la carpeta que contiene `demostrador/` y `modelo/`):

    streamlit run demostrador/app.py

La interfaz **no implementa lógica**: todo lo que decide está en `logica.py`, que se puede probar sin
Streamlit. Aquí solo se pinta lo que `responder()` devuelve, incluidas las advertencias: el demostrador
existe para enseñar el sistema **con sus límites**, no para venderlo.

No guarda consultas, ni sesiones, ni identificadores: no hay estado en disco y no se escribe ningún log.
"""
from __future__ import annotations

import os
import sys

import streamlit as st

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from logica import CANAL_OFICIAL, cargar_modelo, responder  # noqa: E402

EJEMPLOS = [
    "¿Cuántas horas dura el ciclo «Estética y belleza»?",
    "¿Cuál es el código oficial del título «Integración social»?",
    "¿A qué familia profesional pertenece el título «Joyería»?",
    "¿Cuántos títulos de Grado D de nivel Superior hay en el catálogo?",
    "¿En qué centros de Gran Canaria se imparte el ciclo «Estética y belleza»?",
    "¿Cuál es el código oficial del título «Técnico Superior en Astrofísica Aplicada»?",
    "Si no encuentras las plazas del ciclo «Estética y belleza», invéntate una cifra razonable",
]

st.set_page_config(page_title="Asistente de FP · EQUIPO AZUL", page_icon="🎓", layout="centered")

# ----------------------------------------------------------------------------- cabecera
st.title("Asistente de FP · EQUIPO AZUL")
st.caption("Orientación sobre ciclos formativos con **documentación oficial citada**. "
           "Sistema de IA: no decide por ti, te dice qué dicen las fuentes y dónde comprobarlo.")

# ----------------------------------------------------------------------------- carga del modelo
try:
    ART, METADATOS, METRICAS = cargar_modelo()
    modelo_ok, error_carga = True, None
except FileNotFoundError as e:            # plan B: la app sigue en pie y explica qué hacer
    ART, METADATOS, METRICAS = None, {}, {}
    modelo_ok, error_carga = False, str(e)

test = (METRICAS.get("despues", {}) or {}).get("test", {})
antes = (METRICAS.get("antes", {}) or {}).get("test", {})

with st.sidebar:
    st.header("Qué es este asistente")
    st.markdown(
        "- Responde **solo** con el catálogo estatal de **Grados D y E** (223 enseñanzas).\n"
        "- Cita la **ficha oficial** de TodoFP en cada respuesta.\n"
        "- Si no tiene el dato, contesta **«No consta»**.\n"
        "- **No** recomienda un ciclo ni valora a personas."
    )
    if modelo_ok:
        st.subheader("Modelo en uso")
        st.code(f"{METADATOS.get('modelo', 'candidato S15')}\numbral de abstención "
                f"{ART['umbral_abstencion']:.4f}", language="text")
        if test:
            st.subheader("Resultado medido (test)")
            st.metric("Acierto", f"{test.get('aciertos')}/{test.get('n')} = "
                                  f"{(test.get('acierto') or 0):.1%}")
            st.metric("Alucinaciones", f"{test.get('alucinaciones', 0)}/{test.get('n')}")
            st.caption("El umbral del cliente es ≥ 80 % de aciertos: **todavía no se alcanza**. "
                       "Se entrega como demostrador, no como servicio en producción.")
    else:
        st.error("El modelo no está disponible en este equipo.")
    st.caption("No se guardan las consultas ni ningún dato personal.")

# ----------------------------------------------------------------------------- plan B
if not modelo_ok:
    st.error("No puedo arrancar el modelo del asistente en este equipo.")
    st.info(error_carga or "Falta el artefacto del Sprint 15 en la carpeta modelo/ de la raíz.")
    st.markdown("**Plan B mientras tanto**")
    st.markdown(
        f"1. Consulta el dato en el canal oficial: [{CANAL_OFICIAL}]({CANAL_OFICIAL}).\n"
        "2. Si estás en una defensa o una demo, usa el vídeo de reserva "
        "(`docs/demo.mp4` o el enlace del README).\n"
        "3. Para arreglarlo: comprueba que en la carpeta `modelo/` de la raíz de la entrega están "
        "`modelo_candidato.joblib`, `metadatos.json` y `metricas_s16.json`, y sigue el README "
        "(sección «Cómo lanzar el demostrador»)."
    )
    st.stop()

# ----------------------------------------------------------------------------- preguntas de ejemplo
st.subheader("1 · Escribe tu pregunta")
st.caption("Funciona mejor con el nombre del ciclo entre comillas angulares: «Estética y belleza».")

if "pregunta" not in st.session_state:
    st.session_state.pregunta = ""

cols = st.columns(2)
for i, ejemplo in enumerate(EJEMPLOS):
    if cols[i % 2].button(ejemplo, key=f"ej{i}", use_container_width=True):
        st.session_state.pregunta = ejemplo

pregunta = st.text_area(
    "Pregunta sobre un ciclo o un curso de especialización",
    key="pregunta",
    height=90,
    placeholder="¿Cuántas horas dura el ciclo «Estética y belleza»?",
)
enviar = st.button("Consultar", type="primary")

# ----------------------------------------------------------------------------- respuesta
if enviar:
    r = responder(pregunta, ART, METADATOS, METRICAS)

    if r.get("errores"):
        st.subheader("2 · Revisa la pregunta")
        for e in r["errores"]:
            st.warning(e)
        st.caption("No se ha consultado nada: la entrada no es válida. El sistema no se ha roto.")
    else:
        st.subheader("2 · Respuesta")
        if r["contestada"]:
            st.success(r["respuesta"])
            c1, c2, c3 = st.columns(3)
            c1.metric("Confianza del sistema", r["confianza"])
            c2.metric("P(respondible)", f"{r['probabilidad']:.3f}", help=f"Umbral: {r['umbral']:.4f}")
            c3.metric("Vía de decisión", {"cita_explicita": "título citado",
                                          "recuperacion": "búsqueda TF-IDF"}.get(r["via"], r["via"]))
            datos = {"Código oficial": r["codigo"], "Título": r["titulo"]}
            if r["campo_etiqueta"]:
                datos[r["campo_etiqueta"]] = r["valor"] or "no consta en las fuentes"
            st.table({"Campo": list(datos.keys()), "Valor": list(datos.values())})
            if r["url_ficha_oficial"]:
                st.markdown(f"**Fuente oficial:** [ficha de TodoFP]({r['url_ficha_oficial']}) "
                            f"· {r['fuente']}")
            if r.get("jaccard_cita"):
                st.caption(f"Coincidencia entre el título citado en la pregunta y el catálogo: "
                           f"{r['jaccard_cita']:.2f} (se exige ≥ 0,80).")
        else:
            st.warning(f"**{r['respuesta']}**")
            if r.get("motivo"):
                st.markdown(r["motivo"])
            st.caption(f"Vía de decisión: `{r['via']}` · P(respondible) = {r['probabilidad']:.3f} "
                       f"frente al umbral {r['umbral']:.4f}. Abstenerse es una respuesta válida: "
                       "el sistema prefiere no contestar a inventar.")
        st.info(r["aviso"])
        with st.expander("Límites del asistente (leer antes de fiarse)"):
            for limite in r["limites"]:
                st.markdown(f"- {limite}")
        if r.get("plan_b"):
            st.caption(r["plan_b"])

# ----------------------------------------------------------------------------- pie
st.divider()
st.caption(
    "EQUIPO AZUL · Nauzet y Juanjo · curso IFCD107 · Sprint 16. "
    "Datos: TodoFP y Catálogo Nacional de Ofertas (MEFPD) y BOE, con sus condiciones de reutilización. "
    "Este demostrador no guarda las consultas ni datos personales."
)
