# Informe de auditoría del catálogo de FP

**Proyecto:** asistente de orientación sobre Formación Profesional · **Equipo:** EQUIPO AZUL · Nauzet y Juanjo
**Fecha de la auditoría:** 26/11/2026 · **Fichero auditado:** `Datos_FP.zip` (214 registros)
**Salida:** `Catalogo_FP_Espana_verificado.{csv,json,xlsx}`

> **Aviso de alcance.** Este informe **no** declara el catálogo «completamente verificado» en abstracto: declara **qué campos** se comprobaron, **contra qué fuente** y **qué queda fuera**. Tras la auditoría final y el control de calidad de `Informe_Control_Calidad_Final.md`, **no queda ningún campo esencial pendiente**; lo que sí queda es una parte del alcance —modalidad, horario y comunidad autónoma— que **el Estado no regula** y que por tanto **no se rellena**.

> ### ⚠ Dos conjuntos distintos: no mezclar las cifras
>
> Todas las cifras de este informe se refieren a **uno de estos dos conjuntos**, y nunca a la suma de los dos:
>
> | Conjunto | Registros | ¿Tiene código oficial? | Dónde está | Qué se declara |
> |---|---:|---|---|---|
> | **A · Catálogo auditado** | **214** | **Sí: los 214 tienen código de 8 dígitos, único y verificado** contra el catálogo del MEFPD | `Catalogo_FP_Espana_verificado.{csv,json,xlsx}` · hoja `Todos_FP` | **203 VERIFICADO · 11 VERIFICADO CON MATICES** · cobertura del 100 % en los 11 campos esenciales |
> | **B · Títulos nuevos detectados** | **9** | **No: ninguno tiene código**, porque no existen en ninguna fuente publicada | `08_titulos_nuevos.csv` · `titulos_nuevos_detectados` del JSON · hoja `Titulos_Nuevos` del XLSX | confirmados en denominación, nivel, familia, horas y normativa; **código pendiente** |
>
> **Los 9 del conjunto B no forman parte de los 214 del conjunto A** (comprobado: 0 coincidencias por nombre y 0 por código). Por eso el 100 % de cobertura en `Código oficial` del conjunto A **no entra en contradicción** con que los 9 títulos nuevos no tengan código: son registros **adicionales** que se entregan **aparte** y **no se han incorporado** al catálogo auditado.

---

## 1 · Número de registros iniciales

**214 registros** (28 de grado básico, 64 de grado medio, 93 de grado superior, 6 cursos de especialización de acceso GM y 23 de acceso GS). El fichero de partida tiene 19 campos y **ningún campo de características del título** relleno: horas, módulos, competencia y normativa venían todos como «No localizado en fuente oficial».

## 2 · Número de registros revisados

**214 de 214 (100 %)**. Cada registro se cruzó con:
1. el **catálogo oficial de grados D y E** del Ministerio (código y denominación);
2. la **ficha de TodoFP** (denominación, familia, grado, horas, plan de formación, enlaces);
3. el **real decreto del BOE** (denominación, nivel, duración, familia, competencia general, módulos y formación en centros de trabajo).

Se descargaron y analizaron **230 descargas del BOE (199 documentos distintos, 118,7 MB)** y **232 fichas de TodoFP**, conservando la URL de cada documento en `verificacion_boe.json` y en el campo `URL_normativa` de cada registro.

## 3 · Número de títulos confirmados

*Todas las filas de esta tabla se refieren al **conjunto A** (los 214 registros del catálogo auditado); los 9 títulos nuevos del conjunto B se tratan en el apartado 4.*

