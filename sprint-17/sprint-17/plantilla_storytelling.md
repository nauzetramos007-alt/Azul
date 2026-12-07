# Plantilla de storytelling · Asistente de FP · EQUIPO AZUL · Nauzet y Juanjo

**Curso:** IFCD107 · **Brief:** 3 · Asistente de FP (orientación sobre ciclos)
**Sprint 17 · Reto «La defensa»** · Ensayo general 11/12/2026 · **Defensa final 14/12/2026**
**Ficheros que acompañan a esta plantilla:** `presentacion_defensa.pdf` (**12 diapositivas**) ·
`guion_defensa.md` (opcional) · `presentacion_reserva.pdf` (**extra: 11 páginas, portada + R-02 … R-11**) · una
`autoevaluacion_*.md` por persona

---

## 0 · Cómo se lee este documento

> **De dónde sale cada cifra.** Todas las cifras de esta plantilla y de la presentación están copiadas de la
> **documentación congelada del Sprint 16**: `docs/memoria_tecnica.pdf` (12 páginas), `docs/model_card.md`,
> `docs/riesgos_eticos.md`, `modelo/metricas_s16.json` y `modelo/metadatos.json`, más las figuras y la tabla de
> subgrupos del cuaderno `notebooks/04_evaluacion.ipynb`. **Este sprint no produce resultados nuevos: solo los
> cuenta.** El apartado **9 bis** traza una a una las cifras que aparecen en la defensa.
>
> **Qué se distingue siempre, y se dice en voz alta:**
>
> | | Qué es | Cómo se presenta |
> |---|---|---|
> | **Resultado medido** | Lo que se obtuvo en el test de 16 preguntas del Sprint 16 | «acierta 10 de 16» |
> | **Referencia no sesgada** | El modelo congelado en S15, elegido antes de abrir el test | «43,8 %» |
> | **Comparación condicionada** | La mejora de S16, diseñada con los fallos de ese mismo test | «62,5 %, condicionado» |
> | **Objetivo no alcanzado** | El 80 % de acierto pactado en S14 | «pedíamos 80 %, no llegamos» |
> | **Propuesta sin medir** | Los cuatro peldaños hacia el 80 % | «propuesta: no está medido» |

**Lo que se entrega en `sprint-17/`:** `presentacion_defensa.pdf`, esta plantilla y **una hoja de autoevaluación
por persona** (2 + 2 = 4 ficheros). Además se suben, porque los hemos hecho, `guion_defensa.md` y
`presentacion_reserva.pdf` (6 ficheros en total). **El vídeo del plan B no se sube**: se lleva en el ordenador
de la defensa, como pide el sprint.

---

## 1 · Audiencia

| Pregunta | Respuesta |
|---|---|
| ¿Quién escucha? (cliente, directivos, tribunal, compañeros) | El **tribunal** de la defensa final: el docente y, si procede, otras personas invitadas. **Nadie del tribunal es técnico.** El «cliente» es quien decidiría si se usa el asistente o no. |
| ¿Qué saben ya del tema? ¿Qué **no** saben? | Saben qué es la Formación Profesional y cómo se busca un ciclo (lo han hecho o lo han visto hacer). **No saben** qué es TF-IDF, un umbral de abstención, una partición de test, un intervalo de confianza ni por qué una mejora puede estar «condicionada». |
| ¿Qué decisión tienen que tomar o qué quieren entender? | Si el asistente **se puede usar, para qué exactamente y con qué precaución**, y si el trabajo del equipo es honesto con sus resultados. |
| ¿Qué les preocupa? (coste, riesgo, tiempo, confianza) | Que la herramienta **se equivoque con una persona real** (un requisito, un código, una salida profesional) y que les vendamos humo con un porcentaje. |
| ¿Qué palabras técnicas hay que **traducir**? | Las de la tabla de abajo. |

**Tabla de traducción (el mínimo son 4; aquí van 8, y las ocho se usan en la defensa):**

| Término técnico | Frase que entiende la audiencia |
|---|---|
| **TF-IDF / recuperación léxica** | «Un buscador que puntúa los 223 títulos por las palabras que comparten con tu pregunta.» |
| **Clasificador de alcance (umbral 0,5221)** | «Una segunda pieza que decide si la pregunta se puede contestar con el catálogo. Si su confianza no llega a 0,52, responde “No consta”.» |
| **Alucinación** | «Inventarse un dato oficial. En las 16 preguntas de su banco de prueba no lo hizo ninguna vez.» |
| **Baseline (Sprint 14)** | «El método sencillo de antes —buscar por palabras— con el que comparamos: acertaba 4 de 16.» |
| **Mitigación M-4** | «Una regla nueva: si tú nombras el ciclo entre comillas, manda tu cita y no lo que adivine el buscador.» |
| **Validación cruzada 5×3** | «Partir las 24 preguntas de ensayo en cinco grupos y probar quince veces, para no creerse el resultado de una sola vez.» |
| **Comparación condicionada** | «Medimos la mejora con el mismo examen del que habíamos sacado los errores: es un dato real de ese examen, pero no promete nota en uno nuevo.» |
| **Intervalo de confianza** | «El margen de error. Con 16 preguntas es tan ancho que dos resultados distintos caben dentro del mismo margen.» |

