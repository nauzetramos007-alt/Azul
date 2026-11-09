/* ---------------------------- NIVEL 🟢 BÁSICO ---------------------------- */

{ id:"B01", nivel:"basico", tema:"Tema 01 · pandas y EDA",
  p:"¿Qué es un <code>DataFrame</code> en pandas?",
  ops:[
    {t:"Una tabla con filas y columnas, donde cada columna puede tener su propio tipo",
     e:"Correcto. El fichero del proyecto es un DataFrame de 1545 filas × 18 columnas."},
    {t:"Una sola columna con su índice", e:"Eso es una <code>Series</code>. Un DataFrame tiene una o más columnas."},
    {t:"Un fichero CSV guardado en disco", e:"El CSV es el fichero; el DataFrame es la tabla ya cargada en memoria."},
    {t:"Un modelo de Machine Learning", e:"No. pandas es para manipular datos; los modelos viven en scikit-learn."}], c:0 },

{ id:"B02", nivel:"basico", tema:"Tema 01 · pandas y EDA",
  p:"Si <code>crudo.shape</code> devuelve <code>(1545, 18)</code>, ¿qué significa?",
  ops:[
    {t:"1545 filas y 18 columnas", e:"Correcto: <code>shape</code> siempre devuelve (filas, columnas)."},
    {t:"18 filas y 1545 columnas", e:"Está al revés: el primer número son las filas."},
    {t:"1545 valores distintos en 18 columnas", e:"Eso lo diría <code>nunique()</code>, no <code>shape</code>."},
    {t:"1545 casillas vacías en 18 columnas", e:"Eso lo diría <code>isna().sum().sum()</code>; aquí son 306."}], c:0 },

{ id:"B03", nivel:"basico", tema:"Tema 01 · pandas y EDA",
  p:"¿Con qué instrucción cuentas cuántas casillas vacías hay en cada columna?",
  ops:[
    {t:"<code>crudo.isna().sum()</code>", e:"Correcto. En este fichero devuelve: adultos 46, regimen 61, pais_origen 115, precio_noche 84."},
    {t:"<code>crudo.shape</code>", e:"Devuelve filas y columnas, no huecos."},
    {t:"<code>crudo.duplicated()</code>", e:"Eso busca filas repetidas, no casillas vacías."},
    {t:"<code>crudo.describe()</code>", e:"Solo resume numéricas y descarta los nulos, así que no los cuenta por columna."}], c:0 },

{ id:"B04", nivel:"basico", tema:"Tema 02 · Limpieza y calidad",
  p:"En el fichero, <code>crudo.duplicated().sum()</code> devuelve 45. ¿Qué significa?",
  ops:[
    {t:"Hay 45 filas que repiten exactamente otra fila y deben quitarse",
     e:"Correcto: son 45 grupos de 2 filas; al quitarlas quedan 1500 reservas."},
    {t:"Hay 45 columnas repetidas", e:"<code>duplicated()</code> trabaja por filas, no por columnas."},
    {t:"Hay 45 casillas vacías", e:"Eso son 306 y se cuentan con <code>isna()</code>."},
    {t:"Hay 45 valores imposibles en el precio", e:"Son 8: cuatro ≤ 0 y cuatro de 9999."}], c:0 },

{ id:"B05", nivel:"basico", tema:"Tema 02 · Limpieza y calidad",
  p:"<code>crudo[\"precio_noche\"].dtype</code> devuelve <code>object</code>. ¿Qué implica?",
  ops:[
    {t:"Que el precio está guardado como texto y no se puede usar como número",
     e:"Correcto. Es el defecto más grave del fichero: el modelo no puede sumar ni escalar una columna de texto."},
    {t:"Que el precio tiene valores nulos", e:"Los nulos son otra cosa (84 en esta columna); el tipo <code>object</code> significa texto."},
    {t:"Que el precio es un número decimal", e:"Un decimal sería <code>float64</code>."},
    {t:"Que la columna está limpia y lista para el modelo", e:"Al contrario: hay que convertirla con <code>pd.to_numeric</code>."}], c:0 },

