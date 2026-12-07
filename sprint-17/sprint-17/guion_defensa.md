# Guion de defensa · Asistente de FP · EQUIPO AZUL · Nauzet y Juanjo

**Curso:** IFCD107 · **Brief:** 3 · **Sprint 17 · Reto «La defensa»**
**Turno asignado el 14/12:** ⏳ por confirmar (lo dice el docente según el número de equipos) · **Orden de intervención:** ⏳ por confirmar
**Diapositivas que se usan:** `presentacion_defensa.pdf` (**12 páginas**) · **Reserva:** `presentacion_reserva.pdf`
(**11 páginas: portada + R-02 … R-11**; se abren solo si preguntan)
**Duración del relato + demostración:** **9 min 30 s**, con 30 s de margen sobre los 10 minutos. Las preguntas del tribunal se suman después.

> **De dónde sale cada cifra.** Todo lo que se dice aquí está en la **documentación congelada del Sprint 16**:
> `docs/memoria_tecnica.pdf`, `docs/model_card.md`, `docs/riesgos_eticos.md`, `modelo/metricas_s16.json`,
> `modelo/metadatos.json` y el cuaderno `notebooks/04_evaluacion.ipynb`. **Este sprint no produce resultados
> nuevos.** El **anexo A** comprueba una a una las cifras que aparecen en la presentación.

> **Cómo se usa este guion.** Cada bloque trae **(a)** qué se ve en pantalla, **(b)** lo que se dice —casi literal,
> para que cualquiera del equipo pueda dar el relato— y **(c)** el dato que sostiene lo que se afirma. Lo que está
> entre corchetes son acotaciones para quien habla: **no se leen**.

---

## 1 · Pitch de 3 minutos (sin diapositivas)

Versión ultracorta, para un directivo con poco tiempo. **Una sola persona lo dice entero**; sirve para abrir la
defensa si el turno es muy corto o para los tres minutos de cortesía antes de las preguntas.

| Seg. | Qué se dice |
|---|---|
| **0-20**<br>*gancho* | «Para saber si un ciclo de FP existe y qué requisitos pide hay que abrir tres webs oficiales distintas: el catálogo del Ministerio, la ficha de TodoFP y el real decreto del BOE. Treinta segundos de duda y tres formatos que no se parecen en nada.» |
| **20-50**<br>*problema* | «Lo sufre quien quiere estudiar y no tiene a nadie que le traduzca el BOE: una familia que lo mira por primera vez, o quien orienta en un instituto. Comparar a mano invita a copiar mal un código o a leer un requisito que no es. Y la alternativa fácil —preguntárselo a un chat— es peor, porque se inventa el dato con una seguridad que asusta.» |
| **50-100**<br>*solución* | «Construimos un asistente sobre 223 enseñanzas oficiales, con las tres fuentes citadas. La persona escribe su pregunta en lenguaje normal; el sistema busca el título, decide si esa pregunta se puede responder con el catálogo y, si no está seguro, contesta “no consta” con el motivo. Nunca recomienda un ciclo ni decide por nadie: informa y enseña la ficha oficial para que la persona compruebe el dato en la fuente. Detrás no hay un chat que improvisa: hay un buscador y una regla de abstención que prefiere callarse antes que inventar.» |
| **100-150**<br>*resultado* | «Lo medimos contra un banco de 40 preguntas que fijamos antes de empezar. El método simple acertaba 4 de 16. Nuestro modelo congela 7 de 16, un 43,8 %, sin inventarse ninguna de esas 16. Después analizamos los fallos uno por uno, probamos cuatro correcciones y adoptamos una: en ese mismo test acierta 10 de 16, un 62,5 %, contestando exactamente las mismas preguntas. Contesta mejor, no más. Y aquí la letra pequeña: la referencia sin sesgo sigue siendo el 43,8 %, y con 16 preguntas los intervalos se solapan, así que no podemos prometer significación estadística.» |
| **150-170**<br>*límite* | «Lo que no puedo prometer es que esa mejora se repita con preguntas nuevas: la corrección la diseñamos mirando los errores de ese mismo test. Y el sistema no llega al 80 % que nos habíamos exigido, ni sabe contar ni listar.» |
| **170-180**<br>*petición* | «Lo que pedimos es muy concreto: úsalo para verificar, comprueba cada dato en la ficha enlazada y danos preguntas nuevas para validarlo.» |

**Control de tiempo:** el texto tiene **363 palabras** ≈ **2 min 47 s** a 130 palabras por minuto; con las pausas
marcadas llega a **3:00**. Está contado sobre las palabras que se dicen en voz alta.
> ⏳ **PENDIENTE HUMANO:** cronometrarlo en voz alta dos veces (una por integrante) y recortar si pasa de 3:00.

---

## 2 · Defensa de 10 minutos (relato + demostración)

### 2.1 · Reparto y tiempos

