# Autoevaluación y coevaluación · «Duelo de modelos» · Juanjo

**Alumno:** Juanjo · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Sprint:** S08 · **Fecha:** 12/11/2026

> Hoja **individual** de autoevaluación y coevaluación, cumplimentada sobre la plantilla oficial del sprint.
> La parte técnica del reto se ha hecho **en equipo** (EQUIPO AZUL): esta hoja recoge la valoración de Juanjo sobre el
> trabajo **conjunto**, sin atribuir tareas técnicas a ninguna de las dos personas.
>
> **Nota de honestidad:** las reflexiones personales del apartado 1 se han redactado a partir del desarrollo real del
> trabajo (lo que se hizo, lo que costó y lo que se comprobó), como **propuesta fundamentada**. Cada integrante la
> confirma o la ajusta con sus propias palabras antes de subir su hoja.

---

## 1. Autoevaluación

**Nombre:** Juanjo

**Repaso rápido** (las mismas preguntas de «Antes de entregar» del reto en una página):

| Pregunta | Mi respuesta |
|---|---|
| ¿El leaderboard tiene ≥ 6 modelos de al menos 4 familias? | **Sí.** 8 modelos de 6 familias (referencia, lineal, árbol, bagging, boosting, SVM) |
| ¿Hay búsqueda de hiperparámetros con CV sobre train para al menos dos familias? | **Sí.** `GridSearchCV` en el bosque (8 combinaciones) y `RandomizedSearchCV` en LightGBM (20), las dos con `cv` de 5 folds y `.fit(X_train, y_train)` |
| ¿El campeón se justifica con los tres criterios y se probó la sensibilidad de los pesos? | **Sí.** Campeón por `puntuacion_global` con pesos 50/30/20 (puntuación global ≈ 0,92); 7 escenarios de sensibilidad más un barrido fino: la frontera está en ≈ 32–33 % de explicabilidad |
| ¿El AUC de test se calculó una sola vez, solo para el campeón? | **Sí**, en la ejecución de entrega: una única llamada a `roc_auc_score(y_test, …)` y `auc_test` solo en la fila de `logistica` (0,7623). El cuaderno se ejecutó 8 veces durante el trabajo; lo contamos y lo razonamos en el apartado 9 del README y en la sección 9.1 del cuaderno |
| ¿La model card está completa (usos, datos, métricas, limitaciones, IA responsable, mantenimiento)? | **Sí.** Los 10 apartados, con los pesos, la puntuación global, la sensibilidad, los *odds ratio*, los riesgos medidos y el plan de mantenimiento con umbrales |
| ¿El cuaderno se ejecuta entero y el README tiene versiones? | **Sí.** Ejecutado de principio a fin (54 celdas, 0 errores, 1,4 min en local) y el README lleva las versiones exactas (scikit-learn 1.9.1, lightgbm 4.7.0…) |
| ¿Está subido a Git, con autoevaluación y coevaluación? | **A medias.** La entrega está completa y es autónoma en la carpeta `Solucion/` (con los datos dentro); la subida a `sprint-08/` desde las dos cuentas de GitHub es el último paso manual, que se hace al entregar |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | 8 modelos de 6 familias medidos igual, dos búsquedas con CV solo sobre train, sensibilidad con 7 escenarios y barrido fino, `auc_test` en una sola fila, y además comparación con 5 semillas, importancia de variables coherente con los *odds ratio* y una verificación independiente con el campeón congelado | Ya está en el nivel extra; aun así, repetir las búsquedas con más combinaciones para descartar que quede margen escondido |
| Reproducibilidad | **4** | La entrega es autónoma (los datos viajan dentro de `Solucion/`), el README da versiones exactas, las tres semillas, el orden de ejecución, el tiempo y los ficheros que salen: otra persona obtiene el mismo leaderboard y el mismo campeón | Subir los ficheros desde las dos cuentas y anotar el enlace de los *commits* en el README |
| Análisis y comunicación al cliente | **4** | La *model card* explica por qué gana la logística **y por qué no gana cada rival**, qué pasa si cambian los pesos y qué variables pesan más, con una frase en lenguaje de hotel | Traducir el AUC y el umbral 0,25 a euros por cancelación evitada / falsa alarma |
| IA responsable | **4** | Mide el riesgo del país de origen (importancia 0,0010) y el sesgo por canal (89,8 % de avisos en web intermediaria frente a 55,5 % en directo), declara el uso de IA y fija umbrales de reentrenamiento con responsable | Medir el efecto real de llamar al cliente, porque la llamada cambia su comportamiento |

