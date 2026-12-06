# Informe comparativo de los tres cuadernos · Sprint 16

**EQUIPO AZUL · Nauzet y Juanjo** · curso IFCD107 · Brief 3

**Criterio de selección (prioritario):** el cuaderno con **mayor cantidad de gráficos reales** y **mejores
explicaciones**. En caso de empate, el de explicaciones más completas y técnicamente correctas.

---

## 1 · Los tres cuadernos analizados

| Etiqueta | Archivo | Ruta |
|---|---|---|
| **A** | `04_evaluacion.ipynb` | `S16_pulido\04_evaluacion.ipynb` |
| **B** | `04_evaluacion_corregido_v4_graficas.ipynb` | `S16_pulido\04_evaluacion_corregido_v4_graficas.ipynb` |
| **C** | `04_evaluacion.ipynb` | `S16_Final\notebooks\04_evaluacion.ipynb` |

**Cómo se contaron los gráficos.** Se cuenta **cada figura de matplotlib** que el cuaderno produce (una entrada
`plt.subplots(...)` = una figura), no cada panel interno. Así, una figura con dos o cuatro paneles cuenta como
**una** figura, y siete figuras creadas en la misma celda cuentan como **siete**. Además de contarlas, se
comprobó que **se visualizan** (salida `image/png` guardada en el cuaderno) y, cuando corresponde, que **se
exportan** a `docs/figuras/`.

---

## 2 · Tabla comparativa

| | **A** `04_evaluacion.ipynb` (S16_pulido) | **B** `..._corregido_v4_graficas.ipynb` | **C** `04_evaluacion.ipynb` (S16_Final) |
|---|---|---|---|
| Celdas (código / markdown) | 41 (21 / 20) | 57 (27 / 30) | 38 (20 / 18) |
| **Gráficos totales** | **4** | **15** | **4** |
| Gráficos exportados a fichero | 4 | 12 (3 solo en pantalla) | 4 |
| **Gráficos correctamente explicados** | **4 de 4** | **4 de 15** | **4 de 4** |
| Calidad de las explicaciones | **Alta**: cada figura vive dentro de una sección (`## 4`, `## 5`, `## 8`, `## 11`) que interpreta los datos y no solo los describe | **Alta en las 4 heredadas**; **insuficiente en las 11 añadidas**: solo llevan un rótulo (`**GRAFICA AÑADIDA**`, `**CELDA PARA LA DEMOSTRACIÓN GRÁFICA DE LOS RESULTADOS**`) o un párrafo genérico, sin interpretar cada figura | **Alta**: idéntica a A |
| Calidad visual | Alta: títulos-conclusión, ejes con nombre, leyendas, anotaciones | **Alta**: títulos, subtítulos, ejes con unidades, leyendas, etiquetas de valor sobre las barras, paleta consistente, figuras exportadas a 160 dpi | Alta: idéntica a A |
| Contenido técnico | 18 comprobaciones internas; secciones 1–14 | **21 comprobaciones internas**; secciones 1–14 + `11 bis`; misma base de cálculo | 18 comprobaciones internas; secciones 1–14 |
| Problemas detectados | Solo 4 figuras | **Huella del banco errónea**: `HUELLA_BANCO = 77be33f2…` no es la del banco de S14 (`76967357…`): el cuaderno **se detenía en la comprobación 1** y no arrancaba. Rutas de la estructura antigua (`demostrador/modelo`, `data/`). 3 figuras sin exportar. 11 figuras sin explicación | Solo 4 figuras |
| Resultado que reproduce | 7/16 → 10/16, 0 alucinaciones | 7/16 → 10/16, 0 alucinaciones (idéntico) | 7/16 → 10/16, 0 alucinaciones |

> **A y C son el mismo cuaderno**: C es la versión entregada en `S16_Final` y A una copia de trabajo con una línea
> de cabecera añadida («Revisado 03/12/2026 a las 11:56») y las salidas de esa ejecución. Su contenido técnico y
> sus 4 figuras son iguales.

---

## 3 · Qué gráficos tiene cada uno

**A y C — las mismas cuatro figuras**, todas dentro de una sección que las interpreta:

