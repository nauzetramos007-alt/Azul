# Herramientas internas de generación (no son entregables)

Esta carpeta contiene los **scripts** con los que se han construido los dos cuadernos del sprint, y
el script de verificación final. No forman parte de la entrega: son la herramienta con la que se
generan y se comprueban los entregables.

| Script | Qué hace |
|---|---|
| `construir_cuaderno.py` | Genera y **ejecuta** `../../reto_S06.ipynb` (el cuaderno del reto) |
| `construir_niveles.py` | Genera y **ejecuta** `../cuaderno_3niveles.ipynb` (los nueve temas) |
| `verificacion_final.py` | Comprueba los cuadernos, los entregables, los tres niveles y la coherencia de las cifras |

## Por qué existen

Los cuadernos tienen **212 y 34 celdas**. Escribirlas a mano en el editor de Colab y mantenerlas
coherentes (que una cifra contada en un documento coincida con la que sale del código) es inviable
sin un generador. Con estos scripts:

- El código de cada celda está en **un solo sitio**.
- Se **ejecuta automáticamente** después de generarlo, así que **nunca se entrega un cuaderno sin
  comprobar**.
- Si cambia un dato o una cifra, se **regenera todo** en un comando.

## Cómo se usan

```bash
python construir_cuaderno.py      # regenera y ejecuta reto_S06.ipynb
python construir_niveles.py       # regenera y ejecuta cuaderno_3niveles.ipynb
python verificacion_final.py      # comprueba todo el sprint
```

Los scripts **localizan la carpeta `Solucion`** subiendo por el árbol de directorios, así que
funcionan desde cualquier ubicación. Usan `nbformat` y `nbclient`, que son herramientas de
desarrollo; **el cuaderno entregado no depende de ellas** y solo usa las librerías del curso
(`pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`).

## Qué comprueba `verificacion_final.py`

1. Que los dos cuadernos son válidos, están **ejecutados** y **no tienen errores**.
2. Que están los **cinco entregables** oficiales más el CSV.
3. Que los **nueve temas** tienen los **tres niveles**, sus **6 ejercicios**, sus **6 soluciones** y
   su **resumen de conceptos**.
4. Que las **cifras clave del informe** coinciden (705 filas con defecto, 10 defectos, 7 preguntas,
   AUC 0,758 ± 0,025, revisión con la rúbrica rellena y ningún apartado pendiente).
5. Cuántos campos personales quedan por rellenar en cada autoevaluación (a propósito).

---

*Equipo AZUL · Nauzet y Juanjo · Sprint S06*
