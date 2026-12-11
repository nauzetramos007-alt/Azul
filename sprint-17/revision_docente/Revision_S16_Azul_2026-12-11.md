# Revisión S16 · Azul (Asistente de FP) · demostrador · 11/12/2026

Repo: `nauzetramos007-alt/Azul`, último commit `cc504b5` (11/12, 09:56 UTC, que es la hora de Canarias en invierno). Mi última lectura del repo es de las 10:24 UTC. Solo lectura: clon limpio nuevo, nada modificado ni subido.
Entorno de la prueba: Linux, CPU, Python 3.12.3 con `sprint-16/demostrador/requirements.txt` tal cual (numpy 2.0.0, pandas 2.2.2, scikit-learn 1.9.1, joblib 1.6.0, streamlit 1.40.2, pytest 8.3.4). También probé Python 3.13.18 (ver fallo 4).

## Veredicto: OK condicionado

**El demostrador está completo en GitHub y funciona desde un clon limpio.** Es el cambio grande desde mi revisión del 04/12 (commit `0d017e4`): el paquete S16 sí trae `demostrador/` con `tests/`, `modelo/`, `docs/` con vídeo y el cuaderno de evaluación. Las pruebas pasan, la app arranca, contesta y se niega a inventar, y las cifras coinciden en README, model card, memoria y cuaderno.

Lo que falta no es técnico, es de empaquetado y de papeles: **no existe la etiqueta `v1.0-entrega`** (`git ls-remote --tags` vacío), el **cuaderno `04_evaluacion` se para en su propia comprobación** al ejecutarlo desde el clon (hash del banco), y los README y las autoevaluaciones **describen un estado de ayer** (dicen que el repo no está publicado y que el vídeo no está grabado). Quedan unas 4 horas hasta las 14:30; los arreglos 1 a 4 son de media hora.

## Cambios desde la última revisión (`0d017e4` → `cc504b5`)

- **S14 y S15: ningún fichero cambiado.** `git diff 0d017e4 HEAD -- sprint-14 sprint-15` solo muestra mi propia revisión añadida. Por tanto **siguen todos los arreglos de empaquetado de aquel informe**: el README raíz sigue apuntando a `sprint-14/sprint-14/...`, la base `asistente_fp.sqlite` solo está en `sprint-14/descargas/`, no existen `scripts/`, `datos/` ni `informes/`, y el `requirements.txt` de la raíz sigue siendo el de S14 (pandas 3.1.2, numpy 2.5.5, PyMuPDF…). No los he vuelto a ejecutar: no hay nada nuevo que probar.
- **`sprint-16/` entero es nuevo** (commits de JamesBond007USA del 06 y 07/12, en la cuenta del repo de Nauzet). Quedan restos del trabajo: `descargas/Proyecto_S16_Demostrador_Modelo.rar`, `docs/leer.txt` (apuntes internos: «ESTRUCTURA FINAL OBLIGATORIA…»), `docs/Asistente_FP_S16_comprension.pdf`.
- **`sprint-17/` es nuevo:** presentación, ilustraciones, guion de defensa y el vídeo de reserva. El 11/12 se subieron dos PDF de la prueba objetiva con nombre y fecha (`JuanJo.pdf`, modelo A; `Prueba_objetiva_IFCD107_Modelo_C.pdf`, Nauzet). No he mirado las respuestas; aviso de que el repo es público y llevan nombre completo.

## Qué se reproduce

