# Checklist de IA responsable · versión 1 · Equipo Azul

**Equipo:** Azul (Nauzet y Juanjo) · **Fecha:** 21/10/2026

**Qué es este documento.** Es la evaluación de riesgos éticos y legales de los **cinco casos de uso** del informe de oportunidades, hecha **antes de construir nada**. Es una herramienta del curso (módulo M8 «IA responsable»), no un formulario oficial: no sustituye el asesoramiento legal.

**Cómo se ha rellenado.** Nauzet y Juanjo han revisado los cinco casos **conjuntamente**, poniendo en común cada respuesta. Se responde **Sí (S) / No (N) / No aplica (NA) / No lo sé (?)** con una **evidencia o una acción**; un «No lo sé» se convierte en **riesgo abierto** y pasa a la tabla de riesgos del apartado 10.

**Qué va completo y qué resumido.** Los **dos casos priorizados (1 y 2)** llevan el checklist **completo**. Los otros tres llevan la versión resumida: ficha rápida (apartado 0), preguntas marcadas con **(★)** y semáforo justificado.

---

# Caso 1 · Aviso de riesgo de cancelación

**Caso evaluado:** Aviso de riesgo de cancelación · **Equipo:** Azul · **Fecha:** 21/10/2026 · **Revisado por:** el otro integrante del equipo

## 0. Ficha rápida del caso

| Pregunta | Respuesta |
|---|---|
| ¿Qué problema de negocio resuelve? | Las noches que se quedan vacías por cancelaciones de última hora y que ya no se pueden revender. |
| ¿Quién usa el resultado y quién se ve afectado por él? | Lo usa recepción y el responsable de reservas. Afecta al huésped cuya reserva recibe el aviso o la llamada. |
| ¿La IA **decide** o **apoya** a una persona que decide? | **Apoya.** Devuelve una probabilidad; una persona decide a quién contactar y qué ofrecer. |
| ¿Qué pasa si se equivoca? ¿quién sufre el error y cómo de grave es? | Falso positivo: se contacta a quien no iba a cancelar (molestia y oferta innecesaria). Falso negativo: no se detecta la cancelación y se pierde la noche. Gravedad **económica**, no de derechos. |

## 1. Propósito y proporcionalidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 1.1 (★) | ¿El problema es **real y está explicado** con datos o testimonios del cliente? | **S** | La clienta lo citó en la entrevista del Sprint 0 con un caso concreto: una semana vacía en La Palma. Es el dolor principal del reto. |
| 1.2 | ¿Es necesaria la IA o basta con una regla sencilla? | **S** | Una regla («tarifa flexible y mucha antelación») da una pista, pero el riesgo depende de varias variables a la vez. El modelo ordena la lista de llamadas; la regla se usará como referencia. |
| 1.3 (★) | ¿El beneficio esperado **justifica el riesgo** para las personas? | **S** | El beneficio es recuperar ingresos; el riesgo principal (trato desigual por país) se elimina quitando la variable. |
| 1.4 | ¿Hay una alternativa menos invasiva que consiga casi lo mismo? | **S** | Empezar con la regla simple y sin ninguna variable personal; solo se añade el modelo si mejora de forma medible. |