---

## 2 · Mensaje único

> **Una sola frase** que la audiencia pueda repetir mañana.
> Fórmula: *«Recomendamos [acción] porque [evidencia principal], lo que supone [beneficio cuantificado], con la precaución de [límite clave].»*

**Nuestro mensaje único:**

> «Recomendamos usar el asistente para **verificar** el catálogo oficial de FP, **no para decidir**: en su banco
> de prueba **no inventa ninguna respuesta y acierta 10 de 16**, así que cada dato se comprueba en la ficha
> oficial.»

*Cómo se descompone en la fórmula:*

| Pieza | Contenido |
|---|---|
| **Acción** | usar el asistente para verificar, nunca para decidir |
| **Evidencia principal** | **0 respuestas inventadas en las 16 preguntas del test** y **10/16 aciertos** en el único test disponible |
| **Beneficio** | pasar de **tres fuentes oficiales a una consulta con la cita delante** |
| **Precaución** | **no alcanza el 80 %** pactado y el 62,5 % es una **comparación condicionada**, no una validación independiente |

> **Por qué la frase dice «en su banco de prueba».** El «cero invenciones» es un resultado de las **16 preguntas
> del test**, no una garantía para cualquier consulta. La frase lo dice para no prometer de más: quien la repita
> mañana no estará afirmando que el sistema nunca se equivoca, sino lo que se midió.

**Test del ascensor (20 segundos):** decir la frase en voz alta a alguien que no conoce el proyecto y comprobar
si la repite con sus palabras.

> ⏳ **Sin comprobar.** No se ha hecho todavía con una persona ajena al equipo, así que **no se marca ni «sí» ni
> «no»**. La casilla se marca cuando se haga; hasta entonces es el único requisito del mensaje que queda sin
> verificar. Se hará en el ensayo del 11/12 con alguien del otro equipo.

---

## 3 · Pirámide de la comunicación (de arriba abajo)

La **conclusión primero**. Después, tres argumentos. Después, la evidencia de cada argumento.

```
                          CONCLUSIÓN / RECOMENDACIÓN
                     «Verificar, no decidir: 0 invenciones
                        y 10 de 16 en su banco de prueba»
       ┌──────────────────────┬──────────────────────┬──────────────────────┐
   ARGUMENTO 1              ARGUMENTO 2              ARGUMENTO 3
   por qué importa          cómo lo sabemos          qué límites y qué proponemos
   (3 webs → 1 consulta)    (4 → 7 → 10 de 16)       (80 % no alcanzado; ruta)
       │                        │                        │
   Evidencia                Evidencia                Evidencia
   223 títulos, 2 501       métrica congelada,       R-08, R-09, R-16;
   requisitos               test reservado           techo 30/40
```

| Nivel | Contenido | Evidencia (figura / tabla de la documentación del S16) |
|---|---|---|
| **Conclusión** | Usar el asistente para verificar el catálogo oficial, nunca para decidir: en su banco de prueba no inventa ninguna respuesta y acierta 10 de 16. | El mensaje único. Memoria §0 y §13. Ilustración `C05`. |
| **Argumento 1** (por qué importa: problema y valor) | Hoy una duda de FP exige abrir **tres fuentes con formatos distintos** (catálogo del Ministerio, ficha de TodoFP, real decreto del BOE). El asistente lo resuelve en **una consulta con la cita oficial delante**. | Memoria §0, §1 y §3: **223 enseñanzas**, **27 familias**, **2 501 requisitos**, **100 % de cobertura**. Ilustraciones `C03` y `C07`. |
| **Argumento 2** (cómo lo sabemos: método y resultados) | No lo decimos porque funcione: lo medimos contra un banco de **40 preguntas** con una partición **24/16 fijada antes de medir**. El acierto va de **4/16 (25,0 %)** a **7/16 (43,8 %)** y a **10/16 (62,5 %)** con la corrección M-4, **sin contestar ninguna pregunta más** y con **0 respuestas inventadas**. | Memoria §4, §5 y §8; `modelo/metricas_s16.json` (`antes.test`, `despues.test`, `test_ic95`); `model_card.md` §5. Ilustraciones `C04` y `C05`. |
| **Argumento 3** (qué límites y riesgos hay, y qué proponemos) | **No llega al 80 %**, **no sabe contar ni listar** (0/4; techo de la métrica 30/40) y la mejora del 62,5 % es **condicionada**. Proponemos usarlo para verificar, comprobar siempre en la ficha oficial y, para llegar al 80 %, **cambiar el instrumento y el lector antes que el modelo**. | Memoria §6, §7, §8 y §13; `riesgos_eticos.md` **R-08, R-09 y R-16**; `model_card.md` §6 y §8. Ilustraciones `C06`, `C08` y `C10`. |

