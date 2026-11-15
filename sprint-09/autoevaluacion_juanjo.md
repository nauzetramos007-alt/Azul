# Autoevaluación y coevaluación · «Conocer al huésped»

**Equipo:** AZUL · **Sprint:** S09 · **Entregables del equipo:** `reto_S09_conocer_al_huesped.ipynb` y `ficha_segmentos.md` (con `mapa_pca.png`).

---

## 1. Autoevaluación (cada persona, unos 5 minutos)

**Nombre:** Juanjo · **Equipo:** AZUL · **Fecha:** 16/11/2026

**Repaso rápido** (Sí / No / A medias):

| Pregunta | Mi respuesta |
|---|---|
| ¿El cuaderno se ejecuta de arriba abajo, con semillas fijas? | **Sí.** Lo he ejecutado dos veces con *Reiniciar y ejecutar todo*: mismo `k`, mismos tamaños y misma tabla; `SEMILLA = 42` y versiones impresas. |
| ¿Hemos escalado antes de agrupar y justificado `k` con silueta **y** con negocio? | **Sí.** Las 7 variables escaladas (sin `id_huesped`) y k = 4 con su frase de las dos razones. |
| ¿El mapa PCA tiene segmentos coloreados y el % de varianza en los ejes? | **Sí.** Componente 1 = 43,2 %, componente 2 = 25,5 % (68,7 % conservado). |
| ¿La ficha tiene nombre, tamaño, perfil y acción por segmento? | **Sí.** Cuatro segmentos con dos cifras de perfil, acción comercial y experiencia estrella; suman 1.200. |
| ¿El recomendador está evaluado con RMSE y precision@3 y comparado con la popularidad? | **Sí.** Con valoraciones escondidas: item-item 0,895 / 0,171 frente a popularidad 1,029 / 0,125 (y contenido 1,066 / 0,130). |
| ¿`recomendar` no propone experiencias ya valoradas? | **Sí.** Con los usuarios 1, 2 y 3 la comprobación devuelve `set()`. |
| ¿Hay al menos dos riesgos específicos de IA responsable? | **Sí.** Tres riesgos con medida, incluido el sesgo de popularidad medido (18 de 25 experiencias distintas). |
| ¿Cada persona ha hecho *commit* de su parte? | **Todavía no:** se hace al subir los ficheros a `sprint-09/` en la entrega. |

**Puntúate de 1 a 4** en cada criterio de la rúbrica:

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | **4** | Todo el flujo funciona: escalado, silueta para k = 2…8, mapa PCA, tres métodos de recomendación evaluados con valoraciones escondidas y `recomendar` probada con 3 usuarios; el extra compara k-means con Ward (ARI 0,932) y DBSCAN. | Ya está el extra; añadiría factorización de matrices como cuarto método. |
| Reproducibilidad | **3** | Repetible de arriba abajo con el mismo resultado (k = 4, tamaños 194/402/317/287 y la misma tabla) gracias a la semilla fija y a las versiones impresas. | Que cada persona suba su parte con su propio *commit*: es lo único que falta. |
| Análisis y comunicación al cliente | **4** | Nombre, tamaño, perfil con dos cifras y acción por segmento; tamaños que suman 1.200; prioridad por valor y límites explicados. | Podría añadirse un texto de *newsletter* de ejemplo por segmento. |
| IA responsable | **4** | Dos riesgos propios de este caso con su medida, el sesgo comprobado con datos y la declaración de qué se pidió a la IA y qué se comprobó a mano. | Repetir la comprobación del sesgo con otro reparto de prueba para ver si se mantiene. |

- **Lo que más me costó fue** decidir entre k = 3, 4 y 5, porque las siluetas casi empatan (0,415 · 0,431 · 0,414): la métrica no bastaba. Lo resolví mirando los **tamaños**: con k = 5 aparece un grupo de 72 huéspedes (6 %) que no da para una campaña, y con k = 4 el más pequeño tiene 194 (16 %).
- **He usado IA para** entender la diferencia entre RMSE y precision@3 y para repasar la redacción del apartado del recomendador; **lo que he comprobado a mano es** que las notas previstas de `recomendar` salen de la matriz `P_item` y no de una tabla copiada, que la lista de cada usuario no repite nada ya valorado, y que la cifra del sesgo de popularidad (18 de 25 experiencias distintas y 160 de 900 recomendaciones en Parque Timanfaya) sale de ejecutar el bucle sobre los 300 usuarios. No se ha compartido ningún dato personal con la IA.

---

## 2. Coevaluación (durante la review, unos 10 minutos)

**Trabajo revisado de (persona o equipo):** el trabajo conjunto del equipo **AZUL** (Nauzet y Juanjo) · **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** ✔ sí · ✘ no · — no procede

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `reto_S09_conocer_al_huesped.ipynb` | ✔ | Se ejecuta de principio a fin sin errores y cada bloque tiene su explicación y su comprobación impresa. |
| `ficha_segmentos.md` | ✔ | Una página, sin código, con lo que Lucía necesita: quién es cada segmento y qué hacer con él. |
| `mapa_pca.png` | ✔ | Cuatro colores, % de varianza en los ejes y título con conclusión. |
| Nota de IA responsable y revisión con la rúbrica | ✔ | Riesgos concretos con medida y niveles con prueba escrita. |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | **4** | Repetí la ejecución y comprobé el escalado, la curva de silueta, el mapa PCA y las métricas con valoraciones escondidas. |
| Reproducibilidad | **3** | Mismo resultado al reejecutar; falta el *commit* individual. |
| Análisis y comunicación al cliente | **4** | Se entiende qué hacer con cada segmento, y los nombres se apoyan en las cifras del perfil. |
| IA responsable | **4** | Dos riesgos específicos con medida y una cifra real del sesgo de popularidad. |

- **Lo que está muy bien:** el cuaderno **no se queda en el resultado bonito**: comprueba sus propias afirmaciones (97,7 % de acierto del mapa, 18 de 25 experiencias distintas, Ward coincide con k-means con ARI 0,932) y avisa de que las valoraciones y los huéspedes **no son las mismas personas**.
- **Lo que yo cambiaría, y por qué:** el método por contenido se queda corto con 7 categorías; lo cambiaría por una descripción más rica de cada experiencia (isla, duración, precio) para que pueda competir con item-item.

> Se valora el **trabajo**, no a la persona.

---

*Nota de honestidad: este documento se ha redactado a partir del trabajo real del equipo (cifras ejecutadas y comprobadas). Las dos líneas personales («lo que más me costó» e «IA») y la firma debe confirmarlas cada persona antes de hacer su `commit`, porque son valoraciones propias.*