## 2. Datos y privacidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 2.1 (★) | ¿Sabemos **qué datos** usa, de dónde vienen y con qué **base legal**? | **?** | **Riesgo abierto:** los datos salen de los sistemas de reservas del cliente, pero hay que documentar campo por campo el origen y la base legal con su asesoría antes de entrenar. |
| 2.2 (★) | ¿Hay **datos personales**? ¿Se usan solo los necesarios? | **S** | Hay fechas de estancia, país e importe. **Minimizar:** no hacen falta el nombre ni el correo para predecir. |
| 2.3 | ¿Hay datos de **menores** o categorías especiales? | **N** | No se usan datos de salud, biometría ni creencias. |
| 2.4 (★) | ¿Se informa a las personas y se respeta la **finalidad** original? | **?** | **Riesgo abierto:** decidir si se informa al huésped de que su reserva se evalúa y añadirlo a la política de privacidad; no reutilizar los datos para otros fines. |
| 2.5 | ¿Están **anonimizados**? ¿Se definió el plazo de conservación? | **?** | **Riesgo abierto:** seudonimizar el identificador de reserva y fijar un plazo (por ejemplo, dos ejercicios). |
| 2.6 | ¿Se usan servicios de terceros o de IA en la nube? | **?** | **Riesgo abierto:** decidir si el modelo se aloja en la infraestructura del cliente; si es de un tercero, exigir contrato de encargado del tratamiento. |
| 2.7 | ¿Puede una persona ejercer sus derechos (acceso, rectificación, supresión, oposición)? | **?** | **Riesgo abierto:** definir el canal a través del cual se atienden estos derechos. |

## 3. Sesgo y equidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 3.1 (★) | ¿Los datos de entrenamiento **representan** a las personas a las que se aplicará? ¿quién falta? | **S** | El histórico cubre varios alojamientos y temporadas, pero hay que comprobar el reparto por año, canal y país: si falta una temporada atípica, el modelo fallará en ella. |
| 3.2 (★) | ¿Hay variables sensibles o **proxies**? | **S** | El **país de origen** actúa como sustituto de la nacionalidad. **Acción:** no usarlo para decidir y medir el modelo sin él. |
| 3.3 | ¿Se evaluará el rendimiento **por grupos**? | **S** | Medir *recall* y precisión por canal y por país; si hay diferencias injustificadas, se retira la variable. |
| 3.4 | ¿Las etiquetas reflejan una **realidad** o decisiones humanas anteriores? | **S** | «Cancelada» es un hecho registrado, no una opinión; el riesgo es que haya cancelaciones no registradas y queden como «no canceladas». |
| 3.5 | ¿Hay un plan si aparece un sesgo? | **S** | Corregir la variable, limitar el uso o retirar el modelo; queda anotado en el acta de revisión. |

## 4. Transparencia y explicabilidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 4.1 (★) | ¿Las personas saben que **interactúan con IA** o que una IA interviene? | **S** | El personal de recepción lo sabe (el panel indica que es una probabilidad del modelo). El huésped no interactúa con el sistema. |
| 4.2 | ¿Se puede **explicar** el resultado en lenguaje sencillo? | **S** | El panel muestra los tres factores que más pesan junto a la probabilidad. |
| 4.3 | ¿Se documenta **qué hace el sistema y qué no**? | **S** | Este checklist y el apartado de límites del informe. |
| 4.4 | ¿Los contenidos generados por IA están **etiquetados**? | **NA** | El sistema no genera contenido: solo puntúa reservas. |

## 5. Supervisión humana y decisiones automatizadas

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 5.1 (★) | ¿Hay una **persona con capacidad real** de revisar y cambiar el resultado? | **S** | Recepción decide a quién llama y qué ofrece; el aviso no bloquea ninguna reserva. |
| 5.2 (★) | ¿La decisión tiene efectos **significativos**? ¿Existe vía de reclamación? | **N** | No se rechazan reservas ni se cambian precios. El efecto es económico interno; aun así, recepción puede excluir una reserva del aviso. |
| 5.3 | ¿Se puede **desactivar** el sistema con rapidez? | **S** | Se apaga el panel sin afectar a la operación de reservas. |
| 5.4 | ¿Se forma al personal para que **no confíe ciegamente**? | **S** | Acción: 30 minutos de formación al inicio del piloto, dejando claro que es una probabilidad y no una certeza. |

