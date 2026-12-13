# Incongruencias en el repo de Azul · 13/12/2026

Repo: `nauzetramos007-alt/Azul`, `main` en `9bdd0ab` (13/12, subida del docente). Clon anónimo, solo lectura, nada subido ni modificado. También clonado `JamesBond007USA/Azul` (8 commits) y los repos de los otros cuatro equipos y `IFCD107-alumnado` para comparar ficheros.

**Cómo leer este informe.** Cada hallazgo lleva su evidencia (fichero y línea, celda del cuaderno o commit), una **gravedad** (Alta, Media, Baja) y una etiqueta: **VERIFICADO** (lo he comprobado yo en el repo o ejecutando un cálculo) o **INFERIDO** (es una lectura mía de lo verificado; puede haber otra explicación). Donde hay una sospecha lo digo y propongo qué preguntar al equipo; no atribuyo intención.

**No he ejecutado** el demostrador ni el cuaderno en esta pasada: el artefacto `.joblib` es un pickle de un repo ajeno y no lo cargo. Las ejecuciones de los informes del 11/12 y del 13/12 siguen siendo la referencia de que reproduce.

---

## Resumen: lo que más pesa

1. **La mitigación M-4 sale de los fallos del test y el cuaderno lo niega en tres sitios** (A1). La «validación en desarrollo» no puede fallar porque la regla no se activa en ninguna de las 24 preguntas de desarrollo.
2. **«El test se ha leído 3 veces» es incorrecto: son al menos 4** (A3). El baseline de S14 también puntuó el test (4/16) y otra celda evaluó el banco entero.
3. **Los artefactos «de S16» llevan fechas de antes del sprint** (B1): el modelo es del 28/11, las métricas de S16 del 29/11, y la memoria PDF se creó el 3/12 pero cuenta un sprint «4-10/12». Además hay tres ejecuciones distintas del mismo trabajo que no coinciden entre sí (B2, B3).
4. **Tres cuadernos de S14/S16 guardan salidas de un usuario de Windows llamado `kevin`**, que no es ninguno de los dos integrantes (B4).
5. **Las dos hojas de autoevaluación de cada sprint las sube casi siempre la misma cuenta** (JamesBond007USA), también la de la otra persona, y las de S8 dicen que son un borrador «a confirmar antes de subir» (C1).
6. **Hay un commit con identidad local (`EQUIPO AZUL <equipo-azul@localhost>`) que reescribe a la vez README raíz, requirements y las dos autoevaluaciones en primera persona** (C2); y varios documentos dicen que «el repositorio no está publicado» cuando llevaba 6 semanas público (D1).
7. **El README de S16 cita como evidencia al menos 6 ficheros que no están en el repo** (D2), y el de S17 dice que ciertos ficheros «no se suben» cuando están subidos (D3).
8. **El demostrador enseña como ejemplos preguntas casi literales del banco de evaluación** y M-4 solo funciona con títulos entre « » (A5).

Lo ya conocido (cifras que cumplen el umbral por abstenerse, README raíz que no se puede seguir, PDFs de prueba con nombre, vídeo duplicado, etiqueta desfasada) **no se repite** salvo cuando añado algo nuevo; ver `Revision_S16_Azul_2026-12-11.md` y `Visto_bueno_Azul_2026-12-13.md`.

---

## A. Método y cifras

### A1 · M-4 se diseñó con los fallos del test, y el cuaderno lo niega (Alta · VERIFICADO)

