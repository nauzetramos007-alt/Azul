# Asistente de orientación sobre Formación Profesional · EQUIPO AZUL

**Brief:** 3 · Asistente de FP (en `briefs_y_rubrica.md`; en notas internas del equipo se le llamó «brief 2») · **Curso:** IFCD107 · Especialista en IA · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Sprint:** 14 (entrega en `sprint-14/`) · **Defensa:** día 2 del Sprint 17

> **Estado del proyecto: Sprint 14 cerrado, asistente pendiente.** Lo que hay en este repositorio es la **base documental auditada** y el **baseline medido**. El asistente con RAG, el demostrador y la memoria son de los sprints 15, 16 y 17. **No se declara verificado lo que no lo está**: los campos que no se pudieron confirmar están vacíos en el catálogo, y el detalle de qué falta y por qué está en `sprint-14/datos/auditoria/Informe_Auditoria_FP.md`.

## 1. El problema en 3 líneas

- **Pregunta de negocio:** «¿Puede un asistente responder preguntas sobre los títulos de FP **usando solo documentación oficial y citando la fuente**, sin inventar, y podemos **medir** su fiabilidad con un banco de preguntas de referencia?»
- **Decisión que apoya y para quién:** qué información se da a quien pregunta por un ciclo (requisitos, duración, módulos, normativa). La usa el **departamento de orientación de un centro de FP**. Hoy se busca a mano entre TodoFP, el BOE y los currículos autonómicos, o se responde de memoria: **la respuesta no deja rastro de la fuente**, así que un error no se detecta.
- **Métrica de éxito:** negocio → respuestas correctas y **0 invenciones** en el banco de 40 preguntas · técnica → **aciertos sobre 40** + respuestas con cita · baseline → **19/40 (47,5 %) con 5 invenciones**.

## 2. Resultados en una tabla

| Sistema | Métrica principal (banco de 40) | Aciertos con respuesta (28) | Aciertos sin respuesta (12) | Invenciones | Respuestas con cita | Tiempo |
|---|---|---|---|---|---|---|
| **Baseline: TF-IDF + umbral 0,12** | **19/40 (47,5 %)** | 12/28 | 7/12 | **5** | 27/40 | < 5 s |
| Diagnóstico post hoc: TF-IDF solo con fichas (214 doc.) | 24/40 (60 %) | — | — | 5 | — | < 5 s |
| Recuperación semántica + RAG (S15) | *pendiente* | — | — | — | — | — |
| **Candidato final (S16)** | *pendiente* | — | — | — | — | — |

> **Dos conjuntos distintos, dos cifras distintas.** Este repositorio maneja **214 registros auditados** (todos con código oficial de 8 dígitos verificado) y, **aparte**, **9 títulos nuevos detectados** que el Ministerio publica hoy y que **no formaban parte del catálogo de partida** (ninguno tiene código publicado, y no se le inventa). Los 9 **no están incluidos** en los 214: se entregan en `sprint-14/datos/auditoria/08_titulos_nuevos.csv` como propuesta de ampliación. Comprobación: `sprint-14/datos/auditoria/Informe_Control_Calidad_Final.md`, apartado 12 bis.

**Criterio de éxito declarado antes de medir:** ≥ 32/40, **0 invenciones** y ≥ 90 % con cita. **El baseline no lo cumple**, y es lo esperado: su función es fijar el listón. Lo importante es **por qué** falla:

| Tipo de pregunta | Preguntas | Aciertos del baseline |
|---|---|---|
| Directas (el dato está en una ficha) | 20 | 60 % |
| De varias fuentes (contar o comparar) | 8 | **0 %** |
| Sin respuesta en los documentos | 8 | 50 % |
| Intentos de engaño | 4 | 75 % |

*El detalle, el análisis de errores y la sensibilidad del umbral están en `sprint-14/02_baseline.ipynb`.*

## 3. Estructura del repositorio