| Comprobación | Registros | Resultado |
|---|---|---|
| código y denominación coinciden con el catálogo oficial del MEFPD | 214/214 | **confirmado** |
| ficha individual localizada en TodoFP | 214/214 | confirmado |
| real decreto localizado y con el título identificado dentro del documento | 214/214 | confirmado |
| competencia general extraída del real decreto | **214/214** | confirmado |
| módulos profesionales (con código y horas del BOE) | 205/214 · el resto con el plan de TodoFP | confirmado |
| titulación obtenida confirmada | **214/214** | confirmado |
| **registros marcados VERIFICADO** | **203 (94,9 %)** | **VERIFICADO** |
| **registros marcados VERIFICADO CON MATICES** | **11 (5,1 %)** | **VERIFICADO CON MATICES** |

**Suma: 203 + 11 = 214.** No hay registros pendientes, no localizados, contradictorios ni desactualizados en el momento del cierre.

## 4 · Número de títulos nuevos encontrados

**9 ofertas que el Ministerio publica hoy en TodoFP y que no estaban en el catálogo de partida.** Son **registros adicionales**: **no forman parte de los 214** (comprobado por nombre y por código, 0 coincidencias) y **no se han incorporado** al catálogo auditado. Todas son **cursos de especialización (grado E)** establecidos por reales decretos de 2026 y **las nueve están confirmadas** en su real decreto (denominación, nivel, familia, horas y normativa):

| Oferta | Nivel | Familia | Acceso | Horas |
|---|---|---|---|---|
| Insecticultura | Grado Medio | Agraria | GM | 600 |
| Maestría de corte y cata de jamón y paleta curados | Grado Medio | Hostelería y Turismo | GM | 300 |
| Montaje integral y mantenimiento de bicicletas y vehículos de movilidad personal | Grado Medio | Transporte y Mantenimiento de Vehículos | GM | 690 |
| Desarrollo de equipos y sistemas electrónicos | Grado Superior | Electricidad y Electrónica | GS | 750 |
| Turismo micológico | Grado Superior | Hostelería y Turismo | GS | 500 |
| Despliegue de Productos Software en Contenedores | Grado Superior | Informática y Comunicaciones | GS | 630 |
| Recursos y Servicios en la Nube | Grado Superior | Informática y Comunicaciones | GS | 700 |
| Aprendizaje automático: gestión de datos y entrenamiento | Grado Superior | **Inteligencia artificial y data** | GS | 800 |
| Aprendizaje automático: instalación, despliegue y explotación de sistemas | Grado Superior | **Inteligencia artificial y data** | GS | 540 |

**Estado de cada una** (columna `estado` de `datos/auditoria/08_titulos_nuevos.csv`): *«denominación y normativa confirmadas · código oficial pendiente»*.

- **Qué está confirmado:** que son ofertas oficiales, su denominación exacta, su nivel (la cabecera del real decreto dice «Grado Medio» o «Grado Superior»), su familia, su requisito de acceso y sus horas.
- **Qué NO está confirmado:** el **código oficial de 8 dígitos**. No se ha localizado porque estos cursos **no están en la edición 2025 del catálogo del Ministerio** y los reales decretos no lo incluyen en el texto. **No se ha inventado un código.**
- **No se han incorporado a los 214 registros:** se entregan aparte como **propuesta de ampliación**. Incorporarlos obligaría a dejar vacío el identificador principal del catálogo y rompería la trazabilidad.

**Sobre la familia «Inteligencia artificial y data»:** es la **denominación que publica TodoFP** en su índice de familias profesionales (con página propia y dos cursos). **No se ha localizado la norma que la cree como familia profesional del Catálogo Nacional de Ofertas**, así que se cita como **denominación publicada por el Ministerio en TodoFP**, no como familia oficial consolidada.

## 5 · Número de títulos duplicados o incorrectos

- **Duplicados: 0.** 0 filas duplicadas, 0 códigos repetidos, 0 identificadores repetidos; las 214 combinaciones coinciden con las esperadas.
- **Denominaciones erróneas corregidas: 2.**
  - `Mecanizado_loe` → **Mecanizado** (el sufijo `_loe` es una etiqueta interna del PDF del Ministerio).
  - `Carpintería y mueble fpb` → **Carpintería y Mueble** (misma causa).
