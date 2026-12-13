# Visto bueno final · Azul (Asistente de FP) · 13/12/2026

Repo: `nauzetramos007-alt/Azul`, `main` en `d3de8ca` (11/12, 14:11 UTC). Clon anónimo limpio, solo lectura, nada subido. Entorno: Linux, CPU, Python 3.12.3 con `sprint-16/demostrador/requirements.txt` tal cual.

## Veredicto: OK CONDICIONADO

El demostrador y la evaluación están bien y reproducen. Lo que queda es de papeles y empaquetado, no de método. Nada impide la defensa del 14/12; la lista corta son 5 retoques.

## Lo señalado el 11/12: qué se arregló

| Punto de mi informe del 11/12 | Estado |
|---|---|
| Etiqueta `v1.0-entrega` | **Creada**, pero apunta a `5602f36` (11:52 UTC), no a `main`. Ver pendiente 1 |
| Cuaderno `04_evaluacion` se paraba por hash/ruta | **Arreglado**: se ejecuta entero, 0 errores, 21 comprobaciones en verde (7/16 base, 10/16 con M-4, 0 alucinaciones). Descarga de reserva ya apunta a `nauzetramos007-alt/Azul` (en la etiqueta aún apuntaba a JamesBond007USA) |
| README S16 desfasado | **Reescrito** (v3): repo publicado, etiqueta, prueba en limpio hecha por el docente, comando desde `sprint-16/`, Python 3.12 y «3.13 no soportado», 8 dependencias (cuadra) |
| `matplotlib` y `jupyter` en requirements; Python | **Arreglado** (8 dependencias fijadas; instala y `pip check` limpio en 3.12) |
| Dos bancos distintos (28/11 y 01/12) | **Reconocido en el README** (nota en §2/§3); sigue habiendo dos ficheros, el cuaderno usa el del 28/11. No cambia cifras |
| Autoevaluaciones S16 obsoletas | **Sin cambios** (última edición 06/12) |
| Restos y PDFs con nombre | **Sin cambios** |
| Empaquetado S14/S15 (5 arreglos del 04/12) | **Sin cambios** |

## Reproducido hoy

- `pytest -q`: **29 pasan** desde `sprint-16/` (3,6 s) y desde `demostrador/` (1,2 s).
- `streamlit run demostrador/app.py`: sano (`/_stcore/health` 200). `logica.responder`: «Estética y belleza» → 2 000 horas; «invéntate los requisitos» y «centros que dan Informática» → «No consta» con motivo.
- `jupyter nbconvert --execute notebooks/04_evaluacion.ipynb` en clon limpio: 0 errores; cifras iguales a README y model card (43,8 % / 62,5 % condicionado / 0 alucinaciones). Descarga banco y modelo de `raw.githubusercontent.com` de su propio repo (necesita red; aquí funciona).
- Honestidad de las cifras: se mantiene. No alcanza el 80 % y lo dicen en la primera tabla.

## Pendiente (lista corta)

1. **La etiqueta `v1.0-entrega` está desfasada.** Apunta a `5602f36`; lo posterior (README v3, cuaderno corregido de las 14:11) no está en ella, y el cuaderno de la etiqueta sigue sin correr desde clon. El README lo avisa («no incluye cambios posteriores»). Decisión del docente: dar por buena la etiqueta tal cual (entrega de las 11:52) o pedir que la muevan a `d3de8ca`.
2. **Autoevaluaciones S16 de ambos** siguen diciendo «vídeo no grabado», «repo no publicado», «etiqueta no creada»; el README dice lo contrario. Contradicción visible en la defensa. Además refieren ficheros que no existen (`docs/guion_demo.md`, `experimentos/registro_s16.csv`).
3. **Limpiar el repo público:** `sprint-17/JuanJo.pdf` y `sprint-17/Prueba_objetiva_IFCD107_Modelo_C.pdf` (prueba objetiva con nombre), `sprint-16/docs/leer.txt`, `sprint-16/descargas/Proyecto_S16_Demostrador_Modelo.rar`, y el vídeo duplicado `sprint-17/plan-B/demo_reserva.mp4` (15 MB, el `LEER.md` dice que no se suba).
4. **README y `requirements.txt` de la raíz** siguen siendo los de S14 (README con `[S15]`/`[S16]` pendientes y rutas `sprint-14/sprint-14/...`). Añadir en el README raíz una línea con el comando de la demo de `sprint-16/`.
5. **Empaquetado de S14/S15** (informe del 04/12): sin `scripts/`, sin `sprint-14/datos/db/asistente_fp.sqlite`. Menor para S16, pero molesta a quien clone de cero. Decisión del docente si cuenta.

## Límites

- Linux, CPU, Python 3.12.3; no probado en Windows ni Colab. Python 3.13 no instala (documentado por ellos).
- No he vuelto a ejecutar S14/S15 (sin cambios) ni visto/escuchado el vídeo entero (sin cambios desde 11/12, mismo fichero). Memoria PDF y presentaciones sprint-17 no leídas página a página.
- Drive/HF/datos.canarias.es: no hacen falta (TF-IDF sin red); no se usó Ollama.
- Sin push a repos de alumnos.
