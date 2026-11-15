# Ficha de segmentos de huéspedes · TurisData Canarias

**Equipo:** AZUL · Nauzet y Juanjo · **Fecha:** 16/11/2026 · **Método elegido:** **k-means** (comparado con jerárquico y DBSCAN en el apartado extra) · **k = 4** · **Silueta = 0,431**

**¿Por qué este método y este k?** Elegimos **k = 4** porque su silueta es **la más alta (0,431)**, aunque 3 (0,415) y 5 (0,414) casi empatan, y **para el negocio** 4 grupos se pueden gestionar: el más pequeño tiene **194 huéspedes (16 %)**, bastante para una campaña propia, mientras que con k = 5 aparece un grupo de solo 72 huéspedes (6 %), demasiado pequeño para justificar banners distintos. Además, el **clustering jerárquico (Ward)** llega a un reparto casi idéntico (**índice de Rand ajustado 0,932**, silueta 0,424), lo que confirma que los cuatro segmentos no dependen del algoritmo.

**Datos y trazabilidad.** `datos/huespedes.csv` (1.200 huéspedes × 7 variables de comportamiento, sin `id_huesped` y **escaladas** antes de agrupar), `datos/valoraciones_experiencias.csv` (2.232 valoraciones de 300 usuarios sobre 25 experiencias) y `datos/experiencias.csv` (catálogo). Descargados de `github.com/cCoolBoox/IFCD107-alumnado`, carpeta `datos/`. Todas las cifras de esta ficha salen de ejecutar `reto_S09_conocer_al_huesped.ipynb` (Python 3.12.4 · pandas 2.2.2 · scikit-learn 1.9.1).

## Mapa de segmentos

![Mapa PCA de los cuatro segmentos](mapa_pca.png)

*Mapa: ver el fichero `mapa_pca.png` (lo genera el cuaderno con `plt.savefig`). Componente 1 = **43,2 %** de la varianza · componente 2 = **25,5 %** → el dibujo conserva el **68,7 %**. Título del gráfico: «Cuatro tipos de huésped: el mapa 2D los separa bien (97,7 % de acierto)», es decir, el **97,7 %** de los huéspedes cae más cerca del centro de su segmento que de cualquier otro. Solo se rozan las nubes de **Escapadas frecuentes** y **Jóvenes aventureros** (centros a 1,78, frente a 2,93–4,13 del resto).*

## Segmentos

| Segmento | Nombre comercial | Tamaño (n y %) | Perfil en una frase (cifras concretas) | Acción comercial | Experiencia estrella |
|---|---|---|---|---|---|
| 1 | **Familias de larga estancia** | 402 (34 %) | El **90 % viaja con niños** (`viaja_con_ninos` = 0,9), reservan con **110 días** de antelación y se quedan **7,4 noches** | Pack «niños gratis» en la reserva, enviado **por email en febrero**, cuando planifican el verano | **Parque acuático** *(familia)* · nota media 3,68 · el prototipo la recomienda 53 veces |
| 2 | **Mayores de alto gasto** | 317 (26 %) | **57,2 años** de media y **211,4 € de gasto al día**; solo el 20 % del gasto va a actividades | Habitación superior + experiencias tranquilas de cultura y naturaleza, con **llamada personalizada** 90 días antes (su antelación media) | **Visita a Garachico** *(cultura)* · nota media 4,21 · 144 recomendaciones |
| 3 | **Jóvenes aventureros** | 287 (24 %) | **29,3 años** de media y el **74,6 % de su gasto va a actividades**; se quedan 6,1 noches | *Newsletter* solo de excursiones y deporte, con **precio de grupo**, en **redes sociales** y 3 semanas antes | **Parapente** *(aventura)* · nota media 3,82 · 106 recomendaciones |
| 0 | **Escapadas frecuentes** | 194 (16 %) | **4,0 reservas al año** y estancias de **2,6 noches**; reservan solo **22 días** antes | Oferta de última hora: email y notificación **los jueves** para el fin de semana | **Parque Timanfaya** *(naturaleza)* · nota media 4,43 · la más recomendada (160 veces) |

**Suma de tamaños: 194 + 402 + 317 + 287 = 1.200 huéspedes** ✔ (comprobado en el cuaderno con `perfil["n_huespedes"].sum()`).

**Prioridad comercial (extra, por valor estimado).** Con el supuesto «valor ≈ gasto diario × noches × nº de huéspedes», el reparto es: **Mayores de alto gasto 53,7 %** del valor (la prioridad), **Familias 28,0 %**, **Jóvenes aventureros 12,3 %** y **Escapadas frecuentes 6,0 %** (aportan poco valor por estancia, pero son las que **más veces vuelven al año**: sirven para llenar los huecos de última hora). Es una **estimación**, no la facturación real de TurisData.

## Recomendador

- **Métodos comparados** (con el 20 % de las valoraciones escondidas, 446 valoraciones y **115 usuarios evaluables**):
  - **Popularidad**: RMSE **1,029** / precision@3 **0,125** (la referencia a batir).
  - **Contenido** (por categoría de la experiencia): RMSE **1,066** / precision@3 **0,130** → **no mejora** a la popularidad.
  - **Item-item** (filtrado colaborativo): RMSE **0,895** / precision@3 **0,171**.