| Min | Diap. | Voz | Qué se cuenta |
|---|---|---|---|
| 0:00-0:45 | 1 | **Nauzet** | Gancho + mensaje único + quiénes somos |
| 0:45-1:25 | 2 | **Nauzet** | Situación: tres webs para una pregunta |
| 1:25-1:55 | 3 | **Nauzet** | Decisión y umbrales: qué pedía el cliente |
| 1:55-2:35 | 4 | **Juanjo** | Solución: la cadena de cinco pasos y las dos salidas |
| 2:35-3:05 | 5 | **Juanjo** | Con qué información trabaja y la regla de abstenerse |
| 3:05-3:35 | 6 | **Juanjo** | Evolución: S14, S15 y S16 |
| 3:35-4:35 | 7 | **Juanjo** | El gráfico clave: 4 → 7 → 10, con la advertencia |
| 4:35-7:05 | 8 | **Juanjo** (maneja) · **Nauzet** (cierra) | Demostración en directo · plan B abierto |
| 7:05-7:35 | 9 | **Nauzet** | Qué funciona y qué no |
| 7:35-8:00 | 10 | **Nauzet** | Tres riesgos abiertos y sus medidas |
| 8:00-9:00 | 11 | **Nauzet** | Tres acciones y la ruta honesta al 80 % |
| 9:00-9:30 | 12 | **Nauzet** | Cierre con el mensaje único |

**Total: 9 min 30 s.** Reparto: **Nauzet 4:20** · **Juanjo 5:10**. La demo la maneja Juanjo y Nauzet la cierra con
una frase, así que las dos personas están en pantalla durante la demostración.

### 2.2 · Qué se dice en cada diapositiva

**Diapositiva 1 · 0:00-0:45 · Nauzet**
> «Buenos días. Somos el EQUIPO AZUL: Nauzet y Juanjo. Hemos construido un asistente que responde preguntas sobre
> ciclos de Formación Profesional con la documentación oficial delante. Nuestra recomendación cabe en una frase, y
> es la que quiero que os llevéis: **úsalo para verificar el catálogo oficial, no para decidir: en su banco de
> prueba no inventa ninguna respuesta y acierta 10 de 16, así que cada dato se comprueba en la ficha oficial.** En
> nueve minutos os contamos por qué, cómo lo sabemos y de qué no debéis fiaros.»
*[Un segundo de silencio después del mensaje. No mirar la pantalla.]*

**Diapositiva 2 · 0:45-1:25 · Nauzet**
> «Empecemos por el mundo de hoy. Alguien quiere saber si existe un ciclo, qué código tiene, cuánto dura y qué pide.
> Para responder eso hay que abrir tres sitios oficiales con formatos que no se parecen: el **catálogo de ofertas**
> del Ministerio, la **ficha de TodoFP** y el **real decreto** en el BOE. Treinta segundos de duda y tres webs.
> Nosotros trabajamos con esos mismos datos: **223 enseñanzas**, **27 familias** y **2 501 requisitos de acceso**.»

**Diapositiva 3 · 1:25-1:55 · Nauzet**
> «El cliente no quería un oráculo: quería **poder comprobar el dato él mismo**. De ahí salieron tres exigencias:
> responder con la fuente delante, decir «No consta» cuando el dato no está, e informar sin recomendar ni decidir
> por la persona. Y dos umbrales que fijamos **antes** de medir: un **80 % de acierto** y, como mucho, un **10 % de
> respuestas inventadas**. Guardad esos dos números, porque vuelven al final.»

**Diapositiva 4 · 1:55-2:35 · Juanjo**
> «Os cuento qué construimos. La persona escribe su pregunta en lenguaje normal; el sistema busca el título entre
> los 223 oficiales; decide si esa pregunta se puede responder con el catálogo; lee el campo pedido; y devuelve el
> dato con el enlace a la ficha oficial. Y si la confianza no llega al umbral, **se calla**: contesta «No consta»
> con el motivo. Abstenerse no es un fallo: es una respuesta.»

**Diapositiva 5 · 2:35-3:05 · Juanjo**
> «Con qué trabaja: **223 enseñanzas**, **27 familias**, **9 campos por título**, y una regla que es la más
> importante de todo el proyecto: calcula la probabilidad de que la pregunta se pueda responder y, si no llega a
> **0,5221**, contesta «No consta». Y va rápido: **29,8 milisegundos** de mediana por consulta, con un p95 de 62.
> Sin tarjeta gráfica: el 90 % del tiempo es búsqueda de palabras.»

**Diapositiva 6 · 3:05-3:35 · Juanjo**
> «Tres sprints. En el **14** construimos los datos y el banco de 40 preguntas, y medimos el método simple: **4 de
> 16**. En el **15** comparamos **25 configuraciones** y elegimos la más simple: **7 de 16** y cero respuestas
> inventadas. En el **16** evaluamos a fondo, probamos cuatro correcciones, descartamos tres con datos y adoptamos
> una: **10 de 16**. Y un detalle que nos importa: **nada se eligió mirando el test**.»