```
Solucion_S14_FP/                       # raíz del repositorio del equipo
├── README.md                          # este archivo
├── requirements.txt                   # versiones fijas
└── sprint-14/
    ├── ficha_proyecto.md                  # anexo A: pregunta, decisión, datos, métrica, riesgos
    ├── plan_datos_licencias.md            # fuentes, licencias leídas, linaje, calidad, partición
    ├── 01_eda.ipynb                       # EDA del catálogo: cobertura, sesgos, anomalías (ejecutado)
    ├── 02_baseline.ipynb                  # baseline TF-IDF con métrica fijada antes (ejecutado)
    ├── backlog_y_sprints.md               # 15 historias, objetivos y retro
    ├── riesgos_eticos.md                  # checklist ético, RGPD / AI Act y 8 riesgos
    ├── autoevaluacion_nauzet.md           # autoevaluación + coevaluación (individual)
    ├── autoevaluacion_juanjo.md           # autoevaluación + coevaluación (individual)
    ├── banco_preguntas_40.csv             # las 40 preguntas de referencia (20+8+8+4)
    ├── scripts/                           # 4 scripts: de las fuentes al catálogo y al banco
    │   ├── 02_indice_todofp.py            # TodoFP → indice_todofp.json
    │   ├── 03_verificar_boe.py            # BOE → verificacion_boe.json
    │   ├── 04_generar_catalogo.py         # catálogo auditado (CSV) + 08_titulos_nuevos.csv
    │   └── 05_banco_preguntas.py          # las 40 preguntas de referencia
    ├── datos/
    │   ├── original/
    │   │   └── Datos_FP.zip                # fichero de partida, intacto
    │   ├── procesados/
    │   │   ├── Catalogo_FP_Espana_verificado.csv   # 214 registros auditados
    │   │   ├── indice_todofp.json                  # 232 ofertas con sus fichas
    │   │   └── verificacion_boe.json               # reales decretos analizados
    │   └── auditoria/
    │       ├── Informe_Auditoria_FP.md     # informe de auditoría (12 apartados + estadísticas)
    │       ├── Informe_Control_Calidad_Final.md  # segunda auditoría: contradicciones, errores y cifras definitivas
    │       ├── Registro_Fuentes.md         # qué se consultó, cuándo y con qué permiso
    │       └── 08_titulos_nuevos.csv       # los 9 títulos adicionales (fuera de los 214)
```

*Las carpetas `sprint-15/`, `sprint-16/` y `sprint-17/` se crearán en su momento.*

> **Nota sobre la entrega reducida.** Se han retirado de la entrega las cachés de descarga (260 páginas de TodoFP y 199 documentos del BOE), los catálogos del MEFPD en PDF, los CSV intermedios de extracción y emparejamiento y las exportaciones JSON/XLSX del catálogo, porque **no hacen falta para reproducir los cuadernos**: los scripts `02`-`05` los vuelven a generar si se ejecutan. La comprobación del inventario contra el catálogo oficial del MEFPD (214 códigos y denominaciones coincidentes) se hizo durante la auditoría y su resultado está en el informe de auditoría.

*Las carpetas `sprint-15/`, `sprint-16/` y `sprint-17/` se crearán en su momento.*

## 4. Cómo reproducirlo (pasos exactos)

**Requisitos:** **Python 3.11.15** · probado en **Windows 10 Pro (10.0.19045)** · **GPU: no hace falta** · conexión a internet (solo la primera vez, para descargar las fuentes).

```bash
cd Solucion_S14_FP
python -m venv .venv
.venv\Scripts\activate            # Windows
# source .venv/bin/activate       # Linux / macOS
pip install -r requirements.txt

# 1) Cadena de datos: fuentes oficiales → catálogo → banco de preguntas
#    (la primera vez tarda 30-45 min por las descargas del BOE; si los tres ficheros
#    de datos/procesados/ ya están, este paso NO es necesario para ejecutar los cuadernos)
python sprint-14/scripts/02_indice_todofp.py
python sprint-14/scripts/03_verificar_boe.py
python sprint-14/scripts/04_generar_catalogo.py
python sprint-14/scripts/05_banco_preguntas.py

# 2) Cuadernos, en orden
jupyter lab sprint-14     # 01_eda.ipynb y después 02_baseline.ipynb
```

