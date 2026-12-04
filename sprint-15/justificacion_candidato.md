# Justificación del candidato · Asistente de FP · Sprint 15

**EQUIPO AZUL (Nauzet y Juanjo)** · **Fecha:** [fecha real] · **Partición:** 24 desarrollo / 16 test, semilla 42 · **Métrica:** acierto (regla S14) · **Huella:** `99e8b7c6`

## 1 · Comparativa (validación cruzada 5×3, 24 preguntas; las 25 pruebas están en `registro.csv`)

| Modelo | Acierto (media ± desv.) | Tiempo | Comentario |
|---|---|---|---|
| Baseline S14 (cobertura léxica) | 0,373 ± 0,207 | 0,3 s | Referencia |
| TF-IDF, BM25, LSA, reordenadores (variantes) | 0,297–0,463 | 0,4–48,6 s | Recuperan bien, **no saben abstenerse** |
| **TF-IDF 1-1 + clasificador de alcance (LogReg, C = 1)** | **0,667 ± 0,177** | 1,2 s | **CANDIDATO** (12 coeficientes legibles) |
| Igual, con red neuronal MLP | 0,680 ± 0,179 | 8,1 s | Mejor media, pero **dentro del ruido** |
| LLM/RAG local (llama3.2), una sola partición | 0,583 | 8,3 s/consulta | 2 alucinaciones; no reproducible bit a bit |

## 2 · Por qué este y coste/beneficio

- **¿Puede ser ruido?** Sí: la MLP supera al candidato en solo +0,013, mucho menos que la desviación (~0,18). Con el mejor hay **6 configuraciones empatadas**; se elige la más simple, rápida y explicable.
- **Beneficio:** de 0,373 a 0,667 por 1 s más de cómputo; la MLP cuesta 7× más tiempo y es opaca. El LLM/RAG no compensa hoy, aunque se abstiene bien (línea para S16).
- **Por qué gana (hipótesis contrastada):** por la **abstención**, no por el recuperador. Sin el vocabulario de alcance baja 0,18 (0,487) y la permutación da más peso a `tiene_cues_fuera` y `cobertura_denominacion` (0,040 de AUC cada uno) que a la similitud máxima (0,000). Dice **qué usa** el modelo, no qué provoca el acierto.

## 3 · Test (una sola vez, tras elegir)

| | Aciertos | Alucinaciones |
|---|---|---|
| **Candidato** | **7/16 = 43,8 %** | **0 %** (umbral ≤ 10 %: se cumple) |
| Baseline S14 | 4/16 = 25,0 % | 12,5 % |

**No se llega al 80 % de aciertos: no está listo para producción.** Salió 0,229 por debajo de la validación. De los 9 fallos: 4 son recuentos (el lector no cuenta), 4 piden el código oficial (subtipo ausente en desarrollo) y 1 confunde dos títulos. **No se cambió el candidato tras verlo.**

## 4 · Límites

Solo 24 + 16 preguntas (diferencias pequeñas = ruido, y elegir la mejor de 25 pruebas infla la validación) · vocabulario de alcance escrito a mano · elección comprobada con una sola semilla (42).

## 5 · Uso de la IA

Se pidió apoyo para el código del cuaderno y revisar fugas (marcado en las 25 filas del registro). Todo se ejecutó y leyó. **Cambiamos:** el umbral elegido con el pliegue de validación (era fuga) y los negativos del reordenador (R@1 = 0,000). **Fallo concreto:** la permutación daba 0,000 en los nueve campos por una caché sin invalidar; lo delató que era demasiado limpio. Sin claves ni datos personales.

## Revisión con la rúbrica · [quién NO escribió esta parte] · [fecha]

| Criterio | Nivel | Prueba |
|---|---|---|
| Corrección técnica | 4 | Misma partición, ajustes solo con validación, fugas verificadas, test una vez y análisis de los 9 fallos |
| Reproducibilidad | 2 | Semilla, versiones y huella en las 25 filas; falta publicar 3 *commits* de personas distintas |
| Análisis al cliente | 3 | Candidato nombrado, ruido declarado (+0,013 frente a 0,18), test sin jerga |
| IA responsable | 4 | Qué se pidió, revisó y cambió; fallo concreto y límite de la explicación |

**Primera mejora:** repartir los subtipos de pregunta entre desarrollo y test y añadir un lector que cuente y liste.
