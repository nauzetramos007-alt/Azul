# Registro de riesgos éticos y legales · Sprint 16 (cerrado)

**Proyecto:** Asistente de FP · Brief 3 · curso IFCD107 · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo
**Versión:** **S16 (revisión de cierre)** · anteriores: S14 (28/11/2026, revisión tras el dictamen GO) y S15 (3/12/2026)
**Responsable de IA responsable en este sprint:** Nauzet · **Scrum Master:** Juanjo
**Alta de riesgos de la revisión de cierre:** se añade **R-16** (mejora condicionada por el análisis del test) a
propuesta de la auditoría interna. **Ejecución técnica registrada:** 2026-11-29 · **Fecha de entrega:** 10/12/2026.

> Este documento **cierra** el registro que se abrió en el Sprint 14. Se parte de aquel registro real
> (`sprint-14/riesgos_eticos.md`, con R-01…R-07) y de los riesgos que el Sprint 15 añadió, y se hace lo que
> faltaba: **poner estado y evidencia en cada riesgo alto**, justificar la clasificación **RGPD / AI Act** y
> escribir las limitaciones que pasan a la *model card* y a la memoria.
>
> **Los ficheros de S14 y S15 no se han tocado.** Este documento los cita y los continúa; no los reescribe.
>
> **Qué es y qué no es este documento.** Es un **análisis de riesgos del equipo** con la evidencia medida.
> **No es una certificación de cumplimiento legal** ni un dictamen jurídico: describe qué obligaciones
> aplican al sistema que realmente se ha construido y qué se ha hecho al respecto.

---

## 0 · Cómo se resolvió la colisión de identificadores (R-06 y R-07)

Al abrir el Sprint 16 se detectó un problema real de trazabilidad: **el registro de S14 y el README de S15 usaban
los mismos números para riesgos distintos**.

| ID | S14 (`sprint-14/riesgos_eticos.md`) | S15 (README §7, riesgos nuevos) | **Resolución en S16** |
|---|---|---|---|
| R-01 | Invención de títulos, requisitos o normas | (mismo riesgo, con la medición de S15) | **R-01** se conserva |
| R-02 | Requisitos de acceso incompletos o desactualizados | — | **R-02** se conserva |
| R-03 | Uso para decidir sobre personas | — | **R-03** se conserva |
| R-04 | Cobertura incompleta presentada como completa | — | **R-04** se conserva |
| R-05 | Catálogo estatal leído como oferta local | — | **R-05** se conserva |
| **R-06** | **Se almacenan consultas de usuarios** | **Acierto insuficiente para producción** | **Colisión.** El de S14 pasa a **R-12**; el de S15 pasa a **R-08** |
| **R-07** | **Sesgo de cobertura por familia** | **Recuentos y listados fuera de alcance** | **Colisión.** El de S14 pasa a **R-13**; el de S15 pasa a **R-09** |
| R-08 | — | Dependencia de un vocabulario escrito a mano | **R-10** |
| R-09 | — | Explicabilidad limitada | **R-11** |

**Regla aplicada:** los siete identificadores de S14 (**R-01…R-07**) son los que más se citan en la documentación
anterior, así que **no se renumeran**; los cuatro riesgos que el README de S15 añadió se renumeran a **R-08…R-11**
y los dos de S14 que chocaban (consultas almacenadas y sesgo por familia) pasan a **R-12 y R-13**. **No se ha
borrado ninguna fila**: la equivalencia queda escrita arriba y en la tabla de §3 cada riesgo dice de qué sprint
viene. Los riesgos propios de S16 son **R-14 y R-15**.

---

## 1 · Checklist ético (versión proyecto final, cerrada)

Estado: **✔** cumplido con evidencia · **◐** parcial · **✘** no cumplido · **n/a** no aplica (justificado).
La columna **S16** es la que se cierra en este sprint; las anteriores se conservan por trazabilidad.

### A1 · Propósito y proporcionalidad

| Pregunta | S14 | S15 | **S16** | Evidencia |
|---|---|---|---|---|
| ¿Qué problema resolvemos y para quién? ¿Hace falta IA? | ✔ | ✔ | **✔** | Se ahorra abrir tres fuentes (catálogo MEFPD, TodoFP y BOE) para verificar un título. El sistema elegido es el **más simple que cumple**: TF-IDF + 12 coeficientes legibles, sin GPU (`model_card.md` §1) |
| ¿Qué pasa si el modelo falla? ¿Quién sale perjudicado? | ✔ | ✔ | **✔** | Quien consulta puede recibir un requisito equivocado. Medido: **0 alucinaciones** en test (S15 y S16) y **10/16 de acierto**; la mitigación M-4 corrige 3 de los fallos de título (§8). Aviso de incertidumbre en cada respuesta del demostrador |
| ¿Hay usos indebidos previsibles? ¿Qué **no** debe hacerse? | ✔ | ✔ | **✔** | Prohibido por diseño: recomendar un ciclo, ordenar opciones o emitir baremos. Está en la *model card* §2, en el aviso del demostrador y en el README |

