# Dictamen · ¿Nos fiamos de este informe?

**Equipo:** Azul · **Fecha:** 23/10/2026 · **Personas:** Nauzet y Juanjo

> Auditoría del borrador «Análisis de cancelaciones» de la dirección de TurisData Canarias. Todos los cálculos se rehacen con los datos de `informe_cliente.csv` (2.400 reservas repartidas en dos tarifas y dos canales).
> **Veredictos:** fiable · parcialmente fiable · no fiable · no se puede saber.

---

## Afirmación 1 · «La tasa de cancelación global es del 21 %, así que estamos en la media del sector»

- **Carta:** 1 · Comparación sin fuente
- **Veredicto:** parcialmente fiable
- **Por qué:** la cuenta sale, pero «la media del sector» no aparece en ningún dato disponible.
- **Cálculo:** cancelaciones 300 + 70 + 20 + 120 = 510; reservas 1.000 + 200 + 200 + 1.000 = 2.400; 510 ÷ 2.400 × 100 = **21,25 %**.
- **Cómo debería decirse:** «Nuestra tasa global de cancelación es del 21,25 % (510 de 2.400 reservas). No tenemos datos del sector para compararla».
- **Qué datos faltan:** la tasa media del sector, con su fuente oficial y su periodo.

---

## Afirmación 2 · «Las reservas de la web intermediaria se cancelan menos (15,8 %) que las directas (26,7 %)… y por tanto deberíamos priorizar ese canal»

- **Carta:** 2 · Paradoja de Simpson
- **Veredicto:** **no fiable** (las dos cifras del total son correctas; lo que falla es la conclusión)

**Tabla de cálculo** (tasa = cancelaciones ÷ reservas × 100):

| Tarifa | Canal | Reservas | Cancelaciones | Tasa (%) |
|---|---|---|---|---|
| flexible | directo | 1.000 | 300 | 30 % (300 ÷ 1.000) |
| flexible | intermediaria | 200 | 70 | 35 % (70 ÷ 200) |
| no reembolsable | directo | 200 | 20 | 10 % (20 ÷ 200) |
| no reembolsable | intermediaria | 1.000 | 120 | 12 % (120 ÷ 1.000) |
| **Total** | **directo** | **1.200** | **320** | **26,67 %** (320 ÷ 1.200) |
| **Total** | **intermediaria** | **1.200** | **190** | **15,83 %** (190 ÷ 1.200) |

- **Por qué:** dentro de cada tarifa, la intermediaria cancela **más** que el directo (35 % frente a 30 % en flexible; 12 % frente a 10 % en no reembolsable). En el total parece **mejor** porque vende sobre todo tarifa **no reembolsable** (1.000 de sus 1.200 reservas), que se cancela **poco**; el canal directo vende sobre todo flexible (1.000 de 1.200), que se cancela mucho. La ventaja del total no viene del canal, sino de la mezcla de tarifas que vende cada uno.
- **Cómo debería decirse:** «En el total, la web intermediaria cancela menos (15,83 % frente a 26,67 %), pero esa diferencia no se debe al canal: dentro de cada tarifa cancela más que el directo (35 % frente a 30 % en flexible; 12 % frente a 10 % en no reembolsable). La ventaja del total viene de que la intermediaria vende casi todo en tarifa no reembolsable, que se cancela poco».
- **Qué datos faltan:** la comisión que cobra la web intermediaria y el margen neto de cada canal; los motivos de las cancelaciones; datos de otros periodos, para comprobar si la diferencia por tarifa se mantiene.

### Recomendación sobre el canal (tres líneas)

*No recomendamos priorizar la web intermediaria con este informe: su ventaja en el total (15,83 % frente a 26,67 %) es un efecto de la mezcla de tarifas y, dentro de cada tarifa, cancela más que el canal directo (35 % frente a 30 % y 12 % frente a 10 %). Seguir mirando: antes de decidir hay que comparar la comisión y el margen neto de cada canal, y repetir el análisis con datos de otros periodos.*

---

## Afirmación 3 · «Las reservas con depósito se cancelan menos, por lo que el depósito reduce las cancelaciones» (basado en una muestra de 40 reservas de un fin de semana de agosto)

- **Carta:** 3 · Muestra pequeña — «Solo hay 40 datos, de un fin de semana de agosto; es poco para sacar una conclusión».
- **Veredicto:** no se puede saber
- **Cálculo:** no se puede calcular: la tabla de datos solo distingue tarifa y canal, **no indica qué reservas tenían depósito**, así que no hay forma de comparar la tasa de las reservas con depósito y sin depósito. Además, 40 reservas de un solo fin de semana de agosto no representan el resto del año.
- **Cómo debería decirse:** «No podemos afirmar que las reservas con depósito se cancelen menos ni que el depósito reduzca las cancelaciones: no tenemos datos de depósito y 40 reservas de un fin de semana son una muestra demasiado pequeña».
- **Qué datos faltan:** cuántas reservas tienen depósito y cuántas no, cuántas se cancelaron en cada grupo y en qué periodo; una muestra mayor, de varios meses, que compare grupos equivalentes (misma tarifa y mismo canal).