{ id:"B06", nivel:"basico", tema:"Tema 02 · Limpieza y calidad",
  p:"¿Qué hace <code>errors=\"coerce\"</code> al convertir tipos?",
  ops:[
    {t:"Si un valor no se puede convertir, lo pone a nulo en vez de dar error",
     e:"Correcto. Permite seguir trabajando, pero convierte errores en nulos silenciosos: después hay que contarlos."},
    {t:"Lanza un error y detiene el programa", e:"Eso es <code>errors=\"raise\"</code>, el comportamiento por defecto."},
    {t:"Devuelve la columna sin convertir nada", e:"Eso es <code>errors=\"ignore\"</code>, que deja la columna mezclada sin avisar."},
    {t:"Elimina las filas que no se pueden convertir", e:"No borra filas: pone un nulo en esa casilla."}], c:0 },

{ id:"B07", nivel:"basico", tema:"Tema 03 · Escalado y codificación",
  p:"¿Por qué hay que escalar antes de entrenar algunos modelos?",
  ops:[
    {t:"Porque si las columnas tienen escalas muy distintas, las de números grandes pesan más solo por sus unidades",
     e:"Correcto. En el fichero, <code>antelacion_dias</code> llega a 400 y <code>cliente_repetidor</code> vale 0 o 1."},
    {t:"Porque el escalado mejora siempre el resultado de cualquier modelo",
     e:"Es falso, y lo medimos: con KNN y solo las numéricas, escalar empeoró el AUC de 0,614 a 0,601."},
    {t:"Porque así se rellenan los valores nulos", e:"Eso lo hace el <code>SimpleImputer</code>, que va antes."},
    {t:"Porque convierte el texto en números", e:"Eso lo hace el <code>OneHotEncoder</code>."}], c:0 },

{ id:"B08", nivel:"basico", tema:"Tema 03 · Escalado y codificación",
  p:"¿Qué hace el <strong>one-hot encoding</strong> con una columna de texto como <code>canal</code>?",
  ops:[
    {t:"Crea una columna de 0 y 1 por cada categoría",
     e:"Correcto. En cada fila exactamente una columna vale 1 (*one hot* = «uno encendido»)."},
    {t:"Sustituye cada categoría por un número 1, 2, 3…",
     e:"Eso inventaría un orden falso: el modelo creería que <em>empresa</em> está «más lejos» de <em>agencia</em> que <em>directo</em>."},
    {t:"Elimina las filas que no son números", e:"No se elimina ninguna fila."},
    {t:"Escala los valores entre 0 y 1", e:"Eso es <code>MinMaxScaler</code>, que es otra cosa."}], c:0 },

{ id:"B09", nivel:"basico", tema:"Tema 04 · ColumnTransformer y Pipeline",
  p:"¿Qué es un <code>Pipeline</code> de scikit-learn?",
  ops:[
    {t:"Una cadena de pasos (preparar datos y modelo) que se ejecuta siempre en el mismo orden",
     e:"Correcto. Se monta una vez y se reutiliza igual siempre."},
    {t:"Un tipo de modelo de clasificación", e:"No es un modelo: es un contenedor de pasos, y el último puede ser el modelo."},
    {t:"Una tabla de pandas con los resultados", e:"Es un objeto de scikit-learn, no una tabla."},
    {t:"Un gráfico de la curva ROC", e:"Nada que ver: la curva ROC es una métrica visual."}], c:0 },

{ id:"B10", nivel:"basico", tema:"Tema 04 · ColumnTransformer y Pipeline",
  p:"¿Para qué sirve un <code>ColumnTransformer</code>?",
  ops:[
    {t:"Para aplicar tratamientos distintos a grupos de columnas: números por un lado y texto por otro",
     e:"Correcto. Cada rama es una tupla (nombre, qué hace, a qué columnas se aplica)."},
    {t:"Para transformar una sola columna a la vez", e:"Puede, pero su utilidad es tratar <em>grupos</em> de columnas de forma distinta."},
    {t:"Para dividir los datos en train y test", e:"Eso es <code>train_test_split</code>."},
    {t:"Para calcular las métricas del modelo", e:"Eso está en <code>sklearn.metrics</code>."}], c:0 },

{ id:"B11", nivel:"basico", tema:"Tema 05 · Separación train/test",
  p:"¿Por qué se aparta una parte de los datos como <em>test</em> antes de entrenar?",
  ops:[
    {t:"Para saber si el modelo funciona con datos que nunca ha visto",
     e:"Correcto. Es el examen: si se mide con los mismos datos del entrenamiento, la nota es falsa de optimista."},
    {t:"Para entrenar más rápido", e:"Entrenar con menos datos es más rápido, pero esa no es la razón."},
    {t:"Para rellenar los valores nulos", e:"Los huecos los rellena el <code>SimpleImputer</code> del Pipeline."},
    {t:"Porque scikit-learn no acepta todos los datos juntos", e:"Sí los acepta; la separación es una decisión metodológica."}], c:0 },