## 6. Robustez, seguridad y calidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 6.1 | ¿Se ha **medido** el error con datos que el modelo no ha visto? | **N** | Todavía no: en el Sprint 1 no hay modelo. Plan: reservar un conjunto de test **por fechas** (entrenar con lo antiguo, evaluar con lo reciente) en el sprint 3. |
| 6.2 | ¿Se sabe qué pasa con datos raros, incompletos o de otro año? | **S** | Las reservas incompletas se marcan y el resultado se compara siempre con la referencia del año anterior. |
| 6.3 | ¿Hay medidas ante **ataques o abusos**? | **?** | **Riesgo abierto:** el panel solo lo usa el personal con cuenta; falta definir el control de accesos y el registro de quién consulta qué. |
| 6.4 | ¿Está previsto **monitorizar** el sistema tras ponerlo en marcha? | **S** | Acción: revisión mensual de los aciertos y de la proporción de avisos. |

## 7. Impacto social y ambiental

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 7.1 | ¿Cómo afecta a las **personas empleadas**? | **S** | Cambia la tarea de recepción (prioriza llamadas), no elimina puestos; exige formación. |
| 7.2 | ¿Puede tener un efecto negativo en el **territorio o la comunidad**? | **N** | No influye en precios de vivienda ni en la presión turística. |
| 7.3 | ¿Es proporcionado el **coste de computación** y energía? | **S** | Modelos tabulares pequeños: coste bajo frente al beneficio. |

## 8. Normativa (orientación)

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 8.1 (★) | ¿Aplica el **RGPD/LOPDGDD**? ¿Hace falta una evaluación de impacto? | **S** | Aplica el RGPD (datos de reservas). La evaluación de impacto probablemente no es necesaria por el tipo de tratamiento, pero hay que confirmarlo con la asesoría del cliente. |
| 8.2 (★) | Nivel de riesgo aproximado según el **AI Act** | **S** | **Mínimo** (orientativo): apoya gestión interna y no está en un ámbito de alto riesgo. Verificar. |
| 8.3 | ¿Qué obligaciones se aplican y **desde cuándo**? | **?** | **Riesgo abierto:** los plazos son escalonados; comprobar el calendario vigente en la fuente oficial antes de dar una fecha. |
| 8.4 | ¿Hay otras normas (consumo, propiedad intelectual, sectoriales)? | **S** | La política de cancelación es contractual: el aviso no puede contradecirla. |

## 9. Gobernanza y responsabilidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 9.1 (★) | ¿Hay una **persona responsable** del sistema y de sus efectos? | **S** | Acción: la dirección de TurisData designa a una persona responsable; en el piloto, el responsable de reservas. |
| 9.2 | ¿Se registra quién decidió qué y cuándo? | **S** | Acción: versionar datos y modelo y registrar el uso del panel. |
| 9.3 | ¿Hay un canal para **quejas y errores**? | **?** | **Riesgo abierto:** usar el canal de atención al cliente existente y registrar los avisos que resulten erróneos. |
| 9.4 | ¿Se ha pedido opinión a las **personas afectadas**? | **N** | No se ha consultado aún a recepción ni a huéspedes. Acción: sesión de 30 minutos con recepción antes del piloto. |

## 10. Resultado

**Tabla de riesgos**

| Riesgo | Probabilidad (B/M/A) | Impacto (B/M/A) | Medida propuesta | Responsable |
|---|---|---|---|---|
| Origen y base legal de los datos sin documentar (2.1) | M | A | Documentarlo campo por campo con la asesoría antes de entrenar | Dirección de TurisData |
| Información al huésped y plazo de conservación sin decidir (2.4, 2.5) | M | M | Añadir una línea a la política de privacidad y fijar dos ejercicios | Dirección + asesoría |
| Trato desigual por usar el país de origen (3.2) | M | A | No usar la variable para decidir y medir los aciertos por grupos | Equipo Azul |
| Error aún no medido con datos no vistos (6.1) | A | M | Conjunto de test por fechas en el sprint 3 | Equipo Azul |
| Responsable y canal de quejas sin designar (9.1, 9.3) | M | M | Designar responsable y usar el canal de atención existente | Dirección de TurisData |

**Semáforo:** [ ] Verde · **[x] Ámbar (avanzar con medidas)** · [ ] Rojo

