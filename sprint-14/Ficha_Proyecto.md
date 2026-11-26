# Ficha de proyecto (1 página) · Anexo A

> **Equipo:** Azul · **Fecha:** 26/11/2026 · **Versión:** 1

## 1. Equipo y roles iniciales

| **Persona** | **Rol en el Sprint 14** | **Rotación prevista (S15 / S16)** |
|---|---|---|
| Nauzet | Scrum Master | Juanjo |
| Juanjo | Responsable técnico | Nauzet |
| Nauzet | Responsable de datos | Juanjo |
| Juanjo | Responsable de IA responsable | Nauzet |

## 2. Brief elegido y pregunta de negocio

- **Brief:** 3 · Asistente FP.
- **Pregunta de negocio:** ¿Podemos ayudar al alumnado a encontrar y elegir el ciclo de Formación Profesional que mejor se adapte a sus intereses y necesidades?

## 3. Cliente y decisión que se apoyará

- **Quién usará el resultado:** Personas interesadas en conocer, buscar y comparar ciclos de Formación Profesional.
- **Decisión concreta que mejorará:** Facilitar la búsqueda y elección de ciclos formativos mediante información oficial, organizada y contrastada. Actualmente, la información está dispersa y puede resultar difícil encontrar y comparar las distintas opciones.

## 4. Datos

| **Fuente (enlace)** | **Licencia** | **Tamaño** | **Variables clave** | **Limitaciones previstas** |
|---|---|---|---|---|
| [TodoFP – Ministerio de Educación](https://todofp.es/inicio.html) | CC BY 4.0 (Reutilización abierta sector público)| 214 registros | Familia, grado, denominación, código, duración, modalidad, módulos y titulación | Datos incompletos, cambios normativos y necesidad de verificar las fuentes oficiales |

*Base de datos estructurada con 15 campos relevantes por ciclo formativo. Detalle en `plan_datos_licencias.md`.*

## 5. Métrica de éxito y baseline

- **Métrica de negocio:** Reducir al menos un 30 % el tiempo necesario para localizar información sobre un ciclo formativo.
- **Métrica técnica:** Precision@5 igual o superior al 80 % en un conjunto de 40 consultas de prueba.
- **Umbral de éxito acordado:** 80 % de resultados relevantes entre los cinco primeros resultados.
- **Baseline previsto:** Búsqueda tradicional por palabras clave y filtros.
- **Partición de los datos:** Conjunto de consultas de evaluación separado en desarrollo y prueba (70/30). No se entrenará un modelo predictivo convencional.

## 6. Modelos previstos (≥ 3, incluyendo redes neuronales / LLM según el brief)

- **Enfoque elegido y por qué:** Sistema de búsqueda y recomendación semántica. Permite localizar ciclos por intereses y necesidades, aunque el usuario no conozca su denominación oficial.

1. **Búsqueda por palabras clave:** coincidencia de términos y filtros.
2. **TF-IDF + similitud coseno:** búsqueda por similitud textual.
3. **Embeddings semánticos:** localizar ciclos por significado e intereses.
4. **LLM + RAG:** generar orientaciones basadas exclusivamente en información recuperada de las fichas oficiales.

## 7. Demostrador previsto

- **Tecnología:** Streamlit.
- **Qué hará:** Mostrar un catálogo de FP con buscador, filtros por familia y grado, fichas individuales, comparación de ciclos y orientación mediante IA basada en datos oficiales.
- **Plan B si falla la demo:** vídeo de 90 s.

## 8. Riesgos y mitigación

| **Riesgo** | **Tipo** | **Mitigación** |
|---|---|---|
| Información incompleta o desactualizada | Datos | Contrastar con fuentes oficiales y registrar las fechas de consulta |
| Respuestas incorrectas de la IA | Modelo | Utilizar RAG, limitar las respuestas a fuentes verificadas y mostrar referencias |
| Confusión en las recomendaciones | Uso | Presentar sugerencias orientativas, sin sustituir la decisión del usuario |
| Licencias y reutilización de datos | Legal | Comprobar las condiciones de reutilización de cada fuente |

*Clasificación preliminar AI Act: sistema de orientación informativa, sin decisiones automatizadas de admisión o evaluación; clasificación pendiente de revisión según su funcionamiento definitivo · ¿Datos personales? No.*

## 9. Backlog inicial (10-15 historias) y objetivo de cada sprint

- **Historias principales:**
  1. Consultar el catálogo de FP.
  2. Buscar ciclos por denominación.
  3. Filtrar por familia profesional.
  4. Filtrar por grado.
  5. Consultar fichas individuales.
  6. Consultar duración y módulos.
  7. Comparar ciclos formativos.
  8. Buscar por intereses profesionales.
  9. Recomendar ciclos relacionados.
  10. Incorporar búsqueda semántica.
  11. Integrar un sistema RAG.
  12. Mostrar las fuentes oficiales.
  13. Identificar información no verificada.
  14. Validar resultados mediante consultas de prueba.
  15. Desarrollar y probar la interfaz web.

- **Objetivo S14:** Preparar y validar los datos, definir el proyecto y establecer la arquitectura.
- **Objetivo S15:** Desarrollar el catálogo, buscador, filtros y fichas individuales.
- **Objetivo S16:** Implementar comparación, búsqueda semántica y orientación mediante IA.
- **Objetivo S17:** Validar resultados, corregir errores y preparar la demostración final.

---

**Firmas del equipo (nombres):** Nauzet · Juanjo

**Respuesta del docente:** ☐ GO ☐ GO con cambios ☐ NO-GO

**Comentarios:** ____________________________________