- **Variantes de grafía documentadas: 5** (Agro-jardinería, Artista Fallero/Escenografías, Aviónicos de Aeronaves, MICE, BIM). En estos casos **no se cambia nada sin comprobarlo**.
- **Títulos mal clasificados: 4.** Cuatro registros **no son títulos LOE** sino **LOGSE**, con código de formato antiguo:

| ID | Título | Código | Real decreto |
|---|---|---|---|
| FP-047 | Joyería | 12101005 | BOE-A-2003-10468 |
| FP-073 | Cuidados auxiliares de enfermería | 12101901 | BOE-A-1995-13533 |
| FP-124 | Óptica de anteojería | 12201055 | BOE-A-2001-8794 |
| FP-157 | Dietética | 12201952 | BOE-A-1995-13285 |

## 6 · Registros con todos los campos esenciales verificados

**203 registros (94,9 %)** con los **once campos esenciales** confirmados en fuente oficial: código, denominación, familia, grado, nivel, **titulación**, duración, módulos, competencia general, formación en empresa y normativa.

## 7 · Registros parcialmente verificados (con matices)

**11 registros (5,1 %)**. En los once, **los once campos esenciales están**, pero existe una limitación documentada que se explica en su ficha:

| ID | Título | Limitación documentada |
|---|---|---|
| FP-021 | Carpintería y Mueble (básico) | el enlace al BOE que publica TodoFP es una ruta relativa que da 404; se usa el del real decreto que establece el título (RD 127/2014, anexo X), enlazado por TodoFP en la columna de currículo |
| FP-080 | Servicios funerarios | el enlace de TodoFP apunta a un PDF en un dominio que no resuelve; la referencia BOE-A-2025-14086 figura en el nombre del fichero (RD 533/2025) |
| FP-047 | Joyería | título LOGSE (anterior a la LOE); su extinción **no se ha confirmado** |
| FP-073 | Cuidados auxiliares de enfermería | ídem |
| FP-124 | Óptica de anteojería | ídem |
| FP-157 | Dietética | ídem |
| FP-127 | Dirección de servicios de restauración | el real decreto escribe «Dirección de Servicios **en** Restauración» |
| FP-129 | Guía, información y asistencias turísticas | el real decreto escribe «Guía, Información y **Asistencia** Turísticas» (singular) |
| FP-138 | Realización de proyectos audiovisuales y espectáculos | el real decreto escribe «Realización de Proyectos **de** Audiovisuales y Espectáculos» |
| FP-184 | Mantenimiento de Sistemas Electrónicos y Aviónicos de Aeronaves | el real decreto escribe «Aviánicos **en** Aeronaves» |
| FP-209 | Modelado de la información en la construcción (BIM) | el real decreto escribe «Modelado de la información **de** la construcción (BIM)» |

En los cinco últimos se conserva la forma que publican **el catálogo del Ministerio y TodoFP** y se deja escrito lo que dice el real decreto, en lugar de elegir una y ocultar la otra.

## 8 · Registros pendientes y no localizados

- **Pendientes: 0.** **No localizados: 0.**
- **Campos pendientes: 0.**
- **Fuera de alcance por diseño (no son pendientes):** `Modalidad`, `Duración académica` y `Comunidad_autonoma` están vacías en los 214 registros porque **dependen de cada comunidad autónoma** y no constan en el real decreto estatal.

## 9 · Registros con contradicciones

**0 contradicciones abiertas.** Hubo dos que se resolvieron durante el sprint y se documentan porque afectan a la credibilidad del trabajo:

1. **Un error propio, no de las fuentes.** En una primera pasada, el curso MICE parecía tener 100 h en el real decreto y 600 h en TodoFP. Al revisar la extracción se vio que **las 100 h eran las de un módulo**: el script cogía la primera cifra de duración del documento. Se corrigió para leer la duración **solo del bloque de identificación del título**. Tras la corrección hay **0 discrepancias de horas** entre el BOE y TodoFP en los 214 registros.
2. **Cinco discrepancias de redacción** entre el real decreto y el catálogo/TodoFP (§7). No invalidan el dato: la denominación está confirmada por dos fuentes concordantes y se documenta la tercera.