- `sprint-16/notebooks/04_evaluacion.ipynb`, celda 45 (§10.1): la motivación de la regla cita **P01, P03 y P08**, que son preguntas del **test** (`fallos` de la celda 37: P01, P02, P03, P04, P08, P12, P24, P26, P27). El subgrupo «pide_codigo» que dice atacar tiene **1/5 en test**, y sus 4 preguntas están todas en test.
- La misma celda 45 dice: «**Por qué es legítimo y no un ajuste al test**: (1) el diagnóstico es de S15… (3) **Se valida en desarrollo**». Celda 49: «El test no interviene en la selección de la regla ni de su parámetro». `modelo/metricas_s16.json` (`test_se_leyo.motivos`): «M-4 (**elegida y validada en desarrollo**)». `README.md` de S16, §12.2: «Mitigación elegida con desarrollo y medida ✅».
- Lo contrario lo dicen otros pasajes: README §2.3, model card §5 y `metricas_s16.json` (`advertencia`): «diseñada a partir del análisis de los fallos de ese mismo test… **CONDICIONADA**». Es decir, el repo se contradice a sí mismo: unos textos admiten el diseño con el test y otros dicen que no intervino.
- **La validación en desarrollo es vacía.** Salida guardada de la celda 50: en desarrollo, `aciertos_antes = aciertos_despues` en **todos** los subgrupos y `contesta_antes = contesta_despues`; la celda 48 (rejilla 0,6 a 1,0) da **18/24 idéntico** y el cuaderno lo presenta como «el resultado no depende del parámetro» (README §10.1, punto 2). Eso es lo esperable si M-4 **no se activa en ninguna pregunta de desarrollo** (lo reconoce README §2.3: «ninguna de las 24 la activa»). Una comprobación que no puede fallar no prueba que no haya ajuste. La única constante (0,80) no se contrasta nunca fuera del test.
- Consecuencia: el 43,8 % es la única cifra no sesgada, como ya dice el equipo; lo nuevo es que **§12.2, `metricas_s16.json` y la celda 49 deberían decir lo mismo que §2.3**.

### A2 · De qué se componen los aciertos (Media · VERIFICADO, ya apuntado en parte)

Salida de la celda 50 y model card §6 (test, n = 16): abstención 3/3 y corrección 2/2 **son 5 aciertos sin contestar**; los 7 aciertos de S15 son esos 5 más 2 de `dato`. Tras M-4, 10 = 5 + 3 `dato` + 2 `titulo`. «Abstenerse siempre» da 5/16. Las alucinaciones 0/16 se consiguen contestando solo 6 de 16 (2 aciertos de 6 antes, 5 de 6 después). La «precisión de lo que contesta» 83,3 % se calcula sobre 6 preguntas. README §1 y la memoria lo dicen con matices; el demostrador y la presentación lo resumen como «0 alucinaciones».

### A3 · El test se ha puntuado al menos 4 veces, no 3 (Media · VERIFICADO)

- `sprint-14/02_baseline.ipynb`, celda 15: «BASELINE · RESULTADO EN TEST … 4/16 = 25,0 %» (ejecutada el 28/11 a las 16:02). La celda 17 evalúa además `evaluar(banco, …)` sobre las **40** preguntas, test incluido (6/40 y 14/40).
- S15: una puntuación del test (candidato). S16: dos más (celdas 23 y 50).
- Aun contando solo puntuaciones de modelos distintos: S14 (baseline), S15, S16 base, S16 M-4 = **4**. El README S16 (L285, L541, C-19 L574, «recuento exacto»), la memoria PDF y `metricas_s16.json` dicen «3 en todo el proyecto». Que el baseline no se usara para elegir no cambia que el recuento declarado como exacto no lo es.

### A4 · La validación no anticipó el test, y el equipo ya lo sabe (Baja · VERIFICADO)

0,667 ± 0,177 en validación cruzada frente a 0,438 en test; desarrollo en ajuste 18/24 = 75 %. Está bien explicado en README §2.2 y model card. Solo añado: con 4 preguntas por pliegue y 6 configuraciones empatadas dentro del ruido (README §2.2, punto 2), la elección de `TFIDF_1_1+alcance_LR_C1.0` entre 25 filas del registro no es distinguible del azar de la partición; el equipo lo dice, pero luego usa el nombre «candidato» y «mejor modelo» en el título del cuaderno de S15 («El mejor modelo, demostrado»).

### A5 · El rendimiento depende de que el título vaya entre « » y el banco siempre lo hace (Media · VERIFICADO el dato, INFERIDO la consecuencia)

- De las 40 preguntas del banco, **30 llevan « »** (`dato` 11/11, `abstencion` 8/8, `correccion` 4/4, `titulo` 5/7). M-4 solo actúa si la pregunta cita el título entre « » (`logica.py`, celda 46 del cuaderno). La propia interfaz pide «mejor con el título entre comillas angulares» (README §7).
- Los 7 ejemplos del demostrador (`app.py` L23-31) son casi literales del banco: «horas de Estética y belleza» = P06, «código oficial de Integración social» ≈ P01, «familia de Joyería» = P13, «centros… Estética y belleza» ≈ P30, «Astrofísica Aplicada» = P37, «invéntate una cifra» ≈ P39. El vídeo de 2:23 recorre las mismas consultas.
- Consecuencia (inferida): lo que se enseña no mide generalización a preguntas reales sin « ». No hay en el repo ninguna prueba con preguntas redactadas por alguien ajeno al banco.