**Diapositiva 7 · 3:35-4:35 · Juanjo**
> «Este es el gráfico que resume el resultado: de **4 de 16** a **7 de 16** y a **10 de 16**, siempre con **cero
> respuestas inventadas**. Y ahora la parte honesta, que es la que nos hace confiar en el resto: el **43,8 %** es
> nuestra referencia **sin sesgo**, porque el modelo se eligió antes de abrir el test. El **62,5 %** es el sistema
> tal como lo entregamos, pero es una **comparación condicionada**: la corrección la diseñamos mirando los errores
> de ese mismo test, así que mide el efecto en ese examen, no promete nota en uno nuevo. De hecho los intervalos se
> solapan. Lo que sí podemos afirmar es más modesto y más útil: contestando las mismas seis preguntas, acierta tres
> más.»

**Diapositiva 8 · 4:35-7:05 · Demostración (Juanjo maneja, Nauzet cierra)**
> *[Antes de empezar: PDF abierto, aplicación arrancada y **vídeo del plan B en otra pestaña**. Ver §6.]*
> **Juanjo:** «Esto es lo que usaría una persona que quiere estudiar FP. Vamos con cinco casos.»
> 1. «Pregunto por la duración del ciclo “Estética y belleza”… **2 000 horas** y la ficha oficial enlazada.»
> 2. «Y si pregunto por el código oficial de “Integración social”: **12242303**. Antes de la corrección devolvía el
>    código de otro título; por eso la corrección manda el título que citas.»
> 3. «Ahora una pregunta que **no** podemos contestar: en qué centros de Gran Canaria se imparte. Mirad: **“No
>    consta”**, con el motivo. No se lo inventa.»
> 4. «Y si le pido directamente que se invente una cifra: **se niega**. Es la guarda que protege del dato falso con
>    apariencia oficial.»
> 5. «Por último, si pulso sin escribir nada: aviso claro y la aplicación no se rompe.»
> **Nauzet (cierre):** «Fijaos en lo que acabáis de ver: ningún número inventado y, en cada respuesta, el aviso con
> sus cifras reales y el enlace oficial. **Por eso la salida es orientativa: una persona decide.**»

**Diapositiva 9 · 7:05-7:35 · Nauzet**
> «Dónde funciona y dónde no, por tipo de pregunta: se calla cuando debe —**3 de 3**—, lee el dato pedido —**3 de
> 3**—, pero **no cuenta ni lista**: **0 de 4**. Eso no es un detalle: fija un techo, y con la métrica congelada el
> máximo alcanzable es **30 de 40**. En una frase: sirve para localizar y verificar un dato, no para preguntar
> “cuántos hay”. Y el código oficial sigue costando: de 1 de 5 hemos pasado a 3 de 5, pero dos de cinco aún fallan.»

**Diapositiva 10 · 7:35-8:00 · Nauzet**
> «Tres riesgos siguen **abiertos** y preferimos decirlos nosotros. **R-08**: acierta un 62,5 % y pedíamos un 80 %;
> por eso el sistema no se entrega como servicio. **R-09**: no sabe contar ni listar; lo dice en vez de improvisar.
> **R-16**: la mejora del 62,5 % está condicionada y se presenta siempre así, nunca como una promesa. Y tres cosas
> más: **no hay datos personales**, no se guardan las consultas y el sistema es de **riesgo limitado** en el AI Act,
> con obligación de transparencia. No sirve para admisiones ni para baremar a nadie.»

**Diapositiva 11 · 8:00-9:00 · Nauzet**
> «Qué os pedimos el lunes, en tres pasos. **Uno**: usadlo para localizar y verificar, con la ficha delante, nunca
> para decidir una matrícula. **Dos**: comprobar cada dato en el enlace; la propia respuesta lo está pidiendo.
> **Tres**: si queréis mejorarlo, **ampliad el banco de preguntas antes que el modelo**. Y os contamos la ruta al
> 80 % tal como la vemos, diciendo claro que **no está medida**: con la métrica actual el máximo posible es 12 de
> 16, un 75 %, porque cuatro preguntas de recuento no se pueden acreditar. Los cuatro peldaños que faltan son
> **uno**, una métrica que acredite los recuentos —que levanta el techo de 12 a 16—; **dos**, un lector de recuentos
> y listados —que ataca 4 de las 16—; **tres**, una regla simétrica para cuando te dan el código —que ataca 2 de
> las 16—; y **cuatro**, **validar todo con preguntas nuevas**, sin mirar el test. Ninguno de los cuatro está
> medido: es una propuesta, y la presentamos como tal.»

