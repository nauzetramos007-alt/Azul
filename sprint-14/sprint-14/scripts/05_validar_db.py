#!/usr/bin/env python3
"""05_validar_db.py · Comprobación de integridad, calidad, cobertura y exclusiones

Ejecuta sobre la base de datos REAL las comprobaciones que exige el sprint y
genera `datos/procesados/validacion_resultados.json` y
`informes/informe_calidad_datos.md`.

Comprueba:
  · recuentos por grado y por nivel,
  · duplicados e identificadores repetidos,
  · campos vacíos por campo,
  · denominaciones ausentes o heredadas del PDF,
  · familias inexistentes,
  · módulos sin relación y relaciones huérfanas,
  · fuentes ausentes y normativa sin verificar,
  · duraciones anómalas,
  · errores de codificación,
  · exclusiones (grados A, B y C y certificados profesionales),
  · cobertura frente al catálogo oficial (185 + 38).
"""
from __future__ import annotations

import json
import re
import sqlite3
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DB = RAIZ / "datos" / "db" / "asistente_fp.sqlite"
INFORMES = RAIZ / "informes"
INFORMES.mkdir(parents=True, exist_ok=True)

con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row
c = con.cursor()
R: dict = {}


def uno(sql: str, *args):
    return c.execute(sql, args).fetchone()[0]


# --------------------------------------------------------------------------- #
# 1 · Recuentos
# --------------------------------------------------------------------------- #
R["recuentos"] = {
    "ensenanzas_total": uno("SELECT COUNT(*) FROM ensenanzas"),
    "grado_D_total": uno("SELECT COUNT(*) FROM ensenanzas WHERE grado='D'"),
    "grado_D_nivel1_basico": uno("SELECT COUNT(*) FROM ensenanzas WHERE grado='D' AND nivel=1"),
    "grado_D_nivel2_medio": uno("SELECT COUNT(*) FROM ensenanzas WHERE grado='D' AND nivel=2"),
    "grado_D_nivel3_superior": uno("SELECT COUNT(*) FROM ensenanzas WHERE grado='D' AND nivel=3"),
    "grado_E_total": uno("SELECT COUNT(*) FROM ensenanzas WHERE grado='E'"),
    "grado_E_nivel2_GM": uno("SELECT COUNT(*) FROM ensenanzas WHERE grado='E' AND nivel=2"),
    "grado_E_nivel3_GS": uno("SELECT COUNT(*) FROM ensenanzas WHERE grado='E' AND nivel=3"),
    "familias": uno("SELECT COUNT(*) FROM familias"),
    "modulos": uno("SELECT COUNT(*) FROM modulos"),
    "relaciones_titulo_modulo": uno("SELECT COUNT(*) FROM ensenanza_modulo"),
    "relaciones_acceso": uno("SELECT COUNT(*) FROM acceso_especializacion"),
    "cursos_especializacion_con_acceso": uno(
        "SELECT COUNT(DISTINCT curso_id) FROM acceso_especializacion"),
    "requisitos": uno("SELECT COUNT(*) FROM requisitos_acceso"),
    "normativas": uno("SELECT COUNT(*) FROM normativas"),
    "fuentes": uno("SELECT COUNT(*) FROM fuentes"),
    "continuacion": uno("SELECT COUNT(*) FROM continuacion_estudios"),
    "ensenanza_familia": uno("SELECT COUNT(*) FROM ensenanza_familia"),
}

# --------------------------------------------------------------------------- #
# 2 · Duplicados e identificadores
# --------------------------------------------------------------------------- #
R["duplicados"] = {
    "codigos_oficiales_repetidos": uno(
        "SELECT COUNT(*) FROM (SELECT codigo_oficial FROM ensenanzas "
        "GROUP BY codigo_oficial HAVING COUNT(*)>1)"),
    "denominaciones_repetidas": c.execute(
        "SELECT denominacion, COUNT(*) n FROM ensenanzas GROUP BY denominacion "
        "HAVING n>1").fetchall(),
    "modulos_codigo_repetido": uno(
        "SELECT COUNT(*) FROM (SELECT codigo FROM modulos WHERE codigo IS NOT NULL "
        "AND codigo<>'' GROUP BY codigo HAVING COUNT(*)>1)"),
    "relaciones_modulo_repetidas": uno(
        "SELECT COUNT(*) FROM (SELECT ensenanza_id, modulo_id FROM ensenanza_modulo "
        "GROUP BY ensenanza_id, modulo_id HAVING COUNT(*)>1)"),
    "relaciones_acceso_repetidas": uno(
        "SELECT COUNT(*) FROM (SELECT curso_id, ciclo_id FROM acceso_especializacion "
        "GROUP BY curso_id, ciclo_id HAVING COUNT(*)>1)"),
}

