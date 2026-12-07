# Sprint 17 · «La defensa» · EQUIPO AZUL · Nauzet y Juanjo

**Proyecto:** Asistente de FP · **Brief:** 3 · **Curso:** IFCD107 · Especialista en IA
**Hitos:** ensayo general **11/12/2026** · **defensa final 14/12/2026**
**Preparación de esta carpeta:** 06/12/2026, partiendo de la documentación congelada del Sprint 16.
**Revisión, corrección y cierre de los archivos:** **07/12/2026** (ver §0).

> **Qué es esta carpeta.** La entrega definitiva del **Sprint 17** del Equipo Azul: la presentación de defensa, la
> plantilla de storytelling, el guion, las diapositivas de reserva, las hojas individuales y las ilustraciones
> didácticas que se proyectan al responder preguntas. **Este sprint no produce resultados nuevos:** cuenta, con
> lenguaje visual, los resultados medidos en el Sprint 16.
>
> **La frontera, dicha una vez:** el **43,8 %** es la referencia **sin sesgo**; el **62,5 %** es el sistema entregado y
> es una **comparación condicionada**; el **80 %** es un objetivo **no alcanzado**, y la ruta hasta él es una
> **propuesta sin medir**. Nada de eso se maquilla en ninguna diapositiva.

---

## 0 · Estado verificado el 07/12/2026 (léase antes que nada)

Comprobación hecha **con herramienta** (`ffprobe`/`ffmpeg`, PyMuPDF, `sha256`) sobre los archivos de esta misma
carpeta, sin modificar ninguno. Lo que sigue **sustituye a cualquier dato de este README que hubiera quedado
desfasado**.

| Fichero | Estado real comprobado el 07/12/2026 |
|---|---|
| `sprint-17/presentacion_defensa.pdf` | **Mazo de defensa definitivo: 12 páginas** (960 × 540 pt, 16:9), **63 891 B**, `sha256 f9187f2b…c74bb743`. Abierto y verificado página a página: títulos de «MENSAJE ÚNICO» a «EL MISMO MENSAJE, OTRA VEZ». La **diapositiva 11** incluye la **ruta al 80 % con sus cuatro peldaños**, marcada como propuesta no medida. Coincide **diapositiva por diapositiva** con el storyboard de `plantilla_storytelling.md` §5 y con el guion §2.2. |
| `sprint-17/presentacion_reserva.pdf` | **Diapositivas de reserva definitivas: 11 páginas** = **portada** («DIAPOSITIVAS DE RESERVA», con el índice R-02 … R-11) **+ las diez láminas R-02 a R-11** (960 × 540 pt), **237 636 B**, `sha256 41a24908…beb3dfa8`. Son exactamente las que citan el `guion_defensa.md` §7 y la `plantilla_storytelling.md` §9. |
| `plan-B/demo_reserva.mp4` | **Vídeo narrado del plan B.** H.264 (perfil High, nivel 4.1) · **1920 × 1080** · **30 fps** · **143,13 s (2 min 23 s)** · **14 998 336 B ≈ 14,3 MB** · **audio AAC-LC estéreo a 48 kHz** con **narración real** (media −21,0 dB, pico −4,3 dB). Decodifica el archivo completo **sin errores**. `sha256 965bf5d8…a3deff3`. Contiene **las diez escenas** de la aplicación real. **En la carpeta no hay ningún `demo.mp4`: el vídeo del plan B es `demo_reserva.mp4`.** |
| Resto de `sprint-17/` | `plantilla_storytelling.md`, `guion_defensa.md` y las dos hojas individuales: presentes, completos y con las referencias a diapositivas apuntando a páginas que existen. |
| `ilustraciones/` | **10 PNG** de 2 666 × 1 500 px, válidas y **todas distintas** entre sí. |

### 0 bis · Lo que se corrigió el 07/12/2026

La revisión del 06/12 detectó que **los dos PDF estaban cruzados**: en el hueco de la defensa había una versión de
12 diapositivas **sin los cuatro peldaños de la ruta al 80 %**, y en el hueco de la reserva estaba una presentación
**ampliada de 22 páginas** del Sprint 16 (`Asistente_FP_S16_comprension.pdf`), no el mazo técnico **R-02 … R-11**.

**Resuelto el 07/12/2026**, sin tocar ninguna carpeta anterior y sin perder nada:

1. Se ha repuesto el **mazo de defensa de 12 diapositivas** que coincide con el storyboard y con el guion, y que sí
   lleva en la diapositiva 11 la ruta al 80 % con sus **cuatro peldaños**.
2. Se ha repuesto el **mazo de reserva de 11 páginas** (portada + R-02 … R-11), que es el que citan el guion §7 y la
   plantilla §9.