**Regla de agrupación:** si un dato no sostiene un argumento, **se queda fuera** y va a las diapositivas de
reserva o a la memoria. Datos que se han quedado fuera del relato de 10 minutos: la colisión de identificadores
R-06/R-07, la ablación del vocabulario de alcance (0,18), el barrido completo del umbral y el detalle de las 9
causas de fallo. Están en `presentacion_reserva.pdf` y en la memoria.

---

## 4 · Arco narrativo

Una historia tiene un protagonista, un problema y un cambio. **El protagonista es el cliente o el usuario, no el
modelo.**

| Momento | Pregunta que responde | Nuestro contenido | Voz | Tiempo |
|---|---|---|---|---|
| **1. Situación** | ¿Cuál es el mundo actual del cliente? | Una persona que quiere estudiar FP —o su familia, o quien la orienta— tiene que abrir **tres webs oficiales** con formatos distintos para responder una pregunta de treinta segundos: ¿existe este ciclo?, ¿qué código tiene?, ¿cuánto dura?, ¿qué pide? | Nauzet | 1 min |
| **2. Complicación** | ¿Qué problema o coste aparece? ¿Por qué duele? | Comparar a mano invita a **leer mal un requisito o a copiar el código de otro ciclo**. Y la alternativa fácil —preguntárselo a un chat— es peor: **inventa** datos oficiales con apariencia de verdad, y quien se matricula con un requisito falso lo paga en septiembre. | Nauzet | 0,5 min |
| **3. Pregunta** | ¿Qué necesitamos saber para decidir? | ¿Podemos responder a esas preguntas **con la fuente oficial delante**, diciendo «no consta» cuando el dato no está, **sin recomendar ni decidir** por la persona? Y con dos umbrales pactados **antes** de medir: **80 % o más de acierto** y **10 % o menos de respuestas inventadas**. | Nauzet | 0,5 min |
| **4. Resolución** | ¿Qué hicimos y qué encontramos? | Construimos la base con **tres fuentes oficiales** (223 enseñanzas, 27 familias, 2 501 requisitos) y un banco de **40 preguntas**. El método simple acertaba **4/16**. Comparamos **25 configuraciones** con validación y elegimos la más simple: **7/16 (43,8 %)** y **0 inventadas**. En S16 evaluamos a fondo, probamos **4 mitigaciones**, descartamos 3 con datos y adoptamos **M-4**: **10/16 (62,5 %)**, sin contestar una pregunta más. **Gráfico clave: 4 → 7 → 10, con cero respuestas inventadas.** | Juanjo | 3 min |
| **5. Demostración** | ¿Cómo se usa? (el momento «ajá») | El demostrador real: (1) pregunta con el ciclo citado → **dato y ficha oficial**; (2) **código oficial** por la regla M-4; (3) pregunta de **centros** → «No consta» con el motivo; (4) petición de **inventar** → se niega; (5) entrada vacía → aviso claro. El «ajá» es la abstención: **el sistema prefiere no contestar a inventar**. | Juanjo maneja · Nauzet cierra | 2,5 min |
| **6. Límites y riesgos** | ¿De qué **no** fiarse? ¿Qué hicimos para mitigarlo? | **No llega al 80 %** (62,5 % en un único test de 16 preguntas, con intervalo [37,5 %, 87,5 %] que se solapa con el de antes). **No sabe contar ni listar** (0/4; techo 30/40). **No cubre** centros, plazas, notas de corte, precios ni calendario. **No** debe usarse para admisiones ni baremos. Y el 62,5 % es **condicionado** (**R-16**). Mitigado con: abstención por umbral, no contestar si la cita no existe, aviso de incertidumbre con las cifras reales en cada respuesta y **0 datos personales**. | Nauzet | 1 min |
| **7. Llamada a la acción** | ¿Qué proponemos al cliente que haga **el lunes**? | (1) **Usarlo para localizar y verificar**, con la ficha oficial delante, nunca para decidir una matrícula. (2) **Comprobar cada dato** en el enlace que da la respuesta. (3) **Ampliar el banco de preguntas antes que el modelo**. Y lo que falta para poder recomendarlo sin peros: la **validación independiente** con preguntas nuevas, escritas sin mirar el test. | Nauzet | 1,5 min |

**Gancho de apertura:**
> «Una pregunta de treinta segundos —¿existe este ciclo y qué pide?— obliga hoy a abrir **tres webs oficiales**
> distintas. Y si se la preguntas a un chat, se la puede inventar.»

**Frase de cierre** (repite el mensaje único, en imperativo, porque el cierre es una petición al cliente):

> «Por eso nuestra recomendación cabe en una frase: **usad el asistente para verificar el catálogo oficial de FP,
> no para decidir: en su banco de prueba no inventa ninguna respuesta y acierta 10 de 16, así que cada dato se
> comprueba en la ficha oficial.**»

