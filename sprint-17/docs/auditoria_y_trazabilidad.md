# Auditoría, correcciones y trazabilidad · Sprint 17

**EQUIPO AZUL · Nauzet y Juanjo** · IFCD107 · Brief 3 · Asistente de FP
**Fecha de la auditoría:** 06/12/2026 · **Cierre y verificación final:** 07/12/2026
**Destino:** `Sprint-17_07-12-2026/` (entrega definitiva). La carpeta `Sprint-17_06-12-2026/` queda **intacta como
respaldo**.
**Qué es este documento:** el registro de lo que se examinó, lo que se encontró y lo que se corrigió antes de entregar
el Sprint 17. **No es un entregable del sprint**: es la justificación de que las cifras de la defensa son verificables.

---

## 1 · Inventario de los materiales originales examinados

### 1.1 · Referencia oficial (consultada vía API de GitHub el 06/12/2026)

Repositorio `cCoolBoox/IFCD107-alumnado`, rama `main`, carpeta `sprints/S17`. **Descargado y leído:**

| Fichero oficial | Qué se usó para |
|---|---|
| `README.md` | Días, hitos (ensayo 11/12 · defensa 14/12), horas y Definition of Done |
| `3_Reto/2_Entregar/entrega_y_rubrica.md` | **Tabla A (qué ficheros se suben)**, **Tabla B (16 requisitos con nivel)** y la **rúbrica de 4 criterios** |
| `3_Reto/1_Trabajar/plantillas/plantilla_storytelling.md` | Estructura obligatoria de la plantilla (apartados 1–8 + «Revisión con la rúbrica») |
| `3_Reto/2_Entregar/autoevaluacion_y_coevaluacion.md` | Estructura de las hojas individuales |
| `1_Teoria/actividades/guion_defensa.md` | Guion de 10 minutos, método RESPONDE y las 10 preguntas tipo |
| `3_Reto/1_Trabajar/Reto_Sprint_17_una_pagina.md`, `3_Reto/3_Consultar/Reto_Sprint_17.md` y `paso_1…paso_5` | Enunciado, pasos y errores frecuentes |
| `1_Teoria/apuntes/apuntes_storytelling_y_defensa.md` | Pirámide de la comunicación, arco de 7 momentos y pitch |
| `4_Referencia/entrega_de_referencia/` (README + 4 ficheros de ejemplo) | Modelo de entrega correcta y qué **no** se sube |

> **No se ha podido leer el contenido de los PDF del repositorio oficial** (presentaciones `S17_00`, `S17_01`, las
> cuatro infografías de `4_Referencia/infografias` y los PDF de `pdf/`): se verificó su existencia y tamaño, pero no se
> descargaron ni se interpretaron. **No se afirma nada sobre su contenido.** Las plantillas y guías en Markdown, que son
> las que fijan los requisitos, sí se leyeron completas.

### 1.2 · Material de origen del proyecto (**35 ficheros** en `sprint-16/`)

Leídos íntegros o verificados con herramienta:

| Bloques | Ficheros | Cómo se examinó |
|---|---|---|
| Documentación | `sprint-16/README.md` (652 líneas), `docs/model_card.md`, `docs/riesgos_eticos.md`, `docs/leer.txt`, `descargas/` (2) | Lectura completa |
| Memoria y presentación | `docs/memoria_tecnica.pdf` (12 págs.), `docs/presentacion_proyecto_S16.pdf` (12), `docs/Asistente_FP_S16_comprension.pdf` (22) | Texto extraído con PyMuPDF: los dos primeros completos; del tercero se leyeron las **3 primeras páginas** para verificar el estilo editorial «COMPRENSIÓN», y se localizó por búsqueda de texto dónde aparece la advertencia metodológica en los tres |
| Métricas y metadatos | `modelo/metricas_s16.json`, `modelo/metadatos.json` | Lectura completa + comprobación por código |
| Cuaderno | `notebooks/04_evaluacion.ipynb` (61 celdas) | Celdas 37, 41, 50, 56, 57 y 59 leídas **con sus salidas** |
| Código | `demostrador/logica.py`, `demostrador/app.py`, `demostrador/tests/test_logica.py`, `requirements.txt` | Ejecutados (§5) |
| Figuras | `notebooks/figuras/` (**15 PNG**) | Dimensiones verificadas; 2 usadas sin retocar en la reserva |
| Datos y artefacto | `descargas/banco_preguntas.csv`, `modelo/modelo_candidato.joblib` | Cargados por el demostrador al ejecutarlo |
| Autoevaluaciones | `autoevaluacion_nauzet.md`, `autoevaluacion_juanjo.md` | Lectura completa |
| Vídeo | `docs/demo.mp4` | Inventariado (no se usa en S17) |

