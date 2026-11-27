#!/usr/bin/env python3
"""06_inventario_campos.py · Inventario de campos y cobertura (FASE 11)

Recorre la base de datos real y, para cada campo de cada tabla, calcula cuántos
registros lo tienen cumplimentado y su porcentaje de cobertura, indicando la
tabla, el tipo de dato, la fuente de procedencia y una valoración de utilidad
para el Asistente de FP.

Salida:
  datos/procesados/inventario_campos.json
  informes/inventario_campos.md
"""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DB = RAIZ / "datos" / "db" / "asistente_fp.sqlite"
INFORMES = RAIZ / "informes"
INFORMES.mkdir(parents=True, exist_ok=True)
PROCESADOS = RAIZ / "datos" / "procesados"

# Metadatos de cada campo: (descripción, fuente, utilidad, clasificación)
# clasificación: imprescindible / recomendado / opcional / pendiente / no_recomendado
META = {
    ("ensenanzas", "codigo_oficial"): ("Código oficial del título publicado por el MEFPD", "F1 Catálogo", "Identificar y enlazar títulos de forma inequívoca", "imprescindible"),
    ("ensenanzas", "denominacion"): ("Denominación normalizada del título", "F1 + F2", "Nombre que el asistente muestra y por el que busca", "imprescindible"),
    ("ensenanzas", "denominacion_catalogo"): ("Grafía literal del PDF oficial (incluye etiquetas internas)", "F1 Catálogo", "Trazabilidad con la fuente; no apta para mostrar", "opcional"),
    ("ensenanzas", "rotulo_oficial"): ("Rótulo completo oficial («Técnico Superior en …»)", "F2 TodoFP", "Mostrar el nombre legal completo de la titulación", "imprescindible"),
    ("ensenanzas", "grado"): ("Grado del sistema (D = ciclos, E = cursos de especialización)", "F1 + F2", "Separar ciclos de cursos de especialización", "imprescindible"),
    ("ensenanzas", "nivel"): ("Nivel 1/2/3 del Catálogo Nacional de Ofertas", "F1 Catálogo", "Ordenar y comparar por nivel", "imprescindible"),
    ("ensenanzas", "nivel_etiqueta"): ("Etiqueta del nivel (Básico/Medio/Superior)", "F1 Catálogo", "Filtrar por grado básico, medio o superior", "imprescindible"),
    ("ensenanzas", "tipo_ensenanza"): ("Tipo: ciclo_formativo o curso_especializacion", "F1 Catálogo", "Filtrar por tipo de enseñanza", "imprescindible"),
    ("ensenanzas", "titulacion_obtenida"): ("Título que se obtiene al superarlo", "F2 TodoFP", "Explicar qué titulación se consigue", "recomendado"),
    ("ensenanzas", "duracion_horas"): ("Duración total del ciclo en horas", "F2 TodoFP + F3 BOE", "Comparar duración entre títulos", "imprescindible"),
    ("ensenanzas", "incluye_fct"): ("Incluye formación en empresa (1/0)", "F2 TodoFP", "Informar de la formación en empresa", "recomendado"),
    ("ensenanzas", "estado_vigencia"): ("Estado de vigencia del título", "F1 Catálogo", "Distinguir títulos vigentes", "opcional"),
    ("ensenanzas", "competencia_general"): ("Competencia general y competencias del título", "F2 TodoFP", "Responder «¿qué aprenderé?»", "recomendado"),
    ("ensenanzas", "perfiles_profesionales"): ("Perfiles y salidas profesionales", "F2 TodoFP", "Responder «¿de qué puedo trabajar?»", "recomendado"),
    ("ensenanzas", "familia_principal_id"): ("Familia profesional principal", "F1 + F2", "Agrupar y filtrar por familia", "imprescindible"),
    ("ensenanzas", "normativa_id"): ("Real decreto de establecimiento", "F3 BOE", "Enlazar la normativa oficial del título", "recomendado"),
    ("ensenanzas", "url_ficha_oficial"): ("URL de la ficha oficial en TodoFP", "F2 TodoFP", "Enlace de verificación para el usuario", "imprescindible"),
    ("ensenanzas", "url_normativa"): ("URL del real decreto en el BOE", "F3 BOE", "Enlace a la norma que crea el título", "recomendado"),
    ("ensenanzas", "url_modificacion_norma"): ("URL de la norma que modifica el título", "F3 BOE", "Trazabilidad de modificaciones", "opcional"),
    ("ensenanzas", "url_curriculo"): ("URL del currículo publicado por el Ministerio", "F2 TodoFP", "Enlace al currículo detallado", "opcional"),
    ("ensenanzas", "fuente_id"): ("Fuente de la que procede el registro", "Interna", "Trazabilidad del origen del dato", "recomendado"),
    ("ensenanzas", "observaciones"): ("Observaciones del catálogo (familias adicionales)", "F1 Catálogo", "Detectar títulos ofertados en varias familias", "opcional"),
    ("familias", "codigo"): ("Código interno de familia (3 letras)", "Interna", "Identificar la familia", "imprescindible"),
    ("familias", "codigo_catalogo"): ("Código oficial de familia, cuando existe", "F1 Catálogo", "Enlazar con el catálogo nacional", "opcional"),
    ("familias", "denominacion"): ("Denominación de la familia profesional", "F1 + F2", "Agrupar y filtrar por familia", "imprescindible"),
    ("familias", "slug_todofp"): ("Ruta de la familia en TodoFP", "F2 TodoFP", "Construir enlaces oficiales", "opcional"),
    ("modulos", "codigo"): ("Código oficial del módulo profesional (BOE)", "F3 BOE / F2", "Identificar módulos de forma inequívoca", "recomendado"),
    ("modulos", "denominacion"): ("Denominación del módulo profesional", "F2 TodoFP", "Consultar y buscar módulos", "imprescindible"),
    ("modulos", "horas"): ("Horas del módulo (solo cuando el BOE lo permite con garantías)", "F3 BOE", "Detalle horario del módulo", "pendiente"),
    ("modulos", "es_fct"): ("El módulo es formación en centros de trabajo", "F2 TodoFP", "Distinguir la formación en empresa", "opcional"),
    ("modulos", "es_optativo"): ("El módulo es optativo", "F2 TodoFP", "Distinguir módulos optativos", "opcional"),
    ("acceso_especializacion", "curso_id"): ("Curso de especialización al que se accede", "F2 TodoFP", "Responder «¿qué cursos puedo hacer?»", "imprescindible"),
    ("acceso_especializacion", "ciclo_id"): ("Ciclo formativo que da acceso", "F2 TodoFP", "Responder «¿qué ciclos dan acceso?»", "imprescindible"),
    ("acceso_especializacion", "nivel_ciclo"): ("Nivel del ciclo de acceso (Técnico / Técnico Superior)", "F2 TodoFP", "Distinguir acceso desde GM o GS", "imprescindible"),
    ("acceso_especializacion", "texto_fuente"): ("Texto literal del requisito en la ficha oficial", "F2 TodoFP", "Justificar la relación con la fuente", "recomendado"),
    ("requisitos_acceso", "texto"): ("Texto literal de cada requisito de acceso", "F2 TodoFP", "Explicar los requisitos de acceso", "imprescindible"),
    ("requisitos_acceso", "tipo"): ("Tipo: titulacion_concreta o requisito_general", "F2 TodoFP", "Separar requisitos concretos de los generales", "recomendado"),
    ("normativas", "id_boe"): ("Identificador BOE de la norma", "F3 BOE", "Enlazar y citar la norma", "recomendado"),
    ("normativas", "numero_norma"): ("Número de la norma (Real Decreto nº/año)", "F3 BOE", "Citar la norma de forma legible", "recomendado"),
    ("normativas", "titulo"): ("Título completo de la norma", "F3 BOE", "Mostrar la norma completa", "recomendado"),
    ("normativas", "fecha"): ("Fecha de la norma", "F3 BOE", "Ordenar y fechar la normativa", "opcional"),
    ("normativas", "url_oficial"): ("URL oficial de la norma en el BOE", "F3 BOE", "Verificar la norma en la fuente", "recomendado"),
    ("continuacion_estudios", "texto"): ("Qué se puede estudiar después del título", "F2 TodoFP", "Responder «¿y después qué?»", "recomendado"),
    ("fuentes", "organismo"): ("Organismo responsable de la fuente", "Interna", "Acreditar la oficialidad", "imprescindible"),
    ("fuentes", "url"): ("URL de la fuente", "Interna", "Verificar y citar la fuente", "imprescindible"),
    ("fuentes", "fecha_consulta"): ("Fecha en que se consultó la fuente", "Interna", "Fechar los datos", "imprescindible"),
    ("fuentes", "licencia"): ("Licencia o condiciones de reutilización", "Interna", "Cumplir la licencia", "imprescindible"),
}

