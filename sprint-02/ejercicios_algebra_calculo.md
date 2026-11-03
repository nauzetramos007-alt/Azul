# Hoja de ejercicios 1 · Álgebra lineal, derivadas y gradiente — respuestas

**Equipo:** Azul · **Fecha:** 23/10/2026 · **Personas:** Nauzet y Juanjo

> Respuestas de la hoja 1 del sprint 2 (UD 1a.4). El mínimo básico pedido son los ejercicios **M1, M2 y M7**; el resto va como extra. Cada resultado lleva la operación a la vista para que cualquiera pueda rehacerlo.

## Bloque A · Álgebra lineal: vectores y matrices

### M1 ★ · Vectores

Datos: **v = (3, −1, 2)** y **w = (1, 4, −2)**.

- **a)** v + w = (3 + 1, −1 + 4, 2 + (−2)) = **(4, 3, 0)**
- **b)** 2v = (6, −2, 4); 2v − w = (6 − 1, −2 − 4, 4 − (−2)) = **(5, −6, 6)**
- **c)** |v| = √(3² + (−1)² + 2²) = √(9 + 1 + 4) = √14 ≈ **3,74**

La longitud mide «cuánto mide la flecha» desde el origen hasta el punto (3, −1, 2).

### M2 ★ · Producto escalar y modelo de precio

- **a)** v · w = 3·1 + (−1)·4 + 2·(−2) = 3 − 4 − 4 = **−5**
- **b)** Características x = (3, 2, 1), pesos w = (60, 15, 40), base b = 20:
  60·3 + 15·2 + 40·1 + 20 = 180 + 30 + 40 + 20 = **270 €**
- **c)** Fuera de temporada alta, x = (3, 2, 0): 180 + 30 + 0 + 20 = **230 €**
- **d)** El peso 40 es **lo que añade el modelo a cualquier reserva por ser de temporada alta**: es la diferencia entre los dos apartados, 270 − 230 = 40 €, sin cambiar nada más. Los pesos dicen «cuánto pesa» cada característica en el precio.

### M3 ★★ · Producto de matrices

- **a)** AB = [[1·0 + 2·1, 1·1 + 2·0], [3·0 + 4·1, 3·1 + 4·0]] = **[[2, 1], [4, 3]]**
  BA = [[0·1 + 1·3, 0·2 + 1·4], [1·1 + 0·3, 1·2 + 0·4]] = **[[3, 4], [1, 2]]**
- **b)** **No son iguales**: [[2, 1], [4, 3]] ≠ [[3, 4], [1, 2]]. Con matrices **el orden importa**: A·B no tiene por qué ser B·A (con números normales, 2·3 = 3·2).
- **c)** Multiplicar B **por la derecha** (AB) intercambia las **columnas** de A; **por la izquierda** (BA) intercambia las **filas**. Una matriz es una máquina que transforma: B es la máquina «intercambiar».

### M4 ★★ · Dimensiones, transpuesta y matriz por vector

Datos: A = [[2, 0, 1], [1, 3, −1]] (2×3) y x = (1, 2, 3) en columna (3×1).

- **a)** Tamaños 2×3 por 3×1: los de en medio coinciden (3 y 3), así que el resultado es **2×1**:
  A·x = (2·1 + 0·2 + 1·3, 1·1 + 3·2 + (−1)·3) = (2 + 0 + 3, 1 + 6 − 3) = **(5, 4)**
- **b)** Transponer es cambiar filas por columnas: Aᵀ = **[[2, 1], [0, 3], [1, −1]]**, de tamaño **3×2**.
- **c)** A·Aᵀ = [[5, 1], [1, 11]] (2×3 por 3×2 → **2×2**):
  fila 1 con col 1: 2·2 + 0·0 + 1·1 = 5; fila 1 con col 2: 2·1 + 0·3 + 1·(−1) = 1;
  fila 2 con col 1: 1·2 + 3·0 + (−1)·1 = 1; fila 2 con col 2: 1·1 + 3·3 + (−1)·(−1) = 11.
- **d)** **No se puede**: x es 3×1 y A es 2×3, y los números de en medio (1 y 2) no coinciden.

### M5 ★★ · Inversa y sistema de ecuaciones

Datos: A = [[2, 1], [5, 3]] y A⁻¹ = [[3, −1], [−5, 2]].