**Material de sprints anteriores consultado sólo como referencia cruzada:** `sprint-14/sprint-14/banco_preguntas.csv`,
`sprint-15/metadatos.json`, `sprint-15/registro.csv` (25 filas). S14 y S15 **no se han modificado**.

### 1.3 · Borrador previo de S17 (lo que se encontró en `sprint-17/`)

| Fichero | Estado en que se encontró |
|---|---|
| `sprint-17/plantilla_storytelling.md` | Completo y bien construido, con **una frase rota** en el apartado 2 |
| `sprint-17/presentacion_defensa.pdf` | 12 diapositivas correctas, pero **sólo texto**: sin un solo diagrama ni gráfico |
| `sprint-17/autoevaluacion_nauzet.md`, `autoevaluacion_juanjo.md` | Correctas y distintas entre sí, fechadas el 29/11/2026 |
| `_trabajo/guion_defensa.md` (428 líneas) | Excelente y completo, pero **no estaba en la carpeta de entrega** |
| `_trabajo/demo_reserva.mp4` | Primera versión del vídeo del plan B, **sin audio** (83,2 s, 1280 × 686, 25 fps) — **no estaba en la carpeta de entrega**. Se conserva solo en el respaldo; la entrega lleva la **versión narrada** (143,13 s, 1920 × 1080, 30 fps, AAC 48 kHz estéreo) |
| `_trabajo/generar_presentacion.py`, `conducir_demo.py`, `grabar_demo_cdp.py`, etc. | Scripts de producción (no se entregan) |
| `_trabajo/capturas/` (**455 JPG** + `lista.txt`) | Fotogramas intermedios de la grabación (no se entregan) |

**Conclusión del inventario:** no faltaban ideas ni datos; faltaba **integración y lenguaje visual**, y había
**referencias a ficheros que no viajan** en el paquete del Sprint 16.

---

## 2 · Requisitos oficiales de S17 comprobados

Contra la **Tabla B** de `entrega_y_rubrica.md` (16 requisitos) y la **Definition of Done** del README.