3. El **PDF del Sprint 16 de 22 páginas** (`Asistente_FP_S16_comprension.pdf`) queda **intacto y fuera de esta
   entrega**, en la carpeta de respaldo `..\Sprint-17_06-12-2026\sprint-17\presentacion_reserva.pdf` (599 882 B). No
   se ha borrado ni alterado: simplemente **no** es material del Sprint 17.
4. Se ha sustituido el vídeo del plan B por su **versión narrada con audio** (143,13 s, 1920 × 1080, 30 fps), que es
   la que se ha verificado arriba; la copia muda anterior (83,2 s, 1280 × 686) sigue guardada en la carpeta de
   respaldo.

> **No hay versiones duplicadas en esta carpeta.** Hay **un** PDF de defensa, **un** PDF de reserva y **un** vídeo del
> plan B. Las versiones anteriores viven en `..\Sprint-17_06-12-2026\`, que se conserva como respaldo.

---

## 1 · Qué se sube al repositorio del equipo (`sprint-17/`)

Según la **Tabla A** del enunciado oficial. **6 ficheros:**

| Fichero | Origen oficial | Qué es |
|---|---|---|
| `sprint-17/presentacion_defensa.pdf` | **Lo creáis** · se sube | El mazo de **defensa: 12 diapositivas**, 16:9, con la línea del 80 % en el gráfico clave, el diagrama de la cadena de funcionamiento, el gráfico por subgrupo, las cinco escenas reales de la demo y, en la **diapositiva 11**, la **ruta al 80 % con sus cuatro peldaños**. |
| `sprint-17/plantilla_storytelling.md` | **Lo modificáis** · se sube | Audiencia y 8 términos traducidos, mensaje único, pirámide, arco de 7 momentos, storyboard con voces, pitch de 3 min, comprobación final, **las 29 cifras trazadas** y la revisión con la rúbrica |
| `sprint-17/autoevaluacion_nauzet.md` | **Ya hecha** · se sube | Hoja individual de Nauzet (autoevaluación + coevaluación) |
| `sprint-17/autoevaluacion_juanjo.md` | **Ya hecha** · se sube | Hoja individual de Juanjo (autoevaluación + coevaluación) |
| `sprint-17/guion_defensa.md` | Opcional · **lo hacemos** | Defensa de 10 min con reparto, **las 10 preguntas con el dato y quién contesta**, guion de la demo y método RESPONDE |
| `sprint-17/presentacion_reserva.pdf` | Extra · **lo hacemos** | **Diapositivas de reserva: 11 páginas** = portada + **R-02 a R-11** (arquitectura y datos, métrica y partición, los fallos uno a uno, subgrupos, umbral, latencia, los 16 riesgos, reproducir todo, qué no se puede afirmar, figuras del cuaderno) |

**Los 4 primeros son obligatorios; los 2 últimos son opcionales** y están porque el equipo los ha hecho. Con ellos se
alcanza el nivel 🔴 **extra** de la rúbrica en «Corrección técnica» y «Reproducibilidad».

---

## 2 · Qué hay en el resto de la carpeta

| Carpeta / fichero | Qué es | ¿Se sube al repositorio? |
|---|---|---|
| `ilustraciones/` (10 PNG) | Las **ilustraciones didácticas** con cabecera **COMPRENSIÓN**, para proyectar al responder preguntas (2 666 × 1 500 px cada una) | **No**: son material de apoyo de la defensa |
| `plan-B/demo_reserva.mp4` | El **vídeo del plan B**, narrado: la aplicación real, 2 min 23 s (143,13 s), 1920 × 1080, 30 fps, audio AAC estéreo a 48 kHz | **No**: el enunciado dice expresamente que no se sube; va en el ordenador o en una memoria USB |
| `plan-B/LEER.md` | Qué es el vídeo, sus propiedades verificadas y cómo se usa el día de la defensa | No |
| `docs/auditoria_y_trazabilidad.md` | Inventario de lo examinado, requisitos comprobados, **las discrepancias encontradas y cómo se resolvieron**, **29 cifras trazadas** y las comprobaciones ejecutadas | **No**: justificación para el equipo y para el docente |

---

## 3 · Cómo se lee la entrega en 5 minutos

1. **Abrir `sprint-17/presentacion_defensa.pdf`** y **leer solo los títulos** de las diapositivas. Cuentan la
   historia sin oír al orador: *una duda de FP obliga a abrir tres webs → el cliente quería comprobar el dato → el
   sistema busca, decide y se calla → 223 títulos y una regla → tres sprints → de 4 a 10 de 16 sin inventar nada →
   cinco escenas en directo → funciona callarse y leer, no contar → tres riesgos abiertos → tres acciones y una ruta
   honesta al 80 % → el mismo mensaje otra vez*. Ese recorrido de **12 títulos** es el del mazo que está en la carpeta.
2. **Comprobar tres cifras** contra la memoria del Sprint 16: **7/16 = 43,8 %** · **10/16 = 62,5 % (condicionado)** ·
   **29,8 ms de mediana (p95 62 ms)**. Están en `docs/memoria_tecnica.pdf` §5 y §10 y en `modelo/metricas_s16.json`,
   ambos del paquete del Sprint 16.
3. **Abrir `sprint-17/plantilla_storytelling.md`** y bajar al **§9 bis**: las 29 cifras, una a una, con su fichero y
   su sección.
4. **Abrir `sprint-17/guion_defensa.md` §7**: las 10 preguntas probables con el dato y quién responde. Las dos
   personas responden cinco cada una.
5. **Lanzar la demo** con `streamlit run demostrador/app.py` desde la raíz del Sprint 16 (los pasos están en
   `sprint-17/guion_defensa.md` §6). Si falla, `plan-B/demo_reserva.mp4`.

---

## 4 · Estructura completa

```text
Sprint-17_07-12-2026/
├── README.md                            ← este documento
├── sprint-17/                           ← LO QUE SE SUBE AL REPOSITORIO DEL EQUIPO
│   ├── presentacion_defensa.pdf         ✅ mazo de defensa, 12 diapositivas, 960 × 540 pt
│   ├── plantilla_storytelling.md        ✅ plantilla rellenada + trazabilidad + rúbrica
│   ├── guion_defensa.md                 ✅ (opcional) 10 min + 10 preguntas con quién contesta
│   ├── presentacion_reserva.pdf         ✅ (extra) portada + R-02 … R-11, 11 páginas, 960 × 540 pt
│   ├── autoevaluacion_nauzet.md         ✅ hoja individual
│   └── autoevaluacion_juanjo.md         ✅ hoja individual
├── ilustraciones/                       ← material de apoyo de la defensa (no se sube)
│   ├── C01_arquitectura_del_asistente.png
│   ├── C02_flujo_de_una_consulta.png
│   ├── C03_recuperacion_del_conocimiento.png
│   ├── C04_como_se_evalua_la_calidad.png
│   ├── C05_evolucion_del_acierto.png
│   ├── C06_donde_acierta_y_donde_falla.png
│   ├── C07_abstencion_responsable.png
│   ├── C08_ruta_hacia_el_80_por_ciento.png
│   ├── C09_comparativa_S16_S17.png
│   └── C10_riesgos_abiertos_y_medidas.png
├── plan-B/
│   ├── demo_reserva.mp4                 ← vídeo del plan B, narrado
│   │                                       (1920 × 1080 · 30 fps · 143,13 s · AAC 48 kHz estéreo · no se sube)
│   └── LEER.md
└── docs/
    └── auditoria_y_trazabilidad.md       ← auditoría, correcciones y trazabilidad (no se sube)