TABLAS = ["ensenanzas", "familias", "modulos", "acceso_especializacion",
          "requisitos_acceso", "normativas", "continuacion_estudios", "fuentes"]


def tipo_de(con, tabla: str, columna: str) -> str:
    for r in con.execute(f"PRAGMA table_info({tabla})"):
        if r[1] == columna:
            return (r[2] or "TEXT").upper()
    return "TEXT"


def main() -> int:
    con = sqlite3.connect(DB)
    filas = []
    for tabla in TABLAS:
        total = con.execute(f"SELECT COUNT(*) FROM {tabla}").fetchone()[0]
        for r in con.execute(f"PRAGMA table_info({tabla})"):
            col = r[1]
            if col.endswith("_id") and col not in ("fuente_id", "normativa_id", "familia_principal_id",
                                                   "curso_id", "ciclo_id"):
                continue
            n = con.execute(
                f"SELECT COUNT(*) FROM {tabla} WHERE {col} IS NOT NULL AND TRIM(CAST({col} AS TEXT))<>''"
            ).fetchone()[0]
            desc, fuente, utilidad, clase = META.get(
                (tabla, col), (f"Campo {col}", "Interna", "—", "opcional"))
            filas.append({
                "tabla": tabla, "campo": col, "descripcion": desc,
                "tipo": tipo_de(con, tabla, col),
                "registros_cumplimentados": n, "registros_totales": total,
                "cobertura_pct": round(100 * n / total, 1) if total else 0.0,
                "fuente": fuente, "utilidad": utilidad, "clasificacion": clase,
            })
    con.close()

    (PROCESADOS / "inventario_campos.json").write_text(
        json.dumps(filas, ensure_ascii=False, indent=2), encoding="utf-8")

    orden = {"imprescindible": 0, "recomendado": 1, "opcional": 2,
             "pendiente": 3, "no_recomendado": 4}
    filas.sort(key=lambda f: (orden.get(f["clasificacion"], 9), f["tabla"], f["campo"]))

    lineas = ["# Inventario de campos de la base de datos del Asistente de FP", "",
              f"Generado automáticamente desde `datos/db/asistente_fp.sqlite` "
              f"({len(filas)} campos).", "",
              "| Campo | Tabla | Descripción | Tipo | Cumplimentados | Cobertura | Fuente | Utilidad | Clasificación |",
              "|---|---|---|---|---|---|---|---|---|"]
    for f in filas:
        lineas.append(
            f"| `{f['campo']}` | {f['tabla']} | {f['descripcion']} | {f['tipo']} | "
            f"{f['registros_cumplimentados']}/{f['registros_totales']} | {f['cobertura_pct']}% | "
            f"{f['fuente']} | {f['utilidad']} | {f['clasificacion']} |")
    (INFORMES / "inventario_campos.md").write_text("\n".join(lineas) + "\n", encoding="utf-8")

    from collections import Counter
    c = Counter(f["clasificacion"] for f in filas)
    print("campos inventariados:", len(filas))
    for k in ("imprescindible", "recomendado", "opcional", "pendiente", "no_recomendado"):
        print(f"  {k:16s} {c.get(k, 0)}")
    print("\nprincipales coberturas (ensenanzas):")
    for f in filas:
        if f["tabla"] == "ensenanzas":
            print(f"  {f['campo']:24s} {f['cobertura_pct']:5.1f}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
