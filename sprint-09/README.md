# Sprint S09 · Reto «Conocer al huésped» · Solución del EQUIPO AZUL

**Equipo AZUL · Nauzet y Juanjo** · IFCD107 · Sprint 9

Solución completa del reto: segmentación de los 1.200 huéspedes de TurisData, mapa 2D con PCA, recomendador de experiencias evaluado y ficha para la directora comercial.

## Contenido de esta carpeta

| Fichero | Qué es | ¿Se sube a `sprint-09/`? |
|---|---|---|
| `reto_S09_conocer_al_huesped.ipynb` | Cuaderno del reto, **ejecutado de principio a fin** (con sus salidas, gráficos y cifras) | Sí |
| `ficha_segmentos.md` | Ficha de segmentos de una página, con la nota de IA responsable y la revisión con la rúbrica | Sí |
| `autoevaluacion_nauzet.md` | Autoevaluación + coevaluación de Nauzet (una hoja **por persona**) | Sí |
| `autoevaluacion_juanjo.md` | Autoevaluación + coevaluación de Juanjo | Sí |
| `mapa_pca.png` | Mapa PCA en 2D que genera el cuaderno y que se muestra en la ficha | Sí |
| `datos/huespedes.csv` | 1.200 huéspedes × 7 variables de comportamiento (datos **sintéticos** del curso) | No: ya están en `datos/` del repositorio del curso |
| `datos/valoraciones_experiencias.csv` | 2.232 valoraciones (1–5★) de 300 usuarios sobre 25 experiencias | No: ya están en el repositorio del curso |
| `datos/experiencias.csv` | Catálogo de las 25 experiencias (nombre, categoría, isla) | No: ya están en el repositorio del curso |

## Origen y trazabilidad de los datos

Los tres CSV se han descargado del repositorio oficial del curso, sin modificarlos:

`https://raw.githubusercontent.com/cCoolBoox/IFCD107-alumnado/main/datos/`

| Fichero | Tamaño (bytes) | SHA-256 (primeros 16 caracteres) |
|---|---|---|
| `huespedes.csv` | 35.835 | `150680e93b2432ab` |
| `valoraciones_experiencias.csv` | 18.498 | `9df7bd9a773fbd4c` |
| `experiencias.csv` | 1.090 | `31b7ac84ca8f425c` |

No se ha inventado, simulado ni sustituido ningún dato: **todas las cifras, gráficos y métricas** de la ficha proceden de ejecutar el cuaderno sobre estos ficheros.

## Cómo reproducirlo

1. Abre `reto_S09_conocer_al_huesped.ipynb` en Google Colab o en Jupyter.
2. **Entorno de ejecución → Reiniciar y ejecutar todo** (*Restart & Run All*).
3. No hay que subir nada: la primera celda busca los datos en `datos/` y, si no están, los descarga sola del repositorio del curso.
4. Al terminar se genera `mapa_pca.png` en la carpeta de trabajo.

Versiones con las que se ha validado: **Python 3.12.4 · numpy 2.0.0 · pandas 2.2.2 · scikit-learn 1.9.1 · matplotlib 3.9.0 · seaborn 0.13.2**. Con otras versiones pueden cambiar milésimas en las siluetas y en las métricas; el `k` elegido, los tamaños de los segmentos y la conclusión no cambian.

## Resultados principales (de la ejecución real)

- **k = 4** elegido con la silueta más alta (**0,431**; k = 3 → 0,415 y k = 5 → 0,414 casi empatan) y criterio de negocio (el grupo más pequeño queda en el **16 %**, 194 huéspedes).
- Segmentos: **Familias de larga estancia** 402 (34 %) · **Mayores de alto gasto** 317 (26 %) · **Jóvenes aventureros** 287 (24 %) · **Escapadas frecuentes** 194 (16 %). Suman **1.200**.
- **PCA**: 43,2 % + 25,5 % = **68,7 %** de la varianza conservada; el **97,7 %** de los huéspedes cae más cerca del centro de su propio segmento.
- **Recomendador** (446 valoraciones escondidas, 115 usuarios evaluables): Popularidad RMSE 1,029 / precision@3 0,125 · Contenido 1,066 / 0,130 · **Item-item 0,895 / 0,171** (el elegido).
- **Sesgo de popularidad medido:** item-item usa 18 de las 25 experiencias; Parque Timanfaya acumula 160 de 900 recomendaciones.
- **Extra:** el clustering jerárquico (Ward) coincide con k-means (**ARI 0,932**); DBSCAN no encuentra los cuatro grupos.

## Limitaciones conocidas

Los datos de huéspedes son **sintéticos**; los 300 usuarios de las valoraciones **no son** los 1.200 huéspedes (la experiencia estrella de cada segmento es un **supuesto razonado**); hay **un solo año** de comportamiento; cada usuario valora solo **4–11** experiencias (matriz llena al 24 %); el mapa 2D conserva el **68,7 %**. Detalle completo en el apartado «Limitaciones» de la ficha y del cuaderno.