> **Matiz de redacción, dicho para que nadie lo lea como un descuido:** la **diapositiva 1** enuncia el mensaje en
> primera persona («**Recomendamos usar** el asistente…») y la **diapositiva 12** lo repite en imperativo («**Usad**
> el asistente…»). Es **el mismo mensaje**, con la misma evidencia y la misma precaución **palabra por palabra**;
> solo cambia el verbo, porque el cierre es una petición. El texto de arriba usa la forma de la diapositiva 1 y el
> guion §2.2 dice la de la diapositiva 12.

---

## 5 · Storyboard (12 diapositivas)

Una diapositiva = **una idea**. El **título es la conclusión** (una frase, no una etiqueta). Máximo ~25 palabras
por diapositiva; el gráfico cuenta y el orador explica. **Los títulos de esta tabla son literalmente los que están
escritos en `presentacion_defensa.pdf`.**

| Nº | Título-conclusión (el del PDF) | Elemento visual | Voz | Tiempo | Palabras |
|---|---|---|---|---|---|
| 1 | **El mensaje único completo**, en grande, con el equipo y la fecha | Titular + tres cifras grandes: 0/16 · 10/16 · 0,5221 | Nauzet | 0:45 | — |
| 2 | Una duda de FP de treinta segundos obliga a abrir tres webs oficiales | Tres tarjetas (catálogo MEFPD · ficha TodoFP · real decreto BOE) → una consulta + las cifras del dato | Nauzet | 0:40 | 15 |
| 3 | El cliente no quería un oráculo: quería comprobar el dato él mismo | Tres exigencias y los dos umbrales pactados (80 % / 10 %) | Nauzet | 0:30 | 20 |
| 4 | Responde con la ficha oficial delante y, si duda, se calla | Cadena de 5 pasos + las dos salidas (responde / «No consta») | Juanjo | 0:40 | 24 |
| 5 | 223 títulos y una regla simple: un buscador, no un oráculo | Los 9 campos indexados, el umbral 0,5221 y cuatro indicadores (29,8 ms · 62 ms · 0,33 s · 29 pruebas) | Juanjo | 0:30 | 26 |
| 6 | Tres sprints: datos, modelo y una evaluación honesta | Tres tarjetas S14 → S15 → S16 con 4/16 · 7/16 · 10/16 y «nada se eligió mirando el test» | Juanjo | 0:30 | 22 |
| 7 | El acierto sube de 4/16 a 10/16 y ninguna de las 16 se inventa | Gráfico de barras 4 · 7 · 10 con la línea del 80 %, 0/16 inventadas y la advertencia metodológica | Juanjo | 1:00 | 22 |
| 8 | En directo: acierta, se abstiene y se niega a inventar | Las 5 escenas de la demo con sus salidas reales | Juanjo (maneja) · Nauzet (cierra) | 2:30 | 24 |
| 9 | Funciona abstenerse y leer un dato; no funciona contar | Gráfico por lo que exige la pregunta (antes/después) + «código oficial 1/5 → 3/5» + techo 30/40 | Nauzet | 0:30 | 27 |
| 10 | Tres riesgos siguen abiertos y los decimos nosotros | Tres tarjetas (R-08 · R-09 · R-16) con su medida + «sin datos personales · riesgo limitado» | Nauzet | 0:25 | 24 |
| 11 | Tres acciones para el lunes y una ruta honesta al 80 % | Tres acciones numeradas + los cuatro peldaños, marcados como **propuesta no medida** | Nauzet | 1:00 | 29 |
| 12 | **El mismo mensaje, otra vez** (cierre con el mensaje único) | Frase repetida + «Gracias. Preguntas del tribunal.» | Nauzet | 0:30 | — |

**Total: 9 min 30 s** (570 s), con **30 segundos de margen** sobre los 10 minutos del turno. Sin diapositiva
«Gracias / ¿Preguntas?» vacía: la 12 ya es el cierre. **Las diapositivas de reserva van aparte**, en
`presentacion_reserva.pdf` (11 páginas: portada + R-02 … R-11), y se abren solo si el tribunal pregunta.

### 5 bis · Los cuatro peldaños de la diapositiva 11 (ruta al 80 %)

Están escritos, **con el mismo orden y las mismas cifras**, en la **diapositiva 11**, en la ilustración
`C08_ruta_hacia_el_80_por_ciento.png` y en el guion §2.2. **Los cuatro son una propuesta: ninguno está medido.**