{ id:"B12", nivel:"basico", tema:"Tema 05 · Separación train/test",
  p:"¿Qué pide <code>stratify=y</code> en <code>train_test_split</code>?",
  ops:[
    {t:"Que train y test tengan la misma proporción de cada clase",
     e:"Correcto. Aquí garantiza 0,47 de canceladas en las dos partes: desviación 0,00000 frente a 0,02144 sin estratificar."},
    {t:"Que los datos queden ordenados por la variable objetivo", e:"Ordenar no es estratificar; lo que hace es repartir respetando proporciones."},
    {t:"Que el test sea siempre el 50 % de los datos", e:"El tamaño lo fija <code>test_size</code>, no <code>stratify</code>."},
    {t:"Que las filas se repitan para tener más datos", e:"Duplicar filas sería un error: falsearía todas las medidas."}], c:0 },

{ id:"B13", nivel:"basico", tema:"Tema 06 · Baseline y modelos",
  p:"¿Qué es el <code>DummyClassifier</code> y para qué se usa?",
  ops:[
    {t:"Un «modelo tonto» que no aprende y sirve de suelo con el que comparar",
     e:"Correcto. Aquí da AUC 0,500 (azar) y F1 0,000. Sin ese suelo, un número suelto no dice nada."},
    {t:"Un modelo muy potente para datos desbalanceados", e:"Es exactamente lo contrario: no mira ninguna variable."},
    {t:"Una técnica para rellenar huecos", e:"Eso es el <code>SimpleImputer</code>."},
    {t:"El modelo definitivo que se entrega al cliente", e:"Nunca: es solo la referencia mínima a superar."}], c:0 },

{ id:"B14", nivel:"basico", tema:"Tema 06 · Baseline y modelos",
  p:"¿Qué tipo de modelo es la <strong>regresión logística</strong>?",
  ops:[
    {t:"Un modelo de clasificación que calcula la probabilidad de pertenecer a una clase",
     e:"Correcto. En el proyecto calcula la probabilidad de que una reserva se cancele."},
    {t:"Un modelo de regresión que predice un número continuo", e:"A pesar del nombre, se usa para clasificar (sí/no)."},
    {t:"Un método para limpiar datos", e:"Es un modelo de aprendizaje, no una técnica de limpieza."},
    {t:"Un árbol de decisión", e:"Es un modelo lineal; un árbol es otra familia distinta."}], c:0 },

{ id:"B15", nivel:"basico", tema:"Tema 07 · Métricas y validación",
  p:"En la matriz de confusión del proyecto aparece un <strong>FN = 43</strong>. ¿Qué significa?",
  ops:[
    {t:"43 reservas que <strong>sí</strong> se cancelaron y el modelo dijo que no",
     e:"Correcto: Falso (se equivoca) Negativo (dijo «no cancela»). Son las cancelaciones que se le escaparon."},
    {t:"43 reservas que el modelo marcó como cancelación y no lo eran", e:"Esos son los Falsos Positivos (FP = 53): las falsas alarmas."},
    {t:"43 reservas que se acertaron", e:"Los aciertos con «sí» son los Verdaderos Positivos (VP = 98)."},
    {t:"43 filas vacías del fichero", e:"La matriz de confusión no habla de huecos."}], c:0 },

{ id:"B16", nivel:"basico", tema:"Tema 07 · Métricas y validación",
  p:"El modelo tiene un <strong>acierto (accuracy) de 0,68</strong>. ¿Qué significa exactamente?",
  ops:[
    {t:"Que acierta el 68 % de todas las reservas del test: 204 de 300",
     e:"Correcto: (98 + 106) / 300 = 0,68."},
    {t:"Que detecta el 68 % de las cancelaciones", e:"Eso es el <em>recall</em>, que aquí vale 0,6950."},
    {t:"Que cuando dice «cancela» acierta el 68 % de las veces", e:"Eso es la precisión, que aquí vale 0,6490."},
    {t:"Que el modelo es un 68 % mejor que el azar", e:"El acierto no se compara así; para eso está el AUC (0,7525 frente a 0,500)."}], c:0 },

