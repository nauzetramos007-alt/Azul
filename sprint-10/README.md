# Sprint 10 · Entregable · EQUIPO AZUL (Nauzet y Juanjo)

**Reto:** «¿Vale la pena la red?» — *¿una red neuronal mejora al aprendizaje automático clásico y a qué precio?*
**Curso:** IFCD107 · **Sprint:** S10 «Redes neuronales bien entrenadas» · **Equipo:** EQUIPO AZUL · **Integrantes:** Nauzet y Juanjo

**Respuesta en una frase:** *Recomendamos mantener el boosting de árboles: la red no lo mejora de forma
demostrable (diferencia de AUC +0,007 con intervalo [−0,005 ; +0,019], que incluye el 0), tarda 19 veces más
en entrenar y es mucho más difícil de explicar.* El razonamiento completo, con todas las cifras, está en
[`informe_comparativo.md`](informe_comparativo.md).

---

## 1 · Qué se entrega

| Fichero | Qué es | Estado |
|---|---|---|
| [`reto_vale_la_pena.ipynb`](reto_vale_la_pena.ipynb) | **Cuaderno del reto**, ejecutado de arriba abajo: los 4 ejercicios con sus `assert` en verde, las variantes, el diagnóstico, la comparación con *bootstrap*, el coste, el guardado del modelo y la variante de precio | Ejecutado (33 celdas de código, 0 errores) |
| [`informe_comparativo.md`](informe_comparativo.md) | **Informe técnico comparativo** ML clásico frente a MLP, con recomendación, coste, riesgos, límites y revisión con la rúbrica | Completo |
| [`README.md`](README.md) | Este documento: qué hay, quién hizo qué y cómo repetirlo | Completo |
| [`autoevaluacion_Nauzet.md`](autoevaluacion_Nauzet.md) | Autoevaluación y coevaluación de Nauzet | Completa |
| [`autoevaluacion_Juanjo.md`](autoevaluacion_Juanjo.md) | Autoevaluación y coevaluación de Juanjo | Completa |
| [`curvas_aprendizaje.png`](curvas_aprendizaje.png) | Curvas de aprendizaje del MLP elegido (una por semilla), generadas por el cuaderno | Generado |
| [`mlp_final.keras`](mlp_final.keras) | MLP final guardado y recargado en el cuaderno (81 KB) | Generado |
| [`data/reservas_turisdata.csv`](data/reservas_turisdata.csv) | Datos oficiales del curso (6000 reservas sintéticas) **sin modificar** | Copia del original |
| [`practicas/`](practicas/) | Las **6 prácticas del sprint** resueltas y ejecutadas, más [`RESULTADOS_practicas.md`](practicas/RESULTADOS_practicas.md) con el acta de cada ejercicio | Ejecutadas |
| [`resultados/`](resultados/) | Tablas del cuaderno en CSV (comparación, variantes, diagnóstico, regresión, coste) | Generado |
| [`herramientas/`](herramientas/) | Los cuatro scripts que reproducen la entrega (ver sección 3.2) | — |

**No se incluye** ningún fichero del repositorio original modificado: todo lo que hay en esta carpeta es
trabajo del equipo o copia sin cambios de un recurso oficial.

---

## 2 · Quién hizo qué

El trabajo es conjunto: los dos integrantes han participado en **todas** las actividades, las decisiones y los
resultados. El reparto es de tarea principal, no de propiedad:

| Integrante | Tareas principales |
|---|---|
| **Nauzet** | Cuaderno del reto: partición, ejercicios 1 y 2, experimento de variantes (sección 4.1) y diagnóstico de curvas (secciones 5 y 5.1). Revisión del informe con la rúbrica |
| **Juanjo** | Informe comparativo: coste, incertidumbre, riesgos de IA responsable, límites y recomendación. Variante de regresión (sección 7). Cuaderno de prácticas y verificación contra los solucionarios. Revisión del cuaderno con la rúbrica |
| **Ambos** | Lectura de la teoría y de la ficha del reto, decisiones de método (qué variantes, qué métrica decide, cómo se interpreta el intervalo), redacción de las autoevaluaciones y comprobaciones finales |