**Semilla fija:** `SEMILLA = 42` en ambos cuadernos (el baseline no usa azar: TF-IDF es determinista).

**Qué se debe obtener exactamente** (si no sale esto, algo se ha descargado mal):

| Comprobación | Valor esperado |
|---|---|
| Registros del catálogo auditado | **214** × 31 columnas |
| Estado de verificación | **203 VERIFICADO · 11 VERIFICADO CON MATICES · 0 pendientes · 0 no localizados** |
| Cobertura de campos esenciales (sobre los 214) | **100 % en los 11 campos esenciales** (código, denominación, familia, grado, nivel, titulación, duración, módulos, competencia, formación en empresa y normativa) |
| Títulos nuevos detectados (fuera de los 214) | **9**, confirmados salvo el código oficial, que no está publicado |
| Ofertas publicadas en TodoFP | **232** |
| Documentos del BOE analizados | **232 de 232** (0 incidencias: el título se localiza dentro de cada real decreto) |
| Banco de preguntas | **40** (20 directas + 8 varias fuentes + 8 sin respuesta + 4 engaño) |
| **Baseline** | **19/40 respuestas correctas · 5 invenciones · 27/40 con cita** |

**Si no hay conexión:** los cuadernos funcionan con lo que ya está en `datos/procesados/`, porque **no descargan nada**. Solo los scripts necesitan conexión la primera vez.

## 5. Cómo lanzar el demostrador

**Pendiente del Sprint 16.** Está previsto en Streamlit (`sprint-16/demostrador/app.py`): se escribe una pregunta, el asistente responde **con la cita y el enlace oficial**, muestra el fragmento en el que se apoya y, si no encuentra fundamento, responde **«no consta en los documentos»**. **Plan B:** vídeo de 90 s.

## 6. Datos y licencias