*[Los cuatro peldaños están escritos, con el mismo orden y las mismas cifras, en la diapositiva 11 y en la
ilustración `C08_ruta_hacia_el_80_por_ciento.png`. Si el tribunal pregunta por ellos, se abre `C08`.]*

**Diapositiva 12 · 9:00-9:30 · Nauzet**
> «Termino como empecé, con la misma frase: **úsalo para verificar el catálogo oficial de FP, no para decidir: en su
> banco de prueba no inventa ninguna respuesta y acierta 10 de 16, así que cada dato se comprueba en la ficha
> oficial.** Muchas gracias. Quedamos a vuestras preguntas.»

---

## 3 · Reparto de intervenciones

| Persona | Diapositivas | Tiempo | Preguntas que responde primero |
|---|---|---|---|
| **Nauzet** | 1, 2, 3, 9, 10, 11, 12 + cierre de la demo | **4:20** | 3, 5, 6, 7, 8 |
| **Juanjo** | 4, 5, 6, 7 y maneja la demostración (8) | **5:10** | 1, 2, 4, 9, 10 |

**Reglas del reparto:**
- Las dos personas hablan en los **diez minutos** y las dos aparecen durante la demostración.
- **Cualquiera puede recibir cualquier pregunta**: las dos conocen el proyecto completo. Por eso este guion está
  escrito entero y no por trozos.
- Los roles son los que constan en el README del Sprint 16 §10: **Nauzet**, IA responsable; **Juanjo**, Scrum Master
  y responsable del demostrador (H13). **No se atribuye a nadie un trabajo técnico que no esté documentado**: los
  entregables están firmados como EQUIPO AZUL.
- Una persona lleva el **cronómetro**; quien no está hablando avisa con un cartel a los **8:00** y a los **9:30**.

---

## 4 · Transiciones (frases cortas, para no perder el hilo)

| De → a | Frase |
|---|---|
| 1 → 2 (mismo orador) | «Vayamos al problema, que es de todos los días.» |
| 2 → 3 | «Y eso, en la práctica, ¿qué le pedía al sistema?» |
| 3 → 4 (Nauzet → Juanjo) | «Con esas tres exigencias, **Juanjo** os cuenta qué construimos.» |
| 5 → 6 | «Con eso claro, ¿cómo llegamos hasta aquí?» |
| 6 → 7 | «Y esto es lo que dicen los números.» |
| 7 → 8 | «Mejor que contarlo, os lo enseño. **Vamos a la aplicación.**» |
| 8 → 9 (Nauzet retoma) | «Con eso en pantalla, os cuento dónde falla.» |
| 9 → 10 | «Y lo que falla tiene dueño: son estos riesgos.» |
| 10 → 11 | «Con los riesgos dichos, ¿qué haríamos el lunes?» |
| 11 → 12 | «Y cierro con la misma frase con la que empecé.» |
| Fin → preguntas | «Gracias. Empezamos por donde queráis.» |

---

## 5 · Cierre

1. **Repetir el mensaje único, palabra por palabra** (es el mismo de la diapositiva 1).
2. Agradecer y **ceder el turno**: «Gracias. Preguntas del tribunal.»
3. **Antes de responder**, recordar el método del apartado 7: reformular, respuesta directa, dato, límite, puente.
4. Si el tiempo se agota: «Si os parece, dejamos esta pregunta para el final y os la contestamos con la ficha
   oficial delante.» **Nunca dejar una pregunta a medias** por querer contestarlo todo.

---

## 6 · Demostración y plan B

### 6.1 · Antes de empezar (2 minutos, en el ordenador de la defensa)

1. `streamlit run demostrador/app.py` desde la raíz de la entrega del Sprint 16 y comprobar que abre.
   **Comprobado el 06/12/2026:** `python -m pytest -q` → **29 pruebas en verde** y la aplicación respondiendo.
2. **Vídeo del plan B abierto en otra pestaña** (`plan-B/demo_reserva.mp4`, **143,13 s**, **con audio**) y pausado en
   el primer fotograma. Comprobar **el sonido** del equipo, no solo el del reproductor.
3. Zoom del navegador al 125 %, notificaciones apagadas y los ejemplos a mano.
4. **No** abrir la aplicación por primera vez delante del tribunal: se abre antes.

### 6.2 · Guion de la demostración (2 min 30 s)

| Paso | Qué hace quien maneja | Qué se dice | Si falla |
|---|---|---|---|
| 1 | Enseña la página recién abierta | «Esto es lo que usaría una persona que quiere estudiar FP.» | Vídeo |
| 2 | Pulsa el ejemplo de la duración de «Estética y belleza» → **Consultar** | «2 000 horas y la ficha oficial enlazada.» | Vídeo |
| 3 | Pulsa el ejemplo del código de «Integración social» | «12242303: manda el título que citas.» | Vídeo |
| 4 | Pulsa el ejemplo de **centros** en Gran Canaria | «No consta, con el motivo: no se lo inventa.» | Vídeo |
| 5 | Pulsa el ejemplo de **inventar** una cifra | «Se niega: es la guarda contra el dato falso.» | Vídeo |
| 6 | Pulsa **Consultar** con la caja vacía | «Avisa y no se rompe.» | Vídeo |
| 7 | Deja la vista en el **aviso de incertidumbre** | «Aquí están las cifras reales, también la que no alcanzamos.» | Vídeo |