- **Método elegido y por qué:** **item-item**, porque acierta más en la lista corta (**0,171 frente a 0,125**) y se equivoca menos en estrellas (**0,895 frente a 1,029**). Aviso honesto: el examen es pequeño (115 usuarios), así que una diferencia de una centésima sería ruido; estas no lo son, pero tampoco son una mejora enorme.
- **Ejemplo:** **usuario 1** → Parque Timanfaya (**4,73**), Ruta por Anaga (4,14) y Zoo y jardines (3,87). Probado con los usuarios 1, 2 y 3: las tres listas son distintas y **ninguna incluye algo que ya hubiera valorado** (sale `set()`, conjunto vacío).
- **¿Qué haría el sistema con un huésped nuevo sin valoraciones?** No tiene historial, así que **no se puede personalizar** (arranque en frío): se le enseña lo mejor valorado por todos → **Parque Timanfaya (4,43), Visita a Garachico (4,21) y Observación de cetáceos (3,93)**. En cuanto valore 3 o 4 experiencias pasa a item-item.
- **Supuesto importante:** los **300 usuarios** de las valoraciones **no son** los **1.200 huéspedes** de la segmentación (no hay columna que los una), así que la experiencia estrella de cada segmento es un **supuesto razonado** a partir del perfil, no un cruce real de datos.

## IA responsable (5 líneas)

- **Riesgo 1 (segmentar) — trato injusto por edad o por viajar con niños.** Si «Mayores de alto gasto» o «Familias» se usan para **poner precios distintos** a la misma experiencia, estaríamos discriminando por edad o por tener hijos. **Medida:** los segmentos deciden **qué se comunica y cuándo**, nunca el precio; la baja de la *newsletter* está a un clic en cada envío.
- **Riesgo 2 (recomendar) — sesgo de popularidad, medido con los datos.** Item-item solo usa **18 de las 25** experiencias y **Parque Timanfaya copa el 18 %** de las recomendaciones (160 de 900); la popularidad usaría solo **8**. **Medida:** reservar **una de cada tres** casillas de la lista a una experiencia con menos de 20 recomendaciones y revisar el reparto cada mes.
- **Riesgo 3 (datos personales).** La base tiene **edad, gasto, reservas y si viaja con niños**: son datos personales. **Medida:** segmentar con **identificadores internos** (sin nombre ni email), base legal de **consentimiento** para marketing (RGPD, art. 6.1.a) y **minimización**; ningún dato personal se envía a una IA.

## Limitaciones

1. Los datos de huéspedes son **sintéticos** (los genera el curso): el método es correcto, pero **no describe clientes reales** ni sirve para fijar precios.
2. **Un solo año** de comportamiento y 7 variables: no sabemos cuándo viaja cada huésped, ni su satisfacción, ni si repite.
3. **Los 300 usuarios de las valoraciones no son los 1.200 huéspedes** → la experiencia estrella es un supuesto.
4. **Valoraciones escasas:** de **4 a 11** por usuario, la matriz usuario × experiencia está llena solo al **24 %**; el examen tiene 446 valoraciones y 115 usuarios evaluables.
5. El **mapa 2D conserva el 68,7 %**: el 31 % restante no se ve, y dos nubes se rozan.
6. El **valor por segmento es una estimación** (gasto diario × noches), no facturación real.
7. **DBSCAN no encuentra los cuatro grupos** (con `eps` pequeños marca ruido y con `eps` grandes lo mete todo en uno): la conclusión se apoya en k-means **y** en Ward.

## Revisión con la rúbrica

**Revisado por:** revisión cruzada del equipo **AZUL** (cada miembro revisa la parte que no redactó) · **Fecha:** 16/11/2026. *Los `commit` individuales y la puesta en común se hacen en la sesión de entrega en clase.*

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | **4** | Ejecutado con *Reiniciar y ejecutar todo*: escala las 7 variables antes de agrupar, hay curva de silueta para k = 2…8, mapa PCA con % de varianza, recomendador evaluado con 446 valoraciones escondidas (RMSE 1,029 / 0,895 y precision@3 0,125 / 0,171), `recomendar` probada con 3 usuarios sin devolver nada ya valorado, y el extra compara k-means con Ward (ARI 0,932) y DBSCAN. |
| Reproducibilidad | **3** | Dos ejecuciones desde cero dan el **mismo k = 4**, los mismos tamaños (194/402/317/287) y la misma tabla de RMSE y precision@3; `SEMILLA = 42` y las versiones se imprimen en la celda 3. Queda para el momento de la entrega el *commit* de cada persona. *(Sería 4 con los commits hechos: la celda de texto inicial ya explica cómo ejecutarlo e incluye las versiones.)* |
| Análisis y comunicación al cliente | **4** | Cada nombre se apoya en dos cifras del `perfil`, los tamaños suman 1.200, hay experiencia estrella por segmento y una frase de `k` con razón técnica y de negocio; además se priorizan los segmentos por valor (53,7 % en «Mayores de alto gasto»), se explican los límites (datos sintéticos, 68,7 % del mapa) y se dice qué haría con un huésped nuevo. |
| IA responsable | **4** | Dos riesgos concretos de este caso con su medida, y el sesgo de popularidad **comprobado con datos** (18 de 25 experiencias distintas y Parque Timanfaya 160 de 900 recomendaciones, frente a 8 de la popularidad); está declarado qué se pidió a la IA y qué se comprobó a mano, y se explica el arranque en frío. |

**Lo primero que mejoraríamos:** añadir un cuarto método de recomendación (factorización de matrices, como en el cuaderno `S09_03`) y describir las experiencias con más características que la categoría (isla, duración, precio), porque el método por contenido se queda corto con solo 7 categorías para 25 experiencias.
