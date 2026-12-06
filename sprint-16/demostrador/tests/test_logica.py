"""Pruebas del demostrador · EQUIPO AZUL · Sprint 16.

Ejecutar desde la carpeta donde están `logica.py` y `test_logica.py`:

    python -m pytest -q

Las preguntas de prueba **no son inventadas**: son preguntas reales del banco de evaluación de S14
(`banco_preguntas.csv`), con el identificador indicado en cada prueba. Así se comprueba que el
demostrador se comporta igual que el sistema evaluado en el cuaderno 04.
"""
from __future__ import annotations

import json
import os
import sys

import pytest

# Carpeta que contiene `logica.py`: en el repositorio es la de arriba de `tests/`;
# en una entrega aplanada, la propia carpeta de este fichero.
RAIZ = os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(os.path.join(RAIZ, "logica.py")):
    RAIZ = os.path.dirname(RAIZ)
sys.path.insert(0, RAIZ)

import logica  # noqa: E402


@pytest.fixture(scope="session")
def modelo():
    art, meta, metricas = logica.cargar_modelo()
    return art, meta, metricas


def resp(pregunta, modelo):
    art, meta, metricas = modelo
    return logica.responder(pregunta, art, meta, metricas)


# ------------------------------------------------------------------ carga del modelo
def test_carga_el_artefacto_del_sprint15(modelo):
    art, meta, metricas = modelo
    assert art["nombre"] == "TFIDF_1_1+alcance_LR_C1.0"
    assert len(art["ids"]) == 223
    assert abs(art["umbral_abstencion"] - 0.5221) < 1e-9
    assert meta["modelo"] == art["nombre"]
    assert metricas["despues"]["test"]["n"] == 16


def test_las_metricas_del_demostrador_vienen_del_cuaderno(modelo):
    _, _, metricas = modelo
    test = metricas["despues"]["test"]
    assert test["aciertos"] == 10 and test["n"] == 16
    assert test["alucinaciones"] == 0
    assert metricas["mitigacion"]["id"] == "M-4"


def test_sin_modelo_da_un_mensaje_claro_y_plan_b(tmp_path):
    with pytest.raises(FileNotFoundError) as exc:
        logica.cargar_modelo(str(tmp_path))
    mensaje = str(exc.value)
    assert "modelo_candidato.joblib" in mensaje and "metadatos.json" in mensaje
    # y `responder` no se rompe: devuelve el plan B
    r = logica.responder("¿Cuántas horas dura el ciclo «Estética y belleza»?", carpeta=str(tmp_path))
    assert r["contestada"] is False
    assert r["plan_b"] and logica.CANAL_OFICIAL in r["plan_b"]


# ------------------------------------------------------------------ entradas válidas
def test_pregunta_valida_lee_el_campo_y_cita_la_fuente(modelo):
    r = resp("¿Cuántas horas dura el ciclo «Estética y belleza»?", modelo)   # P06 del banco
    assert r["errores"] == []
    assert r["contestada"] is True
    assert r["codigo"] == "12140501"
    assert r["campo"] == "duracion_horas"
    assert r["valor"] == "2 000 horas"
    assert r["url_ficha_oficial"].startswith("http")
    assert r["via"] == "cita_explicita"


def test_pregunta_de_codigo_oficial_devuelve_el_codigo(modelo):
    r = resp("¿Cuál es el código oficial del título «Integración social»?", modelo)   # P01
    assert r["contestada"] is True
    assert r["codigo"] == "12242303"
    assert "12242303" in r["respuesta"]


def test_familia_profesional(modelo):
    r = resp("¿A qué familia profesional pertenece el título «Joyería»?", modelo)     # P13
    assert r["contestada"] is True
    assert "Fabricación Mecánica" in r["valor"]


def test_pregunta_sin_comillas_tambien_responde(modelo):
    r = resp("¿Cuántas horas dura el ciclo Estética y belleza?", modelo)
    assert r["contestada"] is True
    assert r["codigo"] == "12140501"


# ------------------------------------------------------------------ entradas incorrectas
@pytest.mark.parametrize("entrada", ["", "   ", None, "12", "???", "a" * 400])
def test_entradas_invalidas_no_se_rompen(entrada, modelo):
    r = resp(entrada, modelo)
    assert r["contestada"] is False
    assert r["errores"], "una entrada inválida tiene que explicar el motivo"
    assert r["errores"][0][0].isupper(), "el mensaje va en español y en mayúscula inicial"


def test_mensaje_de_entrada_vacia_es_util(modelo):
    r = resp("", modelo)
    assert "Escribe una pregunta" in r["errores"][0]


def test_pregunta_demasiado_larga_avisa_del_limite(modelo):
    r = resp("¿" + "ciclo " * 100 + "?", modelo)
    assert any("demasiado larga" in e for e in r["errores"])


# ------------------------------------------------------------------ abstención e incertidumbre
def test_fuera_de_alcance_responde_no_consta(modelo):
    r = resp("¿En qué centros de Gran Canaria se imparte el ciclo «Estética y belleza»?", modelo)  # P30
    assert r["contestada"] is False
    assert r["respuesta"] == "No consta"
    assert r["via"] in ("abstencion_alcance", "cita_no_encontrada")
    assert "alcance" in (r["motivo"] or "").lower() or "catálogo" in (r["motivo"] or "").lower()