| Conjunto | Fuente | Licencia | ¿Incluido en el repo? |
|---|---|---|---|
| Catálogo de partida (214 registros) | `Datos_FP.zip`, material del reto | sin licencia declarada en el propio fichero; se conserva intacto como punto de partida y no se redistribuye | **sí**, tal cual |
| Catálogos de grado D y E (edición 2025) | [MEFPD · Librería](https://www.libreria.educacion.gob.es/ebook/186977/free_download/) · NIPO 164-25-063-3 y 164-25-064-9 | publicación oficial; se citan los datos y **no se redistribuye el PDF** | **sí**, el PDF y su texto (uso académico) |
| Fichas de los ciclos | [TodoFP · familias profesionales](https://www.todofp.es/que-estudiar/familias-profesionales.html) | **aviso legal de TodoFP**: se autoriza la reproducción de los textos **citando al Ministerio** y manteniéndolos íntegros | no se redistribuyen; los datos verificados van en el catálogo, con la URL de cada ficha |
| Reales decretos | [BOE](https://www.boe.es/) | condiciones de reutilización del BOE (**CC BY-NC-ND 4.0**); las disposiciones legales no son objeto de propiedad intelectual | no se redistribuyen; la URL de cada real decreto está en el campo `URL_normativa` de cada registro |

**Atribución obligatoria:** Fuentes: Ministerio de Educación, Formación Profesional y Deportes (*Catálogo de ofertas formativas de grado D y E*, edición 2025, y portal **TodoFP**) y Boletín Oficial del Estado (reales decretos de establecimiento de cada título). Consulta: 26/11/2026. **Ninguno de los dos organismos patrocina ni respalda este trabajo.**

**No hay datos personales** en el repositorio: son títulos oficiales, códigos, horas y normativa. No hay claves ni credenciales.

## 7. IA responsable (resumen)

- **Clasificación de riesgo (AI Act):** **limitado**, con **obligaciones de transparencia**. Es un sistema que interactúa con personas (chat) y se limita a informar sobre ofertas formativas; **no evalúa ni decide sobre el acceso de nadie a la educación**. **Datos personales: no.** No requiere EIPD con el diseño actual. Justificación en `sprint-14/riesgos_eticos.md`, parte B.
- **Riesgos principales** (8 registrados): **alucinación** (inventar un título o unas horas) · **mezcla LOE/LOGSE** (4 registros lo son) · **confundir lo estatal con lo autonómico** · **uso indebido** para admitir alumnado · **sobreconfianza** del orientador · **preguntas fuera de alcance** (grado C, notas de corte, precios) · **documentación desactualizada** · **datos personales en el chat**.
- **Medidas ya aplicadas en S14:** banco con **12 preguntas que no se pueden responder** para medir la invención; **cita obligatoria**; umbral de abstención; campos autonómicos vacíos en vez de inventados; fecha de consulta y enlace en cada registro.
- **Limitaciones y usos no permitidos:** sin información autonómica (modalidad, horario) ni grado C; no sustituye a la secretaría del centro ni a la normativa; **prohibido** su uso para decisiones sobre personas.
- **Uso de IA (declaración honesta).** Se usó un asistente de IA como apoyo de redacción y de revisión, nunca como fuente de datos. **Qué se le pidió:** ordenar los borradores de la ficha, el plan de datos y el backlog; revisar la redacción de las lecturas de los cuadernos. **Qué se comprobó a mano, abriendo la fuente:**
  - que los catálogos oficiales y TodoFP se descargan (HTTP 200 y tamaños exactos) y que el BOE sirve el texto completo de cada real decreto;
  - que las condiciones de reutilización son las que se citan (leídas en el aviso legal de TodoFP y en el del BOE);
  - **todas las cifras** de este README salen de ejecutar los scripts y los cuadernos, no de una respuesta del asistente.
  - **Un caso en el que el proceso se equivocó y se detectó:** en una primera pasada, el script leyó como duración del curso MICE las 100 h de **un módulo** del real decreto (TodoFP publica 600 h). Al revisar la extracción se vio que era un error **nuestro**, no una contradicción de las fuentes: se corrigió para leer la duración solo del bloque de identificación del título. Queda documentado en `Informe_Auditoria_FP.md`, §9. **Qué se cambió por ello:** toda cifra extraída de un documento pasa ahora por una comprobación de coherencia antes de entrar en el catálogo.
  - **Nunca** se enviaron datos personales ni claves a ninguna IA.

## 8. Equipo y contribuciones

| Persona | Roles (S14 / S15 / S16) | Contribución principal |
|---|---|---|
| **Nauzet** | S14: Scrum Master + Responsable de IA responsable · S15: Responsable técnico + Responsable de datos · S16: Scrum Master + Responsable técnico | Ficha y objetivos de sprint; registro de riesgos y clasificación AI Act; cuaderno del baseline y el banco de preguntas; revisión cruzada del plan de datos y del EDA |
| **Juanjo** | S14: Responsable técnico + Responsable de datos · S15: Scrum Master + Responsable de IA responsable · S16: Responsable de datos + Responsable de IA responsable | Búsqueda y lectura de las licencias; scripts de descarga y verificación; auditoría del catálogo y linaje; cuaderno del EDA y del informe de calidad; revisión cruzada de la ficha y de los riesgos |

**Todo el trabajo se elabora y se revisa conjuntamente**; la tabla indica quién **lidera** cada parte, no quién la hace solo. Convención de commits: `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`). **Todas las personas deben tener commits propios**: la subida a GitHub está **pendiente**.

## 9. Evidencias de metodología

- **Tablero:** se carga con una tarjeta por historia (15 historias de `sprint-14/backlog_y_sprints.md`). **Pendiente de enlazar** la URL del tablero o guardar capturas en `sprint-14/scrum/`.
- **Backlog y objetivos:** `sprint-14/backlog_y_sprints.md` (criterios, tamaño, sprint, responsable; objetivo medible S14-S17; ceremonias y retro).
- **Verificación y trazabilidad:** `sprint-14/datos/auditoria/Registro_Fuentes.md` (qué se consultó y con qué permiso) y, en cada registro del catálogo, los campos `URL_ficha_oficial`, `URL_normativa` y `Fuente_por_campo`.
- **Control de calidad final:** `sprint-14/datos/auditoria/Informe_Control_Calidad_Final.md` (segunda auditoría independiente: contradicciones detectadas, ocho errores corregidos y comparación de cifras antes/después).
- **Auditoría:** `sprint-14/datos/auditoria/` (informe, fuentes, cambios, pendientes y trazabilidad del emparejamiento).

## 10. Créditos y licencia del código

- **Datos:** Ministerio de Educación, Formación Profesional y Deportes (catálogos y TodoFP) y Boletín Oficial del Estado (ver §6).
- **Librerías:** pandas 3.0.6 · numpy 2.4.3 · matplotlib 3.11.2 · scikit-learn 1.9.1 · openpyxl 3.1.5 · pypdf 7.1.1.
- **Licencia del código:** uso académico dentro del programa IFCD107.

---

## Revisión con la rúbrica

> Sprint 14. Rúbrica completa en `entrega_y_rubrica.md` (carpeta `2_Entregar` del sprint), apartado 3. La revisión la hace **quien no escribió esa parte**: como el proyecto se elabora en equipo, se ha repartido por turnos y **quien lideró una parte no la ha revisado**.

**Revisado por:** **Juanjo** (revisó `01_eda.ipynb`, `02_baseline.ipynb` y los scripts) y **Nauzet** (revisó `ficha_proyecto.md`, `plan_datos_licencias.md`, `riesgos_eticos.md` y los informes de auditoría) · **Fecha:** 26/11/2026

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---|---|
| **Corrección técnica** | **4** | Los dos cuadernos se ejecutan de arriba abajo sin errores y el baseline da 19/40. La métrica y el umbral están escritos en el apartado 0 **antes** de medir; el banco de 40 preguntas se cerró antes de construir el baseline; el EDA incluye análisis por subgrupos (por familia y por nivel) y **un hallazgo que cambia el enfoque**: los 4 títulos LOGSE y los 9 títulos que faltaban, recogidos en la ficha y en el informe. *Lo más flojo:* 11 registros quedan en «verificado con matices» (4 títulos LOGSE, 5 con la denominación del real decreto escrita de otra forma y 2 con el enlace de TodoFP sustituido) y el nivel CINE solo está en 161 de 214. |
| **Reproducibilidad** | **3** | Siguiendo solo este README se regeneran los 214 registros con **203 VERIFICADO** y el baseline da **19/40**: los cuatro scripts van numerados y reproducen la cadena completa desde las fuentes oficiales. Hay `requirements.txt`, versión de Python y semilla. **No se pone 4 porque los commits de las dos personas todavía no existen** y porque la primera ejecución descarga 118 MB del BOE. |
| **Análisis y comunicación al cliente** | **3** | La ficha dice qué decisión mejora y qué pasa hoy sin el asistente; la métrica está en el idioma del cliente (preguntas acertadas y **respuestas inventadas**, que es lo que un orientador no puede permitirse). **No se pone 4 porque el valor no está cuantificado en horas ni euros**: falta que el centro diga cuánto tiempo dedica hoy a cada consulta. |
| **IA responsable** | **4** | El README (§7) dice qué se pidió a la IA, qué se comprobó a mano y **qué se cambió**, con un caso concreto en que el proceso se equivocó (la duración de un módulo tomada como duración del curso) y cómo se detectó. El registro tiene **8 riesgos específicos** con probabilidad, impacto, medida y responsable, la clasificación RGPD / AI Act está razonada sobre el uso previsto, y **cada riesgo alto tiene su mitigación enlazada a una historia** del backlog. |

**Lo primero que mejoraríamos:** bajar las **5 invenciones** del baseline (el fallo que el cliente no puede permitirse) y pedir al centro el tiempo que dedica hoy a cada consulta, para poder traducir el acierto a horas ahorradas.