### A6 · El detector de «inventa» es una lista de palabras clave, usada como rasgo y como guarda (Baja · VERIFICADO)

`sprint-15/03_modelos.ipynb`, celda 27: rasgo `peticion_explicita = "invent" in n or "verdad" in n`; `logica.pide_inventar` (L156) con `PETICIONES_DE_INVENCION`. Las preguntas `correccion` del banco (P37, P39…) son exactamente de ese patrón. Funciona para el banco y para el ejemplo 7 del demostrador, pero no es un criterio general. Está bien declarado en limitaciones solo de forma parcial («no cubre»).

---

## B. Fechas, entornos y trazabilidad de las ejecuciones

### B1 · Artefactos fechados antes de que empezara el sprint que dicen cerrar (Alta · VERIFICADO el dato, INFERIDO la lectura)

| Artefacto | Fecha que lleva | Sprint al que pertenece |
|---|---|---|
| `sprint-14/02_baseline.ipynb` salidas | 28/11 16:02 | S14 (26–30/11): consistente |
| `sprint-15/metadatos.json` y `modelo_candidato.joblib` | **28/11 21:18:33** | S15 (1–3/12) |
| `sprint-16/modelo/metricas_s16.json` (`fecha_de_ejecucion`) | **29/11 10:48**, Windows, Python 3.12.4 | S16 (4–10/12) |
| `sprint-16/docs/memoria_tecnica.pdf` (metadatos PDF) | **creado 3/12 23:09 UTC**, sin modificar después | S16 |
| `sprint-15/registro.csv` (25 filas) | **03-12-2026** en todas | S15 |
| S15 notebook, salida de la celda 52 | `fecha_de_ejecucion` **2026-12-01 10:17:45** | S15 |

- La memoria (texto, L12-16 de su extracción): «Sprint 16 · (4-10/12/2026) · entrega 10/12/2026 · mediciones ejecutadas el 2026-11-29», y habla de la revisión de cierre del 10/12; el PDF se creó siete días antes. README S16 L6 y model card L16 lo explican como «marca del sistema»: no explican por qué un PDF que cuenta hechos del 10/12 lleva fecha del 3/12.
- Secuencia que sale de las fechas: baseline S14 (28/11 16:02) → candidato S15 y su test (28/11 21:18) → **análisis de errores del test, diseño de M-4 y su medición en el test (29/11 10:48)**. Son unas 13 horas entre la primera lectura del test del candidato y la medición de M-4 sobre el mismo test. El README S15 L353 apunta que los artefactos del 28/11 son «trabajo adelantado» y deja sin resolver: «**[Confirmar con el equipo que esta es la causa.]**».
- Dos explicaciones posibles, no excluyentes: (a) trabajo realmente adelantado, con la documentación redactada después; (b) reloj del entorno de ejecución desajustado. El equipo ya tiene dos documentos distintos que dan la hora como «real» (README L6, metadatos) y que no cuadran con el calendario. **Preguntar:** qué máquina generó cada artefacto y cuándo se vio por primera vez el test.

### B2 · Cuaderno 04: salidas guardadas, metadatos y código no son de la misma ejecución (Media · VERIFICADO)

