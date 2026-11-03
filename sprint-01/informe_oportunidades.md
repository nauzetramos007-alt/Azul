# Informe de oportunidades de IA para TurisData Canarias

**Consultora:** Azul · **Equipo:** Azul (Nauzet y Juanjo) · **Fecha:** 21/10/2026 · **Versión:** 1

## 1. Resumen ejecutivo

Hemos analizado cinco oportunidades de IA para TurisData: avisar del riesgo de cancelación de cada reserva, un asistente que responde dudas con la política oficial del alojamiento, una previsión de ocupación a 30 días, un recordatorio automático antes de que caduque la cancelación gratuita y una verificación fotográfica del estado del apartamento tras la limpieza. Recomendamos empezar por el **aviso de riesgo de cancelación**: ataca el problema que la dirección ha señalado como más caro (las noches que se quedan vacías de última hora), los datos ya existen en parte y el sistema **avisa** a una persona, no decide por ella. Las otras cuatro quedan ordenadas y documentadas para decidir después del piloto.

## 2. Lo que hemos entendido del cliente

A la directora de TurisData le duele perder ingresos por cancelaciones de última hora (citó una semana vacía en La Palma), no puede leer las miles de reseñas que recibe y reconoce que sus datos de reservas no siempre están completos ni limpios. Quiere cinco ideas ordenadas, saber qué datos hacen falta y qué riesgos corre, con un piloto de hasta 15.000 €; no quiere líos con los datos de sus clientes ni que una máquina decida sin que ella lo sepa.

**Pregunta «¿Cómo podríamos…?» priorizada en el Sprint 0:** ¿Cómo podríamos avisar a recepción de las reservas con más riesgo de cancelarse para recuperar esas noches antes de perderlas?

## 3. Los cinco casos de uso

| Nº | Nombre | Problema de negocio | Modalidad | Tipo de aprendizaje | Familia de algoritmos | Datos necesarios (¿existen ya?) | Métrica de éxito |
|---|---|---|---|---|---|---|---|
| 1 | Aviso de riesgo de cancelación | Las cancelaciones de última hora dejan noches que ya no se pueden revender | Datos tabulares | Supervisado (clasificación binaria que devuelve una probabilidad) | Regresión logística como referencia; árboles y *ensembles* si mejoran | Reservas de dos años o más **con la etiqueta «cancelada»**: antelación, noches, canal, tarifa, depósito, país e importe. **En parte:** hay reservas, pero no siempre completas ni limpias | *Recall* de las cancelaciones y precisión de los avisos, medidas sobre un conjunto de test |
| 2 | Asistente de políticas del alojamiento | Recepción responde lo mismo cientos de veces (mascotas, check-in, cancelación) y fuera de horario nadie contesta | Lenguaje (texto), generativa | Preentrenado + ajuste (modelo de lenguaje ya entrenado con recuperación del documento oficial; no se entrena de cero) | Modelo de lenguaje con recuperación de documentos | El documento de política en texto y una muestra de preguntas reales de huéspedes para evaluarlo. **Sí** el documento; las preguntas hay que recogerlas | Porcentaje de respuestas correctas citando el documento y porcentaje derivado a una persona; tiempo ahorrado en recepción |
| 3 | Previsión de ocupación a 30 días | Sin saber cuánta gente viene, el personal, las compras y los precios se deciden a ojo | Datos tabulares y series temporales | Supervisado (regresión) | Regresión sobre series temporales, comparada siempre con la referencia «misma fecha del año anterior» | Histórico diario de ocupación más calendario (temporada, festivos) y precios. **En parte:** hay histórico, con calidad por comprobar | Error medio absoluto en los días de test; en negocio, mejor ajuste de personal y compras |
| 4 | Recordatorio del fin de la cancelación gratuita **(propio) (sin IA)** | Muchas reservas dudosas se pierden sin intentar nada: cuando el huésped cancela ya no hay tiempo de reaccionar | Datos tabulares (sin modelo) | Ninguno: es una regla de calendario | Regla simple (una fecha y una plantilla); no hace falta IA | Fecha de reserva, fecha de llegada y política de cancelación. **Sí** | Porcentaje de reservas recuperadas y de respuestas al aviso |
| 5 | Verificación fotográfica del apartamento tras la limpieza **(propio)** | Las quejas por limpieza se descubren en la reseña, cuando ya no tienen arreglo | Visión (imágenes) | Supervisado, sobre un modelo de visión ya preentrenado ajustado con fotos etiquetadas | Modelo de visión preentrenado + ajuste (*transfer learning*) | Fotos etiquetadas «correcto / incorrecto» por el equipo de calidad. **Fotos sí; etiquetas no** | Porcentaje de incidencias detectadas antes del check-in y falsos «correcto» |

*Los casos 4 y 5 son propuestas propias del equipo. El caso 4 se resuelve mejor con una regla sencilla y por eso no necesita IA.*

## 4. Priorización

**Impacto:** cuánto ayuda a TurisData. **Facilidad:** ¿tenemos los datos y el plazo es corto? Notas de 1 a 5.

| Nº | Impacto (1–5) | Facilidad (1–5) | Por qué está ahí (una frase) |
|---|---|---|---|
| 1 | 5 | 4 | Ataca el dolor más caro que ha citado la clienta y los datos existen, aunque haya que revisarlos |
| 2 | 4 | 4 | Ahorra tiempo diario en recepción y el documento de política ya está escrito |
| 3 | 5 | 3 | Prever la ocupación mejora muchas decisiones, pero el histórico hay que limpiarlo antes de usarlo |
| 4 | 2 | 5 | Impacto pequeño, pero coste casi nulo y no necesita datos nuevos |
| 5 | 3 | 2 | Reduce quejas de limpieza, pero hay que etiquetar fotos a mano antes de empezar |

