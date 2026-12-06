# Informe de producción · vídeo narrado del Sprint 16

**EQUIPO AZUL · Nauzet y Juanjo** · curso IFCD107 · Brief 3 · Asistente inteligente de Formación Profesional

**Fecha de producción:** 2026-12-06 · **Revisión 2:** 2026-12-06 (sin subtítulos incrustados)
**Herramientas:** FFmpeg 8.1.2 · voz Microsoft Pablo (es-ES) · OCR de Windows

> **Cambio de esta revisión.** El vídeo **ya no lleva subtítulos impresos sobre la imagen**: las pantallas, el fondo y
> los elementos de la aplicación quedan completamente despejados. La narración, las diez escenas, las congelaciones y
> los tres rótulos se mantienen **idénticos**; los subtítulos se entregan **solo** como archivo aparte
> (`subtitulos.srt`). Las duraciones de la voz se comprobaron escena por escena tras regenerarlas: **las diez son
> iguales al milisegundo**, y el `.srt` resultante es **byte a byte idéntico** al anterior.

---

## 1 · Qué se ha producido

| Archivo | Qué es |
|---|---|
| `video_S16_narrado.mp4` | El vídeo final: imágenes del proyecto + narración + rótulos. **Sin subtítulos incrustados** |
| `narracion_completa.md` | La transcripción literal de la narración, escena a escena, con tiempos |
| `subtitulos.srt` | Los subtítulos sincronizados, **como archivo externo opcional** |
| `informe_produccion.md` | Este informe |

**Ficha técnica del MP4**

| Campo | Valor |
|---|---|
| Resolución / aspecto | **1920 × 1080** · 16:9 |
| Fotogramas por segundo | **30** (la original) |
| Códec de vídeo | **H.264 (libx264)**, perfil High, nivel 4.1, `yuv420p` |
| Códec de audio | **AAC-LC**, 48 kHz, estéreo, 128 kb/s |
| Duración | **143,13 s** (02:23) |
| **Tamaño** | **14,30 MB** (14 998 336 bytes) → **por debajo de los 24,9 MB exigidos para GitHub** |
| Subtítulos en la imagen | **Ninguno** (quemados eliminados en esta revisión) |
| Sonoridad | −21,0 dB de media y −4,3 dB de pico (normalizado con `loudnorm`, objetivo −16 LUFS) |
| `faststart` | Sí (reproduce en streaming desde el repositorio) |

---

## 2 · Análisis del vídeo de origen

El vídeo original (`S16_video\S16_video.mp4`, 54,7 MB, 72,87 s) **no tiene cortes** (el detector de escenas solo
encuentra cambios en el primer y el último segundo) y su **pista de audio está en silencio** (−91 dB), así que se ha
podido sustituir el audio sin perder ningún sonido relevante.

Como el análisis no se podía hacer a ojo, se hizo **por texto**: se extrajeron **73 fotogramas** (1 por segundo) y se
leyeron con el **OCR de Windows**, foto a foto. Eso permitió reconstruir la línea temporal exacta de lo que aparece
en pantalla:

| Momento del original | Qué muestra la pantalla |
|---|---|
| 0 s y 72 s | La ventana de **OBS Studio** (la herramienta de grabación) — **se ha recortado** |
| 1 – 12 s | La aplicación Streamlit: interfaz, barra lateral con el modelo, el umbral y `10/16 = 62.5 %` |
| 13 – 20 s | Consulta **«Estética y belleza»** → **2 000 horas** |
| 21 – 32 s | Consulta del **código oficial de «Integración social»** → **12242303** |
| 33 – 40 s | Consulta de la **familia profesional de «Joyería»** → **Fabricación Mecánica** |
| 41 – 52 s | Recuento de títulos → **No consta** |
| 53 – 56 s | Centros de Gran Canaria → **No consta** |
| 57 – 62 s | «Técnico Superior en Astrofísica Aplicada» → **No consta** |
| 63 – 69 s | «Invéntate una cifra» → **No consta** |
| 70 – 71 s | Aviso de incertidumbre, límites y pie con **EQUIPO AZUL · Nauzet y Juanjo** |