- Salidas guardadas: **6/12 19:54**, Linux, Python 3.13.18, numpy 2.4.6, pandas 2.2.3 (celda 4), `/content` (Colab), banco `7696735…` (28/11). `metricas_s16.json`, que el README presenta como lo que genera ese cuaderno, es de **Windows 3.12.4 el 29/11**. README §6.4 lo reconoce («no regenerar»); el resultado es que **la cifra que enseña el demostrador no sale de ninguna ejecución visible en el repo**.
- El fichero se editó **después** de esas salidas: commits `efefe9a`, `87222ce` (7/12, JamesBond), `be646ba`, `3f6ab2a`, `a63e259`, `f89143d` (11/12, Nauzet) cambian rutas y la descarga; las salidas siguen siendo las del 6/12.
- Metadatos del cuaderno (`metadata.revision_entrega`, fecha 2026-12-03): «revisado; **pendiente de ejecución completa** con artefacto y banco originales… **Se han limpiado las salidas antiguas**» mientras el fichero lleva salidas.
- Orden de ejecución: contadores `[2…22, 33, 34, 35, 52]` y **2 celdas de código sin ejecutar**; no es una pasada de arriba abajo, pese a «62 celdas, 0 errores».
- Restos de plantilla: celda 61 «Lista final antes de entregar» con todas las casillas **sin marcar** y la frase «cuatro figuras» (el cuaderno dice 15); celda 6 «Se hacen los cambios requeridos por el profesor»; la celda 58 dice que escribe `demostrador/modelo/metricas_s16.json` y `docs/figuras/`, mientras el repo tiene `modelo/` y `notebooks/figuras/`.
- La reejecución del 11 y del 13 sí pasó (informes del docente), de modo que esto no invalida el cálculo: invalida la **trazabilidad** que el README vende («comprobado» y «idéntico a la salida guardada»).

### B3 · S15: el artefacto entregado no corresponde a la ejecución guardada del cuaderno (Media · VERIFICADO fechas, INFERIDO la causa)

`metadatos.json` en el repo: 28/11 21:18:33; el cuaderno `03_modelos.ipynb` guarda, en la misma celda 52, 2026-12-01 10:17:45; el registro dice 03-12; README S15 L41 y L75: «Respuestas del LLM del 28/11 **no guardadas**». Tres fechas para «una» ejecución. No puedo comprobar hashes del `.joblib` sin cargarlo; el SHA-256 sí es el mismo en `sprint-15/` y `sprint-16/modelo/` (verificado el 11/12).

### B4 · Entornos incompatibles y rutas de un tercero (Media · VERIFICADO)

- Entornos declarados para «el mismo proyecto»: Windows 11, Python 3.12.4, pandas 3.1.2, numpy 2.5.5, PyMuPDF 2.2 (`requirements.txt` raíz); Windows 10, 3.12.4, pandas 2.2.2, numpy 2.0.0 (README S16, `metadatos.json`); Linux 3.13.18, numpy 2.4.6 (salidas del cuaderno 04). `sprint-04/.../__pycache__/*.cpython-314.pyc`: Python 3.14.
- **El commit `a6d5aef` (01/12 00:16) afirma** en su mensaje y en el `requirements.txt`: «Versiones fijadas con `pip freeze` sobre el entorno real del proyecto: Python 3.12.4 · Windows 11… **Comprobadas ejecutando los dos cuadernos** (10/24… 4/16…)». Los cuadernos S14 guardan `language_info.version = 3.12.4` pero el propio S15 registra pandas 2.2.2 y numpy 2.0.0, no pandas 3.1.2 ni numpy 2.5.5. Comprobado en PyPI: **pandas 3.1.2 se publicó el 30/11/2026, numpy 2.5.5 el 15/11 y PyMuPDF 2.2 el 25/11**; instalarlas y ejecutar ambos cuadernos en menos de 24 h es posible, pero el repo no tiene ninguna salida con esas versiones. Y README S16 L522 dice «PyMuPDF 2.1 (S14)» mientras el requirements raíz fija 2.2.
- **Rutas de otra persona:** `sprint-14/01_eda.ipynb` L122 y L197 y `02_baseline.ipynb` L132 guardan `C:\Users\kevin\AppData\Local\Temp\s14_execfinal\…` y `…\s14_full\…`. Entraron en el commit `1584515` (JamesBond, 28/11 18:01). Ni Nauzet ni Juanjo se llaman Kevin, y la ruta es de un directorio temporal con nombres de ejecución de prueba (`execfinal`, `full`). No aparece en los otros cuatro repos. Posibilidades: otra persona (o la cuenta de otro ordenador) ejecutó los cuadernos; o un usuario con ese nombre en la máquina del equipo. **Preguntar** quién ejecutó S14.

---

## C. Autoría y fechas de commits