| Figura | Contenido | Explicación |
|---|---|---|
| `fig1_matriz_confusion.png` | Qué decide el sistema frente a qué había que hacer, en test | Sección `## 4` |
| `fig2_curva_umbral.png` | Acierto y coste al mover el umbral (desarrollo) | Sección `## 5` |
| `fig3_acierto_por_subgrupo.png` | Acierto por subgrupo, desarrollo y test, con recuentos | Sección `## 8` |
| `fig4_antes_despues_subgrupos.png` | Antes y después de M-4, por subgrupo, en test | Sección `## 11` |

**B — quince figuras**: las cuatro anteriores **más once**:

| # | Figura | Contenido | Explicación en B |
|---|---|---|---|
| 1 | `fig_composicion_banco.png` | Composición del banco: por tipo y por lo que exige la pregunta | ❌ solo rótulo |
| 2 | (esquema, no exportado) | Esquema de bloques del funcionamiento del asistente | ❌ solo rótulo |
| 3 | (barras, no exportado) | Aciertos, fallos y alucinaciones en test | ❌ solo rótulo |
| 4 | (4 paneles, no exportado) | Acierto, IC bootstrap, alucinaciones y comportamiento por conjunto | ❌ solo rótulo |
| 5 | `fig5_distribucion_probabilidades.png` | Distribución de probabilidades con el umbral | ❌ párrafo genérico |
| 6 | `fig6_probabilidad_por_tipo_respuesta.png` | Probabilidad por tipo de exigencia (cajas) | ❌ párrafo genérico |
| 7 | `fig7_acierto_por_espera_antes_despues.png` | Subgrupos y acierto antes/después (test) | ❌ párrafo genérico |
| 8 | `fig8_indicadores_globales_test.png` | Indicadores globales del test antes/después | ❌ párrafo genérico |
| 9 | `fig9_sensibilidad_jaccard.png` | Sensibilidad de M-4 al parámetro (desarrollo) | ❌ párrafo genérico |
| 10 | `fig10_cobertura_vs_probabilidad.png` | Cobertura léxica frente a probabilidad de respuesta | ❌ párrafo genérico |
| 11 | `fig11_causas_fallos.png` | Causas de los 9 fallos del test | ❌ párrafo genérico |
| 12–15 | `fig1`–`fig4` (las heredadas) | Las cuatro de A y C | ✅ secciones `## 4`, `## 5`, `## 8`, `## 11` |

---

## 4 · Decisión

**Cuaderno seleccionado: B** (`S16_pulido\04_evaluacion_corregido_v4_graficas.ipynb`), corregido.

**Por qué:**

1. **Criterio prioritario: cantidad.** B tiene **15 figuras** frente a **4** de A y de C. Casi cuadruplica la
   riqueza gráfica y no hay empate que deshacer.
2. **No sacrifica nada de lo que había.** Contiene las 4 figuras originales con sus explicaciones intactas y
   **amplía** el análisis (composición del banco, esquema del sistema, estadística por conjunto, distribución de
   probabilidades, calibración por tipo, sensibilidad del parámetro, cobertura y diagnóstico de fallos).
3. **Contenido técnico superior y verificado.** Tiene **21 comprobaciones internas** (frente a 18) y, una vez
   corregida la huella, **reproduce exactamente** los resultados validados de S16: 7/16 → 10/16, IC del 95 %
   [0,188; 0,688] → [0,375; 0,875], **0 alucinaciones** antes y después, 6 preguntas contestadas antes y después,
   precisión 2/6 → 5/6 y registro con los mismos `id 26–32`.
4. **Su debilidad era reparable y se ha reparado.** Le fallaban dos cosas que no tocan los cálculos (la huella del
   banco y las rutas) y una que sí afecta a la calidad documental (11 figuras sin explicación). Las tres se han
   corregido; **no se ha eliminado ninguna figura**.

---

## 5 · Mejoras aplicadas al cuaderno ganador