| # | Peldaño | A qué ataca | Cómo se comprobaría |
|---|---|---|---|
| **1** | **Métrica que acredite recuentos** | Al **techo del instrumento**: con la métrica congelada el máximo posible es **12/16 = 75 %** | Se redefine la regla congelada y se recalcula sobre las mismas **40 preguntas**, declarándolo como recalificación del instrumento |
| **2** | **Lector de recuentos y listados** | A **4 de las 16** preguntas del test (P12, P24, P26 y P27) | Se prueba primero en desarrollo —donde también fallan 0 de 6— y solo después se mide |
| **3** | **Regla simétrica al código oficial** | A **2 de las 16** (P02 y P04: piden el título de un código) | Se añade ese subtipo a desarrollo, se valida allí y después se mide; sin eso se repetiría el riesgo **R-16** |
| **4** | **Validación independiente** | A la **credibilidad** de todo lo anterior (riesgo **R-16**) | Preguntas nuevas escritas **sin mirar el test**; se mide con y sin correcciones y se publica |

> **Por qué el 80 % no es un problema de modelo.** Con la métrica actual el techo es **12 de 16 (75 %)**: cuatro de
> las dieciséis preguntas son recuentos que el instrumento no puede acreditar. Ningún cambio de algoritmo mueve ese
> techo. Por eso el primer peldaño es el instrumento y no el modelo.

**Reparto de voces (todas las personas hablan; cualquiera puede recibir cualquier pregunta):**

| Persona | Diapositivas | Tiempo | Por qué así |
|---|---|---|---|
| **Nauzet** | 1, 2, 3, 9, 10, 11, 12 + cierre de la demo | **4:20** | Rol declarado en el README del S16 (§10): **IA responsable**. Cuenta el problema, los límites, los riesgos y la recomendación. |
| **Juanjo** | 4, 5, 6, 7 y la demostración (8) | **5:10** | Rol declarado en el README del S16 (§10): **Scrum Master** y responsable del demostrador (H13). Cuenta la solución, la evolución, los resultados y lleva la demo. |

*No se atribuye a ninguna persona un trabajo técnico que no esté documentado: los roles son los que constan en el
README del Sprint 16 §10 y los entregables están firmados como **EQUIPO AZUL**. Cada persona responde además
**al menos una** pregunta del tribunal (reparto 5 y 5 en `guion_defensa.md` §7).*

---

## 6 · El pitch de 3 minutos

Versión ultracorta para un directivo con poco tiempo. Funciona **sin diapositivas**.

| Segundos | Contenido | Nuestra frase |
|---|---|---|
| 0-20 | **Gancho**: dato o escena | «Para saber si un ciclo de FP existe y qué requisitos pide hay que abrir tres webs oficiales distintas: el catálogo del Ministerio, la ficha de TodoFP y el real decreto del BOE. Treinta segundos de duda y tres formatos que no se parecen en nada.» |
| 20-50 | **Problema** y quién lo sufre | «Lo sufre quien quiere estudiar y no tiene a nadie que le traduzca el BOE: una familia que lo mira por primera vez, o quien orienta en un instituto. Comparar a mano invita a copiar mal un código o a leer un requisito que no es. Y la alternativa fácil —preguntárselo a un chat— es peor, porque se inventa el dato con una seguridad que asusta.» |
| 50-100 | **Solución** en lenguaje llano | «Construimos un asistente sobre 223 enseñanzas oficiales, con las tres fuentes citadas. La persona escribe su pregunta en lenguaje normal; el sistema busca el título, decide si esa pregunta se puede responder con el catálogo y, si no está seguro, contesta “no consta” con el motivo. Nunca recomienda un ciclo ni decide por nadie. Detrás no hay un chat que improvisa: hay un buscador y una regla de abstención que prefiere callarse antes que inventar.» |
| 100-150 | **Resultado**: la cifra que importa | «Lo medimos contra un banco de 40 preguntas que fijamos antes de empezar. El método simple acertaba 4 de 16. Nuestro modelo congela 7 de 16, un 43,8 %, sin inventarse ninguna de esas 16. Después analizamos los fallos uno por uno, probamos cuatro correcciones y adoptamos una: en ese mismo test acierta 10 de 16, un 62,5 %, contestando exactamente las mismas preguntas. Contesta mejor, no más. Y la letra pequeña: la referencia sin sesgo sigue siendo el 43,8 %, y con 16 preguntas los intervalos se solapan, así que no podemos prometer significación estadística.» |
| 150-170 | **Límite** honesto | «Lo que no puedo prometer es que esa mejora se repita con preguntas nuevas: la corrección la diseñamos mirando los errores de ese mismo test. Y el sistema no llega al 80 % que nos habíamos exigido, ni sabe contar ni listar.» |
| 170-180 | **Petición**: qué necesitamos que decida | «Lo que pedimos es muy concreto: úsalo para verificar, comprueba cada dato en la ficha enlazada y danos preguntas nuevas para validarlo.» |

**Control de tiempo:** el texto tiene **363 palabras** ≈ **2 min 47 s** a 130 palabras por minuto (ritmo tranquilo);
con las pausas marcadas llega a **3:00**.

> ⏳ **Estado del cronometraje:** la duración está calculada **sobre el texto**, no medida en voz alta con
> cronómetro. Eso se hace en el ensayo del 11/12; si pasa de 3:00 se recortan ideas, no velocidad.

