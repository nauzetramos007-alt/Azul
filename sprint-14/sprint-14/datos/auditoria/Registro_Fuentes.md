# Registro de fuentes consultadas

**Proyecto:** asistente de orientación sobre Formación Profesional · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo · **Fecha de consulta:** 26/11/2026

> Este registro existe para que cualquiera pueda repetir la comprobación: cada dato del catálogo auditado apunta a una de estas fuentes, y cada fuente se puede volver a abrir. La URL de cada documento consultado queda registrada en `datos/procesados/verificacion_boe.json` y, título a título, en el campo `URL_normativa` del catálogo auditado.

## 1 · Fuentes por tipo

| Tipo | Fuente | Qué se usó | Cómo se accedió | Estado |
|---|---|---|---|---|
| Inventario oficial (grado D) | Catálogo de ofertas formativas de grado D del MEFPD, edición 2025 (NIPO 164-25-063-3) | códigos y denominaciones de los 185 títulos de grado D | PDF descargado (2.587.419 bytes, 77 páginas), texto extraído con pypdf | ✔ consultado |
| Inventario oficial (grado E) | Catálogo de ofertas formativas de grado E del MEFPD, edición 2025 (NIPO 164-25-064-9) | códigos y denominaciones de los 29 cursos de especialización | PDF descargado (2.851.455 bytes, 20 páginas) | ✔ consultado |
| Portal del Ministerio | **TodoFP** · Ciclos Formativos y Cursos de Especialización por Familias Profesionales | familia, grado, horas, plan de formación, enlaces al BOE, niveles MECU y CINE | 27 páginas de familia + 232 fichas descargadas (260 documentos en caché) | ✔ consultado |
| Normativa | **BOE** · reales decretos de establecimiento | denominación, nivel, duración, familia, competencia general, módulos, formación en centros de trabajo | 230 documentos descargados (118.721.882 bytes) a través del enlace publicado por TodoFP | ✔ consultado |
| Currículos autonómicos | TodoFP › «Currículos CCAA» de cada título | distribución horaria y currículo por comunidad | enlaces localizados en cada ficha | ◐ **localizado, no descargado** |
| **Normativa de ordenación general** | **BOE**: Ley Orgánica 3/2022, de 31 de marzo, y Real Decreto 659/2023, de 18 de julio (textos consolidados) | **denominación de la titulación de los cursos de especialización** (grado E) | descargados el 26/11/2026 (346.968 y 741.310 bytes) y leídos | ✔ consultado |
| Fichero de partida | `Datos_FP.zip` (material del reto) | 214 registros y 19 campos de punto de partida | ZIP abierto y auditado | ✔ consultado |

## 2 · Documentos oficiales leídos para las licencias

| Documento | URL | Qué se leyó | Resultado |
|---|---|---|---|
| Aviso legal de TodoFP | https://www.todofp.es/comunes/aviso-legal.html | apartado «Derechos de propiedad intelectual y de propiedad industrial» | se autoriza la reproducción de los **textos** citando al Ministerio y manteniéndolos íntegros; el resto de contenidos, solo uso privado |
| Condiciones de reutilización del BOE | https://www.boe.es/informacion/aviso_legal/index.php | apartado «Condiciones de reutilización» | licencia tipo aprobada por Resolución de 27/06/2024 (**CC BY-NC-ND 4.0**); las disposiciones legales no son objeto de propiedad intelectual |
| `robots.txt` de TodoFP | https://www.todofp.es/robots.txt | reglas de rastreo | solo prohíbe `/*docroot/`; publica *sitemap* |
| `robots.txt` del BOE | https://www.boe.es/robots.txt | reglas de rastreo | solo excluye documentos antiguos concretos; ninguno de los reales decretos consultados |

## 3 · Resumen del acceso a los datos

| Métrica | Valor |
|---|---|
| Páginas de familia de TodoFP recorridas | 27 |
| Ofertas publicadas encontradas en TodoFP | 232 |
| Fichas individuales descargadas | 232 |
| Descargas del BOE | 230 (199 documentos distintos, 118,7 MB) |
| Documentos del BOE con el título localizado dentro del texto | 211 de 214 registros del catálogo |
| Documentos del BOE con incidencia (enlace roto, enlace no oficial o título no aislable) | 4 |
| Reintentos automáticos por enlace tipo índice (sin texto) | los necesarios hasta encontrar el texto completo: el script detecta la página índice y sigue la referencia `BOE-A-…` que contiene |

## 4 · Incidencias de acceso y cómo se resolvieron

| Incidencia | Qué pasó | Qué se hizo |
|---|---|---|
| El PDF del catálogo ministerial es casi todo imagen | El texto extraído de las 77 páginas era escaso (24.947 caracteres) | Se usó **solo para el inventario** (código + denominación, que sí están en texto) y se buscó TodoFP para el resto de campos |
| TodoFP publica enlaces que a veces no son del BOE | Un caso concreto (Servicios funerarios) apunta a un PDF del gestor de contenidos del Ministerio | Se registra la incidencia y el campo queda pendiente; **no se descarga de un sitio no oficial** |
| Un enlace de TodoFP al BOE devuelve 404 | Carpintería y Mueble (básico) | Se anota como incidencia; la competencia general queda pendiente |
| Una página del BOE es un índice sin el texto | El enlace `eli/…/con` de algunos reales decretos no trae el cuerpo del documento | El script detecta que no hay fichas de título y sigue la referencia `BOE-A-…` de la propia página para descargar el texto completo |
| Varios títulos en un mismo real decreto | El RD 127/2014 aprueba **catorce** títulos profesionales básicos | El script localiza la **ficha del título concreto** dentro del documento; **no coge el primero** (ver `Informe_Auditoria_FP.md`, §9 y §5) |

## 5 · Fuentes descartadas a propósito

| Fuente | Por qué no se usa |
|---|---|
| Academias, blogs y portales de empleo | No son fuente oficial; sus datos no son verificables ni citables |
| Wikipedia y agregadores | Pueden estar desactualizados y no permiten trazar el dato |
| El cubo «Predicción de turistas» del ISTAC | Pertenece a otro brief, no a este proyecto |
| Los resúmenes de IA | Ninguna cifra de este proyecto procede de una respuesta de IA: todas salen de las fuentes de esta tabla |