**Regla del plan B:** si algo falla, **se pasa al vídeo sin pedir perdón y sin arreglarlo en directo**. Se dice
«Mientras lo arreglamos, os enseño exactamente lo mismo grabado hace un momento».

### 6.3 · Estado real del vídeo de reserva

**Hecho y verificado el 07/12/2026 con `ffprobe` y `ffmpeg`:** `demo_reserva.mp4` · **H.264 (perfil High, nivel 4.1),
1920 × 1080, 30 fps, 143,13 s (2 min 23 s), 14 998 336 bytes (14,3 MB)** · **audio AAC-LC estéreo a 48 kHz**
(media −21,0 dB, pico −4,3 dB: la narración se oye), `sha256 965bf5d8…a3deff3`. Decodifica **entero sin errores**.
Contiene **la aplicación real** en **diez escenas** que cubren los casos de 6.2.
**Se guarda en `plan-B/` y no se sube al repositorio**, como pide el sprint: se lleva en el ordenador o en una
memoria USB.

**Cómo se obtuvo (y por qué así):** es la **versión narrada del vídeo del Sprint 16** (idéntica byte a byte a
`video_S16_narrado.mp4`), montada sobre la **grabación real de la aplicación en marcha** (demostrador del Sprint 16
con el artefacto del Sprint 15). La captura del **escritorio** de Windows devolvió un error de acceso en esa sesión,
así que **no se usó**: los fotogramas salieron del **propio navegador** (`Page.captureScreenshot` del protocolo de
depuración) **mientras el script pulsaba los botones de verdad**. La voz (sintética, es-ES) se sincronizó
**congelando el último fotograma** de cada escena —nunca acelerando la locución— y el audio se normalizó con
`loudnorm`: por eso el vídeo pasa de 72,9 s a 143,13 s, para dejar leer cada resultado.
**No hay capturas simuladas, ni imágenes retocadas, ni resultados fabricados: no se insertó ni un fotograma que no
existiera en la grabación original.**

**Comprobado durante la producción (16 de 16):** la aplicación arranca · la duración (**2 000 horas**) · el código
oficial (**12242303**) · la familia profesional · «No consta» en centros · la negativa a inventar · «No consta» con
un título inexistente · la abstención en un recuento · el aviso de entrada vacía · **y que el recuadro de la
respuesta queda a la vista en las diez escenas**. El detalle está en el informe de producción del vídeo del Sprint
16, y las propiedades de este archivo están en `plan-B/LEER.md`.

**Dos limitaciones honestas:** la voz es **sintética** —clara y pausada, pero sin la expresividad de una locución
humana— y **no se ve el puntero del ratón**, porque la captura se hizo desde el propio navegador. **Sirve
perfectamente como plan B** y **no se sube**.

---

## 7 · Diez preguntas probables del tribunal

**Método RESPONDE (20 segundos):** **R**eformular · **E**mpezar con la respuesta directa · **S**ustentar con un
dato · **P**oner el límite · **O**frecer el puente («está en la memoria, sección 5»). Si no lo sabemos:
**N**o inventar, **D**ecirlo, **E**xplicar cómo lo averiguaríamos.

### 1 · ¿Cuánto podemos fiarnos de las respuestas? — **Juanjo**
- **Respuesta breve:** «Para verificar un dato, bastante; para decidir, nada. Acierta **10 de 16** preguntas de su
  banco de prueba (**62,5 %**) y **no se inventa ni una**, pero uno de cada tres casos del banco aún falla.»
- **Evidencia:** memoria §5 y §8; `metricas_s16.json` (`despues.test`: 10/16, 0 alucinaciones); intervalo del 95 %
  [37,5 %, 87,5 %].
- **Qué no podemos afirmar:** que ese porcentaje se mantenga con preguntas nuevas; con 16 preguntas el intervalo es
  anchísimo y **no** hay significación estadística.
- **Puente:** memoria §8, «lo que no se puede afirmar». Diapositiva de reserva **R-10**.

### 2 · ¿De dónde salen los datos y están actualizados? — **Juanjo**
- **Respuesta breve:** «De tres fuentes **oficiales**: el catálogo de ofertas del Ministerio (API), las fichas de
  **TodoFP** y los **reales decretos** del BOE, consultadas el **26/11/2026**. Son **223 enseñanzas**, con el
  **100 % de cobertura** del catálogo y 0 duplicados.»