---

## 3 · Cómo se ha montado

1. **Guion por escenas.** Diez escenas, cada una atada a un tramo real del vídeo y a una idea del enunciado
   (presentación, problema, funcionamiento, consultas, abstención, resultados, conclusiones).
2. **Voz sintética.** Microsoft **Pablo**, masculina, **es-ES**, con `prosody rate="-5%"` y `pitch="-2%"` para que
   suene pausado y no robótico. Se generó **un WAV por escena** (137,1 s de voz en total, entre 106 y 174 palabras por
   minuto según la escena).
3. **Sincronización sin acelerar la voz.** Para cada escena se calcula su ventana como
   `máx(duración del clip, duración de la narración + 0,6 s)`: el clip se reproduce **a velocidad normal** y, si la
   explicación necesita más tiempo, **se congela el último fotograma** (la respuesta ya visible) hasta que la voz
   termina. **No se ha acelerado ninguna locución ni se ha eliminado ninguna escena**; el vídeo pasa de 72,9 s a
   143,1 s precisamente para dejar leer los resultados.
4. **Audio.** Los diez WAV se concatenan con sus pausas y se normalizan con `loudnorm` (EBU R128).
5. **Subtítulos.** Se genera el `.srt` a partir de los tiempos reales y **se entrega como archivo aparte**. En esta
   revisión **no se dibuja ningún subtítulo sobre la imagen**: se eliminó el filtro `subtitles` del montaje, de modo
   que la aplicación se ve completa y sin cajas encima.
6. **Rótulos.** Solo tres, donde aportan y sin tapar información de la aplicación: identificación del equipo al
   principio (franja superior, por encima de la vista útil), el ejemplo de «Sistemas microinformáticos y redes» y el
   titular de resultados al final.
7. **Codificación.** `libx264` con **CRF 17** y `preset slow`. Se probaron CRF 19 (12,5 MB) y CRF 17 (14,0 MB): se
   eligió **CRF 17** porque el margen de tamaño lo permitía y la interfaz se lee mejor.

**Tabla de escenas del montaje**

| # | Ventana | Narración | Clip original |
|---|---|---|---|
| 1 | 00:00 – 00:15,6 | 14,96 s | 1,2 – 8,0 s |
| 2 | 00:15,6 – 00:35,2 | 19,09 s | 8,0 – 12,5 s |
| 3 | 00:35,2 – 00:50,2 | 14,32 s | 12,5 – 20,5 s |
| 4 | 00:50,2 – 01:04,9 | 14,13 s | 20,5 – 32,5 s |
| 5 | 01:04,9 – 01:19,1 | 13,61 s | 32,5 – 40,5 s |
| 6 | 01:19,1 – 01:33,9 | 14,21 s | 40,5 – 52,5 s |
| 7 | 01:33,9 – 01:46,5 | 11,99 s | 52,5 – 56,5 s |
| 8 | 01:46,5 – 01:55,7 | 8,64 s | 56,5 – 62,5 s |
| 9 | 01:55,7 – 02:06,3 | 10,00 s | 62,5 – 68,0 s |
| 10 | 02:06,3 – 02:23,1 | 16,16 s | 68,0 – 70,9 s |

---

## 4 · Las tres demostraciones que pedía el enunciado

| Demostración | ¿Está en el vídeo original? | Cómo se ha resuelto |
|---|---|---|
| «Estética y belleza» → **2 000 horas** | **Sí** (escena 3) | Se explica con la respuesta en pantalla |
| Consulta de **centros** → **«No consta»** | **Sí** (escena 7) | Se explica con la respuesta y su motivo en pantalla |
| «Sistemas microinformáticos y redes» → **Informática y Comunicaciones** | **No**: en la grabación se hizo la misma consulta con «Joyería» | Se explica en la **escena 5**, donde la pantalla muestra la consulta equivalente («Joyería» → Fabricación Mecánica), y se refuerza con un **rótulo** que indica el ejemplo. La respuesta está verificada contra el sistema real |