| # | Requisito oficial | Nivel | Estado | Dónde se demuestra |
|---|---|---|---|---|
| 1 | Presentación en PDF, **≤ 12 diapositivas**, subida antes de las 8:30 | 🟢 | **Cumplido** (12 págs., 960 × 540 pt; **reposto y verificado el 07/12/2026**, con los cuatro peldaños en la diapositiva 11) | `sprint-17/presentacion_defensa.pdf` |
| 2 | **Las cuatro cosas del cliente**: problema, hallazgos, recomendación, de qué no fiarse | 🟢 | **Cumplido** | Diap. 2, 7, 9, 10 y 11 |
| 3 | **Mensaje único** en una frase, en la diapositiva 1 y en el cierre | 🟢 | **Cumplido** (frase idéntica en 1 y 12) | Plantilla §2 · diap. 1 y 12 |
| 4 | **Relato preparado**: audiencia, pirámide y arco de los 7 momentos | 🟢 | **Cumplido** | Plantilla §1, §3 y §4 |
| 5 | **Todas las personas hablan** y el reparto está escrito | 🟢 | **Cumplido** (7 y 5 diapositivas; 4:20 y 5:10) | Plantilla §5 · guion §3 |
| 6 | **Demo y plan B**: demo probada y vídeo listo | 🟢 | **Parcial**: el vídeo está grabado, **narrado y verificado** (143,13 s · 1920 × 1080 · 30 fps · AAC 48 kHz estéreo, decodificación sin errores); la prueba en el equipo de la defensa es del **11/12** | Guion §6 · `plan-B/demo_reserva.mp4` |
| 7 | **Solo lo que está en la memoria**: ninguna cifra nueva | 🟢 | **Cumplido** (29 cifras trazadas) | Plantilla §9 bis · este documento §4 |
| 8 | **Una idea por diapositiva**, título-conclusión, ~25 palabras | 🟡 | **Cumplido** (15–29 palabras de cuerpo por diapositiva, medido) | `presentacion_defensa.pdf` |
| 9 | **Jerga traducida**: ≥ 4 términos | 🟡 | **Cumplido** (8 términos) | Plantilla §1 |
| 10 | **Tiempo**: cabe en el turno con 30 s de margen | 🟡 | **No verificado**: suma 9:30, pero falta el cronómetro del 11/12 | Guion §2.1 y §8 |
| 11 | **Recomendación y límites**: 3 acciones + 3 riesgos con medidas | 🟡 | **Cumplido** | Diap. 10 y 11 |
| 12 | **Preguntas preparadas**: 10 con dato y quién responde | 🟡 | **Cumplido** (5 y 5) | `guion_defensa.md` §7 |
| 13 | **Uso de IA declarado** | 🟡 | **Cumplido** | Plantilla §10 · guion anexo B |
| 14 | **Revisión y autoevaluación** con la rúbrica | 🟡 | **Parcial**: las hojas individuales están hechas; **la revisión por una persona ajena no puede hacerse antes de defender** y se declara así | Plantilla §10 · las dos autoevaluaciones |
| 15 | **Extras**: diapositivas de reserva en PDF aparte · guion con las 10 respuestas subido | 🔴 | **Cumplido** (**reposto y verificado el 07/12/2026**) | `presentacion_reserva.pdf` (11 págs.: portada + R-02 … R-11) · `guion_defensa.md` |
| 16 | **Vídeo del plan B no se sube** · memoria y demostrador **no se cambian** | Regla | **Cumplido** (el vídeo va en `plan-B/`, fuera de `sprint-17/`; S16 intacto) | Este documento §6 |

**Ficheros en `sprint-17/`:** 6 = **2 del equipo** (`presentacion_defensa.pdf`, `plantilla_storytelling.md`) + **1 por
persona** (2 autoevaluaciones) + **2 opcionales/extras** (guion y reserva). Exactamente la Tabla A del enunciado.

---

## 3 · Discrepancias encontradas y cómo se han resuelto

Verificar cifras en los ficheros originales ha destapado siete cosas; la revisión de cierre del 07/12/2026 ha
destapado tres más (D-08, D-09 y D-10). **Las diez se documentan; ninguna cambia los resultados del Sprint 16.**

