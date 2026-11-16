# Sprint 10 · Entregable · EQUIPO AZUL (Nauzet y Juanjo)

**Reto:** «¿Vale la pena la red?» — *¿una red neuronal mejora al aprendizaje automático clásico y a qué precio?*  
**Curso:** IFCD107 · **Sprint:** S10 «Redes neuronales bien entrenadas» · **Equipo:** EQUIPO AZUL · **Integrantes:** Nauzet y Juanjo

**Respuesta en una frase:** *Recomendamos mantener el boosting de árboles: la red no lo mejora de forma demostrable (diferencia de AUC +0,007 con intervalo [−0,005 ; +0,019], que incluye el 0), tarda 19 veces más en entrenar y es mucho más difícil de explicar.* El razonamiento completo, con todas las cifras, está en [`informe_comparativo.md`](informe_comparativo.md).

---

## 1 · Qué se entrega

| Fichero | Qué es | Estado |
|---|---|---|
| [`reto_vale_la_pena.ipynb`](reto_vale_la_pena.ipynb) | **Cuaderno del reto**, ejecutado de principio a fin: ejercicios, variantes, diagnóstico, comparación con *bootstrap*, análisis del coste, guardado del modelo y variante de regresión | Ejecutado (33 celdas de código, 0 errores) |
| [`informe_comparativo.md`](informe_comparativo.md) | **Informe técnico comparativo** entre ML clásico y MLP, con recomendación, costes, riesgos, límites y revisión con la rúbrica | Completo |
| [`autoevaluacion_Nauzet.md`](autoevaluacion_Nauzet.md) | Autoevaluación y coevaluación de Nauzet | Completa |
| [`autoevaluacion_Juanjo.md`](autoevaluacion_Juanjo.md) | Autoevaluación y coevaluación de Juanjo | Completa |
| [`curvas_aprendizaje.png`](curvas_aprendizaje.png) | Curvas de aprendizaje del MLP elegido, generadas por el cuaderno | Generado |
| [`mlp_final.keras`](mlp_final.keras) | Modelo MLP final guardado y recargado en el cuaderno | Generado |
| [`data/reservas_turisdata.csv`](data/reservas_turisdata.csv) | Datos oficiales del curso (6000 reservas sintéticas), sin modificar | Copia del original |

**No se ha modificado ningún fichero del repositorio original del curso.** Los archivos incluidos son el trabajo del equipo o una copia sin cambios de los datos oficiales.

---

## 2 · Quién hizo qué

El trabajo es conjunto: los dos integrantes han participado en todas las actividades, decisiones y resultados. El reparto indica la tarea principal de cada uno, no la propiedad del trabajo.

| Integrante | Tareas principales |
|---|---|
| **Nauzet** | Cuaderno del reto: partición, ejercicios 1 y 2, experimento de variantes (sección 4.1) y diagnóstico de curvas (secciones 5 y 5.1). Revisión del informe con la rúbrica |
| **Juanjo** | Informe comparativo: coste, incertidumbre, riesgos de IA responsable, límites y recomendación. Variante de regresión (sección 7). Revisión del cuaderno con la rúbrica |
| **Ambos** | Lectura de la teoría y de la ficha del reto, decisiones metodológicas, interpretación de resultados, redacción de las autoevaluaciones y comprobaciones finales |

Todo lo que se entrega ha sido ejecutado y comprobado por el equipo. La revisión cruzada se recoge en la sección 18 del informe.

---

## 3 · Cómo reproducirlo

### 3.1 · Con Google Colab (la vía del curso, sin instalar nada)

1. Abrir `reto_vale_la_pena.ipynb` en Google Colab.
2. Seleccionar **Entorno de ejecución → Reiniciar y ejecutar todo**.
3. Esperar entre **4 y 8 minutos** en CPU. No hace falta GPU; el tiempo depende de la máquina.
4. Comprobar que aparecen estos valores. El formato exacto de las tablas de `pandas` puede cambiar, pero las métricas se mantienen al utilizar las mismas semillas:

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

Los tiempos pueden cambiar según la máquina y su carga. Las métricas se mantienen con las semillas fijadas. Se ha comprobado ejecutando el cuaderno dos veces: AUC, AP, F1 y exactitud dieron los mismos resultados; solo cambiaron los tiempos.

Si el cuaderno no encuentra el CSV, lo descarga automáticamente desde el repositorio del curso.

### 3.2 · Versiones y semillas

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
| Ruta de los datos | `data/reservas_turisdata.csv` (alternativa: descarga automática) |
| Semilla del *bootstrap* | **42** (`np.random.default_rng(42)`, 300 remuestreos) |

---

## 4 · Qué contiene el cuaderno, sección a sección