---

## Afirmación 4 · «El 90 % de nuestros clientes está satisfecho» (encuesta enviada solo a clientes que dejaron su correo en la web)

- **Carta:** 4 · Muestra sesgada — «Solo ha respondido quien dejó su correo en la web; faltan los clientes que no lo dejaron, así que no representa a todos».
- **Veredicto:** no se puede saber
- **Cálculo:** no se puede comprobar: el informe no dice cuántas encuestas se enviaron, cuántas se respondieron ni cuántas personas dijeron estar satisfechas, así que el 90 % no se puede rehacer. Y aunque se pudiera, quien deja el correo y responde no es una muestra al azar: suelen contestar los más satisfechos (o los más enfadados) y quienes más usan la web.
- **Cómo debería decirse:** «El 90 % de las personas que respondieron a nuestra encuesta dice estar satisfecha. Este resultado no representa a todos nuestros clientes, porque contestó solo quien dejó su correo en la web».
- **Qué datos faltan:** el número de encuestas enviadas y de respuestas recibidas; el porcentaje de satisfacción con una muestra elegida al azar entre todos los clientes y con una pregunta neutra (escala de 1 a 5).

---

## Afirmación 5 · «Cada vez que sube la temperatura suben las cancelaciones, así que el calor provoca cancelaciones» (correlación de 0,7 entre temperatura media mensual y cancelaciones)

- **Carta:** 5 · Correlación no es causa — «Que la temperatura y las cancelaciones suban a la vez no prueba que una cause la otra; puede influir la temporada alta, que trae a la vez más calor, más reservas y más cancelaciones».
- **Veredicto:** parcialmente fiable
- **Cálculo:** la correlación es r = 0,7, un valor positivo y alto: las dos variables se mueven juntas. Pero el coeficiente de correlación solo mide eso, que van juntas, no cuál mueve a cuál ni si hay una tercera causa.
- **Cómo debería decirse:** «Existe una correlación de 0,7 entre la temperatura media mensual y las cancelaciones, pero no podemos afirmar que el calor provoque las cancelaciones: puede haber otros factores que expliquen las dos».
- **Qué datos faltan:** otras variables que podrían influir a la vez (temporada alta, precios, número de reservas, mes del año) y un análisis que las controle, por ejemplo comparando meses con temperatura parecida.

---

## Afirmación 6 · «Las cancelaciones de este mes (30) han bajado un 25 % respecto al mes pasado (40)» (el mes pasado tuvo 31 días de alta ocupación y este, 28 de baja)

- **Carta:** 6 · Base de comparación distinta — «Se comparan un mes de 31 días de alta ocupación y otro de 28 días de baja ocupación, que no son equivalentes porque no tienen el mismo número de reservas ni de días».
- **Veredicto:** parcialmente fiable
- **Cálculo:** (40 − 30) ÷ 40 × 100 = **25 %**. La cuenta es correcta: han bajado 10 cancelaciones, que son el 25 % de las 40 del mes pasado. El problema no es la cuenta, sino la comparación: los dos meses no tienen ni los mismos días ni la misma ocupación.
- **Cómo debería decirse:** «Hemos cancelado 30 reservas este mes frente a 40 el mes pasado, un 25 % menos. Como el mes pasado tuvo 31 días de alta ocupación y este, 28 días de baja, la comparación no es justa: no podemos concluir que el servicio haya mejorado».
- **Qué datos faltan:** el número total de reservas de cada mes, para calcular la **tasa** de cancelación (30 ÷ reservas de este mes y 40 ÷ reservas del pasado), y la misma comparación con los mismos meses de años anteriores.

---

## IA responsable (una frase)

*Si entrenáramos un modelo con estas cifras globales, sin separar por tarifa y canal, aprendería que la web intermediaria es el canal más seguro y le daría prioridad, cuando dentro de cada tarifa es el que más cancela: el modelo aprendería un error de mezcla (paradoja de Simpson) y lo aplicaría a cada reserva nueva. Antes de usar estos datos, la comprobación obligatoria es recalcular siempre la tasa dentro de cada tarifa y canal.*

## Uso de IA

- **¿Hemos usado IA?** Sí.
- **Para qué:** para ordenar el dictamen, reescribir las frases con lenguaje claro para la dirección y repasar la ortografía; también para repasar la explicación de la paradoja de Simpson.
- **Qué hemos comprobado a mano (con calculadora):** la afirmación 1 (510 ÷ 2.400 = 21,25 %), toda la afirmación 2 (las cuatro tasas por tarifa y canal y los dos totales: 320 ÷ 1.200 = 26,67 % y 190 ÷ 1.200 = 15,83 %) y la afirmación 6 ((40 − 30) ÷ 40 = 25 %). No se han usado datos personales.