---

## 7 · Técnicas para que se recuerde

- **Una cifra grande** por diapositiva: «10 de 16», «223 títulos», «29,8 ms», «0 inventadas en 16».
- **Comparación** siempre, frente a lo que se hace hoy: *3 webs → 1 consulta*; *4/16 → 10/16*; *62,5 % frente al 80 % pedido*.
- **Analogía** cotidiana para lo técnico: **el bibliotecario que dice «no lo tengo» en vez de inventarse el libro**.
- **Regla de tres**: tres argumentos, tres riesgos, tres acciones.
- **Silencio de dos segundos** después de «ninguna de las 16 se inventa».
- **Contacto visual** con el público, no con la pantalla; no se lee.
- **Honestidad**: contar el fallo propio —el 62,5 % presentado sin advertencia en la primera redacción del S16 y
  corregido después— hace creíble todo lo demás.

---

## 8 · Comprobación final

- [x] **¿Se entiende el mensaje único en 20 segundos?** → Está en una sola frase, en la diapositiva 1 y en el cierre.
  *(El **test del ascensor** con una persona ajena no se ha hecho todavía: ver el apartado 2.)*
- [x] **¿Cada título de diapositiva se entiende sin oír al orador?** → Todas las diapositivas llevan un título que es
  una frase con verbo; están transcritos en el apartado 5 y son los del PDF.
- [x] **¿Las cifras coinciden con la memoria congelada?** → Las **29 cifras** de la defensa están numeradas y
  trazadas a su fichero y sección en el apartado **9 bis**.
- [x] **¿Hablan todas las personas y el reparto está equilibrado?** → 2 personas: 7 y 5 diapositivas; 4:20 y 5:10 de
  voz, y las dos aparecen en la demostración.
- [x] **¿Hay una recomendación accionable y una frase sobre los límites?** → Diapositiva 11 (tres acciones) y
  diapositiva 10 (tres riesgos con su medida).
- [x] **¿Está la demo preparada y el plan B disponible?** → La demo se lanza con un comando y tiene **29 pruebas en
  verde**; el vídeo de reserva está grabado con la aplicación real y **narrado** (**143,13 s**, 1920 × 1080, 30 fps,
  audio AAC estéreo a 48 kHz, 16 comprobaciones en vivo) y **no se sube**.
- [ ] **¿Está la demo probada el 11/12 en el equipo de la defensa?** → **No todavía**: ese equipo existe el día del
  ensayo. Es un pendiente humano, no un olvido.
- [ ] **¿El ensayo general entra en el tiempo del turno, con 30 s de margen?** → **Sin comprobar con cronómetro.** El
  reparto suma **9:30** sobre 10 minutos, pero medirlo es presencial. No se da por bueno hasta medirlo.
- [ ] **¿Alguien que no escribió cada parte lo ha revisado con la rúbrica?** → **No todavía**: se hace **después de
  defender**, con una persona ajena al equipo. La valoración del apartado 10 es **interna** y así se presenta.

---

## 9 · Las diez ilustraciones que acompañan la defensa

Cada ilustración tiene cabecera **COMPRENSIÓN** y explica **qué se hace, cómo, por qué y qué se gana**. Están en
`ilustraciones/` y se proyectan al responder preguntas del tribunal.

| Fichero | Qué comprensión aporta | Se usa en |
|---|---|---|
| `C01_arquitectura_del_asistente.png` | La cadena de funcionamiento —**cinco pasos**— y la salida por abstención; la lámina desdobla el buscador en dos cajas (recuperador léxico y clasificador de alcance), de ahí sus seis cajas | Diap. 4 · reserva R-02 |
| `C02_flujo_de_una_consulta.png` | Dónde se van los 29,8 ms y qué sale en cada caso | Diap. 5 · reserva R-07 |
| `C03_recuperacion_del_conocimiento.png` | Cómo se organiza el conocimiento (3 fuentes → base → índice) y dónde **no** está el fallo | Diap. 5 |
| `C04_como_se_evalua_la_calidad.png` | La partición 24/16, la métrica congelada y el techo del instrumento | Diap. 7 · reserva R-03 |
| `C05_evolucion_del_acierto.png` | Los tres sprints y la advertencia metodológica del 62,5 % | Diap. 6 y 7 |
| `C06_donde_acierta_y_donde_falla.png` | El rendimiento por tipo de pregunta, antes y después | Diap. 9 · reserva R-05 |
| `C07_abstencion_responsable.png` | Las cuatro guardas y por qué «No consta» es una respuesta | Diap. 4 y 8 |
| `C08_ruta_hacia_el_80_por_ciento.png` | Por qué el 80 % no es un problema de modelo y qué haría falta | Diap. 11 · reserva R-10 |
| `C09_comparativa_S16_S17.png` | Qué midió el S16 y qué cuenta el S17, con las mismas cifras | Apertura del ensayo |
| `C10_riesgos_abiertos_y_medidas.png` | Los tres riesgos abiertos y sus medidas, frente a los cerrados | Diap. 10 · reserva R-08 |