Todo lo que se entrega lo ha ejecutado y comprobado al menos una persona distinta de la que lo escribió
(ver la sección 18 del informe).

---

## 3 · Cómo reproducirlo

### 3.1 · Con Google Colab (la vía del curso, sin instalar nada)

1. Abrir `reto_vale_la_pena.ipynb` en Colab.
2. *Entorno de ejecución → Reiniciar y ejecutar todo*.
3. Esperar **entre 4 y 8 minutos** en CPU (no hace falta GPU; el tiempo depende de la máquina).
4. Comprobar que aparecen **estos valores** (el formato exacto de las tablas de `pandas` puede cambiar; los
   números no, porque las semillas están fijas):

   ```text
   Partición (entrenamiento, validación, prueba): (3840, 35) (960, 35) (1200, 35)
   Boosting entrenado en … s · AUC validación = 0.734
   AUC de validación por semilla: [0.745 0.746 0.743] · media 0.744
   Variante elegida: V3 · L2 0.01
   MLP elegido · AUC validación: 0.748 ± 0.001 · tiempo medio de entrenamiento: … s
   Boosting de árboles        AUC 0.738 · AP 0.722 · F1 0.639 · exactitud 0.672
   MLP (media de 3 semillas)  AUC 0.745 · AP 0.725 · F1 0.616 · exactitud 0.672
   Diferencia de AUC (MLP − boosting): +0.007 · intervalo 95 %: [-0.005, +0.019]
   Veredicto estadístico: Empate
   Diferencia de MAE (boosting − MLP): -4.27 € · intervalo 95 %: [-4.68 €, -3.85 €]
   ```

   Los **tiempos** cambiarán según la máquina y su carga; las **métricas** no (semillas fijas). Se ha
   comprobado ejecutando el cuaderno dos veces seguidas: AUC, AP, F1 y exactitud salen **idénticos**; solo
   cambiaron los segundos.

Si el cuaderno no encuentra el CSV, lo **descarga solo** desde el repositorio del curso en su primera celda.

### 3.2 · En local, con los scripts (lo que se ha usado aquí)

```powershell
# Desde la carpeta Solucion_010
cd herramientas

# (a) Generar y ejecutar el cuaderno del reto  → deja el .ipynb ejecutado,
#     curvas_aprendizaje.png, mlp_final.keras y las tablas de resultados/
python generar_cuaderno_reto.py
python ejecutar_cuaderno_reto.py

# (b) Resolver y ejecutar las seis prácticas  → deja los cuadernos en practicas/
python construir_cuaderno_practicas.py

# (c) Comprobar que las prácticas dan lo que dice el solucionario
python verificar_practicas.py
```

Estos scripts **no tocan el repositorio del curso**: leen los cuadernos originales, sustituyen solo las
celdas de ejercicio y escriben los resultados en esta carpeta.

### 3.3 · Versiones exactas y semillas

| Elemento | Versión / valor |
|---|---|
| Python | **3.12.4** |
| TensorFlow | **2.21.0** (CPU; en esta máquina Windows no hay GPU disponible) |
| Keras | **3.15.1** |
| scikit-learn | **1.9.1** |
| NumPy | **2.0.0** |
| pandas | **2.2.2** |
| matplotlib | **3.9.0** |
| Ejecución de los cuadernos | `nbclient` 0.11.0 sobre `ipykernel` 7.4.0 |
| Semilla de la partición y del boosting | **42** (`random_state`) |
| Semillas del MLP | **1, 2 y 3** (`keras.utils.set_random_seed`) |
| Ruta exacta de los datos | `Solucion_010/data/reservas_turisdata.csv` (alternativa: `datos/`, o descarga automática) |
| Semilla del *bootstrap* | **42** (`np.random.default_rng(42)`, 300 remuestreos) |

---

## 4 · Qué contiene el cuaderno, sección a sección