# --------------------------------------------------------------------------- #
# 3 · Campos vacíos
# --------------------------------------------------------------------------- #
campos = ["denominacion", "denominacion_catalogo", "rotulo_oficial", "grado", "nivel",
          "nivel_etiqueta", "tipo_ensenanza", "titulacion_obtenida", "duracion_horas",
          "competencia_general", "perfiles_profesionales", "familia_principal_id",
          "normativa_id", "url_ficha_oficial", "url_normativa"]
tot = R["recuentos"]["ensenanzas_total"]
R["vacios"] = {}
for campo in campos:
    n = uno(f"SELECT COUNT(*) FROM ensenanzas WHERE {campo} IS NULL OR TRIM(CAST({campo} AS TEXT))=''")
    R["vacios"][campo] = {"vacios": n, "cubiertos": tot - n,
                          "cobertura_pct": round(100 * (tot - n) / tot, 1)}

R["vacios"]["modulos"] = {
    "codigo": {"vacios": uno("SELECT COUNT(*) FROM modulos WHERE codigo IS NULL OR codigo=''"),
               "total": R["recuentos"]["modulos"]},
    "horas": {"vacios": uno("SELECT COUNT(*) FROM modulos WHERE horas IS NULL"),
              "total": R["recuentos"]["modulos"]},
}

# --------------------------------------------------------------------------- #
# 4 · Denominaciones problemáticas
# --------------------------------------------------------------------------- #
R["denominaciones"] = {
    "con_sufijo_pdf": c.execute(
        "SELECT codigo_oficial, denominacion_catalogo FROM ensenanzas "
        "WHERE denominacion_catalogo LIKE '%_loe%' OR denominacion_catalogo LIKE '%fpb%'").fetchall(),
    "corregidas_respecto_al_pdf": c.execute(
        "SELECT codigo_oficial, denominacion_catalogo, denominacion FROM ensenanzas "
        "WHERE denominacion <> denominacion_catalogo").fetchall(),
    "sin_rotulo_oficial": uno(
        "SELECT COUNT(*) FROM ensenanzas WHERE rotulo_oficial IS NULL OR rotulo_oficial=''"),
}

# --------------------------------------------------------------------------- #
# 5 · Familias, módulos y fuentes
# --------------------------------------------------------------------------- #
R["integridad"] = {
    "familias_inexistentes": uno(
        "SELECT COUNT(*) FROM ensenanzas WHERE familia_principal_id IS NULL"),
    "familias_huerfanas": uno(
        "SELECT COUNT(*) FROM ensenanza_familia ef LEFT JOIN familias f "
        "ON f.familia_id=ef.familia_id WHERE f.familia_id IS NULL"),
    "modulos_sin_relacion": uno(
        "SELECT COUNT(*) FROM modulos m LEFT JOIN ensenanza_modulo em "
        "ON em.modulo_id=m.modulo_id WHERE em.modulo_id IS NULL"),
    "relaciones_modulo_huerfanas": uno(
        "SELECT COUNT(*) FROM ensenanza_modulo em LEFT JOIN modulos m "
        "ON m.modulo_id=em.modulo_id WHERE m.modulo_id IS NULL"),
    "titulos_sin_modulos": uno(
        "SELECT COUNT(*) FROM ensenanzas e LEFT JOIN ensenanza_modulo em "
        "ON em.ensenanza_id=e.ensenanza_id WHERE em.ensenanza_id IS NULL"),
    "titulos_sin_requisitos": uno(
        "SELECT COUNT(*) FROM ensenanzas e LEFT JOIN requisitos_acceso r "
        "ON r.ensenanza_id=e.ensenanza_id WHERE r.requisito_id IS NULL"),
    "normativas_sin_id_boe": uno(
        "SELECT COUNT(*) FROM normativas WHERE id_boe IS NULL OR id_boe=''"),
    "normativas_sin_url": uno(
        "SELECT COUNT(*) FROM normativas WHERE url_oficial IS NULL OR url_oficial=''"),
    "titulos_sin_normativa": uno(
        "SELECT COUNT(*) FROM ensenanzas WHERE normativa_id IS NULL"),
    "violaciones_fk": len(c.execute("PRAGMA foreign_key_check").fetchall()),
}