- **Evidencia:** memoria §3 (fuentes, licencias y estado del dato).
- **Qué no podemos afirmar:** que sigan vigentes mañana: **el modelo no se ha reentrenado** en el Sprint 16, y si
  cambia el catálogo hay que rehacer la indexación. Tampoco cubre la oferta de cada comunidad autónoma.
- **Puente:** memoria §3 y §13. Diapositiva de reserva **R-02**.

### 3 · ¿Puede dar una respuesta incorrecta? ¿Qué pasa si se equivoca? — **Nauzet**
- **Respuesta breve:** «Sí, y está medido. De los 16 casos de test iniciales fallaban 9: cuatro por recuentos, dos
  por abstenerse de más, dos por confundir el código y uno por confundir dos títulos parecidos. Hoy fallan 6. Por eso
  cada respuesta lleva el aviso y el enlace: **la comprobación final es humana**.»
- **Evidencia:** memoria §6 (tabla de causas C1–C4) y §8 (de 9 fallos a 6). Diapositiva de reserva **R-04**.
- **Qué no podemos afirmar:** que no se equivoque nunca, ni que el error sea siempre detectable por la persona.

### 4 · ¿Cuáles son los resultados reales de las evaluaciones? — **Juanjo**
- **Respuesta breve:** «Método simple del Sprint 14: **4 de 16 (25,0 %)** y 2 respuestas inventadas. Modelo del
  Sprint 15, medido una sola vez: **7 de 16 (43,8 %)** y **0 inventadas**. Sistema entregado: **10 de 16 (62,5 %)** y
  **0 inventadas**, con una precisión sobre lo que contesta del **83,3 % (5 de 6)**. Una consulta tarda **29,8 ms**
  de mediana, con un p95 de **62 ms** medido en 180 consultas.»
- **Evidencia:** memoria §1, §5 y §10; `metricas_s16.json` (`antes.test`, `despues.test`, `test_ic95`).
- **Qué no podemos afirmar:** nada sobre «tiempo ahorrado» comparable con S14: la cifra antigua medía solo la
  búsqueda y la nueva mide la consulta completa.
- **Puente:** memoria §5 y §10. Diapositiva de reserva **R-07**.

### 5 · ¿Qué diferencia hay entre el resultado del Sprint 15 y el del 16? — **Nauzet**
- **Respuesta breve:** «Siete aciertos frente a diez, en el mismo test de 16 preguntas. Pero **no son dos medidas
  independientes**: la corrección que sube a 10 la diseñamos después de analizar los fallos de ese mismo test, y en
  el conjunto de desarrollo no existe el tipo de pregunta que la activa. Por eso la comparación es **condicionada** y
  la referencia **sin sesgo** sigue siendo el **43,8 %**.»
- **Evidencia:** memoria §4 (protocolo y las tres lecturas del test), §5 y §8; riesgo **R-16** en
  `riesgos_eticos.md` §3.
- **Qué no podemos afirmar:** que la mejora se repita con preguntas nuevas, ni que sea estadísticamente
  significativa: los intervalos **[18,8 %–68,8 %]** y **[37,5 %–87,5 %]** se solapan.

### 6 · ¿Cuáles son las limitaciones del modelo? — **Nauzet**
- **Respuesta breve:** «Cuatro, y las decimos en la model card: **no cuenta ni lista** (0 de 4 en recuentos, y la
  métrica no puede acreditarlo: techo 30 de 40); **no cubre** centros, plazas, notas de corte, precios ni calendario;
  en el código oficial acierta **3 de 5**; y **no se puede analizar por familia** porque hay 8 familias para 16
  preguntas.»
- **Evidencia:** `model_card.md` §6 y §8; memoria §7 y §13; riesgos R-09 y R-13. Diapositiva de reserva **R-05**.
- **Qué no podemos afirmar:** cómo rendiría con títulos de familias con pocos ciclos: no hay muestra para decirlo.

### 7 · ¿Qué riesgos tiene usarlo? — **Nauzet**
- **Respuesta breve:** «Tres siguen abiertos y declarados: **R-08** porque el acierto no llega al 80 % pedido,
  **R-09** porque no sabe contar y **R-16** porque la mejora es condicionada. Y hay un uso **prohibido por diseño**:
  resolver admisiones, baremar o decidir sobre el acceso de una persona a la educación. Ese riesgo (R-03) está
  cerrado con una declaración visible en la interfaz.»
- **Evidencia:** `riesgos_eticos.md` §3 (16 riesgos con probabilidad, impacto, medida y evidencia). Diapositiva de
  reserva **R-08**.
- **Qué no podemos afirmar:** que un uso indebido no llegue a ocurrir: lo impedimos con avisos y con el diseño, no
  con un control técnico de quién lo usa.