{ id:"B17", nivel:"basico", tema:"Tema 07 · Métricas y validación",
  p:"El modelo obtiene <strong>AUC = 0,7525</strong> y el modelo tonto <strong>0,500</strong>. ¿Cómo se interpreta?",
  ops:[
    {t:"El modelo ordena el riesgo claramente mejor que el azar, porque 0,5 es puro azar",
     e:"Correcto. El AUC mide si el modelo pone delante las reservas que se van a cancelar."},
    {t:"El modelo acierta el 75 % de las reservas", e:"El AUC no es un porcentaje de acierto: es el área bajo la curva ROC."},
    {t:"El modelo tiene un 75 % de falsas alarmas", e:"Las falsas alarmas son 53 de 159 (33,3 %), no un 75 %."},
    {t:"El AUC de 0,500 quiere decir que el modelo tonto funciona", e:"0,500 es azar por definición: el tonto da la misma probabilidad a todas las reservas."}], c:0 },

{ id:"B18", nivel:"basico", tema:"Tema 08 · Fuga de datos",
  p:"¿Qué es la <strong>fuga de datos</strong> (<em>data leakage</em>)?",
  ops:[
    {t:"Usar al entrenar información que no estará disponible al predecir, y que infla los resultados",
     e:"Correcto. Es silenciosa: no da error y produce números creíbles."},
    {t:"Perder filas al limpiar el fichero", e:"Eso es pérdida de datos por un filtro, no fuga."},
    {t:"Que el fichero se corrompa al guardarlo", e:"Es un problema técnico de ficheros, no de metodología."},
    {t:"Que el modelo tarde demasiado en entrenar", e:"Es un problema de rendimiento, sin relación."}], c:0 },

{ id:"B19", nivel:"basico", tema:"Tema 09 · Informe y documentación",
  p:"¿Para quién se escribe el <code>informe_calidad.md</code> y qué debe contener?",
  ops:[
    {t:"Para el gerente, que no programa: cada defecto con qué es, dónde, cuántas filas, causa, tratamiento y riesgo",
     e:"Correcto. «Hay nulos» no es un informe: es una queja."},
    {t:"Para otro programador: solo el código del cuaderno", e:"Eso es el README. El informe es para quien no programa."},
    {t:"Para el cliente: solo los resultados buenos del modelo", e:"Un informe que solo cuenta lo bueno es publicidad, no un informe."},
    {t:"Para la nota del curso: solo la tabla de defectos", e:"La tabla es el apartado 2; el informe tiene siete apartados."}], c:0 },

{ id:"B20", nivel:"basico", tema:"Tema 09 · Informe y documentación",
  p:"¿Qué significa <strong>IA responsable</strong> en este proyecto?",
  ops:[
    {t:"Revisar si variables como <code>pais_origen</code> pueden discriminar, y medirlo",
     e:"Correcto. Se comparó el modelo con y sin el país: 0,758 ± 0,025 frente a 0,759 ± 0,026."},
    {t:"Usar el modelo más grande y potente posible", e:"Más complejo no es mejor ni más responsable: el bosque aleatorio (0,740) no superó a la regresión logística."},
    {t:"No usar nunca inteligencia artificial", e:"Responsable no es «no usar»: es usar con criterio y declararlo."},
    {t:"Guardar una copia de seguridad de los datos", e:"Es buena práctica técnica, pero no es IA responsable."}], c:0 },

/* ---------------------------- NIVEL 🟡 MEDIO ---------------------------- */

{ id:"M01", nivel:"medio", tema:"Tema 01 · pandas y EDA",
  p:"<code>crudo.describe()</code> muestra que el mínimo de <code>noches</code> es <strong>−2</strong> y el de <code>antelacion_dias</code> es <strong>−3</strong>. ¿Qué deduces?",
  ops:[
    {t:"Que hay valores imposibles: no se puede dormir −2 noches ni reservar 3 días antes de haber reservado",
     e:"Correcto. Y se detectó sin escribir un solo <code>if</code>: los mínimos negativos lo delatan."},
    {t:"Que la columna tiene valores nulos", e:"Los nulos no aparecen como negativos; <code>describe</code> los descarta."},
    {t:"Que hay que escalar esas columnas", e:"Escalar no arregla un valor imposible: primero hay que tratarlo."},
    {t:"Que el modelo va a predecir mal por culpa de esos valores", e:"Predecirá mal, sí, pero la conclusión correcta es que hay un <strong>defecto de calidad</strong> que hay que corregir."}], c:0 },

