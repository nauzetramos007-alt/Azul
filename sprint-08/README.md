# Sprint 8 · Reto «Duelo de modelos» · EQUIPO AZUL

**EQUIPO AZUL · Nauzet y Juanjo** · Curso IFCD107 · Especialista en Inteligencia Artificial
Sprint S08 · *Árboles de decisión, ensembles y SVM* · Proyecto **TurisData Canarias**

---

## 1 · Identificación del proyecto y del equipo

- **Proyecto:** TurisData Canarias — predicción de **cancelaciones de reservas** (variable `cancelada`).
- **Reto:** «Duelo de modelos». La pregunta del cliente no es *«¿se puede predecir?»* (eso era el Sprint 7) sino
  **«¿qué modelo ponemos en producción?»**.
- **Equipo:** **EQUIPO AZUL · Nauzet y Juanjo**. Todo el trabajo —análisis, desarrollo, entrenamiento, evaluación,
  interpretación de resultados y elaboración de los documentos— se ha realizado **conjuntamente** por los dos
  integrantes, con **revisión cruzada** entre ambos.
- **Nivel alcanzado:** 🟡 **estándar** completo + apartados 🔴 **extra** (importancia de variables, incertidumbre con
  varias semillas, rendimiento por subgrupos y plan de mantenimiento con umbrales).

## 2 · Objetivo del Sprint S08

Comparar **familias de modelos distintas** (árboles, bosques, *boosting* y SVM) con **las mismas reglas** —mismos datos
de entrenamiento, mismos *folds*, misma métrica y mismo procedimiento de medición— y elegir un **campeón con
argumentos**, ponderando tres criterios: **rendimiento, explicabilidad y coste**. La idea central: **el modelo más
preciso no siempre es el mejor**; uno un poco peor que se entiende y se mantiene fácil puede ser la mejor decisión.

**Regla de oro respetada:** el conjunto de **test** se usa **una sola vez por evaluación y solo con el campeón**. En el
apartado 9 explicamos con transparencia el protocolo completo, incluidas las ejecuciones de desarrollo.

## 3 · Los modelos comparados (8 modelos, 6 familias)

| Modelo | Familia | Qué es | Explicabilidad (1–5) |
|---|---|---|---|
| `baseline` | `referencia` | `DummyClassifier(strategy="prior")`: predice siempre la tasa media | 5 |
| `logistica` | `lineal` | Regresión logística (`max_iter=1000`), variables escaladas | 4 |
| `arbol_podado` | `arbol` | Árbol de decisión podado con `min_samples_leaf=80` | 5 |
| `random_forest` | `ensemble_bagging` | Bosque de 200 árboles que votan (*bagging*) | 2 |
| `lightgbm` | `ensemble_boosting` | *Boosting*: árboles pequeños en cadena que corrigen errores | 2 |
| `svm_rbf` | `svm` | Máquina de vectores de soporte con kernel RBF | 1 |
| `random_forest_ajustado` | `ensemble_bagging` | Bosque optimizado con **`GridSearchCV`** (rejilla de 8 combinaciones) | 2 |
| `lightgbm_ajustado` | `ensemble_boosting` | LightGBM optimizado con **`RandomizedSearchCV`** (20 combinaciones) | 2 |

Las **dos búsquedas de hiperparámetros** (bosque y *boosting*) se hicieron con **validación cruzada de 5 folds y solo
con `X_train`**; la rejilla del bosque tardó ≈ 16 s y la búsqueda aleatoria de LightGBM ≈ 14 s (muy por debajo del
límite de 5 minutos por búsqueda). Los dos mejores modelos se añadieron al *leaderboard*. **`X_test` no aparece en
ninguna búsqueda.**

## 4 · Archivos que contiene la entrega

Todo lo necesario está dentro de `Solucion/`. **La entrega es autónoma: no depende de ninguna carpeta externa.**

```
Solucion/
├── reto_S08.ipynb                      ← el cuaderno, ejecutado de arriba abajo
├── leaderboard_S08.csv                 ← la tabla comparativa (lo genera el cuaderno)
├── model_card.md                       ← la ficha del modelo campeón (10 apartados)
├── README.md                           ← este fichero
├── autoevaluacion_Nauzet.md            ← hoja individual de Nauzet
├── autoevaluacion_Juanjo.md            ← hoja individual de Juanjo
└── datos/
    └── reservas_turisdata.csv          ← el conjunto oficial (sintético) del curso
```