---

## 9 bis · Evidencias: las 29 cifras, una a una

Comprobación hecha **contra la documentación original del Sprint 16**. Ninguna cifra de la presentación ni de esta
plantilla es nueva: **este sprint no mide nada, solo cuenta lo medido**.

| Nº | Cifra o afirmación | Dónde se dice | Fuente exacta |
|---|---|---|---|
| 1 | 3 fuentes oficiales (catálogo MEFPD, TodoFP, BOE) | 2 | `memoria_tecnica.pdf` §0 y §3 |
| 2 | 223 enseñanzas (185 de Grado D + 38 de Grado E) | 2, 5 | memoria §3; `model_card.md` §3 |
| 3 | 27 familias profesionales | 2, 5 | memoria §3 |
| 4 | 2 501 requisitos de acceso | 2 | memoria §3 |
| 5 | 1 586 módulos · 3 053 relaciones · 200 normas · 100 % cobertura · 0 duplicados | 5 | memoria §3 |
| 6 | 9 campos por título | 5 | `model_card.md` §1 («índice sobre 223 títulos × 9 campos»); memoria §4 |
| 7 | Umbral de abstención **0,5221** | 1, 4, 5 | `modelo/metadatos.json`; `model_card.md` §1; memoria §4 |
| 8 | **29,8 ms** de mediana por consulta, **p95 62 ms**, 180 consultas | 5 | memoria §10; `model_card.md` §1 y §5 |
| 9 | 0,33 s de carga del modelo y **1,5–1,9 s** de arranque del servidor (cifra única: solo en la reserva R-07) | 5 · R-07 | memoria §10 |
| 10 | Banco de **40 preguntas** | 6 | memoria §4; `model_card.md` §3 |
| 11 | Partición **24 desarrollo / 16 test**, semilla 42 | 6, 7 | memoria §4; `model_card.md` §3; `metadatos.json` |
| 12 | **25 configuraciones** comparadas | 6 | `sprint-15/registro.csv` (25 filas); memoria §2 |
| 13 | Método simple: **4/16 = 25,0 %** | 6, 7 | memoria §5; `model_card.md` §5 |
| 14 | Modelo S15: **7/16 = 43,8 %** | 6, 7 | memoria §5; `metricas_s16.json` → `antes.test`; `metadatos.json` |
| 15 | **4 correcciones** probadas y **1** adoptada (M-1 a M-4) | 6 | memoria §8 y §12 (Anexo A, id 26–32) |
| 16 | Sistema entregado: **10/16 = 62,5 %** | 1, 6, 7, 12 | `metricas_s16.json` → `despues.test`; memoria §5 y §8 |
| 17 | **0/16 respuestas inventadas** | 1, 7, 8, 12 | `metricas_s16.json` → `alucinaciones: 0`; memoria §5 |
| 18 | Intervalos del 95 %: **[37,5 %, 87,5 %]** después y **[18,8 %, 68,8 %]** antes | 7 | `metricas_s16.json` → `test_ic95`; memoria §5 |
| 19 | **80 % de acierto exigido** (= 12,8 de 16) | 3, 7, 11 | memoria §1 (umbrales fijados en S14) |
| 20 | **10 % o menos** de respuestas inventadas | 3 | memoria §1 |
| 21 | Por lo que exige la pregunta: abstencion **3/3**, corrección **2/2**, dato **2/3 → 3/3**, título **0/4 → 2/4**, recuento **0/4 → 0/4** | 9 | `model_card.md` §6; cuaderno 04 §11 (tabla antes/después) |
| 22 | Pide el código oficial: **1/5 → 3/5** | 9 | `model_card.md` §4 y §6 |
| 23 | Techo de la métrica: **30 de 40 = 75 %** | 9, 11 | memoria §13; `model_card.md` §5; `metricas_s16.json` (limitaciones) |
| 24 | Riesgos **R-08, R-09 y R-16** abiertos | 10 | `docs/riesgos_eticos.md` §3 |
| 25 | **16 riesgos** documentados · sin datos personales · riesgo limitado (AI Act) | 10 | `riesgos_eticos.md` §2, §3 y §4; memoria §9 |
| 26 | **29 pruebas** automáticas en verde | 5 | **Ejecutado el 06/12/2026**: `python -m pytest -q` → `29 passed in 3.93s` |
| 27 | **12242303** (código de «Integración social») y **2 000 horas** («Estética y belleza») | 8 | **Ejecutado el 06/12/2026** contra `demostrador/logica.py` (ver `docs/auditoria_y_trazabilidad.md` §5) |
| 28 | Memoria técnica de **12 páginas** | 6 | **Verificado el 06/12/2026** con PyMuPDF: 12 páginas, 428 853 B |
| 29 | El test se leyó **3 veces** en todo el proyecto | reserva R-03 | `metricas_s16.json` → `test_se_leyo`; README S16 §6.4 |