**Criterio de priorización:** ordenamos por **impacto × facilidad** (casos 1 y 2 arriba: 20 y 16 puntos). Cuando dos casos empatan, va primero el que tiene **menor riesgo ético y menos datos personales**. La facilidad mide dos cosas concretas: que los datos existan o se puedan conseguir dentro del piloto, y que no haga falta más de dos meses de trabajo. Con este criterio el **caso 1 es el primero** y el **caso 2 el segundo**, y son los dos que llevan checklist ético completo.

## 5. Riesgos y checklist ético

*El detalle está en `checklist_etico.md`. Aquí, un riesgo **específico** de cada caso y su medida.*

| Nº | Semáforo (verde, ámbar o rojo) | Riesgo principal de este caso | Medida | Nivel de riesgo del AI Act (orientativo) |
|---|---|---|---|---|
| 1 | 🟡 Ámbar | Usar el **país de origen** puede acabar tratando peor a determinadas nacionalidades al priorizar reservas | Evaluar los aciertos por grupos y retirar esa variable si aparecen diferencias injustificadas; el aviso nunca rechaza una reserva | Mínimo (apoya la gestión interna) |
| 2 | 🟡 Ámbar | **Alucinaciones:** inventar una política que no existe y que el huésped dé por buena | Responder **solo** con el documento, citar la fuente, derivar a una persona si no está y avisar de que es una IA | Limitado (obligación de transparencia) |
| 3 | 🟢 Verde | El histórico incluye temporadas atípicas y el modelo falla justo en los picos | Comparar siempre con la referencia del año anterior y no usarlo como única fuente para contratar personal | Mínimo |
| 4 | 🟢 Verde | **Fatiga de mensajes:** avisos que el huésped no quiere recibir | Límite de avisos por reserva y opción de baja clara en cada correo | No aplica (no hay IA) |
| 5 | 🟡 Ámbar | **Falsos «correcto»:** dar por limpia una estancia que no lo está | Empezar en modo sugerencia, con revisión humana, y medir aciertos antes de usarlo para nada más | Mínimo (uso interno) |

*Los plazos del AI Act son escalonados: verificad el calendario vigente en la fuente oficial antes de dar una fecha.*

## 6. Recomendación y siguientes pasos

- **Piloto recomendado:** el **caso 1**, aviso de riesgo de cancelación, con un alcance pequeño: un solo alojamiento y el histórico disponible. El caso 4 puede montarse en paralelo casi sin coste, porque es una regla de calendario.
- **Datos que usaría:** el histórico de reservas de dos años o más, con la etiqueta «cancelada» reconstruida y las variables de antelación, noches, canal, tarifa, depósito e importe.
- **Lo que necesitamos del cliente:** que confirme qué datos de reservas están completos y limpios; el documento de política en texto; y su decisión sobre qué variables personales (por ejemplo, el país de origen) se pueden usar. También necesitamos saber quién atenderá los avisos en recepción.
- **Siguiente paso concreto:** una reunión de 30 minutos con la directora para revisar la calidad real de los datos de reservas y cerrar el alcance del piloto por escrito, antes de construir nada.

## 7. Límites de este informe

No hemos podido comprobar: (1) el **volumen y la calidad reales** de los datos de reservas, ocupación y reseñas, porque en este sprint no hay datos que analizar; (2) si las **reseñas contienen datos personales** de huéspedes; (3) el **calendario vigente del AI Act**, por lo que las clasificaciones de riesgo son orientativas; (4) si el cliente tiene ya identificado al personal que usará cada sistema. Supuestos que hemos hecho: que el histórico de reservas incluye dos años y que la etiqueta «cancelada» se puede reconstruir; que existe un documento único de política del alojamiento. Partimos de las notas de la entrevista del Sprint 0 y del mapa de empatía; **no hemos vuelto a entrevistar a la clienta** para este informe.

## Uso de IA

Hemos usado un asistente de IA conversacional para generar y contrastar ideas de casos de uso y para revisar la redacción de este informe; hemos descartado las ideas que no encajaban con los datos que tiene el cliente (recomendación de experiencias, reconocimiento facial, imágenes promocionales) y hemos comprobado a mano las clasificaciones de modalidad, tipo de aprendizaje y familia de algoritmos, y los riesgos de cada caso.

## Revisión con la rúbrica

*Revisión cruzada: cada apartado lo revisa quien no lo redactó.*

**Revisado por:** el otro integrante del equipo (Nauzet ↔ Juanjo) · **Fecha:** 21/10/2026

| Criterio | Nivel (1–4) | Prueba: una frase de lo que has comprobado |
|---|---|---|
| Corrección técnica | 3 | Los cinco casos tienen modalidad, aprendizaje, familia y datos, y se distingue modalidad de aprendizaje en todos |
| Reproducibilidad | 3 | El criterio de priorización está escrito y permite repetir el orden de los cinco casos |
| Análisis y comunicación al cliente | 3 | El resumen ejecutivo se entiende sin jerga y termina con una recomendación concreta |
| IA responsable | 3 | Cada caso tiene un riesgo específico con su medida, no una frase genérica sobre el RGPD |

**Lo primero que mejoraríamos:** comprobar con la clienta la calidad real del histórico de reservas, porque de eso depende que el caso 1 pase de ámbar a verde.
