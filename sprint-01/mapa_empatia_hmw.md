# Mapa de empatía de TurisData Canarias y preguntas «How might we» · Equipo Azul

**Equipo:** Azul · **Integrantes:** Nauzet y Juanjo

> Basado en la plantilla oficial `sprints/S00/Reto_S00/empatia_hmw_plantillas.md`.
> **Aviso:** el mapa está rellenado como **borrador** con lo que la clienta dice literalmente en la ficha del Sprint 1 y con hechos documentados. **Nauzet y Juanjo lo completan con las notas de la entrevista que hicieron conjuntamente.** Todo lo que sea suposición va marcado con **(?)** (así lo pide la plantilla: son preguntas para el cliente).

> **Cómo se ha trabajado:** la entrevista, el mapa y las preguntas «How might we» se han realizado **conjuntamente por los dos integrantes**, poniendo en común lo escuchado y acordando entre ambos los dolores, las ganancias y la pregunta priorizada.

---

## 1. Mapa de empatía

**Persona / usuario:** La directora de TurisData Canarias (alojamiento y experiencias turísticas en Canarias) · **Situación:** Quiere incorporar IA pero no sabe por dónde empezar; tiene datos de reservas, ocupación y reseñas y un presupuesto limitado para un piloto.

| Cuadrante | Anotaciones (una idea por línea; mejor frases textuales) |
|---|---|
| **Piensa y siente** | «No sé por dónde empezar con la IA». Quiere decidir bien antes de gastar dinero. Le preocupa que una máquina decida sin que ella lo sepa. **(?)** Miedo a que la IA sea cara y no dé resultados **(?)** |
| **Ve** | Reservas, ocupación y reseñas acumuladas sin explotar. Otras empresas del sector hablando de IA. Un piloto corto con presupuesto acotado. **(?)** Proveedores ofreciéndole soluciones que no entiende **(?)** |
| **Oye** | **(?)** Que la IA lo va a cambiar todo. **(?)** Que hay que «digitalizarse» ya. **(?)** Casos de empresas que se han quemado con proyectos de datos. **(?)** — completar con lo oído en la entrevista |
| **Dice y hace** | «Decidme qué cinco cosas podría hacer, cuáles primero, qué datos necesito y qué riesgos corro». «No quiero líos con los datos de mis clientes ni que una máquina decida sin que yo lo sepa». Pide un consejo claro, no códigos ni fórmulas. |
| **Dolores** | **Noches vacías por cancelaciones de última hora** (cita una **semana vacía en La Palma**). **Miles de reseñas** que nadie lee y quejas repetidas que se pierden. Datos de reservas **incompletos o poco limpios**. **(?)** No sabe a quién preguntar sin que le vendan algo **(?)** |
| **Ganancias** | Saber **por dónde empezar**. Un **criterio** para ordenar las opciones. Tranquilidad sobre **datos y decisiones automáticas**. Resultados visibles en un piloto corto. |

**Marcad aquí los dos dolores y las dos ganancias que vais a trabajar:**
- Dolor 1: ______________________ · Dolor 2: ______________________
- Ganancia 1: ______________________ · Ganancia 2: ______________________

---

## 2. Del mapa al punto de vista

> **[Persona]** necesita **[necesidad, verbo]** porque **[insight: lo que hemos descubierto]**.

**Borrador (a validar):**

> La directora de TurisData necesita **decidir con criterio por dónde empezar con la IA** porque **no puede permitirse gastar su único presupuesto de piloto en un proyecto que no ataque el problema más caro de su negocio ni que ponga en riesgo los datos de sus clientes**.

Comprobación: ¿la necesidad es un **verbo**? ✔ (decidir con criterio) · ¿el «porque» contiene algo que no era obvio? ✔ (el riesgo del presupuesto único y de los datos).

---

## 3. How might we (¿Cómo podríamos…?)

> **¿Cómo podríamos [verbo] [para quién] [para conseguir qué]?**

### Tabla de HMW

| Nº | Dolor o ganancia de origen | ¿Cómo podríamos…? |
|---|---|---|
| 1 | Dolor: noches vacías por cancelaciones de última hora | **¿Cómo podríamos avisar a recepción de las reservas con más riesgo de cancelarse para recuperar esas noches antes de perderlas?** |
| 2 | Dolor: miles de reseñas que nadie lee | ¿Cómo podríamos detectar las quejas que más se repiten para que la dirección actúe antes de que bajen la nota del alojamiento? |
| 3 | Ganancia: decidir con criterio y sin riesgo | ¿Cómo podríamos ordenar las oportunidades de IA para que la dirección elija la primera con impacto y datos a la vista? |
| 4 | [a completar con la entrevista] | |
| 5 | [a completar con la entrevista] | |

*(El Sprint 0 pide 3 preguntas HMW: marcad las tres que llevéis al repositorio.)*

### Priorización (puntuad de 1 a 5)

| HMW | Impacto para el usuario | Viabilidad con datos e IA | Aprendizaje | Total |
|---|---|---|---|---|
| 1 · Aviso de riesgo de cancelación | 5 | 4 | 4 | **13** |
| 2 · Quejas repetidas en las reseñas | 4 | 5 | 3 | **12** |
| 3 · Ordenar las oportunidades de IA | 4 | 5 | 3 | **12** |

**Priorizada: HMW 1 — «¿Cómo podríamos avisar a recepción de las reservas con más riesgo de cancelarse?»**
**Por qué:** ataca el dolor que la clienta cita con una pérdida concreta (la semana vacía en La Palma), los datos ya existen (reservas históricas con su etiqueta) y el riesgo ético se puede acotar porque el sistema **avisa** y no decide solo.

---

## 4. Pendiente de completar

- [ ] Sustituir el **borrador** del mapa por lo que se dijo en vuestra entrevista (sobre todo «Ve» y «Oye»).
- [ ] Marcar los 2 dolores y las 2 ganancias que trabajaréis.
- [ ] Validar la frase de punto de vista.
- [ ] Dejar exactamente **3 HMW** (las que hay + las que añadáis) y **1 priorizada** con su porqué.