**Justificación en 3 líneas:** El caso ataca el dolor más caro y la persona sigue decidiendo. Se puede avanzar si se retira el país de origen como variable de decisión, se documenta la base legal y se mide el error antes de usarlo. Nada de esto bloquea el piloto, pero todo debe quedar hecho antes de la primera versión en uso.

**Qué actualizaremos en el proyecto final:** la medición del error por grupos, el plazo de conservación de datos y la formación de recepción.

---

# Caso 2 · Asistente de políticas del alojamiento

**Caso evaluado:** Asistente de políticas del alojamiento · **Equipo:** Azul · **Fecha:** 21/10/2026 · **Revisado por:** el otro integrante del equipo

## 0. Ficha rápida del caso

| Pregunta | Respuesta |
|---|---|
| ¿Qué problema de negocio resuelve? | Recepción responde cientos de veces lo mismo (mascotas, check-in, cancelación) y fuera de horario nadie contesta. |
| ¿Quién usa el resultado y quién se ve afectado por él? | Lo usa recepción y lo recibe el huésped. Afecta directamente al huésped que lee la respuesta. |
| ¿La IA **decide** o **apoya** a una persona que decide? | **Apoya:** informa sobre la política. No decide contratos, pagos ni cancelaciones. |
| ¿Qué pasa si se equivoca? ¿quién sufre el error y cómo de grave es? | El huésped recibe una condición falsa (por ejemplo, que se admiten mascotas) y puede reclamar. Gravedad **media**. |

## 1. Propósito y proporcionalidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 1.1 (★) | ¿El problema es **real y está explicado** con datos o testimonios del cliente? | **S** | La repetición de dudas y la falta de atención fuera de horario están descritas en el material del curso para este caso. |
| 1.2 | ¿Es necesaria la IA o basta con una regla sencilla? | **S** | Para veinte preguntas fijas bastaría una FAQ. La IA aporta cuando la pregunta llega redactada de mil formas distintas; la FAQ se mantiene como respaldo. |
| 1.3 (★) | ¿El beneficio esperado **justifica el riesgo** para las personas? | **S** | Ahorra tiempo diario y mejora la respuesta; el riesgo se controla respondiendo solo con el documento y citándolo. |
| 1.4 | ¿Hay una alternativa menos invasiva que consiga casi lo mismo? | **S** | Una FAQ con las preguntas más frecuentes resuelve la mayoría de los casos sin IA y sin coste. |

## 2. Datos y privacidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 2.1 (★) | ¿Sabemos **qué datos** usa, de dónde vienen y con qué **base legal**? | **S** | El documento de política es del cliente y se entrega al huésped; las preguntas de referencia se recogen del propio cliente. |
| 2.2 (★) | ¿Hay **datos personales**? ¿Se usan solo los necesarios? | **S** | No hace falta identificar al huésped para responder. **Minimizar:** no pedir nombre ni número de reserva y no guardar el texto de las consultas más de lo necesario. |
| 2.3 | ¿Hay datos de **menores** o categorías especiales? | **N** | No se piden. Si alguien escribe sobre su salud, esa información no debe guardarse. |
| 2.4 (★) | ¿Se informa a las personas y se respeta la **finalidad** original? | **S** | La finalidad es informar sobre la política del alojamiento; las consultas no se usan para otra cosa. |
| 2.5 | ¿Están **anonimizados**? ¿Se definió el plazo de conservación? | **?** | **Riesgo abierto:** fijar un plazo corto para las conversaciones y borrar cualquier dato personal que aparezca en ellas. |
| 2.6 | ¿Se usan servicios de terceros o de IA en la nube? | **S** | Sí si se usa un modelo de lenguaje alojado fuera: exigir contrato de encargado del tratamiento y que **no se entrene con los datos del cliente**. |
| 2.7 | ¿Puede una persona ejercer sus derechos (acceso, rectificación, supresión, oposición)? | **S** | Acción: canal de contacto para corregir o borrar una consulta. |