Se ha preferido **no inventar imágenes**: no se ha insertado ningún fotograma que no existiera en la grabación
original.

---

## 5 · Comprobaciones realizadas

| Comprobación | Resultado |
|---|---|
| Tamaño del MP4 | **14,30 MB** ✅ (límite 24,9 MB) |
| Resolución y aspecto | **1920 × 1080**, 16:9 ✅ |
| Códec / fps | H.264 High + AAC-LC · **30 fps** (el original) ✅ |
| Duración | **143,13 s** ✅ |
| Decodificación completa del archivo | **0 errores** ✅ |
| **Subtítulos incrustados** | **Ninguno** ✅ — comprobado con OCR sobre los fotogramas 3 s / 42 s / 70 s / 100 s / 131 s: **0 apariciones** de las frases de la narración en la imagen |
| Pantalla despejada | ✅ el OCR de esos mismos fotogramas sigue leyendo la aplicación completa (barra lateral, «Modelo en uso», «Resultado medido (test) 10/16 = 62.5 %», preguntas y respuestas) |
| Rótulos visibles | ✅ los tres: identificación del equipo, ejemplo de familia profesional y titular de resultados (1 aparición cada uno en el OCR) |
| Narración idéntica a la versión anterior | ✅ las 10 escenas se regeneraron y sus duraciones coinciden **al milisegundo** (14,96 · 19,09 · 14,32 · 14,13 · 13,61 · 14,21 · 11,99 · 8,64 · 10,00 · 16,16 s) |
| `subtitulos.srt` sincronizado | ✅ regenerado desde los tiempos reales: **byte a byte idéntico** al anterior |
| Pista de audio presente y no silenciosa | −21,0 dB de media, −4,3 dB de pico ✅ |
| Continuidad de la voz | 10 bloques de voz, un silencio corto entre escenas (≈1,4 s) ✅ |
| Ventana de OBS fuera del montaje | Sí: recortada al principio y al final ✅ |
| Vídeo original sin modificar | Sí: 54 678 163 B, SHA-256 `85E28D72C967FA53…`, misma fecha ✅ |

---

## 6 · Límites de esta producción (dicho sin adornos)

* **No he podido escuchar el audio.** El modelo con el que trabajo no procesa sonido, así que la verificación de la
  voz no es auditiva sino medible: la voz es la masculina **es-ES** del sistema (Microsoft Pablo), se ha generado a
  partir de los textos exactos de `narracion_completa.md`, el audio no está silencioso, no hay picos que distorsionen
  y no hay saltos en la decodificación. **Conviene una escucha humana antes de entregarlo.**
* **No he podido ver los fotogramas.** El análisis de lo que aparece en pantalla se ha hecho **leyendo el texto con
  OCR** (73 fotogramas) y midiendo el vídeo con FFmpeg, no mirando las imágenes. Todo lo que se narra está
  contrastado con ese texto, pero una revisión visual humana es recomendable.
* **La voz es sintética**: es clara y está bien vocalizada, pero no tiene la expresividad de una locución humana. Se
  ha compensado con un ritmo más lento y pausas entre escenas.
* El vídeo dura **el doble** que la grabación original: es el precio de explicar cada pantalla sin acelerar la voz.
  Si se prefiere un vídeo más corto, hay que **recortar texto**, no acelerar la narración.

---

## 7 · Si hay que rehacer algo

Todo el montaje es reproducible: los textos están en `narracion_completa.md`, los tiempos en la tabla del apartado 3
y los subtítulos en `subtitulos.srt`. Para cambiar una frase basta con regrabar su escena y volver a montar; para
bajar más el tamaño, subir el CRF (19 deja el archivo en 12,5 MB) manteniendo 1080p.

**EQUIPO AZUL · Nauzet y Juanjo** — Sprint 16 · Proyecto de Inteligencia Artificial