{ id:"M02", nivel:"medio", tema:"Tema 01 · pandas y EDA",
  p:"En un <code>groupby</code> sobre <code>cancelada</code> (columna de 0 y 1), ¿qué representa la columna <code>mean</code>?",
  ops:[
    {t:"La proporción de reservas canceladas en ese grupo",
     e:"Correcto: la media de una columna de 0 y 1 <strong>es</strong> la proporción de unos. Aquí <code>directo</code> da 0,476."},
    {t:"La media de noches del grupo", e:"Sería si se agrupara sobre <code>noches</code>; aquí se agrega <code>cancelada</code>."},
    {t:"El número de reservas del grupo", e:"Eso es la columna <code>count</code>, y hay que mirarla siempre."},
    {t:"La desviación típica de la cancelación", e:"Eso sería <code>std</code>, que no se pidió."}], c:0 },

{ id:"M03", nivel:"medio", tema:"Tema 02 · Limpieza y calidad",
  p:"<code>fecha_reserva</code> está en dos formatos: 1391 fechas ISO y 154 en formato <code>dd/mm/aaaa</code>. ¿Cuál es la forma correcta de leerlas?",
  ops:[
    {t:"Probar cada formato por separado con <code>errors=\"coerce\"</code> y unir con <code>fillna</code>",
     e:"Correcto: 1391 + 154 = 1545, sin leer ninguna. Y se comprueba el rango de años (2024-01-01 a 2025-12-30)."},
    {t:"Aplicar <code>pd.to_datetime</code> sin formato y confiar en la detección automática",
     e:"Con formatos mezclados puede confundir día y mes <strong>sin dar error</strong>: es el peor caso."},
    {t:"Convertir con <code>%Y-%m-%d</code> y borrar las 154 filas que fallen",
     e:"Se perderían 154 reservas válidas por un problema de formato."},
    {t:"Dejar la columna como texto y no usarla nunca", e:"Es una opción segura pero pierdes <code>antelacion_dias</code> y <code>mes_llegada</code>."}], c:0 },

{ id:"M04", nivel:"medio", tema:"Tema 02 · Limpieza y calidad",
  p:"<code>crudo[\"canal\"].nunique()</code> da <strong>9</strong>, pero leyendo los valores solo se ven 8 nombres. ¿Cuál es la explicación?",
  ops:[
    {t:"Dos valores llevan un espacio al final invisible: <code>'directo '</code> tiene 8 caracteres y <code>'directo'</code> tiene 7",
     e:"Correcto. Se descubre imprimiendo con <code>repr()</code> y midiendo <code>len()</code>. <code>.str.strip()</code> es obligatorio."},
    {t:"pandas cuenta mal los valores distintos", e:"pandas cuenta bien: el defecto está en los datos."},
    {t:"Hay una fila con el canal vacío", e:"Un nulo no cuenta en <code>nunique()</code>, y aquí no hay nulos en <code>canal</code>."},
    {t:"Los acentos de <code>España</code> alteran el recuento", e:"Eso afecta a <code>pais_origen</code>, no a <code>canal</code>."}], c:0 },

{ id:"M05", nivel:"medio", tema:"Tema 02 · Limpieza y calidad",
  p:"Al quitar los valores imposibles del precio, la <strong>media</strong> baja 26,74 € y la <strong>mediana</strong> no cambia. ¿Por qué se imputa con la mediana?",
  ops:[
    {t:"Porque la mediana resiste los valores extremos, y la media se deja arrastrar por ellos",
     e:"Correcto. Si se imputara con la media, cada hueco se rellenaría con 129,6 € cuando el precio típico es 93,25 €."},
    {t:"Porque la mediana es más fácil de calcular", e:"La facilidad no es el criterio; el criterio es la robustez."},
    {t:"Porque la media siempre está mal", e:"La media es correcta para datos sin extremos; aquí el problema son los outliers."},
    {t:"Porque scikit-learn no permite imputar con la media", e:"Sí lo permite: es <code>strategy=\"mean\"</code>."}], c:0 },

{ id:"M06", nivel:"medio", tema:"Tema 02 · Limpieza y calidad",
  p:"¿Qué hace <code>t[\"precio_noche\"].where(t[\"precio_noche\"].between(20, 1000))</code>?",
  ops:[
    {t:"Deja el valor si está entre 20 y 1000 y, si no, pone un nulo — sin borrar la fila",
     e:"Correcto. Se estropea el dato, no la reserva: las filas siguen siendo 1545."},
    {t:"Borra las filas cuyo precio esté fuera del rango", e:"No borra filas; eso sería un filtro con <code>[]</code>."},
    {t:"Recorta los valores al rango 20–1000", e:"No recorta: pone nulo. Recortar (<em>clipping</em>) inventaría precios."},
    {t:"Sustituye los valores fuera de rango por la mediana", e:"Eso sería imputar, y se hace dentro del Pipeline, no aquí."}], c:0 },