## 3. Sesgo y equidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 3.1 (★) | ¿Los datos de entrenamiento **representan** a las personas a las que se aplicará? ¿quién falta? | **S** | El asistente se apoya en el documento de política, que cubre todos los alojamientos; no depende de grupos de personas. |
| 3.2 (★) | ¿Hay variables sensibles o **proxies**? | **N** | No se usan variables de personas. El riesgo aquí es de **contenido**, no de grupos. |
| 3.3 | ¿Se evaluará el rendimiento **por grupos**? | **NA** | Se evalúa por **tipo de pregunta**, no por grupos de personas. |
| 3.4 | ¿Las etiquetas reflejan una **realidad** o decisiones humanas anteriores? | **N** | No hay etiquetas propias: se parte de un modelo preentrenado y del documento oficial. |
| 3.5 | ¿Hay un plan si aparece un sesgo? | **S** | Si responde mal de forma sistemática a un tipo de pregunta, se retira el asistente y se vuelve a la FAQ. |

## 4. Transparencia y explicabilidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 4.1 (★) | ¿Las personas saben que **interactúan con IA**? | **S** | El asistente avisa de que es una IA, de que responde con el documento oficial y de que puede pasar a una persona. |
| 4.2 | ¿Se puede **explicar** el resultado en lenguaje sencillo? | **S** | Cita el fragmento del documento del que sale la respuesta. |
| 4.3 | ¿Se documenta **qué hace el sistema y qué no**? | **S** | Solo responde con el documento; si la respuesta no está, lo dice y deriva. |
| 4.4 | ¿Los contenidos generados por IA están **etiquetados**? | **S** | La respuesta se identifica como respuesta automática del asistente. |

## 5. Supervisión humana y decisiones automatizadas

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 5.1 (★) | ¿Hay una **persona con capacidad real** de revisar y cambiar el resultado? | **S** | Recepción revisa las conversaciones dudosas y el huésped puede pedir una persona en cualquier momento. |
| 5.2 (★) | ¿La decisión tiene efectos **significativos**? ¿Existe vía de reclamación? | **N** | Informa, no adopta decisiones. Si la información es errónea, queda la reclamación por atención al cliente. |
| 5.3 | ¿Se puede **desactivar** el sistema con rapidez? | **S** | Se desactiva y queda solo la FAQ. |
| 5.4 | ¿Se forma al personal para que **no confíe ciegamente**? | **S** | Acción: formar a recepción para revisar y corregir respuestas. |

## 6. Robustez, seguridad y calidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 6.1 | ¿Se ha **medido** el error con datos que el modelo no ha visto? | **N** | Todavía no. Plan: banco de 50 preguntas reales con respuesta correcta conocida, y evaluar antes de abrirlo a los huéspedes. |
| 6.2 | ¿Se sabe qué pasa con datos raros, incompletos o de otro año? | **S** | Si preguntan algo que no está en el documento, debe decir que no lo sabe y derivar a una persona. |
| 6.3 | ¿Hay medidas ante **ataques o abusos**? | **?** | **Riesgo abierto:** inyección de instrucciones (que alguien le pida ignorar el documento). Medida: sin acceso a datos internos y con el papel limitado a responder con el documento. |
| 6.4 | ¿Está previsto **monitorizar** el sistema tras ponerlo en marcha? | **S** | Acción: revisar cada semana las respuestas marcadas como incorrectas. |

## 7. Impacto social y ambiental

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 7.1 | ¿Cómo afecta a las **personas empleadas**? | **S** | Libera tiempo de recepción para tareas de más valor; no elimina puestos. |
| 7.2 | ¿Puede tener un efecto negativo en el **territorio o la comunidad**? | **N** | No aplica. |
| 7.3 | ¿Es proporcionado el **coste de computación** y energía? | **S** | Un modelo de lenguaje consume más que una regla, pero sustituye a muchas consultas repetidas. Acción: usar el modelo más pequeño que dé calidad suficiente. |