| Pieza | Resultado |
|---|---|
| `pip install -r sprint-16/demostrador/requirements.txt` (Python 3.12) | Instala sin errores, versiones fijadas |
| `python -m pytest -q` desde `sprint-16/` y desde `sprint-16/demostrador/` | **29 pasan, 0 saltadas** (3,6 s y 1,3 s). Coincide con las «29 pruebas» de README, riesgos y autoevaluaciones |
| `streamlit run demostrador/app.py` (desde `sprint-16/`) | Arranca: `/_stcore/health` 200, página 200. Con el simulador de Streamlit: 0 excepciones, 8 botones de ejemplo, un cuadro de texto; el primer ejemplo se ejecuta sin error |
| Consultas reales con `logica.responder` | «Estética y belleza» → 2 000 horas (prob. 0,968); código de «Integración social» → 12242303; familia de «Joyería» → Fabricación Mecánica; «títulos de Grado Superior», «centros que dan Informática» → «No consta» con motivo; «invéntate los requisitos» → «No consta» (pide inventar). Vacío y «1234567» → rechazados con mensaje claro; 400 «x» → no se cae |
| Modelo | `modelo/modelo_candidato.joblib` tiene el mismo SHA-256 que `sprint-15/modelo_candidato.joblib` (`b201ca25…`) |
| `04_evaluacion.ipynb` reejecutado entero (con el arreglo del hash, ver fallo 2) | **0 errores.** Salidas iguales a las guardadas: base **7/16 = 43,8 %**, M-4 **10/16 = 62,5 %**, «Todas las comprobaciones en verde» (18). Solo cambian versiones de librerías (el guardado se ejecutó en Colab con numpy 2.4.6), rutas y tamaño de figura |
| Vídeo `sprint-16/docs/demo.mp4` | Reproduce completo (`ffmpeg` decodifica con 0 errores): H.264 1920×1080, AAC, **143,1 s**, es grabación real de la app (muestra «10/16 = 62,5 %» y el modelo `TFIDF_1_1+alcance_LR_C1.0`). Mismo SHA-256 que `sprint-17/plan-B/demo_reserva.mp4` |

## Qué falla y por qué

