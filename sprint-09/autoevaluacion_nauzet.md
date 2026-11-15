# Autoevaluación y coevaluación · «Conocer al huésped»

**Equipo:** AZUL · **Sprint:** S09 · **Entregables del equipo:** `reto_S09_conocer_al_huesped.ipynb` y `ficha_segmentos.md` (con `mapa_pca.png`).

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Nauzet · **Equipo:** AZUL · **Fecha:** 16/11/2026

**Repaso rápido** (Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿El cuaderno se ejecuta de arriba abajo, con semillas fijas? | **Sí.** Ejecutado dos veces desde cero: mismo `k`, mismos tamaños y misma tabla; `SEMILLA = 42`. |
| ¿Hemos escalado antes de agrupar y justificado `k` con silueta **y** con negocio? | **Sí.** `StandardScaler` sobre las 7 variables (sin `id_huesped`); k = 4 con silueta 0,431 y el grupo más pequeño al 16 %. |
| ¿El mapa PCA tiene segmentos coloreados y el % de varianza en los ejes? | **Sí.** 43,2 % y 25,5 % en los ejes (68,7 % conservado) y guardado como `mapa_pca.png`. |
| ¿La ficha tiene nombre, tamaño, perfil y acción por segmento? | **Sí.** Cuatro filas, con dos cifras de perfil y una acción comercial por segmento; suman 1.200. |
| ¿El recomendador está evaluado con RMSE y precision@3 y comparado con la popularidad? | **Sí.** Popularidad 1,029 / 0,125 · Contenido 1,066 / 0,130 · Item-item 0,895 / 0,171. |
| ¿`recomendar` no propone experiencias ya valoradas? | **Sí.** Probada con los usuarios 1, 2 y 3: en los tres casos la intersección con lo ya valorado es `set()`. |
| ¿Hay al menos dos riesgos específicos de IA responsable? | **Sí.** Trato injusto por edad/niños, sesgo de popularidad (medido: 18 de 25 experiencias y el 18 % de las recomendaciones en una sola) y datos personales, cada uno con su medida. |
| ¿Cada persona ha hecho *commit* de su parte? | **Todavía no:** los *commit* se hacen al subir los ficheros a `sprint-09/` en la sesión de entrega. |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | Escala antes de agrupar, curva de silueta de 2 a 8, mapa PCA con % de varianza, recomendador evaluado con 446 valoraciones escondidas frente a la popularidad y `recomendar` probada con 3 usuarios; además compara k-means con Ward (ARI 0,932) y DBSCAN. | Nada en este criterio; ya está el extra. Como mejora, añadiría factorización de matrices. |
| Reproducibilidad | **3** | El cuaderno se reejecuta entero y salen el mismo k = 4, los mismos tamaños (194/402/317/287) y la misma tabla de RMSE y precision@3, con semilla fija y versiones impresas. | Que cada persona haga su *commit* propio en `sprint-09/` (es lo único que falta del nivel 4/3). |
| Análisis y comunicación al cliente | **4** | Cada nombre se apoya en dos cifras, los tamaños suman 1.200, hay experiencia estrella por segmento, prioridad por valor (53,7 % en «Mayores de alto gasto») y límites explicados. | Nada esencial; podría añadirse un ejemplo de *newsletter* redactada por segmento. |
| IA responsable | **4** | Dos riesgos concretos de este caso con medida, el sesgo de popularidad comprobado con datos y la declaración de qué se pidió a la IA y qué se comprobó a mano. | Comprobar también si el sesgo cambia al reentrenar con otro reparto de prueba. |

- **Lo que más me costó fue** entender por qué hay que **escalar antes de agrupar** y no fiarme del primer número: con los datos sin escalar la silueta sale más alta y engaña, así que tuve que comprobar a mano la media (0,000) y la desviación (1,000) de `X` y repetir la ejecución desde cero para creérmelo.
- **He usado IA para** entender y contrastar los conceptos (qué mide exactamente la silueta, qué significa conservar el 68,7 % de la varianza, cómo se lee el RMSE) y para revisar la redacción de la ficha; **lo que he comprobado a mano es** que cada nombre encaja con **dos cifras** de la tabla `perfil`, que la tabla de RMSE y precision@3 sale al ejecutar el cuaderno y que `recomendar` no devuelve nada ya valorado (lo imprime para 3 usuarios). Ningún dato personal ni credencial se ha compartido con la IA.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** el trabajo conjunto del equipo **AZUL** (Nauzet y Juanjo) · **Revisado por (yo):** Nauzet

**¿Está lo que pide el reto?** ✔ sí · ✘ no · — no procede

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_S09_conocer_al_huesped.ipynb` | ✔ | Se ejecuta entero con *Reiniciar y ejecutar todo*; cada apartado tiene una celda de texto que explica qué se hace y qué debería salir. |
| `ficha_segmentos.md` | ✔ | Se lee como si fuera Lucía: por cada segmento hay nombre, tamaño, dos cifras y una acción concreta. Los tamaños suman 1.200. |
| `mapa_pca.png` | ✔ | Segmentos coloreados, % de varianza en los ejes y un título que enuncia una conclusión (97,7 % de acierto en el plano). |
| Nota de IA responsable y revisión con la rúbrica | ✔ | Dentro de la ficha, con dos riesgos concretos y su medida; la tabla de revisión está rellena con pruebas. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Comprobado: escalado previo, curva de silueta, mapa PCA, RMSE y precision@3 con valoraciones escondidas y `recomendar` sin repetir lo ya valorado. |
| Reproducibilidad | **3** | Repetí la ejecución completa y salieron el mismo `k`, los mismos tamaños y la misma tabla; falta el *commit* individual de cada persona. |
| Análisis y comunicación al cliente | **4** | Se entiende qué hacer con cada segmento y por qué; se prioriza por valor y se explican los límites. |
| IA responsable | **4** | Dos riesgos específicos con medida y una comprobación real del sesgo de popularidad (18 de 25 experiencias distintas). |

- **Lo que está muy bien:** la elección de `k` está argumentada con **las dos razones** (silueta 0,431 y el tamaño del grupo más pequeño, 16 %), y el cuaderno **comprueba** lo que afirma (97,7 % de acierto del mapa, 18 de 25 experiencias distintas) en lugar de solo decirlo.
- **Lo que yo cambiaría, y por qué:** añadiría un cuarto método de recomendación (factorización) y más características a las experiencias, porque el método por contenido **no mejora** a la popularidad con solo 7 categorías para 25 experiencias.

> Se valora el **trabajo**, no a la persona.

---

*Nota de honestidad: este documento se ha redactado a partir del trabajo real del equipo (cifras ejecutadas y comprobadas). Las dos líneas personales («lo que más me costó» e «IA») y la firma debe confirmarlas cada persona antes de hacer su `commit`, porque son valoraciones propias.*
