# Informe de reseñas · TurisData Canarias

*Equipo: **EQUIPO AZUL · Nauzet y Juanjo** · Fecha: 25/11 · Datos: `resenas.csv` y `ocupacion_diaria.csv` (sintéticos, 1.500 reseñas y 1.096 días)*

> Todas las cifras salen de la última ejecución completa de `resenas.ipynb` y `ocupacion.ipynb` (`SEMILLA = 42`). El gráfico `grafico_resenas.png` lo genera el propio cuaderno. Cada cita lleva su `id_resena` para que se pueda comprobar.

## 1. Resumen para la dirección

- **Qué opina la clientela:** **46,9 % de las reseñas son positivas**, 21,2 % neutras y **31,9 % negativas** (704 / 318 / 478). Casi una de cada tres escribe una queja.
- **Lo que más se critica y lo que más se valora:** el **ruido** lidera las 478 reseñas negativas (**201, el 42,1 %**), seguido de limpieza (171) y precio (165). Lo más valorado es la **limpieza** (249 reseñas positivas la mencionan), el **silencio** (tema «ruido», 244) y la **ubicación** (244).
- **Lo que recomendamos hacer primero:** atajar el **ruido nocturno**: es el único tema en el que **el 45,2 % de sus menciones son negativas** (frente a un 40 % en los demás), y «ruido constante» aparece en **69** reseñas negativas.
- **Ocupación de la semana que viene:** el error medio a 7 días es de **3,2 puntos** (un **4,4 %** de la ocupación media, 72,5 %), un **28,5 % menos** que repetir la semana anterior (4,5 puntos). Para el **1–7 de enero de 2026** prevemos entre un **76 %** y un **93 %**.

## 2. Sentimiento

![Reparto del sentimiento y reseñas negativas por tema](grafico_resenas.png)

**46,9 % positivas · 21,2 % neutras · 31,9 % negativas.** La nota media confirma la etiqueta: 4,51 en las positivas, 3,00 en las neutras y 1,49 en las negativas.

Tres citas reales (una por sentimiento):

1. «Viajamos en familia. Todo estaba muy limpio.» (`id_resena`: **41**) · positiva
2. «En general, Cumple lo básico!» (`id_resena`: **12**) · neutra
3. «Fuimos por trabajo. Se oye todo de la habitación de al lado.» (`id_resena`: **51**) · negativa

**Exactitud del clasificador en prueba: 0,992** (372 de 375 reseñas que no había visto; decir siempre «positivo» acertaría solo **0,469**). Los **3 únicos errores** son neutras clasificadas como negativas y **ninguna queja se le escapa** (recall de «negativo» = 1,00). Para el cliente: sirve para **contar tendencias** en miles de reseñas, no para juzgar a una persona (ver apartado 5).

## 3. Temas

| Tema más criticado | Reseñas negativas | % de sus menciones que son negativas | Ejemplo real |
|---|---|---|---|
| **ruido** | **201** (42,1 % de las negativas) | **45,2 %** | «Fuimos por trabajo. Se oye todo de la habitación de al lado.» (`id_resena`: 51) |
| **limpieza** | 171 (35,8 %) | 40,7 % | «Viajamos en familia. La limpieza deja mucho que desear...» (`id_resena`: 13) |
| **precio** | 165 (34,5 %) | 40,4 % | «Pasamos una semana aquí. Cobran extras por todo...» (`id_resena`: 2) |

| Tema más valorado | Reseñas positivas | Ejemplo real |
|---|---|---|
| **limpieza** | **249** | «Viajamos en familia. Todo estaba muy limpio.» (`id_resena`: 41) |
| **silencio (tema ruido)** | 244 | «Silencio total por las noches!» (`id_resena`: 26) |
| **ubicación** | 244 | «Viajamos en familia. Vistas al mar increíbles!» (`id_resena`: 149) |

**Expresiones que se repiten:** en las negativas, «ruido constante» (**69** reseñas) y «zona ruidosa… poco segura» (**61**); en las positivas, «duerme de maravilla… tranquilo» (**124**) y «silencio total por las noches» (**120**). La misma variable aparece en los dos lados: quien no oye nada lo elogia y quien lo oye no duerme.

**Dos cautelas.** Mencionar un tema **no** es criticarlo —una reseña negativa puede alabar el desayuno y quejarse del ruido—, por eso la columna de porcentaje separa menciones negativas y positivas. Y el detector **busca palabras clave**: su F1 es 1,00 en cinco temas y **0,943 en «ruido»**, porque la clave `oye` también aparece en «la zona es ruidosa», que el corpus anota como *ubicación*.

## 4. Recomendaciones (3, accionables el lunes)

1. **Qué:** bajar la música del bar a partir de las **23:00** (inicio del horario de silencio de la propia política) y llamar a las habitaciones con queja antes de las 23:30. **Quién:** dirección de operaciones con el responsable del bar y jefatura de recepción. **Cómo sabremos que funciona:** hoy **201 de las 478 reseñas negativas (42,1 %)** mencionan el ruido; el objetivo es bajar al **30 %** en el trimestre siguiente, medido con el mismo cuaderno.
2. **Qué:** lista de control diaria de limpieza por habitación (pelos, sábanas, toallas) con revisión al azar de **5 habitaciones al día**, porque la limpieza es el tema más valorado y el segundo más criticado. **Quién:** gobernanta. **Cómo sabremos que funciona:** las **171 reseñas negativas** sobre limpieza (35,8 % de las negativas) deben bajar al **25 %** en el mismo plazo, con el mismo gráfico.
3. **Qué:** usar la previsión de ocupación cada **lunes** para planificar turnos de recepción y limpieza. **Quién:** dirección con recepción. **Cómo sabremos que funciona:** el error medio semanal debe mantenerse **por debajo de 4,5 puntos**, que es lo que se equivoca repetir la semana anterior; si lo supera, se vuelve a ese método simple.

## 5. Límites y cautelas

- **Datos sintéticos:** las 1.500 reseñas y los 1.096 días son **inventados** por el curso. Las reseñas son más repetitivas que las reales y por eso la exactitud es tan alta (0,992). **No son cifras reales de TurisData.**
- **Negación e ironía:** el modelo no entiende el orden de las palabras: **«La limpieza no es impecable» la clasifica como *positivo*** (y sigue fallando con bigramas: 0,987). Por eso no debe usarse para responder a un cliente ni para valorar a una persona.
- **Temas:** se detectan por palabras clave; no descubren temas nuevos y no dicen si la opinión es buena o mala sin cruzarla con el sentimiento.
- **Previsión:** error medio **3,2 puntos** (4,4 % de la ocupación media, 72,5 %) en **13 semanas** de prueba (2/10 a 31/12/2025); la peor semana se equivocó **4,55** (semana del 23/10/2025). Para el 1–7 de enero de 2026 se ha supuesto que los **festivos son los del año anterior**.
- **Datos personales:** **0** correos, **0** teléfonos y **0** DNI en las 1.500 reseñas (comprobado con expresiones regulares antes de citar). En una versión real se anonimizaría **antes de guardar** y se aplicaría el RGPD.