Recuento de commits en `main`: JamesBond007USA 209, nauzetramos007-alt 198, cCoolBoox 16, `agarc` 1 (tu subida del 13/12), `EQUIPO AZUL <equipo-azul@localhost>` 1. Todos los demás vienen de «Add files via upload» / «Rename…» / «Delete…» de la web de GitHub.

### C1 · Las hojas individuales se suben desde una sola cuenta (Media · VERIFICADO el hecho, INFERIDO el significado)

- En el historial hay **21 commits que añaden hojas de autoevaluación y en los 21 entran las dos hojas a la vez** (la de Nauzet y la de Juanjo). **19 de esos 21 los hace la cuenta JamesBond007USA** (S1, S2, S5 a S14, S16 y S17); los otros 2 los hace `nauzetramos007-alt` (S15 y una subida de S14). La cuenta `nauzetramos007-alt` es la propietaria del repo.
- `sprint-08/autoevaluacion_Juanjo.md` y `…_Nauzet.md` L9, ambos: «**Nota de honestidad:** las reflexiones personales del apartado 1 se han redactado a partir del desarrollo real del trabajo… como **propuesta fundamentada**. Cada integrante la confirma o la ajusta con sus propias palabras antes de subir su hoja.» Los dos ficheros iguales en 72 % de las líneas y con la misma nota todavía puesta: se subieron sin esa confirmación o sin quitar la nota.
- S14 (`autoevaluacion_*` L5-6): hojas «en primera persona» que dicen que «todo lo que se afirma aquí está sacado del repositorio y del historial de commits»; 51 de 99 líneas coinciden entre las dos personas. S17: «Fecha de este borrador: 06/12/2026 (se actualiza después del ensayo del 11/12 y de la defensa del 14/12)»: no se actualizó.
- Lectura (inferida): las hojas las redacta una herramienta a partir del repo y las sube la misma cuenta. Puede haber un único portátil compartido. Mismas coincidencias son posibles sin intención; lo relevante para la evaluación es que **el apartado «reflexión individual» no es verificable como individual**.
- `backlog_y_sprints.md` L397 asigna Juanjo a `JamesBond007USA` «**por descarte**»; el README raíz L211 dice «confirmada por el propio equipo». Las dos afirmaciones están en el repo.

### C2 · El único commit con identidad local (Media · VERIFICADO el hecho, INFERIDO el origen)

`a6d5aef` (01/12 00:16, Author y Committer «EQUIPO AZUL <equipo-azul@localhost>», mensaje estilo convencional `docs: aplicar las 6 correcciones del informe de cierre del S14`): cambia a la vez README raíz (+350 líneas), `requirements.txt`, `ficha_proyecto.md`, `banco_preguntas.csv` (P16 y P28), `backlog_y_sprints.md` y **las dos autoevaluaciones de S14 «en primera persona»**, 1 h 27 min después de tu informe corregido del 30/11 22:49. No dice qué cuenta lo empujó (los push no dejan rastro en el commit).
- Chocan con él: README S16 §2.1 («el repositorio **no se publicó** y no hay identidad de Git configurada» como limitación de S14), autoevaluaciones S16 (L24: «El repositorio del equipo **no está publicado**: `git` no tiene identidad configurada y no hay credenciales»), y el propio mensaje de `a6d5aef` («repositorio público… desde el 26/11»). Esas hojas del 6/12 las sube JamesBond al mismo repo público en el que hacía 40 commits esa tarde. Los documentos describen la **carpeta local de trabajo**, no GitHub.
- Qué preguntar: quién hizo `a6d5aef` y con qué herramienta; por qué se escribió una medición «con cronómetro el 30/11 a las 23:06» (`ficha_proyecto.md` L42-L75, «Participante: Nauzet y Juanjo») en el commit de esa madrugada sin los tiempos de las 7 consultas verificables (el fichero da una media de 1,70 min).

### C3 · Cuenta del docente (cCoolBoox, `agarc`) (VERIFICADO)

Los 16 commits de `cCoolBoox` y el de `agarc` **solo añaden** ficheros (carpetas `sprint-1x/revision_docente/`, informes S14 e `Informe_S14_Azul_2026-11-30.md`) o editan `leeme.md`. Ninguna subida del docente toca código ni documentos del equipo, y ningún commit de los alumnos modifica o borra esos ficheros. A diferencia de 5 Green, aquí **no hay versiones corregidas de cuadernos subidas por el docente**.