| Sección | Contenido | Paso del reto |
|---|---|---|
| 1 | Datos, tabla descriptiva y **una única partición** 64/16/20 estratificada, con comprobación de que no hay fuga en el escalado | 1 |
| 2 | `evaluar` (**ejercicio 1**): las cuatro métricas y el mismo umbral para todos | 1 |
| 3 | Boosting de referencia, con su tiempo de entrenamiento y de inferencia | 1 |
| 4 | El MLP (4 417 pesos) entrenado con 3 semillas (**ejercicio 2**) | 2 |
| 4.1 | **4 variantes**, un solo ajuste cada una, elegidas **solo con la validación** y regla de decisión escrita antes | 3 |
| 5 y 5.1 | Curvas de aprendizaje, `diagnostico` (**ejercicio 3**) y la **frase de diagnóstico** generada con las cifras | 4 |
| 6 | Veredicto en la prueba (**una sola vez**), *bootstrap* (**ejercicio 4**) | 5 |
| 6.1 | Coste: entrenamiento, inferencia, tamaño, piezas a mantener y explicabilidad | 5 |
| 6.2 | Extra: guardado en `mlp_final.keras` y **recarga comprobada** (`np.allclose`) | 5 |
| 6.3 | IA responsable **medida**: umbral de decisión y AUC por canal y país (sobre validación) | 5 |
| 7 | Extra: **regresión** del precio por noche con el mismo rigor (3 modelos, 3 semillas, *bootstrap*) | 5 |
| 8–10 | Tabla para el informe, preguntas de reflexión respondidas y resumen | 6 |

**Las cuatro comprobaciones automáticas del esqueleto oficial pasan:**
`evaluar` (AUC 0,75 y exactitud 0,5 en la prueba mínima), `aucs_mlp_val` (3 valores, media entre 0,6 y 0,85),
`diagnostico` (los dos historiales de juguete) y `hay_diferencia` / `mejor_modelo` (coherentes entre sí).

---

## 5 · Las prácticas del sprint

Los seis cuadernos están resueltos **y ejecutados**: **25 ejercicios + 3 mini-retos** con su `✔`, sin ningún
fallo de comprobación. El acta completa (qué se escribió en cada hueco, qué dice el solucionario y qué ha
salido) está en [`practicas/RESULTADOS_practicas.md`](practicas/RESULTADOS_practicas.md).

| Cuaderno | Ejercicios | Mini-retos | Errores |
|---|---|---|---|
| `S10_01_red_desde_cero_en_clase.ipynb` | 3 | — | 0 |
| `S10_02_mlp_keras_en_clase.ipynb` | 3 | — | 0 |
| `S10_03_regularizacion_en_clase.ipynb` | 3 | — | 0 |
| `S10_01_red_desde_cero.ipynb` (casa) | 4 | 1 | 0 |
| `S10_02_mlp_keras.ipynb` (casa) | 5 | 1 | 0 |
| `S10_03_regularizacion.ipynb` (casa) | 4 | 1 | 0 |

Resultados destacados que luego se usan en el informe: la red **no** gana a la regresión logística en
cancelaciones (0,726 frente a 0,746) y **sí** mejora mucho a predecir siempre la media en precio (11,81 € frente
a 25,52 €), pero el boosting vuelve a ganar en el reto.

---

## 6 · Uso de la IA (declaración)

- **Dónde se ha usado.** Para entender conceptos, revisar la claridad del informe y del README y preparar
  código repetitivo (bucles de variantes, *bootstrap*). Resumen completo en la **sección 17** del informe.
- **Qué se ha comprobado a mano.** Todo se ha ejecutado de arriba abajo; las cifras del informe salen de la
  salida real del cuaderno, no de una respuesta de la IA; las soluciones de las prácticas se contrastaron una a
  una con `Solucionario_en_clase.md` y `Solucionario_para_casa.md`, y los cuatro `assert` del reto pasan.