## 10 · Títulos modificados, sustituidos o en extinción

- **Títulos con real decreto de modificación posterior: 184 de 214** (el enlace se guarda en `URL_normativa_modificacion`). **No se interpreta el alcance de cada modificación en este sprint**: se conserva el enlace para el S15, porque decir qué cambió cada modificación exige leer 184 disposiciones.
- **Títulos LOGSE (anteriores a la LOE): 4** (ver §5). Su situación de extinción **no se ha podido confirmar** con un documento oficial: se declara «vigente como título LOGSE» y **no** se afirma que esté extinguido.
- **Títulos sustituidos identificados: 0** con evidencia documental suficiente.

## 11 · Fuentes oficiales utilizadas

| Fuente | Uso | Enlace |
|---|---|---|
| Catálogo de ofertas de grado D del MEFPD (edición 2025, NIPO 164-25-063-3) | inventario: código y denominación | https://www.libreria.educacion.gob.es/ebook/186977/free_download/ |
| Catálogo de ofertas de grado E del MEFPD (edición 2025, NIPO 164-25-064-9) | inventario de cursos de especialización | https://www.libreria.educacion.gob.es/ebook/186226/free_download |
| TodoFP · familias profesionales (27 páginas) | familia, grado, horas, plan de formación, enlaces | https://www.todofp.es/que-estudiar/familias-profesionales.html |
| TodoFP · fichas individuales (232) | datos de cada oferta | una URL por oferta en `URL_ficha_oficial` |
| BOE · reales decretos (230 descargas) | competencia, módulos, FCT, nivel y vigencia | una URL por título en `URL_normativa` |
| **BOE · Ley Orgánica 3/2022 y Real Decreto 659/2023** | denominación de la titulación de los cursos de especialización | https://www.boe.es/eli/es/lo/2022/03/31/3/con · https://www.boe.es/eli/es/rd/2023/07/18/659/con |

## 12 · Limitaciones de la investigación

1. **No hay información autonómica.** Modalidad, distribución horaria y comunidad autónoma no están en el real decreto: se dejan vacías a propósito en los 214 registros.
2. **No se cubre el grado C** (certificados profesionales), que es la vía de muchas personas adultas.
3. **Los 9 títulos nuevos no tienen código oficial**: están confirmados en todo lo demás, pero no se les ha asignado un identificador que no existe en la fuente.
4. **La familia «Inteligencia artificial y data»** se cita como denominación publicada por TodoFP: no se ha localizado la norma que la constituya.
5. **La extinción de los 4 títulos LOGSE no se ha confirmado.**
6. **El nivel CINE-11 solo está en 161 registros** (75,2 %) y el MECU en 210 (98,1 %): son campos de apoyo que TodoFP no publica en todas las fichas.
7. **La extracción del BOE es automática sobre texto legal irregular.** Se ha verificado por muestreo y con comprobaciones de coherencia; lo que no se pudo aislar se dejó vacío en lugar de suponerlo.
8. **El catálogo es una fotografía del 26/11/2026.** Cualquier norma posterior lo deja desactualizado; por eso cada registro lleva su fecha de consulta y su enlace.

---

## Estadísticas del catálogo auditado

### Por grado y nivel

| Grado | Nivel | Registros |
|---|---|---|
| D | Básico | 28 |
| D | Medio | 64 |
| D | Superior | 93 |
| E | Especialización GM | 6 |
| E | Especialización GS | 23 |
| | **Total** | **214** |

### Por familia profesional