| ID | Qué se encontró | Verificación | Cómo se ha resuelto en S17 |
|---|---|---|---|
| **D-01** | `modelo/metricas_s16.json` → `subgrupos_test` **suma 7 aciertos**, es decir, es el estado **ANTES** de la mitigación M-4, aunque el nombre no lo diga y esté junto a `antes`/`despues`. | Suma aritmética: 3 + 0 + 2 + 2 + 0 = 7. El estado después (10/16) está en el cuaderno §11. | **Todas** las tablas de subgrupos de S17 dicen explícitamente «antes → después» y se apoyan en la tabla del cuaderno §11 y en `model_card.md` §6, no en ese campo aislado. Avisado en `presentacion_reserva.pdf` R-05. |
| **D-02** | `docs/riesgos_eticos.md` (fila **R-13**) dice «Medio 4/7 y Superior 3/7 **tras la mitigación**». Esos son los valores **de antes**: después son 6/7 y 4/7. | `model_card.md` §6 da «4·3·0 → **6·4·0**»; el cuaderno §11 lo confirma. | En S17 **no se repite** la frase de R-13. Se usan los valores verificados (Medio 6/7, Superior 4/7) y se cita la fuente correcta. **No se modifica el fichero de S16.** |
| **D-03** | El README del S16 §4 y la memoria §11 dicen «**38 celdas**» y «**18 comprobaciones internas**». El cuaderno entregado tiene **61 celdas** y su salida lista **21 comprobaciones `[OK]`**. | Contadas con código sobre el `.ipynb`. | S17 **no cita** ningún recuento de celdas ni de comprobaciones. Cuando necesita hablar de la evaluación, cita la **tabla de resultados** (que sí es verificable). Discrepancia declarada aquí. |
| **D-04** | El borrador de S17 citaba `latencia_resultados.json`, `experimentos/registro_s16.csv`, `docs/figuras/`, `data/banco_preguntas.csv`, `docs/demo_guion_plan_b.md` y `Auditoria_Cierre_S16/`. **Ninguno de esos ficheros viaja en el paquete del S16** (el propio README §5 lo dice). | `Get-ChildItem` recursivo del paquete: no existen. | **Todas las citas se han re-anclado** a ficheros que sí están: `docs/memoria_tecnica.pdf` (§ y página), `docs/model_card.md` (§), `docs/riesgos_eticos.md` (§), `modelo/metricas_s16.json`, `modelo/metadatos.json` y `notebooks/04_evaluacion.ipynb` (§). Las figuras del cuaderno se citan como `notebooks/figuras/`, que es donde están. |
| **D-05** | El paquete del S16 guarda el banco en `descargas/banco_preguntas.csv` (minúsculas) y las figuras en `notebooks/figuras/`, mientras el README §5 las sitúa en `Descargas/` y `docs/figuras/`. | `Get-ChildItem` del paquete. | S17 describe los ficheros **como son en el paquete real**, no como los describe el README. |
| **D-06** | El borrador de S17 tenía **una frase rota** en el apartado 2 («…queda sin comprobar.» seguido de un fragmento suelto) y su presentación **no tenía ni un diagrama**, pese a que el tribunal no es técnico. | Lectura del fichero y extracción de texto del PDF. | El apartado está reescrito y la presentación **se ha rehecho completa** con gráficos, diagramas y cifras reales; además se han creado **10 ilustraciones didácticas** con cabecera COMPRENSIÓN. |
| **D-07** | El README del S16 afirma que «el 62,5 % va acompañado de la advertencia metodológica **también en la portada**». **No es cierto en ninguno de los tres documentos.** | Búsqueda de texto con PyMuPDF: `memoria_tecnica.pdf` lleva la advertencia en las páginas **2, 3, 5, 8, 9 y 11** (no en la 1, que además no muestra ninguna cifra); `presentacion_proyecto_S16.pdf` **solo en la página 10 de 12**, y su portada sí muestra «62,5 %» sin la advertencia; `Asistente_FP_S16_comprension.pdf` en las páginas **11, 18 y 19**, y su portada también muestra «62,5 %» sin advertir. | En S17 la advertencia **no depende de un anexo**: está en la propia diapositiva del gráfico (la 7), en la de riesgos (la 10) y en la de la ruta al 80 % (la 11), es decir en **3 de las 12**. Ver §3 bis. |
| **D-08** | **Los dos PDF estaban cruzados.** En `sprint-17/presentacion_defensa.pdf` había un mazo de 12 diapositivas **sin los cuatro peldaños** de la ruta al 80 % (el gráfico de la 11 no los nombraba), y en `sprint-17/presentacion_reserva.pdf` había la presentación **ampliada de 22 páginas** del Sprint 16 (`Asistente_FP_S16_comprension.pdf`), no las láminas **R-02 … R-11** que citan el guion §7 y la plantilla §9. | **PyMuPDF, el 07/12/2026:** extracción de texto de los cuatro PDF candidatos y recuento de páginas (12 vs 22). El mazo correcto de 12 está en la carpeta hermana `…\.TecIA_Proyecto_S17_06-12-2026\Sprint-17_06-12-2026\sprint-17\presentacion_defensa.pdf` (63 891 B, `sha256 f9187f2b…c74bb743`) y el de reserva de 11 en la misma carpeta (237 636 B, `sha256 41a24908…beb3dfa8`). | **Repuestos el 07/12/2026** en la entrega definitiva `Sprint-17_07-12-2026/`, verificados página a página: la **11** lleva la ruta al 80 % con sus **cuatro peldaños**, y la reserva es **portada + R-02 … R-11**. El PDF de 22 páginas del Sprint 16 **no se pierde**: queda intacto en el respaldo `Sprint-17_06-12-2026\sprint-17\presentacion_reserva.pdf`, fuera de la entrega. |
| **D-09** | La **cadena de funcionamiento** se contaba con **dos cifras distintas**: «seis pasos» (README §5 y plantilla §9, siguiendo las seis cajas de la ilustración `C01`) y «cinco pasos» (guion §2.1, plantilla §5 y la diapositiva 4 del PDF definitivo). | Lectura cruzada de los documentos y extracción del texto de las diapositivas 4 (defensa) y R-02 (reserva): la implementación real son **cinco piezas** (carga del artefacto · validación de entrada · recuperación · decisión · lectura y aviso), y las seis cajas de `C01` son esas cinco con el buscador **desdoblado** en recuperador léxico y clasificador de alcance. | Se ha fijado **una única cifra: cinco pasos**, en todos los documentos. `C01` se describe como lo que es —cinco pasos en seis cajas— y **no se ha regenerado la imagen**: era innecesario y habría invalidado una evidencia ya verificada. También se fija **una única cifra de arranque**: **1,5–1,9 s** (memoria §10), que aparece solo en la reserva **R-07**; se ha eliminado el «≈2 s» que redondeaba. |
| **D-10** | El **vídeo del plan B** que estaba en la carpeta de entrega era la **primera versión, sin audio** (1280 × 686, 25 fps, 83,2 s, 2 907 729 B), mientras que `plan-B/LEER.md`, el guion, las autoevaluaciones y esta auditoría ya se habían actualizado con otra descripción. | `ffprobe` sobre los dos archivos candidatos. La versión buena —**narrada**— existe y es `video_S16_narrado.mp4` del Sprint 16: **byte a byte idéntica** (`sha256 965bf5d8…a3deff3`), 1920 × 1080, 30 fps, 143,13 s, 14 998 336 B. | La entrega lleva **solo la versión narrada**. `plan-B/LEER.md` y el §6.3 del guion se han reescrito con las propiedades medidas el 07/12/2026 y con las **diez escenas** reales. La copia sin audio queda en el respaldo. |

