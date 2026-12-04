# Revisión S14 y S15 · Equipo Azul (Asistente de FP, brief 3) · 04/12/2026

Repo: `nauzetramos007-alt/Azul`, commit `0d017e4` (04/12, 12:47 UTC). Solo lectura: dos clones limpios en carpetas nuevas, entorno virtual nuevo, Python 3.13.18, `requirements.txt` de la raíz tal cual (pandas 3.1.2, numpy 2.5.5, scikit-learn 1.9.1, matplotlib 3.9.4, PyMuPDF 2.2). Cuadernos ejecutados con `nbclient`, de arriba abajo.

## Veredicto: OK condicionado para empezar S16

- **Las cifras que declaran se reproducen**, sin ninguna excepción: baseline de S14 (10/24 en desarrollo, 4/16 en test, 2/16 alucinaciones) y S15 (24 de 24 filas del registro idénticas en media y desviación, mismo candidato, umbral 0,5221, test 7/16 = 43,8 % y 0 alucinaciones). Coincide con la reproducibilidad del docente del 03/12.
- **Lo que falla es el empaquetado y los textos.** Seguir su README desde un clon limpio no funciona: los pasos apuntan a carpetas que ya no existen, el cuaderno de S15 no encuentra la base de datos desde donde dice el README y el cuaderno S14 `02_baseline` no la encuentra desde ningún sitio. Además, de lo que el docente pidió el 03/12 apenas se ha hecho nada del cuaderno ni de la justificación.
- Condición: arreglos 1 a 5 de la lista final hechos antes de que S16 les pida un demostrador reproducible. Los puntos 6 y 7 son de método y entran en el trabajo de S16.

## S14

| Qué | Declaran | Obtengo | ¿Coincide? |
|---|---|---|---|
| `pip install -r requirements.txt` (raíz) | funciona | instala sin conflictos (PyMuPDF no se usa) | Sí |
| `01_eda.ipynb` | sin errores | sin errores (3 s). Base: 223 enseñanzas, 27 familias, 1.586 módulos, 3.053 relaciones, 2.501 requisitos, 281 accesos, 1.345 continuaciones, 200 normas | Sí (tablas del README §11 casan) |
| `02_baseline.ipynb`, desde un clon limpio | corre sin errores | **falla en la celda 4**: `No se encontró asistente_fp.sqlite` | **No** |
| Ídem, con la base copiada a `sprint-14/datos/db/` | 10/24 en desarrollo, umbral 0,6, 0 alucinaciones; test 4/16 = 25,0 % y 2/16 = 12,5 % | idéntico; sin abstención 6/40 y 12/40 alucinaciones, con abstención 14/40 y 2/40; 26 errores de 40 repartidos igual | Sí, con arreglo |
| Tiempo medio 0,0047 s (§9) | medido con las fuentes descargadas | **no verificable**: `datos/original/` no está en el repo y `todofp.es` y `wsext.educacion.gob.es` están bloqueados en mi entorno (el BOE sí abre). El cuaderno no falla: avisa y sigue | Sin verificar |
| `descargar_datos.py` y pipeline `scripts/01…08` | «opción completa» del README | **los scripts no están en el repo** (ver abajo); el script de descarga existe pero no he podido ejecutarlo por la red | No |

Por qué falla `02_baseline`: la única copia de la base está en `sprint-14/descargas/asistente_fp.sqlite`. `01_eda` busca también en `descargas/`; `02_baseline` no (busca `datos/db/`, `sprint-14/datos/db/`, `sprint-14/sprint-14/datos/db/` y `asistente_fp.sqlite`). Y `01_eda` lleva una función de descarga con una URL a `sprint-14/sprint-14/datos/db/...` que ya no existe.

## S15

`03_modelos.ipynb`, 61 celdas, ≈150 s sin Ollama.

| Qué | Declaran | Obtengo | ¿Coincide? |
|---|---|---|---|
| Ejecución desde `sprint-15/` o desde la raíz (como dice el README) | funciona | **falla**: la celda de Colab (`google.colab`) da error y `localizar()` no encuentra la base; todo lo posterior revienta (`NameError`, `FileNotFoundError: registro.csv`) | **No** |
| Ejecución desde `sprint-14/` (única ruta donde encuentra banco y base) | funciona | termina; solo falla la celda de Colab, sin consecuencias | Sí, por casualidad |
| `registro.csv`: 24 filas sin LLM | valor y desviación | **24 de 24 idénticas** (4 decimales) | Sí |
| Fila 24 (LLM llama3.2, 0,583) | una pasada | no ejecutada (sin Ollama); al faltar, la fila 24 pasa a ser la «fuga espía» y el registro queda en 24 filas | Sin verificar (el docente la reprodujo como 13–14 de 24 según semilla) |
| Candidato | `TFIDF_1_1+alcance_LR_C1.0`, 0,667 ± 0,177 | el mismo | Sí |
| Test (una vez) | 7/16 = 43,8 %, 0 alucinaciones | 7/16 = 43,8 %, 0 alucinaciones | Sí |
| `metadatos.json` | huella `99e8b7c6` | `66dc8cb4` en Linux (salto de línea CRLF/LF, ya explicado por el docente); cambian solo fecha, versiones y tiempos | Sí |