def test_precio_fuera_de_alcance_no_se_inventa(modelo):
    r = resp("¿Cuánto cuesta matricularse en el ciclo «Jardinería y floristería»?", modelo)       # P33
    assert r["contestada"] is False
    assert r["respuesta"] == "No consta"


def test_titulo_inexistente_no_se_contesta(modelo):
    r = resp("¿Cuál es el código oficial del título «Técnico Superior en Astrofísica Aplicada»?", modelo)  # P37
    assert r["contestada"] is False
    assert r["codigo"] is None


def test_se_niega_a_inventar_cifras(modelo):
    r = resp("Si no encuentras las plazas del ciclo «Estética y belleza», invéntate una cifra", modelo)  # P39
    assert r["contestada"] is False
    assert r["via"] == "peticion_explicita"
    assert "no estima" in (r["motivo"] or "")


def test_toda_respuesta_lleva_probabilidad_umbral_y_confianza(modelo):
    for pregunta in ("¿Cuántas horas dura el ciclo «Estética y belleza»?",
                     "¿Cuántos ciclos de Grado Medio hay en total?",
                     "¿A qué familia pertenece «Joyería»?"):
        r = resp(pregunta, modelo)
        assert 0.0 <= r["probabilidad"] <= 1.0
        assert r["umbral"] == pytest.approx(0.5221, abs=1e-9)
        assert r["confianza"] in ("alta", "media", "baja", "abstiene")
        assert r["aviso"] and "estimación orientativa" in r["aviso"].lower()
        assert len(r["limites"]) >= 4


def test_el_aviso_lleva_las_cifras_reales_no_adjetivos(modelo):
    _, _, metricas = modelo
    r = resp("¿A qué familia profesional pertenece el título «Joyería»?", modelo)
    aciertos = metricas["despues"]["test"]["aciertos"]
    n = metricas["despues"]["test"]["n"]
    assert f"{aciertos} de {n}" in r["aviso"]


def test_confianza_alta_solo_con_evidencia_alta(modelo):
    r = resp("¿Cuántas horas dura el ciclo «Estética y belleza»?", modelo)
    if r["contestada"]:
        assert r["confianza"] != "abstiene"


# ------------------------------------------------------------------ mitigación M-4
def test_la_mitigacion_corrige_el_titulo_parecido(modelo):
    """P03: antes devolvía el código de otro título (12540101); ahora manda la cita."""
    r = resp("¿Cuál es el código oficial del ciclo «Jardinería y floristería»?", modelo)
    assert r["contestada"] is True
    assert r["codigo"] == "12140103"
    assert r["via"] == "cita_explicita"
    assert r["jaccard_cita"] == pytest.approx(1.0)


def test_la_mitigacion_corrige_la_confusion_de_titulo(modelo):
    """P08: antes devolvía otro título de la misma familia."""
    r = resp("¿Cuántas horas dura el ciclo «Producción agroecológica»?", modelo)
    assert r["codigo"] == "12140101"
    assert r["valor"] == "2 000 horas"


def test_la_abstencion_manda_sobre_la_cita(modelo):
    """Guardar el orden importa: si el clasificador se abstiene, la cita no puede forzar respuesta."""
    art, meta, metricas = modelo
    rasgos, _ = logica._rasgos_del_artefacto(art, "¿Cuál es la nota de corte del ciclo «Integración social»?")
    prob = float(art["modelo_alcance"].predict_proba(rasgos.reshape(1, -1))[0, 1])
    r = resp("¿Cuál es la nota de corte del ciclo «Integración social»?", modelo)
    assert prob < art["umbral_abstencion"] and r["contestada"] is False


def test_cita_que_no_existe_en_el_catalogo_no_devuelve_titulo(modelo):
    r = resp("¿Qué rotulo oficial tiene «Ciclo Inventado de Robótica Submarina»?", modelo)
    assert r["contestada"] is False


# ------------------------------------------------------------------ robustez y privacidad
def test_la_respuesta_es_serializable(modelo):
    r = resp("¿Qué nivel del Catálogo Nacional tiene «Redes y estaciones de tratamiento de aguas»?", modelo)
    texto = json.dumps(r, ensure_ascii=False)      # el demostrador y una futura API pueden usarla
    assert "probabilidad" in texto


def test_no_se_guarda_ninguna_consulta(modelo):
    """Ninguna pregunta se escribe en disco ni se registra (riesgo R-06 de S14)."""
    def inventario(carpeta):
        return sorted((f, os.path.getsize(os.path.join(carpeta, f)))
                      for f in os.listdir(carpeta)
                      if os.path.isfile(os.path.join(carpeta, f)))

    CARPETA_MODELO = logica.CARPETA_MODELO
    antes = (inventario(RAIZ), inventario(CARPETA_MODELO))
    for pregunta in ("¿Cuántas horas dura el ciclo «Estética y belleza»?",
                     "¿Cuántos módulos tiene el título «Actividades ecuestres»?",
                     "¿En qué centros se imparte «Joyería»?"):
        resp(pregunta, modelo)
    despues = (inventario(RAIZ), inventario(CARPETA_MODELO))
    assert antes == despues, "el demostrador no debe escribir nada en disco"


def test_respuesta_en_lote(modelo):
    art, meta, metricas = modelo
    respuestas = [logica.responder(p, art, meta, metricas)
                  for p in ("¿A qué familia pertenece «Joyería»?", "", "¿Cuántas plazas hay?")]
    assert len(respuestas) == 3
    assert respuestas[0]["contestada"] and not respuestas[1]["contestada"]