- **Un fallo de la IA que se detectó.** En la variante de regresión, el texto que interpretaba el *bootstrap*
  estaba con **el signo invertido** (decía «la red se equivoca menos» cuando el MAE decía lo contrario). Se
  detectó comparando la frase con los MAE absolutos de la tabla, se corrigió la condición y se añadió al
  cuaderno una línea que explica el signo. La IA puede explicar con mucha seguridad algo que está mal: hay que
  comprobarlo siempre contra los números.
- **No se ha compartido** ningún dato personal ni ninguna clave: los datos del curso son sintéticos.

---

## 7 · Lista de comprobación antes de dar el sprint por cerrado

- [x] Cuaderno ejecutable de principio a fin (*Reiniciar y ejecutar todo*), **33 celdas de código, 0 errores**
- [x] Semillas fijas (42 y 1, 2, 3) y **una sola partición** (3 840 / 960 / 1 200)
- [x] Escalador ajustado **solo** con el entrenamiento (media 0,000 en entrenamiento; ≠ 0 en validación)
- [x] Referencia (boosting) y MLP medidos con **las mismas métricas**
- [x] **La prueba se usa una sola vez** (sección 6); el umbral y la equidad se miden en **validación**
- [x] 2–3 variantes elegidas **solo con la validación**, con su tabla y su regla de decisión escrita antes
- [x] Comparación con **incertidumbre**: media ± desviación entre semillas **y** *bootstrap* del AUC y del MAE
- [x] Curvas de aprendizaje (`curvas_aprendizaje.png`) y **frase de diagnóstico** explícita
- [x] Coste documentado: tiempo de entrenamiento (×19), inferencia (×37), complejidad y explicabilidad
- [x] Modelo guardado (`mlp_final.keras`) y **recargado con las mismas predicciones**
- [x] Variante de regresión (precio por noche) con el mismo rigor
- [x] Informe con recomendación concreta, dos riesgos de IA responsable **con su medida aplicada**, límites y
      «cuándo cambiaría la recomendación»
- [x] Sección «Revisión con la rúbrica» rellena en el informe, firmada por quien **no** escribió esa parte
- [x] Una hoja de autoevaluación y coevaluación **por persona**
- [x] Datos oficiales (`reservas_turisdata.csv`) sin modificar, en `data/`
- [x] Todos los resultados dentro de `Solucion_010/`

---

## 8 · Estructura de la carpeta

```text
Solucion_010/
├── README.md                        ← este documento
├── reto_vale_la_pena.ipynb          ← cuaderno del reto, ejecutado
├── informe_comparativo.md           ← informe comparativo + revisión con la rúbrica
├── autoevaluacion_Nauzet.md
├── autoevaluacion_Juanjo.md
├── curvas_aprendizaje.png
├── mlp_final.keras
├── data/
│   └── reservas_turisdata.csv       ← datos oficiales, sin modificar
├── practicas/
│   ├── RESULTADOS_practicas.md      ← acta de los 25 ejercicios y 3 mini-retos
│   ├── S10_01_red_desde_cero_en_clase.ipynb
│   ├── S10_02_mlp_keras_en_clase.ipynb
│   ├── S10_03_regularizacion_en_clase.ipynb
│   ├── S10_01_red_desde_cero.ipynb
│   ├── S10_02_mlp_keras.ipynb
│   └── S10_03_regularizacion.ipynb
├── resultados/
│   ├── tabla_comparativa.csv        ← AUC/AP/F1/exactitud/tiempo/parámetros
│   ├── variantes_validacion.csv     ← las 5 recetas comparadas con la validación
│   ├── diagnostico_sobreajuste.csv  ← épocas, mejor época, brecha y diagnóstico
│   ├── tabla_regresion.csv          ← MAE y RMSE en la prueba
│   └── coste.csv                    ← tabla de coste de los dos enfoques
└── herramientas/
    ├── generar_cuaderno_reto.py
    ├── ejecutar_cuaderno_reto.py
    ├── construir_cuaderno_practicas.py
    └── verificar_practicas.py
```