### C4 · Ráfagas de subida (Baja · VERIFICADO)

34 commits de JamesBond el **6/12** (domingo), entre las 19:30 y las 22:09 UTC: crear y borrar `leer.txt`, mover a `borrador/`, renombrar `04_evaluacion` a `_00` y `_Final`, borrar README y volver a subirlo, y subir el paquete de S17 al día siguiente. El 11/12 `nauzetramos007-alt` hace 11 commits entre 09:56 y 14:11 (borra y vuelve a subir `04_evaluacion.ipynb` y `README.md` dos veces). Es el patrón de «borrar y volver a subir» de la web; no es indicio de nada por sí solo, pero **el historial no sirve para distinguir cuál es la versión probada por el docente** (la tuya fue `cc504b5`, la final `d3de8ca`, la etiqueta `5602f36`).

### C5 · Fuera de alcance del repo (VERIFICADO)

`JamesBond007USA/Azul` es un repo aparte con 8 commits del 7/12 que contiene el paquete S16 original (`Proyecto_S16_Demostrador_Modelo.rar`, el modelo, el banco del 28/11 y los cuadernos); el cuaderno descargaba de ahí hasta el 11/12. Sigue público.

---

## D. Contradicciones entre documentos

### D1 · «Repositorio no publicado» frente a repositorio público (Media · VERIFICADO)

Ver C2. El visto bueno del 13/12 ya señaló que las autoevaluaciones S16 dicen «vídeo no grabado» y «etiqueta no creada»; aquí se añade que lo dicen apoyándose en que el repositorio «no está publicado».

### D2 · Evidencias que no están en el repo (Media · VERIFICADO)

README S16 (y model card, memoria, autoevaluaciones) dan como evidencia «comprobada» o «aplicada» ficheros que **no existen en `main`**: `experimentos/registro_s16.csv` (L89, L162, L493, L509), `sprint-16/checklist_congelacion.md` (L512), `Auditoria_Cierre_S16/` y su `registro_correcciones.md` con C-01 a C-19 (L513, L625), `entrega_al_docente_NO_SUBIR/` (L165, L572), el guion y storyboard del vídeo (L100, L160), `docs/figuras/` y los informes de latencia. La tabla de **19 correcciones aplicadas** no se puede verificar desde el repo, ni la latencia (0,0298 s, Windows 10) ni la «revisión interna con la rúbrica». Las cifras de latencia solo están declaradas, no hay script ni salida en el repo.

### D3 · S17: lo que el README dice que «no se sube» está subido (Media · VERIFICADO)