## 8. Normativa (orientación)

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 8.1 (★) | ¿Aplica el **RGPD/LOPDGDD**? ¿Hace falta una evaluación de impacto? | **S** | Aplica si se guardan las conversaciones. Medida: no pedir datos personales y borrarlas en un plazo corto. |
| 8.2 (★) | Nivel de riesgo aproximado según el **AI Act** | **S** | **Limitado**: obligación de transparencia (decir que es una IA). Orientativo; verificar. |
| 8.3 | ¿Qué obligaciones se aplican y **desde cuándo**? | **?** | **Riesgo abierto:** calendario escalonado; comprobar la fuente oficial antes de dar fechas. |
| 8.4 | ¿Hay otras normas (consumo, propiedad intelectual, sectoriales)? | **S** | Las condiciones del contrato de alojamiento: la respuesta no puede contradecir la política contractual. |

## 9. Gobernanza y responsabilidad

| # | Pregunta | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 9.1 (★) | ¿Hay una **persona responsable** del sistema y de sus efectos? | **S** | Acción: el responsable de atención al cliente es el dueño del sistema y de su contenido. |
| 9.2 | ¿Se registra quién decidió qué y cuándo? | **S** | Acción: versionar el documento y el modelo, y guardar la versión usada en cada respuesta. |
| 9.3 | ¿Hay un canal para **quejas y errores**? | **S** | El propio botón de derivar a una persona y el canal de reclamación existente. |
| 9.4 | ¿Se ha pedido opinión a las **personas afectadas**? | **N** | No se ha consultado aún a recepción ni a huéspedes. Acción: probarlo con dos personas de recepción antes de abrirlo. |

## 10. Resultado

**Tabla de riesgos**

| Riesgo | Probabilidad (B/M/A) | Impacto (B/M/A) | Medida propuesta | Responsable |
|---|---|---|---|---|
| Respuesta inventada (alucinación) | A | A | Responder solo con el documento, citar la fuente y derivar a una persona | Equipo Azul |
| Datos personales dentro de las preguntas | M | M | No pedir identificación, borrar conversaciones y fijar plazo | Dirección de TurisData |
| Inyección de instrucciones | B | M | Sin acceso a datos internos; papel limitado a responder con el documento | Equipo Azul |
| Documento de política cambiado y asistente sin actualizar | A | M | Versionar el documento y revisar el asistente cuando cambie | Recepción |
| Modelo en la nube entrenado con datos del cliente | M | M | Contrato de encargado y desactivar el entrenamiento con esos datos | Dirección de TurisData |

**Semáforo:** [ ] Verde · **[x] Ámbar (avanzar con medidas)** · [ ] Rojo

**Justificación en 3 líneas:** Ahorra tiempo real en recepción y el documento para responder ya existe. Es ámbar por un único riesgo serio: que invente una condición que no está en el documento. Se controla limitando la respuesta al documento, citando siempre y ofreciendo el paso a una persona.

**Qué actualizaremos en el proyecto final:** el banco de preguntas de evaluación, la medida contra la inyección de instrucciones y el plazo de borrado de las conversaciones.

---

# Casos 3, 4 y 5 · Evaluación resumida

## Caso 3 · Previsión de ocupación a 30 días

**Ficha rápida**

| Pregunta | Respuesta |
|---|---|
| ¿Qué problema de negocio resuelve? | Sin saber cuánta gente viene, el personal, las compras y los precios se deciden a ojo. |
| ¿Quién usa el resultado y quién se ve afectado? | Lo usa la dirección y operaciones; afecta al personal (turnos) y al servicio que recibe el huésped. |
| ¿La IA **decide** o **apoya**? | **Apoya:** la decisión de contratar la toma una persona. |
| ¿Qué pasa si se equivoca? | Se contrata de más o de menos: coste económico y de servicio, corregible en días. |