**Comprobación de coherencia:** las mismas cifras están en la memoria, la *model card*, los riesgos y
`modelo/metricas_s16.json`. La única cifra que la documentación marca como **condicionada** es el **62,5 %**, y así
se presenta en las diapositivas 7, 10 y 11 y en esta plantilla. La cifra de **cero invenciones** se refiere a las
**16 preguntas del test**, no a cualquier consulta posible.

---

## 10 · Revisión con la rúbrica

> La rúbrica completa está en `entrega_y_rubrica.md` del sprint (apartado 3). El sprint pide que la rellene **una
> persona que no haya escrito cada parte**, **después de defender**.

**Quién ha hecho esta valoración:** el **propio EQUIPO AZUL**, de forma interna y documental, el 06/12/2026.
**No la ha hecho una persona ajena**, porque eso exige alguien de otro equipo o el docente y se hace después de la
defensa. Por eso los niveles de abajo **no se presentan como revisión externa** y se sustituirán por los de esa
persona cuando los ponga.

| Criterio | Nivel | Prueba: lo que se ha comprobado | Qué falta para el nivel siguiente |
|---|---|---|---|
| **Corrección técnica** | **3** | «12 diapositivas exactas en PDF 960 × 540 pt, subidas antes de las 8:30; las 29 cifras de la defensa trazadas a la documentación del S16 (apartado 9 bis); la demo se lanza con un comando (**29 pruebas en verde**, comprobado el 06/12/2026 y repetido el 07/12/2026); el plan B es el vídeo narrado de la aplicación real (143,13 s, 1920 × 1080, 30 fps, con audio AAC estéreo, 16 comprobaciones).» | El **4** pide que **cada cifra se pueda localizar en una figura o sección de la memoria** y las diapositivas de reserva en un PDF aparte: **las reservas ya están** (`presentacion_reserva.pdf`, 11 páginas, portada + R-02 … R-11); falta que un revisor ajeno compruebe cifra a cifra. |
| **Reproducibilidad** | **3** | «El reparto de voces está escrito con las dos personas (7 y 5 diapositivas; 4:20 y 5:10), el mensaje único y la pirámide están completos, y `guion_defensa.md` subido tiene las **10 preguntas con el dato, la dirección y quién contesta**, más los comandos para lanzar la demo.» | El **4** pide que **otra persona dé el relato solo con el guion** y que quien no preparó la demo la lance: no se ha hecho todavía. |
| **Análisis y comunicación al cliente** | **3** | «La conclusión va primero; el mensaje único está en la diapositiva 1 y en el cierre; las 12 diapositivas tienen título-conclusión y ≤ 30 palabras de cuerpo; hay **8 términos técnicos traducidos** (mínimo 4); tres acciones priorizadas y los límites dichos con claridad.» | El **4** pide que **alguien ajeno repita el mensaje con sus palabras** (test del ascensor): pendiente para el 11/12. |
| **IA responsable** | **4** | «Se dice dónde falla y para quién, por tipo de pregunta; hay **tres riesgos abiertos con su medida** (R-08, R-09, R-16) y 13 cerrados con evidencia; se declara **qué se pidió a la IA y qué se revisó a mano**; se cuenta un fallo propio con lo aprendido; y se dice qué **no** hacer con el modelo.» | — |

**Uso de IA en la preparación de la defensa:** se pidió a un asistente de IA (**DeepSeek Harness**) que **ordenara el
relato con la pirámide de la comunicación**, que **propusiera títulos-conclusión**, que **redactara borradores** de
esta plantilla, del guion, de las diapositivas y de las ilustraciones **a partir de los documentos del Sprint 16**, y
que **generara los diagramas** con un sistema de diseño propio.

Lo que se revisó a mano:
1. **Las 29 cifras** de la defensa, contrastadas una a una con la memoria, la *model card*, los riesgos y
   `metricas_s16.json` (apartado 9 bis).
2. Que la cifra del **62,5 %** aparece **siempre** con la advertencia de comparación condicionada y que el «cero
   invenciones» se atribuye al **banco de prueba de 16 preguntas**.
3. Que **no se ha añadido ningún resultado, usuario, encuesta ni comparación** que no esté en la memoria congelada.
4. Que el **reparto de voces** coincide con los roles del README del S16 §10.
5. Que el **80 %** aparece siempre como **objetivo no alcanzado** o como **propuesta sin medir**, nunca como
   resultado.

**Ningún dato de este documento procede de la IA: todos salen de los ficheros del sprint anterior.**

**Lo primero que mejoraríamos:** conseguir la **validación independiente** de la mejora con preguntas nuevas. Es lo
único que convertiría el 62,5 % en una cifra que se pueda prometer, y es el cuarto peldaño de la ruta del 80 %
(diapositiva 11).
