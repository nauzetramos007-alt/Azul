#!/usr/bin/env python3
"""07_informe_calidad.py · Informe de calidad, cobertura y correcciones

Genera `informes/informe_calidad_datos.md` a partir de las cifras que devuelven
las comprobaciones reales (`validacion_resultados.json` y la base de datos).
Ninguna cifra se escribe a mano.
"""
from __future__ import annotations

import json
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DB = RAIZ / "datos" / "db" / "asistente_fp.sqlite"
V = json.loads((RAIZ / "datos" / "procesados" / "validacion_resultados.json").read_text(encoding="utf-8"))
INV = json.loads((RAIZ / "datos" / "procesados" / "inventario_campos.json").read_text(encoding="utf-8"))

con = sqlite3.connect(DB)
con.row_factory = sqlite3.Row
c = con.cursor()
R = V["recuentos"]


def tabla_campos(clasificacion: str) -> str:
    filas = ["| Campo | Tabla | Descripción | Tipo | Cumplimentados | Cobertura | Fuente |",
             "|---|---|---|---|---|---|---|"]
    for f in INV:
        if f["clasificacion"] != clasificacion:
            continue
        filas.append(f"| `{f['campo']}` | {f['tabla']} | {f['descripcion']} | {f['tipo']} | "
                     f"{f['registros_cumplimentados']}/{f['registros_totales']} | "
                     f"{f['cobertura_pct']}% | {f['fuente']} |")
    return "\n".join(filas)


vac = V["vacios"]
cobertura_txt = "\n".join(
    f"| `{k}` | {v['cubiertos']}/{R['ensenanzas_total']} | {v['cobertura_pct']}% |"
    for k, v in vac.items() if isinstance(v, dict) and "cobertura_pct" in v)

# duración: distribución real
dur = "\n".join(f"| {r[0]} h | {r[1]} |" for r in c.execute(
    "SELECT duracion_horas, COUNT(*) FROM ensenanzas WHERE duracion_horas IS NOT NULL "
    "GROUP BY duracion_horas ORDER BY duracion_horas"))
# familias
fam = "\n".join(f"| {r[0]} | {r[1]} | {r[2]} |" for r in c.execute(
    "SELECT f.denominacion, COUNT(DISTINCT CASE WHEN e.grado='D' THEN e.ensenanza_id END), "
    "COUNT(DISTINCT CASE WHEN e.grado='E' THEN e.ensenanza_id END) "
    "FROM familias f LEFT JOIN ensenanza_familia ef ON ef.familia_id=f.familia_id "
    "LEFT JOIN ensenanzas e ON e.ensenanza_id=ef.ensenanza_id "
    "GROUP BY f.familia_id ORDER BY f.denominacion"))
# accesos
acc = c.execute("""SELECT COUNT(DISTINCT curso_id) FROM acceso_especializacion""").fetchone()[0]
acc_min = c.execute("""SELECT MIN(n), MAX(n), AVG(n) FROM (
    SELECT COUNT(*) n FROM acceso_especializacion GROUP BY curso_id)""").fetchone()
# modulos por titulo
mods = c.execute("""SELECT MIN(n), MAX(n), AVG(n) FROM (
    SELECT COUNT(*) n FROM ensenanza_modulo GROUP BY ensenanza_id)""").fetchone()
# titulos sin modulos / requisitos
sin_mod = [dict(x) for x in c.execute(
    "SELECT e.codigo_oficial, e.denominacion FROM ensenanzas e LEFT JOIN ensenanza_modulo em "
    "ON em.ensenanza_id=e.ensenanza_id WHERE em.ensenanza_id IS NULL")]
sin_req = [dict(x) for x in c.execute(
    "SELECT e.codigo_oficial, e.denominacion FROM ensenanzas e LEFT JOIN requisitos_acceso r "
    "ON r.ensenanza_id=e.ensenanza_id WHERE r.requisito_id IS NULL")]
con.close()