| Archivo | Qué es | ¿Cómo se hizo? |
|---|---|---|
| `reto_S08.ipynb` | El cuaderno del reto, **ejecutado de arriba abajo** (`Reiniciar y ejecutar todo`) | Parte de la plantilla oficial `S08_06`: se rellenaron los huecos `TODO`, se añadieron las búsquedas, la sensibilidad, los extras y la verificación final. **La celda de herramientas no se modificó** |
| `leaderboard_S08.csv` | La tabla comparativa de los 8 modelos | **Lo genera el cuaderno** con `registrar(...)` y `actualizar_test(...)`. No se ha escrito a mano |
| `model_card.md` | La ficha del modelo campeón (10 apartados) | A partir de `model_card_plantilla.md`, con las cifras del cuaderno |
| `README.md` | Este fichero | — |
| `autoevaluacion_Nauzet.md` | Autoevaluación y coevaluación de Nauzet | A partir de la plantilla oficial |
| `autoevaluacion_Juanjo.md` | Autoevaluación y coevaluación de Juanjo | A partir de la plantilla oficial |
| `datos/reservas_turisdata.csv` | Los datos del reto | **Idéntico byte a byte** al oficial del repositorio del curso (SHA256 `1fc331febfacdec07b75ef4de7e6256ed5a5f0ce40cc7d1276ae9d90b90bc3bb`) |

## 5 · Cómo abrir y ejecutar el cuaderno

1. **Descargar la carpeta `Solucion` completa** (con `datos/` dentro). El cuaderno y los datos deben estar juntos: el
   cuaderno busca el CSV primero en su propia carpeta (`datos/reservas_turisdata.csv`) y solo lo descargaría del
   repositorio del curso si no lo encontrara.