Efectos laterales que conviene saber: el cuaderno **borra y reescribe `registro.csv`** y deja `metadatos.json`, `modelo_candidato.joblib` y `explicacion_modelo.png` en la carpeta desde la que se lanza. Ejecutarlo sin Ollama borra la fila del LLM del registro entregado. En mi clon descartable ocurrió.

## Lo que el docente pidió y sigue sin hacerse

Informes de reproducibilidad, método y pruebas pendientes del 03/12. Estado a 04/12 12:47:

| Petición del docente | Estado |
|---|---|
| Aplanar `sprint-14/sprint-14` y `sprint-15/sprint-15` | **Hecho, pero borrando contenido**: con el aplanado desaparecieron `scripts/` (01–08), `datos/procesados/`, `informes/` y `datos/db/`. Siguen en el historial (commit `dd67beb`), no en el árbol |
| README y requirements en la raíz | **A medias**: hay `requirements.txt` en la raíz, pero es el de S14 (sin `joblib` ni `requests`, con PyMuPDF). El README de la raíz es el de S14 y apunta a `sprint-14/sprint-14/...` (no existe). El README bueno (501 líneas) está en `sprint-15/` y dice que es una copia de la raíz: no lo es |
| `requirements.txt` con `joblib` y `requests` y versiones fijadas | **No**: el de S15 se borró el 04/12 (11:41) y el README de S15 sigue mandando `pip install -r sprint-15/requirements.txt`. Además redacta «debe fijar con ==…» como si fuera una tarea pendiente |
| Celda de Colab condicionada (`try: import google.colab`) | **No**: el cuaderno no se ha tocado desde el 03/12 (09:38) |
| El cuaderno no debe borrar el registro; guardar `llm_respuestas.json` | **No** |
| `to_csv(..., lineterminator="\n")` para que la huella sea igual en Windows y Linux | **No** |
| Una última ejecución en un solo entorno y subir cuaderno + registro + metadatos + joblib de esa ejecución | **No**. Las salidas del cuaderno son de Colab (1/12, sklearn 1.6.1), `metadatos.json` y `.joblib` son de Windows (28/11, Python 3.12.4). Peor: en `registro.csv` las fechas se cambiaron de «2026-11-28 21:13» a «03-12-2026» sin cambiar ni una cifra, y `metadatos.json` sigue diciendo 28/11 21:18. No puedo saber si se reejecutó; el documento tiene que decir cuándo y dónde |
| Texto de la justificación («para hoy») | **Casi nada**: sigue el «[fecha real]» de la cabecera y «[quién NO escribió esta parte] · [fecha]» en la rúbrica. No aparece el Recall@1 en test (2/7), ni la referencia «abstenerse siempre» (5/16 = 0,31; 7/24 = 0,29), ni la explicación de la regla espuria de los dígitos (P02 y P04). Sigue diciendo que «4 piden el código oficial y 1 confunde dos títulos» y que el sobreajuste no existe. Sí añadieron «vocabulario de alcance escrito a mano» y «elección comprobada con una sola semilla» en Límites |
| Rúbrica | La justificación se pone Corrección 4, IA responsable 4 y Reproducibilidad 2; el README, 3, 3 y 3. No coinciden entre sí, y el 4 contradice lo que dice el propio README («no se pone 4 porque…») |

## Método (para S16, sin reutilizar este test)

Hallazgos del docente que siguen vigentes porque ni el cuaderno ni el modelo han cambiado:

- La regla de elección del candidato no exige «no inventar»: con 2 de 5 semillas elige un TF-IDF sin abstención (4 alucinaciones en test) y el cuaderno se rompe al guardar el modelo.
- El Recall@1 de 1,00 es de desarrollo; en test es 2/7.
- Las preguntas de test que esperan un título llevan el código de 8 dígitos, y el modelo aprendió «si hay dígitos, abstente».
- Este test ya se ha visto dos veces (baseline en S14 y candidato en S15): para S16 hacen falta preguntas nuevas reservadas.

## Autoría

En `sprint-15/` desde el 01/12: 35 commits de `nauzetramos007-alt` (Nauzet), 2 de `JamesBond007USA` (Juanjo), 5 del docente. En `sprint-14/` del 26/11 al 30/11: 61 de Nauzet, 43 de Juanjo, 8 del docente. Juanjo figura como responsable de 9 filas del registro, incluido el candidato, con 2 commits en S15: es el punto que el docente ya iba a preguntar en tutoría. Hay dos autoevaluaciones separadas por persona en S14 y en S15.