```

**20 ficheros en total: este `README.md`, 6 en `sprint-17/`, 10 ilustraciones, 2 en `plan-B/` y 1 en `docs/`.** No
hay copias duplicadas ni material obsoleto.

---

## 5 · Las ilustraciones didácticas

Cada una lleva la cabecera **COMPRENSIÓN**, un título que dice qué representa y cuatro bloques: **QUÉ** se hace,
**CÓMO** se hace, **POR QUÉ** se hace así y **QUÉ BENEFICIO** aporta. No son decorativas: cada una explica una pieza
real del sistema con sus cifras.

> **Continuidad con el estilo del equipo.** El Sprint 16 ya tenía un documento con cabecera «COMPRENSIÓN» y los
> bloques QUÉ / CÓMO / POR QUÉ (`docs/Asistente_FP_S16_comprension.pdf`). Estas diez ilustraciones **mantienen ese
> sistema** —misma cabecera, mismos tres bloques— y le **añaden el cuarto, BENEFICIO**, para que cada lámina responda
> también a «¿y esto para qué me sirve?».

| Ilustración | Qué explica | Se proyecta al responder |
|---|---|---|
| `C01` Arquitectura | La cadena de funcionamiento —**cinco pasos**, dibujados en seis cajas porque el buscador se desdobla en recuperador léxico y clasificador de alcance— y la salida por abstención | «¿Cómo funciona por dentro?» |
| `C02` Flujo de una consulta | Dónde se van los 29,8 ms y qué sale en cada caso | «¿Por qué es tan rápido?» |
| `C03` Recuperación del conocimiento | Tres fuentes → base verificada → índice; y dónde **no** está el fallo | «¿De dónde saca los datos?» |
| `C04` Evaluación de la calidad | La partición 24/16, la métrica congelada y el techo del instrumento | «¿Cómo sabéis que funciona?» |
| `C05` Evolución del acierto | 4 → 7 → 10 de 16, con la advertencia metodológica | «¿Cuánto habéis mejorado?» |
| `C06` Dónde acierta y dónde falla | El rendimiento por tipo de pregunta, antes y después | «¿En qué falla?» |
| `C07` Abstención responsable | Las cuatro guardas y por qué «No consta» es una respuesta | «¿Y si no lo sabe?» |
| `C08` Ruta hacia el 80 % | Por qué el 80 % no es un problema de modelo y los **cuatro peldaños** que faltan | «¿Cómo llegaríais al 80 %?» |
| `C09` Comparativa S16 → S17 | Qué midió un sprint y qué cuenta el otro, con las mismas cifras | Apertura del ensayo |
| `C10` Riesgos abiertos | Los tres riesgos abiertos y sus medidas, frente a los trece cerrados | «¿De qué no debemos fiarnos?» |

---

## 6 · Estado real: lo que está hecho y lo que no

**Hecho y comprobado (06/12/2026, verificado y corregido el 07/12/2026):**

- **Los dos PDF definitivos, abiertos y verificados página a página** el 07/12/2026: defensa de **12** y reserva de
  **11** páginas (portada + R-02 … R-11), ambos con todas las páginas en 960 × 540 pt.
- **El vídeo del plan B, narrado, verificado con `ffprobe` y `ffmpeg` y decodificado entero sin errores:** H.264,
  **1920 × 1080**, **30 fps**, **143,13 s (2 min 23 s)**, **14 998 336 B** y **audio AAC-LC estéreo a 48 kHz**
  (media −21,0 dB, pico −4,3 dB). Está en `plan-B/` y **no se sube**.
- Las **10 ilustraciones didácticas** generadas a 2 666 × 1 500 px, válidas y todas distintas entre sí.
- Todo `sprint-17/`: plantilla, guion y las dos hojas individuales, presentes y con la estructura completa.
- Las **29 cifras** de la defensa trazadas a su fichero y sección; ninguna es nueva.
- `python -m pytest -q` sobre el demostrador del Sprint 16 · **29 pruebas en verde** (repetido el 07/12/2026 sobre una
  copia, para no escribir nada dentro del paquete original).
- Las **cinco escenas de la demo** ejecutadas contra `logica.py`: «2 000 horas», «12242303», «No consta» en centros,
  negativa a inventar y aviso de entrada vacía.
- Las dos hojas de autoevaluación, con la coevaluación preparada y en blanco a propósito.

**Pendiente (marcado con ⏳ en todos los documentos):**

| # | Pendiente | Cuándo / quién |
|---|---|---|
| 1 | Probar la demo, el sonido y el proyector en el equipo real | 11/12 · EQUIPO AZUL |
| 2 | Cronometrar el pitch (3 min) y el ensayo (9:30) en voz alta | 11/12 · EQUIPO AZUL |
| 3 | Test del ascensor con una persona ajena al equipo | 11/12 · otro equipo |
| 4 | Revisión con la rúbrica por quien **no** escribió cada parte | Después de defender · docente u otro equipo |
| 5 | Rellenar la coevaluación de las dos hojas | 14/12 · cada integrante |
| 6 | Confirmar turno y orden de intervención | Docente |
| 7 | Subir los ficheros a `sprint-17/` del repositorio **antes de las 8:30 del 14/12** | EQUIPO AZUL |

**Ninguno de estos siete pendientes se puede cerrar desde un documento: son presenciales o dependen de terceros.** No
se presentan como hechos.

**Los originales del Sprint 14, 15 y 16 no se han tocado**, y la carpeta anterior del Sprint 17
(`..\Sprint-17_06-12-2026\`) se conserva **íntegra como respaldo**, incluido el PDF de 22 páginas del Sprint 16 y el
vídeo mudo de 83,2 s.

---

## 7 · Créditos

**EQUIPO AZUL · Nauzet y Juanjo** · IFCD107 · Brief 3 · Asistente de FP · Sprint 17 · 2026.
Los entregables están firmados como equipo: **el trabajo es conjunto** y los roles del Sprint 16 (Nauzet, IA
responsable; Juanjo, Scrum Master y responsable del demostrador) describen responsabilidades, no autoría individual.

**Uso de IA declarado:** se pidió a un asistente de IA (DeepSeek Harness) ordenar el relato con la pirámide de la
comunicación, proponer títulos-conclusión, redactar borradores y generar los diagramas a partir de los documentos del
Sprint 16, y **corregir y verificar la coherencia de la entrega el 07/12/2026** (cotejo de los PDF, del vídeo y de las
referencias cruzadas entre documentos). Lo revisado a mano —las 29 cifras, la advertencia del 62,5 %, el reparto de
voces y que no se añadiera ningún resultado nuevo— está declarado en `sprint-17/plantilla_storytelling.md` §10 y
`sprint-17/guion_defensa.md` anexo B. **Ningún dato del proyecto procede de la IA.**
