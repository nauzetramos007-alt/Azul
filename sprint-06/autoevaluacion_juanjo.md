# Autoevaluación y coevaluación · «Datos sucios, cliente impaciente»

**Equipo:** AZUL · **Sprint:** S06 · **Persona:** Juanjo
**Rol en este sprint:** Responsable técnico (corrección y que se pueda repetir) · **Nivel del equipo:** 🔴 extras

> **Cómo usar esta hoja:** las respuestas del «Repaso rápido» ya están puestas porque son
> **hechos comprobables** del entregable (se ejecutó el cuaderno y se contaron los ficheros).
> Lo que está como **`……`** son **tus valoraciones personales**: eso solo lo puedes escribir tú.
> No lo copies de otro: se valora que sea tuyo y que sea honesto.

---

## 1. Autoevaluación

**Nombre:** Juanjo

### Repaso rápido (Sí / No / A medias)

| Pregunta | Mi respuesta | Prueba |
|---|---|---|
| ¿El informe recoge todos los defectos con causa probable y tratamiento? | **Sí** | 10 defectos con las 8 columnas de la plantilla; los 3 más graves destacados |
| ¿El cuaderno se ejecuta de principio a fin sin errores? | **Sí** | *Reiniciar y ejecutar todo*: 34 celdas, 25 de código, 0 errores |
| ¿Imputación, escalado y codificación se ajustan **solo con train**? | **Sí** | Van dentro del `Pipeline`; `cross_val_score` solo recibe `X_train` |
| ¿Hay un baseline (`DummyClassifier`) y un modelo comparados con validación cruzada? | **Sí** | 0,500 ± 0,000 frente a 0,758 ± 0,025 de AUC (5 *folds*) |
| ¿El README tiene instrucciones y versiones de librerías? | **Sí** | Python 3.12.4 · pandas 2.2.2 · scikit-learn 1.9.1, y el orden de ejecución |
| ¿Hemos respondido a la pregunta de IA responsable (país de origen, discriminación)? | **Sí** | IT 0,60 / NL 0,37; 112 sin país (7,5 %); modelo sin `pais_origen` 0,759 ± 0,026 |
| ¿Está subido a Git, con autoevaluación y coevaluación? | **A medias** | Pendiente del *commit* en `sprint-06/` y de subir esta hoja |

### Puntúate de 1 a 4 en cada criterio de la rúbrica

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | `……` | `……` | `……` |
| Reproducibilidad | `……` | `……` | `……` |
| Análisis y comunicación al cliente | `……` | `……` | `……` |
| IA responsable | `……` | `……` | `……` |

> **Pista para puntuarte (no la copies tal cual, decide tú):** mira la columna que se cumpla
> **entera** en `entrega_y_rubrica.md`. La reproducibilidad, por ejemplo, tiene nivel 4 si el
> README indica Python, librerías, ficheros necesarios y de dónde sale el CSV, **y** se ha
> probado en un cuaderno nuevo de Colab.

- **Lo que más me costó fue ……, porque ……**
- **He usado IA para ……, y lo que he comprobado a mano es ……**

---

## 2. Coevaluación (durante la review)

**Trabajo revisado de (persona o equipo):** `……`  **Revisado por (yo):** Juanjo

**¿Está lo que pide el reto?** Marca ✔ (sí), ✘ (no) o — (no procede).

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
|---|---|---|
| `……` | `……` | `……` |
| `……` | `……` | `……` |
| `……` | `……` | `……` |

**Puntuación (1–4) de quien revisa:**

| Criterio | Puntuación | Comentario breve |
|---|---|---|
| Corrección técnica | `……` | `……` |
| Reproducibilidad | `……` | `……` |
| Análisis y comunicación al cliente | `……` | `……` |
| IA responsable | `……` | `……` |

- **Lo que está muy bien:** `……`
- **Lo que yo cambiaría, y por qué:** `……`

> Se valora el **trabajo**, no a la persona. Frases que ayudan: «Me ha ayudado que …», «Yo
> cambiaría … porque …».