{ id:"M07", nivel:"medio", tema:"Tema 03 · Escalado y codificación",
  p:"Después de <code>StandardScaler</code>, ¿qué propiedad tiene cada columna?",
  ops:[
    {t:"Media 0 y desviación típica 1",
     e:"Correcto: z = (x − media) / desviación. Medido en el proyecto: media 0,00 y desviación 1,00 en las nueve numéricas."},
    {t:"Todos los valores entre 0 y 1", e:"Eso es <code>MinMaxScaler</code>."},
    {t:"Todos los valores positivos", e:"Al contrario: hay negativos (por ejemplo −1,41), porque la media pasa a ser 0."},
    {t:"Media 0 y valores entre −1 y 1", e:"La media sí es 0, pero los valores llegan a 5,00: no están acotados."}], c:0 },

{ id:"M08", nivel:"medio", tema:"Tema 03 · Escalado y codificación",
  p:"Con <code>MinMaxScaler</code> sobre el precio, el 75 % de los datos queda por debajo de 0,36. ¿Por qué?",
  ops:[
    {t:"Porque el valor máximo (232,92 €) estira la escala y aplasta al resto",
     e:"Correcto. Con <code>StandardScaler</code> ese 75 % queda en 0,48: conserva mejor la forma del reparto."},
    {t:"Porque el precio tiene valores nulos", e:"Los nulos se imputan antes; no alteran la escala de esta forma."},
    {t:"Porque el mínimo del precio es negativo", e:"El mínimo es 52,70 € después de limpiar; los negativos ya son nulos."},
    {t:"Porque <code>MinMaxScaler</code> está mal implementado", e:"Funciona correctamente: es su definición, y por eso es sensible a los extremos."}], c:0 },

{ id:"M09", nivel:"medio", tema:"Tema 03 · Escalado y codificación",
  p:"¿Para qué se pone <code>OneHotEncoder(handle_unknown=\"ignore\")</code>?",
  ops:[
    {t:"Para que no dé error si en test aparece una categoría que no estaba en train: la fila sale toda a 0",
     e:"Correcto. Con <code>handle_unknown=\"error\"</code> (el de fábrica) el cuaderno se pararía en producción."},
    {t:"Para ignorar las categorías con pocos casos", e:"No las agrupa ni las descarta: solo evita el error con categorías nuevas."},
    {t:"Para que las columnas generadas sean dispersas", e:"Eso se controla con <code>sparse_output</code>."},
    {t:"Para que el codificador no vea el test durante el ajuste", e:"Eso lo garantiza el Pipeline, no este parámetro."}], c:0 },

{ id:"M10", nivel:"medio", tema:"Tema 04 · ColumnTransformer y Pipeline",
  p:"Después de <code>pasos.fit(numericas)</code>, ¿qué contiene <code>pasos.named_steps[\"imputar\"].statistics_</code>?",
  ops:[
    {t:"Un valor por columna: la mediana que usará para rellenar el hueco de esa columna",
     e:"Correcto, y en el mismo orden que las columnas. Aquí: antelación 76,00 · noches 5,00 · precio 93,25…"},
    {t:"La media de cada columna", e:"La media la guarda el escalador en <code>mean_</code>."},
    {t:"Los nombres de las columnas", e:"Los nombres están en <code>feature_names_in_</code> o en las listas de columnas."},
    {t:"Nada: el Pipeline no guarda lo aprendido", e:"Es justo lo contrario: guarda lo aprendido dentro de sí mismo."}], c:0 },

{ id:"M11", nivel:"medio", tema:"Tema 04 · ColumnTransformer y Pipeline",
  p:"Codificar las 6 categóricas <strong>solas</strong> genera 27 columnas. Dentro del <code>ColumnTransformer</code> con el imputador delante genera 25. ¿Por qué?",
  ops:[
    {t:"Porque el <code>SimpleImputer</code> rellena los nulos antes de codificar y desaparecen las columnas «valor ausente» (<code>regimen_nan</code>, <code>pais_origen_nan</code>)",
     e:"Correcto. Total: 9 + 25 = 34 columnas, que es el número del cuaderno del reto. Imputar antes de codificar borra la categoría «sin dato»."},
    {t:"Porque el <code>ColumnTransformer</code> descarta dos columnas al azar", e:"No descarta nada al azar: es determinista."},
    {t:"Porque hay un error de configuración", e:"No hay error: es una consecuencia del orden de los pasos."},
    {t:"Porque <code>canal</code> se normalizó y ahora tiene menos categorías", e:"Es cierto que se normalizó (9 → 4), pero eso ya está contado en ambos casos."}], c:0 },

