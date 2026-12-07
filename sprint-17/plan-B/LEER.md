# Plan B de la demostración · `demo_reserva.mp4`

**Qué es.** El vídeo de reserva que se abre **en otra pestaña antes de empezar** la defensa del 14/12, para usarlo si
la aplicación no arranca, no carga o el proyector falla. Muestra **la aplicación real** del Sprint 16, grabada en
pantalla y **narrada**: no es una recreación ni una presentación de diapositivas.

**Por qué está en esta carpeta y no en `sprint-17/`.** El enunciado oficial lo dice expresamente: el vídeo del plan B
**no se sube al repositorio**; se lleva en el ordenador o en una memoria USB. Aquí se guarda como copia de trabajo, y
**no forma parte de los ficheros que se entregan**.

## Propiedades (verificadas con `ffprobe` y `ffmpeg` el 07/12/2026)

| Campo | Valor |
|---|---|
| Contenedor / códec de vídeo | MP4 · **H.264 (libx264), perfil High, nivel 4.1**, `yuv420p` |
| Resolución | **1920 × 1080** · 16:9 |
| Fotogramas por segundo | **30 fps** (4 294 fotogramas) |
| Duración | **143,13 s** (2 min 23 s) |
| Códec de audio | **AAC-LC · 48 kHz · estéreo (2 canales)** |
| Sonoridad de la narración | **−21,0 dB de media · −4,3 dB de pico** (hay voz real, no silencio) |
| Tamaño | **14 998 336 bytes ≈ 14,3 MB** |
| `sha256` | `965bf5d8da4fb1972f88c4faa61bd84e2a4625620192f78e56c481fd7a3deff3` |
| Decodificación completa | **0 errores** (comprobada con `ffmpeg -v error -i … -f null -`) |
| Subtítulos incrustados | **Ninguno**: la aplicación se ve despejada |

## Qué se ve y qué se oye (las diez escenas, en orden)

| # | Ventana | Escena | Salida real en pantalla |
|---|---|---|---|
| 1 | 00:00 – 00:15,6 | La aplicación arranca | «Asistente de FP · EQUIPO AZUL» |
| 2 | 00:15,6 – 00:35,2 | La interfaz y el resultado medido | barra lateral: umbral **0,5221** · **10/16 = 62,5 %** |
| 3 | 00:35,2 – 00:50,2 | Duración con el ciclo citado | **2 000 horas** («Estética y belleza»), código 12140501 |
| 4 | 00:50,2 – 01:04,9 | Código oficial | **12242303** («Integración social»), P = 0,965 |
| 5 | 01:04,9 – 01:19,1 | Familia profesional | «Joyería» → **Fabricación Mecánica** |
| 6 | 01:19,1 – 01:33,9 | Recuento fuera de alcance | **«No consta»**, P = 0,121 frente al umbral |
| 7 | 01:33,9 – 01:46,5 | Centros en Gran Canaria | **«No consta»** con el enlace oficial |
| 8 | 01:46,5 – 01:55,7 | Un título que no existe | **«No consta»** |
| 9 | 01:55,7 – 02:06,3 | Petición de inventar una cifra | **«No consta»**: el asistente no estima |
| 10 | 02:06,3 – 02:23,1 | Resultados y cierre | aviso con las cifras reales: 10/16, IC [37,5 %–87,5 %], 0 alucinaciones |

**Comprobaciones durante la producción: 16 de 16** (9 de contenido y 7 de que el recuadro de la respuesta queda a la
vista en cada escena). Están registradas en el informe de producción del vídeo del Sprint 16.

## Cómo se obtuvo

El vídeo es la **versión narrada del vídeo del Sprint 16** (idéntica byte a byte a `video_S16_narrado.mp4` del Sprint
16), montada sobre la **grabación real de la aplicación en marcha** (demostrador del Sprint 16 con el artefacto del
Sprint 15). La narración es sintética (voz **Microsoft Pablo**, es-ES, ritmo −5 %), se sincronizó **congelando el
último fotograma** de cada escena hasta que termina la voz —no acelerando la locución— y el audio se normalizó con
`loudnorm`. El vídeo pasa de 72,9 s a 143,13 s precisamente para dejar leer cada resultado.
**No hay capturas simuladas, ni imágenes retocadas, ni resultados fabricados: no se insertó ni un fotograma que no
existiera en la grabación original.**

**Dos limitaciones honestas:** la voz es **sintética** (clara y pausada, pero sin la expresividad de una locución
humana) y **no se ve el puntero del ratón**, porque la captura se hizo desde el propio navegador. **Sirve
perfectamente como plan B.**

## Cómo se usa el día de la defensa

1. **Antes de empezar:** abrir el vídeo en otra pestaña, pausado en el primer fotograma. Tener también una copia en
   memoria USB. Comprobar que **suena** (el volumen del equipo, no solo el del reproductor).
2. **Si algo falla:** pasar al vídeo **sin pedir perdón y sin arreglarlo en directo**. Se dice: «Mientras lo
   arreglamos, os enseño exactamente lo mismo grabado hace un momento».
3. **Nunca** se abre por primera vez delante del tribunal.

El guion detallado de la demostración y las frases exactas están en `../sprint-17/guion_defensa.md` §6.