### A2 · Datos y privacidad (RGPD / LOPDGDD)

| Pregunta | S14 | S15 | **S16** | Evidencia |
|---|---|---|---|---|
| ¿Hay datos personales? ¿Se pueden evitar? | ✔ | ✔ | **✔** | **No hay ninguno**: las fuentes son catálogos públicos de títulos, módulos y normas. Verificado en las cuatro fuentes (`plan_datos_licencias.md` §6 y §8) |
| ¿Base legal y finalidad? ¿Se informa? | n/a | n/a | **n/a** | Sin datos personales no hay tratamiento que amparar (art. 6 RGPD no aplica) |
| ¿Datos sensibles (salud, biometría, menores, origen)? | ✔ | ✔ | **✔** | Ninguno |
| ¿Se pueden reidentificar personas? | ✔ | ✔ | **✔** | Las salidas son títulos oficiales, códigos y enlaces públicos |
| ¿Licencias compatibles y fuente citada? | ✔ | ✔ | **✔** | Tres fuentes **sin licencia CC**, con condiciones propias de reutilización comprobadas con URL y texto literal; el código del equipo es MIT y los textos oficiales conservan su licencia |
| ¿El demostrador guarda datos de usuarios? | ◐ | ◐ | **✔** | **Verificado con una prueba automática**: `test_no_se_guarda_ninguna_consulta` comprueba que las carpetas del demostrador no cambian tras varias consultas. No hay sesiones, ni cuentas, ni registro de logs |

### A3 · Sesgo y equidad

| Pregunta | S14 | S15 | **S16** | Evidencia |
|---|---|---|---|---|
| ¿Quién falta en los datos? | ✔ | ✔ | **✔** | El catálogo es **estatal**: sin oferta autonómica, centros ni plazas. Familias de 2 títulos frente a otras de 22 |
| ¿Variables proxy de atributos protegidos? | ✔ | ✔ | **✔** | No hay variables de personas: el sesgo posible es **de cobertura y de tipo de pregunta**, no demográfico |
| ¿Se ha medido el rendimiento **por subgrupos**? | ◐ | ✘ | **✔** | **H12 cerrada**: métricas por `tipo`, `espera`, grado y por «¿pide el código oficial?». Resultado en §8 y en `notebooks/04_evaluacion.ipynb` §8 |
| ¿Se han aplicado **y evaluado** mitigaciones? | ◐ | ✘ | **✔** | Cuatro medidas probadas, tres descartadas con datos y **una aplicada y medida antes/después por subgrupo** (§8). Incluye el coste |

### A4 · Transparencia y explicabilidad

| Pregunta | S14 | S15 | **S16** | Evidencia |
|---|---|---|---|---|
| ¿El usuario sabe que habla con una IA? | ✔ | ✔ | **✔** | El demostrador lo dice en el encabezado y en el pie; el aviso de cada respuesta lo repite |
| ¿Se explica qué pesa y con qué límites? | ◐ | ◐ | **✔** | Importancia por permutación de S15 (`explicacion_modelo.png`, calculada sobre desarrollo) + **matriz de confusión y curvas de S16**; la memoria explica que la importancia **dice qué usa el modelo, no qué provoca el acierto** |
| ¿Se muestra la incertidumbre? | ✔ | ✔ | **✔** | Umbral 0,5221, probabilidad por respuesta, etiqueta de confianza y **aviso con las cifras reales**: «acierta 10 de 16 (62,5 %), intervalo del 95 % [37,5 %, 87,5 %], 0 alucinaciones» |
| ¿Existe *model card*? | ✘ | ✘ | **✔** | `model_card.md`, 9 apartados, con las mismas cifras que la memoria y el aviso del demostrador |

### A5 · Supervisión humana y robustez