{ id:"M12", nivel:"medio", tema:"Tema 05 · Separación train/test",
  p:"Elegir <code>test_size</code> es un compromiso. ¿Cuál es la descripción correcta?",
  ops:[
    {t:"Más test = medida más fiable, pero menos datos para entrenar",
     e:"Correcto. Con 0,1 el test tiene 150 filas (cada reserva mueve el resultado 0,0067); con 0,5 se entrena con solo 750."},
    {t:"Más test siempre es mejor", e:"No: con <code>test_size=0,5</code> se entrena con la mitad de los datos y el modelo aprende peor."},
    {t:"El tamaño del test no influye en el resultado", e:"Influye en la fiabilidad de la medida y en cuánto aprende el modelo."},
    {t:"Conviene que el test sea el 1 % para entrenar con casi todo", e:"Con 15 filas el test sería puro ruido."}], c:0 },

{ id:"M13", nivel:"medio", tema:"Tema 05 · Separación train/test",
  p:"El mismo modelo, con los mismos datos, da AUC de <strong>0,706 a 0,811</strong> según la semilla de la partición. ¿Qué conclusión sacas?",
  ops:[
    {t:"Que una sola partición no basta para comparar modelos: la diferencia puede ser ruido",
     e:"Correcto. Por eso se usa validación cruzada con media ± desviación (0,737 ± 0,029 en este experimento)."},
    {t:"Que el modelo es inestable y hay que descartarlo", e:"Tiene una media sólida (0,737); lo que falla es <strong>el modo de medir</strong>, no el modelo."},
    {t:"Que hay fuga de datos", e:"No hay fuga: es variabilidad muestral normal de una muestra de 300 filas."},
    {t:"Que hay que usar la semilla que dé la nota más alta", e:"Eso sería elegir el examen más fácil: se llama <em>cherry-picking</em>."}], c:0 },

{ id:"M14", nivel:"medio", tema:"Tema 06 · Baseline y modelos",
  p:"Se aplicó <code>class_weight=\"balanced\"</code> a la regresión logística y el F1 subió de 0,6712 a 0,6800. ¿Cuál es la lectura correcta?",
  ops:[
    {t:"El efecto es pequeño porque en este fichero las clases ya están casi equilibradas (47 % / 53 %)",
     e:"Correcto. Donde sí es decisivo es con clases muy desbalanceadas, por ejemplo un 5 % de positivos."},
    {t:"<code>class_weight</code> no funciona y hay que eliminarlo de scikit-learn", e:"Funciona; aquí no hacía falta. Es una herramienta para cuando el problema existe."},
    {t:"Que el modelo ahora es mucho más preciso", e:"La precisión se mantuvo en 0,649 y el AUC en 0,752: solo cambió el número de avisos (151 → 159)."},
    {t:"Que hay que aplicarlo siempre por seguridad", e:"Aplicarlo sin desequilibrio no aporta nada y complica la explicación al cliente."}], c:0 },

{ id:"M15", nivel:"medio", tema:"Tema 06 · Baseline y modelos",
  p:"Comparando cinco modelos, el <strong>bosque aleatorio</strong> obtuvo AUC 0,740 y la <strong>regresión logística</strong> 0,758. ¿Qué se concluye?",
  ops:[
    {t:"Que un modelo más complejo no es automáticamente mejor: aquí gana el simple y bien regularizado",
     e:"Correcto. Con 1200 filas y señal débil repartida, el modelo simple generaliza mejor y además es interpretable."},
    {t:"Que hubo un error: un bosque siempre supera a una regresión logística", e:"No es cierto; depende de los datos. Y aquí la diferencia (0,018) es mayor que la desviación."},
    {t:"Que hay que usar el bosque porque es más moderno", e:"La modernidad no es un criterio técnico."},
    {t:"Que los dos modelos son iguales", e:"No: 0,758 frente a 0,740, y la regresión logística gana además en interpretabilidad."}], c:0 },