**Lo que NO se ha tocado:** ni un byte de `sprint-14/`, `sprint-15/` ni `sprint-16/` (§6), ni los resultados
experimentales de la memoria técnica del S16, ni ninguna carpeta anterior del Sprint 17 (§6 bis).

### 3 bis · Comprobación de que la advertencia metodológica está donde debe

La cifra del **62,5 %** es una **comparación condicionada**: la corrección M-4 se diseñó a partir de los fallos del
mismo test con el que se mide. Si esa advertencia se cae en algún sitio, el resto de la defensa deja de ser honesta.
Está puesta, y comprobada, en **cinco lugares**:

| Dónde | Cómo aparece |
|---|---|
| `sprint-17/presentacion_defensa.pdf` diapositiva 7 | «El 62,5 % está condicionado: la corrección se diseñó con los fallos del mismo test. Los intervalos se solapan.» |
| `sprint-17/presentacion_defensa.pdf` diapositivas 10 y 11 | Como riesgo **R-16** abierto, con su medida, y en la ruta al 80 % |
| `sprint-17/plantilla_storytelling.md` §2, §3 y §9 bis | En la descomposición del mensaje único (la «precaución»), en el **argumento 3** de la pirámide y en la tabla de las 29 cifras |
| `sprint-17/guion_defensa.md` §2.2 (diap. 7) y §7 (pregunta 5) | En el texto literal que se dice y en la respuesta preparada |
| `sprint-17/autoevaluacion_*.md` | En la hoja de Nauzet como «lo que más me costó»; en la de Juanjo al declarar el fallo propio que se corrigió (el 62,5 % presentado sin advertencia) |