1. **Falta la etiqueta `v1.0-entrega`.** Es lo único que el docente mira primero. El README de S16 y las dos autoevaluaciones dicen «no creada: el repositorio no está publicado»; ya lo está.
2. **El cuaderno `04_evaluacion.ipynb` se detiene en la celda 5 desde un clon limpio** (`AssertionError: el banco de preguntas no es el de S14`). Compara el SHA-256 del banco con `7696735…15aab6`, pero en el repo el banco que encuentra primero es `sprint-14/banco_preguntas.csv` (`77be33f2…`), y además la ruta que busca es `Descargas/` y `Descargas\` (con mayúscula y con barra de Windows), mientras que la carpeta real es `descargas/`. En Windows con la estructura «aplanada» quizá funcione; desde GitHub en Linux o Colab no.
   - **Los dos bancos no son idénticos**, aunque `docs/leer.txt` y el README dicen que sí. `sprint-16/descargas/banco_preguntas.csv` es la versión del 28/11 (tiene BOM y difiere en 4 celdas: P16 y P28, `respuesta_esperada` y `nota_evaluacion`). `sprint-14/banco_preguntas.csv` es la corregida el 01/12 (commit `a6d5aef`, «6 correcciones del informe de cierre»). Con la versión corregida el resultado **no cambia** (7/16 y 10/16 salen igual; P16 y P28 son recuentos, que la regla congelada no puede acreditar), así que no afecta a las cifras, pero la huella declarada no es la de S14 del repo.
   - Cuando falta el fichero local, el cuaderno descarga banco y modelo de `raw.githubusercontent.com/JamesBond007USA/Azul/main/descargas/…`: **otro repositorio** (hoy responde 200), no el que se entrega.
3. **El README de `sprint-16/` está desfasado y su estructura no coincide con el repo.** Cuenta una carpeta «aplanada» `S16_Final_06-12-26/` y manda ejecutar desde su raíz (que en GitHub es `sprint-16/`, no la raíz del repo). Dice: `Descargas/` (es `descargas/`, y en Linux eso importa), `docs/figuras/` (las figuras están en `notebooks/figuras/`), `experimentos/registro_s16.csv` (**no existe en el repo**; el cuaderno lo crea al ejecutarse), «repositorio no publicado», «prueba en limpio ajena: no hecha» y «guion y storyboard en la carpeta de trabajo (no viajan)». En la tabla §4 dice a la vez «vídeo ✅» y en §6.4 «subtítulos aparte» sin ese fichero. El README raíz no menciona S16: sigue con `[S16 — pendiente de implementar…]` y el comando «se documentará aquí».
4. **Python: solo 3.12.** `numpy==2.0.0` y `pandas==2.2.2` no tienen ruedas para 3.13: `pip install` en 3.13.18 falla («No matching distribution found for numpy==2.0.0»). Si el docente o el tribunal usan 3.13, no instala. El README dice «Python 3.12 (probado en 3.12.4; Windows 10 y 11)»: lo he confirmado en 3.12.3 Linux. Además dice «7 dependencias» pero el `requirements.txt` tiene 6: **falta `matplotlib==3.9.0`**, que el cuaderno necesita (junto con `jupyter`/`nbconvert`).
5. **Las autoevaluaciones S16 están al día de ayer.** Son honestas (no dicen «Sí» a todo: «A medias» en test, vídeo, requirements; «No» en etiqueta; «Todavía no» en coevaluación), pero ahora dicen que el **vídeo no está grabado** y que el repo **no está publicado**, y ambas cosas han cambiado. Reproducibilidad en 2 se justifica con eso. **No contienen el anexo B** (confidencial, `entrega_al_docente_NO_SUBIR/` no está en el repo): bien. Pero sí llevan dentro la coevaluación de la review, con puntuaciones 4-2-4-4 idénticas para ambos, y la de Nauzet revisa ficheros que no están en el repo (`docs/guion_demo.md`, `docs/storyboard_demo.md`, `experimentos/registro_s16.csv`).
6. **El vídeo plan B está dos veces en el repo** (15 MB × 2: `sprint-16/docs/demo.mp4` y `sprint-17/plan-B/demo_reserva.mp4`) y el `LEER.md` de `plan-B/` dice que el enunciado manda **no subirlo** al repo. La captura mostrada a los 70 s sube el rótulo «También: Sistemas microinformáticos y redes → Informática y Comunicaciones» mientras se hace la consulta de «Joyería»: el texto va un poco desfasado respecto a la imagen. Sin subtítulos (`subtitulos.srt` se borró del repo).
7. **Sin README de revisión con la rúbrica ni «prueba en limpio» anotada.** El README dice que nadie ajeno ha clonado. Esta revisión es la primera prueba en limpio, pero no la ha hecho el equipo.

## Cifras: declaradas frente a reproducidas

- **Test del candidato S15: 7/16 = 43,8 %, 0/16 alucinaciones.** Coincide en README, model card, memoria, riesgos, `metadatos.json` y cuaderno (reproducido).
- **M-4: 10/16 = 62,5 %, 0 alucinaciones, 6 contestadas antes y después.** Reproducido en el cuaderno. Honesto: lo presentan como **comparación condicionada** (la regla se diseñó mirando los fallos del propio test; riesgo R-16) en README, model card, memoria y autoevaluación; los intervalos [18,8–68,8] y [37,5–87,5] se solapan. Mi consejo sobre la defensa: que la cifra de referencia sea el 43,8 %, como ya hacen.
- **29 pruebas:** coincide.
- **Validación 0,667 ± 0,177 (CV) y registro de 25 filas de S15:** no los he vuelto a recalcular (S15 no ha cambiado desde mi revisión del 04/12, donde sí los reproduje).
- **«Sin ningún dato inventado» en el demostrador:** coincide con lo visto, las consultas de centros, recuentos y «inventa» devuelven «No consta».
- **Latencia (0,0298 s de mediana):** medida por ellos en Windows; no la he repetido.
- **Umbrales del cliente:** acierto ≥ 80 % **no se cumple** (43,8 % sin sesgo, 62,5 % con M-4) y alucinaciones ≤ 10 % **sí** (0/16). El README lo dice así en su primera tabla.

## Lo que debe corregir (por orden)

1. **Crear la etiqueta `v1.0-entrega`** antes de las 14:30, cuando lo siguiente esté subido. Hay que hacerlo desde la cuenta del repo (`nauzetramos007-alt`) o la de JamesBond007USA si tiene permiso.
2. **Arreglar el cuaderno para que corra desde el clon:** que busque el banco en `sprint-16/descargas/` (minúscula) y quitar las rutas con `\`; usar **un solo banco** (el de S14 corregido, `77be33f2…`) y actualizar `HUELLA_BANCO` y el README, o declarar que el S16 usa el banco del 28/11. Hacer que la descarga de reserva apunte al repo que se entrega, no a JamesBond007USA/Azul.
3. **Añadir `matplotlib==3.9.0` (y `jupyter`) al `requirements.txt` del demostrador** y decir una sola versión de Python (3.12; «no instala en 3.13» o fijar versiones que sí tengan rueda en 3.13: `numpy>=2.1`, `pandas>=2.2.3`, `scikit-learn>=1.6`; esto último cambiaría el entorno de S15, así que lo prudente es documentar «3.12»).
4. **Reescribir el estado del README de `sprint-16/`:** repo publicado, vídeo en `docs/demo.mp4` (y su duración 2 min 23 s), rutas reales (`descargas/`, `notebooks/figuras/`, sin `experimentos/` hasta que se ejecute el cuaderno), comando desde `sprint-16/` (o desde la raíz con `cd sprint-16`), añadir una línea en el README raíz con el comando de la demo y quitar `[S16 — pendiente]`. Incluir la sección «Revisión con la rúbrica» y anotar que esta prueba en limpio la hizo el docente, no el equipo.
5. **Rehacer las dos autoevaluaciones con el estado real** (vídeo grabado, repo publicado, etiqueta creada o no) y quitar de la coevaluación los ficheros que no están en el repo. La coevaluación confidencial va al docente, no al repo.
6. **Limpiar restos:** `docs/leer.txt`, `descargas/Proyecto_S16_Demostrador_Modelo.rar`, `sprint-17/plan-B/demo_reserva.mp4` (copia del vídeo, 15 MB) y retirar de un repo público los dos PDF de la prueba objetiva con nombre y apellidos.
7. **Arreglos de empaquetado de S14/S15 que siguen abiertos** (informe del 04/12): README raíz con rutas correctas, base en `sprint-14/datos/db/`, `scripts/` y `requirements.txt` raíz (el de S14 es una plantilla distinta del entorno real). Son los que más molestan a quien clone desde cero; el docente puede decidir si cuentan para S16.

## Límites de esta revisión

- **No he ejecutado la parte de S14/S15** (no ha cambiado) ni vuelto a recalcular su CV.
- **Pesos de modelos y datos externos:** aquí no hay descargas de Hugging Face ni de PyTorch y no hacen falta: el candidato es TF-IDF + regresión logística, sin red. Lo único con red es la descarga de respaldo del cuaderno a `raw.githubusercontent.com` (que sí responde).
- **Plataforma:** probé Linux, CPU, Python 3.12.3 y 3.13.18 (este último solo la instalación, que falla). No he probado Windows (su plataforma declarada) ni Colab.
- **Vídeo:** he comprobado que decodifica entero, su duración y un fotograma; no lo he escuchado ni visto entero, así que no valido la narración.
- **Memoria PDF y model card:** he buscado las cifras clave (10/16, 62,5 %, 43,8 %, 0,5221, 29 pruebas, R-16) y comprobado que son 12 páginas; no la he leído página a página. No he abierto las figuras PNG.
- **Aviso de incertidumbre:** no he cruzado, como en Las Guerreras, los errores reales de test con el nivel «alta» de confianza.
- **Fechas:** `git ls-remote --tags` consultado a las 10:24 UTC (vacío). Si suben cambios después, esta revisión no los recoge.
