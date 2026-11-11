# INFORME EJECUTIVO

## Sistema de estimación de precios y anticipación del riesgo de cancelación

**Proyecto:** TurisData Canarias  
**Fecha:** 11 de noviembre de 2026  
**Elaborado por:** Equipo AZUL (Nauzet y Juanjo)

## 1. Resumen ejecutivo

El proyecto desarrolla dos herramientas de apoyo a la gestión de reservas hoteleras:

1. **Tarifa de referencia por noche:** estima un precio orientativo según las características de cada reserva.
2. **Aviso de riesgo de cancelación:** identifica las reservas con mayor probabilidad estimada de cancelar, para facilitar una actuación anticipada.

Ambas herramientas se han desarrollado y evaluado utilizando 6.000 reservas sintéticas, con un precio medio de 102,87 € por noche.

### Principales resultados

| Indicador | Resultado |
|---|---:|
| Error medio de estimación de tarifa | 6,76 € por noche |
| Capacidad explicativa del modelo de tarifa (R²) | 0,928 |
| Capacidad de discriminación del modelo de cancelación (AUC) | 0,746 |
| Cancelaciones detectadas (recall) | 92 % |
| Diferencia económica simulada | 98.153 € |

**Advertencia:** los datos utilizados son sintéticos y la diferencia económica es una simulación basada en hipótesis de costes definidas por el equipo.

## 2. Resultados y valoración económica

### A. Estimación de tarifas

- El modelo con interacciones de grado 2 obtiene un error medio absoluto (MAE) de **6,758 € por noche**, un error cuadrático medio (RMSE) de **8,936 €** y un coeficiente de determinación (R²) de **0,928**.
- Sobre un precio medio de referencia de 102,87 € por noche, el error medio equivale aproximadamente al 7 % del precio.
- El resultado mejora los modelos de referencia evaluados. La herramienta proporciona una **estimación orientativa**, pero no determina automáticamente el precio comercial óptimo, que también depende de las condiciones del mercado y de la estrategia del establecimiento.

### B. Riesgo de cancelación

El modelo de regresión logística, con un umbral de decisión de 0,25, se ha evaluado sobre 1.200 reservas de prueba, de las cuales 551 terminaron en cancelación.

| Indicador | Resultado |
|---|---:|
| AUC | 0,746 |
| Recall (cancelaciones detectadas) | 92 % |
| Precisión de los avisos | 53,3 % |
| Cancelaciones detectadas | 507 de 551 |
| Falsas alarmas | 445 |
| Reservas que reciben aviso | 952 de 1.200 |

El modelo identifica la mayoría de las cancelaciones, aunque genera también avisos sobre reservas que finalmente no se cancelan. De cada 100 avisos, aproximadamente 53 corresponden a cancelaciones reales.

Por tanto, los avisos representan un **riesgo estimado, no una certeza**, y deben servir para orientar la atención del equipo de reservas, no para tomar decisiones automáticas.

### C. Impacto económico simulado

La siguiente comparación utiliza las hipótesis de costes establecidas por el equipo:

| Escenario | Coste simulado | Coste por reserva |
|---|---:|---:|
| Sin modelo | 156.484 € | 130,40 € |
| Aviso, umbral 0,25 | 58.331 € | 48,61 € |
| **Diferencia simulada** | **98.153 € (62,7 %)** | **81,79 €** |

El cálculo considera un coste de 284 € por cancelación no prevista y de 103 € por falsa alarma.

Estos importes son **hipótesis de trabajo pendientes de confirmación por el departamento financiero**. La diferencia de 98.153 € corresponde exclusivamente a una simulación sobre las 1.200 reservas sintéticas de prueba. **No es un ahorro conseguido por el hotel ni puede extrapolarse directamente a su actividad real.**

## 3. Recomendaciones, limitaciones y conclusión

### A. Recomendaciones empresariales

1. Utilizar las alertas para **priorizar llamadas y recordatorios** a los clientes.
2. Revisar primero las reservas con mayor riesgo estimado.
3. Estudiar comercialmente los depósitos y las tarifas no reembolsables, asociados en los datos a un menor riesgo estimado de cancelación.
4. Utilizar la tarifa calculada como referencia orientativa para apoyar la gestión de precios.
5. Mantener la **supervisión humana** en todas las decisiones.

No se recomienda denegar reservas, imponer condiciones económicas diferentes según el riesgo individual ni aplicar políticas de sobreventa automática a partir de estos resultados.

### B. Limitaciones y próximos pasos

Los resultados deben interpretarse teniendo en cuenta las siguientes limitaciones:

- Los datos son sintéticos y corresponden a un único establecimiento hotelero.
- Los costes económicos utilizados son hipótesis pendientes de validación.
- La evaluación se ha realizado mediante una partición aleatoria de los datos; será necesaria una validación temporal con reservas reales.
- No se dispone de información de ocupación y disponibilidad por fecha para establecer una política de sobreventa.
- El comportamiento del modelo deberá revisarse si se implanta y el establecimiento comienza a actuar sobre sus avisos.

**Próximos pasos propuestos:** obtener reservas históricas reales, confirmar los costes con el departamento financiero, realizar una validación temporal, ejecutar una prueba piloto y medir los resultados obtenidos en condiciones reales.

### C. Conclusión

El proyecto demuestra el potencial del aprendizaje automático como herramienta de apoyo para estimar tarifas de referencia y anticipar cancelaciones hoteleras.

Los resultados obtenidos son prometedores en el entorno de prueba, pero todavía no garantizan beneficios reales. Antes de plantear su implantación, será necesario validar las herramientas con datos del establecimiento, confirmar las hipótesis económicas y comprobar su funcionamiento mediante una prueba piloto.

La finalidad del sistema es mejorar la información disponible para la toma de decisiones, sin sustituir el criterio profesional del equipo de gestión.

---

**TurisData Canarias · Equipo AZUL · 11 de noviembre de 2026**