| Sección | Contenido | Paso del reto |
|---|---|---|
| 1 | Datos, tabla descriptiva y **una única partición** 64/16/20 estratificada, con comprobación de que no hay fuga en el escalado | 1 |
| 2 | `evaluar` (**ejercicio 1**): las cuatro métricas y el mismo umbral para todos | 1 |
| 3 | Boosting de referencia, con su tiempo de entrenamiento y de inferencia | 1 |
| 4 | El MLP (4 417 pesos) entrenado con 3 semillas (**ejercicio 2**) | 2 |
| 4.1 | **4 variantes**, un solo ajuste cada una, elegidas **solo con la validación** y con la regla de decisión definida previamente | 3 |
| 5 y 5.1 | Curvas de aprendizaje, `diagnostico` (**ejercicio 3**) y frase de diagnóstico generada con las cifras | 4 |
| 6 | Veredicto en la prueba (**una sola vez**) y *bootstrap* (**ejercicio 4**) | 5 |
| 6.1 | Coste: entrenamiento, inferencia, tamaño, mantenimiento y explicabilidad | 5 |
| 6.2 | Guardado en `mlp_final.keras` y **recarga comprobada** (`np.allclose`) | 5 |
| 6.3 | IA responsable: umbral de decisión y AUC por canal y país, medidos sobre validación | 5 |
| 7 | Variante de regresión del precio por noche: 3 modelos, 3 semillas y *bootstrap* | 5 |
| 8–10 | Tabla para el informe, preguntas de reflexión respondidas y resumen | 6 |

**Las comprobaciones automáticas del esqueleto oficial pasan:** `evaluar` (AUC 0,75 y exactitud 0,5 en la prueba mínima), `aucs_mlp_val` (3 valores, media entre 0,6 y 0,85), `diagnostico` (los dos historiales de juguete) y `hay_diferencia` / `mejor_modelo` (coherentes entre sí).

---

## 5 · Uso de la IA (declaración)

- **Dónde se ha usado.** Para entender conceptos, revisar la claridad del informe y del README y preparar código repetitivo, como bucles de variantes y *bootstrap*. El resumen completo está en la sección 17 del informe.
- **Qué se ha comprobado.** El cuaderno se ha ejecutado de principio a fin. Las cifras del informe proceden de la salida real del cuaderno, no de respuestas de la IA. También se han comprobado las funciones y los resultados.
- **Un fallo de la IA que se detectó.** En la variante de regresión, el texto que interpretaba el *bootstrap* tenía el signo invertido: decía «la red se equivoca menos» cuando el MAE indicaba lo contrario. Se detectó comparando la explicación con los MAE de la tabla, se corrigió la condición y se añadió al cuaderno una aclaración sobre el signo. La IA puede explicar con seguridad algo que está mal; por eso es necesario comprobar sus respuestas.
- **Privacidad.** No se ha compartido ningún dato personal ni ninguna clave. Los datos del curso son sintéticos.

---

## 6 · Lista de comprobación

- [x] Cuaderno ejecutable de principio a fin (*Reiniciar y ejecutar todo*): **33 celdas de código, 0 errores**.
- [x] Semillas fijas (42 y 1, 2, 3) y **una sola partición** (3 840 / 960 / 1 200).
- [x] Escalador ajustado **solo** con los datos de entrenamiento.
- [x] Referencia (boosting) y MLP medidos con las **mismas métricas**.
- [x] La prueba se utiliza una sola vez; el umbral y la equidad se miden en validación.
- [x] Variantes elegidas **solo con la validación**, con tabla y regla de decisión.
- [x] Comparación con incertidumbre: media y desviación entre semillas y *bootstrap* del AUC y del MAE.
- [x] Curvas de aprendizaje (`curvas_aprendizaje.png`) y frase de diagnóstico.
- [x] Coste documentado: tiempo de entrenamiento, inferencia, complejidad y explicabilidad.
- [x] Modelo guardado (`mlp_final.keras`) y recargado con las mismas predicciones.
- [x] Variante de regresión del precio por noche.
- [x] Informe con recomendación, riesgos de IA responsable, límites y condiciones que podrían cambiar la recomendación.
- [x] Revisión con la rúbrica incluida en el informe.
- [x] Una hoja de autoevaluación y coevaluación por integrante.
- [x] Datos oficiales (`reservas_turisdata.csv`) sin modificar.
- [x] Todos los archivos de la entrega dentro de `Solucion_010/`.

---

## 7 · Estructura de la carpeta

```text
Solucion_010/
├── README.md
├── reto_vale_la_pena.ipynb
├── informe_comparativo.md
├── autoevaluacion_Nauzet.md
├── autoevaluacion_Juanjo.md
├── curvas_aprendizaje.png
├── mlp_final.keras
└── data/
    └── reservas_turisdata.csv
```
