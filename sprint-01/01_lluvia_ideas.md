# Trabajo 1 · Lluvia de ideas y selección de casos

**Cliente:** TurisData Canarias (empresa ficticia del curso) · **Sprint 1 · Auditoría de oportunidades de IA**

> **Cómo leer este documento.** Se distingue entre **hecho** (lo que dice el enunciado del reto), **hipótesis** (lo que suponemos y hay que confirmar) y **recomendación** (lo que proponemos). Los códigos `C01…C22` son las tarjetas del banco de la dinámica A. Las ideas marcadas **ORIGINAL** no están en las tarjetas.
>
> **Hechos de partida (enunciado):** el cliente dispone de datos de **reservas, ocupación y reseñas**; quiere evitar «líos con los datos de sus clientes» y que «una máquina decida sin que yo lo sepa»; el presupuesto orientativo del piloto es de **hasta 15.000 €**. **No hay todavía datos reales para analizar.**
>
> ⚠️ **[PENDIENTE S0 · NOTAS DE LA ENTREVISTA]** No disponemos de las notas de la entrevista ni del mapa de empatía del Sprint 0. Donde abajo aparece «dolor del cliente», es una **hipótesis** basada en el enunciado y en el material de ejemplo del curso. Sustituidla por citas reales de vuestras notas.

---

## 1. Las 8 ideas iniciales

| # | Idea | Origen | Modalidad | Problema que resuelve | Beneficio para el negocio | Posible tecnología |
|---|---|---|---|---|---|---|
| 1 | **Aviso de riesgo de cancelación** | Tarjeta C01 (adaptada) | Datos tabulares | Las cancelaciones de última hora dejan noches vacías difíciles de revender | Recepción actúa antes (contactar, ofrecer cambio de fechas) y recupera noches | Clasificación supervisada (regresión logística, árboles) |
| 2 | **Resumen semanal de reseñas y alertas de quejas repetidas** | **ORIGINAL** (relacionada con C04/C05, pero con salida distinta: un resumen por alojamiento y alertas) | Texto (lenguaje) | Las reseñas son muchas y nadie las lee entera; las quejas repetidas pasan desapercibidas | La dirección detecta problemas recurrentes (p. ej. ruido en un alojamiento) sin leer cientos de textos | Modelo de lenguaje preentrenado + agrupación de temas |
| 3 | **Control de calidad automático de los datos de reservas** | **ORIGINAL** (relacionada con C13, pero busca *errores de datos*, no fraude) | Datos tabulares | Si los datos tienen duplicados, fechas imposibles o importes raros, cualquier modelo posterior falla | Datos fiables para todas las demás ideas; menos trabajo manual de revisión | Reglas de validación + detección de anomalías (no supervisado) |
| 4 | **Clasificar las fotos del catálogo** | Tarjeta C07 | Imágenes (visión) | Etiquetar a mano cientos de fotos (dormitorio, baño, piscina…) | Catálogo ordenado, búsquedas y fichas más rápidas | Modelo de visión preentrenado + ajuste con pocas fotos etiquetadas |
| 5 | **Recordatorio automático 48 h antes de la llegada** | Tarjeta C16 | Datos tabulares (fecha de llegada) | Huéspedes que no saben cómo entrar; llamadas a recepción | Menos consultas y menos incidencias de llegada | **Reglas simples (no requiere IA)** |
| 6 | **Previsión de ocupación a 30 días** | Tarjeta C09 | Datos tabulares / series temporales | No saber con antelación qué noches quedarán vacías | Planificar personal, ofertas y compras | Regresión sobre series temporales |
| 7 | **Check-in con reconocimiento facial** | Tarjeta C18 | Imágenes (biometría) | Esperas en recepción | Entrada sin pasar por recepción | Visión artificial (reconocimiento facial) |
| 8 | **Puntuación de riesgo del cliente para pedir depósito** | Tarjeta C19 | Datos tabulares | Impagos o cancelaciones de ciertos clientes | Pedir depósitos mayores solo a quien «más riesgo tiene» | Clasificación supervisada |

**Cobertura de las 8 ideas:** 2 ideas **originales** del equipo (nº 2 y nº 3) y 6 procedentes de las tarjetas (la nº 1 está adaptada al contexto de TurisData). Modalidades: datos tabulares, texto e imágenes.

---

## 2. Selección: los 5 casos definitivos

| Orden de ficha | Caso elegido | Por qué se ha elegido |
|---|---|---|
| **Caso 1** | Aviso de riesgo de cancelación | Ataca el problema probablemente más caro (noches vacías de última hora). Los datos de reservas **existen** (calidad por comprobar). Es explicable y supervisable por una persona. *Hipótesis a confirmar con las notas del S0.* |
| **Caso 2** | Resumen de reseñas y alertas de quejas repetidas (**ORIGINAL**) | Cubre la modalidad **texto**. Los datos (reseñas) existen y no hacen falta etiquetas porque se parte de un modelo preentrenado. Riesgo ético medio y controlable. |
| **Caso 3** | Control de calidad de los datos de reservas (**ORIGINAL**) | Es la base de los demás casos: sin datos limpios, el caso 1 falla. Es barato y de bajo riesgo. Muestra criterio: **empieza con reglas y solo usa IA para lo que las reglas no cubren**. |
| **Caso 4** | Clasificar las fotos del catálogo | Cubre la modalidad **imágenes**. Se incluye para completar las 3 modalidades obligatorias, sabiendo que es de menor prioridad y que **no consta que existan fotos etiquetadas**. |
| **Caso 5** | Recordatorio 48 h antes de la llegada | **Caso que no necesita IA**: una regla fija («enviar el correo 48 h antes de la llegada») es exacta, explicable y barata. Un modelo de IA añadiría riesgo sin aportar valor. |

**Comprobación de requisitos:** 5 casos ✔ · 2 originales (casos 2 y 3) ✔ · 3 modalidades (tabular, texto, imágenes) ✔ · 1 caso sin IA (caso 5) ✔.

---

## 3. Los 3 casos descartados y por qué

| Caso descartado | Motivo principal | Tipo de motivo |
|---|---|---|
| **Previsión de ocupación a 30 días (C09)** | Es **valiosa**, pero comparte datos y problemas de calidad con el caso 1 y la ocupación depende de muchos factores externos (temporada, eventos). Conviene **esperar** a tener datos limpios (caso 3) y a ver el resultado del piloto. Queda como **fase 2**. | Datos / orden de prioridades |
| **Check-in con reconocimiento facial (C18)** | Usa **datos biométricos** (categoría especial de datos personales en el RGPD), el beneficio es pequeño frente al riesgo y existen alternativas simples (código de acceso, check-in online). Semáforo **rojo** de partida. | Riesgo ético y legal |
| **Puntuación de riesgo del cliente (C19)** | Decidir depósitos según un «perfil de riesgo» puede **discriminar** (p. ej. por país de origen) y roza una **decisión automatizada con efecto sobre personas**. El caso 1 consigue un objetivo parecido sin puntuar a *clientes*, solo reservas, y con decisión humana. | Riesgo ético y legal |

---

## 4. Notas de consistencia

- La numeración de casos (1 a 5) se mantiene en **todos** los documentos de esta carpeta.
- Ninguna cifra de este documento procede de datos reales de TurisData: **no se han inventado resultados**.