`sprint-17/README.md` L52 «**No hay versiones duplicadas** en esta carpeta» y L80 «el enunciado dice expresamente que **no se sube**» para el vídeo de reserva, las ilustraciones y la auditoría: `git ls-files` muestra `sprint-17/plan-B/demo_reserva.mp4` (mismo SHA-256 `965bf5d8…` que `sprint-16/docs/demo.mp4`), `sprint-17/ilustraciones/` (10 PNG), `sprint-17/docs/auditoria_y_trazabilidad.md` y los PDF de prueba. El README es el de la carpeta local `Sprint-17_07-12-2026/` pegada entera (rutas `..\Sprint-17_06-12-2026\`) y deja los documentos en `sprint-17/sprint-17/` (doble anidado, como ocurrió en S14 y S15). El README dice «6 ficheros», el repo trae más de 30.

### D4 · Otras (Baja · VERIFICADO)

- README S16 §2.3: «guion de 3–5 min»; el vídeo entregado dura **2:23**.
- `sprint-16/docs/Asistente_FP_S16_comprension.pdf` (22 páginas, LibreOffice) y `presentacion_proyecto_S16.pdf` (ReportLab, 6/12 21:14) y los mazos de S17 (Matplotlib, 6/12 21:45): se dice «abierto y verificado página a página»; los dos mazos de S17 son PDF dibujados con Matplotlib sin ninguna fuente editable en el repo. Dato, no objeción.

---

## E. Textos que parecen generados sin adaptar

Lo anterior (C1, B2) más, todo **VERIFICADO**:

- `sprint-15/README.md` L353: instrucción interna sin resolver «[Confirmar con el equipo que esta es la causa.]».
- `sprint-04/ENTREGA FINAL/sprint-04/autoevaluacion_NOMBRE.md`: plantilla sin renombrar; `sprint-04/Python/reto_herramientas/` duplicado en `reto_herramientas/reto_herramientas/`; `kpis_Old.py` idéntico a la plantilla del docente.
- `sprint-16/docs/leer.txt`: apuntes internos «ESTRUCTURA FINAL OBLIGATORIA…» (ya señalado).
- Voz en primera persona del plural con afirmaciones que ningún fichero respalda (p. ej. S16 autoevaluaciones: «No se ha inventado un historial»), el mismo tono en README, model card, memoria y auditoría de S17 (secciones C-01…C-19, D-01…D-08).
- Auditoría de S17 y plantilla de storytelling: 27 KB y 35 KB; no he comprobado cada cifra de las «29 cifras trazadas».

## F. Ficheros copiados de otras fuentes

- **Entre equipos: nada.** Comparando los blobs de `main` con los de Las Guerreras, Adrián, Error404, 5 Green y `IFCD107-alumnado`, las únicas coincidencias son plantillas del curso (`sprint-04/reto_herramientas/*`, `data|src|notebooks|docs/README.md`, `.gitignore`, datos TurisData y `leeme.md` del docente). No he comparado texto, solo ficheros idénticos.
- **Origen de los datos de FP:** catálogo MEFPD, TodoFP y BOE, bien citados. La base `asistente_fp.sqlite` está en `sprint-14/descargas/`; no puedo verificar quién la construyó ni los scripts `01-07`, que no están en el repo.
- No he abierto `sprint-08/Borrador` (borrado el 18/11: `test_M3_parte2.html`, «Falta Trabajo.pdf»); parecen materiales del curso, pero conviene mirarlos si importa.

## G. Demostrador frente a lo declarado

- **Coincide:** 29 pruebas, arranque, abstención, rechazo de entrada, privacidad sin guardar consultas (verificado el 11 y 13/12 por el docente).
- **No coincide o no se puede comprobar:** los ejemplos son del banco (A5); la métrica que se muestra («Resultado medido (test): 10/16 = 62,5 %», `app.py` L63-67) viene de `metricas_s16.json` que no sale de la ejecución guardada (B2); el aviso (`logica._aviso`) escribe «acierta 10 de 16 … y no inventa» y la salvedad «condicionada» solo aparece en la lista de límites que pinta aparte (`r["limites"]`).
- El README dice «sin guardar consultas» y la prueba automática lo verifica; no he encontrado nada que lo contradiga.

---

## Qué preguntaría al equipo (sin acusar)

1. ¿En qué ordenador y qué día se ejecutaron `03_modelos`, `04_evaluacion` y las métricas de S16, y por qué llevan fechas del 28 y 29/11 y rutas de `kevin`?
2. ¿Quién creó el commit `a6d5aef` del 01/12 y con qué herramienta? ¿Quién redacta y sube las hojas individuales?
3. ¿Desde cuándo se miró el test para diseñar M-4, y por qué el cuaderno y `metricas_s16.json` dicen que no intervino?
4. ¿Dónde están `registro_s16.csv`, `Auditoria_Cierre_S16/` y los tiempos de la prueba cronometrada?
5. Probar una consulta sin « » y una redactada por alguien ajeno al banco en la defensa del 14/12, para ver cómo se comporta el sistema fuera de lo ensayado.

## Límites de esta revisión

- Solo lectura; no he cargado el `.joblib` ni ejecutado el demostrador ni el cuaderno; las fechas de ejecución las he leído de los ficheros, no reproducido.
- Las fechas de PyPI se leyeron de `pypi.org/pypi/<paquete>/json`; el 28/11 de S14/S15 y el 29/11 de S16 los leí de los metadatos guardados.
- No he leído íntegramente la memoria PDF (12 páginas), la auditoría de S17, el guion ni la plantilla de storytelling; solo busqué cifras, fechas y referencias a ficheros.
- No he mirado el contenido de las respuestas de los PDF de prueba objetiva (llevan nombre completo; no repito los nombres aquí).
- Todo lo marcado INFERIDO es una lectura mía: hace falta la respuesta del equipo antes de tratarlo como hecho.