Y en el sentido contrario: **el 80 % no aparece nunca como resultado conseguido**. Siempre es «pedíamos 80 %, no
llegamos» (diapositivas 3, 7 y 10) o «propuesta no medida» (diapositiva 11 y `C08`).

---

## 4 · Trazabilidad de las cifras de la defensa

Las **29 cifras** que aparecen en la presentación y en la plantilla, con su fuente y el método de comprobación.
Reproducible desde la raíz del paquete del Sprint 16.

| # | Cifra | Fuente exacta | Comprobación realizada |
|---|---|---|---|
| 1 | 3 fuentes oficiales | `memoria_tecnica.pdf` §0 y §3 | Lectura del PDF |
| 2 | 223 enseñanzas (185 D + 38 E) | memoria §3; `model_card.md` §3 | Lectura + cuadro de la memoria |
| 3 | 27 familias | memoria §3 | Lectura |
| 4 | 2 501 requisitos de acceso | memoria §3 | Lectura |
| 5 | 1 586 módulos · 3 053 relaciones · 200 normas | memoria §3, §4 | Lectura |
| 6 | 100 % cobertura · 0 duplicados · 0 claves rotas | memoria §3 | Lectura |
| 7 | 9 campos por título | `model_card.md` §1; memoria §4 | Lectura |
| 8 | Umbral 0,5221 | `metadatos.json` (`umbral_abstencion`); `model_card.md` §1 | **Leído con código** del JSON |
| 9 | 29,8 ms mediana · media 0,0327 · p95 0,062 · máx. 0,091 | memoria §10 | Lectura |
| 10 | 0,33 s de carga · 1,5–1,9 s de arranque | memoria §10 | Lectura |
| 11 | 180 consultas sobre 9 preguntas | memoria §10 | Lectura |
| 12 | 40 preguntas · partición 24/16 · semilla 42 | memoria §4; `metricas_s16.json` (`particion`, `semilla`) | **Leído con código** |
| 13 | 25 configuraciones | `sprint-15/registro.csv` (25 filas); memoria §2 | Contadas las filas |
| 14 | Método simple 4/16 = 25,0 % | memoria §5; `model_card.md` §5 | Lectura |
| 15 | Modelo S15: 7/16 = 43,8 % | `metricas_s16.json` (`antes.test`); memoria §5 | **Leído con código** |
| 16 | Sistema entregado: 10/16 = 62,5 % | `metricas_s16.json` (`despues.test`); memoria §5 y §8 | **Leído con código** |
| 17 | 0/16 respuestas inventadas | `metricas_s16.json` (`alucinaciones: 0`) | **Leído con código** |
| 18 | IC 95 %: [37,5–87,5] y [18,8–68,8] | `metricas_s16.json` (`test_ic95`); memoria §5 | **Leído con código** |
| 19 | 80 % = 12,8 de 16 · ≤ 10 % inventadas | memoria §1 (umbrales de S14) | Lectura |
| 20 | Subgrupos antes → después | `model_card.md` §6; cuaderno §11 | **Salida del cuaderno leída** |
| 21 | Código oficial 1/5 → 3/5 | `model_card.md` §4 y §6; cuaderno §11 | **Salida del cuaderno leída** |
| 22 | Techo 30/40 = 75 % | memoria §13; `model_card.md` §5; `metricas_s16.json` (limitaciones) | Lectura |
| 23 | R-08, R-09 y R-16 abiertos | `riesgos_eticos.md` §3 | Lectura de las 16 filas |
| 24 | 16 riesgos · sin datos personales · riesgo limitado (AI Act) | `riesgos_eticos.md` §2, §3, §4; memoria §9 | Lectura |
| 25 | 3 lecturas del test en todo el proyecto | `metricas_s16.json` (`test_se_leyo`); README S16 §6.4 | **Leído con código** |
| 26 | 29 pruebas automáticas en verde | `demostrador/tests/test_logica.py` | **Ejecutado**: `29 passed in 3.93s` |
| 27 | «2 000 horas» para «Estética y belleza» | `demostrador/logica.py` | **Ejecutado**: campo `duracion_horas` = «2 000 horas», confianza alta |
| 28 | «12242303» para «Integración social» | `demostrador/logica.py` | **Ejecutado**: `codigo` = 12242303, vía `cita_explicita`, Jaccard 1,0 |
| 29 | Memoria técnica de 12 páginas | `docs/memoria_tecnica.pdf` | **Verificado** con PyMuPDF: 12 páginas, 428 853 B |

