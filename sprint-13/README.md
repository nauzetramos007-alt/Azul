# Sprint 13 · Reto «Informe visual para dirección» · EQUIPO AZUL (Nauzet y Juanjo)

Carpeta de entrega del Sprint 13. Su contenido es lo que sube el equipo a `sprint-13/` del repositorio del equipo. Para ver qué pide el reto, [entrega y rúbrica](../../3_Reto/2_Entregar/entrega_y_rubrica.md).

## Qué se entrega

- [`informe_visual.md`](informe_visual.md): la página para dirección — titular-decisión, panel de cuatro gráficos, tres viñetas, «IA responsable», pie, lista de comprobación y «Revisión con la rúbrica».
- [`informe_visual_panel.png`](informe_visual_panel.png): el panel de cuatro gráficos que **genera el cuaderno** al ejecutarse (no está editado a mano) y que el informe enlaza.
- [`informe_visual.ipynb`](informe_visual.ipynb): el cuaderno del reto, ejecutado de arriba abajo, a partir de la plantilla oficial `S13_02_plantilla_informe_visual`: modelo elegido, costes de los errores, separación entrenamiento/validación/prueba, panel y cifras del informe.
- [`S13_01_visualizacion_resultados.ipynb`](S13_01_visualizacion_resultados.ipynb) y [`S13_01_panel_ejemplo.png`](S13_01_panel_ejemplo.png): la práctica del sprint con los **5 ejercicios y el mini-reto resueltos y ejecutados** (matriz de confusión, ROC/AUC, precisión-exhaustividad, importancia por permutación, umbral por coste y buenas prácticas de visualización).
- [`autoevaluacion_nauzet.md`](autoevaluacion_nauzet.md) y [`autoevaluacion_juanjo.md`](autoevaluacion_juanjo.md): una hoja de autoevaluación y coevaluación **por persona**.
- `data/reservas_turisdata.csv`: el CSV del curso, sin cambios (el cuaderno lo busca en esa carpeta).

El CSV no va a `sprint-13/` si el repositorio ya lo tiene en `data/`.

## Quién hizo qué

**Trabajo conjunto:** Nauzet y Juanjo hacen **todas** las actividades del sprint (elección del modelo, costes, gráficos, texto, revisión). No hay reparto individual de partes: los tres ficheros del equipo y la práctica son de los dos.

- Los **dos** revisan el cuaderno, el panel y el texto; la **revisión cruzada** con la rúbrica está anotada al final de [`informe_visual.md`](informe_visual.md#revisión-con-la-rúbrica).
- Cada persona rellena y firma **su** hoja de autoevaluación y coevaluación.

## Cómo se repite

1. Abrir `informe_visual.ipynb` en Google Colab (*Archivo → Subir cuaderno*) o en Jupyter, **con la carpeta `data/` al lado del cuaderno**.
2. *Entorno de ejecución → Reiniciar y ejecutar todo*. El ayudante `dato()` busca `reservas_turisdata.csv` en `data/` y no descarga nada si ya está.
3. Debe salir el mismo panel y las mismas cifras del informe: **AUC 0,74**, umbral **0,40**, **34.400 € sin modelo → 18.710 € con modelo**, **15.690 € de ahorro** por cada 1.500 reservas de prueba, y el PNG `informe_visual_panel.png`.

Semilla: `SEMILLA = 42` (en los dos cuadernos). Versiones con las que se ejecutó: Python 3.12.4, numpy 2.0.0, pandas 2.2.2, scikit-learn 1.9.1, matplotlib 3.9.0, seaborn 0.13.2. En Colab pueden salir otras versiones: las cifras pueden variar en el último decimal.

## Uso de IA

- **Qué se pidió:** ayuda para explicar la importancia por permutación, revisar la redacción de los títulos, comprobar la coherencia entre el texto y las cifras del cuaderno y hacer de **lector no técnico** en la prueba de los 30 segundos.
- **Qué se revisó:** cada cifra sale de la ejecución del cuaderno (apartados 9, 10, 11 y 14); todo se calcula sobre el test, con el modelo y el umbral elegidos en **validación**; los datos son sintéticos y no hay datos personales ni claves.
- **Qué se cambió:** un título propuesto decía «el depósito evita las cancelaciones», y el gráfico mide lo que **pesa** en el modelo, no la causa; y tras la prueba de los 30 segundos se quitó la sigla «AP» y se explicó el AUC en la misma casilla.
- **Cómo se comprobó:** los dos cuadernos se ejecutaron de arriba abajo tras cada cambio y se comparó el PNG generado con el que se entrega (idéntico byte a byte) y las cifras una por una con el informe.

## Notas sobre las evaluaciones (para que nada se dé por hecho que no se hizo)

- **Prueba de los 30 segundos:** no hubo otro equipo asignado en la franja de *review*, así que la prueba se hizo con un **lector independiente que no había escrito la página** (sin explicarle nada y con 30 segundos). Su respuesta literal está citada en la lista de comprobación de `informe_visual.md`: entendió la misma decisión del titular y marcó dos cifras técnicas que se reescribieron.
- **Coevaluación:** al no haber equipo asignado, cada persona revisó la entrega del **equipo de referencia del curso** (`4_Referencia/entrega_de_referencia`, equipo «Las Palmeras»). La revisión es real: se **ejecutó su cuaderno** y se comprobaron sus cifras y su panel antes de puntuar.
- **Lo que no se afirma:** no se ha subido nada a GitHub desde aquí; los ficheros están preparados y verificados en esta carpeta, y cada persona hace su *commit* con su cuenta.

## Revisión con la rúbrica

Está al final del [informe](informe_visual.md#revisión-con-la-rúbrica).
