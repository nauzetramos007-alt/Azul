# Sprint 12 · Reto «Escuchar al cliente» · **EQUIPO AZUL · Nauzet y Juanjo**

## Cómo ejecutar todo (cinco líneas)

1. **Datos:** la carpeta `data/` (junto a los cuadernos) trae los **cuatro** archivos que usa este sprint —`resenas.csv`, `ocupacion_diaria.csv`, `politica_alojamiento.md` y `preguntas_referencia.csv`—; los cuadernos los leen de disco y **no descargan nada**, así que funcionan **sin internet** y no hay ninguna clave en el repositorio.
2. **Orden:** abrir y ejecutar con *Reiniciar y ejecutar todo*, uno detrás de otro: `resenas.ipynb` (~11 s) → `ocupacion.ipynb` (~2 min) → `asistente_rag.ipynb` (~11 s); los cuadernos completados de las prácticas están en `practicas/` y se ejecutan igual (los dos que usan TensorFlow tardan 1–2 min más).
3. **Archivos que se generan solos:** `resenas.ipynb` escribe `grafico_resenas.png`; `ocupacion.ipynb`, `prevision_ocupacion.png`; `asistente_rag.ipynb`, `evaluacion_asistente.csv`. El informe y la nota usan esas cifras.
4. **Debe salir exactamente esto** (`SEMILLA = 42`): exactitud de prueba del sentimiento **0,992** (rival tonto 0,469) · MAE a 7 días **3,18** (SARIMAX) frente a **4,45** (mejor *baseline*) y **3,41** (GRU) · asistente **24 aciertos de 25**, **0** alucinaciones y **1** fallo de recuperación · umbral elegido **0,175** · **3 de 3** ataques frenados y **0** falsos positivos del filtro.
5. **Versiones con las que se ha ejecutado:** Python 3.12.4 · numpy 2.0.0 · pandas 2.2.2 · matplotlib 3.9.0 · scikit-learn 1.9.1 · statsmodels 0.15.0 · seaborn 0.13.2 · tensorflow 2.21.0. La GRU usa las semillas 42, 43 y 44 (su horquilla es de 0,13 puntos: en otra máquina puede cambiar el último decimal).

## Qué se entrega

Los **8 ficheros del equipo** + **1 hoja por persona** (equipo de 2 → 10 ficheros):

| Fichero | Qué es |
|---|---|
| `informe_resenas.md` | El informe para dirección (máximo 2 páginas): sentimiento, temas, 3 recomendaciones y límites |
| `grafico_resenas.png` | El gráfico del informe, generado por `resenas.ipynb` |
| `resenas.ipynb` | Reto parte A: sentimiento evaluado en prueba, temas, citas y datos personales |
| `ocupacion.ipynb` | Reto parte B: partición por fecha, baselines, SARIMAX, GRU y previsión a 7 días |
| `asistente_rag.ipynb` | Reto parte C y G: RAG con umbral, 25 preguntas evaluadas y 3 ataques de *prompt injection* |
| `evaluacion_asistente.csv` | Las 25 preguntas evaluadas (acierto, sin fuente, alucinación) |
| `nota_ia_responsable.md` | Una página: riesgos concretos con su medida y su cifra, y lo que las medidas **no** cubren |
| `README.md` | Este fichero |
| `autoevaluacion_nauzet.md` · `autoevaluacion_juanjo.md` | Una hoja por persona, con la coevaluación dentro |
| `data/` | Los cuatro datos del curso, sin modificar |
| `practicas/` (extra) | Los 7 cuadernos oficiales `S12_01`–`S12_07` **con los ejercicios resueltos y ejecutados**. La rúbrica dice que los cuadernos de práctica no se suben: están como material de estudio |

## Reparto del trabajo y revisión

**Pendiente de completar por el equipo.** Este material se ha elaborado **con asistencia de IA** a partir del material oficial del sprint, así que **no se atribuye a ninguna persona** un reparto de tareas ni una revisión que no se hayan hecho de verdad. Antes de entregar, Nauzet y Juanjo deben:

1. **Leer y entender** los cuadernos y los documentos (si el docente pregunta por una cifra o una línea, hay que saber explicarla).
2. **Repartir** las cuatro piezas del reto entre los dos y anotarlo aquí.
3. Hacer la **revisión con la rúbrica** del apartado siguiente: la hace una persona que **no** haya elaborado esa parte.
4. Rellenar sus **hojas de autoevaluación y coevaluación**.

## Uso de la IA

- **Cómo se ha usado:** el material se ha elaborado con asistencia de IA a partir de los cuadernos, el solucionario y la rúbrica oficiales del sprint.
- **Qué está comprobado:** que los 12 cuadernos se ejecutan de arriba abajo sin errores y **sin internet**; que todas las cifras de los documentos salen de la salida de los cuadernos (comprobación automática, cifra a cifra); que no hay claves ni llamadas de red; y que los datos son sintéticos y sin datos personales.
- **Qué queda por hacer:** la lectura crítica, la verificación manual y la revisión con la rúbrica son tarea del equipo, no de la IA, y **están pendientes**.

## Revisión con la rúbrica

**Pendiente.** La debe realizar una persona que **no haya elaborado** la parte revisada, y anotar el nivel y la prueba de cada criterio. Se deja la tabla vacía a propósito: rellenarla ahora sería afirmar una revisión que no se ha hecho.

**Revisado por:** *pendiente* · **Fecha:** *pendiente*

| Criterio | Nivel (1–4) | Prueba: una frase de lo que se ha comprobado |
|---|---|---|
| Corrección técnica | *pendiente* | *pendiente* |
| Reproducibilidad | *pendiente* | *pendiente* |
| Análisis y comunicación al cliente | *pendiente* | *pendiente* |
| IA responsable | *pendiente* | *pendiente* |

**Mejoras técnicas ya identificadas** (no sustituyen a la revisión con la rúbrica): escribir las preguntas de evaluación del asistente **antes** de ajustarlo (ahora las 25 se usaron también para ajustar sinónimos y umbral, así que comparan versiones pero no prueban preguntas nuevas) y repetir los 3 ataques contra un modelo de lenguaje real.
