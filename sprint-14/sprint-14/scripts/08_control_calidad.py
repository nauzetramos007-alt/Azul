#!/usr/bin/env python3
"""08_control_calidad.py · Comprobaciones de control antes de los entregables

Ejecuta las verificaciones exigidas y devuelve código de salida 0 sólo si todas
pasan. No modifica nada: abre la base de datos en modo lectura.

Comprueba:
  1. PRAGMA integrity_check
  2. PRAGMA foreign_key_check
  3. Las 223 enseñanzas siguen presentes (y su reparto por nivel)
  4. Las consultas de familia devuelven principal + adicionales
  5. Ninguna URL se presenta como título de normativa
  6. Los 4 títulos sin continuación de estudios siguen identificados
  7. El registro 12141601 conserva su ficha y denominación correctas
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DB = RAIZ / "datos" / "db" / "asistente_fp.sqlite"

fallos: list[str] = []


def ok(msg: str) -> None:
    print(f"   [OK]    {msg}")


def fallo(msg: str) -> None:
    print(f"   [FALLO] {msg}")
    fallos.append(msg)


def main() -> int:
    if not DB.exists():
        print(f"No existe la base de datos: {DB}")
        return 1
    con = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row
    c = con.cursor()

    print("1 · PRAGMA integrity_check")
    r = c.execute("PRAGMA integrity_check").fetchone()[0]
    ok(f"integridad de la base de datos: {r}") if r == "ok" else fallo(f"integridad: {r}")

    print("\n2 · Claves foráneas")
    v = c.execute("PRAGMA foreign_key_check").fetchall()
    ok("0 violaciones de clave foránea") if not v else fallo(f"{len(v)} violaciones de FK")

    print("\n3 · Las 223 enseñanzas")
    tot = c.execute("SELECT COUNT(*) FROM ensenanzas").fetchone()[0]
    ok(f"{tot} enseñanzas presentes") if tot == 223 else fallo(f"esperadas 223, hay {tot}")
    for r in c.execute("SELECT grado, nivel, COUNT(*) n FROM ensenanzas "
                       "GROUP BY grado, nivel ORDER BY grado, nivel"):
        print(f"           Grado {r['grado']} · nivel {r['nivel']}: {r['n']}")
    d = c.execute("SELECT COUNT(*) FROM ensenanzas WHERE grado='D'").fetchone()[0]
    e = c.execute("SELECT COUNT(*) FROM ensenanzas WHERE grado='E'").fetchone()[0]
    ok(f"grado D={d} · grado E={e}") if (d, e) == (185, 38) else fallo(f"reparto D/E inesperado: {d}/{e}")

    print("\n4 · Familias: principales y adicionales")
    n_rel = c.execute("SELECT COUNT(*) FROM ensenanza_familia").fetchone()[0]
    n_prin = c.execute("SELECT COUNT(*) FROM ensenanza_familia WHERE es_principal=1").fetchone()[0]
    n_adic = c.execute("SELECT COUNT(*) FROM ensenanza_familia WHERE es_principal=0").fetchone()[0]
    print(f"           relaciones={n_rel} · principales={n_prin} · adicionales={n_adic}")
    if n_prin == 223:
        ok("cada enseñanza tiene exactamente una familia principal")
    else:
        fallo(f"familias principales={n_prin}, se esperaban 223")
    if n_adic > 0:
        ok(f"{n_adic} familias adicionales conservadas")
    else:
        fallo("no se han encontrado familias adicionales")
    sin = c.execute("SELECT COUNT(*) FROM ensenanzas WHERE familia_principal_id IS NULL").fetchone()[0]
    ok("ninguna enseñanza sin familia") if sin == 0 else fallo(f"{sin} enseñanzas sin familia")
    # La consulta del asistente debe devolver TODAS las familias de un título
    r = c.execute("""
        SELECT e.codigo_oficial, GROUP_CONCAT(f.denominacion, ' | ') fams, COUNT(*) n
        FROM ensenanzas e
        JOIN ensenanza_familia ef ON ef.ensenanza_id = e.ensenanza_id
        JOIN familias f ON f.familia_id = ef.familia_id
        WHERE e.codigo_oficial = '12142501'
        GROUP BY e.ensenanza_id""").fetchone()
    if r and r["n"] == 2:
        ok(f"ejemplo 12142501 devuelve sus 2 familias: {r['fams']}")
    else:
        fallo("la consulta de familias no devuelve principal + adicional")
    multi = c.execute("SELECT COUNT(*) FROM (SELECT ensenanza_id FROM ensenanza_familia "
                      "GROUP BY ensenanza_id HAVING COUNT(*)=2)").fetchone()[0]
    ok(f"{multi} enseñanzas con doble familia") if multi == 9 else fallo(f"doble familia: {multi}, se esperaban 9")

    print("\n5 · Ninguna URL como título de normativa")
    # Proyección segura que debe usar el asistente
    filas = c.execute("""
        SELECT n.normativa_id,
               CASE WHEN n.titulo IS NOT NULL AND TRIM(n.titulo) <> ''
                     AND n.titulo NOT LIKE 'http%'
                    THEN n.titulo ELSE 'Norma oficial' END AS titulo_mostrable,
               n.url_oficial
        FROM normativas n""").fetchall()
    con_url = [f for f in filas if f["titulo_mostrable"].strip().lower().startswith("http")]
    ok(f"0 de {len(filas)} títulos mostrables son una URL") if not con_url else \
        fallo(f"{len(con_url)} títulos mostrarían una URL")
    reales = sum(1 for f in filas if f["titulo_mostrable"] != "Norma oficial")
    print(f"           con título legible: {reales} · como «Norma oficial»: {len(filas)-reales}")
    rel = c.execute("SELECT COUNT(*) FROM normativas WHERE url_oficial NOT LIKE 'http%'").fetchone()[0]
    ok("todas las url_oficial son absolutas") if rel == 0 else fallo(f"{rel} url_oficial relativas")

    print("\n6 · Títulos sin continuación de estudios")
    # Antes de la corrección eran 4. Al corregir 12341601 (FP Básica) su ficha
    # correcta aportó su línea de continuación («Un ciclo formativo de grado
    # medio…»), que antes estaba mal atribuida al registro de Grado Medio
    # 12141601. Quedan 3 huecos reales, y 12141601 conserva las suyas.
    esperados = {"12242602", "12441004", "12541202"}
    sin_cont = {r[0] for r in c.execute("""
        SELECT e.codigo_oficial FROM ensenanzas e
        LEFT JOIN continuacion_estudios x ON x.ensenanza_id = e.ensenanza_id
        WHERE x.continuacion_id IS NULL""")}
    print(f"           identificados: {sorted(sin_cont)}")
    if sin_cont == esperados:
        ok("los títulos sin continuación siguen identificados y ninguno se ha inventado")
    else:
        fallo(f"títulos sin continuación: {sorted(sin_cont)} (esperados {sorted(esperados)})")
    # 12141601 debe conservar sus 3 líneas propias
    n_121 = c.execute("""SELECT COUNT(*) FROM continuacion_estudios x
                         JOIN ensenanzas e ON e.ensenanza_id = x.ensenanza_id
                         WHERE e.codigo_oficial='12141601'""").fetchone()[0]
    ok(f"12141601 conserva {n_121} líneas de continuación propias") if n_121 == 3 else \
        fallo(f"12141601 tiene {n_121} líneas de continuación, se esperaban 3")
    n_tit_cont = c.execute("SELECT COUNT(DISTINCT ensenanza_id) FROM continuacion_estudios").fetchone()[0]
    n_filas_cont = c.execute("SELECT COUNT(*) FROM continuacion_estudios").fetchone()[0]
    ok(f"{n_filas_cont} filas de continuación en {n_tit_cont} enseñanzas")

    print("\n7 · Registro 12141601 (Grado Medio) intacto")
    r = c.execute("SELECT * FROM ensenanzas WHERE codigo_oficial='12141601'").fetchone()
    if r and r["rotulo_oficial"] == "Técnico en Carpintería y Mueble" \
            and r["titulacion_obtenida"] == "Técnico" \
            and r["nivel"] == 2 and r["url_ficha_oficial"].endswith("/carpinteria-mueble.html"):
        ok("12141601 conserva rótulo, titulación, nivel y ficha de Grado Medio")
    else:
        fallo(f"12141601 alterado: {dict(r) if r else 'no encontrado'}")

    print("\n8 · Registro 12341601 (FP Básica) corregido")
    r = c.execute("SELECT * FROM ensenanzas WHERE codigo_oficial='12341601'").fetchone()
    if r and r["rotulo_oficial"] == "Título Profesional Básico en Carpintería y Mueble" \
            and r["titulacion_obtenida"] == "Título Profesional Básico" \
            and r["nivel"] == 1 and r["url_ficha_oficial"].endswith("/fpb-carpinteria-mueble.html"):
        ok("12341601 corregido correctamente")
    else:
        fallo(f"12341601 no corregido: {dict(r) if r else 'no encontrado'}")

    copia = DB.parent / "asistente_fp_backup_pre_correccion.sqlite"
    print("\n9 · Copia de seguridad")
    ok(f"existe {copia.name}") if copia.exists() else fallo("no existe la copia de seguridad")

    con.close()

    print("\n" + "=" * 60)
    if fallos:
        print(f"RESULTADO: {len(fallos)} COMPROBACION(ES) FALLIDA(S)")
        for f in fallos:
            print(f"   - {f}")
        return 1
    print("RESULTADO: TODAS LAS COMPROBACIONES SUPERADAS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