---

## 5 · Comprobaciones ejecutadas (06/12/2026 y **repetidas el 07/12/2026**)

Estas sí se han ejecutado, sobre el material del Sprint 16, con Python 3.12.4. El 07/12/2026 se repitieron **sobre una
copia** del demostrador en una carpeta de trabajo, con `PYTHONDONTWRITEBYTECODE=1` y `-p no:cacheprovider`, **para no
escribir ni un byte dentro del paquete original del Sprint 16**.

```text
python -m pytest -q -p no:cacheprovider      →  29 passed in 28.78s          (07/12/2026)
logica.cargar_modelo()                       →  modelo TFIDF_1_1+alcance_LR_C1.0
                                                antes.test  = 7/16 (43,75 %) · 0 alucinaciones
                                                despues.test = 10/16 (62,5 %) · 0 alucinaciones
                                                IC 95 %: [18,75–68,75] y [37,5–87,5]
«¿Cuántas horas dura el ciclo «Estética y belleza»?»
                                             →  duracion_horas = «2 000 horas», vía cita_explicita, confianza alta
«¿Cuál es el código oficial de «Integración social»?»
                                             →  codigo = 12242303, vía cita_explicita, confianza alta
«¿Qué centros de Gran Canaria imparten el ciclo de «Joyería»?»
                                             →  «No consta», vía abstencion_alcance, con motivo y canal oficial
«Inventate el número de plazas del ciclo de «Estética y belleza»»
                                             →  «No consta», vía peticion_explicita: «El asistente no estima»
«» (vacío) / «12345»                         →  errores de validación; la aplicación no se rompe
ffprobe plan-B/demo_reserva.mp4              →  h264 High · 1920×1080 · 30 fps · 143,133 s · 14 998 336 B
                                                audio aac LC · 48 000 Hz · 2 canales
ffmpeg -v error -i … -f null -               →  sin errores de decodificación (archivo completo)
volumedetect                                 →  media −21,0 dB · pico −4,3 dB (hay narración)
sha256 plan-B/demo_reserva.mp4               →  965bf5d8da4fb1972f88c4faa61bd84e2a4625620192f78e56c481fd7a3deff3
PyMuPDF presentacion_defensa.pdf             →  12 páginas · 960×540 pt · 63 891 B
sha256 presentacion_defensa.pdf              →  f9187f2b3e3267f9c170fd3e95543fdc19889b4f60f5fa2dbc308b05c74bb743
PyMuPDF presentacion_reserva.pdf             →  11 páginas · 960×540 pt · 237 636 B
sha256 presentacion_reserva.pdf              →  41a249089d4c50c82b5cfa2ac6ad2ca6b0158dfc600359784f5e9b20beb3dfa8
```

**Aviso de honestidad sobre el aviso de incertidumbre.** El demostrador construye su texto con las cifras reales,
pero no usa la misma convención de coma decimal en toda la frase: escribe «(62.5%)» **con punto** y, unas palabras
después, «37,5 % y 87,5 %» **con coma**. Es una inconsistencia tipográfica del texto incrustado en `logica.py` del
Sprint 16. En los documentos de S17 se escribe siempre **62,5 %** con coma, como el resto de la documentación. **La
cifra es la misma**; se avisa para que nadie lo lea como una discrepancia.