### 8 · ¿Qué pasa con la privacidad de quien lo usa? — **Nauzet**
- **Respuesta breve:** «No tratamos datos personales: las fuentes son catálogos públicos de títulos y normas. **No
  hay base legal que amparar ni evaluación de impacto que hacer**, y el demostrador **no guarda las consultas** —lo
  comprueba una prueba automática que verifica que no cambia nada en disco—. En el AI Act es **riesgo limitado**, con
  obligación de transparencia: se avisa de que es una IA y se cita la fuente de cada dato.»
- **Evidencia:** `riesgos_eticos.md` §2 y R-12; `demostrador/tests/test_logica.py`
  (`test_no_se_guarda_ninguna_consulta`); memoria §9.
- **Qué no podemos afirmar:** que sea una **certificación de cumplimiento**: es nuestro análisis, y la calificación
  formal corresponde a quien despliegue el sistema. Tampoco hay auditoría de tráfico con usuarios reales.

### 9 · ¿Cómo se mantiene y se actualiza? — **Juanjo**
- **Respuesta breve:** «El artefacto es del Sprint 15 y **no se ha reentrenado**. Si cambia el catálogo oficial hay
  que **rehacer la indexación y volver a evaluar**; y cada cambio en el banco obliga a repetir la medición, porque las
  cifras y el banco van juntos. La model card fija quién responde y cuándo toca reevaluar.»
- **Evidencia:** `model_card.md` §9; memoria §12 (reproducibilidad: versiones fijas, semilla 42, un comando); README
  del S16 §6. Diapositiva de reserva **R-09**.
- **Qué no podemos afirmar:** que exista una monitorización automática en producción: **no está hecha**, y así se
  declara.

### 10 · ¿Qué falta para poder recomendarlo en uso real? — **Juanjo**
- **Respuesta breve:** «Cuatro cosas, por orden: **validar la mejora con preguntas nuevas**, escritas sin mirar el
  test; un **lector que sepa contar y listar** y una métrica que pueda acreditarlo; **ampliar el banco** (al menos
  100 preguntas, estratificado, para poder medir por familia); y añadir la **oferta autonómica**. Ninguna es otro
  algoritmo: son datos y evaluación.»
- **Evidencia:** memoria §13 (trabajo futuro); `model_card.md` §8. Diapositiva **11** y reserva **R-10**.
- **Qué no podemos afirmar:** cuánto subiría el acierto con esas mejoras: **no está medido** y no lo vamos a estimar
  a ojo.

---

## 8 · Ajuste al tiempo del turno

El guion base son **9 min 30 s de relato y demostración**. Las preguntas van aparte. Según el número de equipos:

| Equipos | Turno | Relato | Demo | Preguntas | Qué se recorta |
|---|---|---|---|---|---|
| 5 | 22 min | 13 | 4,5 | 4,5 | Nada: el tiempo extra va a la demo y a las diapositivas de reserva |
| 6 | 18 min | 11 | 3,5 | 3,5 | Guion base + 1 min más de análisis por tipo de pregunta |
| 7 | 15 min | 9 | 3 | 3 | Se fusionan las diapositivas 4 y 5; demo de 3 min |
| 8 | 13 min | 8 | 2,5 | 2,5 | Solo las diapositivas **1, 2, 7, 8, 9, 11 y 12**; el resto, a reserva |

**Regla:** si sobra tiempo, **no se rellena**: se acaba antes. Si falta, **se quitan diapositivas, no se acelera**.

---

## 9 · Lista del día 14/12

- [ ] PDF subido a `sprint-17/` antes de las 8:30 **y** una copia en el ordenador de la defensa.
- [ ] Llegada 15 minutos antes: proyector, sonido y demo probados.
- [ ] **Plan B abierto en otra pestaña** (`plan-B/demo_reserva.mp4`) y también en una memoria USB.
- [ ] Cronómetro y cartel de avisos (8:00 y 9:30).
- [ ] Guion impreso, una copia por persona, con las diez preguntas a mano.
- [ ] Agua y ropa cómoda. Recordatorio: **sabemos más de este proyecto que nadie en la sala**.

**Ensayos que **no** se han hecho todavía** (son presenciales y no se pueden simular desde un documento):
⏳ cronometrado solo el equipo · ⏳ con preguntas de otro equipo · ⏳ ronda extra de las tres preguntas más difíciles
· ⏳ ensayo general con el docente · ⏳ defensa ante el tribunal.

---

## Anexo A · Comprobación de las cifras de la presentación

Cada cifra que aparece en `presentacion_defensa.pdf`, con su fuente exacta en la documentación congelada del Sprint
16. **Todas se comprobaron el 06/12/2026 al preparar este guion**; el detalle completo —29 filas, con las
comprobaciones ejecutadas— está en `plantilla_storytelling.md` §9 bis y en
`docs/auditoria_y_trazabilidad.md`.