| # | Mejora | Por qué | Efecto en los resultados |
|---|---|---|---|
| 1 | **Huella del banco corregida**: `77be33f2…` → `769673579a5b63ae…4015aab6`, la del banco real de S14 | Con la huella anterior la **comprobación 1 fallaba y el cuaderno no arrancaba**. Se verificó que la única copia del banco en el proyecto tiene SHA-256 `769673579a5b63ae…` (S14, S16 y la entrega final son idénticas byte a byte) | Ninguno: es el mismo banco; ahora la comprobación **pasa** en lugar de detener el cuaderno |
| 2 | **Rutas adaptadas a la estructura final**: artefacto en `modelo/`, banco en `Descargas/banco_preguntas.csv`, salidas de métricas en `modelo/` | El cuaderno buscaba la estructura antigua (`demostrador/modelo`, `data/`) y no encontraba nada al ejecutarlo en la entrega | Ninguno: mismos ficheros, nuevas ubicaciones |
| 3 | **Las 3 figuras que solo se veían en pantalla ahora se exportan** (`esquema_funcionamiento.png`, `evaluacion_base_test.png`, `analisis_estadistico_test.png`) | El enunciado pide que estén **todas** las gráficas en la carpeta | Ninguno: misma figura, además guardada a 160 dpi |
| 4 | **Explicación completa de cada una de las 15 figuras**: qué muestra, qué se lee y qué significa, con las **cifras reales de la ejecución** | Las 11 añadidas solo tenían un rótulo; una figura sin interpretación no comunica nada | Ninguno: solo se documenta lo que ya calcula el cuaderno |
| 5 | **Fuera los marcadores de obra** (`**GRAFICA AÑADIDA**`, `**CELDA PARA LA DEMOSTRACIÓN GRÁFICA DE LOS RESULTADOS**`) y dentro títulos de sección reales | Eran anotaciones de trabajo, no texto de entrega | Ninguno |
| 6 | **Cabecera de versión** con la identificación del equipo y el alcance (15 figuras, mismas cifras que la memoria, la model card y el registro) | Dejar claro qué cuaderno es y qué no cambia | Ninguno |
| 7 | **Tabla de artefactos** actualizada a las 15 figuras y a las nuevas rutas | Coherencia con la estructura final | Ninguno |

**Lo que no se ha tocado:** ni una línea de cálculo. No se ha cambiado ninguna métrica, ningún umbral, ninguna
partición, ningún modelo ni ninguna conclusión. El cuaderno sigue siendo el de S16 con la misma medición.

---

## 6 · Resultado de las comprobaciones

| Comprobación | Resultado |
|---|---|
| El cuaderno abre y es JSON válido | ✅ 61 celdas (27 de código, 34 de markdown) |
| Ejecución completa de principio a fin | ✅ **0 errores** en **71 s** |
| Figuras que aparecen al ejecutar | ✅ **15** |
| Figuras exportadas a `figuras/` | ✅ **15 PNG** a 160 dpi |
| Figura sin explicación | ✅ **ninguna**: 15 de 15 explicadas |
| Comprobaciones internas del cuaderno | ✅ **21 de 21** en verde, 0 fallos |
| Reproduce el test de S15 | ✅ 7/16 y los mismos 9 fallos (P01, P02, P03, P04, P08, P12, P24, P26, P27) |
| Resultado de la mitigación | ✅ 10/16 (62,5 %), IC 95 % [0,375; 0,875], **0 alucinaciones**, 6 → 6 preguntas contestadas |
| Coherencia de las explicaciones con los datos | ✅ cada cifra citada en una explicación se puede leer en la salida del cuaderno |
| Registro de experimentos y métricas del demostrador | ✅ 7 filas × 12 columnas (`id` 26–32) y `metricas_s16.json` regenerados en su sitio |

---

## 7 · Cómo reproducirlo

Desde la raíz del proyecto (la carpeta que contiene `demostrador/`, `docs/`, `modelo/` y `Descargas/`):

```bash
pip install -r demostrador/requirements.txt
jupyter nbconvert --to notebook --execute notebooks/04_evaluacion.ipynb
```

Al terminar, las 15 figuras quedan en `docs/figuras/`, el registro en `experimentos/registro_s16.csv` y las
métricas del demostrador en `modelo/metricas_s16.json`. En esta carpeta `Solucion_cuaderno/` ese resultado se
entrega ya ejecutado: `04_evaluacion.ipynb` (con sus salidas) y `figuras/` con las quince imágenes.

---

## 8 · Contenido de esta carpeta

| Archivo | Qué es |
|---|---|
| `04_evaluacion.ipynb` | El cuaderno ganador, corregido, explicado y **ejecutado** (15 figuras dentro) |
| `figuras/` | Las **15 figuras** en PNG a 160 dpi, con el mismo nombre que usa el cuaderno |
| `informe_comparativo.md` | Este informe |

**EQUIPO AZUL · Nauzet y Juanjo** — Sprint 16 · Proyecto de Inteligencia Artificial