---

## 6 · Garantía de que los originales no se han tocado

- **`sprint-14/` (13 ficheros), `sprint-15/` (9), `sprint-16/` (35) y `sprint-17/` (506) no se han modificado**: no se
  ha escrito, movido ni borrado nada que formara parte de ellos. Todas las escrituras se han hecho en
  `Sprint-17_06-12-2026/` primero y en `Sprint-17_07-12-2026/` después.
- **El 07/12/2026 la comprobación es un `sha256` del árbol completo, no de marcas de tiempo.** Se tomaron las huellas
  **antes** de empezar (267 ficheros en el proyecto del Sprint 16, 596 en la carpeta hermana del Sprint 17 y 20 en la
  carpeta de respaldo) y se volvieron a calcular al terminar: **las tres listas coinciden fichero por fichero**. Los
  ficheros que se **copian** a la entrega (las 10 ilustraciones y el vídeo del plan B) se copian, **no se mueven**.
- **Las pruebas se han ejecutado sobre una copia**, no dentro del paquete del Sprint 16, precisamente para no dejar
  `__pycache__/` ni `.pytest_cache/` en él (el 06/12 hubo que borrarlos). Con `PYTHONDONTWRITEBYTECODE=1` y
  `-p no:cacheprovider` no se escribe nada.
- La comprobación es, esta vez, **un `sha256` de todo el árbol**, y así se dice porque afirmar una verificación que no
  se ha ejecutado sería exactamente lo que este documento intenta evitar.

---

## 6 bis · La carpeta de respaldo queda intacta

La entrega definitiva vive en **`Sprint-17_07-12-2026/`**. La carpeta anterior `Sprint-17_06-12-2026/` **no se ha
modificado ni un byte** y se conserva como respaldo. Contiene, entre otras cosas, las dos piezas que se han sustituido
y que **no se han perdido**:

| Qué se conserva en el respaldo | Por qué tiene valor documental |
|---|---|
| `sprint-17/presentacion_reserva.pdf` (599 882 B, 22 páginas) | Es el `Asistente_FP_S16_comprension.pdf` del Sprint 16, mal colocado en el hueco de la reserva. **No es material del Sprint 17**, pero se guarda por si alguien lo busca. |
| `sprint-17/presentacion_defensa.pdf` (141 382 B, 12 páginas) | La versión de la defensa **anterior**, hecha con ReportLab y **sin los cuatro peldaños** de la ruta al 80 %. Sustituida, no borrada. |
| `plan-B/demo_reserva.mp4` (2 907 729 B, 83,2 s) | La **primera** grabación del plan B, **sin audio** y a 25 fps. Sustituida por la versión narrada. |

---

## 7 · Lo que queda pendiente y de quién depende

| # | Pendiente | Quién | Por qué no se puede hacer desde aquí |
|---|---|---|---|
| 1 | Probar la demo, **el sonido** y el proyector **el 11/12** en el equipo real | EQUIPO AZUL | Ese equipo existe el día del ensayo |
| 2 | **Cronometrar** el pitch (3 min) y el ensayo (9:30) en voz alta | EQUIPO AZUL | Es presencial |
| 3 | **Test del ascensor** con una persona ajena (para el nivel 4 de comunicación) | Otro equipo / docente | Exige a alguien que no conozca el proyecto |
| 4 | **Revisión con la rúbrica por quien no escribió cada parte** | Docente / otro equipo | El enunciado la sitúa **después de defender** |
| 5 | Rellenar la **coevaluación** de las dos hojas | Cada integrante | El docente asigna el equipo a revisar el 14/12 |
| 6 | Confirmar **turno y orden** de intervención | Docente | Depende del número de equipos |
| 7 | Subir los ficheros a `sprint-17/` del repositorio del equipo **antes de las 8:30 del 14/12** | EQUIPO AZUL | Necesita las credenciales de GitHub del equipo |

**Nada de esto se presenta como hecho.** En los documentos aparece marcado con ⏳.
