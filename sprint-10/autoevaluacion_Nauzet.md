# Autoevaluación y coevaluación · «¿Vale la pena la red?»

**Sprint 10 · IFCD107 · EQUIPO AZUL** · Hoja personal de **Nauzet** · compañero de equipo: **Juanjo**

> Rellenada con la plantilla oficial `autoevaluacion_y_coevaluacion.md`. Se puntúa con la rúbrica del reto
> (`entrega_y_rubrica.md`), de 1 a 4.

---

## 1. Autoevaluación

**Nombre:** Nauzet
**Equipo:** EQUIPO AZUL (Nauzet y Juanjo) · **Reto:** ¿Vale la pena la red?

**Repaso rápido**

| Pregunta | Mi respuesta |
|---|---|
| ¿El cuaderno se ejecuta de arriba abajo, con semillas fijas? | **Sí.** *Reiniciar y ejecutar todo* en un kernel limpio: 33 celdas de código y 0 errores. Semillas fijas: `SEMILLA = 42` (partición y boosting) y 1, 2 y 3 para el MLP. |
| ¿La partición es única y la prueba se usa una sola vez? | **Sí.** 3 840 / 960 / 1 200 reservas (64 / 16 / 20 %), estratificada (0,459 de cancelación en los tres montones) y no se cambia nunca. La prueba se usa solo en la sección 6; el umbral y la equidad se miden en validación. |
| ¿Hay al menos un MLP y un modelo de árboles/boosting comparados con las mismas métricas? | **Sí.** `HistGradientBoostingClassifier` (200 iteraciones, profundidad ≤ 4) y un MLP de 4 417 pesos, los dos medidos con la misma función `evaluar`: AUC, AP, F1 y exactitud. |
| ¿Hay curvas de aprendizaje y un diagnóstico explícito de sobreajuste? | **Sí.** `curvas_aprendizaje.png` con las tres semillas y la frase de diagnóstico generada con las cifras: mínimo de validación en la época 30 de 36 y brecha final de 0,011 → «sin sobreajuste claro». |
| ¿La comparación tiene incertidumbre (varias semillas o bootstrap)? | **Sí, las dos cosas.** AUC de validación del MLP 0,748 ± 0,001 (3 semillas) y *bootstrap* de 300 remuestreos sobre la prueba: +0,007 con intervalo [−0,005 ; +0,019]. |
| ¿El informe recomienda algo concreto, con coste y límites? | **Sí.** «Recomendamos mantener el boosting…» en la primera línea, con ×19 de tiempo de entrenamiento, ×37 de inferencia, explicabilidad, límites y «cuándo cambiaría la recomendación». |
| ¿Hay al menos dos riesgos de IA responsable específicos? | **Sí, tres, cada uno con su medida aplicada:** datos sintéticos, umbral/*overbooking* (medido: F1 de 0,629 a 0,693 al bajar el umbral a 0,40) y grupos con pocos datos (AUC por canal y país). |

**Me puntúo de 1 a 4 en cada criterio de la rúbrica**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | El cuaderno se ejecuta entero sin errores, la prueba se usa una sola vez, el escalador se ajusta solo con el entrenamiento y las cinco recetas del MLP se comparan con la validación, no con la prueba. | Nada que subir en este criterio; lo que falta es *más datos*, no más corrección. |
| Reproducibilidad | **4** | Otra persona abre el cuaderno y pulsa *Reiniciar y ejecutar todo*: obtiene 0,738 y 0,745 con intervalo [−0,005 ; +0,019], y el `README.md` da versiones, semillas y la ruta exacta del CSV. | Automatizar la ejecución en un *runner* para que quede registrada la fecha de cada ejecución. |
| Análisis y comunicación al cliente | **4** | El informe responde «¿vale la pena?» con media ± desviación, dice que la diferencia **es ruido** porque el intervalo incluye el 0, y añade coste, límites y el umbral como decisión de negocio. | Traducir el AUC a euros con el coste real del *overbooking*, que es el dato que el cliente sí entiende. |
| IA responsable | **4** | Dos riesgos del caso con la medida **aplicada y medida** (umbral y equidad por grupo) y un fallo real de la IA detectado (signo invertido al leer el MAE) y corregido en el cuaderno. | Repetir el desglose por grupo con los datos reales del hotel, donde los grupos pequeños importan de verdad. |

- **Lo que más me costó fue** decidir si la variante V3 (`l2=0,01`) era de verdad mejor que la base, **porque**
  la mejora era de +0,004 de AUC y la desviación entre semillas era de ±0,001: por la regla del reto cuenta
  como mejora, pero el error de muestreo de 960 reservas de validación es del orden de ±0,01. Lo resolvimos
  dejando la regla de decisión escrita **antes** de ver los resultados, eligiendo V3 y explicando en el informe
  que, honestamente, **el experimento no distingue las cinco recetas**. Un «no lo sabemos» bien argumentado nos
  pareció mejor que vender una mejora de 4 milésimas.
- **He usado IA para** entender conceptos (sobre todo la diferencia entre «sobreajuste» y «ruido de muestreo»),
  revisar la claridad del cuaderno y del README y preparar código repetitivo (el bucle de variantes y el
  *bootstrap*). **Lo que he comprobado a mano es** que todo se ejecuta de arriba abajo sin errores, que las
  cifras del informe salen de la salida real del cuaderno y no de la respuesta de la IA, y que los cuatro
  `assert` del reto pasan. El fallo que detectamos (la interpretación del MAE con el signo invertido en la
  variante de regresión) salió justo de comprobar la frase de la IA contra los números de la tabla.

---

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** Juanjo (informe comparativo `informe_comparativo.md`)
**Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?**

| Entregable | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_vale_la_pena.ipynb` | **✔** | Los cuatro ejercicios pasan sus comprobaciones y las cifras coinciden con las del informe (0,738 / 0,745, IC [−0,005 ; +0,019], MAE 6,89 € / 11,16 €). |
| `informe_comparativo.md` | **✔** | La recomendación está en la primera línea y se entiende sin saber de redes; las tablas llevan media ± desviación y el coste está cuantificado. |
| `README.md` | **✔** | Se puede repetir la entrega solo con el README: versiones, semillas, ruta del CSV y las cifras que hay que obtener. |
| `curvas_aprendizaje.png` + `mlp_final.keras` | **✔** | La imagen tiene las tres semillas con sus dos curvas y la mejor época marcada; el modelo recargado da el mismo AUC (0,745). |
| Autoevaluaciones (una por persona) | **✔** | Están las dos hojas y cada una incluye su coevaluación dentro del mismo fichero. |

**Puntuación (1–4) de quien revisa**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Ejecutado en pestaña nueva: 0 errores, una sola partición, la prueba usada una vez y el escalador ajustado solo con el entrenamiento. |
| Reproducibilidad | **4** | Dos ejecuciones seguidas dan las mismas métricas; el README no deja ningún paso implícito. |
| Análisis y comunicación al cliente | **4** | Responde «¿vale la pena?» con cifras, reconoce el empate y explica el umbral como decisión de negocio. |
| IA responsable | **4** | Tres riesgos concretos del caso con su medida aplicada, y declara qué se pidió a la IA y qué se comprobó a mano. |

- **Lo que está muy bien:** que el informe **no** defienda la red por ser más moderna. Dice «empate» donde el
  intervalo incluye el 0, y además muestra que en el precio el boosting gana con claridad. Ese «no compensa»
  bien argumentado es la respuesta que pedía el cliente.
- **Lo que yo cambiaría, y por qué:** añadiría al informe una frase que traduzca el AUC a dinero (cuántas
  cancelaciones se detectan de más o de menos y qué cuesta cada una), porque es lo único que hoy obliga al
  directivo a interpretar una métrica técnica. Lo dejamos anotado como «lo primero que mejoraríamos».