# --------------------------------------------------------------------------- #
# 6 · Duraciones anómalas
# --------------------------------------------------------------------------- #
R["duraciones"] = {
    "sin_duracion": uno("SELECT COUNT(*) FROM ensenanzas WHERE duracion_horas IS NULL"),
    "fuera_de_rango_esperado": c.execute(
        "SELECT codigo_oficial, denominacion, duracion_horas FROM ensenanzas "
        "WHERE duracion_horas IS NOT NULL AND (duracion_horas < 200 OR duracion_horas > 2600)").fetchall(),
    "distribucion": c.execute(
        "SELECT duracion_horas, COUNT(*) n FROM ensenanzas GROUP BY duracion_horas "
        "ORDER BY duracion_horas").fetchall(),
}

# --------------------------------------------------------------------------- #
# 7 · Codificación
# --------------------------------------------------------------------------- #
problemas = c.execute(
    "SELECT codigo_oficial, denominacion FROM ensenanzas "
    "WHERE denominacion LIKE '%Ã%' OR denominacion LIKE '%â€%' OR denominacion LIKE '%�%'").fetchall()
R["codificacion"] = {"titulos_con_caracteres_rotos": len(problemas),
                     "ejemplos": [dict(x) for x in problemas[:5]]}

# --------------------------------------------------------------------------- #
# 8 · Exclusiones (grados A, B, C y certificados profesionales)
# --------------------------------------------------------------------------- #
excl = c.execute(
    "SELECT codigo_oficial, denominacion, grado FROM ensenanzas "
    "WHERE grado NOT IN ('D','E')").fetchall()
patrones = ("certificado profesional", "certificado de profesionalidad", "certificado de competencia",
            "microacreditaci", "acreditaci n parcial", "grado a", "grado b", "grado c")
sospechosos = c.execute(
    "SELECT codigo_oficial, denominacion FROM ensenanzas WHERE LOWER(denominacion) LIKE '%certificad%'").fetchall()
R["exclusiones"] = {
    "registros_de_grados_A_B_C": len(excl),
    "registros_con_palabra_certificado": len(sospechosos),
    "codigos_fuera_de_patron_D_E": [
        dict(x) for x in c.execute("SELECT codigo_oficial, grado, nivel FROM ensenanzas")
        if not re.fullmatch(r"12[1-5]\d{5}", x["codigo_oficial"])],
    "grados_presentes": [dict(x) for x in c.execute(
        "SELECT grado, nivel, COUNT(*) n FROM ensenanzas GROUP BY grado, nivel ORDER BY grado, nivel")],
}

# --------------------------------------------------------------------------- #
# 9 · Cobertura frente al catálogo oficial
# --------------------------------------------------------------------------- #
import csv
cat = list(csv.DictReader(open(RAIZ / "datos" / "procesados" / "catalogo_oficial_registros.csv",
                               encoding="utf-8-sig")))
cat_codigos = {r["codigo_oficial"] for r in cat}
db_codigos = {r["codigo_oficial"] for r in c.execute("SELECT codigo_oficial FROM ensenanzas")}
R["cobertura"] = {
    "catalogo_oficial_filas": len(cat),
    "catalogo_oficial_codigos_unicos": len(cat_codigos),
    "db_codigos": len(db_codigos),
    "en_catalogo_pero_no_en_db": sorted(cat_codigos - db_codigos),
    "en_db_pero_no_en_catalogo": sorted(db_codigos - cat_codigos),
    "coincidentes": len(cat_codigos & db_codigos),
    "cobertura_pct": round(100 * len(cat_codigos & db_codigos) / len(cat_codigos), 1),
}

con.close()

# --------------------------------------------------------------------------- #
# Salida
# --------------------------------------------------------------------------- #
(PROCESADOS := RAIZ / "datos" / "procesados" / "validacion_resultados.json").write_text(
    json.dumps(R, ensure_ascii=False, indent=2, default=str), encoding="utf-8")

print("=" * 78)
print("RECUENTOS")
for k, v in R["recuentos"].items():
    print(f"  {k:38s} {v}")
print("\nCOBERTURA")
for k, v in R["cobertura"].items():
    print(f"  {k:38s} {v}")
print("\nEXCLUSIONES")
for k, v in R["exclusiones"].items():
    print(f"  {k:38s} {v}")
print("\nINTEGRIDAD")
for k, v in R["integridad"].items():
    print(f"  {k:38s} {v}")
print("\nCODIFICACION:", R["codificacion"]["titulos_con_caracteres_rotos"])
print("\nVACIOS (principales)")
for k, v in R["vacios"].items():
    if isinstance(v, dict) and "cobertura_pct" in v:
        print(f"  {k:36s} cobertura {v['cobertura_pct']:5.1f}%  (vacios {v['vacios']})")
print("\nGuardado: datos/procesados/validacion_resultados.json")