2. Abrir [Google Colab](https://colab.research.google.com/) → **Archivo → Subir cuaderno** → subir `reto_S08.ipynb`
   (o bien abrirlo con Jupyter Notebook / JupyterLab en local, con la carpeta `datos/` al lado).
3. **Entorno de ejecución → Reiniciar y ejecutar todo** y confirmar.
4. Tiempo: **≈ 1,5 minutos** en un portátil de prueba (Windows, Python 3.12, sin GPU) y **2–4 minutos** en Colab.
5. **Orden de ejecución:** estrictamente de arriba abajo. Las secciones son correlativas y muchas dependen de las
   anteriores (`df`, `X_train`, `cv`, `lb`, `catalogo`, `campeon`). No se salta ninguna celda.
6. Al terminar, en el panel de archivos aparece **`leaderboard_S08.csv`**. Descargarlo (Colab borra los ficheros al
   cerrar la sesión).

**Resultado esperado:** el mismo *leaderboard* y el mismo campeón: **`logistica`**, AUC en validación cruzada
**0,7546**, **AUC en test 0,7623** y **AUC 0,7673** en la verificación independiente. Los **tiempos** de ajuste y
predicción cambian de una máquina a otra (y con ellos la nota de coste y la puntuación global, unas centésimas); el
**AUC no cambia**, porque está fijado por las semillas.

## 6 · Librerías y versiones utilizadas

| Librería | Versión |
|---|---|
| Python | 3.12.4 |
| scikit-learn | 1.9.1 |
| lightgbm | 4.7.0 |
| pandas | 2.2.2 |
| numpy | 2.0.0 |
| scipy | 1.18.1 |
| matplotlib | 3.9.0 |
| seaborn | 0.13.2 |

`xgboost` **no se ha usado**: el reto admite un máximo de 8 modelos y con los dos optimizados ya se llega a 8. En Colab
las versiones pueden ser distintas: los AUC pueden variar en el último decimal y los tiempos cambian siempre.

## 7 · Semilla de reproducibilidad

- **`SEMILLA = 42`** → validación cruzada (`StratifiedKFold(5, shuffle=True)`), `random_state` de todos los modelos y de
  los dos buscadores, y la importancia por permutación.
- **`SEMILLA_TEST = 7`** → partición oficial train/test del reto (80 % / 20 %, estratificada). Es la partición **propia
  del reto**, distinta de la de las prácticas `S08_01`–`S08_05`.
- **`SEMILLA_CONFIRMACION = 2026`** → partición de la **verificación final independiente** (sección 9.1 del cuaderno).
  No sustituye ni altera la partición oficial.

Con estas semillas, **cualquier persona obtiene los mismos AUC** (los tiempos, no).

## 8 · Resumen de resultados y modelo campeón

**Pesos acordados con la voz del cliente:** **rendimiento 50 % · explicabilidad 30 % · coste 20 %** (suman 100 %).

> *Por qué:* el rendimiento manda porque sin precisión el aviso no sirve; la explicabilidad pesa mucho porque es lo que
> hace **usable** el modelo en un hotel sin equipo técnico (si recepción no entiende el aviso, no lo usa); el coste se
> queda en el 20 % porque los tres modelos buenos ya son baratos y la diferencia no cambia la factura.

| Puesto | Modelo | AUC CV | Explicabilidad | Puntuación global |
|---|---|---|---|---|
| **1** | **`logistica`** | **0,7546 ± 0,0136** | 4 | **≈ 0,92** |
| 2 | `arbol_podado` | 0,7194 ± 0,0095 | 5 | ≈ 0,91 |
| 3 | `lightgbm` | 0,7451 ± 0,0143 | 2 | ≈ 0,69 |
| 4 | `lightgbm_ajustado` | 0,7470 ± 0,0152 | 2 | ≈ 0,69 |
| 5 | `random_forest_ajustado` | 0,7435 ± 0,0129 | 2 | ≈ 0,61 |
| 6 | `random_forest` | 0,7373 ± 0,0119 | 2 | ≈ 0,55 |
| 7 | `baseline` | 0,5000 | 5 | 0,500 |
| 8 | `svm_rbf` | 0,7346 ± 0,0118 | 1 | ≈ 0,46 |

> Las notas de rendimiento y explicabilidad son estables; la de coste incluye tiempos de reloj, así que la puntuación
> global se mueve unas centésimas entre máquinas (por eso va redondeada). **El campeón no cambia.**

- **Campeón: `logistica`** — AUC de validación cruzada **0,7546 ± 0,0136**; **AUC de test 0,7623** (test oficial del
  reto, medido una sola vez en la ejecución de entrega y solo con el campeón); **AUC 0,7673** en la **verificación
  independiente** con el campeón congelado y otra partición.
- **Por qué:** es el que **mejor acierta** y, a la vez, el **más barato del grupo bueno** (4,1 KB, ~7 ms por 1000
  predicciones) y **muy explicable** (coeficientes y *odds ratio*). No sacrifica ningún criterio.
- **Por qué no gana el `lightgbm_ajustado`:** su ventaja de AUC (0,008) es **menor que la desviación entre folds**
  (± 0,015) —no es demostrable— y a cambio es caja negra y pesa 30 veces más.
- **Por qué no gana el `arbol_podado`:** es el más explicable (5), pero **pierde 0,035 de AUC**; con un 30 % de peso a la
  explicabilidad esa pérdida no se compensa. Queda **segundo a una centésima**.
- **Sensibilidad de los pesos:** el campeón **cambia** entre dos modelos. Si la explicabilidad sube al **35 % o más**, el
  campeón pasa a ser el **`arbol_podado`**. Ningún escenario razonable hace ganar a un modelo de caja negra.
- **Extras completados:** importancia de variables del campeón (*odds ratio* + permutación), incertidumbre con **5
  semillas**, rendimiento por **canal y país**, y **plan de mantenimiento con umbrales** de reentrenamiento.

Los detalles, cifras y justificaciones están en `model_card.md` y desarrollados paso a paso en `reto_S08.ipynb`.

## 9 · Protocolo de evaluación final y transparencia sobre las ejecuciones

Este apartado existe porque **el cuaderno se ha ejecutado completo 8 veces** (6 durante el desarrollo y 2 de cierre):
cada arreglo de redacción o de formato obliga a *Reiniciar y ejecutar todo*, de modo que el AUC de test del campeón se
ha recalculado en todas ellas. **Lo contamos en lugar de ocultarlo.**

**Por qué la estimación sigue siendo honesta.** Lo que contamina una evaluación no es *mirar* el test, sino **decidir**
con el test. Ninguna decisión del trabajo se tomó así:

| Decisión | ¿Se usó el test? | Con qué se decidió |
|---|---|---|
| Variables del modelo | **No** | Plantilla oficial; las excluidas se justifican por fuga de información |
| Hiperparámetros (bosque y LightGBM) | **No** | `GridSearchCV` / `RandomizedSearchCV` con 5 folds **sobre `X_train`** |
| Modelos del *leaderboard* | **No** | Criterio del enunciado (6 familias, máximo 8 modelos) |
| Pesos 50 / 30 / 20 | **No** | Acuerdo con la «voz del cliente» |
| Campeón | **No** | `puntuacion_global` con AUC de **validación cruzada sobre train** |
| `auc_test` | **Sí, una vez por ejecución** | Examen final del campeón **ya congelado** |

El valor ha sido **idéntico en las 8 ejecuciones: 0,7623**. Cambiarlo hubiera exigido cambiar una semilla o un modelo, y
no se hizo. Además, en el cuaderno hay **una única** llamada a `roc_auc_score(y_test, …)`, y la columna `auc_test` tiene
valor **en una sola fila** del CSV.

**Verificación final independiente (pre-declarada).** Para dar una segunda medida no expuesta a ninguna decisión, se fijó
**antes de mirar el resultado** este procedimiento (cuaderno, sección 9.1):

1. El campeón queda **congelado**: mismo algoritmo, hiperparámetros, preprocesado y pesos. **No se vuelve a elegir nada.**
2. Partición **nueva** de las 6000 reservas (80/20 estratificado) con la semilla **`SEMILLA_CONFIRMACION = 2026`**, no
   usada antes en el cuaderno. La partición oficial (`SEMILLA_TEST = 7`) **no se modifica**.
3. Se entrena **solo** con el 80 % de esa partición y se evalúa **una única vez** con el 20 % restante.
4. El resultado **no se escribe en `leaderboard_S08.csv`**, que conserva solo el test oficial del reto.

**Resultado: AUC 0,7673** (+0,0050 frente a 0,7623, dentro de la desviación ± 0,014). Las dos medidas dicen lo mismo: el
modelo está **en torno a 0,76 de AUC**. Si el 0,7623 hubiera sido fruto de una partición afortunada, esta segunda medida
habría caído claramente por debajo; no ocurre.

## 10 · Uso de inteligencia artificial durante el desarrollo

- **Para qué se usó:** entender hiperparámetros y familias de modelos, redactar y revisar los textos de la *model card*
  y del README, y preparar la defensa (preguntas difíciles del gerente). La IA **no ha decidido el campeón**: lo decide
  el cálculo de `puntuacion_global` con nuestros pesos.
- **Qué se comprobó:** **todo** el código que propuso la IA se ejecutó y se entendió; las cifras de la *model card* y del
  README salen del cuaderno entregado y del CSV, **no** del asistente; los pesos 50/30/20 y su justificación los acordó
  el equipo con la «voz del cliente».
- **Qué se cambió o se descartó:** se **rechazó** la sugerencia de comparar varios modelos en el test para «ver cuál sale
  mejor» (incumple la regla de oro). También se corrigieron explicaciones del asistente que mezclaban el AUC de
  validación con el de test, y se sustituyeron las cifras de ejemplo que inventaba por las cifras reales de nuestra
  ejecución.
- **Datos:** todos los datos son **sintéticos**; no se ha introducido ningún dato personal ni ninguna clave en la IA.

## 11 · Qué se ha comprobado y revisado

Comprobaciones ejecutadas sobre la entrega final (todas verificadas, no supuestas):

| Comprobación | Resultado |
|---|---|
| El cuaderno se ejecuta entero (*Reiniciar y ejecutar todo*) | ✅ **54 celdas** (23 de código), **0 errores**, 1,4 min, ejecutadas en orden |
| Se ejecuta desde `Solucion/` sin carpetas externas | ✅ lee `datos/reservas_turisdata.csv` de su propia carpeta |
| `SEMILLA = 42` | ✅ en la celda de preparación y en la de versiones |
| Al menos 6 modelos | ✅ **8 modelos** en `leaderboard_S08.csv` |
| Al menos 4 familias | ✅ **6 familias** |
| Dos búsquedas de hiperparámetros | ✅ `GridSearchCV` (bosque) y `RandomizedSearchCV` (LightGBM) |
| Las búsquedas usan **solo train** | ✅ ambas con `.fit(X_train, y_train)`; `X_test` solo aparece en la celda de partición y en el examen final |
| Pesos suman el 100 % | ✅ 0,50 + 0,30 + 0,20 = 1, con `assert` |
| El campeón sale de `puntuacion_global` | ✅ `campeon = lb_pond.iloc[0]["modelo"]`, con `assert` |
| El test se usa una vez por evaluación y solo con el campeón | ✅ **una única** llamada a `roc_auc_score(y_test, …)`; protocolo y ejecuciones documentados (apartados 9 del README y 9.1 del cuaderno) |
| `auc_test` solo en una fila del CSV | ✅ 1 fila de 8 (`logistica` = 0,7623), comprobado con `assert` |
| La verificación independiente no contamina el CSV | ✅ se imprime en pantalla; el CSV conserva solo el test oficial |
| La celda de herramientas no se ha modificado | ✅ idéntica, byte a byte, a la de la plantilla `S08_06` |
| El dataset es el oficial | ✅ SHA256 idéntico al del repositorio del curso |
| Las cifras de `model_card.md` coinciden con el cuaderno | ✅ contraste automático de 29 cifras deterministas |
| Coherencia entre los tres documentos | ✅ mismo campeón, mismos pesos y mismas métricas en cuaderno, CSV, *model card* y README |
| Todos los archivos dentro de `Solucion` | ✅ 6 archivos + `datos/`, sin duplicados ni temporales |

**Limitaciones declaradas (no se afirma lo que no se ha podido ejecutar):**

- Los **tiempos** de ajuste/predicción son de esta máquina; en Colab cambian (la nota de coste se mueve unas centésimas,
  el campeón no).
- La ejecución se ha hecho **en local** (Python 3.12.4), no en Colab: allí las versiones pueden ser distintas y los AUC
  pueden variar en el último decimal.
- La **subida al repositorio de GitHub** del equipo (`sprint-08/`, desde las cuentas de las dos personas) es un paso
  manual que se realiza al entregar.
- Estos datos son **sintéticos**: el modelo no está desplegado ni validado con reservas reales.

## 12 · Revisión del trabajo conforme a la rúbrica

Trabajo revisado **en cruzado por los dos integrantes** (cada uno revisó lo redactado por el otro) y contrastado con la
rúbrica de `entrega_y_rubrica.md`. Niveles y **frase de prueba** de cada criterio:

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---|---|
| **Corrección técnica** | **4** | Ocho modelos de seis familias medidos igual; búsqueda con validación cruzada **solo sobre train** en dos familias; sensibilidad probada con 7 escenarios y barrido fino; `auc_test` en una sola fila; cuaderno que se ejecuta entero; **además** comparación con 5 semillas e importancia de variables del campeón que cuadra con los *odds ratio* |
| **Reproducibilidad** | **4** | Otra persona, siguiendo solo este README, ejecuta *Reiniciar y ejecutar todo* sobre una entrega autónoma (datos incluidos) y obtiene el mismo leaderboard y el mismo campeón; están las versiones exactas, las tres semillas, el orden de ejecución, el tiempo y los ficheros que salen |
| **Análisis y comunicación al cliente** | **4** | La *model card* explica por qué gana la logística **y por qué no gana cada rival**, con los tres criterios y los pesos justificados; dice qué pasa si cambian los pesos (frontera en ≈32–33 %), los usos previstos y **no** previstos, y explica al gerente en palabras qué variables pesan más |
| **IA responsable** | **4** | Riesgos concretos de **este** modelo (país de origen medido: importancia 0,0010; sesgo por canal: 89,8 % de avisos en web intermediaria frente a 55,5 % en directo), falsas alarmas y quién revisa las decisiones; dice qué se pidió a la IA, qué se revisó y qué se cambió; los datos son sintéticos; **además** mide el AUC por país y canal y fija un **plan de mantenimiento con umbral** para reentrenar y una persona responsable |

**Lo primero que mejoraríamos:** traducir el AUC y el umbral 0,25 a **euros** (coste de una cancelación no prevista
frente al de una falsa alarma) para que la decisión se pueda discutir en la moneda del hotel, y repetir el duelo con
datos reales del hotel antes de plantear un despliegue.

---

**EQUIPO AZUL · Nauzet y Juanjo** — trabajo conjunto, revisión cruzada.
Entrega: `reto_S08.ipynb` · `leaderboard_S08.csv` · `model_card.md` · `README.md` · `autoevaluacion_Nauzet.md` ·
`autoevaluacion_Juanjo.md` · `datos/reservas_turisdata.csv`.