- **Lo que más me costó fue entender por qué el modelo más sencillo gana el duelo, porque la intuición dice que un
  bosque de 200 árboles tiene que ser mejor que una regresión logística.** Al mirar la tabla con calma se ve que el AUC
  de los cuatro primeros está prácticamente empatado (entre 0,735 y 0,755) y que la diferencia real no está en el
  acierto, sino en lo demás: la logística ocupa 4,1 KB frente a 11 846,9 KB del bosque, predice unas ocho veces más
  rápido y se puede explicar con una tabla de *odds ratio*. Nos costó también lo suyo entender que una mejora de 0,002
  de AUC **no es una mejora** cuando la desviación entre folds es ± 0,014. Lo aprendido: en un problema tabular con
  relaciones casi aditivas, los árboles y el *boosting* no aportan una precisión que compense su coste y su opacidad, y
  **eso hay que demostrarlo con números, no con opiniones**.

- **He usado IA para repasar el significado de cada hiperparámetro, la diferencia entre *bagging* y *boosting* y la
  claridad de los documentos, y lo que he comprobado a mano ha sido la ejecución completa y todas las reglas del
  reto.** La IA sirvió de **apoyo** para entender qué pasa si se sube o se baja un hiperparámetro, para repasar que el
  *bagging* son árboles en paralelo que votan y el *boosting* árboles en cadena que corrigen errores, y para revisar que
  la *model card* y el README se entendieran sin saber programar. A mano comprobamos: ejecutar el cuaderno entero y ver
  que no da errores; que las búsquedas de hiperparámetros se ajustan solo con `X_train`; que el test se consulta en una
  única llamada y se apunta en una sola fila del CSV; que los pesos suman 100 %; y que todas las cifras de los
  documentos coinciden con lo que imprime el cuaderno. También **corregimos** al asistente cuando mezclaba el AUC de
  validación con el de test, y **descartamos** su propuesta de probar varios modelos en el test para quedarnos con el
  mejor, porque sería hacer trampa. Todo lo que usamos es de dominio público o sintético: ni datos personales ni claves.

---

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** EQUIPO AZUL — **revisión interna cruzada** (lo redactado por Juanjo lo
revisó Nauzet y al revés) · **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_S08.ipynb` | **✔** | Se ejecuta entero y está explicado sección a sección (objetivo, explicación, código, resultado, interpretación), con el protocolo de evaluación documentado |
| `leaderboard_S08.csv` | **✔** | 8 modelos de 6 familias; `auc_test` solo en la fila del campeón |
| `model_card.md` | **✔** | Diez apartados con cifras propias; se entiende sin saber programar |
| `README.md` | **✔** | Qué se entrega, cómo se reproduce, versiones, semillas, uso de IA y revisión con la rúbrica |
| `datos/reservas_turisdata.csv` | **✔** | Incluido: la entrega funciona sin carpetas externas |
| Autoevaluaciones (una por persona) | **✔** | Dos hojas, una por integrante |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Todo lo del nivel estándar, más semillas, importancia de variables y verificación independiente |
| Reproducibilidad | **4** | Se reproduce con el README sobre una carpeta autónoma, con las tres semillas y las versiones |
| Análisis y comunicación al cliente | **4** | Explica la decisión y el «depende de lo que valores» sin jerga |
| IA responsable | **4** | Riesgos concretos medidos y plan de mantenimiento con umbral y responsable |

- **Lo que está muy bien:** que el trabajo **no se queda en el AUC**. La decisión se justifica con los tres criterios y se
  demuestra que el modelo más simple gana porque **no sacrifica ninguno**; además, la sensibilidad de los pesos y las
  cinco semillas dejan claro qué parte es resultado sólido y qué parte es ruido.
- **Lo que yo cambiaría, y por qué:** pondría el **coste en euros** en la *model card* (y no solo en KB y milisegundos),
  porque es lo que entiende quien paga; y repetiría el duelo con los datos de **un año completo**, para comprobar que la
  estacionalidad no se come el modelo.

### Coevaluación de otro equipo (estructura oficial preparada)

**Trabajo revisado de (persona o equipo):** ____________ · **Revisado por (yo):** Juanjo

**Estado:** este apartado se cumplimenta **en la sesión de *review***, con el equipo o la persona que asigne el docente.
En el momento de redactar esta hoja **no tenemos la asignación**, así que no escribimos nombres ni resultados que no
conocemos: dejamos la estructura oficial lista para rellenarla en esos 10 minutos.

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| ____________ | ______ | ______ |
| ____________ | ______ | ______ |
| ____________ | ______ | ______ |

| Criterio | Puntuación (1–4) | Comentario breve |
|---|---|---|
| Corrección técnica | ______ | ______ |
| Reproducibilidad | ______ | ______ |
| Análisis y comunicación al cliente | ______ | ______ |
| IA responsable | ______ | ______ |

- **Lo que está muy bien:** ______
- **Lo que yo cambiaría, y por qué:** ______

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo cambiaría … porque …».
