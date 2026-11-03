# Autoevaluación y coevaluación · «Auditoría de oportunidades de IA»

**Equipo:** Azul · **Fecha:** 21/10/2026

> Trabajo realizado conjuntamente con Juanjo, intercambiando los roles. Esta hoja recoge mi valoración personal del trabajo común.

---

## 1. Autoevaluación

**Nombre:** Nauzet

**Repaso rápido**

| Pregunta | Mi respuesta |
|---|---|
| ¿Los 7 apartados del informe están, en 2–3 páginas? | Sí |
| ¿Hay 5 casos con modalidad, aprendizaje, familia de algoritmos y datos? | Sí |
| ¿Al menos 3 modalidades y 2 casos propios? | Sí: datos tabulares, lenguaje y visión; los casos 4 y 5 son propios |
| ¿Hay un caso que no necesita IA, justificado? | Sí, el caso 4 (recordatorio con regla de calendario) |
| ¿Cada caso tiene al menos 1 riesgo específico en el checklist? | Sí, uno por caso con su medida |
| ¿Otra persona ha leído el informe y entiende la recomendación? | Sí: Juanjo revisó los apartados que no había redactado él y la recomendación se entiende |
| ¿Hay declaración de uso de IA? | Sí, en el apartado «Uso de IA» del informe y en el README |

**Me puntúo de 1 a 4 en cada criterio de la rúbrica:**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | Los cinco casos están clasificados y justificados, y en ninguno se confunde la modalidad con el tipo de aprendizaje | Comprobar con el cliente la calidad real de los datos de reservas y detectar entonces riesgos técnicos como la fuga de datos o el desbalanceo |
| Reproducibilidad | 3 | El criterio de priorización está escrito y cualquiera puede repetir el orden de los cinco casos | Dejar también por escrito cómo se descartaron los casos que no entraron, no solo los cinco elegidos |
| Análisis y comunicación al cliente | 3 | El resumen ejecutivo se entiende sin jerga y termina con una recomendación concreta con su siguiente paso | Añadir el coste orientativo del piloto, que es lo primero que preguntaría la dirección |
| IA responsable | 3 | Cada caso tiene un riesgo específico con una medida concreta, no una frase genérica sobre el RGPD | Cerrar los riesgos que han quedado abiertos en el checklist antes de la primera versión en uso |

- **Lo que más me costó fue** ordenar los cinco casos por impacto y facilidad, porque no tenemos datos reales del cliente y la facilidad dependía de si los datos existen y están limpios, que es justo lo que no hemos podido comprobar.
- **He usado IA para** contrastar ideas de casos de uso y revisar la redacción, y lo que he comprobado a mano es la clasificación de cada caso (modalidad, tipo de aprendizaje y familia de algoritmos) y los riesgos del checklist, que he revisado punto por punto con Juanjo.

---

## 2. Coevaluación

**Trabajo revisado de:** Juanjo (revisión cruzada entre los dos integrantes) · **Revisado por:** Nauzet
*(Si el docente asigna otro equipo en la review, se cambia esta línea.)*

| Entregable | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `informe_oportunidades.md` | ✔ | Los siete apartados están y la tabla de cinco casos se lee de un vistazo; el criterio de priorización queda claro |
| `checklist_etico.md` | ✔ | Los dos casos priorizados van completos y los otros tres resumidos como pide la plantilla; cada caso tiene su semáforo justificado |
| `README.md` | ✔ | Explica qué se entrega y cómo revisarlo sin ayuda |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | 3 | Las modalidades y los tipos de aprendizaje están bien puestos y el caso sin IA se justifica |
| Reproducibilidad | 3 | Con el criterio de priorización escrito se puede repetir el orden |
| Análisis y comunicación al cliente | 3 | La recomendación es accionable y cabe en cinco líneas |
| IA responsable | 3 | Los riesgos son específicos de cada caso y llevan medida y responsable |

- **Lo que está muy bien:** el caso 2 (asistente de políticas) está acotado a responder solo con el documento oficial y a derivar a una persona. Es el riesgo que más fácil se nos escapaba y quedó bien cerrado.
- **Lo que yo cambiaría, y por qué:** añadiría una línea en el informe diciendo qué pasaría si el cliente no tiene dos años de reservas limpios. El caso 1 depende de eso y ahora mismo solo aparece en el apartado de límites.