| Pregunta | S14 | S15 | **S16** | Evidencia |
|---|---|---|---|---|
| ¿Hay una persona que revisa y puede corregir? | ✔ | ✔ | **✔** | Uso informativo: la decisión de matricularse es de la persona, con la ficha oficial delante. El sistema **no** decide admisiones |
| ¿Qué pasa con entradas fuera de distribución o erróneas? | ✔ | ✔ | **✔** | Probado con **3 entradas normales, 1 imposible y 1 vacía** (+ entrada de solo dígitos y de 400 caracteres): mensajes claros y sin romperse. 29 pruebas automáticas en verde |
| ¿Se ha probado con datos distintos? | ✔ | ✔ | **✔** | Banco con 24 de desarrollo y 16 de test separados **antes** de medir; incluye 8 preguntas sin respuesta y 4 con premisa falsa |
| ¿Riesgo de sobreconfianza del usuario? | ✔ | ✔ | **✔** | Aviso de límites en cada respuesta; y en la interfaz se muestra el resultado real (62,5 %) junto al umbral del cliente (80 %) **que no se alcanza** |

### A6 · Impacto y sostenibilidad

| Pregunta | S14 | S15 | **S16** | Evidencia |
|---|---|---|---|---|
| ¿Impacto social, laboral o ambiental? | ✔ | ✔ | **✔** | Sin GPU: la decisión completa tarda ~0,03 s por consulta. El coste de cómputo es mínimo y está declarado |
| ¿Se ha elegido el modelo más simple que cumple? | ✔ | ✔ | **✔** | Sí: una regresión logística de 12 coeficientes dentro del ruido del mejor modelo neuronal, que era 6× más lento |

---

## 2 · Clasificación RGPD / AI Act (justificada, no certificada)

| Cuestión | Respuesta y justificación |
|---|---|
| **¿Trata datos personales?** | **No.** Las fuentes son catálogos públicos de títulos, módulos y normas oficiales. El banco de evaluación contiene preguntas de ejemplo, sin datos de personas |
| **¿Base legal / EIPD?** | **No aplica**: sin datos personales no hay tratamiento que amparar ni evaluación de impacto que hacer |
| **Clasificación AI Act** | **Riesgo limitado**, por **obligaciones de transparencia**. Es un **sistema conversacional que informa a personas**: hay que dejar claro que se interactúa con una IA y de dónde sale cada dato |
| **¿Por qué no es alto riesgo?** | El anexo III considera alto riesgo los sistemas que **evalúan o deciden sobre el acceso de personas a la educación**. Este asistente **no evalúa, no barema, no ordena ni puntúa**: informa sobre el catálogo. Ese uso está **prohibido por diseño** (R-03) y así se declara en la interfaz |
| **Obligaciones que se derivan** | (1) **Transparencia**: avisar de que es un sistema de IA; (2) **trazabilidad a la fuente oficial** en cada respuesta, con enlace para que la persona verifique; (3) **exactitud**: no inventar y decir «no consta» cuando el dato no está; (4) **supervisión humana**: la decisión final es de la persona |
| **Riesgo residual declarado** | El sistema **no alcanza el 80 % de acierto** que se fijó como umbral del cliente (62,5 % en test). Por eso **no se entrega como servicio**, sino como **demostrador con límites escritos** |

> **Advertencia de alcance:** esto es el **análisis del equipo** sobre el sistema construido. La calificación
> formal de un sistema concreto corresponde a quien lo despliegue, con asesoramiento jurídico.

---

## 3 · Registro de riesgos (cerrado)

**Probabilidad (P)** e **impacto (I)** de 1 a 3. **Nivel = P × I:** 1-2 bajo · 3-4 medio · 6-9 alto.
**Estado:** *Cerrado* = mitigado y con evidencia medida · *Mitigado* = medida aplicada, sin métrica propia ·
*Abierto* = se comunica al cliente o queda para trabajo futuro.