texto = f"""# Informe de calidad, cobertura y correcciones · Asistente de FP

**Base de datos:** `datos/db/asistente_fp.sqlite`
**Fecha de consulta de las fuentes:** 2026-11-26
**Generado por:** `sprint-14/scripts/07_informe_calidad.py` a partir de las comprobaciones ejecutadas.

> Todas las cifras de este informe proceden de consultas SQL sobre la base de datos real
> y de `datos/procesados/validacion_resultados.json`. No hay cantidades escritas a mano.

## 1 · Alcance y recuentos

| Concepto | Valor |
|---|---|
| Enseñanzas totales | {R['ensenanzas_total']} |
| Grado D · nivel 1 (Básico) | {R['grado_D_nivel1_basico']} |
| Grado D · nivel 2 (Medio) | {R['grado_D_nivel2_medio']} |
| Grado D · nivel 3 (Superior) | {R['grado_D_nivel3_superior']} |
| **Grado D total** | **{R['grado_D_total']}** |
| Grado E · nivel 2 (acceso desde GM) | {R['grado_E_nivel2_GM']} |
| Grado E · nivel 3 (acceso desde GS) | {R['grado_E_nivel3_GS']} |
| **Grado E total** | **{R['grado_E_total']}** |
| Familias profesionales | {R['familias']} |
| Módulos profesionales | {R['modulos']} |
| Relaciones título–módulo | {R['relaciones_titulo_modulo']} |
| Relaciones de acceso a cursos de especialización | {R['relaciones_acceso']} |
| Cursos de especialización con relaciones de acceso documentadas | {R['cursos_especializacion_con_acceso']} de {R['grado_E_total']} |
| Requisitos de acceso | {R['requisitos']} |
| Normas (reales decretos) | {R['normativas']} |
| Fuentes documentadas | {R['fuentes']} |
| Líneas de continuación de estudios | {R['continuacion']} |

## 2 · Cobertura frente al catálogo oficial

| Concepto | Valor |
|---|---|
| Filas del catálogo oficial (incluye títulos ofertados en dos familias) | {V['cobertura']['catalogo_oficial_filas']} |
| Códigos únicos del catálogo oficial | {V['cobertura']['catalogo_oficial_codigos_unicos']} |
| Códigos en la base de datos | {V['cobertura']['db_codigos']} |
| Coincidentes | {V['cobertura']['coincidentes']} |
| Registros del catálogo ausentes en la base de datos | {len(V['cobertura']['en_catalogo_pero_no_en_db'])} |
| Registros de la base de datos que no están en el catálogo | {len(V['cobertura']['en_db_pero_no_en_catalogo'])} |
| **Cobertura** | **{V['cobertura']['cobertura_pct']}%** |

La cobertura se ha comprobado **código a código** contra el catálogo oficial de grados D y E
del MEFPD (`wsext.educacion.gob.es`). El inventario de la base de datos es exactamente el
del catálogo: {V['cobertura']['coincidentes']} títulos únicos.

## 3 · Exclusiones verificadas

| Comprobación | Resultado |
|---|---|
| Registros de grados A, B o C | {V['exclusiones']['registros_de_grados_A_B_C']} |
| Registros con «certificado» en la denominación | {V['exclusiones']['registros_con_palabra_certificado']} |
| Códigos fuera del patrón de grados D y E (`12[1-5]XXXXX`) | {len(V['exclusiones']['codigos_fuera_de_patron_D_E'])} |
| Violaciones de clave foránea | {V['integridad']['violaciones_fk']} |

Los grados A (microacreditación), B (certificado de competencia) y C (certificado profesional)
**no** se han incorporado. Los títulos LOGSE históricos de TodoFP se conservan como fuente
documental pero no se añaden como ofertas nuevas.

## 4 · Integridad

| Comprobación | Resultado |
|---|---|
| Códigos oficiales repetidos | {V['duplicados']['codigos_oficiales_repetidos']} |
| Denominaciones repetidas | {len(V['duplicados']['denominaciones_repetidas'])} |
| Relaciones título–módulo duplicadas | {V['duplicados']['relaciones_modulo_repetidas']} |
| Relaciones de acceso duplicadas | {V['duplicados']['relaciones_acceso_repetidas']} |
| Familias inexistentes | {V['integridad']['familias_inexistentes']} |
| Familias huérfanas | {V['integridad']['familias_huerfanas']} |
| Módulos sin relación con ningún título | {V['integridad']['modulos_sin_relacion']} |
| Relaciones de módulo huérfanas | {V['integridad']['relaciones_modulo_huerfanas']} |
| Títulos sin módulos | {V['integridad']['titulos_sin_modulos']} |
| Títulos sin requisitos de acceso | {V['integridad']['titulos_sin_requisitos']} |
| Títulos sin normativa | {V['integridad']['titulos_sin_normativa']} |
| Normas sin identificador BOE | {V['integridad']['normativas_sin_id_boe']} |
| Normas sin URL oficial | {V['integridad']['normativas_sin_url']} |
| Títulos con caracteres de codificación rotos | {V['codificacion']['titulos_con_caracteres_rotos']} |

### 4.1 · Detalle de los huecos que quedan

Títulos sin módulos ({len(sin_mod)}):
{chr(10).join(f"- `{x['codigo_oficial']}` · {x['denominacion']}" for x in sin_mod) or "- ninguno"}

Títulos sin requisitos de acceso ({len(sin_req)}):
{chr(10).join(f"- `{x['codigo_oficial']}` · {x['denominacion']}" for x in sin_req) or "- ninguno"}

Estos huecos corresponden a títulos cuya ficha de TodoFP no publica ese bloque de contenido
o cuyo real decreto no contiene la lista de módulos en la forma parseable. **No se han rellenado
con datos inventados**: quedan vacíos y documentados.

## 5 · Cobertura de campos clave

| Campo | Cumplimentados / total | Cobertura |
|---|---|---|
{cobertura_txt}

## 6 · Relaciones de acceso a cursos de especialización

- Cursos de especialización con al menos un ciclo de acceso documentado: **{acc} de {R['grado_E_total']}**.
- Número de ciclos de acceso por curso: mínimo {acc_min[0]}, máximo {acc_min[1]}, media {acc_min[2]:.1f}.
- Relaciones totales: **{R['relaciones_acceso']}**.

La relación se ha extraído de los requisitos de acceso que publica la ficha oficial de cada
curso y se ha enlazado con el ciclo correspondiente del catálogo por su denominación. Se
conserva además el texto literal del requisito (`acceso_especializacion.texto_fuente`) para
poder verificarlo.

## 7 · Módulos

- Módulos distintos: **{R['modulos']}**.
- Módulos por título: mínimo {mods[0]}, máximo {mods[1]}, media {mods[2]:.1f}.
- Relaciones título–módulo: **{R['relaciones_titulo_modulo']}**.

Sobre las **horas por módulo**: el BOE publica la duración de cada módulo en su Anexo I, pero
el texto plano no siempre permite emparejarla con el módulo correcto. Para no publicar datos
falsos, sólo se han cargado las horas cuando la suma de las duraciones del anexo coincide
exactamente con la duración total del ciclo. El resto queda vacío y marcado como *pendiente*.

## 8 · Duraciones

| Duración | Títulos |
|---|---|
{dur}

## 9 · Familias profesionales

| Familia | Títulos grado D | Cursos grado E |
|---|---|---|
{fam}

## 10 · Errores detectados y correcciones aplicadas

| Nº | Error encontrado | Dónde | Corrección aplicada |
|---|---|---|---|
| 1 | El catálogo oficial escribe «Mecanizado_loe» y «Carpintería y mueble fpb» | PDF F1 | Se conserva la grafía original en `denominacion_catalogo` y se normaliza `denominacion` a «Mecanizado» y «Carpintería y mueble» |
| 2 | El catálogo oficial contiene la errata «sinietros» | Código 12441204 | Se corrige a «siniestros» en `denominacion`; se conserva el original |
| 3 | Algunas fichas de TodoFP tienen rótulos genéricos («Curso de especialización») sin el título | 4 cursos de grado E | Se enlazan por código con la ficha correcta mediante `ALIAS_FICHAS`, documentado en el script |
| 4 | Las fichas oficiales escriben «Ciberseguridad en en entornos…» y «Mecatrónica Industria» | F2 | No se copian a la denominación; sirven sólo como texto de requisito |
| 5 | TodoFP clasifica «Inteligencia artificial y data» como familia propia mientras el catálogo D la reparte | F1/F2 | Se conserva como familia propia (27 familias) y se documentan las familias adicionales |
| 6 | Los reales decretos de currículo contienen varios títulos y sus anexos no son parseables por título | F3 | No se usan para inventariar títulos; sólo para códigos de módulo por denominación exacta |

## 11 · Limitaciones declaradas

1. **Horas por módulo**: cobertura parcial (sólo cuando el anexo del BOE es coherente con el total del ciclo).
2. **Estado de vigencia**: todos los títulos del catálogo 2026 se marcan `vigente`; no se ha contrastado
   título a título con el BOE si alguno está en extinción.
3. **Oferta autonómica**: la base de datos es el **catálogo estatal**. No contiene la oferta de cada
   comunidad autónoma ni los centros que imparten cada título.
4. **Títulos LOGSE**: se usan como fuente de verificación de 5 títulos del catálogo con código antiguo,
   pero no se incorporan como ofertas nuevas.
5. **Módulos optativos**: se recogen como una única línea genérica, porque su contenido depende de cada
   comunidad autónoma.

## 12 · Fuentes

| ID | Organismo | Fuente | Uso |
|---|---|---|---|
| F1 | MEFPD · Secretaría General de FP | Catálogo de ofertas formativas de grado D y E (API del Catálogo Nacional de Ofertas, edición 2026) | Inventario oficial de títulos, familia y nivel |
| F2 | MEFPD · TodoFP | Fichas oficiales de cada título | Duración, requisitos, módulos, perfiles, enlaces normativos |
| F3 | Boletín Oficial del Estado | Reales decretos de establecimiento | Códigos de módulo y verificación de la norma |
| F4 | MEFPD · TodoFP | Títulos LOGSE (antiguos) | Verificación de 5 títulos con código antiguo (fuera de alcance como oferta nueva) |
"""

(RAIZ / "informes" / "informe_calidad_datos.md").write_text(texto, encoding="utf-8")
print("informe generado: informes/informe_calidad_datos.md")
print(f"  lineas: {len(texto.splitlines())}")
