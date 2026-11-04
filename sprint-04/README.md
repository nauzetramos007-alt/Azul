# Sprint 4 · Entregable

## Reto: Herramientas internas (TurisData)

### 1. Qué se entrega

La entrega del Sprint 4 consiste en una carpeta denominada `ENTREGA FINAL`, que contendrá los siguientes archivos:

| Archivo | Descripción |
|---|---|
| `kpis.py` | Programa Python que calcula los KPI del ejercicio. |
| `test_kpis.py` | Pruebas del ejercicio. No se debe modificar. |
| `README.md` | Explicación del programa, instrucciones de ejecución, pruebas y KPI. |
| `salida.json` | Resultados generados por el programa. |
| `autoevaluacion_Nauzet.md` | Autoevaluación individual de Nauzet. |
| `autoevaluacion_Juanjo.md` | Autoevaluación individual de Juanjo. |
| `data/reservas_turisdata.csv` | Fichero CSV con los datos de las reservas de TurisData. |

### 2. Estructura de carpetas

La entrega debe tener exactamente esta estructura:

```text
ENTREGA_SPRINT_04/
│
├── kpis.py
├── test_kpis.py
├── README.md
├── salida.json
├── autoevaluacion_Nauzet.md
├── autoevaluacion_Juanjo.md
│
└── data/
    └── reservas_turisdata.csv
```

### 3. Reparto del trabajo

| Integrante | Tareas realizadas |
|---|---|
| Nauzet | Tarea conjunta cambiando los roles |
| Juanjo | Tarea conjunta cambiando los roles |

### 4. Cómo reproducir el ejercicio

1. Descargar o copiar la carpeta `ENTREGA FINAL/` en el equipo.
2. Abrir la carpeta del proyecto en Visual Studio Code.
3. Comprobar que Python está instalado.
4. Ejecutar el programa:

   ```bash
   python kpis.py
   ```

5. Ejecutar las pruebas:

   ```bash
   python -m pytest test_kpis.py -v
   ```

6. Comprobar que se genera correctamente el archivo `salida.json`.
7. Revisar los resultados obtenidos y verificar que los KPI calculados son correctos.

### 5. Comprobación final

Antes de entregar, verificar que:

- [x] Están todos los archivos solicitados.
- [x] El fichero CSV está dentro de la carpeta `data/`.
- [x] `test_kpis.py` no ha sido modificado.
- [x] El programa `kpis.py` se ejecuta correctamente.
- [x] Las pruebas se ejecutan sin errores.
- [x] `salida.json` contiene los resultados generados.
- [x] Cada integrante ha completado su autoevaluación.
- [x] El `README.md` explica cómo ejecutar y reproducir el ejercicio.

### Resultado esperado

Una carpeta `ENTREGA_SPRINT_04/` completa, organizada y reproducible, lista para su presentación.