| ID | Riesgo (qué puede ir mal y a quién afecta) | Origen | P | I | Nivel | Medida de mitigación | Estado en S16 | Evidencia |
|---|---|---|---|---|---|---|---|---|
| **R-01** | El asistente **inventa** un título, un requisito o una norma | S14 | 2 | 3 | **6 alto** | Responder solo con registros de las fuentes; citar la ficha oficial; «No consta» si no hay evidencia | **Cerrado** | **0/16 alucinaciones** en test (S15 y S16) y **0/24** en desarrollo. Guardas del demostrador: abstención del clasificador, cita que no existe → no se contesta, petición de inventar → no se atiende |
| **R-02** | **Requisito de acceso incompleto o desactualizado** | S14 | 2 | 3 | **6 alto** | Mostrar el texto literal del requisito y enlazar a ficha y BOE; no resumir con el modelo | **Mitigado** | El demostrador **no resume** requisitos: devuelve el campo y la URL oficial. Los 2 501 requisitos son texto literal de la ficha |
| **R-03** | Uso del asistente para **decidir sobre personas** | S14 | 1 | 3 | 3 medio | Uso no permitido declarado en README, *model card* y demostrador; el sistema no puntúa ni ordena | **Cerrado** (declaración) | Aviso visible en la interfaz y §2 de la *model card*. No existe ninguna función de puntuación en el código |
| **R-04** | **Cobertura incompleta** presentada como completa | S14 | 3 | 2 | **6 alto** | Declarar cobertura por campo; no interpretar la ausencia de un campo como ausencia real | **Cerrado** | Limitaciones en el aviso del demostrador y en `08_control_calidad.py` (S14). Horas por módulo: cobertura del 2,1 % y **declarada** |
| **R-05** | El **catálogo estatal** se lee como oferta local | S14 | 3 | 2 | **6 alto** | Declarar el alcance en cada respuesta | **Cerrado** | El aviso de cada respuesta dice «cubre solo el catálogo estatal de Grados D y E». Pregunta de prueba P30 devuelve «No consta» |
| **R-08** *(era R-06 en S15)* | **Acierto insuficiente para producción** | S15 | 3 | 3 | **9 alto** | Decir la cifra real en todos los documentos y no presentar el sistema como resuelto | **Abierto y declarado** | Test: **43,8 % → 62,5 %** tras la mitigación; umbral del cliente: 80 %. Se comunica como límite, no se maquilla |
| **R-09** *(era R-07 en S15)* | **Recuentos y listados fuera de alcance** (10 de 40 preguntas) | S15 | 3 | 2 | **6 alto** | Declarar que no cuenta ni lista; el sistema responde «No consta» | **Abierto y declarado** | Subgrupo `agregado`: **0/6 en desarrollo y 0/4 en test**. La métrica congelada no puede acreditar un recuento (techo 30/40) |
| **R-10** *(era R-08 en S15)* | Dependencia del **vocabulario escrito a mano** de fuera de alcance | S15 | 2 | 2 | 4 medio | Documentar su aporte medido y revisarlo si cambia el catálogo | **Mitigado** | Ablación de S15: **0,18 de acierto**. En S16 la señal de alcance se usa para el análisis de subgrupos, no para decidir |
| **R-11** *(era R-09 en S15)* | **Explicabilidad limitada**: la importancia no es causal | S15 | 2 | 2 | 4 medio | Declararlo en la *model card* y en la memoria | **Cerrado** (documentado) | `model_card.md` §8 y memoria §5 y §6 |
| **R-12** *(era R-06 en S14)* | Se **almacenan consultas** de usuarios en el demostrador | S14 | 1 | 3 | 3 medio | No guardar preguntas ni identificadores: sin sesiones, sin cuentas, sin logs | **Cerrado** | **Prueba automática** `test_no_se_guarda_ninguna_consulta`: el contenido de las carpetas es idéntico antes y después de varias consultas |
| **R-13** *(era R-07 en S14)* | **Sesgo de cobertura por familia** (familias de 2 títulos) | S14 | 2 | 2 | 4 medio | Medir por subgrupo y avisar cuando la evidencia es débil | **Cerrado con limitación** | En test hay 8 familias para 16 preguntas → **no analizable** (se dice). Se mide el **grado**: Medio 4/7 y Superior 3/7 tras la mitigación |
| **R-14** *(nuevo en S16)* | La mitigación M-4 **fuerza el título citado**: si la persona cita un título equivocado, la respuesta sigue la cita | S16 | 2 | 2 | 4 medio | Exigir coincidencia alta con el catálogo (Jaccard ≥ 0,80) y **no contestar** si la cita no existe | **Mitigado y medido** | En desarrollo la medida es **neutra** (18/24 → 18/24, 0 coste); la cita inexistente (P37) devuelve «No consta»; el umbral de coincidencia es insensible entre 0,6 y 1,0 |
| **R-15** *(nuevo en S16)* | **Sobreconfianza** del cliente al ver la mejora (43,8 % → 62,5 %) | S16 | 2 | 2 | 4 medio | Publicar siempre la cifra **con su intervalo** y con el umbral que **no** se alcanza; declarar que los intervalos del antes y el después se solapan | **Cerrado** (comunicación) | Memoria §8, *model card* §5 y §8, aviso del demostrador |
| **R-16** *(nuevo en la revisión de cierre)* | **Mejora condicionada por el análisis del test**: la corrección M-4 se diseñó a partir de los fallos del propio test y no tiene validación independiente, así que la cifra de 10/16 (62,5 %) puede leerse como un rendimiento que no se ha demostrado | S16 | 3 | 2 | **6 alto** | Comunicar la cifra **siempre como comparación condicionada** y mantener el **43,8 %** como referencia no sesgada; **no usarla para prometer rendimiento**; validar con **preguntas nuevas** (S17) | **Abierto y declarado** | Auditoría metodológica de cierre (carpeta de trabajo de la auditoría, no incluida en esta entrega): la regla se diseñó con el diagnóstico de errores del test y en desarrollo no existe el subtipo que la motiva (0 preguntas afectadas de 24) |