| # | Pregunta (★) | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 1.1 | ¿El problema es real y está explicado? | **S** | La clienta quiere anticipar la ocupación; es uno de los casos de uso típicos del material del curso. |
| 1.3 | ¿El beneficio justifica el riesgo? | **S** | Mejora el dimensionado de personal y compras; el error es visible y se corrige. |
| 2.1 | ¿Sabemos qué datos usa y de dónde vienen? | **S** | Histórico diario de ocupación del propio cliente más el calendario. |
| 2.2 | ¿Hay datos personales? ¿se usan los necesarios? | **S** | La ocupación **agregada** no identifica a nadie. Si se baja al detalle de reserva, hay fechas: minimizar. |
| 2.4 | ¿Se informa y se respeta la finalidad? | **S** | Finalidad de gestión interna; no se reutilizan los datos para otra cosa. |
| 3.1 | ¿Los datos representan a quien se aplicará? | **S** | Hay que comprobar que el histórico incluye temporada alta y baja y años distintos. |
| 3.2 | ¿Hay variables sensibles o proxies? | **N** | No se necesitan variables de personas. |
| 4.1 | ¿Se sabe que interviene una IA? | **S** | El informe indica que es una previsión estadística, no un dato exacto. |
| 5.1 | ¿Hay una persona que revisa y puede cambiar el resultado? | **S** | Operaciones decide la contratación; la previsión solo orienta. |
| 5.2 | ¿Efectos significativos? ¿vía de reclamación? | **S** | Afecta a turnos de personal: la previsión **no** puede ser la única fuente de la decisión. |
| 8.1 | ¿Aplica el RGPD? | **S** | Con datos agregados, la exposición es mínima. |
| 8.2 | Nivel del AI Act | **S** | **Mínimo** (orientativo). |
| 9.1 | ¿Hay persona responsable? | **S** | Acción: responsable de operaciones. |

**Semáforo:** 🟢 **Verde** — usa datos agregados del propio cliente y no decide nada por sí sola. Se mantiene la medida de comparar siempre con la referencia del año anterior.

## Caso 4 · Recordatorio del fin de la cancelación gratuita (propio, sin IA)

**Ficha rápida**

| Pregunta | Respuesta |
|---|---|
| ¿Qué problema de negocio resuelve? | Muchas reservas dudosas se pierden sin intentar nada: cuando el huésped cancela, ya no hay tiempo de reaccionar. |
| ¿Quién usa el resultado y quién se ve afectado? | Lo configura reservas; afecta al huésped que recibe el correo. |
| ¿La IA **decide** o **apoya**? | **No hay IA:** una regla de calendario envía un aviso y una persona decide qué ofrecer. |
| ¿Qué pasa si se equivoca? | Se envía un aviso a quien no correspondía o con un dato erróneo: molestia, gravedad baja. |

| # | Pregunta (★) | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 1.1 | ¿El problema es real y está explicado? | **S** | La pérdida de reservas sin reaccionar está descrita en el material del curso como caso sin IA. |
| 1.3 | ¿El beneficio justifica el riesgo? | **S** | Coste casi nulo y riesgo bajo: solo un correo informativo. |
| 2.1 | ¿Sabemos qué datos usa? | **S** | Fecha de reserva, fecha de llegada y política de cancelación. |
| 2.2 | ¿Hay datos personales? | **S** | El correo electrónico. Minimizar: no incluir importes ni datos de otras personas. |
| 2.4 | ¿Se informa y se respeta la finalidad? | **S** | La finalidad es gestionar la reserva, que es la del propio contrato. |
| 3.1 | ¿Los datos representan a quien se aplicará? | **NA** | No hay modelo ni datos de entrenamiento: la regla se aplica siempre igual. |
| 3.2 | ¿Hay variables sensibles o proxies? | **N** | No se usan variables de personas. |
| 4.1 | ¿Se sabe que interviene una IA? | **S** | No es IA, pero el correo se identifica como aviso automático del alojamiento. |
| 5.1 | ¿Hay una persona que revisa y puede cambiar el resultado? | **S** | Reservas puede excluir una reserva concreta del envío. |
| 5.2 | ¿Efectos significativos? ¿vía de reclamación? | **N** | Aviso informativo con opción de baja. |
| 8.1 | ¿Aplica el RGPD? | **S** | Sí, por el correo electrónico y las comunicaciones. |
| 8.2 | Nivel del AI Act | **NA** | No es un sistema de IA. |
| 9.1 | ¿Hay persona responsable? | **S** | Responsable de reservas. |