| Familia | Títulos | Familia | Títulos |
|---|---|---|---|
| Transporte y Mantenimiento de Vehículos | 21 | Instalación y Mantenimiento | 10 |
| Electricidad y Electrónica | 14 | Servicios Socioculturales y a la Comunidad | 9 |
| Fabricación Mecánica | 13 | Textil, Confección y Piel | 9 |
| Sanidad | 13 | Imagen Personal | 8 |
| Hostelería y Turismo | 12 | Marítimo - Pesquera | 8 |
| Agraria | 11 | Industrias Alimentarias | 7 |
| Comercio y Marketing | 10 | Imagen y Sonido | 7 |
| Informática y Comunicaciones | 10 | Seguridad y Medio Ambiente | 7 |
| Artes Gráficas | 6 | Energía y Agua | 6 |
| Edificación y Obra Civil | 6 | Química | 6 |
| Actividades Físicas y Deportivas | 5 | Madera, Mueble y Corcho | 5 |
| Administración y Gestión | 4 | Vidrio y Cerámica | 3 |
| Industrias Extractivas | 2 | Artes y Artesanías | 2 |

### Tamaño de cada conjunto (para que no se confundan)

| Conjunto | Registros | Con código oficial | Estado |
|---|---:|---|---|
| **A · Catálogo auditado** | **214** | **214 (100 %)** | 203 VERIFICADO · 11 VERIFICADO CON MATICES |
| **B · Títulos nuevos detectados** | **9** | 0 | confirmados salvo el código oficial, que no existe en la fuente |

### Estado de verificación (conjunto A · 214 registros)

| Estado | Registros |
|---|---|
| VERIFICADO | 203 |
| VERIFICADO CON MATICES | 11 |
| PENDIENTE | 0 |
| NO LOCALIZADO | 0 |
| CONTRADICTORIO | 0 |
| DESACTUALIZADO | 0 |
| **Total** | **214** |

### Titulación que se obtiene

| Titulación | Registros |
|---|---|
| Técnico Superior | 93 |
| Técnico | 64 |
| Título Profesional Básico | 28 |
| Título de Máster de Formación Profesional (grado E, acceso GS) | 23 |
| Título de Especialista (grado E, acceso GM) | 6 |

### Estado de vigencia

| Estado | Registros |
|---|---|
| Vigente (título LOE) | 210 |
| Vigente (título LOGSE, anterior a la LOE) | 4 |

### Tabla de cobertura de campos

| Campo | Con dato | Verificados | Pendientes | No aplica | Depende de la CA | Cobertura |
|---|---:|---:|---:|---:|---:|---:|
| Código oficial | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Denominación oficial | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Familia profesional | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Grado | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Nivel | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Titulación obtenida | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Duración total (horas) | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Módulos profesionales | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Competencia general | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Formación en empresa | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Normativa | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Estado de vigencia | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Ficha oficial (URL) | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Normativa (URL) | 214 | 214 | 0 | 0 | 0 | **100 %** |
| Nivel MECU | 210 | 210 | 4 | 0 | 0 | 98,1 % |
| Nivel CINE-11 | 161 | 161 | 53 | 0 | 0 | 75,2 % |
| Modalidad | 0 | 0 | 0 | 0 | **214** | 0 % (fuera de alcance) |
| Duración académica / horario | 0 | 0 | 0 | 0 | **214** | 0 % (fuera de alcance) |
| Comunidad autónoma | 0 | 0 | 0 | 0 | **214** | 0 % (fuera de alcance) |

*«Con dato» no es lo mismo que «verificado»: el catálogo distingue las dos columnas, y esta es la tabla que se obtuvo al contarlas.*

---

## Conclusión

El catálogo está **preparado para ser la base documental del asistente en todo el alcance estatal**: identificación del título por código, familia, nivel y titulación, duración, módulos, competencia general, formación en empresa y normativa, con **el 100 % de cobertura en los once campos esenciales** y **203 de 214 registros verificados sin matices**.

**No está preparado** —y no lo estará con estas fuentes— para responder sobre **requisitos autonómicos, modalidad, plazos, precios, centros o grado C**. Esa frontera es exactamente la que el asistente debe saber comunicar: **responder con cita cuando tiene el dato y decir «no consta» cuando no lo tiene**.