- **a)** Determinante: 2·3 − 1·5 = 6 − 5 = **1** (distinto de 0, así que hay inversa).
- **b)** A·A⁻¹ = [[2·3 + 1·(−5), 2·(−1) + 1·2], [5·3 + 3·(−5), 5·(−1) + 3·2]] = [[6 − 5, −2 + 2], [15 − 15, −5 + 6]] = **[[1, 0], [0, 1]]** ✓ (la matriz identidad, por eso A⁻¹ es de verdad la inversa).
- **c)** Con p = menú infantil y q = menú adulto: **2p + q = 4** y **5p + 3q = 11**, es decir A·x = b con b = (4, 11).
  x = A⁻¹·b = (3·4 + (−1)·11, (−5)·4 + 2·11) = (12 − 11, −20 + 22) = **(1, 2)**
  → **menú infantil 1 € y menú adulto 2 €**. Comprobación: 2·1 + 2 = 4 ✓ y 5·1 + 3·2 = 11 ✓.

### M6 ★★ · Autovectores (la idea)

Datos: A = [[2, 0], [0, 3]].

- **a)** A·(1, 0) = **(2, 0)**; A·(0, 1) = **(0, 3)**; A·(1, 1) = **(2, 3)**.
- **b)** Se estiran sin cambiar de dirección **(1, 0)** (×2) y **(0, 1)** (×3): son los **autovectores**, y **2** y **3** los autovalores. El (1, 1) → (2, 3) **cambia de dirección**, así que no es autovector.
- **c)** Querríamos conservar la **dirección en la que los datos se extienden más** (la del «balón de rugby»). Esa es la idea del **PCA**.

## Bloque B · Cálculo: derivadas y gradiente

### M7 ★ · Derivada y mínimo

Datos: f(x) = 3x² − 12x + 5.

- **a)** f'(x) = **6x − 12** (3x² → 6x; −12x → −12; el 5 da 0).
- **b)** f'(0) = 6·0 − 12 = **−12**: pendiente negativa, así que la función **baja** ahí.
- **c)** 6x − 12 = 0 → x = **2**; f(2) = 3·4 − 12·2 + 5 = 12 − 24 + 5 = **−7**. Es un mínimo porque la parábola abre hacia arriba (el 3 es positivo). El **2** dice *dónde* está y el **−7** *cuánto* vale.
- **d)** En Desmos, al dibujar f(x) = 3x^2 − 12x + 5 y la recta y = −12x + 5, la recta es tangente a la parábola en x = 0 y su pendiente (−12) coincide con la del apartado b).

### M8 ★★ · Regla de la cadena

- **a)** g(x) = (2x + 1)³: lo de fuera es el cubo (3·(2x + 1)²) y lo de dentro es 2x + 1 (derivada 2).
  g'(x) = 3(2x + 1)²·2 = **6(2x + 1)²**; g'(0) = 6·1² = **6**.
- **b)** h(x) = e^(−x²): la derivada de e^(algo) es e^(algo), multiplicada por la derivada de «algo» (−2x).
  h'(x) = **−2x·e^(−x²)**; h'(1) = −2·e^(−1) = −2/2,718 ≈ **−0,74**.
- **c)** Como una cadena de engranajes: si x hace girar a u y u hace girar a y, **los efectos se multiplican**: dy/dx = (dy/du)·(du/dx). Así se propaga el error por las capas de una red neuronal (*backpropagation*).

### M9 ★★ · Derivadas parciales y gradiente

Datos: f(x, y) = x² + 3xy + y².

- **a)** ∂f/∂x = **2x + 3y** (la y se trata como un número fijo); ∂f/∂y = **3x + 2y** (la x, como fija).
- **b)** ∇f(1, 2) = (2·1 + 3·2, 3·1 + 2·2) = **(8, 7)**.
- **c)** El gradiente apunta hacia donde la función **sube**. Para **bajar** más rápido nos movemos en sentido contrario: **(−8, −7)**.
- **d)** ∇f(0, 0) = **(0, 0)**: allí el terreno es **llano en todas las direcciones** (en este ejemplo es un punto de silla, no un mínimo).

### M10 ★★ · Descenso del gradiente con una variable