{ id:"M16", nivel:"medio", tema:"Tema 07 · Métricas y validación",
  p:"Si se <strong>baja</strong> el umbral de decisión de 0,5 a 0,3, ¿qué ocurre?",
  ops:[
    {t:"Sube el recall y baja la precisión: el modelo avisa más veces",
     e:"Correcto. Medido: recall 0,695 → 0,872 y precisión 0,649 → 0,572. Es el <em>trade-off</em> clásico."},
    {t:"Suben las dos métricas a la vez", e:"No es posible: precisión y recall compiten."},
    {t:"Bajan las dos métricas a la vez", e:"No: el modelo simplemente avisa más, así que pilla más y se equivoca más."},
    {t:"No cambia nada, porque el AUC no depende del umbral", e:"El AUC no cambia, pero las métricas que dependen del umbral (P, R, F1) sí cambian mucho."}], c:0 },

{ id:"M17", nivel:"medio", tema:"Tema 07 · Métricas y validación",
  p:"En la validación cruzada, el AUC da <strong>0,7581 ± 0,0250</strong>. ¿Qué significa la desviación?",
  ops:[
    {t:"Cuánto varía la nota entre las 5 particiones: mide la fiabilidad de la media",
     e:"Correcto. Una desviación grande indica que el resultado depende de qué filas caigan en cada trozo."},
    {t:"El error del modelo en cada predicción individual", e:"No: es la dispersión <strong>entre particiones</strong>, no el error por fila."},
    {t:"El porcentaje de acierto", e:"El acierto es otra métrica (aquí 0,6867 ± 0,0229)."},
    {t:"El margen de mejora que le queda al modelo", e:"No existe tal concepto: la desviación mide estabilidad, no potencial."}], c:0 },

{ id:"M18", nivel:"medio", tema:"Tema 08 · Fuga de datos",
  p:"La partición aleatoria da AUC 0,7525 y la temporal 0,7365. ¿Cuál es la conclusión?",
  ops:[
    {t:"La temporal es la estimación honesta, porque en producción se predice el futuro con datos del pasado",
     e:"Correcto. La aleatoria es más alta porque el modelo puede entrenar con reservas posteriores a las del test: le «sopla el futuro»."},
    {t:"La aleatoria es mejor porque da una nota más alta", e:"Más alta y menos creíble: es exactamente el error que el sprint quiere evitar."},
    {t:"Las dos valen igual", e:"Miden cosas distintas: una mezcla pasado y futuro, la otra no."},
    {t:"La temporal es peor porque usa menos datos", e:"Usa 1200 filas igual; lo que cambia es <strong>qué</strong> periodo se examina."}], c:0 },

{ id:"M19", nivel:"medio", tema:"Tema 08 · Fuga de datos",
  p:"Ajustar el preprocesado con todos los datos da AUC 0,75819 y ajustarlo dentro del Pipeline da 0,75815. ¿Qué se deduce?",
  ops:[
    {t:"Que la fuga es un error grave aunque la diferencia sea de 0,00004: la medida deja de ser honesta",
     e:"Correcto. La fuga no da números escandalosos; da números <em>ligeramente</em> optimistas que nadie detecta."},
    {t:"Que como la diferencia es mínima, no pasa nada", e:"El criterio no es cuánto cambia: es que el preprocesado ha visto datos que no debería."},
    {t:"Que el Pipeline está mal implementado", e:"El Pipeline es justo lo que evita la fuga: ajusta solo con train en cada partición."},
    {t:"Que hay que ajustar siempre con todos los datos para ganar 0,00004", e:"Ganar credibilidad no es eso: es precisamente lo contrario."}], c:0 },

{ id:"M20", nivel:"medio", tema:"Tema 09 · Informe y documentación",
  p:"¿Cuál de estas frases es la adecuada para el «Resumen para el gerente»?",
  ops:[
    {t:"«705 de las 1545 reservas (el 46 %) tienen algún error; el más grave es que el precio está guardado como texto»",
     e:"Correcto: sin jerga, con la cifra y con lo más grave. El gerente no programa."},
    {t:"«Hay nulos y outliers en el dataset; se ha aplicado imputación y one-hot encoding»",
     e:"Es jerga sin cifras: no dice qué está mal, cuánto afecta ni qué se ha hecho."},
    {t:"«El AUC es 0,758 ± 0,025 frente a 0,500 del baseline»", e:"Es correcto y necesario, pero va en el apartado 4, no en el resumen del gerente."},
    {t:"«Los datos son confiables tras la limpieza»", e:"Sin cifras ni riesgos, es una opinión, no un informe."}], c:0 },