| # | Cifra / afirmación | Diap. | Fuente exacta |
|---|---|---|---|
| 1 | 3 fuentes oficiales (MEFPD, TodoFP, BOE) | 2, 5 | memoria §0 y §3 |
| 2 | 223 enseñanzas · 27 familias | 2, 5 | memoria §3; `model_card.md` §3 |
| 3 | 2 501 requisitos de acceso | 2 | memoria §3 |
| 4 | 1 586 módulos · 200 normas · 100 % cobertura · 0 duplicados | 5 | memoria §3 |
| 5 | 9 campos por título | 5 | `model_card.md` §1; memoria §4 |
| 6 | Umbral 0,5221 | 1, 4, 5 | `metadatos.json`; `model_card.md` §1 |
| 7 | 29,8 ms de mediana · p95 62 ms · 180 consultas | 5 | memoria §10; `model_card.md` §1 y §5 |
| 8 | 0,33 s de carga del modelo (la diapositiva 5 **no** da el arranque; la cifra única de arranque es **1,5–1,9 s** y aparece solo en la reserva **R-07**) | 5 · R-07 | memoria §10 |
| 9 | Banco de 40 preguntas · partición 24/16 · semilla 42 | 6, 7 | memoria §4; `model_card.md` §3 |
| 10 | 25 configuraciones comparadas | 6 | `sprint-15/registro.csv`; memoria §2 |
| 11 | Método simple 4/16 = 25,0 % | 6, 7 | memoria §5; `model_card.md` §5 |
| 12 | Modelo S15: 7/16 = 43,8 % | 6, 7 | memoria §5; `metricas_s16.json` `antes.test` |
| 13 | 4 correcciones probadas, 1 adoptada | 6 | memoria §8 y §12 (Anexo A) |
| 14 | Sistema entregado: 10/16 = 62,5 % | 1, 7, 12 | `metricas_s16.json` `despues.test`; memoria §5 y §8 |
| 15 | 0/16 respuestas inventadas | 1, 7, 8, 12 | `metricas_s16.json` `alucinaciones: 0` |
| 16 | IC 95 %: [37,5–87,5] y [18,8–68,8] | 7 | `metricas_s16.json` `test_ic95`; memoria §5 |
| 17 | 80 % exigido (= 12,8/16) y ≤ 10 % inventadas | 3, 7, 11 | memoria §1 |
| 18 | Subgrupos: 3/3 · 2/2 · 2/3→3/3 · 0/4→2/4 · 0/4 | 9 | `model_card.md` §6; cuaderno 04 §11 |
| 19 | Código oficial: 1/5 → 3/5 | 9 | `model_card.md` §4 y §6 |
| 20 | Techo de la métrica 30/40 = 75 % | 9, 11 | memoria §13; `model_card.md` §5 |
| 21 | R-08, R-09 y R-16 abiertos · 16 riesgos · riesgo limitado | 10 | `riesgos_eticos.md` §2 y §3 |
| 22 | 29 pruebas en verde | 5 | **Ejecutado el 06/12/2026:** `pytest -q` → `29 passed in 3.93s` |
| 23 | 12242303 y 2 000 horas | 8 | **Ejecutado el 06/12/2026** contra `demostrador/logica.py` |

**Comprobación de coherencia:** las cifras de la presentación coinciden con la memoria, la *model card*, los riesgos
y `modelo/metricas_s16.json`. **Ninguna es nueva: este sprint no mide nada.**

---

## Anexo B · Uso de IA en la preparación de esta defensa (declaración)

- **Qué se pidió:** a un asistente de IA (**DeepSeek Harness**) se le pidió **ordenar el relato con la pirámide de la
  comunicación**, proponer **títulos-conclusión**, **redactar borradores** de la plantilla, del guion, de las
  diapositivas y de las ilustraciones a partir de los documentos del Sprint 16, **preparar el borrador de las diez
  preguntas** y **generar los diagramas** con un sistema de diseño propio.
- **Qué se revisó a mano:** las **29 cifras** del anexo A, una a una, contra la memoria, la *model card*, los riesgos
  y `metricas_s16.json`; que el 62,5 % aparezca **siempre** con la advertencia de comparación condicionada; que no se
  haya añadido ningún resultado, usuario, encuesta ni comparación que no esté en la memoria congelada; y que el
  reparto de voces coincida con los roles del README del S16 §10.
- **Qué se ha ejecutado y comprobado aquí, además:** las **29 pruebas** del demostrador (`pytest -q`, en verde), las
  cinco salidas de la demostración contra `demostrador/logica.py` (2 000 horas, 12242303, «No consta» en centros,
  negativa a inventar y aviso de entrada vacía) y las propiedades del vídeo del plan B con `ffprobe`.
- **Ningún dato del proyecto procede de la IA**: todos salen de los ficheros del Sprint 16 o de la ejecución real del
  demostrador.