**Semáforo:** 🟢 **Verde** — es una regla de calendario con datos que ya existen. El único riesgo real es la fatiga de mensajes, y se corrige con un límite de avisos y una baja clara.

## Caso 5 · Verificación fotográfica del apartamento tras la limpieza (propio)

**Ficha rápida**

| Pregunta | Respuesta |
|---|---|
| ¿Qué problema de negocio resuelve? | Las quejas por limpieza se descubren en la reseña, cuando ya no tienen arreglo. |
| ¿Quién usa el resultado y quién se ve afectado? | Lo usa el equipo de calidad; afecta al personal de limpieza (se revisa su trabajo) y al huésped. |
| ¿La IA **decide** o **apoya**? | **Apoya:** avisa para que una persona revise; no bloquea nada. |
| ¿Qué pasa si se equivoca? | Falso «correcto»: el huésped entra en una estancia sucia. Falso «incorrecto»: una revisión innecesaria. Gravedad media. |

| # | Pregunta (★) | S/N/NA/? | Evidencia o acción |
|---|---|---|---|
| 1.1 | ¿El problema es real y está explicado? | **S** | La limpieza aparece como tema de queja en el material del curso (ruido, limpieza, wifi) y la clienta señaló que las reseñas no se leen. |
| 1.3 | ¿El beneficio justifica el riesgo? | **S** | Evita reseñas negativas; el riesgo laboral se controla usando el resultado para ayudar, no para sancionar. |
| 2.1 | ¿Sabemos qué datos usa? | **S** | Fotos de las estancias del cliente, tomadas por su propio personal. |
| 2.2 | ¿Hay datos personales? | **S** | Las fotos pueden incluir personas (limpieza o huéspedes). Acción: no fotografiar personas y borrar caras si aparecen. |
| 2.4 | ¿Se informa y se respeta la finalidad? | **S** | Finalidad de control de calidad interno; se informa al personal de que se hacen fotos y para qué. |
| 3.1 | ¿Los datos representan a quien se aplicará? | **S** | Las fotos deben cubrir tipos de estancia e iluminación distintos. |
| 3.2 | ¿Hay variables sensibles o proxies? | **N** | No se usan variables de personas; el riesgo es de tipo de estancia. |
| 4.1 | ¿Se sabe que interviene una IA? | **S** | El personal de limpieza y calidad lo sabe. |
| 5.1 | ¿Hay una persona que revisa y puede cambiar el resultado? | **S** | Calidad revisa y decide; el sistema solo sugiere. |
| 5.2 | ¿Efectos significativos? ¿vía de reclamación? | **S** | Evalúa el trabajo de personas: en el piloto **no** se usará para sancionar, y debe haber forma de impugnar un aviso. |
| 8.1 | ¿Aplica el RGPD? | **S** | Sí, si aparecen personas en las fotos (dato personal). |
| 8.2 | Nivel del AI Act | **S** | **Mínimo** si es solo control de calidad interno (orientativo; verificar). |
| 9.1 | ¿Hay persona responsable? | **S** | Responsable de calidad. |

**Semáforo:** 🟡 **Ámbar** — el riesgo no es técnico, es laboral: usar una cámara para revisar el trabajo de personas exige informarles, no sancionar con el resultado durante el piloto y dejar claro que es una sugerencia.

---

*Checklist revisado conjuntamente por Nauzet y Juanjo. Es la versión 1: en el proyecto final se actualizará con las medidas ya aplicadas y cómo se evaluaron.*