> **Nota sobre R-12 (privacidad):** la comprobación de que el demostrador no guarda consultas se apoya en una
> **prueba automática** (`test_no_se_guarda_ninguna_consulta`, que compara el contenido de las carpetas antes y
> después de varias consultas) y en la revisión del código. **No** se ha hecho una auditoría de tráfico real con
> usuarios, así que la evidencia es de diseño y de prueba, no de explotación.

**Riesgos altos (nivel ≥ 6):** R-01, R-02, R-04 y R-05 (**cerrados**), R-08 y R-09 (**abiertos y declarados**) y
**R-16** (**abierto y declarado**, alto por probabilidad 3 × impacto 2).
De los **cuatro riesgos altos del registro de S14** (R-01, R-02, R-04 y R-05) **ninguno queda sin medida**; los tres
que se añadieron después (R-08, R-09 y R-16) se entregan **abiertos, medidos y explicados** al cliente: son límites
del sistema y de su evaluación, no tareas olvidadas.

---

## 4 · Cierre del registro

**¿Qué riesgos altos quedaron mitigados y con qué evidencia?**
R-01 con **0 alucinaciones en 40 preguntas** y cuatro guardas en el código; R-02 con la lectura literal y el enlace
oficial; R-04 con la cobertura declarada por campo; R-05 con el aviso de alcance estatal en cada respuesta.

**¿Qué riesgos residuales se aceptan y se comunican?**
**R-08**: el acierto en test es **62,5 %** (umbral del cliente: 80 %) — el asistente sirve para orientar y verificar,
**no** para producción. **R-09**: **no sabe contar ni listar**. **R-16**: la cifra del 62,5 % es una **comparación
condicionada** y no puede presentarse como rendimiento esperado. Los tres están en la *model card*, en la memoria y
en el aviso del demostrador.

**Sobre esta revisión:** el registro lo ha revisado el **propio equipo** (auditoría interna de cierre). **No ha
habido verificación por una persona ajena**: el repositorio no está publicado y la prueba en limpio externa está
pendiente. Por eso ninguna fila dice «verificado por un tercero».

**Limitaciones y usos no permitidos (pasan a la *model card* y a la memoria):**

1. Cubre **solo el catálogo estatal** de Grados D y E: sin centros, plazas, notas de corte, precios ni calendario.
2. **No** debe usarse para resolver admisiones, baremar a personas ni decidir sobre su acceso a la educación.
3. **No** responde recuentos ni listados, ni horas por módulo (cobertura del 2,1 %).
4. La respuesta es **orientativa**: la persona debe verificar el dato en la ficha oficial enlazada.
5. **No** se ha reentrenado el modelo en S16: si cambia el catálogo, el artefacto queda obsoleto.

**Uso de IA en el desarrollo de este sprint (declarado):** se pidió apoyo para escribir y depurar el código del
cuaderno, del demostrador y de las pruebas, y para revisar la redacción de la documentación. **Comprobado a mano:**
que el cuaderno reproduce exactamente las **16 decisiones de test** del Sprint 15 y sus 9 fallos, que las 29 pruebas
automáticas pasan, que el demostrador **no escribe nada en disco**, que las figuras y las tablas de la memoria salen
de las mismas cifras y que, de las **tres lecturas del test en todo el proyecto** (la evaluación única de S15 y dos en
S16), **ninguna sirvió para elegir el modelo**. La última lectura del sprint midió una regla ya elegida y validada en
desarrollo; por eso la comparación 7/16 → 10/16 se declara **condicionada** (riesgo R-16).
**Fallos detectados y corregidos:** (1) la primera versión de la curva del umbral usaba el resultado **final** de
cada pregunta en lugar de «qué pasaría si contestara», y daba una meseta falsa de 21 preguntas contestadas; se
detectó porque contradecía el recuento de la evaluación y se corrigió; (2) el cuaderno afirmaba que la mitigación
M-4 no degrada nada **antes** de comprobarlo: se añadió la comprobación en desarrollo y una prueba que falla si baja
el acierto.

**Ejecución técnica de las mediciones:** 2026-11-29 · **Fecha de entrega:** 10/12/2026
**Responsable de IA responsable:** Nauzet · **Scrum Master:** Juanjo
**Firma del equipo:** pendiente de la congelación (⏳); el documento está cerrado en contenido, **no firmado**.
