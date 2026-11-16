# Autoevaluación y coevaluación · «¿Vale la pena la red?»

**Sprint 10 · IFCD107 · EQUIPO AZUL** · Hoja personal de **Juanjo** · compañero de equipo: **Nauzet**

> Rellenada con la plantilla oficial `autoevaluacion_y_coevaluacion.md`. Se puntúa con la rúbrica del reto
> (`entrega_y_rubrica.md`), de 1 a 4.

---

## 1. Autoevaluación

**Nombre:** Juanjo
**Equipo:** EQUIPO AZUL (Nauzet y Juanjo) · **Reto:** ¿Vale la pena la red?

**Repaso rápido**

| Pregunta | Mi respuesta |
|---|---|
| ¿El cuaderno se ejecuta de arriba abajo, con semillas fijas? | **Sí.** Ejecutado de principio a fin en un kernel limpio (33 celdas de código, 0 errores), con `SEMILLA = 42` para la partición y 1, 2 y 3 para las tres redes. |
| ¿La partición es única y la prueba se usa una sola vez? | **Sí.** 3 840 / 960 / 1 200 con estratificación (0,459 en los tres montones). La prueba se mira solo en la sección 6, y el análisis de umbral y de equidad se hace sobre validación para no gastarla. |
| ¿Hay al menos un MLP y un modelo de árboles/boosting comparados con las mismas métricas? | **Sí.** Boosting (200 iteraciones, profundidad ≤ 4) y MLP de 4 417 pesos, medidos con la misma función y en la misma prueba: 0,738 frente a 0,745 de AUC. |
| ¿Hay curvas de aprendizaje y un diagnóstico explícito de sobreajuste? | **Sí.** Tres paneles (uno por semilla) en `curvas_aprendizaje.png` y una frase con cifras: mínimo de validación en la época 30 de 36, brecha final 0,011 → sin sobreajuste claro. |
| ¿La comparación tiene incertidumbre (varias semillas o bootstrap)? | **Sí.** 0,748 ± 0,001 entre semillas y *bootstrap* de 300 remuestreos: +0,007 con intervalo [−0,005 ; +0,019]. Como incluye el 0, el veredicto es «empate». |
| ¿El informe recomienda algo concreto, con coste y límites? | **Sí.** Recomendación en la primera frase, coste ×19 y ×37, seis limitaciones y el apartado «¿cuándo cambiaría la recomendación?». |
| ¿Hay al menos dos riesgos de IA responsable específicos? | **Sí, tres, con medida y efecto medido:** datos sintéticos, umbral/*overbooking* (F1 de 0,629 a 0,693 al bajar el umbral a 0,40, marcando el 56,9 % de las reservas) y grupos con pocos datos (AUC de 0,644 en `otros` frente a 0,819 en Nórdicos). |

**Me puntúo de 1 a 4 en cada criterio de la rúbrica**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | El cuaderno se ejecuta entero con semillas fijas, hay una sola partición, la prueba se usa una vez y las variantes se eligen solo con la validación; además el modelo guardado se recarga dando las mismas probabilidades. | Solo se puede mejorar con más datos o con validación cruzada, no arreglando código. |
| Reproducibilidad | **4** | El `README.md` indica versiones, semillas y la ruta exacta del CSV, y dos ejecuciones seguidas dan las mismas métricas (solo cambian los tiempos). | Dejar un registro automático (fecha, máquina y salida) de cada ejecución de referencia. |
| Análisis y comunicación al cliente | **4** | El informe empieza por la respuesta, da media ± desviación, dice que la diferencia es ruido, cuantifica el coste y explica el umbral en términos de dinero. | Poner precio al *overbooking* y a la habitación vacía para convertir el AUC en euros. |
| IA responsable | **4** | Aplicamos y medimos las medidas (umbral distinto y AUC por grupo) y contamos un fallo real de la IA: la interpretación del MAE con el signo invertido, que detectamos contra los números. | Repetir el desglose por grupo con datos reales, donde los grupos pequeños sí son representativos. |

- **Lo que más me costó fue** redactar la parte del **coste** sin exagerar ni quedarme corto, **porque** el tiempo
  de entrenamiento (8,6 s frente a 0,45 s) no es el coste que de verdad importa en un modelo que se reentrena
  cada noche: el coste real es de mantenimiento (TensorFlow, el preprocesado congelado, tres modelos) y de
  explicabilidad. Separar «lo que se mide» de «lo que se paga» fue lo más difícil del informe.
  Con la **variante de regresión** me pasó algo parecido: al leer la diferencia de MAE (−4,27 €) la primera
  versión del cuaderno decía lo contrario de lo que decían los números; lo vimos al comparar la frase con los
  MAE absolutos de la tabla y desde entonces el cuaderno explica el signo en una línea.
- **He usado IA para** ordenar el informe, revisar que no hubiera jerga sin explicar y comprobar la coherencia
  entre el cuaderno y las cifras escritas. **Lo que he comprobado a mano es** la ejecución completa del
  cuaderno, que los cuatro `assert` pasan, que cada cifra del informe aparece en una salida real, y el acta de
  las prácticas contra los dos solucionarios (`Solucionario_en_clase.md` y `Solucionario_para_casa.md`):
  25 ejercicios y 3 mini-retos, todos correctos.

---

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** Nauzet (cuaderno `reto_vale_la_pena.ipynb` y experimento de variantes)
**Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?**

| Entregable | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_vale_la_pena.ipynb` (secciones 1 a 6) | **✔** | Partición única, ejercicios 1 a 4 en verde, prueba usada una sola vez y la comprobación de que el escalador no ha visto la validación (media 0,000 en entrenamiento y ≠ 0 en validación). |
| Experimento de variantes (sección 4.1) | **✔** | Cuatro variantes, un solo ajuste cada una, tres semillas cada vez y una regla de decisión escrita **antes** de ver los resultados: se entiende el porqué de la elegida. |
| Curvas y diagnóstico (secciones 5 y 5.1) | **✔** | Las tres semillas con su mejor época marcada y una frase de diagnóstico construida con las cifras, no copiada de la teoría. |
| Guardado y recarga del modelo (sección 6.2) | **✔** | `mlp_final.keras` se recarga y da exactamente las mismas probabilidades; además compara el modelo suelto con el *ensemble* (0,745 los dos). |
| `README.md` y `informe_comparativo.md` | **✔** | Coherentes entre sí: las cifras del README y del informe son las mismas que salen al ejecutar. |

**Puntuación (1–4) de quien revisa**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Reiniciar y ejecutar todo funciona sin errores y las comprobaciones automáticas pasan; no hay nada mirado antes de tiempo. |
| Reproducibilidad | **4** | Las métricas coinciden entre ejecuciones y el README describe el proceso completo sin pasos implícitos. |
| Análisis y comunicación al cliente | **4** | Las curvas están comentadas con una frase que se entiende y la tabla de variantes admite que las diferencias son mínimas. |
| IA responsable | **4** | El umbral y el desglose por canal y país se miden sobre validación, sin gastar la prueba, y se explica el porqué. |

- **Lo que está muy bien:** la **honestidad del experimento de variantes**. Era fácil presentar el +0,004 de la
  variante V3 como «la red mejora», y el cuaderno, en cambio, deja escrito que las cinco recetas están dentro
  del ruido y que la mejora no es demostrable. Eso es lo que hace creíble el resto del informe.
- **Lo que yo cambiaría, y por qué:** añadiría una comprobación con **validación cruzada de 5 particiones** al
  experimento de variantes, porque con una sola partición de 960 reservas el error de muestreo (±0,01) es mayor
  que la diferencia que intentamos medir (0,004). Lo dejamos como «lo primero que mejoraríamos» en el informe.