Minimizamos f(x) = x² (f'(x) = 2x) empezando en x₀ = 4, con la regla x_nuevo = x − η·f'(x).

- **a)** Con η = 0,25: x₁ = 4 − 0,25·8 = **2**; x₂ = 2 − 0,25·4 = **1**; x₃ = 1 − 0,25·2 = **0,5**.
- **b)** Con η = 0,5: x₁ = 4 − 0,5·8 = **0**: llegamos al mínimo en un solo paso (casualidad de este caso).
- **c)** Con η = 1,1: x₁ = 4 − 1,1·8 = **−4,8**; x₂ = −4,8 − 1,1·(−9,6) = **5,76**. Salta de un lado a otro y cada vez se aleja más: **diverge**.
- **d)** Si el paso es **demasiado pequeño**, vamos en la dirección correcta pero **tardamos muchísimo** en llegar. Si es **demasiado grande**, nos pasamos del fondo, **vamos de un lado a otro** y podemos **alejarnos** (divergir). El tamaño del paso hay que elegirlo con cuidado.
- **e)** En Desmos, sobre la parábola y = x², se dibujan los puntos (4, 16), (2, 4), (1, 1) y (0,5; 0,25): bajan hacia el fondo con saltos cada vez más cortos.

### M11 ★★★ · Función de coste y un paso de descenso

Tres reservas (noches, precio en cientos de €): (1, 2), (2, 4), (3, 6). Modelo ŷ = w·x.

- **a)** Con w = 1 las predicciones son (1, 2, 3); los errores ŷ − y son **(−1, −2, −3)**; sus cuadrados, 1, 4 y 9.
  J(w) = (1/3)(1 + 4 + 9) = 14/3 ≈ **4,67**.
- **b)** dJ/dw = (2/3)·[(−1)·1 + (−2)·2 + (−3)·3] = (2/3)·(−14) = −28/3 ≈ **−9,33**. Es negativa: subir w hace bajar el coste.
- **c)** w_nuevo = 1 − 0,05·(−9,33) = 1 + 0,4667 ≈ **1,467**.
- **d)** Predicciones con w = 1,467: (1,47; 2,93; 4,40). Errores: −0,53; −1,07; −1,60. Cuadrados: 0,28 + 1,14 + 2,56 = 3,98; J ≈ 3,98 ÷ 3 ≈ **1,33**: ha bajado desde 4,67. El valor que haría J = 0 es **w = 2**, porque los datos cumplen y = 2x.
- **e)** En Desmos, J(w) = (1/3)[(w − 2)² + (2w − 4)² + (3w − 6)²] es una parábola con el fondo en w = 2; w = 1 y w = 1,467 están a la izquierda y el segundo, más cerca.

### M12 ★★★ · Explorar una función con Desmos/GeoGebra

Datos: f(x) = x³ − 3x.

- **a)** f'(x) = **3x² − 3**; f'(x) = 0 → x² = 1 → **x = −1 y x = 1**.
- **b)** Alrededor de x = −1, f' pasa de positiva (x = −2: f' = 9) a negativa (x = 0: f' = −3): sube y baja, es un **máximo local**, f(−1) = **2**. Alrededor de x = 1, f' pasa de negativa a positiva (f'(2) = 9): baja y sube, es un **mínimo local**, f(1) = **−2**.
- **c)** f(2) = 8 − 6 = **2** y f'(2) = 9; la tangente es y − 2 = 9(x − 2) → **y = 9x − 16**.
- **d)** El descenso del gradiente solo asegura un **mínimo local** y depende de dónde se empiece: desde x = 2 y desde x = −0,5 se cae en el valle de **x = 1**; desde x = −2 (f' = 9, positiva) se mueve hacia la izquierda y la función **baja sin parar**: por ese lado **no hay mínimo**. Es una de las razones por las que se prueban varios puntos de partida.

---

## Rúbrica de autoevaluación

- [x] Sé calcular un producto escalar y explicar qué mide
- [x] Sé multiplicar matrices y comprobar sus dimensiones
- [x] Sé derivar funciones sencillas y usar la regla de la cadena
- [x] Sé calcular un gradiente y decir hacia dónde «baja» la función
- [x] Sé aplicar el descenso del gradiente a mano y explicar el efecto del paso
- [x] He usado Desmos o GeoGebra para comprobar al menos dos resultados