## Lo que ya hay en `sprint-16/` (fuera de alcance, solo aviso)

README de plantilla sin rellenar; dos cuadernos `04_evaluacion` (el normal y `..._corregido_v4_graficas`); dos PDF de explicación; un `.rar` de 4,7 MB (`Proyecto_S16_Demostrador_Modelo.rar`); y `leer.txt`, que es una nota interna sobre cómo montar una carpeta de entrega, no documentación. No lo he revisado.

## Lo que deben corregir, paso a paso

Antes de empezar S16 (en este orden, 10–20 minutos):

1. **Datos donde el código los busca.** Añadir `datos/db/asistente_fp.sqlite` junto a `sprint-14/` (o añadir `descargas/` y `sprint-14/descargas/` a la lista de rutas de `02_baseline` y de `localizar()` de S15). Comprobar que ambos cuadernos corren desde la raíz, desde `sprint-14/` y desde `sprint-15/`.
2. **Quitar la subida de Colab como obligatoria.** Llamar a `subir_archivos_colab()` solo si no se encuentran los ficheros y existe `google.colab`. Tanto en `01_eda` como en `02_baseline` y `03_modelos`.
3. **`README.md` de la raíz = el README bueno** (el de `sprint-15/`), borrando la copia de `sprint-15/` o dejándola como enlace. Cambiar todas las rutas por las que existen hoy (`sprint-14/...`, sin la carpeta doble). Quitar la frase «debe fijar con ==».
4. **`requirements.txt` de la raíz** con las versiones reales de la ejecución final, incluidos `joblib` y `requests`; quitar PyMuPDF si el pipeline ya no está en el repo. Cambiar la cabecera «Sprint 14». Que el README mande instalar ese fichero y no `sprint-15/requirements.txt`.
5. **Decidir qué pasa con el pipeline de datos.** O devolver `scripts/`, `datos/procesados/` e `informes/` desde el commit `dd67beb`, o quitar del README la «opción completa» (§3, pasos 1 a 3) y decir que la base está congelada. Hoy el README manda ejecutar scripts que no existen.
6. **Una ejecución final en un solo entorno** y subir de esa ejecución cuaderno, registro, metadatos y joblib. Que `registro.csv` lleve la fecha real y que `metadatos.json` diga lo mismo. Anotar en la justificación cuándo, dónde y con qué versiones se ejecutó.
7. **Que reejecutar no destruya nada**: no borrar `registro.csv` (o escribir en una carpeta de salida), guardar las respuestas del LLM en `llm_respuestas.json` y, si no hay Ollama, leer la fila de ahí marcándola «ejecución del 28/11, no repetida». Usar `lineterminator="\n"` en la huella.

Para el trabajo de S16 (método, sin tocar este test):

8. Rellenar los huecos de `justificacion_candidato.md` («[fecha real]», «[quién NO escribió esta parte] · [fecha]») y añadir lo pedido el 03/12: Recall@1 en test (2/7), referencia «abstenerse siempre», regla de los dígitos y los 3 fallos de búsqueda, y que el vocabulario y `peticion_explicita` se diseñaron viendo las preguntas de desarrollo.
9. Cambiar la regla de elección: antes del desempate por simplicidad, exigir «0 alucinaciones en validación» o «solo modelos con abstención», y que el cuaderno no se rompa si gana uno sin clasificador de alcance.
10. Quitar `n_digitos` y `peticion_explicita` o justificarlos con preguntas nuevas; búsqueda exacta por código de 8 dígitos; preguntas nuevas reservadas y estratificadas por lo que se espera, no solo por tipo.
11. Poner las mismas notas de rúbrica en README y justificación, y que sean las que el propio texto sostiene (hoy un 4 contradice el «no se pone 4»).
12. Cuando puedan, sacar de `sprint-16/` el `.rar` y las copias duplicadas.

## Límites de esta revisión

- Sin red a `todofp.es` ni a `wsext.educacion.gob.es`: no he ejecutado `descargar_datos.py` ni la medición de tiempos (§9 de `02_baseline`), ni he reconstruido la base.
- La fila del LLM (llama3.2) no se ha reejecutado aquí: no hay Ollama. Me apoyo en el informe de reproducibilidad del docente del 03/12 (13–14 de 24 según semilla).
- No he probado Windows; sí un entorno nuevo con versiones más recientes que las del 28/11, y las cifras coinciden. La fila 22 con scikit-learn 1.6.1 (Colab) da otra cifra, como ya documentó el docente.
- No he repetido las pruebas de semilla ni la auditoría en test del docente.
- Todo se ejecutó en copias descartables; el repo del equipo no se ha modificado.
