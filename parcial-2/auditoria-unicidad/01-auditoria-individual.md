# Auditoría académica individual de unicidad de respuesta (`P01`–`P53`)

> **Objeto de la auditoría:** verificar si cada una de las **46 preguntas oficiales** integradas en `parcial-2/practica/index.html` posee exactamente una respuesta defendible según el temario del profesor (`Apuntes Tema 3.pdf`), y revisar si las **7 preguntas excluidas** (`P07`, `P11`, `P15`, `P21`, `P33`, `P41`, `P42`) lo fueron adecuadamente (sin reincorporarlas).  
> **Jerarquía de fuentes:** (1) `Apuntes Tema 3.pdf` (Parte II, Capítulos 6–10, páginas impresas 123–223 / páginas PDF 1–101; $\text{p. impresa} = \text{p. PDF} + 122$), (2) `parcial-2/analisis-examen-oficial/01-transcripcion-examen.md`, (3) `parcial-2/analisis-examen-oficial/02-solucionario-razonado.md` (sometido a revisión crítica), (4) apuntes Markdown previos solo como apoyo secundario.  
> **Categorías obligatorias:** `UNICIDAD_CONFIRMADA`, `UNICIDAD_CONDICIONADA`, `POSIBLE_RESPUESTA_MULTIPLE`, `ENUNCIADO_AMBIGUO`, `CLAVE_INCORRECTA`, `NO_VERIFICABLE`.

---

## P01

- **Página en `Parcial_2oh.pdf`:** p. 1
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10 (*Métodos de Penalización y de Punto Interior*), Introducción, p. 207 (PDF p. 85); Sección 10.3 (*Métodos de punto interior*), pp. 213–214 (PDF pp. 91–92).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> En los métodos de Punto Interior, ¿qué papel juega la función de barrera?
>
> a.Garantizar que las soluciones no salgan del espacio factible.
> b.Penalizar las restricciones lineales del problema.
> c.Simplificar la función objetivo para problemas no lineales.
> d.Forzar las soluciones a moverse hacia los bordes del espacio factible.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 207 (PDF p. 85) se indica que los métodos de punto interior o de barrera «añaden un término que impide salir de la región factible. Las soluciones se acercan al óptimo desde dentro». En la p. 213 (PDF p. 91) se precisa que la función barrera $p_{\text{barrier}}(\mathbf{x})$ es continua en el interior de la región factible y tiende a infinito cuando $\mathbf{x}$ se acerca a la frontera de alguna restricción, de modo que «en lugar de castigar los puntos infactibles, impiden que la búsqueda salga de la región factible». En la p. 214 (PDF p. 92) se añade que todos los iterados son estrictamente factibles y que la búsqueda sin restricciones debe controlar el paso para no cruzar la barrera.
- **Interpretación del auditor:** Al divergir $p_{\text{barrier}}(\mathbf{x})\to+\infty$ cuando $g_j(\mathbf{x})\to 0^-$, cualquier minimizador de $f(\mathbf{x})+\frac{1}{\rho}p_{\text{barrier}}(\mathbf{x})$ (con paso controlado desde un punto inicial estrictamente factible) queda retenido dentro del espacio factible.

### Análisis de las cuatro alternativas

- **a) (`Garantizar que las soluciones no salgan del espacio factible.`) — Opción marcada actualmente (`a`), correcta:**
  - Reproduce directamente el papel explícito descrito en las pp. 207 y 213–214: impedir que los iterados abandonen la región factible.
- **b) (`Penalizar las restricciones lineales del problema.`) — Falsa según el temario:**
  - *Qué afirma:* que la barrera actúa penalizando exclusivamente restricciones lineales.
  - *Qué dice el temario:* penalizar violaciones en el exterior corresponde a los *métodos de penalización* (Sec. 10.1, p. 208 / PDF p. 86), no a los de barrera («en lugar de castigar los puntos infactibles», p. 213); además, punto interior se aplica principalmente a problemas no lineales y lineales con desigualdades (pp. 213, 217–218).
  - *Posible condición de validez:* ninguna tal como está redactada.
- **c) (`Simplificar la función objetivo para problemas no lineales.`) — Falsa según el temario:**
  - *Qué afirma:* que la función de barrera simplifica algebraicamente $f(\mathbf{x})$.
  - *Qué dice el temario:* la ec. (10.5) (p. 214 / PDF p. 92) suma $\frac{1}{\rho}p_{\text{barrier}}(\mathbf{x})$ a $f(\mathbf{x})$, añadiendo singularidad logarítmica o inversa en la frontera y haciendo el problema compuesto más no lineal, no más simple (si bien elimina explícitamente las desigualdades pasándolas al objetivo).
  - *Posible condición de validez:* ninguna; eliminar restricciones no es simplificar $f(\mathbf{x})$.
- **d) (`Forzar las soluciones a moverse hacia los bordes del espacio factible.`) — Falsa según el temario:**
  - *Qué afirma:* que la barrera empuja los iterados hacia la frontera.
  - *Qué dice el temario:* ocurre lo opuesto: «Para valores pequeños de $\rho$, la barrera mantiene la solución alejada de la frontera» (p. 214 / PDF p. 92), y solo al aumentar $\rho\to\infty$ su influencia disminuye para permitir que $f$ acerque la solución al óptimo si este está en el borde.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`). Ninguna otra opción es defendible.
- **Suficiencia del enunciado:** Sí; resuelve la pregunta directamente sin introducir supuestos omitidos.

---

## P02

- **Página en `Parcial_2oh.pdf`:** p. 1
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6 (*Introducción a la Optimización con Restricciones*), Sección 6.4.1 (*Restricciones de tipo intervalo*), ecuaciones (6.3) y (6.4), p. 130 (PDF p. 8).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> Si en un problema de optimización hay una restricción de intervalo de la forma -8 ≤ x ≤ 4, ¿cuál de las siguientes transformaciones se podría utilizar para eliminarla?
>
> a.x = -8 + 12 z.
> b.x = -8 + 12 cos(θ).
> c.x = -2 + 12 z/(1 + z2).
> d.x = 12/(1 + ez).

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 130 (PDF p. 8), para $a \le x \le b$ (ec. 6.2), la transformación racional (ec. 6.3) es $x = t_{a,b}(\hat{x}) = \frac{b+a}{2} + \frac{b-a}{2}\frac{2\hat{x}}{1+\hat{x}^2}$, cuya imagen es el intervalo cerrado $[a,b]$ (alcanza $a$ en $\hat{x}=-1$ y $b$ en $\hat{x}=1$). La transformación sigmoide (ec. 6.4) es $x = s_{a,b}(\hat{x}) = a + \frac{b-a}{1+e^{-\hat{x}}}$, cuya imagen es $(a,b)$.
- **Interpretación del auditor:** Para $a=-8$ y $b=4$, se tiene $\frac{b+a}{2} = \frac{-4}{2} = -2$ y $\frac{b-a}{2}\cdot 2 = b-a = 12$, resultando $x = -2 + \frac{12z}{1+z^2}$. En `Parcial_2oh.pdf`, los superíndices se perdieron tipográficamente en `1 + z2` (opción `c.`) y `1 + ez` (opción `d.`).

### Análisis de las cuatro alternativas

- **c) (`x = -2 + 12 z/(1 + z2).`) — Opción marcada actualmente (`c`), correcta bajo lectura tipográfica $z^2$:**
  - Corresponde exactamente a la ecuación (6.3) de la p. 130 con $a=-8, b=4$ siempre que `z2` se interprete como $z^2$ (si se leyera literalmente como $2z$ o como una segunda variable $z_2$, sería incorrecta porque $\frac{12z}{1+2z}$ no está acotada en $[-1,1]$).
- **a) (`x = -8 + 12 z.`) — Falsa según el temario:**
  - *Qué afirma:* una transformación lineal afín de $z\in\mathbb{R}$.
  - *Qué dice el temario:* la transformación debe tener por imagen $[a,b]$ para todo $z\in\mathbb{R}$ (p. 130).
  - *Por qué es incorrecta:* su imagen para $z\in\mathbb{R}$ es $\mathbb{R}$, no $[-8,4]$.
  - *Posible condición de validez:* solo cubriría $[-8,4]$ si se impusiera $0\le z\le 1$, con lo que no eliminaría la restricción de intervalo.
- **b) (`x = -8 + 12 cos(θ).`) — Falsa según el temario:**
  - *Qué afirma:* una parametrización trigonométrica mediante $\cos(\theta)\in[-1,1]$.
  - *Qué dice el temario:* la imagen debe coincidir con $[a,b]=[-8,4]$.
  - *Por qué es incorrecta:* cuando $\cos(\theta)=-1$ da $x=-20 < -8$, por lo que su imagen es $[-20,4]$ y viola la cota inferior.
  - *Posible condición de validez:* ninguna para $\theta\in\mathbb{R}$ (necesitaría $x = -2 + 6\cos(\theta)$ o $-8+12\cos^2(\theta)$).
- **d) (`x = 12/(1 + ez).`) — Falsa según el temario:**
  - *Qué afirma:* una sigmoide escalada sin traslación ($a=0$).
  - *Qué dice el temario:* la ec. (6.4) (p. 130) suma el extremo inferior $a$: $x = a + \frac{b-a}{1+e^{-\hat{x}}}$.
  - *Por qué es incorrecta:* leyendo `ez` como $e^z$, su imagen es $(0,12)$, que se sale de $[-8,4]$ por arriba y no cubre $[-8,0]$ (olvidó sumar $a=-8$; incluso con signos invertidos sigue fuera de $[-8,4]$).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c`, bajo la lectura obligada `z2` $\equiv z^2$).
- **Suficiencia del enunciado:** Requiere asumir la corrección tipográfica `z2` $\to z^2$ (condicionada, aunque inequívoca frente a los otros distractores).

---

## P03

- **Página en `Parcial_2oh.pdf`:** p. 1
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.4 (*Transformaciones para eliminar restricciones*), p. 129 (PDF p. 7), Sección 6.4.2 (*Sustitución directa*) y Ejemplo 6.3, pp. 132–133 (PDF pp. 10–11); Capítulo 10, Sección 10.4 (*Resumen*), p. 217 (PDF p. 95).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> Si deseamos encontrar el mínimo de la función f(x, y) = x2 + y2, sujeta a la restricción x + y = 10, ¿cuál de los siguientes métodos es el más sencillo de aplicar?
>
> a. Despejamos y = 10 - x, sustituimos en f(x, y) y resolvemos como si fuera un problema univariable.
> b.El método Simplex, ya que al tratarse de una restricción lineal encontraría una solución en muy pocas iteraciones.
> c.El método de los multiplicadores de Lagrange, ya que es un problema no lineal con restricciones de igualdad.
> d.El método de punto interior, ya que solo necesita una barrera para eliminar la restricción.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 129 (PDF p. 7) se sitúa la sustitución de restricciones entre «las técnicas más sencillas» (p. 125). En la Sec. 6.4.2 (p. 132 / PDF p. 10) se muestra el despeje directo en una igualdad lineal, reduciendo el problema a $n-1$ variables sin restricciones, y en el Ejemplo 6.3 (p. 133 / PDF p. 11) se aplica exactamente a una función cuadrática con una restricción lineal de suma. En la Sec. 10.4 (p. 217 / PDF p. 95) se reitera que la sustitución directa y las transformaciones «Son las más sencillas, pero solo se aplican en casos particulares».
- **Interpretación del auditor:** En `Parcial_2oh.pdf`, `x2 + y2` perdió los superíndices ($x^2+y^2$). Con $y=10-x$, $F(x)=x^2+(10-x)^2$ da un problema convexo de una sola variable cuya derivada $4x-20=0$ resuelve $(5,5)$ en una línea. Por otro lado, los multiplicadores de Lagrange (`c.`) *también resuelven* el problema correctamente, pero formando un sistema $3\times 3$ con $\lambda$, por lo que la unicidad depende tanto de leer $x^2+y^2$ como del criterio comparativo «el más sencillo de aplicar».

### Análisis de las cuatro alternativas

- **a) (`Despejamos y = 10 - x, sustituimos en f(x, y) y resolvemos como si fuera un problema univariable.`) — Opción marcada actualmente (`a`), correcta:**
  - Respaldada explícitamente por la Sec. 6.4.2, Ejemplo 6.3 (pp. 132–133) y Sec. 10.4 (p. 217) como la técnica más sencilla cuando puede despejarse explícitamente una variable.
- **b) (`El método Simplex, ya que al tratarse de una restricción lineal encontraría una solución en muy pocas iteraciones.`) — Falsa según el temario:**
  - *Qué afirma:* que puede resolverse con el método Simplex.
  - *Qué dice el temario:* en la p. 128 (PDF p. 6) y la p. 160 (PDF p. 38), el Simplex exige que *tanto la función objetivo como todas las restricciones* sean lineales.
  - *Por qué es incorrecta:* $f(x,y)=x^2+y^2$ es cuadrática (no lineal). *(Nota del auditor: incluso si alguien leyera literalmente la errata tipográfica como $2x+2y$, seguiría teniendo $\min (2x+2y)$ sujeto a $x+y=10$ sin no negatividad, constante $=20$ y no justificaría el Simplex como método más sencillo.)*
- **c) (`El método de los multiplicadores de Lagrange, ya que es un problema no lineal con restricciones de igualdad.`) — Parcialmente cierta, pero no responde al criterio comparativo del enunciado:**
  - *Qué afirma:* que Lagrange es aplicable al ser un problema no lineal con igualdad.
  - *Qué dice el temario:* efectivamente resuelve el problema (Cap. 7, Sec. 7.1, p. 141), introduciendo un multiplicador $\lambda$ y formando un sistema de $3$ ecuaciones con $3$ incógnitas.
  - *Por qué es incorrecta respecto al enunciado:* aunque es un método válido, es más laborioso que despejar $y=10-x$ y resolver una derivada en 1D, que los apuntes califican reiteradamente como la técnica «más sencilla» (pp. 125, 132, 217).
  - *Posible condición de validez:* sería correcta si la pregunta pidiera «un método válido» en vez del «más sencillo».
- **d) (`El método de punto interior, ya que solo necesita una barrera para eliminar la restricción.`) — Falsa según el temario:**
  - *Qué afirma:* que punto interior elimina la restricción de igualdad con una barrera.
  - *Qué dice el temario:* la p. 214 (PDF p. 92) afirma literalmente que punto interior con barrera «no puede tratar directamente restricciones de igualdad».
  - *Posible condición de validez:* ninguna tal como está redactada.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`, bajo lectura $x^2+y^2$ y el criterio «más sencillo» frente a `c` que es más pesada).
- **Suficiencia del enunciado:** Condicionada a corregir visualmente la errata `x2 + y2` $\to x^2+y^2$ y a evaluar objetivamente la sencillez relativa de 1D vs Lagrange.

---

## P04

- **Página en `Parcial_2oh.pdf`:** p. 1
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9 (*Programación Entera*), Sección 9.1 (*Formulación*), p. 188 (PDF p. 66); Sección 9.3, Ejemplo 9.3, p. 192 (PDF p. 70); Notas, p. 205 (PDF p. 83).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> En un problema de programación entera resuelto mediante Ramificación y Acotación, ¿por qué la solución óptima de la relajación lineal proporciona una cota del valor óptimo del problema entero?
>
> a.Porque la relajación lineal elimina soluciones factibles del problema entero y reduce el espacio de búsqueda.
> b.Porque la relajación lineal amplía la región factible al permitir valores continuos en variables enteras, por lo que su óptimo no puede ser peor que el óptimo entero en un problema de maximización.
> c.Porque ambas formulaciones tienen necesariamente la misma solución óptima.
> d.Porque la relajación lineal garantiza que todas las variables enteras adopten valores enteros en alguna iteración del Simplex.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 188 (PDF p. 66) se define la relajación lineal como el problema que se obtiene al eliminar la condición de integralidad: «Como su región factible contiene a la del problema entero, su valor óptimo es una cota: en un problema de minimización, $z_{\text{relajado}}\le z_{\text{entero}}$». En la p. 192 (PDF p. 70, Ejemplo 9.3) se añade para maximización: «Al tratarse de una maximización, las cotas funcionan al revés: el valor de cada relajación es una cota superior del valor entero en esa rama».
- **Interpretación del auditor:** Como $\mathcal{X}_{\text{entero}}\subseteq \mathcal{X}_{\text{relajado}}$, optimizar sobre un conjunto mayor no puede dar un resultado peor ($\max_{\mathcal{X}_{\text{rel}}} f \ge \max_{\mathcal{X}_{\text{ent}}} f$), lo que coincide exactamente con `b.`.

### Análisis de las cuatro alternativas

- **b) (`Porque la relajación lineal amplía la región factible al permitir valores continuos en variables enteras, por lo que su óptimo no puede ser peor que el óptimo entero en un problema de maximización.`) — Opción marcada actualmente (`b`), correcta:**
  - Explica con total precisión la inclusión de regiones factibles y acota explícitamente su ejemplificación final al caso de maximización (evitando la ambigüedad min/max).
- **a) (`Porque la relajación lineal elimina soluciones factibles del problema entero y reduce el espacio de búsqueda.`) — Falsa según el temario:**
  - *Qué afirma:* que relajar reduce el conjunto factible.
  - *Qué dice el temario:* eliminar la restricción $\mathbf{x}\in\mathbb{Z}^n$ *amplía* la región factible para contener a todos los puntos enteros más los continuos intermedios (p. 188).
  - *Posible condición de validez:* ninguna; es justamente al revés.
- **c) (`Porque ambas formulaciones tienen necesariamente la misma solución óptima.`) — Falsa según el temario:**
  - *Qué afirma:* que el óptimo continuo y el entero coinciden siempre («necesariamente»).
  - *Qué dice el temario:* los Ejemplos 9.1, 9.2 y 9.3 (pp. 188–193 / PDF pp. 66–71) muestran explícitamente lo contrario: el óptimo relajado suele ser fraccionario y estrictamente mejor que el entero.
  - *Posible condición de validez:* solo ocurre sin «necesariamente» en problemas especiales (e.g. matriz totalmente unimodular y $\mathbf{b}$ entero, p. 205, o cuando por azar el óptimo relajado resulta entero).
- **d) (`Porque la relajación lineal garantiza que todas las variables enteras adopten valores enteros en alguna iteración del Simplex.`) — Falsa según el temario:**
  - *Qué afirma:* que el Simplex alcanza valores enteros en todas las variables enteras en algún vértice de su recorrido.
  - *Qué dice el temario:* el Simplex solo visita vértices de la relajación lineal; aunque el vértice inicial $\mathbf{x}=\mathbf{0}$ pueda ser entero en forma estándar con $\mathbf{b}\ge\mathbf{0}$, en general los vértices óptimos de la relajación tienen coordenadas fraccionarias (Ej. 9.2 p. 189, Ej. 9.3 p. 192) y el Simplex no garantiza alcanzar ningún vértice entero óptimo ni explicar por qué la relajación da una cota.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`).
- **Suficiencia del enunciado:** Sí; `b.` explicita el caso de maximización y no requiere supuestos ocultos.

---

## P05

- **Página en `Parcial_2oh.pdf`:** p. 1
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8 (*Programación Lineal*), Sección 8.2, p. 162 (PDF p. 40); Sección 8.4 (*El método Simplex*), pp. 166–168 (PDF pp. 44–46); Sección 8.4.5 (*Degeneración*), p. 173 (PDF p. 51).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Cómo se mueve el método Simplex de una solución básica factible a otra?
>
> a.Siguiendo la dirección de máximo descenso de la función objetivo.
> b.Resolviendo un sistema de ecuaciones lineales.
> c.Utilizando un método de gradiente conjugado.
> d.Realizando una búsqueda a lo largo de una arista del poliedro formado por las restricciones.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 166 (PDF p. 44) se afirma que el Simplex «recorre los vértices de la región factible, pasando en cada iteración a un vértice vecino que mejora (o, al menos, no empeora) la función objetivo» y que los vértices vecinos «son los que comparten todas las variables básicas salvo una». En la p. 168 (PDF p. 46) se introduce $x_q = t \ge 0$ con las básicas variando como $x_i = y_{i0}-y_{iq}t$ hasta que la primera con $y_{iq}>0$ se anula. En la p. 173 (PDF p. 51) se advierte del caso de *degeneración*: «si alguna variable básica vale cero ($b_p=0$), el pivoteo cambia la base sin moverse de vértice ni mejorar la función objetivo».
- **Interpretación del auditor:** Incrementar una sola variable no básica $t\ge 0$ manteniendo nulas las otras $n-m-1$ variables no básicas parametriza un segmento rectilíneo entre dos vértices adyacentes, es decir, geométricamente una arista del poliedro factible. No obstante, el vocabulario literal en la Sec. 8.4 es «vértices vecinos» / «pivoteo», no «búsqueda a lo largo de una arista», y en vértices degenerados la longitud del desplazamiento por la arista puede ser nula ($t=0$).

### Análisis de las cuatro alternativas

- **d) (`Realizando una búsqueda a lo largo de una arista del poliedro formado por las restricciones.`) — Opción marcada actualmente (`d`), correcta bajo interpretación geométrica no degenerada:**
  - Describe la geometría estándar de un paso de pivoteo del Simplex cuando $b_p>0$ (paso a un vértice vecino a lo largo de la arista definida por $x_q=t\ge 0$, p. 168), con la salvedad de que en bases degeneradas ($b_p=0$, p. 173) cambia la base permaneciendo en el mismo vértice.
- **a) (`Siguiendo la dirección de máximo descenso de la función objetivo.`) — Falsa según el temario:**
  - *Qué afirma:* que se mueve en dirección $-\nabla f = -\mathbf{c}$.
  - *Qué dice el temario:* el Simplex se restringe a vértices vecinos mediante la regla del coste reducido (p. 168), no camina por el interior ni proyecta $-\mathbf{c}$.
  - *Posible condición de validez:* ninguna en el método Simplex.
- **b) (`Resolviendo un sistema de ecuaciones lineales.`) — Parcialmente cierta como herramienta auxiliar, pero insuficiente y no responde al desplazamiento:**
  - *Qué afirma:* que el movimiento se realiza resolviendo un sistema de ecuaciones lineales.
  - *Qué dice el temario:* en la p. 166 se escribe $\mathbf{A}_{\mathcal{B}}\mathbf{x}_{\mathcal{B}}=\mathbf{b}$ para obtener las coordenadas del punto asociado a *una* base dada, y en las pp. 167–168 el paso de una solución básica a la siguiente se efectúa por eliminación de Gauss-Jordan (pivoteo) tras escoger la variable entrante ($c_q<0$) y la saliente ($\min b_i/a_{iq}$).
  - *Por qué es incorrecta:* resolver un sistema lineal calcula *un* vértice fijada una base, pero no explica *cómo se transita* ni cómo se selecciona el vértice vecino (una transición arbitraria de bases requeriría saber qué variable entra y cuál sale con razón mínima para conservar factibilidad y mejora). *(Matiz: es cierto que la nueva SBF también satisface su propio sistema lineal, pero la opción omite el mecanismo de movimiento por aristas/pivoteo.)*
- **c) (`Utilizando un método de gradiente conjugado.`) — Falsa según el temario:**
  - *Qué afirma:* uso de gradiente conjugado.
  - *Qué dice el temario:* el gradiente conjugado pertenece a optimización sin restricciones (Parte I), ajeno al Simplex de programación lineal (Cap. 8).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`, bajo lectura geométrica no degenerada y frente a `b` que solo describe el cálculo estático de una base).
- **Suficiencia del enunciado:** Condicionada a asumir el paso no degenerado (en degeneración el pivoteo cambia de base sin desplazarse por la arista) y aceptar «arista» como equivalente geométrico de «vértice vecino».

---

## P06

- **Página en `Parcial_2oh.pdf`:** p. 2 *(duplicada literalmente en la misma p. 2 como `P07`, excluida)*
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Definición 6.1 (*Región factible*), p. 126 (PDF p. 4); Capítulo 9 (*Programación Entera*), Introducción, p. 187 (PDF p. 65) y Sección 9.1 (*Formulación*), p. 188 (PDF p. 66).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cómo se determina si una solución es factible en programación entera? Selecciona la respuesta más adecuada:
>
> a.Todas las otras respuestas son correctas.
> b.Si minimiza el valor de la función objetivo y ésta posee coeficientes enteros.
> c.Si cumple con las restricciones lineales y no lineales aunque algunas variables sean continuas y otras enteras.
> d.Si satisface todas las restricciones y las variables son enteras.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la Definición 6.1 (p. 126 / PDF p. 4), un punto es factible si cumple todas las restricciones del problema. En el Capítulo 9 (p. 187 / PDF p. 65) se define expresamente la taxonomía del profesor: «Programación entera: **todas las variables son enteras**», separándola de forma explícita de «Programación lineal entera mixta (PLEM): unas variables son enteras y otras, reales». En la p. 188 (PDF p. 66) se formaliza $\mathbf{x}\in\mathbb{Z}^n$ para programación entera pura (frente a $\mathbf{x}_{\mathcal{D}}\in\mathbb{Z}^{|\mathcal{D}|}, \mathbf{x}_{\mathcal{C}}\in\mathbb{R}^{|\mathcal{C}|}$ en el problema mixto).
- **Interpretación del auditor:** Revisando expresamente la opción `a.` («Todas las otras respuestas son correctas»): basta comprobar que `b.` y `c.` son falsas según los apuntes para refutar inequívocamente `a.` y confirmar la unicidad de `d.`.

### Análisis de las cuatro alternativas

- **d) (`Si satisface todas las restricciones y las variables son enteras.`) — Opción marcada actualmente (`d`), correcta:**
  - Exige conjuntamente las dos condiciones necesarias y suficientes de factibilidad en programación entera pura: pertenencia a todas las restricciones (Def. 6.1, p. 126) e integralidad de todas las variables (pp. 187–188).
- **a) (`Todas las otras respuestas son correctas.`) — Falsa según el temario:**
  - *Qué afirma:* que `b.`, `c.` y `d.` son simultáneamente correctas.
  - *Por qué es incorrecta:* `b.` es doblemente falsa y `c.` confunde programación entera pura con programación entera mixta. No hay ninguna ambigüedad a favor de `a.`.
- **b) (`Si minimiza el valor de la función objetivo y ésta posee coeficientes enteros.`) — Falsa según el temario:**
  - *Qué afirma:* vincula factibilidad con optimalidad (minimizar) y con la integralidad de los coeficientes de la función objetivo.
  - *Qué dice el temario:* la factibilidad es previa e independiente de optimizar la función objetivo (p. 126), y la función objetivo puede tener coeficientes reales no enteros (por ejemplo, $\max x_1 + 0{,}64x_2$ en el Ejemplo 9.2, p. 189 / PDF p. 67).
  - *Posible condición de validez:* ninguna.
- **c) (`Si cumple con las restricciones lineales y no lineales aunque algunas variables sean continuas y otras enteras.`) — Falsa según el temario:**
  - *Qué afirma:* que es factible en programación entera aunque haya variables continuas mezcladas con enteras.
  - *Qué dice el temario:* la p. 187 y la p. 188 distinguen expresamente *Programación entera* (todas las variables enteras, $\mathbf{x}\in\mathbb{Z}^n$) de *Programación entera mixta* ($\mathbf{x}_{\mathcal{D}}\in\mathbb{Z}^{|\mathcal{D}|}, \mathbf{x}_{\mathcal{C}}\in\mathbb{R}^{|\mathcal{C}|}$).
  - *Posible condición de validez:* solo aplicaría si el enunciado preguntara por *programación entera mixta* (PLEM/MINLP), pero el enunciado dice explícitamente «programación entera» y en el temario `d.` define exactamente ese caso frente a `c.`.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`). `a.`, `b.` y `c.` quedan completamente descartadas.
- **Suficiencia del enunciado:** Sí; la distinción expresa del Cap. 9 entre programación entera y entera mixta resuelve `c.` (y con ello `a.`) sin supuestos adicionales.

---

## P08

- **Página en `Parcial_2oh.pdf`:** p. 2
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1 (*Métodos de penalización*), ecuaciones (10.1)–(10.2), p. 208 (PDF p. 86).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Cómo se incorpora una restricción a la función objetivo en un método de Penalización?
>
> a.Restando un término de penalización que es negativo cuando la restricción se viola.
> b.Multiplicando la función objetivo por un factor de penalización.
> c.Añadiendo un término de penalización que es positivo cuando la restricción se viola.
> d.Añadiendo una restricción adicional al problema.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 208 (PDF p. 86) se define el método en forma de minimización: «sustituir el término infinito por una función de penalización $p(\mathbf{x})$, que se anula en los puntos factibles y es positiva en los infactibles, multiplicada por un parámetro $\rho > 0$: $\min_{\mathbf{x}} f(\mathbf{x}) + \rho p(\mathbf{x})$» (ec. 10.1). Las dos funciones concretas dadas en esa página ($p_{\text{count}}$ y $p_{\text{quadratic}}$, ec. 10.2) son $\ge 0$, nulas en factibles y estrictamente positivas al violar restricciones.
- **Interpretación del auditor:** Aunque en la práctica docente se asume minimización estándar (forma 6.1, p. 126) y penalización no negativa $p(\mathbf{x})\ge 0$, el enunciado omite explicitar que el problema es de minimización y que la función de penalización sigue la convención $p\ge 0$: algebraicamente, restar un término negativo ($- (-q)$ con $q>0$) produciría exactamente el mismo efecto en minimización, y en maximización directa habría que restar un término positivo.

### Análisis de las cuatro alternativas

- **c) (`Añadiendo un término de penalización que es positivo cuando la restricción se viola.`) — Opción marcada actualmente (`c`), correcta bajo la convención de minimización del curso:**
  - Coincide literalmente con la ecuación (10.1) y la definición explícita de $p(\mathbf{x})$ en la p. 208 (para problemas en forma estándar de minimización).
- **a) (`Restando un término de penalización que es negativo cuando la restricción se viola.`) — Cierta algebraicamente bajo otra convención, pero contraria a la convención explícita del temario:**
  - *Qué afirma:* restar una cantidad negativa cuando se viola la restricción.
  - *Qué dice el temario:* los apuntes definen $p(\mathbf{x}) > 0$ en puntos infactibles y la **suman** a $f(\mathbf{x})$ con $\rho>0$ (ec. 10.1–10.2, p. 208), nunca como una penalización negativa que se resta.
  - *Por qué es incorrecta según el temario / posible condición de validez:* en minimización, restar un término negativo ($f - (-r) = f+r$) equivale numéricamente a sumar un positivo, pero contradice la definición del temario donde la función de penalización es no negativa ($p\ge 0$) y el término se *añade* (o se resta una cantidad positiva en maximización directa).
- **b) (`Multiplicando la función objetivo por un factor de penalización.`) — Falsa según el temario:**
  - *Qué afirma:* penalización multiplicativa sobre $f(\mathbf{x})$.
  - *Qué dice el temario:* las penalizaciones estudiadas (ec. 10.1, p. 208; p. 210) son *aditivas*, nunca multiplicativas (si $f(\mathbf{x})<0$, multiplicar por un factor $>1$ incluso premiaría la infactibilidad en minimización).
  - *Posible condición de validez:* ninguna en el método estándar de los apuntes.
- **d) (`Añadiendo una restricción adicional al problema.`) — Falsa según el temario:**
  - *Qué afirma:* agregar nuevas restricciones.
  - *Qué dice el temario:* el método transforma el problema con restricciones en una secuencia de problemas **sin restricciones** (pp. 207–208, 218).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c` bajo la convención explícita $p(\mathbf{x})\ge 0$ y minimización de los apuntes; `a` es algebraicamente equivalente si se llamara «penalización» a una función negativa).
- **Suficiencia del enunciado:** Condicionada a asumir la forma estándar de minimización (p. 126) y la convención $p(\mathbf{x})\ge 0$ (p. 208).

---

## P09

- **Página en `Parcial_2oh.pdf`:** p. 2
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3 (*Métodos de punto interior*), pp. 213–215 (PDF pp. 91–93).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Por qué se utilizan funciones logarítmicas como barreras en los métodos de Punto Interior?
>
> a.Porque no penalizan soluciones fuera del espacio factible.
> b.Porque simplifican la implementación numérica del método.
> c.Porque tienen una derivada sencilla de calcular.
> d.Porque crecen rápidamente cerca de los bordes de la región factible, evitando violaciones de restricciones.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 213 (PDF p. 91) se establecen las dos propiedades que debe cumplir toda función barrera (entre ellas la logarítmica $p_{\text{barrier}}(\mathbf{x})=-\sum_{j=1}^m \log(-g_j(\mathbf{x}))$): «1. Es continua en el interior de la región factible. 2. Tiende a infinito cuando $\mathbf{x}$ se acerca a la frontera de alguna restricción». En la p. 214 (PDF p. 92) se añade: «cuando $g_j(\mathbf{x})\to 0^-$, ambas barreras tienden a $+\infty$. La barrera logarítmica es la más utilizada, por sus buenas propiedades teóricas y numéricas», impidiendo que la búsqueda salga de la región factible.
- **Interpretación del auditor:** Aunque la divergencia en el borde también la comparte la barrera inversa, es exactamente el mecanismo por el que las funciones logarítmicas actúan *como barreras*. La derivada sencilla (`c.`) es una característica aritmética secundaria que ni justifica el papel de barrera ni aparece invocada en el texto docente.

### Análisis de las cuatro alternativas

- **d) (`Porque crecen rápidamente cerca de los bordes de la región factible, evitando violaciones de restricciones.`) — Opción marcada actualmente (`d`), correcta:**
  - Explica el mecanismo definitorio de una función barrera logarítmica en las pp. 213–214 (`-\log(-g_j(\mathbf{x})) \to +\infty` cuando `g_j(\mathbf{x}) \to 0^-`).
- **a) (`Porque no penalizan soluciones fuera del espacio factible.`) — Falsa según el temario:**
  - *Qué afirma:* que en puntos infactibles no existe penalización/castigo.
  - *Qué dice el temario:* fuera de la región factible $p_{\text{barrier}}(\mathbf{x})$ vale $\infty$ por definición (p. 213) y el logaritmo real ni siquiera está definido para argumento negativo (p. 214).
  - *Posible condición de validez:* ninguna.
- **b) (`Porque simplifican la implementación numérica del método.`) — Falsa según el temario:**
  - *Qué afirma:* que facilitan la programación numérica.
  - *Qué dice el temario:* aunque la p. 214 alude a «buenas propiedades teóricas y numéricas» (en alusión a la complejidad polinómica con Newton/primal-dual de la Sec. 10.3.1, p. 216 y p. 222), la propia p. 214 advierte que exigen un punto inicial estrictamente factible («a veces no es fácil de encontrar») y control especial de la longitud de paso en búsqueda en línea para no evaluar el logaritmo fuera de la región donde no está definido. Además, comparativamente la implementación de la barrera logarítmica no es «más simple» que la penalización cuadrática.
  - *Posible condición de validez:* sería defendible solo si se leyera como alusión vaga a las «buenas propiedades numéricas» de p. 214, pero no responde al porqué de su funcionamiento *como barrera* y contradice las dificultades de implementación de la propia p. 214.
- **c) (`Porque tienen una derivada sencilla de calcular.`) — Parcialmente cierta, pero no responde al enunciado:**
  - *Qué afirma:* que su derivada es fácil de calcular.
  - *Qué dice el temario:* efectivamente $\frac{d}{dx}(-\log(-g_j)) = -g'_j/g_j$ es algebraicamente sencilla, aunque los apuntes ni siquiera mencionan ese motivo en la Sec. 10.3.
  - *Por qué es incorrecta:* no responde a por qué sirven *como barreras* (infinitas funciones tienen derivada más sencilla, p. ej. un polinomio cuadrático, y no sirven de barrera porque no divergen en la frontera).
  - *Posible condición de validez:* ninguna como explicación del papel de barrera.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`).
- **Suficiencia del enunciado:** Sí; `d.` describe directamente el principio del texto docente.

---

## P10

- **Página en `Parcial_2oh.pdf`:** p. 2
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 7 (*Multiplicadores de Lagrange y Condiciones de Optimalidad*), Sección 7.1.1 (*Interpretación geométrica*), ecuación (7.2), Figura 7.1 y Ejemplo 7.1, pp. 142–143 (PDF pp. 20–21); Teorema 7.1, p. 144 (PDF p. 22).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Cuál es la interpretación geométrica de la condición ∇f = λ∇g en un problema de optimización con una restricción?
>
> a.Las funciones f y g tienen derivadas parciales iguales.
> b.La función f tiene un punto de inflexión.
> c.Las curvas de nivel de f y g son tangentes en el punto óptimo.
> d.La restricción no afecta el valor de f.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 142 (PDF p. 20) se deduce $\nabla f(\mathbf{x}^*) = \lambda \nabla h(\mathbf{x}^*)$ (ec. 7.2) y se afirma: «Geométricamente, en el mínimo la curva de nivel de $f$ que pasa por $\mathbf{x}^*$ es tangente a la restricción». En la Figura 7.1 y el Ejemplo 7.1 (pp. 142–143) se muestra lo mismo en el máximo. En el Teorema 7.1 (p. 144 / PDF p. 22) se exige la condición de regularidad $\nabla h(\mathbf{x}^*)\ne\mathbf{0}$.
- **Interpretación del auditor:** La respuesta `c.` coincide literalmente con la p. 142, pero requiere tres condiciones implícitas: (1) leer $g(\mathbf{x})=0$ como la restricción de *igualdad* (en `Apuntes Tema 3.pdf`, la igualdad se escribe $h(\mathbf{x})=0$ y $g$ se reserva para desigualdades $g(\mathbf{x})\le 0$); (2) asumir regularidad ($\nabla g(\mathbf{x}^*)\ne\mathbf{0}$ y $\nabla f(\mathbf{x}^*)\ne\mathbf{0}$ para que las curvas de nivel estén bien definidas como curvas suaves); y (3) notar que la tangencia caracteriza todo punto estacionario restringido (mínimo, máximo o punto silla), no únicamente el óptimo global (p. 143, 154).

### Análisis de las cuatro alternativas

- **c) (`Las curvas de nivel de f y g son tangentes en el punto óptimo.`) — Opción marcada actualmente (`c`), correcta con condiciones de notación/regularidad:**
  - Reproduce la interpretación geométrica de la p. 142, identificando la superficie de la restricción como una curva de nivel de $g$ ($g(\mathbf{x})=0$ o constante).
- **a) (`Las funciones f y g tienen derivadas parciales iguales.`) — Falsa según el temario:**
  - *Qué afirma:* $\nabla f = \nabla g$.
  - *Qué dice el temario:* los gradientes son proporcionales o paralelos por un factor $\lambda$ que en general es $\ne 1$ (pp. 142–143: en el Ej. 7.1 vale $\lambda = \pm 1/2$).
  - *Posible condición de validez:* únicamente en el caso particular excepcional $\lambda=1$.
- **b) (`La función f tiene un punto de inflexión.`) — Falsa según el temario:**
  - *Qué afirma:* que el punto es necesariamente de inflexión para $f$.
  - *Qué dice el temario:* $\nabla f = \lambda\nabla g$ es una condición necesaria de primer orden para mínimos y máximos restringidos (pp. 143–144, Ej. 7.1 con $f=x_1+x_2$, que ni siquiera tiene puntos de inflexión).
  - *Posible condición de validez:* ninguna en general.
- **d) (`La restricción no afecta el valor de f.`) — Falsa según el temario:**
  - *Qué afirma:* que la restricción es irrelevante sobre el valor de $f$ en el óptimo.
  - *Qué dice el temario:* solo cuando una restricción de desigualdad es *inactiva* ($\mu=0$) coincide el óptimo con el sin restricciones ($\nabla f = \mathbf{0}$, p. 127); con $\lambda\ne 0$ en una igualdad, la restricción determina el óptimo y tiene sensibilidad $\frac{df^*}{dc}=\lambda^*$ (Sec. 7.1.4, p. 146).
  - *Posible condición de validez:* solo en el caso degenerado $\lambda=0$ en que un óptimo sin restricciones ya cae por casualidad sobre $g=0$.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c`). Ninguna otra opción es defendible con carácter general.
- **Suficiencia del enunciado:** Condicionada a leer $g$ como restricción de igualdad (frente a la notación $h$ del Cap. 7), asumir regularidad $\nabla g\ne\mathbf{0}$ y entender que la condición de primer orden aplica a extremos locales/puntos estacionarios.

---

## P12

- **Página en `Parcial_2oh.pdf`:** p. 3
- **Clave actual en la aplicación:** `d` *(respuesta única confirmada)*
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.2 (*Elección de la variable que entra*), p. 168 (PDF p. 46); Algoritmo 25, p. 169 (PDF p. 47); Ejemplo 8.4, p. 170 (PDF p. 48); Ejemplo 8.5, p. 173 (PDF p. 51).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Qué representa el criterio de optimalidad en el método Simplex para problemas de minimización?
>
> a.Todos los coeficientes en la fila de la función objetivo son menores o iguales a cero.
> b.Las variables de holgura se han eliminado del modelo.
> c.Todos los coeficientes en la tabla Simplex son positivos.
> d.Todos los coeficientes en la fila de la función objetivo son mayores o iguales a cero.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 168 (PDF p. 46) se afirma literalmente: «Si todos los costes reducidos son no negativos, $c_j \ge 0$, ninguna variable puede mejorar la función objetivo y la solución actual es óptima. En la esquina inferior derecha de la tabla se acumula el valor $-z$, donde $z$ es el valor de la función objetivo (de minimización) en el vértice actual». El Algoritmo 25 (p. 169 / PDF p. 47) continúa iterando mientras `∃ c_j < 0`.
- **Interpretación del auditor:** La opción `d.` coincide con la convención de tabla de `Apuntes Tema 3.pdf`, pero depende de dos supuestos omitidos en el enunciado: (1) la convención de signo elegida al escribir la fila objetivo en la tabla (en otros textos que escriben $z - \sum c_j x_j = 0$, la condición para minimización es $\le 0$, que corresponde a `a.`); (2) referirse únicamente a los coeficientes de las variables (costes reducidos $c_j$) y no al término independiente $-z$ de la esquina derecha, que en minimización con $z^* > 0$ es negativo (véase p. 173: celda derecha $-7/2$ en el Ejemplo 8.5).

### Análisis de las cuatro alternativas

- **d) (`Todos los coeficientes en la fila de la función objetivo son mayores o iguales a cero.`) — Opción marcada actualmente (`d`), correcta bajo la convención de `Apuntes Tema 3.pdf`:**
  - Refleja directamente $c_j \ge 0$ de la p. 168 (refiriéndose a los costes reducidos de las variables, excluyendo la celda $-z$).
- **a) (`Todos los coeficientes en la fila de la función objetivo son menores o iguales a cero.`) — Falsa bajo la convención del temario; cierta bajo otra convención bibliográfica:**
  - *Qué afirma:* que en el óptimo de minimización la fila objetivo es $\le 0$.
  - *Qué dice el temario:* `Apuntes Tema 3.pdf` usa costes reducidos $\mathbf{c}^\top$ directamente en la última fila de la tabla, deteniéndose cuando $c_j\ge 0$ (pp. 168–170).
  - *Posible condición de validez:* en textos que forman la fila como $z - \mathbf{c}^\top \mathbf{x} = \text{RHS}$ (pasando $\mathbf{c}^\top$ restando al lado izquierdo), la condición de parada en minimización es justamente $z_j - c_j \le 0$ (`a.`). Al auditar respecto al temario del profesor, prima la convención de las pp. 168–170 (`d.`).
- **b) (`Las variables de holgura se han eliminado del modelo.`) — Falsa según el temario:**
  - *Qué afirma:* que en el óptimo desaparecen las variables de holgura.
  - *Qué dice el temario:* las variables de holgura siguen existiendo en la tabla óptima y pueden permanecer en la base con valor positivo si su restricción es inactiva (por ejemplo, en el Ejercicio 8.4 resuelto en la p. 182 / PDF p. 60, $s_2=1>0$ es básica en el óptimo).
  - *Posible condición de validez:* ninguna.
- **c) (`Todos los coeficientes en la tabla Simplex son positivos.`) — Falsa según el temario:**
  - *Qué afirma:* positividad estricta de toda la tabla.
  - *Qué dice el temario:* en la tabla óptima del Ejemplo 8.4 (p. 170 / PDF p. 48) hay ceros y coeficientes negativos en el cuerpo ($-1/15, -1/6, 0$).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`, usando el criterio de costes reducidos $c_j \ge 0$ para minimización en `Apuntes Tema 3.pdf`; `a` **no** es válida como segunda respuesta bajo el temario).
- **Suficiencia del enunciado:** Condicionada a adoptar la convención de tabla de las pp. 168–170 y excluir de «todos los coeficientes» el término independiente $-z$.

---

## P13

- **Página en `Parcial_2oh.pdf`:** p. 3
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.6.1 y Sección 8.6.3 (*Regresión lineal con normas $L_1$ y $L_\infty$*), ecuación (8.7), pp. 175–177 (PDF pp. 53–55).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> Si utilizamos programación lineal para resolver un problema de regresión L1, ¿qué variables se optimizan?
>
> a.Las pendientes de las rectas de regresión.
> b.La correlación entre las variables.
> c.Los residuos al cuadrado.
> d.Variables auxiliares que minimizan los errores absolutos.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la Sec. 8.6.3 (p. 176 / PDF p. 54) se formula el problema de regresión lineal $L_1$ agrupando las incógnitas en el vector $(a, b, s_1, \dots, s_N)^\top$, donde $a, b$ son los parámetros de la recta $f(x;a,b)=ax+b$ y $s_1,\dots,s_N$ son las variables auxiliares que acotan cada residuo ($|ax_i+b-y_i|\le s_i$). La función objetivo lineal es $\min_{a,b,\mathbf{s}} \sum_{i=1}^N s_i$ con vector de costes $\mathbf{f} = (0, 0, 1, \dots, 1)^\top$.
- **Interpretación del auditor:** En estricto rigor matemático, el PL optimiza *simultáneamente* todas las variables del vector $(a, b, s_1, \dots, s_N)^\top$ (pues $a,b$ están acopladas por las restricciones), pero únicamente las variables auxiliares $s_i$ aparecen en la función objetivo ($\sum s_i$). La pregunta dice «¿qué variables se optimizan?» de manera imprecisa para aludir a lo que se minimiza en la función objetivo del PL.

### Análisis de las cuatro alternativas

- **d) (`Variables auxiliares que minimizan los errores absolutos.`) — Opción marcada actualmente (`d`), correcta con matiz de formulación:**
  - Describe exactamente el papel de $s_1,\dots,s_N$ en la función objetivo de (8.7) (pp. 175–176). (Matiz: técnicamente también $(a,b)$ son variables de decisión del PL, y es su valor conjunto con $s_i$ lo que minimiza $\sum |ax_i+b-y_i|$.)
- **a) (`Las pendientes de las rectas de regresión.`) — Parcialmente cierta e incompleta:**
  - *Qué afirma:* que se optimizan las pendientes ($a$, o coeficientes en dimensión $n$).
  - *Qué dice el temario:* en la recta $ax+b$ (p. 176), se optimiza la pendiente $a$, *junto con* el término independiente $b$ (intercepto) y las variables auxiliares $s_1,\dots,s_N$ que forman el objetivo. Además, «las pendientes» en plural sugiere varias rectas y omite por completo tanto el término independiente como la linealización mediante $s_i$ (rasgo distintivo de la formulación PL de $L_1$).
  - *Posible condición de validez:* insuficiente frente a `d.`, pues ignora el término independiente $b$ y las variables auxiliares que caracterizan el PL.
- **b) (`La correlación entre las variables.`) — Falsa según el temario:**
  - *Qué afirma:* optimizar la correlación muestral.
  - *Qué dice el temario:* la correlación no aparece como variable ni objetivo en la Sec. 8.6.
  - *Posible condición de validez:* ninguna.
- **c) (`Los residuos al cuadrado.`) — Falsa según el temario:**
  - *Qué afirma:* minimizar suma de residuos al cuadrado.
  - *Qué dice el temario:* eso define la norma $L_2$ (mínimos cuadrados, pp. 175, 177), no la norma $L_1$.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`, entendiendo «variables que aparecen en la función objetivo linealizada del PL»).
- **Suficiencia del enunciado:** Condicionada a esa lectura laxa de «qué variables se optimizan», dado que las variables de decisión del PL incluyen conjuntamente $(a,b)$ y $(s_1,\dots,s_N)$.

---

## P14

- **Página en `Parcial_2oh.pdf`:** p. 3
- **Clave actual en la aplicación:** `a` *(corregida desde la clave provisional `c` en el cierre definitivo)*
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3, ecuación (10.5) y Algoritmo 29, p. 214 (PDF p. 92); Ejemplo 10.4, p. 215 (PDF p. 93); Notas y referencias, p. 222 (PDF p. 100).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> En un método de Punto Interior, ¿por qué puede resultar problemático reducir excesivamente el parámetro de barrera (ρ) en las últimas iteraciones?
>
> a.Porque la función de barrera pasa a dominar completamente la función objetivo.
> b.Porque las derivadas de la función de barrera desaparecen y el algoritmo pierde toda capacidad de optimización.
> c.Porque pueden aparecer problemas de condicionamiento numérico al aproximarse a la frontera de la región factible.
> d.Porque la región factible se transforma automáticamente en una región no convexa.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la ec. (10.5) y el Algoritmo 29 (p. 214 / PDF p. 92), el profesor formula el subproblema de barrera como
  $$\min_{\mathbf{x}}\; f(\mathbf{x}) + \frac{1}{\rho}\,p_{\text{barrier}}(\mathbf{x}),$$
  donde la influencia de la barrera es proporcional a $1/\rho$: «Para valores pequeños de $\rho$, la barrera mantiene la solución alejada de la frontera; al aumentar $\rho$, su influencia disminuye en el interior y la solución se acerca a la del problema original» (y Ej. 10.4, p. 215).
- **Interpretación y criterio de cierre definitivo:**
  - Bajo la convención $1/\rho$ de `Apuntes Tema 3.pdf`, al **disminuir** $\rho$ **aumenta** $1/\rho$ y crece la influencia de la barrera hasta dominar completamente la función objetivo (`a.`), mientras que al **aumentar** $\rho$ disminuye $1/\rho$ y la solución se aproxima a la frontera.
  - *Historial de corrección:* inicialmente se había asignado provisionalmente la clave `c` suponiendo una parametrización alternativa externa $f(\mathbf{x}) + \mu\,p_{\text{barrier}}(\mathbf{x})$ con $\mu \to 0^+$ motivada por la frase «en las últimas iteraciones». En la consolidación definitiva se corrige la clave de `c` a **`a`** para seguir estrictamente la convención $1/\rho$ de `Apuntes Tema 3.pdf`, manteniendo una advertencia previa visible en la aplicación para evitar confusiones con otras parametrizaciones de barrera.

### Análisis de las cuatro alternativas

- **a) (`Porque la función de barrera pasa a dominar completamente la función objetivo.`) — Clave definitiva (`a`), respaldada por la ec. (10.5) de los apuntes:**
  - Bajo $\min f(\mathbf{x}) + \frac{1}{\rho}\,p_{\text{barrier}}(\mathbf{x})$ (p. 214), reducir excesivamente $\rho$ dispara $1/\rho$ y hace que el término de barrera domine sobre $f(\mathbf{x})$, alejando la solución del borde y del óptimo original.
- **c) (`Porque pueden aparecer problemas de condicionamiento numérico al aproximarse a la frontera de la región factible.`) — Incorrecta bajo la convención $1/\rho$ de los apuntes (cierta solo en parametrizaciones externas $\mu\,p_{\text{barrier}}$ con $\mu\to 0^+$):**
  - *Qué afirma:* mal condicionamiento al acercarse a la frontera.
  - *Qué dice el temario:* en la ec. (10.5) (p. 214), acercarse a la frontera ocurre cuando $\rho$ **aumenta** excesivamente ($1/\rho \to 0^+$), no al reducir $\rho$. *(Históricamente se consideró `c` antes de fijar la prioridad de la convención $1/\rho$ de `Apuntes Tema 3.pdf`.)*
- **b) (`Porque las derivadas de la función de barrera desaparecen y el algoritmo pierde toda capacidad de optimización.`) — Falsa según el temario:**
  - *Qué afirma:* que el gradiente de la barrera se anula cerca de la frontera.
  - *Qué dice el temario:* al tender $g_j(\mathbf{x})\to 0^-$, la barrera $-\log(-g_j)$ y sus derivadas $\propto 1/(-g_j)$, $1/g_j^2$ divergen hacia infinito, no desaparecen (pp. 213–215).
  - *Posible condición de validez:* ninguna.
- **d) (`Porque la región factible se transforma automáticamente en una región no convexa.`) — Falsa según el temario:**
  - *Qué afirma:* que variar $\rho$ vuelve no convexa la región factible.
  - *Qué dice el temario:* la región factible $\mathcal{X}$ depende solo de las restricciones $g_j(\mathbf{x})\le 0$, nunca de $\rho$ (además $-\log(-g_j)$ preserva convexidad si $g_j$ es convexa).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a` bajo la formulación $1/\rho$ de `Apuntes Tema 3.pdf`; la frase «en las últimas iteraciones» refleja un resto de parametrización externa $\mu\to 0^+$, razón por la que se clasifica condicionada y lleva aviso previo visible en la app).
- **Suficiencia del enunciado:** Condicionada a aplicar la convención oficial $1/\rho$ de la ec. (10.5) de `Apuntes Tema 3.pdf`, advertida explícitamente en `#question-warning` de la aplicación.

---

## P16

- **Página en `Parcial_2oh.pdf`:** pp. 3–4
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.2, p. 128 (PDF p. 6); Capítulo 9, Introducción, p. 187 (PDF p. 65) y Sección 9.1, p. 188 (PDF p. 66).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Qué es la programación entera mixta?
>
> a.Un tipo de problema de optimización que no se puede resolver a través de métodos basados en descenso por gradiente.
> b.Se refiere a un conjunto de métodos de optimización no lineal para encontrar valores discretos.
> c.Un problema donde se mezclan distintos tipos de métodos de optimización para encontrar soluciones enteras.
> d.Un tipo de programación lineal donde algunas variables son enteras y otras son continuas.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En el Capítulo 6 (Sec. 6.2, p. 128 / PDF p. 6), tras definir Programación lineal (PL), define conjuntamente PE y PEM diciendo «como la anterior, pero todas o algunas de las variables deben tomar valores enteros». En el Capítulo 9 (p. 187 / PDF p. 65) lo limita expresamente al caso lineal: «Programación lineal entera mixta (PLEM): unas variables son enteras y otras, reales», «En este capítulo nos centraremos en los problemas lineales», y en la p. 188 (PDF p. 66) formaliza el «Problema mixto» lineal $\min \mathbf{c}^\top \mathbf{x}$ s.a. $\mathbf{Ax}=\mathbf{b}, \mathbf{x}\ge\mathbf{0}, \mathbf{x}_{\mathcal{D}}\in\mathbb{Z}^{|\mathcal{D}|}, \mathbf{x}_{\mathcal{C}}\in\mathbb{R}^{|\mathcal{C}|}$.
- **Interpretación del auditor:** La definición del temario coincide exactamente con `d.`; el matiz externo de que en literatura general también exista programación entera mixta no lineal (MINLP) no afecta a la unicidad frente a `a.`, `b.` y `c.`.

### Análisis de las cuatro alternativas

- **d) (`Un tipo de programación lineal donde algunas variables son enteras y otras son continuas.`) — Opción marcada actualmente (`d`), correcta:**
  - Reproduce fielmente la definición dada en el temario del profesor (pp. 128, 187–188). *(Nota menor externa: en literatura más amplia también existe la programación entera mixta no lineal, MINLP, pero en `Apuntes Tema 3.pdf` se identifica con el ámbito lineal.)*
- **a) (`Un tipo de problema de optimización que no se puede resolver a través de métodos basados en descenso por gradiente.`) — Parcialmente cierta como consecuencia colateral, pero no define el concepto:**
  - *Qué afirma:* que el descenso por gradiente no resuelve el problema.
  - *Qué dice el temario:* la p. 187 indica que la región deja de ser convexa (no diferenciable/discreta en las enteras) y se usan métodos basados en PL y ramificación y acotación.
  - *Por qué es incorrecta:* aunque el descenso por gradiente continuo estándar no sirve para variables enteras, esa propiedad negativa es compartida por la programación entera pura, la programación binaria, la regresión $L_1$/$L_\infty$ no diferenciable (p. 175) y las penalizaciones $p_{\text{count}}$/$p_{L_1}$ (pp. 208, 211), de modo que no define en absoluto «qué es» la programación entera mixta.
  - *Posible condición de validez:* ninguna como definición.
- **b) (`Se refiere a un conjunto de métodos de optimización no lineal para encontrar valores discretos.`) — Falsa según el temario:**
  - *Qué afirma:* que es una familia de métodos de optimización no lineal.
  - *Qué dice el temario:* es una clase de *problemas* de optimización (p. 187) y en el curso es lineal resuelta con relajaciones lineales y ramificación y acotación.
  - *Posible condición de validez:* ninguna.
- **c) (`Un problema donde se mezclan distintos tipos de métodos de optimización para encontrar soluciones enteras.`) — Falsa según el temario:**
  - *Qué afirma:* que «mixta» significa mezclar métodos.
  - *Qué dice el temario:* «mixta» significa mezclar variables enteras ($\mathcal{D}$) y continuas/reales ($\mathcal{C}$) (pp. 187–188).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`).
- **Suficiencia del enunciado:** Sí; respaldada directamente por la definición de las pp. 128 y 187–188.

---

## P17

- **Página en `Parcial_2oh.pdf`:** p. 4
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1, p. 208 (PDF p. 86) y Sección 10.1.2, p. 209 (PDF p. 87).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cómo se verifica si una solución cumple con las restricciones en un Método de Penalización?
>
> a.Evaluando que el valor de la función de penalización en la solución esté cerca de cero.
> b.Aplicando un método de gradiente para evaluar las restricciones.
> c.Comprobando si el parámetro de penalización converge a cero.
> d.Resolviendo el problema original después de obtener una solución aproximada.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 208 (PDF p. 86) se define que $p(\mathbf{x})$ «se anula en los puntos factibles y es positiva en los infactibles». En la p. 209 (PDF p. 87, inmediatamente tras el Algoritmo 27) se afirma literalmente: «El bucle se puede detener también cuando la penalización es suficientemente pequeña, $p(\mathbf{x}) < \epsilon$, es decir, cuando el punto es factible con la precisión deseada».
- **Interpretación del auditor:** Como en penalización cuadrática las aproximaciones intermedias suelen ser ligeramente infactibles hasta el límite $\rho\to\infty$, evaluar $p(\mathbf{x})\approx 0$ ($<\epsilon$) mide directamente el grado de cumplimiento de las restricciones.

### Análisis de las cuatro alternativas

- **a) (`Evaluando que el valor de la función de penalización en la solución esté cerca de cero.`) — Opción marcada actualmente (`a`), correcta:**
  - Coincide prácticamente de manera textual con el criterio $p(\mathbf{x}) < \epsilon$ de la p. 209 (tolerancia de factibilidad dado que en penalización cuadrática los iterados suelen acercarse desde el exterior sin ser exactamente factibles hasta $\rho\to\infty$).
- **b) (`Aplicando un método de gradiente para evaluar las restricciones.`) — Falsa según el temario:**
  - *Qué afirma:* evaluar restricciones mediante un método de gradiente.
  - *Qué dice el temario:* los métodos de descenso por gradiente / BFGS minimizan la función penalizada $f(\mathbf{x})+\rho p(\mathbf{x})$ (Algoritmo 27, p. 209), no sirven para comprobar factibilidad.
  - *Posible condición de validez:* ninguna.
- **c) (`Comprobando si el parámetro de penalización converge a cero.`) — Falsa según el temario:**
  - *Qué afirma:* que el parámetro $\rho$ converge a $0$.
  - *Qué dice el temario:* $\rho$ empieza positivo y *aumenta* iterativamente ($\rho \leftarrow \gamma\rho \to \infty$, p. 209); si convergiera a cero dejaría de penalizar violaciones.
  - *Posible condición de validez:* ninguna.
- **d) (`Resolviendo el problema original después de obtener una solución aproximada.`) — Falsa según el temario:**
  - *Qué afirma:* volver a resolver el problema restringido original tras hallar el punto aproximado.
  - *Qué dice el temario:* el propósito del método de penalización es sustituir el problema restringido por una secuencia sin restricciones (pp. 207–209), no resolver el restringido original después.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`).
- **Suficiencia del enunciado:** Sí; la p. 209 define literalmente esta comprobación ($p(\mathbf{x})<\epsilon$).

---

## P18

- **Página en `Parcial_2oh.pdf`:** p. 4
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.1, p. 160 (PDF p. 38); Sección 8.4.4 (*Fase de inicio*), p. 171 (PDF p. 49); Sección 8.4.5, p. 173 (PDF p. 51).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> En el método Simplex, ¿qué se interpreta si el valor óptimo de la función objetivo es cero?
>
> a.La solución óptima no genera beneficios ni costos.
> b.El problema tiene múltiples soluciones óptimas.
> c.No existe solución factible.
> d.Todas las variables básicas son cero.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la Sec. 8.1 (p. 160 / PDF p. 38), al formular problemas lineales se describe la función objetivo como «el beneficio a maximizar o el coste a minimizar, como combinación lineal de las variables». En la Sec. 8.4.4 (p. 171 / PDF p. 49, *Fase de inicio*), al resolver el problema auxiliar $\min \sum y_i$, «el mínimo del problema auxiliar es 0» significa que el problema original es **factible** (mientras que «Si el mínimo es positivo, el problema original es infactible»). En la Sec. 8.4.5 (p. 173 / PDF p. 51), las múltiples soluciones óptimas se identifican por un coste reducido nulo en alguna variable no básica, no por $z^*=0$.
- **Interpretación del auditor:** El enunciado omite dos supuestos esenciales: (1) presupone estar en la **Fase II** (fase de optimización sobre el objetivo original) y no en la Fase I (donde un óptimo igual a cero indica factibilidad); (2) presupone una interpretación económica neta de la función objetivo sin ingresos y costes positivos que puedan compensarse exactamente ($100 - 100 = 0$). Pese a esas omisiones, `b.`, `c.` y `d.` son matemáticamente falsas, por lo que bajo los supuestos indicados solo `a.` es defendible.

### Análisis de las cuatro alternativas

- **a) (`La solución óptima no genera beneficios ni costos.`) — Opción marcada actualmente (`a`), correcta bajo supuestos de Fase II e interpretación económica directa:**
  - Si $z^* = \mathbf{c}^\top \mathbf{x}^*$ representa beneficio total o coste total del problema principal (Fase II, p. 160), un valor óptimo nulo significa beneficio/coste neto cero. *(Matiz: estrictamente podría compensarse un ingreso positivo con un coste igual, y en Fase I significaría factibilidad del problema original, p. 171.)*
- **b) (`El problema tiene múltiples soluciones óptimas.`) — Falsa según el temario:**
  - *Qué afirma:* que $z^*=0$ implica múltiples óptimos.
  - *Qué dice el temario:* en la p. 173 se asocian las soluciones múltiples a un coste reducido nulo en alguna variable no básica en la tabla óptima; un problema con único vértice óptimo en el origen ($\min x_1+x_2$ s.a. $x_1,x_2\ge 0$) tiene $z^*=0$ y solución única.
  - *Posible condición de validez:* ninguna.
- **c) (`No existe solución factible.`) — Falsa según el temario:**
  - *Qué afirma:* infactibilidad cuando $z^*=0$.
  - *Qué dice el temario:* en la Fase I (p. 171), la infactibilidad corresponde a un óptimo *estrictamente positivo* ($\sum y_i > 0$), mientras que $0$ significa precisamente que *sí existe* solución factible; y en Fase II, tener un valor óptimo finito implica factibilidad.
  - *Posible condición de validez:* ninguna.
- **d) (`Todas las variables básicas son cero.`) — Falsa según el temario:**
  - *Qué afirma:* $\mathbf{x}_{\mathcal{B}}=\mathbf{0}$.
  - *Qué dice el temario:* si una variable básica tiene coeficiente $c_j=0$ en el objetivo (por ejemplo una holgura con valor $b_i>0$, o si $x_1-x_2=0$ con $x_1=x_2=5>0$), puede tener valor estrictamente positivo y aun así dar $z^*=0$.
  - *Posible condición de validez:* solo ocurriría en casos particulares (p. ej., $\mathbf{x}=\mathbf{0}$ con base degenerada $\mathbf{x}_{\mathcal{B}}=\mathbf{0}$).

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`, bajo supuestos omitidos de Fase II e interpretación económica neta).
- **Suficiencia del enunciado:** No es autosuficiente sin asumir Fase II (frente a Fase I de p. 171) y ausencia de compensación entre ingresos y costes.

---

## P19

- **Página en `Parcial_2oh.pdf`:** p. 4
- **Clave actual en la aplicación:** `b`, `d` *(respuesta múltiple estricta consolidada en el cierre definitivo; anteriormente `b`)*
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.6, p. 174 (PDF p. 52), Sección 8.6.1, p. 175 (PDF p. 53), Sección 8.6.3, pp. 176–177 (PDF pp. 54–55), Notas, p. 186 (PDF p. 64); Capítulo 10, Sección 10.3.1, p. 216 (PDF p. 94) y Sección 10.4, p. 218 (PDF p. 96).
- **Clasificación de unicidad:** `POSIBLE_RESPUESTA_MULTIPLE` *(confirmada como respuesta múltiple estricta `b`, `d` en auditoría definitiva y aplicada en la app)*

### Enunciado y opciones originales

> ¿Qué método se utiliza comúnmente para resolver problemas de regresión L1 formulados como programación lineal?
>
> a.Método de Ramificación y Acotación.
> b.Método Simplex.
> c.Método de los Multiplicadores de Lagrange.
> d.Método de Punto Interior.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):**
  1. A favor de **`b.` (`Método Simplex`)**: en la Sec. 8.6.1 (p. 175 / PDF p. 53) dice textualmente al introducir la transformación lineal $L_1$: «Es un problema lineal que podemos resolver con el **método Simplex**». En las Notas de la p. 186 (PDF p. 64) añade: «Barrodale y Roberts [2] propusieron una variante especializada del **método Simplex** que sigue utilizándose». Y en el resumen de la Sec. 10.4 (p. 218 / PDF p. 96) resume: «**Método Simplex**: [...] Permite resolver problemas como la regresión robusta con normas $L_1$ y $L_\infty$».
  2. A favor de **`d.` (`Método de Punto Interior`)**: inmediatamente después de la Sec. 8.6.1, en la Sec. 8.6.3 (pp. 176–177 / PDF pp. 54–55), el problema de regresión lineal $L_1$ se formula explícitamente «Para resolverlo con `linprog`» (y en el Ejemplo 8.6 p. 177 se resuelve con `linprog`). Y previamente, en la Sec. 8.4.6 (p. 174 / PDF p. 52), al explicar `linprog`, el profesor escribe expresamente: «Por defecto, utiliza **un método de punto interior** o un método dual Simplex». Asimismo, en la p. 186 y en la p. 216 (PDF p. 94) destaca que los métodos de punto interior «son competitivos con el Simplex en problemas grandes; los programas comerciales actuales [...] incluyen ambos tipos de métodos».
- **Interpretación del auditor:** Aunque las citas didácticas directas del temario destacan el Simplex (`b.`) como la respuesta esperada por el docente, el enunciado pregunta «¿Qué método se utiliza comúnmente para resolver problemas de regresión L1 formulados como programación lineal?» sin restringirse al método clásico del Cap. 8 ni al caso pequeño. Al estar formulado como un PL continuo estándar y resolverse en los apuntes mediante `linprog` (que «por defecto, utiliza un método de punto interior o un método dual Simplex», p. 174), **tanto `b.` como `d.` están respaldadas por el propio texto de `Apuntes Tema 3.pdf`** y se utilizan habitualmente en la práctica para resolver la regresión $L_1$ como PL.

### Análisis de las cuatro alternativas

- **b) (`Método Simplex.`) — Opción marcada actualmente (`b`), respaldada en los apuntes:**
  - Asociada literalmente a la regresión $L_1$ en las pp. 175, 186 (variante de Barrodale y Roberts) y 218.
- **d) (`Método de Punto Interior.`) — También respaldada por el temario y común en la práctica (`POSIBLE_RESPUESTA_MULTIPLE`):**
  - *Qué afirma:* que los métodos de punto interior se utilizan comúnmente para resolver regresión $L_1$ formulada como PL.
  - *Qué dice el temario:* en la p. 176 la regresión $L_1$ se plantea explícitamente «Para resolverlo con `linprog`» (y en p. 177 se resuelve con `linprog`); en la p. 174 se afirma que `linprog` «por defecto, utiliza un método de punto interior o un método dual Simplex»; y en pp. 186 y 216 se señala que punto interior resuelve PLs en tiempo polinómico y es estándar en solvers modernos (especialmente en problemas grandes con $2N$ restricciones y $N+2$ variables).
  - *Por qué no puede declararse falsa:* un estudiante que haya leído con atención las pp. 174, 176–177, 186 y 216 tiene fundamento textual directo para defender tanto `d.` como `b.`.
- **a) (`Método de Ramificación y Acotación.`) — Falsa según el temario:**
  - *Qué afirma:* usar Ramificación y Acotación (método de programación entera, Cap. 9, pp. 187, 189).
  - *Qué dice el temario:* en la regresión $L_1$ (ec. 8.7, pp. 176–177) todas las variables $(a,b,s_1,\dots,s_N)$ son reales/continuas, sin restricciones de integralidad.
  - *Posible condición de validez:* ninguna.
- **c) (`Método de los Multiplicadores de Lagrange.`) — Falsa según el temario:**
  - *Qué afirma:* usar Lagrange clásico directamente sobre el problema.
  - *Qué dice el temario:* la p. 175 afirma expresamente que las normas $L_1$ y $L_\infty$ «no son diferenciables», requisito previo del Teorema 7.1 (p. 144), además de que tampoco se aplica directamente Lagrange sin holguras/KKT a desigualdades lineales de gran tamaño.
  - *Posible condición de validez:* ninguna (no es el método empleado tras formularlo como PL).

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `2` (`b` y `d` simultáneamente; configurada en la aplicación como pregunta de selección múltiple obligatoria).
- **Suficiencia del enunciado:** Al preguntar por métodos comúnmente usados para resolver regresión $L_1$ formulada como PL, tanto `b.` (Simplex) como `d.` (Punto Interior) responden completamente al enunciado; en la práctica el alumno debe marcar ambas.

---

## P20

- **Página en `Parcial_2oh.pdf`:** p. 4
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.4.2 (*Sustitución directa*), pp. 132–135 (PDF pp. 10–13).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cuál de las siguientes es una limitación del método de Sustitución Directa?
>
> a.No es efectivo si las restricciones involucran a las variables en formas complejas.
> b.Solo se aplica a funciones lineales.
> c.Elimina automáticamente todas las restricciones del problema.
> d.Aumenta la dimensión del problema haciendo que sea más complejo de resolver.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En las pp. 134–135 (PDF pp. 12–13) se enumeran literalmente las tres limitaciones de la sustitución directa: «No siempre es posible despejar una variable de forma explícita (por ejemplo, de $x_1 e^{x_2}+x_2^3 x_1=1$)»; «Al despejar pueden aparecer varias ramas [...]»; «No sirve, directamente, para restricciones de desigualdad». Por el contrario, en los Ejemplos 6.3 y 6.4 (pp. 133–134) se aplica a objetivos y restricciones cuadráticas no lineales, y en la p. 132 se indica que cada igualdad sustituida «reduce en uno la dimensión del problema».
- **Interpretación del auditor:** La primera limitación de las pp. 134–135 corresponde exactamente a `a.`, mientras las restantes alternativas contradicen directamente las propiedades expuestas en las pp. 132–135.

### Análisis de las cuatro alternativas

- **a) (`No es efectivo si las restricciones involucran a las variables en formas complejas.`) — Opción marcada actualmente (`a`), correcta:**
  - Reproduce directamente la primera limitación de las pp. 134–135 (imposibilidad de despeje explícito o aparición de múltiples ramas cuando las variables aparecen acopladas en expresiones complejas).
- **b) (`Solo se aplica a funciones lineales.`) — Falsa según el temario:**
  - *Qué afirma:* que está limitado a funciones lineales.
  - *Qué dice el temario:* en la p. 133 (Ejemplo 6.3) la función objetivo es cuadrática y en la p. 133–134 (Ejemplo 6.4) tanto el objetivo como la restricción $(x_1-3)^2+x_2=1$ son no lineales.
  - *Posible condición de validez:* ninguna.
- **c) (`Elimina automáticamente todas las restricciones del problema.`) — Falsa según el temario:**
  - *Qué afirma:* eliminación automática universal de restricciones.
  - *Qué dice el temario:* no elimina restricciones de desigualdad (p. 135) ni igualdades en las que no pueda despejarse una variable distinta (pp. 132, 134); además, despejar una rama puede introducir *nuevas* restricciones implícitas de dominio (como $|x_1|\le 1$ en $x_1^2+x_2^2=1$, p. 135).
  - *Posible condición de validez:* ninguna.
- **d) (`Aumenta la dimensión del problema haciendo que sea más complejo de resolver.`) — Falsa según el temario:**
  - *Qué afirma:* incremento dimensional.
  - *Qué dice el temario:* «cada restricción reduce en uno la dimensión del problema» ($n\to n-1$, p. 132 / PDF p. 10). (Si bien la expresión algebraica de $F$ puede hacerse más complicada —como en `P47`—, nunca aumenta la dimensión.)
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`).
- **Suficiencia del enunciado:** Sí; corresponde literalmente al listado de limitaciones de las pp. 134–135.

---

## P22

- **Página en `Parcial_2oh.pdf`:** p. 5
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.3 (*Forma de igualdad*, ec. 8.3), p. 164 (PDF p. 42); Sección 8.4, p. 166 (PDF p. 44); Sección 8.4.4 (*Fase de inicio*), p. 171 (PDF p. 49).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> Si se desea minimizar una función objetivo con restricciones de igualdad, ¿cómo se adapta para resolverlo con el método Simplex?
>
> a.Se convierte en un problema de maximización multiplicando la función objetivo por -1.
> b.Se resuelve directamente sin modificaciones.
> c.Se utiliza un conjunto de variables de holgura para convertir las restricciones en relaciones de desigualdad.
> d.Se agrega una nueva restricción que garantiza una cota inferior.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 164 (PDF p. 42) se define la *forma de igualdad* (ec. 8.3): $\min_{\mathbf{x}} \mathbf{c}^\top \mathbf{x}$ sujeto a $\mathbf{Ax}=\mathbf{b}, \mathbf{x}\ge\mathbf{0}$, añadiendo: «Es la forma que utiliza el método Simplex». En la p. 166 (PDF p. 44) se repite: «El método trabaja con el problema en forma de igualdad (8.3)». Sin embargo, en la Sec. 8.3 (p. 164) y Sec. 8.4.4 (p. 171 / PDF p. 49) se detallan cuatro transformaciones/pasos necesarios según el caso: (1) objetivo y restricciones deben ser lineales; (2) variables libres deben expresarse como $x^+-x^-$ con $x^+,x^-\ge 0$; (3) los términos independientes deben cumplir $\mathbf{b}\ge\mathbf{0}$ (multiplicando por $-1$ si $b_i<0$); y (4) «cuando las restricciones ya son de igualdad [...] necesitamos encontrar un primer vértice», lo que requiere introducir **variables artificiales** y ejecutar la **Fase de inicio (Fase I)**.
- **Interpretación del auditor:** Aunque `a.`, `c.` y `d.` son claramente falsas según el temario, la expresión «Se resuelve directamente sin modificaciones» (`b.`) es **técnicamente imprecisa**: solo se sostiene en el marco de la forma de igualdad (8.3) (minimización con $\mathbf{Ax}=\mathbf{b}$, sin convertir a maximización ni añadir holguras), suponiendo linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y **una base factible inicial disponible**. Si no se dispone de base factible inicial, puede ser necesario introducir variables artificiales y usar una Fase I (p. 171), aunque tampoco debe afirmarse que *siempre* hagan falta variables artificiales ni que *cualquier* problema con igualdades se resuelva directamente sin modificaciones.

### Análisis de las cuatro alternativas

- **b) (`Se resuelve directamente sin modificaciones.`) — Opción marcada actualmente (`b`), válida bajo las hipótesis de ec. (8.3) y base factible inicial:**
  - Respecto a `a.`, `c.` y `d.`, coincide con la ec. (8.3) (minimiza sobre $\mathbf{Ax}=\mathbf{b}$ sin invertir objetivo ni añadir holguras), pero requiere linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y una base factible inicial (si falta, puede requerir variables artificiales y Fase I, p. 171).
- **a) (`Se convierte en un problema de maximización multiplicando la función objetivo por -1.`) — Falsa según el temario:**
  - *Qué afirma:* transformar minimización en maximización.
  - *Qué dice el temario:* la ec. (8.3) (p. 164) y el Algoritmo 25 (p. 169) *minimizan* (los problemas de maximización son los que se multiplican por $-1$ para minimizar, pp. 126, 164, 170).
  - *Posible condición de validez:* únicamente en textos ajenos al curso cuyo algoritmo Simplex estuviera formulado para maximizar.
- **c) (`Se utiliza un conjunto de variables de holgura para convertir las restricciones en relaciones de desigualdad.`) — Falsa según el temario:**
  - *Qué afirma:* usar variables de holgura para pasar de igualdades a desigualdades.
  - *Qué dice el temario:* es exactamente al revés: las variables de holgura convierten *desigualdades* ($\le$ o $\ge$) en *igualdades* (p. 164 / PDF p. 42).
  - *Posible condición de validez:* ninguna.
- **d) (`Se agrega una nueva restricción que garantiza una cota inferior.`) — Falsa según el temario:**
  - *Qué afirma:* añadir una cota inferior artificial.
  - *Qué dice el temario:* no existe tal paso en el Cap. 8.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b` por descarte total de `a`, `c`, `d` bajo la convención de la ec. 8.3).
- **Suficiencia del enunciado:** Insuficiente en rigor sin advertir las condiciones omitidas (linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y disponibilidad de base factible inicial; si falta, puede ser necesario introducir variables artificiales y usar Fase I en la p. 171). Incorpora advertencia previa visible en la aplicación.

---

## P23

- **Página en `Parcial_2oh.pdf`:** p. 5
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.2, p. 128 (PDF p. 6); Capítulo 8, Sección 8.2 (*Propiedades geométricas*), Teorema 8.1 y Figura 8.2, pp. 161–162 (PDF pp. 39–40).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Cuál es una de las principales características de un problema de programación lineal?
>
> a.Su conjunto factible puede ser tanto convexo como cóncavo.
> b.Su solución óptima siempre se encuentra en un punto extremo del conjunto factible.
> c.No se puede resolver utilizando métodos de punto interior.
> d.Su función objetivo es no lineal.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 128 (PDF p. 6): «La región factible es un poliedro convexo, y el mínimo, si existe, se alcanza en uno de sus vértices». En la p. 162 (PDF p. 40, Teorema 8.1): «Si un problema de programación lineal tiene solución óptima y su región factible tiene al menos un vértice, entonces existe un vértice de la región factible que es solución óptima». Y en la Figura 8.2 (p. 162) ilustra los casos de *Infinitas soluciones* (en una arista paralela a las curvas de nivel), *No acotada* e *Infactible*.
- **Interpretación del auditor:** Aunque `a.`, `c.` y `d.` son rotundamente falsas, el término **«siempre»** en `b.` omite las dos condiciones explícitas del Teorema 8.1 (que exista óptimo y que la región tenga vértices —si $\mathbf{x}$ es libre entre dos rectas paralelas no hay vértices—) y simplifica el caso de óptimos múltiples (existen puntos no extremos en el interior de la arista/cara óptima que también son óptimos, aunque *al menos un* punto extremo sí lo sea).

### Análisis de las cuatro alternativas

- **b) (`Su solución óptima siempre se encuentra en un punto extremo del conjunto factible.`) — Opción marcada actualmente (`b`), correcta bajo hipótesis del Teorema 8.1:**
  - Recoge el Teorema 8.1 (p. 162) suponiendo existencia de solución óptima, existencia de vértices y leyendo «se encuentra en» como «se alcanza en al menos un punto extremo» (sin negar soluciones adicionales en aristas cuando hay empate).
- **a) (`Su conjunto factible puede ser tanto convexo como cóncavo.`) — Falsa según el temario:**
  - *Qué afirma:* que el conjunto factible de un PL puede ser cóncavo (no convexo).
  - *Qué dice el temario:* en la p. 161 (PDF p. 39), cada restricción lineal define un semiespacio o hiperplano convexo y su intersección es *siempre* un poliedro convexo.
  - *Posible condición de validez:* ninguna.
- **c) (`No se puede resolver utilizando métodos de punto interior.`) — Falsa según el temario:**
  - *Qué afirma:* imposibilidad de usar punto interior en PL.
  - *Qué dice el temario:* los métodos de punto interior tienen complejidad polinómica y resuelven PLs (pp. 173, 174, 216, 218).
  - *Posible condición de validez:* ninguna.
- **d) (`Su función objetivo es no lineal.`) — Falsa según el temario:**
  - *Qué afirma:* no linealidad de la función objetivo.
  - *Qué dice el temario:* en PL la función objetivo es $\mathbf{c}^\top\mathbf{x}$, lineal por definición (p. 160 / PDF p. 38).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`, frente a distractores inequívocamente falsos).
- **Suficiencia del enunciado:** Condicionada a las hipótesis del Teorema 8.1 (existencia de óptimo y de vértices, y matiz en óptimos múltiples sobre aristas/caras).

---

## P24

- **Página en `Parcial_2oh.pdf`:** p. 5
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.4 (*Fase de inicio*), ecuación (8.6) y Ejemplo 8.5, pp. 171–172 (PDF pp. 49–50).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cómo se interpreta una variable artificial en la primera fase del método Simplex?
>
> a.Como un elemento auxiliar para construir una solución inicial factible.
> b.Como una variable que mide la distancia entre la solución inicial y el óptimo.
> c.Como una penalización para las restricciones de igualdad.
> d.Como una variable de decisión adicional que puede tomar valores negativos.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 171 (PDF p. 49) se explica: «Si el problema no tiene una base factible evidente (por ejemplo, cuando las restricciones ya son de igualdad o cuando hay restricciones de tipo $\ge$), necesitamos encontrar un primer vértice [...] La idea es introducir unas variables artificiales $\mathbf{y}\ge\mathbf{0}$ y resolver el problema auxiliar $\min \sum_{i=1}^m y_i$ s.a. $\mathbf{Ax}+\mathbf{y}=\mathbf{b}, \mathbf{x}\ge\mathbf{0}, \mathbf{y}\ge\mathbf{0}$ (con $\mathbf{b}\ge\mathbf{0}$) [...] Este problema tiene un vértice inicial evidente, $\mathbf{x}=\mathbf{0}, \mathbf{y}=\mathbf{b}$». Si el mínimo es 0, «la solución proporciona un vértice del problema original».
- **Interpretación del auditor:** La Fase I descrita en el texto utiliza explícitamente las variables artificiales no negativas como artificio transitorio para construir un primer vértice factible del problema original.

### Análisis de las cuatro alternativas

- **a) (`Como un elemento auxiliar para construir una solución inicial factible.`) — Opción marcada actualmente (`a`), correcta:**
  - Reproduce fielmente el papel constructivo de $\mathbf{y}$ en la ec. (8.6) y Ejemplo 8.5 (pp. 171–172).
- **b) (`Como una variable que mide la distancia entre la solución inicial y el óptimo.`) — Falsa según el temario:**
  - *Qué afirma:* que mide distancia al óptimo original.
  - *Qué dice el temario:* en (8.6), $y_i = b_i - \mathbf{a}_i^\top \mathbf{x}$ mide la violación/desviación respecto a la factibilidad del sistema $\mathbf{Ax}=\mathbf{b}$ desde la base artificial, y al terminar la Fase I vale $0$ en un vértice inicial que ni siquiera suele ser el óptimo (Ejemplo 8.5, p. 172).
  - *Posible condición de validez:* ninguna.
- **c) (`Como una penalización para las restricciones de igualdad.`) — Falsa según el temario:**
  - *Qué afirma:* que es una penalización específica para igualdades.
  - *Qué dice el temario:* el Cap. 8 presenta el método de dos fases (Sec. 8.4.4, p. 171, problema auxiliar de Fase I separado del objetivo original, no método de la Gran M), y se aplica tanto a igualdades como a desigualdades $\ge$ (véase p. 171 y Ej. 8.3/8.4).
  - *Posible condición de validez:* ninguna en la formulación del temario.
- **d) (`Como una variable de decisión adicional que puede tomar valores negativos.`) — Falsa según el temario:**
  - *Qué afirma:* que las variables artificiales pueden ser negativas.
  - *Qué dice el temario:* la ec. (8.6) (p. 171) exige expresamente $\mathbf{y} \ge \mathbf{0}$.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`).
- **Suficiencia del enunciado:** Sí; la Sec. 8.4.4 la describe directamente sin ambigüedades.

---

## P25

- **Página en `Parcial_2oh.pdf`:** p. 5
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.3 (*Métodos de ramificación y acotación*), p. 190 (PDF p. 68) y Algoritmo 26, p. 191 (PDF p. 69); Ejemplo 9.3, p. 192 (PDF p. 70).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> En el método de Ramificación y Acotación, ¿qué sucede si el límite inferior de un nodo es igual al límite superior conocido?
>
> a.El nodo se divide en subproblemas más pequeños.
> b.Se modifica la función objetivo para ajustar los límites.
> c.El nodo puede ser descartado porque no mejora la solución.
> d.El nodo se explora para confirmar la solución.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 190 (PDF p. 68) se establece el criterio de poda por acotación: «Si esta cota no mejora la mejor solución entera encontrada hasta el momento (la solución incumbente), el subproblema se descarta sin explorarlo». En el Algoritmo 26 (p. 191 / PDF p. 69, para minimización), solo se añade a la cola o se actualiza cuando `y < y_best` (líneas 8, 15 y 20); si es igual (`y == y_best`), no mejora estrictamente y queda descartado. En la p. 192 (PDF p. 70) se indica que en maximización el papel de cota superior e inferior se invierte.
- **Interpretación del auditor:** La expresión «el límite inferior de un nodo es igual al límite superior conocido» identifica implícitamente un problema de **minimización** (cota inferior del nodo = relajación lineal; cota superior global conocida = solución entera incumbente) y el objetivo estándar de hallar *una* solución óptima (si el usuario quisiera enumerar *todas* las soluciones óptimas alternativas con el mismo valor, no debería podar en caso de empate exacto).

### Análisis de las cuatro alternativas

- **c) (`El nodo puede ser descartado porque no mejora la solución.`) — Opción marcada actualmente (`c`), correcta bajo minimización y búsqueda de un óptimo:**
  - Refleja directamente la regla de acotación de la p. 190 y las desigualdades estrictas `y_2 < y_best` del Algoritmo 26 (p. 191): un nodo con cota igual al valor incumbente entero no puede aportar una solución estrictamente mejor, por lo que «puede ser descartado» (el verbo modal «puede» además armoniza con el caso de empate).
- **a) (`El nodo se divide en subproblemas más pequeños.`) — Falsa según el temario:**
  - *Qué afirma:* que debe seguir ramificándose.
  - *Qué dice el temario:* en el Algoritmo 26 (p. 191) no entra en la cola si no cumple `y_2 < y_best`.
  - *Posible condición de validez:* únicamente si se quisieran enumerar *todos* los óptimos alternativos en un nodo fraccionario con cota igual al óptimo ya conocido (caso fuera de la estrategia estándar de las pp. 190–191).
- **b) (`Se modifica la función objetivo para ajustar los límites.`) — Falsa según el temario:**
  - *Qué afirma:* alteración de la función objetivo.
  - *Qué dice el temario:* en ningún paso del árbol se cambia $\mathbf{c}^\top\mathbf{x}$.
  - *Posible condición de validez:* ninguna.
- **d) (`El nodo se explora para confirmar la solución.`) — Falsa según el temario estándar:**
  - *Qué afirma:* obligación de explorar el nodo para confirmar la solución.
  - *Qué dice el temario:* cuando ya existe una solución entera conocida con valor igual al límite inferior del nodo, esa incumbente ya confirma el valor y el nodo no necesita explorarse (pp. 190–191).
  - *Posible condición de validez:* solo si la solución del nodo con ese valor aún no fuera entera y se quisiera verificar si existen *otros* óptimos enteros alternativos con el mismo valor.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c`, frente a `a`/`d` en el algoritmo estándar de buscar una solución óptima; el «puede» de `c.` refuerza su validez).
- **Suficiencia del enunciado:** Condicionada a sobreentender minimización (por «límite inferior de un nodo» vs «límite superior conocido») y búsqueda de un único óptimo (como en el Algoritmo 26).

---

## P26

- **Página en `Parcial_2oh.pdf`:** p. 5
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.1, p. 166 (PDF p. 44); Sección 8.4.4, p. 171 (PDF p. 49).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cuál es el objetivo de la fase de inicio en el método Simplex?
>
> a.Transformar el problema en un problema de optimización sin restricciones.
> b.Encontrar una solución factible inicial.
> c.Encontrar una solución óptima al problema.
> d.Simplificar el problema antes de aplicar el método Simplex.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 166 (PDF p. 44) se enumeran las dos fases del Simplex y se define la primera literalmente: «**Fase de inicio**: encontrar un primer vértice (una solución básica factible)». En la p. 171 (PDF p. 49) se desarrolla para construir una base factible inicial mediante variables artificiales (o detectar que el problema es infactible).
- **Interpretación del auditor:** El objetivo de la Fase I es exclusivamente hallar esa solución básica factible inicial (o detectar infactibilidad), reservando la obtención del óptimo a la Fase II.

### Análisis de las cuatro alternativas

- **b) (`Encontrar una solución factible inicial.`) — Opción marcada actualmente (`b`), correcta:**
  - Definición literal de la p. 166.
- **a) (`Transformar el problema en un problema de optimización sin restricciones.`) — Falsa según el temario:**
  - *Qué afirma:* eliminación de restricciones.
  - *Qué dice el temario:* el problema auxiliar (8.6) de la Fase I sigue siendo un PL restringido ($\mathbf{Ax}+\mathbf{y}=\mathbf{b}, \mathbf{x},\mathbf{y}\ge\mathbf{0}$, p. 171).
  - *Posible condición de validez:* ninguna.
- **c) (`Encontrar una solución óptima al problema.`) — Falsa según el temario:**
  - *Qué afirma:* hallar el óptimo del problema original en la fase de inicio.
  - *Qué dice el temario:* alcanzar el óptimo corresponde a la segunda fase (*Fase de optimización*, pp. 167, 172).
  - *Posible condición de validez:* ninguna.
- **d) (`Simplificar el problema antes de aplicar el método Simplex.`) — Falsa según el temario:**
  - *Qué afirma:* reducción previa del problema.
  - *Qué dice el temario:* al contrario, cuando no hay base evidente añade variables artificiales $\mathbf{y}$ (amplía temporalmente el problema) y resuelve con el propio Simplex (pp. 171–172).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`).
- **Suficiencia del enunciado:** Sí; corresponde a la definición literal de la p. 166.

---

## P27

- **Página en `Parcial_2oh.pdf`:** p. 5
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Ejercicio propuesto 6.7, p. 138 (PDF p. 16); Sección 6.4.1, p. 130 (PDF p. 8).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> En un problema de optimización con una restricción acotada entre dos valores constantes, ¿cómo podemos asegurar que la variable x esté dentro del intervalo [a, b] usando una transformación trigonométrica?
>
> a.Definiendo x = a + b sin(z).
> b.Definiendo x = (a + b)/(1 + e(-z)).
> c.Definiendo x = a + (b - a) sin(z).
> d.Definiendo x = a + (b - a) sin2(z).

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En el Ejercicio propuesto 6.7 (p. 138 / PDF p. 16) el profesor escribe literalmente: «Demuestra que la transformación $x = a + (b - a)\sin^2(\hat{x})$ elimina la restricción $a \le x \le b$».
- **Interpretación del auditor:** En `Parcial_2oh.pdf`, la opción `d.` pierde el superíndice e imprime `sin2(z)` (debe leerse $\sin^2(z)$, no $\sin(2z)$ que tendría imagen $[-1,1]$ y no $[0,1]$), y `b.` imprime `e(-z)` (debe leerse $e^{-z}$). También se presupone $a \le b$ como en (6.2) de la p. 130.

### Análisis de las cuatro alternativas

- **d) (`Definiendo x = a + (b - a) sin2(z).`) — Opción marcada actualmente (`d`), correcta bajo lectura tipográfica $\sin^2(z)$:**
  - Como $0 \le \sin^2(z) \le 1$, la imagen exacta es $[a,b]$ para todo $z\in\mathbb{R}$ (siempre que se lea `sin2(z)` como $\sin^2(z)$ y $a \le b$). Coincide literalmente con el Ejercicio 6.7 (p. 138).
- **a) (`Definiendo x = a + b sin(z).`) — Falsa según el temario:**
  - *Qué afirma:* $a+b\sin(z)$.
  - *Qué dice el temario:* como $\sin(z)\in[-1,1]$, su imagen es $[a-|b|, a+|b|]$, en general distinta de $[a,b]$.
  - *Posible condición de validez:* solo coincidiría en el caso particular degenerado $a=0, b\ge 0$? No, ni siquiera entonces porque $0+b\sin(z)\in[-b,b]\ne [0,b]$. Nunca sirve para $[a,b]$ general con $b>a$.
- **b) (`Definiendo x = (a + b)/(1 + e(-z)).`) — Falsa según el temario:**
  - *Qué afirma:* $(a+b)/(1+e^{-z})$.
  - *Qué dice el temario:* ni es trigonométrica (como pide expresamente el enunciado), ni tiene imagen $[a,b]$ sino $(0, a+b)$ (comparar con ec. 6.4, p. 130).
  - *Posible condición de validez:* ninguna.
- **c) (`Definiendo x = a + (b - a) sin(z).`) — Falsa según el temario:**
  - *Qué afirma:* sustituir $\sin^2(z)$ por $\sin(z)$.
  - *Qué dice el temario:* como $\sin(z)\in[-1,1]$, recorre $[2a-b, b]$, saliéndose por debajo de $a$ (salvo el caso trivial $a=b$).
  - *Posible condición de validez:* ninguna para un intervalo no trivial $a<b$.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`, bajo la lectura $\sin^2(z)$ y $a\le b$).
- **Suficiencia del enunciado:** Condicionada a leer la errata tipográfica `sin2(z)` como $\sin^2(z)$ (ya advertida en `#question-warning` de la aplicación) y suponer $a\le b$.

---

## P28

- **Página en `Parcial_2oh.pdf`:** p. 6
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1.2–10.1.3 y Ejemplo 10.2, pp. 209–210 (PDF pp. 87–88).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Por qué una penalización cuadrática aplicada a una restricción de igualdad puede no garantizar que la solución obtenida satisfaga exactamente dicha restricción para un valor finito del parámetro de penalización?
>
> a.Porque las funciones cuadráticas no pueden representar restricciones de igualdad.
> b.Porque el término de penalización puede admitir una violación residual distinta de cero cuando existe un equilibrio con la función objetivo.
> c.Porque el parámetro de penalización debe disminuir hasta hacerse negativo.
> d.Porque las restricciones de igualdad únicamente pueden resolverse mediante multiplicadores de Lagrange.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la Sec. 10.1.3 (p. 210 / PDF p. 88) explica el profesor textualmente: «La penalización cuadrática necesita $\rho\to\infty$ para encontrar la solución exacta, porque cerca de la frontera la penalización crece muy despacio (es cuadrática en la violación) y **siempre compensa violar un poco la restricción para disminuir $f$**». Además, en el Ejemplo 10.2 (p. 210) sobre una restricción de igualdad $h(\mathbf{x})=0$ muestra que en el mínimo de $F$ se cumple $\nabla f + 2\rho h \nabla h = \mathbf{0}$, de modo que $h(\mathbf{x}^*(\rho)) \propto 1/\rho \ne 0$ para todo $\rho$ finito (si $\lambda^* \ne 0$).
- **Interpretación del auditor:** El enunciado emplea con rigor «puede no garantizar» (cubriendo el caso general $\lambda^*\ne 0$ sin excluir el caso degenerado $\lambda^*=0$) y `b.` traduce fielmente el equilibrio $\nabla f + 2\rho h\nabla h = \mathbf{0}$.

### Análisis de las cuatro alternativas

- **b) (`Porque el término de penalización puede admitir una violación residual distinta de cero cuando existe un equilibrio con la función objetivo.`) — Opción marcada actualmente (`b`), correcta:**
  - Describe exactamente la condición $\nabla f + 2\rho h\nabla h = \mathbf{0}$ y la explicación textual de la p. 210; además el enunciado usa correctamente «puede no garantizar» (pues si por azar $\lambda^*=0$, sí se cumpliría).
- **a) (`Porque las funciones cuadráticas no pueden representar restricciones de igualdad.`) — Falsa según el temario:**
  - *Qué afirma:* incapacidad de representar igualdades con términos cuadráticos.
  - *Qué dice el temario:* la ec. (10.2) (p. 208) define precisamente $p_{\text{quadratic}}(\mathbf{x})$ incluyendo $\sum_{i=1}^\ell h_i(\mathbf{x})^2$, que solo se anula cuando $h_i(\mathbf{x})=0$.
  - *Posible condición de validez:* ninguna.
- **c) (`Porque el parámetro de penalización debe disminuir hasta hacerse negativo.`) — Falsa según el temario:**
  - *Qué afirma:* que $\rho$ decrece a negativo.
  - *Qué dice el temario:* $\rho > 0$ siempre crece ($\rho \leftarrow \gamma\rho \to \infty$, p. 209); si fuera negativo premiaría violar la restricción.
  - *Posible condición de validez:* ninguna.
- **d) (`Porque las restricciones de igualdad únicamente pueden resolverse mediante multiplicadores de Lagrange.`) — Falsa según el temario:**
  - *Qué afirma:* exclusividad («únicamente») de Lagrange para igualdades.
  - *Qué dice el temario:* las igualdades también se resuelven por sustitución directa (Cap. 6, Sec. 6.4.2, p. 132), penalización exacta $L_1$ con $\rho > \|\boldsymbol{\lambda}^*\|_\infty$ (p. 211) y Lagrangiano aumentado con $\rho$ finito (Sec. 10.2, pp. 211–213).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`).
- **Suficiencia del enunciado:** Sí; respaldada directamente por el Ejemplo 10.2 y la Sec. 10.1.3 (p. 210).

---

## P29

- **Página en `Parcial_2oh.pdf`:** p. 6
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.3 (*Métodos de ramificación y acotación*), pp. 189–191 (PDF pp. 67–69), Algoritmo 26; Capítulo 6, Definición 6.1, p. 126 (PDF p. 4).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Qué sucede si en el método de Ramificación y Acotación no se encuentra una solución entera en ninguna rama?
>
> a.Se vuelve a un nodo anterior que se haya descartado y se exploran los subproblemas de éste.
> b.Se ajustan las restricciones para relajar el problema.
> c.Se reinicia el método utilizando unas condiciones iniciales diferentes.
> d.El problema no tiene solución.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 189 (PDF p. 67) indica que el método realiza una «enumeración implícita» y en la p. 190 (PDF p. 68) demuestra que al ramificar «Ninguna solución entera se pierde, ya que cualquier entero cumple una de las dos condiciones [$x_i\le \lfloor x_i^*\rfloor$ o $x_i\ge\lceil x_i^*\rceil$]», descartándose nodos solo por infactibilidad o por no mejorar la incumbente entera ya existente.
- **Interpretación del auditor:** Si el algoritmo **termina** tras agotar todas las ramas de la cola sin haber hallado ninguna solución entera en ninguna rama, como ninguna rama pudo podarse por cota de una incumbente entera inexistente y ninguna partición pierde puntos enteros, queda demostrado que no hay puntos enteros factibles: el problema es infactible (no tiene solución, Def. 6.1, p. 126). Condicionada a: (1) asumir que el árbol termina en un número finito de pasos (p. ej. región acotada; en una región continua no acotada sin puntos enteros podría ramificar indefinidamente sin hallar solución entera y sin terminar), y (2) recordar que el pseudocódigo literal del Algoritmo 26 (p. 191) inicializa `x_best ← x` (posiblemente fraccionario) y no incluye explícitamente un mensaje de «infactible» al final.

### Análisis de las cuatro alternativas

- **d) (`El problema no tiene solución.`) — Opción marcada actualmente (`d`), correcta suponiendo terminación del árbol:**
  - Consecuencia matemática directa de las propiedades de partición exhaustiva entera e infactibilidad del método exacto (pp. 189–190).
- **a) (`Se vuelve a un nodo anterior que se haya descartado y se exploran los subproblemas de éste.`) — Falsa según el temario:**
  - *Qué afirma:* deshacer podas previas.
  - *Qué dice el temario:* los nodos descartados en la Sec. 9.3 (pp. 190–191) solo se descartan cuando su relajación lineal es infactible (luego ningún subproblema suyo tiene siquiera soluciones continuas) o cuando no mejoran una incumbente entera (imposible si nunca se encontró ninguna solución entera). No tiene sentido ni está contemplado reabrir nodos podados.
  - *Posible condición de validez:* ninguna en Ramificación y Acotación.
- **b) (`Se ajustan las restricciones para relajar el problema.`) — Falsa según el temario:**
  - *Qué afirma:* modificar las restricciones del problema original.
  - *Qué dice el temario:* el método exacto resuelve el problema dado (o informa infactibilidad), no altera el modelo de restricciones.
  - *Posible condición de validez:* ninguna como paso del método.
- **c) (`Se reinicia el método utilizando unas condiciones iniciales diferentes.`) — Falsa según el temario:**
  - *Qué afirma:* reiniciar desde otro punto inicial.
  - *Qué dice el temario:* Ramificación y Acotación es determinista, parte de la relajación lineal raíz única (Algoritmo 26, p. 191), y no depende de un punto inicial heurístico.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`, frente a `a`, `b`, `c` falsas).
- **Suficiencia del enunciado:** Condicionada a sobreentender que se exploró completamente el árbol hasta agotar las ramas (terminación finita).

---

## P30

- **Página en `Parcial_2oh.pdf`:** p. 6
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Introducción, p. 207 (PDF p. 85); Sección 10.1.2–10.1.3, pp. 209–211 (PDF pp. 87–89).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cuál es una limitación clave de los métodos de Penalización?
>
> a.Requieren que todas las restricciones sean lineales.
> b.La solución final depende críticamente del ajuste del parámetro de penalización.
> c.No pueden manejar restricciones de igualdad.
> d.Aumentan exponencialmente el tiempo de cómputo en problemas grandes.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 209 (PDF p. 87) se explica que un valor muy grande de $\rho$ genera «paredes muy abruptas en la frontera de la región, y el problema estaría muy mal condicionado: los métodos de descenso avanzarían muy despacio y los de Newton tendrían Hessianas casi singulares», por lo que debe ajustarse una secuencia creciente $\rho \leftarrow \gamma\rho$ (Algoritmo 27); y en la p. 210 (PDF p. 88) se comprueba que con $\rho$ pequeño la solución permanece infactible con error $O(1/\rho)$. En la p. 207 (PDF p. 85) se introduce el Lagrangiano aumentado precisamente «para evitar los problemas numéricos de las penalizaciones grandes».
- **Interpretación del auditor:** El ajuste secuencial y acotado de $\rho$ gobierna tanto la precisión frente a las restricciones como el condicionamiento numérico de cada subproblema sin restricciones.

### Análisis de las cuatro alternativas

- **b) (`La solución final depende críticamente del ajuste del parámetro de penalización.`) — Opción marcada actualmente (`b`), correcta:**
  - Resume el dilema central entre precisión/factibilidad (exige $\rho\to\infty$ en penalización cuadrática) y condicionamiento numérico (degrada el método sin restricciones si $\rho$ es muy grande), documentado en las pp. 207, 209–210.
- **a) (`Requieren que todas las restricciones sean lineales.`) — Falsa según el temario:**
  - *Qué afirma:* restricción exclusiva a lineales.
  - *Qué dice el temario:* en el Cuadro 6.1 (p. 129), ec. (10.2) (p. 208) y Ejemplo 10.2 (p. 210, $x_1^2+x_2^2-2=0$) se formulan para problemas *no lineales*.
  - *Posible condición de validez:* ninguna.
- **c) (`No pueden manejar restricciones de igualdad.`) — Falsa según el temario:**
  - *Qué afirma:* incapacidad para tratar igualdades.
  - *Qué dice el temario:* las ecuaciones (10.2) (p. 208) y (10.3) (p. 211) incluyen explícitamente $\sum_{i=1}^\ell h_i(\mathbf{x})^2$ y $\sum_{i=1}^\ell |h_i(\mathbf{x})|$ para igualdades.
  - *Posible condición de validez:* ninguna.
- **d) (`Aumentan exponencialmente el tiempo de cómputo en problemas grandes.`) — Falsa según el temario:**
  - *Qué afirma:* explosión exponencial intrínseca por tamaño.
  - *Qué dice el temario:* no enumeran combinaciones discretas como la programación entera (p. 189); resuelven una secuencia de minimizaciones continuas sin restricciones (pp. 209, 218), cuya limitación señalada es el mal condicionamiento al aumentar $\rho$, no un coste exponencial en $n$.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`).
- **Suficiencia del enunciado:** Sí; la dependencia de $\rho$ es la limitación principal explicada en el Cap. 10.

---

## P31

- **Página en `Parcial_2oh.pdf`:** p. 6
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.3, p. 129 (PDF p. 7); Capítulo 10, Introducción, p. 207 (PDF p. 85), Sección 10.1, p. 208 (PDF p. 86) y Sección 10.4, p. 218 (PDF p. 96).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Qué es un método de Penalización en optimización?
>
> a.Un enfoque que elimina restricciones al agregar variables auxiliares.
> b.Un método exclusivo para resolver problemas no convexos.
> c.Una técnica para transformar un problema con restricciones en uno sin restricciones.
> d.Una técnica para reducir el número de variables en un problema de optimización.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 129 (PDF p. 7) ubica los métodos de penalización en la estrategia 1: «Transformar el problema en uno (o una secuencia de problemas) sin restricciones». En la p. 208 (PDF p. 86) sustituye el problema restringido por $\min_{\mathbf{x}} f(\mathbf{x}) + \rho p(\mathbf{x})$. Y en la p. 218 (PDF p. 96) lo define textualmente: «Transforman el problema en una secuencia de problemas sin restricciones que se resuelven con otro método de minimización».
- **Interpretación del auditor:** «En uno sin restricciones» en `c.` sintetiza la transformación básica por subproblema de la p. 208 frente a distractores abiertamente falsos.

### Análisis de las cuatro alternativas

- **c) (`Una técnica para transformar un problema con restricciones en uno sin restricciones.`) — Opción marcada actualmente (`c`), correcta:**
  - Definición directa de las pp. 129, 207–208 y 218 (entendiendo que en la práctica se resuelve iterativamente para valores crecientes de $\rho$).
- **a) (`Un enfoque que elimina restricciones al agregar variables auxiliares.`) — Falsa según el temario:**
  - *Qué afirma:* que añade nuevas variables auxiliares.
  - *Qué dice el temario:* en la ec. (10.1) (p. 208), la penalización actúa sobre el mismo vector $\mathbf{x}\in\mathbb{R}^n$ modificando la función objetivo, sin agregar variables auxiliares (eso corresponde a variables de holgura/artificiales en PL o a $s_i$ en regresión $L_1$, Cap. 8).
  - *Posible condición de validez:* ninguna en los métodos de penalización de la Sec. 10.1.
- **b) (`Un método exclusivo para resolver problemas no convexos.`) — Falsa según el temario:**
  - *Qué afirma:* exclusividad para problemas no convexos.
  - *Qué dice el temario:* los Ejemplos 10.1 (p. 209), 10.2 (p. 210) y Figura 10.1 (p. 211) muestran penalización aplicada tanto a objetivos/regiones convexas como a problemas generales, sin exclusividad para no convexos.
  - *Posible condición de validez:* ninguna.
- **d) (`Una técnica para reducir el número de variables en un problema de optimización.`) — Falsa según el temario:**
  - *Qué afirma:* reducción dimensional del vector de variables.
  - *Qué dice el temario:* la sustitución directa reduce variables ($n\to n-1$, p. 132), pero la penalización conserva exactamente las $n$ variables de $\mathbf{x}$.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c`).
- **Suficiencia del enunciado:** Sí; corresponde a la definición del curso.

---

## P32

- **Página en `Parcial_2oh.pdf`:** p. 6
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 7, Introducción y Sección 7.1, pp. 141–146 (PDF pp. 19–24); Ejemplo 7.1, p. 143; Ejercicio 7.4, p. 154 (PDF p. 32).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cuál es el objetivo principal del método de los multiplicadores de Lagrange en problemas de optimización?
>
> a.Minimizar una función no lineal con múltiples variables.
> b.Resolver sistemas lineales de ecuaciones.
> c.Reducir la complejidad de un problema de optimización.
> d.Encontrar máximos y mínimos de una función sujeta a restricciones de igualdad.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 141 (PDF p. 19) introduce: «En este capítulo estudiamos primero el caso de restricciones de igualdad [...]». En el Ejemplo 7.1 (p. 143 / PDF p. 21) subraya: «La condición (7.2) la cumplen tanto los mínimos como los máximos». En la p. 144 (PDF p. 22) describe los pasos para hallar todos los puntos estacionarios y evaluarlos (o aplicar condiciones de segundo orden, p. 146) para identificar extremos, y en el Ejercicio 7.4 (p. 154 / PDF p. 32) clasifica mínimos y máximos sobre la restricción de igualdad.
- **Interpretación del auditor:** En los apuntes, hallar los candidatos estacionarios bajo igualdad constituye el método para encontrar extremos restringidos (máximos y mínimos), diferenciándolo claramente de la optimización sin restricciones (`a.`).

### Análisis de las cuatro alternativas

- **d) (`Encontrar máximos y mínimos de una función sujeta a restricciones de igualdad.`) — Opción marcada actualmente (`d`), correcta:**
  - Describe exactamente el alcance y finalidad de los multiplicadores de Lagrange en el Cap. 7 (pp. 141–146): localizar puntos candidatos a máximos y mínimos bajo restricciones de igualdad (con el matiz técnico de que $\nabla \mathcal{L}=\mathbf{0}$ da puntos estacionarios bajo regularidad que luego se evalúan/clasifican).
- **a) (`Minimizar una función no lineal con múltiples variables.`) — Falsa/incompleta:**
  - *Qué afirma:* minimizar una función multivariable sin mencionar restricciones de igualdad ni máximos.
  - *Qué dice el temario:* esa descripción corresponde al tema general de optimización *sin restricciones* (Parte I, Cap. 2–5), no al método específico de Lagrange (Cap. 7, cuyo rasgo esencial son las restricciones de igualdad).
  - *Posible condición de validez:* insuficiente frente a `d.`.
- **b) (`Resolver sistemas lineales de ecuaciones.`) — Falsa según el temario:**
  - *Qué afirma:* que resuelve sistemas lineales.
  - *Qué dice el temario:* el método transforma el problema restringido en el sistema $\nabla\mathcal{L}=\mathbf{0}$ —que en general es *no lineal* (p. ej. Ejemplo 7.2, p. 144)— como *medio* para optimizar, no tiene por fin resolver sistemas lineales.
  - *Posible condición de validez:* ninguna.
- **c) (`Reducir la complejidad de un problema de optimización.`) — Falsa según el temario:**
  - *Qué afirma:* simplificar/reducir variables o complejidad.
  - *Qué dice el temario:* añade una nueva variable multiplicadora $\lambda_i$ por cada restricción (sistema de $n+\ell$ ecuaciones e incógnitas, p. 145) y puede requerir resolver sistemas no lineales numéricamente (p. 144).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`).
- **Suficiencia del enunciado:** Sí; corresponde exactamente a la Sección 7.1.

---

## P34

- **Página en `Parcial_2oh.pdf`:** p. 7
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.2 (*Propiedades geométricas*), p. 162 (PDF p. 40), aplicado al Capítulo 9 (*Programación Entera*).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Qué significa que un problema de programación entera sea "no acotado"? Elige la opción más adecuada:
>
> a.Ninguna de las otras respuestas es correcta.
> b.Que tiene infinitas soluciones óptimas.
> c.Que no tiene solución factible.
> d.Que el valor de la función objetivo puede crecer o decrecer infinitamente.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En `Apuntes Tema 3.pdf`, el concepto se define en el Capítulo 8 (PL, Sec. 8.2, p. 162 / PDF p. 40): «**Solución no acotada**: la región no está acotada en la dirección de mejora de la función objetivo, que puede mejorarse indefinidamente». El Capítulo 9 (*Programación Entera*, pp. 187–205) no dedica un epígrafe propio a redefinir «no acotado».
- **Interpretación del auditor:** Extendido de manera natural a programación entera, un problema es no acotado cuando existen puntos enteros factibles en los que la función objetivo mejora indefinidamente: es decir, puede crecer hacia $+\infty$ si es un problema de *maximización* o decrecer hacia $-\infty$ si es de *minimización*. (En rigor, si en un problema de minimización $f$ pudiera crecer a $+\infty$ pero estuviera acotada inferiormente por $\ge 0$ sobre $\mathcal{X}$, el problema tendría mínimo finito y *no* sería «no acotado»; por tanto «crecer o decrecer infinitamente» debe leerse según el sentido min/max de optimización sobre puntos enteros factibles.)

### Análisis de las cuatro alternativas

- **d) (`Que el valor de la función objetivo puede crecer o decrecer infinitamente.`) — Opción marcada actualmente (`d`), correcta leyendo la dirección de mejora:**
  - Refleja la definición de la p. 162 trasladada a PE (crecer en maximización o decrecer en minimización sin cota finita sobre puntos enteros factibles).
- **a) (`Ninguna de las otras respuestas es correcta.`) — Falsa:**
  - *Por qué es incorrecta:* `d.` recoge adecuadamente la definición en el sentido estándar de la pregunta (y el enunciado además indica «Elige la opción más adecuada»).
- **b) (`Que tiene infinitas soluciones óptimas.`) — Falsa según el temario:**
  - *Qué afirma:* que no acotado equivale a infinitas soluciones óptimas.
  - *Qué dice el temario:* la Figura 8.2 (p. 162) distingue expresamente «Infinitas soluciones» (un mismo valor óptimo finito alcanzado en infinitos puntos, e.g. una semirrecta entera paralela al objetivo) de «Solución no acotada» (donde no existe ningún óptimo finito porque siempre se puede mejorar más).
  - *Posible condición de validez:* ninguna.
- **c) (`Que no tiene solución factible.`) — Falsa según el temario:**
  - *Qué afirma:* que no acotado equivale a infactible.
  - *Qué dice el temario:* la Definición 6.1 (p. 126) y la Figura 8.2 (p. 162) distinguen claramente «problema infactible» ($\mathcal{X}=\emptyset$) de «solución no acotada» (que requiere puntos factibles a lo largo de los cuales mejorar indefinidamente).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`).
- **Suficiencia del enunciado:** Condicionada a leer la definición del Cap. 8 trasladada al Cap. 9 y entender «crecer o decrecer» en la dirección de optimización (maximización o minimización) sobre soluciones enteras factibles.

---

## P35

- **Página en `Parcial_2oh.pdf`:** p. 7
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3 (*Métodos de punto interior*) y Figura 10.2, pp. 213–215 (PDF pp. 91–93); Ejemplo 10.5, p. 216 (PDF p. 94).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Qué ocurre con la función de barrera cuando x se aproxima a uno de los límites del intervalo?
>
> a.Se mantiene constante.
> b.Disminuye el valor de la función objetivo.
> c.Si el punto x sale del intervalo hace que vuelva a entrar en la región factible.
> d.Aumenta abruptamente el valor de la función objetivo.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 213 (PDF p. 91) se define que $p_{\text{barrier}}(\mathbf{x})$ «tiende a infinito cuando $\mathbf{x}$ se acerca a la frontera de alguna restricción». En la p. 214 (PDF p. 92): «cuando $g_j(\mathbf{x})\to 0^-$, ambas barreras tienden a $+\infty$». En la Figura 10.2 (p. 215 / PDF p. 93) se grafica el objetivo modificado $(x+1)^2 - \frac{1}{\rho}\log(x)$ creciendo asintóticamente hacia $+\infty$ al acercarse al límite $x=0$ (y en el Ejemplo 10.5 p. 216 / PDF p. 94 ocurre en ambos extremos de $|x|\le 2$ y $0\le x_k\le 1$).
- **Interpretación del auditor:** El enunciado dice «Aumenta abruptamente el valor de la función objetivo» (`d.`), cuando en estricto rigor la función objetivo *original* $f(\mathbf{x})$ no se altera; lo que diverge bruscamente hacia $+\infty$ es la *función barrera* $p_{\text{barrier}}$ y la *función objetivo modificada con la barrera* $f(\mathbf{x})+\frac{1}{\rho}p_{\text{barrier}}(\mathbf{x})$ (asumiendo minimización estándar y aproximación desde el interior).

### Análisis de las cuatro alternativas

- **d) (`Aumenta abruptamente el valor de la función objetivo.`) — Opción marcada actualmente (`d`), correcta leyendo «función objetivo modificada con la barrera»:**
  - Describe exactamente la gráfica de la Figura 10.2 (p. 215) al acercarse a un extremo del intervalo en el subproblema con barrera.
- **a) (`Se mantiene constante.`) — Falsa según el temario:**
  - *Qué afirma:* constancia en la frontera.
  - *Qué dice el temario:* $-\log(-g_j)$ y $-1/g_j$ tienden a $+\infty$ al acercarse a la frontera (pp. 213–214).
  - *Posible condición de validez:* ninguna.
- **b) (`Disminuye el valor de la función objetivo.`) — Falsa según el temario:**
  - *Qué afirma:* descenso del objetivo al acercarse al borde.
  - *Qué dice el temario:* en minimización el término positivo $+\frac{1}{\rho}p_{\text{barrier}}$ crece a $+\infty$ al acercarse a la frontera desde el interior (Figura 10.2, p. 215).
  - *Posible condición de validez:* ninguna en minimización estándar.
- **c) (`Si el punto x sale del intervalo hace que vuelva a entrar en la región factible.`) — Falsa según el temario:**
  - *Qué afirma:* que si $x$ sale fuera del intervalo, la barrera lo empuja de vuelta hacia el interior.
  - *Qué dice el temario:* la función barrera solo es continua *en el interior* y fuera vale $\infty$ o ni siquiera existe como logaritmo real (pp. 213–214); por eso la búsqueda en línea debe evitar salir del interior, ya que una vez fuera no hay gradiente definido para regresar (a diferencia de la penalización exterior).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`, frente a distractores claramente falsos).
- **Suficiencia del enunciado:** Condicionada a sobreentender que «función objetivo» en `d.` alude a la *función objetivo modificada con barrera* en minimización y aproximación desde el interior.

---

## P36

- **Página en `Parcial_2oh.pdf`:** p. 7
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Cuadro 6.1, p. 129 (PDF p. 7); Capítulo 10, Sección 10.3–10.4, pp. 213–218 (PDF pp. 91–96).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Qué tipos de problemas se pueden resolver con los métodos de Punto Interior? Elige la opción más adecuada:
>
> a.Todas las otras opciones son correctas.
> b.Problemas donde la función objetivo y las restricciones son lineales.
> c.Problemas donde la función objetivo y las restricciones son no lineales.
> d.Problemas donde la función objetivo es no lineal y las restricciones son lineales.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En el Cuadro 6.1 (p. 129 / PDF p. 7), la fila *Punto interior* indica: «Problemas: **Lineales y no lineales**; Variables: Reales». En la Sec. 10.3.1 (p. 216 / PDF p. 94) se destacan los métodos de punto interior «Para programación lineal» (complejidad polinómica de Karmarkar). En la Sec. 10.3.2 (p. 217 / PDF p. 95) se muestra `fmincon` (que utiliza punto interior por defecto) admitiendo simultáneamente restricciones lineales (`Ax <= b`, `lb <= x <= ub`, `Aeq x = beq`) y no lineales (`c(x) <= 0`, `ceq(x) = 0`) con objetivo no lineal. En la Sec. 10.4 (p. 218 / PDF p. 96) resume: «**Punto interior**: problemas no lineales (y lineales) con restricciones de desigualdad».
- **Interpretación del auditor:** Como todas las familias descritas en `b.`, `c.` y `d.` están cubiertas expresamente por punto interior en el temario, la instrucción «Elige la opción más adecuada» apunta sin ambigüedad a `a.`.

### Análisis de las cuatro alternativas

- **a) (`Todas las otras opciones son correctas.`) — Opción marcada actualmente (`a`), correcta:**
  - Los métodos de punto interior cubren los tres casos descritos en `b.`, `c.` y `d.` (variables reales con restricciones tratables, pp. 129, 216–218), y el enunciado pide expresamente «Elige la opción más adecuada».
- **b) (`Problemas donde la función objetivo y las restricciones son lineales.`) — Parcialmente cierta, pero incompleta:**
  - *Qué afirma:* que resuelven problemas lineales.
  - *Qué dice el temario:* cierto (pp. 129, 216, 218), pero deja fuera los casos no lineales de `c.` y `d.`, que también son resueltos explícitamente en la Sec. 10.3.
- **c) (`Problemas donde la función objetivo y las restricciones son no lineales.`) — Parcialmente cierta, pero incompleta:**
  - *Qué afirma:* que resuelven problemas no lineales.
  - *Qué dice el temario:* cierto (pp. 129, 217–218), pero omite `b.` y `d.`.
- **d) (`Problemas donde la función objetivo es no lineal y las restricciones son lineales.`) — Parcialmente cierta, pero incompleta:**
  - *Qué afirma:* que resuelven objetivos no lineales con restricciones lineales (como `Ejemplos 10.4` y `10.5`, pp. 214–216).
  - *Qué dice el temario:* cierto, pero es solo un subcaso frente a `a.` que los incluye a todos.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`, única que recoge todos los casos verdaderos ante la instrucción «Elige la opción más adecuada»).
- **Suficiencia del enunciado:** Sí; el Cuadro 6.1 (p. 129) y la Sec. 10.3–10.4 (pp. 216–218) respaldan directamente `b.`, `c.` y `d.`.

---

## P37

- **Página en `Parcial_2oh.pdf`:** p. 7
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.3 (*Métodos de ramificación y acotación*), pp. 189–191 (PDF pp. 67–69), Algoritmo 26.
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿En qué idea básica se fundamenta el método de Ramificación y Acotación? Elige la opción más adecuada:
>
> a.Todas las otras respuestas son correctas.
> b.Dividir el problema original en subproblemas más pequeños.
> c.Resolver los subproblemas de forma independiente.
> d.Eliminar los subproblemas que no pueden contener la solución óptima.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 189 (PDF p. 67): «El método de ramificación y acotación (*branch and bound*) [...] utiliza una estrategia de *divide y vencerás*. Se basa en dos operaciones: **Ramificación**: [...] dividimos el problema en dos subproblemas [...] En cada subproblema, la región factible se reduce. **Acotación**: [...] Si esta cota no mejora la mejor solución entera encontrada hasta el momento (la solución incumbente), el subproblema se descarta sin explorarlo». En la p. 190 (PDF p. 68) se añade el paso: «1. Se selecciona un subproblema de la cola y se resuelve su relajación lineal».
- **Interpretación del auditor:** `b.` y `d.` corresponden directamente a ramificación y acotación. El punto delicado recae en `c.` (*«Resolver los subproblemas de forma independiente»*): estrictamente hablando, las relajaciones lineales de cada subproblema son independientes entre sí al invocarse `linprog(c, A2, b2)` (Algoritmo 26, líneas 14 y 19, p. 191), **pero la decisión de podar o conservar subproblemas depende globalmente de la solución incumbente compartida `y_best`** (y de hecho se indica en la p. 192 que `y_best` puede haber cambiado mientras el subproblema esperaba en la cola). Por tanto, `a.` solo es única bajo una lectura laxa de `c.` como «resolver por separado la relajación lineal de cada subproblema en la estrategia *divide y vencerás*».

### Análisis de las cuatro alternativas

- **a) (`Todas las otras respuestas son correctas.`) — Opción marcada actualmente (`a`), correcta bajo lectura de `c.` como resolución separada de relajaciones:**
  - Agrupa los tres pilares descritos en las pp. 189–191: dividir por ramificación (`b.`), resolver cada relajación lineal (`c.`) y podar por acotación (`d.`).
- **b) (`Dividir el problema original en subproblemas más pequeños.`) — Parcialmente cierta, pero incompleta:**
  - *Qué afirma:* solo la ramificación.
  - *Qué dice el temario:* falta la acotación/poda (`d.`), sin la cual sería enumeración exhaustiva por árbol y no «Ramificación y Acotación» (p. 189).
- **c) (`Resolver los subproblemas de forma independiente.`) — Cierta solo parcialmente (en sentido laxo) e incompleta:**
  - *Qué afirma:* resolución independiente de subproblemas.
  - *Por qué es incorrecta por sí sola / observación:* omite tanto la ramificación como la acotación; y además, si se exigiera independencia *absoluta* sin estado compartido (`y_best`), incluso invalidaría `a.`. Bajo el lenguaje de *divide y vencerás* de la p. 189 (donde cada relajación se resuelve aparte con `linprog`), contribuye a `a.` sin bastar por sí sola.
- **d) (`Eliminar los subproblemas que no pueden contener la solución óptima.`) — Parcialmente cierta, pero incompleta:**
  - *Qué afirma:* solo la acotación/poda.
  - *Qué dice el temario:* omite la ramificación (`b.`), que es la que genera las ramas donde aplicar la acotación.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`, bajo lectura natural de *divide y vencerás* para `c.`).
- **Suficiencia del enunciado:** Condicionada a leer «de forma independiente» en `c.` como resolución individual de cada subproblema relajado con `linprog`, obviando el acoplamiento mediante la incumbente compartida `y_best`.

---

## P38

- **Página en `Parcial_2oh.pdf`:** p. 7
- **Clave actual en la aplicación:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Introducción, p. 187 (PDF p. 65); Sección 9.1, p. 188 (PDF p. 66); Sección 9.3, pp. 189–191 (PDF pp. 67–69); Notas, p. 205 (PDF p. 83).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cómo se puede utilizar la programación lineal para resolver problemas de optimización con variables enteras?
>
> a.Relajando el problema a un problema de programación lineal estándar y luego utilizando técnicas de ramificación y acotación.
> b.Utilizando el método Simplex.
> c.Utilizando un método de gradiente conjugado.
> d.La programación lineal no se puede utilizar para resolver problemas con variables enteras.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 187 (PDF p. 65) escribe literalmente: «existen métodos muy eficaces en la práctica, basados en resolver una secuencia de problemas lineales con métodos continuos como el Simplex. El más importante es el método de ramificación y acotación». En las pp. 188–191 desarrolla primero la relajación lineal y luego el Algoritmo 26 usando `linprog` en forma estándar (`c, A, b`). En las Notas de la p. 205 (PDF p. 83) cita la excepción particular de matrices totalmente unimodulares con $\mathbf{b}$ entero, donde la relajación ya da vértices enteros.
- **Interpretación del auditor:** La respuesta `a.` describe exactamente el procedimiento estándar del Cap. 9 (relajación en forma estándar + ramificación y acotación), mientras el Simplex aislado (`b.`) no garantiza integralidad en problemas generales.

### Análisis de las cuatro alternativas

- **a) (`Relajando el problema a un problema de programación lineal estándar y luego utilizando técnicas de ramificación y acotación.`) — Opción marcada actualmente (`a`), correcta:**
  - Reproduce fielmente el enfoque completo del Capítulo 9 (pp. 187–191), incluyendo el uso del Algoritmo 26 sobre forma estándar `Ax <= b`. *(Matiz menor: el problema original también debe tener objetivo y restricciones lineales para usar relajación lineal, lo cual es el foco del Cap. 9.)*
- **b) (`Utilizando el método Simplex.`) — Falsa en general según el temario:**
  - *Qué afirma:* que basta aplicar el método Simplex directamente.
  - *Qué dice el temario:* la Sec. 9.2 (pp. 188–189) demuestra que resolver la relajación continua con Simplex da en general soluciones fraccionarias y que incluso redondearlas falla; el Simplex por sí solo no resuelve problemas enteros generales (solo actúa como subrutina dentro de ramificación y acotación, salvo en el caso muy particular de matrices totalmente unimodulares con $\mathbf{b}$ entero, p. 205).
  - *Posible condición de validez:* insuficiente frente a `a.` como respuesta general.
- **c) (`Utilizando un método de gradiente conjugado.`) — Falsa según el temario:**
  - *Qué afirma:* usar gradiente conjugado.
  - *Qué dice el temario:* ni es un algoritmo de programación lineal ni resuelve variables enteras.
  - *Posible condición de validez:* ninguna.
- **d) (`La programación lineal no se puede utilizar para resolver problemas con variables enteras.`) — Falsa según el temario:**
  - *Qué afirma:* incompatibilidad total entre PL y PE.
  - *Qué dice el temario:* precisamente la p. 187 explica que la PL dentro de ramificación y acotación es el método principal de resolución exacta de PLE/PLEM.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`a`).
- **Suficiencia del enunciado:** Sí; corresponde exactamente al contenido del Cap. 9.

---

## P39

- **Página en `Parcial_2oh.pdf`:** p. 8
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.2 (*Elección de la variable que entra*), p. 168 (PDF p. 46); Algoritmo 25, p. 169 (PDF p. 47); Ejemplo 8.4, pp. 170–171 (PDF pp. 48–49).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> En el método Simplex, ¿qué representa la fila de la función objetivo (Z) en cada iteración?
>
> a.El número de iteraciones realizadas hasta el momento.
> b.El valor de las variables básicas actuales.
> c.Las tasas de cambio del valor de Z con respecto a las variables no básicas.
> d.Los coeficientes originales de las restricciones.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 168 (PDF p. 46): «Añadimos a la tabla una fila con los coeficientes de la función objetivo, que mantenemos expresada en función de las variables no básicas, aplicándole también las operaciones de pivoteo. Los coeficientes de esta fila, $c_j$, se denominan *costes reducidos*, y son nulos para las variables básicas. Si un coste reducido es negativo, $c_q < 0$, aumentar $x_q$ disminuye la función objetivo».
- **Interpretación del auditor (matemática):** Al estar escrita como $Z = z_{\text{actual}} + \sum_{j\in\mathcal{V}} c_j x_j$, cada coeficiente $c_j = \partial Z / \partial x_j$ mide exactamente la tasa de cambio de $Z$ por unidad de incremento de la variable no básica $x_j$ (y vale $0$ para las básicas; la última columna almacena $-z_{\text{actual}}$).

### Análisis de las cuatro alternativas

- **c) (`Las tasas de cambio del valor de Z con respecto a las variables no básicas.`) — Opción marcada actualmente (`c`), correcta:**
  - Describe con rigor matemático el significado de los costes reducidos en la fila objetivo de cada tabla Simplex (p. 168).
- **a) (`El número de iteraciones realizadas hasta el momento.`) — Falsa según el temario:**
  - *Qué afirma:* contador de iteraciones.
  - *Qué dice el temario:* esa información no figura en la tabla Simplex (pp. 168–170).
  - *Posible condición de validez:* ninguna.
- **b) (`El valor de las variables básicas actuales.`) — Falsa según el temario:**
  - *Qué afirma:* que en la fila objetivo se leen los valores de $\mathbf{x}_{\mathcal{B}}$.
  - *Qué dice el temario:* los valores actuales de las variables básicas se leen en la **columna del lado derecho $\mathbf{b}$** ($y_{i0}$, pp. 167, 170), no en la fila de costes reducidos (donde las variables básicas tienen coeficiente $0$).
  - *Posible condición de validez:* ninguna.
- **d) (`Los coeficientes originales de las restricciones.`) — Falsa según el temario:**
  - *Qué afirma:* coeficientes iniciales de $\mathbf{A}$.
  - *Qué dice el temario:* la fila objetivo parte de $\mathbf{c}^\top$ y se actualiza en cada iteración ($\mathbf{c}\leftarrow \mathbf{c} - c_q\mathbf{A}_p$, Algoritmo 25 p. 169); no contiene los coeficientes originales de las restricciones.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c`).
- **Suficiencia del enunciado:** Sí; respaldada directamente por la Sec. 8.4.2 (p. 168).

---

## P40

- **Página en `Parcial_2oh.pdf`:** p. 8
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.2 (*Propiedades geométricas*), pp. 161–162 (PDF pp. 39–40), Figura 8.2; Ejercicio 8.3, p. 180 (PDF p. 58).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Qué garantiza la existencia de una solución óptima en programación lineal?
>
> a.Que las variables sean todas mayores o iguales a cero.
> b.Que las restricciones sean relaciones de igualdad.
> c.Que la función objetivo sea continua.
> d.Que la región factible sea acotada y no vacía.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 161 (PDF p. 39) define la región factible como intersección finita de semiespacios e hiperplanos (llamándola *politopo* si es acotada). En la p. 162 (PDF p. 40, Figura 8.2) clasifica todos los resultados posibles de un PL: *solución única*, *infinitas soluciones*, *solución no acotada* y *problema infactible*.
- **Interpretación del auditor (matemática, complementaria al texto):** Cada restricción lineal ($\mathbf{w}_i^\top\mathbf{x}\le b_i$ o $=b_k$) define un conjunto cerrado en $\mathbb{R}^n$, por lo que su intersección finita es siempre cerrada. Si además es **no vacía y acotada** (`d.`), es un subconjunto **compacto no vacío** de $\mathbb{R}^n$. Como toda función objetivo lineal $\mathbf{c}^\top\mathbf{x}$ es continua, por el teorema de Weierstrass alcanza necesariamente un mínimo y un máximo finitos (quedan eliminados los únicos dos casos sin óptimo de la Fig. 8.2: infactible y no acotado). Es condición *suficiente* (si no es acotada puede igualmente tener óptimo en la dirección elegida, p. ej. Ejercicio 8.3 p. 180).

### Análisis de las cuatro alternativas

- **d) (`Que la región factible sea acotada y no vacía.`) — Opción marcada actualmente (`d`), correcta:**
  - Garantiza existencia de solución óptima finita en todo PL al eliminar simultáneamente infactibilidad ($\mathcal{X}=\emptyset$) y no acotación (Fig. 8.2, p. 162).
- **a) (`Que las variables sean todas mayores o iguales a cero.`) — Falsa según el temario:**
  - *Qué afirma:* $\mathbf{x}\ge\mathbf{0}$ garantiza óptimo.
  - *Qué dice el temario:* en la p. 162 (Fig. 8.2), incluso con $\mathbf{x}\ge\mathbf{0}$ el problema puede ser infactible (e.g. $x_1\le -1, x_1\ge 0$) o no acotado (e.g. $\max x_1$ s.a. $x_1\ge 0$).
  - *Posible condición de validez:* ninguna.
- **b) (`Que las restricciones sean relaciones de igualdad.`) — Falsa según el temario:**
  - *Qué afirma:* que tener igualdades garantiza óptimo.
  - *Qué dice el temario:* $\mathbf{Ax}=\mathbf{b}$ puede ser un sistema incompatible (infactible, sin solución) o permitir mejorar infinitamente a lo largo de una recta no acotada en $\mathbf{x}$.
  - *Posible condición de validez:* ninguna.
- **c) (`Que la función objetivo sea continua.`) — Falsa según el temario:**
  - *Qué afirma:* continuidad del objetivo.
  - *Qué dice el temario:* toda función lineal $\mathbf{c}^\top\mathbf{x}$ es ya continua en $\mathbb{R}^n$, y pese a ello existen PL infactibles y PL no acotados sin solución óptima (Fig. 8.2, p. 162).
  - *Posible condición de validez:* ninguna por sí sola (necesita además región compacta no vacía, `d.`).

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`).
- **Suficiencia del enunciado:** Sí; es la condición suficiente estándar sobre el conjunto factible coherente con la Figura 8.2 (p. 162).

---

## P43

- **Página en `Parcial_2oh.pdf`:** p. 8
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.6 (*Aplicación: regresión lineal robusta*), p. 175 (PDF p. 53); Sección 8.6.3, pp. 176–177 (PDF pp. 54–55); Ejemplo 8.6 y Figura 8.3, p. 178 (PDF p. 56).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Cómo afecta un valor atípico en los datos a la regresión basada en la norma L1?
>
> a.Modifica la función objetivo.
> b.Tiene más influencia que en L2.
> c.Tiene menos influencia que en L2.
> d.Los valores atípicos no se tienen en cuenta al optimizar con L1.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 175 (PDF p. 53) explica: «El ajuste de un modelo por mínimos cuadrados minimiza la suma de los cuadrados de los residuos, es decir, la norma $L_2$ del vector de errores. Es la opción más habitual [...], pero es muy sensible a los datos atípicos (*outliers*): un error grande pesa mucho al elevarse al cuadrado, y unos pocos puntos erróneos pueden desplazar mucho la solución. Una alternativa más robusta es minimizar la norma $L_1$, la suma de los valores absolutos de los residuos». En el Ejemplo 8.6 y Figura 8.3 (p. 178 / PDF p. 56) verifica que «la regresión $L_1$ prácticamente ignora los datos atípicos y recupera la recta original. Los mínimos cuadrados se desvían notablemente hacia los datos atípicos».
- **Interpretación del auditor:** La opción `c.` recoge directamente la tesis principal de la Sec. 8.6. No obstante, la opción `a.` (*«Modifica la función objetivo»*) merece análisis riguroso: en la función objetivo no linealizada $\sum_{i=1}^N |ax_i+b-y_i|$, perturbar un dato $(x_k,y_k)$ o añadir un nuevo dato sí modifica la expresión numérica que se minimiza (aunque en la formulación PL de las pp. 176–177 el vector $\mathbf{f}=(0,0,1,\dots,1)^\top$ no cambia al perturbar $y_k$, cambiando solo el lado derecho $\mathbf{b}$); en cualquier caso, `a.` no explica el *efecto* característico de un atípico en $L_1$ y resulta una afirmación trivial aplicable a cualquier regresión. Aun así, por esa verdad literal trivial de `a.` en $\sum |r_i|$, conviene marcarla como `UNICIDAD_CONDICIONADA` al sentido comparativo de sensibilidad sobre el ajuste.

### Análisis de las cuatro alternativas

- **c) (`Tiene menos influencia que en L2.`) — Opción marcada actualmente (`c`), correcta:**
  - Resume la propiedad central demostrada en las pp. 175 y 178: crecer linealmente ($|r_i|$) hace que los atípicos desplacen mucho menos la solución que en mínimos cuadrados ($r_i^2$).
- **a) (`Modifica la función objetivo.`) — Verdadera solo en sentido literal trivial, pero no responde al comportamiento específico ni explica cómo afecta en $L_1$:**
  - *Qué afirma:* que cambia la función objetivo.
  - *Qué dice el temario:* en la formulación PL (pp. 176–177) $\mathbf{f}=(0,0,1,\dots,1)^\top$ ni siquiera depende de $y_k$ cuando se perturba un punto existente (cambia $\mathbf{b}$), aunque la suma $\sum |ax_i+b-y_i|$ sí cambie de valor. Como respuesta al efecto de un *outlier* en $L_1$, resulta irrelevante e inespecífica frente a `c.`.
  - *Posible condición de validez:* solo en sentido puramente algebraico trivial («cambiar un dato cambia la función de pérdida»), insuficiente como explicación del efecto de un *outlier* en regresión $L_1$.
- **b) (`Tiene más influencia que en L2.`) — Falsa según el temario:**
  - *Qué afirma:* mayor sensibilidad en $L_1$ que en $L_2$.
  - *Qué dice el temario:* es exactamente lo contrario: en $L_2$ los errores grandes se elevan al cuadrado y pesan mucho más (pp. 175, 178).
  - *Posible condición de validez:* ninguna.
- **d) (`Los valores atípicos no se tienen en cuenta al optimizar con L1.`) — Falsa según el temario:**
  - *Qué afirma:* que el algoritmo excluye o ignora completamente los datos atípicos en el planteamiento.
  - *Qué dice el temario:* todos los $N$ datos $\{(x_i,y_i)\}_{i=1}^N$ están incluidos en la suma $\sum_{i=1}^N s_i$ y en las $2N$ restricciones (p. 176–177); la p. 178 usa el adverbio matizado «*prácticamente* ignora» respecto al desplazamiento de la recta ajustada, no los descarta del optimizador (basta imaginar un atípico en $x_k$ muy extremo o muchos atípicos acumulados en el mismo lado).
  - *Posible condición de validez:* ninguna como regla general de optimización.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c` como respuesta de contenido del temario; `a` solo es una trivialidad algebraica ajena al sentido de la pregunta y falsa para $\mathbf{f}$ en el PL al perturbar $y_k$).
- **Suficiencia del enunciado:** Condicionada a leer «cómo afecta» en sentido de sensibilidad del ajuste (descartando la lectura trivial de `a.`).

---

## P44

- **Página en `Parcial_2oh.pdf`:** pp. 8–9
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.5 (*Casos especiales y eficiencia*), p. 173 (PDF p. 51).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Qué sucede en el método Simplex cuando una variable no básica presenta un coste reducido igual a cero en una solución básica óptima?
>
> a.El problema necesariamente presenta una solución no acotada.
> b.Puede existir una solución óptima alternativa, aunque no necesariamente distinta en el espacio de soluciones.
> c.La solución básica actual deja de ser factible.
> d.El algoritmo debe finalizar porque se ha producido una degeneración.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 173 (PDF p. 51) se distinguen tres casos especiales:
  - *Soluciones múltiples:* «si en la tabla óptima alguna variable no básica tiene coste reducido nulo, puede entrar en la base sin cambiar el valor de la función objetivo, y el problema tiene infinitas soluciones».
  - *Problema no acotado:* «se detecta cuando la columna de la variable que entra no tiene ningún elemento positivo» (con $c_q<0$ al buscar mejora, p. 168–169).
  - *Degeneración:* «si alguna variable básica vale cero ($b_p = 0$), el pivoteo cambia la base sin moverse de vértice ni mejorar la función objetivo».
- **Interpretación del auditor (matemática):** Si la variable no básica con $c_q=0$ entra en la base: (1) si tiene $b_p/a_{pq}>0$ para algún $a_{pq}>0$, produce otro vértice distinto $\mathbf{x}'\ne\mathbf{x}^*$ con igual $z^*$ (soluciones óptimas infinitas); (2) si el pivote elegido es degenerado ($b_p=0$), produce *otra base* óptima con el *mismo punto* $\mathbf{x}^*$ en el espacio de soluciones; y (3) si ningún $a_{iq}>0$, tampoco hay vértice distinto en esa columna (hay una semirrecta de óptimo igual). Por eso la formulación «Puede existir una solución óptima alternativa, aunque no necesariamente distinta en el espacio de soluciones» (`b.`) es sumamente precisa.

### Análisis de las cuatro alternativas

- **b) (`Puede existir una solución óptima alternativa, aunque no necesariamente distinta en el espacio de soluciones.`) — Opción marcada actualmente (`b`), correcta:**
  - Captura simultáneamente la existencia posible de óptimos alternativos (base distinta) y el matiz exacto de degeneración ($b_p=0$) en que el punto $\mathbf{x}^*$ no cambia.
- **a) (`El problema necesariamente presenta una solución no acotada.`) — Falsa según el temario:**
  - *Qué afirma:* que el problema es no acotado («necesariamente»).
  - *Qué dice el temario:* la no acotación ocurre cuando un coste reducido es *negativo* ($c_q<0$) y toda la columna $q$ cumple $a_{iq}\le 0$ (pp. 168–169, 173); en una tabla óptima ya $c_j\ge 0$ para todo $j$ y el objetivo está acotado al óptimo actual.
  - *Posible condición de validez:* ninguna.
- **c) (`La solución básica actual deja de ser factible.`) — Falsa según el temario:**
  - *Qué afirma:* pérdida de factibilidad.
  - *Qué dice el temario:* la solución básica óptima sigue siendo factible ($\mathbf{x}_{\mathcal{B}}\ge\mathbf{0}$), y cualquier pivoteo por cociente mínimo mantiene la factibilidad.
  - *Posible condición de validez:* ninguna.
- **d) (`El algoritmo debe finalizar porque se ha producido una degeneración.`) — Falsa según el temario:**
  - *Qué afirma:* que $c_q=0$ en una no básica significa degeneración y fuerza parada por ese motivo.
  - *Qué dice el temario:* primero, un coste reducido nulo en no básica indica posibles *bases/soluciones múltiples*, mientras que la *degeneración* consiste en que una variable *básica* valga $0$ ($b_p=0$, p. 173); segundo, el algoritmo ya está en parada porque la solución es óptima ($c_j\ge 0$ para todo $j$, p. 168), no porque haya degeneración.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`).
- **Suficiencia del enunciado:** Sí; `b.` recoge cuidadosamente «Puede» y «no necesariamente distinta».

---

## P45

- **Página en `Parcial_2oh.pdf`:** p. 9
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 7, Secciones 7.1.2 y 7.1.3 (*El Lagrangiano* y *Varias restricciones de igualdad*), pp. 143–145 (PDF pp. 21–23); Teorema 7.1, p. 144 (PDF p. 22).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Qué condiciones se deben cumplir para que un punto sea un punto crítico de la función Lagrangiana?
>
> a.Las restricciones deben ser no lineales.
> b.Las derivadas parciales del Lagrangiano con respecto a todas las variables y los multiplicadores de Lagrange deben ser iguales a cero.
> c.La función objetivo debe ser igual a cero.
> d.La función objetivo debe ser convexa.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 143 (PDF p. 21) escribe: «Si buscamos los puntos estacionarios del Lagrangiano, $\nabla\mathcal{L}(\mathbf{x},\lambda)=\mathbf{0}$, obtenemos $\nabla_{\mathbf{x}}\mathcal{L}=\nabla f(\mathbf{x})-\lambda\nabla h(\mathbf{x})=\mathbf{0}$ y $\frac{\partial\mathcal{L}}{\partial\lambda}=-h(\mathbf{x})=0$». En la p. 144 (PDF p. 22, paso 2): «Calcular sus derivadas parciales respecto a cada variable y al multiplicador e igualarlas a cero». Y en la p. 145 (PDF p. 23) lo generaliza a $\ell$ igualdades y multiplicadores $\boldsymbol{\lambda}$. («Punto crítico» es el término equivalente tradicional de «punto estacionario», asumiendo existencia de derivadas de primer orden para el Lagrangiano clásico de igualdades.)
- **Interpretación del auditor:** La opción `b.` coincide literalmente con el paso 2 de la p. 144, mientras el resto de opciones impone requisitos ajenos o falsos.

### Análisis de las cuatro alternativas

- **b) (`Las derivadas parciales del Lagrangiano con respecto a todas las variables y los multiplicadores de Lagrange deben ser iguales a cero.`) — Opción marcada actualmente (`b`), correcta:**
  - Definición exacta de $\nabla\mathcal{L}(\mathbf{x},\boldsymbol{\lambda})=\mathbf{0}$ de las pp. 143–145. *(Nota menor: para desigualdades KKT, Sec. 7.3 p. 148, la condición sobre $\mu_j$ pasa a ser $\mu_j\ge 0, g_j\le 0, \mu_j g_j=0$.)*
- **a) (`Las restricciones deben ser no lineales.`) — Falsa según el temario:**
  - *Qué afirma:* obligatoriedad de restricciones no lineales.
  - *Qué dice el temario:* en el Ejemplo 7.3 (p. 145 / PDF p. 23) se aplica Lagrange a dos restricciones lineales (planos $x_1+x_2+x_3=4$ y $x_1-x_2-x_3=3$).
  - *Posible condición de validez:* ninguna.
- **c) (`La función objetivo debe ser igual a cero.`) — Falsa según el temario:**
  - *Qué afirma:* $f(\mathbf{x})=0$.
  - *Qué dice el temario:* se anulan las derivadas parciales del Lagrangiano $\nabla\mathcal{L}=\mathbf{0}$, no el valor de $f$ (pp. 143–145).
  - *Posible condición de validez:* ninguna.
- **d) (`La función objetivo debe ser convexa.`) — Falsa según el temario:**
  - *Qué afirma:* requerimiento de convexidad de $f$.
  - *Qué dice el temario:* el Teorema 7.1 (p. 144) y las pp. 143–145 solo requieren derivadas continuas (en el Ejemplo 7.2 p. 144 la función objetivo es no convexa).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`).
- **Suficiencia del enunciado:** Sí; corresponde literalmente a la definición de punto estacionario/crítico del Lagrangiano (pp. 143–145).

---

## P46

- **Página en `Parcial_2oh.pdf`:** p. 9
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.3, p. 190 (PDF p. 68) y Ejemplo 9.3, pp. 192–193 (PDF pp. 70–71).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> En el método de Ramificación y Acotación aplicado a un problema de maximización, ¿qué consecuencia tiene que la relajación lineal de un nodo proporcione un valor objetivo inferior o igual al de la mejor solución entera conocida?
>
> a.El nodo debe seguir dividiéndose porque todavía puede contener soluciones enteras.
> b.El nodo puede descartarse porque no puede proporcionar una solución que mejore la mejor solución entera conocida.
> c.El nodo debe considerarse automáticamente como una solución entera óptima.
> d.Es necesario modificar las restricciones originales para obtener una nueva relajación lineal.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 190 (PDF p. 68): «Si esta cota no mejora la mejor solución entera encontrada hasta el momento (la solución incumbente), el subproblema se descarta sin explorarlo, junto con todos los subproblemas que se generarían a partir de él». En el Ejemplo 9.3 (pp. 192–193 / PDF pp. 70–71, maximización): «el valor de cada relajación es una cota superior del valor entero en esa rama», y al obtener $z=410 < 420$ (LP6) y $z=400 < 420$ (LP7), ambos nodos «Se acotan».
- **Interpretación del auditor:** Aquí el enunciado sí explicita «aplicado a un problema de maximización» y usa «puede descartarse» (armonizando perfectamente con la búsqueda de una solución óptima también en igualdad $\le$).

### Análisis de las cuatro alternativas

- **b) (`El nodo puede descartarse porque no puede proporcionar una solución que mejore la mejor solución entera conocida.`) — Opción marcada actualmente (`b`), correcta:**
  - Describe exactamente la poda por cota en maximización (pp. 190, 192–193).
- **a) (`El nodo debe seguir dividiéndose porque todavía puede contener soluciones enteras.`) — Falsa según el temario:**
  - *Qué afirma:* obligación de seguir ramificando.
  - *Qué dice el temario:* aunque contenga puntos enteros, su valor máximo entero es $\le$ que la relajación lineal del nodo, que a su vez es $\le$ que la incumbente ya conocida; por tanto no puede mejorarla y se poda (p. 190, 193).
  - *Posible condición de validez:* solo si se buscasen *todas* las soluciones óptimas empatadas en caso de igualdad exacta; pero no contradice que *pueda* descartarse buscando el óptimo (`b.`).
- **c) (`El nodo debe considerarse automáticamente como una solución entera óptima.`) — Falsa según el temario:**
  - *Qué afirma:* que el nodo es automáticamente solución entera óptima.
  - *Qué dice el temario:* la relajación de un nodo acotado puede ser fraccionaria o estrictamente peor ($<$) que la incumbente (pp. 190, 193).
  - *Posible condición de validez:* ninguna.
- **d) (`Es necesario modificar las restricciones originales para obtener una nueva relajación lineal.`) — Falsa según el temario:**
  - *Qué afirma:* alterar las restricciones originales.
  - *Qué dice el temario:* las restricciones originales nunca se cambian al podar un nodo.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`).
- **Suficiencia del enunciado:** Sí; especifica maximización y formula «puede descartarse» con total exactitud.

---

## P47

- **Página en `Parcial_2oh.pdf`:** p. 9
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.4.2 (*Sustitución directa*), Ejemplo 6.4 y limitaciones, pp. 132–135 (PDF pp. 10–13).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> Cuando aplicamos el método de Sustitución Directa, ¿qué ocurre si la función resultante después de la sustitución es más compleja que la original?
>
> a.La restricción es irrelevante y se elimina.
> b.La solución óptima del problema original no se puede calcular a partir de la solución del problema transformado.
> c.El problema puede requerir otros métodos de optimización.
> d.No se puede resolver el problema.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En el Ejemplo 6.4 (pp. 133–134 / PDF pp. 11–12), tras despejar de una restricción cuadrática, la función resultante sube de grado 2 a grado 4 (ecuación cúbica). En las limitaciones de las pp. 134–135 (PDF pp. 12–13), tras señalar casos en que no es posible despejar o aparecen múltiples ramas y raíces, el profesor concluye literalmente: «Los multiplicadores de Lagrange, que estudiaremos en el próximo capítulo, resuelven estos problemas tratando todas las variables por igual y sin necesidad de despejar ninguna».
- **Interpretación del auditor:** Cuando la función transformada resulta difícil de resolver analíticamente, corresponde cambiar a métodos numéricos o técnicas alternativas con restricciones (`c.`).

### Análisis de las cuatro alternativas

- **c) (`El problema puede requerir otros métodos de optimización.`) — Opción marcada actualmente (`c`), correcta:**
  - Refleja con exactitud la conclusión de las pp. 134–135 (empleo de métodos sin restricciones numéricos sobre la transformada si es manejable, o métodos con restricciones como Lagrange/penalización/punto interior si la sustitución resulta inabordable).
- **a) (`La restricción es irrelevante y se elimina.`) — Falsa según el temario:**
  - *Qué afirma:* descartar la restricción como irrelevante.
  - *Qué dice el temario:* la restricción sigue definiendo el conjunto factible $\mathcal{X}$; ignorarla cambia el problema y puede conducir a un mínimo infactible (Cap. 6, pp. 126–128).
  - *Posible condición de validez:* ninguna.
- **b) (`La solución óptima del problema original no se puede calcular a partir de la solución del problema transformado.`) — Falsa según el temario:**
  - *Qué afirma:* imposibilidad de recuperar $\mathbf{x}^*$ si la expresión resulta más compleja.
  - *Qué dice el temario:* si la sustitución es algebraicamente equivalente, la ecuación (6.5) (p. 132) y las ramas de la p. 135 permiten siempre recuperar la variable despejada tras minimizar la función transformada (Ejemplo 6.4, p. 134), con independencia de que su fórmula sea más larga.
  - *Posible condición de validez:* ninguna.
- **d) (`No se puede resolver el problema.`) — Falsa según el temario:**
  - *Qué afirma:* irresolubilidad absoluta.
  - *Qué dice el temario:* una mayor complejidad algebraica no implica inexistencia de solución ni imposibilidad de resolverlo mediante métodos numéricos o con restricciones (p. 135).
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c`).
- **Suficiencia del enunciado:** Sí; respaldada directamente por la Sec. 6.4.2 (pp. 133–135).

---

## P48

- **Página en `Parcial_2oh.pdf`:** p. 9
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Introducción, p. 187 (PDF p. 65); Sección 9.5, p. 195 (PDF p. 73); Ejercicios, pp. 198–204 (PDF pp. 76–82); Notas, p. 205 (PDF p. 83).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿En qué tipo de aplicaciones se podría utilizar la programación entera? Elige la opción más adecuada:
>
> a.Gestión de inventario.
> b.Planificación de la producción.
> c.Logística y transporte.
> d.Todas las otras respuestas son correctas.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 187 (PDF p. 65) cita expresamente «el número de mesas que fabrica una carpintería, el número de trabajadores que se contratan o el número de camiones que se envían a un destino» y enumera: «**logística**, planificación de horarios, diseño de redes, finanzas y en muchos problemas combinatorios». En los ejercicios del capítulo figuran planificación de la producción (mesas en Ejercicio 9.2 p. 198, vehículos en Ejercicio 9.13 p. 203, juguetes en plantas en Ejercicio 9.14 pp. 203–204) y problemas de **transporte** (Notas, p. 205 / PDF p. 83). Sin embargo, el término literal **«Gestión de inventario»** (`a.`) no aparece en el texto del Capítulo 9 (aunque sí modelos con costes fijos y lotes enteros/binarios, p. 195 / PDF p. 73).
- **Interpretación del auditor:** Como `b.` (*Planificación de la producción*) y `c.` (*Logística y transporte*) están ambas explícitamente presentes en el Capítulo 9 y la gestión de inventario (`a.`) es una aplicación adicional clásica modelable mediante programación entera (cantidades discretas de pedido/stock, decisiones binarias de reposición y costes fijos con $M$ grande, cf. p. 195), solo `d.` engloba todas. Queda diferenciada expresamente la evidencia literal del Cap. 9 (`b.`, `c.`) frente al conocimiento estándar adicional (`a.`), con advertencia previa en la aplicación.

### Análisis de las cuatro alternativas

- **d) (`Todas las otras respuestas son correctas.`) — Opción marcada actualmente (`d`), correcta con apoyo estándar del dominio en `a.`:**
  - Engloba `a.`, `b.` y `c.`; `b.` y `c.` son literales en el Cap. 9 y `a.` es una aplicación indiscutible de PE/PLEM en investigación operativa.
- **a) (`Gestión de inventario.`) — Parcialmente cierta, pero incompleta:**
  - *Por qué es incorrecta por sí sola:* no puede elegirse exclusivamente porque `b.` y `c.` están explícitamente en el temario (pp. 187, 198, 203–205).
- **b) (`Planificación de la producción.`) — Parcialmente cierta, pero incompleta:**
  - *Por qué es incorrecta por sí sola:* aunque aparece en pp. 187, 198 y 203–204, también `c.` aparece expresamente en pp. 187 y 205.
- **c) (`Logística y transporte.`) — Parcialmente cierta, pero incompleta:**
  - *Por qué es incorrecta por sí sola:* aunque aparece en pp. 187 y 205, también `b.` figura expresamente en el Cap. 9.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`; al haber al menos dos opciones literales explícitas en el texto —`b.` y `c.`— y ser `a.` claramente válida en PE, solo `d.` satisface «Elige la opción más adecuada»).
- **Suficiencia del enunciado:** Condicionada a aceptar el conocimiento estándar del dominio para `a.` («Gestión de inventario»), término ausente literalmente en el Cap. 9 de `Apuntes Tema 3.pdf`.

---

## P49

- **Página en `Parcial_2oh.pdf`:** p. 10
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 7, Secciones 7.1.2 y 7.1.3 (*El Lagrangiano* y *Varias restricciones de igualdad*), pp. 143–145 (PDF pp. 21–23); Teorema 7.1, p. 144 (PDF p. 22).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿Cuál es el propósito de derivar el Lagrangiano respecto a las variables del problema y a los multiplicadores de Lagrange?
>
> a.Maximizar la función objetivo sin restricciones.
> b.Simplificar el problema eliminando las restricciones.
> c.Encontrar los puntos donde los gradientes de la función objetivo y las restricciones son paralelos.
> d.Asegurar que se satisfagan las condiciones de continuidad y derivabilidad.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la Sec. 7.1.2 (p. 143 / PDF p. 21): «$\nabla_{\mathbf{x}}\mathcal{L}=\nabla f(\mathbf{x})-\lambda\nabla h(\mathbf{x})=\mathbf{0} \implies \nabla f(\mathbf{x})=\lambda\nabla h(\mathbf{x})$» y «$\frac{\partial\mathcal{L}}{\partial\lambda}=-h(\mathbf{x})=0 \implies h(\mathbf{x})=0$». «La primera ecuación es la condición de gradientes paralelos y la segunda, la restricción». En la Sec. 7.1.3 (p. 145 / PDF p. 23), con $\ell$ restricciones de igualdad: «el gradiente de $f$ es una combinación lineal de los gradientes de las restricciones, $\nabla f(\mathbf{x}^*)=\sum_{i=1}^\ell \lambda_i\nabla h_i(\mathbf{x}^*)$».
- **Interpretación del auditor:** La opción `c.` es la única defendible frente a `a.`, `b.` y `d.`, pero requiere dos precisiones de rigor respecto a las pp. 143–145: (1) el *paralelismo* literal ($\nabla f = \lambda\nabla h$) solo corresponde al caso de *una* restricción de igualdad (con varias restricciones, $\nabla f$ está en el subespacio generado por $\nabla h_1,\dots,\nabla h_\ell$); (2) derivar respecto a los *multiplicadores* $\boldsymbol{\lambda}$ no produce el paralelismo de gradientes, sino que impone las restricciones de igualdad $h_i(\mathbf{x})=0$ (es derivar respecto a $\mathbf{x}$ lo que impone la relación entre gradientes).

### Análisis de las cuatro alternativas

- **c) (`Encontrar los puntos donde los gradientes de la función objetivo y las restricciones son paralelos.`) — Opción marcada actualmente (`c`), correcta con matices de rigor:**
  - Recoge el núcleo geométrico de la condición de Lagrange para una igualdad (p. 143), omitiendo el papel específico de $\partial\mathcal{L}/\partial\boldsymbol{\lambda}=\mathbf{0}$ (imponer las igualdades $h_i=0$) y la generalización a combinación lineal en varias restricciones (p. 145).
- **a) (`Maximizar la función objetivo sin restricciones.`) — Falsa según el temario:**
  - *Qué afirma:* optimización libre (maximizar) sin restricciones.
  - *Qué dice el temario:* en la p. 143 se advierte expresamente: «los puntos que buscamos son puntos estacionarios del Lagrangiano, no mínimos [ni máximos sin restricciones]: en general, son puntos de silla de $\mathcal{L}$», y deben cumplir las restricciones $h_i(\mathbf{x})=0$.
  - *Posible condición de validez:* ninguna.
- **b) (`Simplificar el problema eliminando las restricciones.`) — Falsa según el temario:**
  - *Qué afirma:* simplificación eliminando restricciones.
  - *Qué dice el temario:* al derivar $\mathcal{L}$ respecto a $\mathbf{x}$ y $\boldsymbol{\lambda}$ se obtiene un sistema de $n+\ell$ ecuaciones que *mantiene explícitamente* las $\ell$ restricciones $h_i(\mathbf{x})=0$ (p. 145); no elimina restricciones como la sustitución directa ni simplifica necesariamente el problema (p. 144).
  - *Posible condición de validez:* ninguna como descripción de $\nabla_{\mathbf{x},\boldsymbol{\lambda}}\mathcal{L}=\mathbf{0}$.
- **d) (`Asegurar que se satisfagan las condiciones de continuidad y derivabilidad.`) — Falsa según el temario:**
  - *Qué afirma:* garantizar continuidad/derivabilidad mediante la derivación.
  - *Qué dice el temario:* que $f$ y $h$ tengan derivadas continuas es una *hipótesis previa* del Teorema 7.1 (p. 144), no un resultado obtenido al derivar el Lagrangiano.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c`, frente a distractores claramente falsos).
- **Suficiencia del enunciado:** Condicionada a leer `c.` como síntesis aproximada del caso de una restricción de igualdad (p. 143), teniendo presente que $\partial\mathcal{L}/\partial\boldsymbol{\lambda}=\mathbf{0}$ impone $h_i=0$ y en $\ell>1$ restricciones los gradientes son linealmente dependientes con $\nabla f$, no paralelos dos a dos (p. 145).

---

## P50

- **Página en `Parcial_2oh.pdf`:** p. 10
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.6, p. 175 (PDF p. 53); Ejemplo 8.6, pp. 177–178 (PDF pp. 55–56); Notas y referencias, p. 186 (PDF p. 64).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> En la regresión robusta L1, ¿qué ocurre si los datos no tienen valores atípicos?
>
> a.La solución no converge.
> b.El método no es aplicable.
> c.Se obtienen soluciones más exactas que con L2.
> d.Los resultados son similares a la regresión L2.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En las pp. 175 y 178 (PDF pp. 53, 56), el texto compara $L_1$ y $L_2$ en presencia de valores atípicos (Ejemplo 8.6, 20 % de *outliers* sobre ruido gaussiano, donde $L_1$ casi coincide con la recta real mientras $L_2$ se desvía). En las Notas de la p. 186 (PDF p. 64) el profesor añade: «En estadística, la regresión $L_1$ es un caso particular de la regresión cuantil (estima la mediana condicionada en lugar de la media)». Sin embargo, **`Apuntes Tema 3.pdf` no presenta ningún ejemplo ni afirmación literal para el caso sin valores atípicos**.
- **Interpretación del auditor (sin elevarlo a teorema):** Que $L_1$ y $L_2$ produzcan resultados similares cuando no existen valores atípicos **no es un teorema ni una garantía matemática general**: depende de las características de los datos y del modelo de ruido. Bajo ruido simétrico aproximadamente normal (como el del Ejemplo 8.6 al retirar atípicos), la mediana condicionada ($L_1$, p. 186) y la media condicionada ($L_2$) coinciden poblacionalmente y generan ajustes similares (`d.` como respuesta esperada del examen). Sin embargo, bajo ruido asimétrico o distribuciones de colas pesadas (p. ej. Laplace), ambos ajustes o su eficiencia pueden diferir. Se acompaña de advertencia previa en la aplicación para evitar interpretarlo como un teorema general.

### Análisis de las cuatro alternativas

- **d) (`Los resultados son similares a la regresión L2.`) — Opción marcada actualmente (`d`), correcta bajo supuesto estándar de ruido simétrico sin atípicos:**
  - Consecuencia directa de que $L_1$ estime la mediana condicionada y $L_2$ la media condicionada (p. 186) cuando no hay valores atípicos ni asimetría severa.
- **a) (`La solución no converge.`) — Falsa según el temario:**
  - *Qué afirma:* falta de convergencia sin atípicos.
  - *Qué dice el temario:* la formulación lineal (8.7) (pp. 176–177) es un PL convexo bien planteado y acotado por $s_i\ge 0$, resoluble por Simplex o punto interior independientemente de si hay o no atípicos.
  - *Posible condición de validez:* ninguna.
- **b) (`El método no es aplicable.`) — Falsa según el temario:**
  - *Qué afirma:* inaplicabilidad de $L_1$ sin atípicos.
  - *Qué dice el temario:* la transformación (8.7) vale para cualquier conjunto $\{(x_i,y_i)\}_{i=1}^N$ (pp. 175–176).
  - *Posible condición de validez:* ninguna.
- **c) (`Se obtienen soluciones más exactas que con L2.`) — Falsa en el escenario estándar (solo sería defendible bajo distribuciones no gaussianas de colas pesadas muy específicas):**
  - *Qué afirma:* que sin atípicos $L_1$ da soluciones *más* exactas que $L_2$.
  - *Qué dice el temario:* el texto afirma en p. 175 que $L_2$ «es la opción más habitual» y solo muestra desventaja de $L_2$ *cuando hay valores atípicos* (pp. 175, 178). Con ruido gaussiano puro sin atípicos (teoría estándar subyacente), $L_2$ es de hecho más eficiente (menor varianza) que $L_1$, no menos exacto.
  - *Posible condición de validez:* únicamente bajo errores sin atípicos extremos pero con distribución de colas pesadas como la distribución de Laplace, supuesto no considerado en el curso.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`).
- **Suficiencia del enunciado:** Condicionada al modelo de ruido y características de los datos (p. ej. ruido simétrico donde media y mediana condicionadas coinciden, p. 186); no constituye un teorema matemático universal, por lo que lleva advertencia visible en la aplicación.

---

## P51

- **Página en `Parcial_2oh.pdf`:** p. 10
- **Clave actual en la aplicación:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1.2 (*Algoritmo 27: Método de penalización*), p. 209 (PDF p. 87); Sección 10.1.3, p. 211 (PDF p. 89); Sección 10.2, p. 212 (PDF p. 90).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Qué sucede con el parámetro de penalización (ρ) en los métodos de Penalización a medida que el algoritmo progresa?
>
> a.Se ajusta dinámicamente en función del progreso del algoritmo.
> b.Se incrementa gradualmente.
> c.Se disminuye gradualmente.
> d.Se mantiene constante.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la Sec. 10.1.2 (p. 209 / PDF p. 87) se afirma literalmente: «se resuelve una secuencia de problemas con **valores crecientes de $\rho$**», y el Algoritmo 27 ejecuta en cada iteración externa la línea 4: $\rho \leftarrow \gamma\rho$ (con valores por defecto $\rho=1, \gamma=2$, comentario: `Aumentamos la penalización`).
- **Interpretación del auditor:** El incremento gradual mediante multiplicación por $\gamma>1$ en el Algoritmo 27 distingue de forma inequívoca `b.` del resto de opciones en el temario.

### Análisis de las cuatro alternativas

- **b) (`Se incrementa gradualmente.`) — Opción marcada actualmente (`b`), correcta:**
  - Reproduce literalmente el Algoritmo 27 y la Sec. 10.1.2 (p. 209).
- **a) (`Se ajusta dinámicamente en función del progreso del algoritmo.`) — No respaldada en el temario (falsa para el algoritmo del curso):**
  - *Qué afirma:* que $\rho$ se adapta dinámicamente (subiendo o regulándose según métricas de progreso).
  - *Qué dice el temario:* en el Algoritmo 27 (p. 209) la actualización es determinista e invariable ($\rho \leftarrow \gamma\rho$ con $\gamma=2$ en cada paso del bucle `for`), sin ninguna regla adaptativa según el progreso. (Tampoco aparece regla adaptativa en ningún algoritmo del Cap. 10.)
  - *Posible condición de validez:* en variantes avanzadas fuera del temario podría usarse un esquema heurístico adaptativo, pero en el temario del curso la regla estudiada es el incremento geométrico fijo $\rho\leftarrow\gamma\rho$ (`b.`).
- **c) (`Se disminuye gradualmente.`) — Falsa según el temario:**
  - *Qué afirma:* disminución de $\rho$.
  - *Qué dice el temario:* al revés: en los métodos de penalización de la Sec. 10.1 $\rho\to\infty$ para castigar progresivamente más la infactibilidad (pp. 208–210).
  - *Posible condición de validez:* ninguna (solo ocurre en convenciones de *barrera* multiplicativa inversa como `P14`, no en *Penalización*).
- **d) (`Se mantiene constante.`) — Falsa para los métodos de penalización de la Sec. 10.1:**
  - *Qué afirma:* $\rho$ fijo durante todo el algoritmo.
  - *Qué dice el temario:* mantener $\rho$ constante solo converge en el método distinto del **Lagrangiano aumentado** (Sec. 10.2, p. 212, si $\rho$ es suficientemente grande) o en una única minimización de **penalización exacta $L_1$** cuando se conoce de antemano $\rho > \|\boldsymbol{\lambda}^*\|_\infty$ (Sec. 10.1.3, p. 211), pero en el método iterativo de penalización (Algoritmo 27, p. 209) $\rho$ crece en cada iteración.
  - *Posible condición de validez:* no aplica al método iterativo de penalización del Algoritmo 27.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`b`).
- **Suficiencia del enunciado:** Sí; corresponde directamente al Algoritmo 27 (p. 209).

---

## P52

- **Página en `Parcial_2oh.pdf`:** p. 10
- **Clave actual en la aplicación:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3 y Algoritmo 29 (*Método de punto interior*), p. 214 (PDF p. 92); Ejemplo 10.4, p. 220 (PDF p. 98).
- **Clasificación de unicidad:** `UNICIDAD_CONFIRMADA`

### Enunciado y opciones originales

> ¿Cómo se inicializa típicamente un método de Punto Interior para resolver problemas de optimización?
>
> a.Desde un punto en la solución óptima aproximada.
> b.Desde un vértice de la región factible.
> c.Desde un punto arbitrario dentro de la región factible.
> d.Desde un punto en el borde de la región factible.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En la p. 214 (PDF p. 92): «el método necesita un punto inicial **estrictamente factible**, que a veces no es fácil de encontrar», y en el Algoritmo 29 (línea 4): `x estrictamente factible` (es decir, $g_j(\mathbf{x})<0$ para todo $j$, en el interior de la región factible, donde la función barrera está bien definida y es finita). En el Ejemplo 10.4 (p. 220 / PDF p. 98) se indica además que en problemas no convexos el mínimo local encontrado depende del punto inicial elegido dentro de la región factible.
- **Interpretación del auditor:** Al contraponer «dentro de la región factible» (`c.`) frente a «vértice» (`b.`) y «borde» (`d.`), queda claramente identificada la exigencia de interior estricto de la p. 214.

### Análisis de las cuatro alternativas

- **c) (`Desde un punto arbitrario dentro de la región factible.`) — Opción marcada actualmente (`c`), correcta:**
  - Contrasta directamente «dentro de la región factible» (interior estricto) con vértice (`b.`), borde (`d.`) y solución óptima aproximada (`a.`). *(Nota técnica menor: «dentro» debe entenderse como interior estricto $g_j(\mathbf{x})<0$, excluyendo la frontera cubierta por `b.` y `d.`.)*
- **a) (`Desde un punto en la solución óptima aproximada.`) — Falsa según el temario:**
  - *Qué afirma:* iniciar ya cerca del óptimo aproximado.
  - *Qué dice el temario:* no se conoce de antemano el óptimo, y además con frecuencia está en la frontera (donde la barrera ni siquiera puede evaluarse, p. 214–215).
  - *Posible condición de validez:* ninguna.
- **b) (`Desde un vértice de la región factible.`) — Falsa según el temario:**
  - *Qué afirma:* iniciar en un vértice.
  - *Qué dice el temario:* un vértice está en la frontera ($g_j(\mathbf{x})=0$ para varias restricciones activas), donde la barrera vale $+\infty$ o está indefinida; iniciar en un vértice es propio del Simplex (p. 166), no de punto interior.
  - *Posible condición de validez:* ninguna.
- **d) (`Desde un punto en el borde de la región factible.`) — Falsa según el temario:**
  - *Qué afirma:* iniciar sobre la frontera.
  - *Qué dice el temario:* en el borde hay al menos una $g_j(\mathbf{x})=0$ y $-\log(-g_j(\mathbf{x})) = +\infty$ (o $-1/g_j$ diverge, pp. 213–214), incumpliendo la condición de punto estrictamente factible.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`c`).
- **Suficiencia del enunciado:** Sí; al contraponer `c.` («dentro») frente a `b.` (vértice) y `d.` (borde), queda claro que significa interior estricto (p. 214).

---

## P53

- **Página en `Parcial_2oh.pdf`:** p. 10
- **Clave actual en la aplicación:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Cuadro 6.1, p. 129 (PDF p. 7); Capítulo 10, Introducción, p. 207 (PDF p. 85), Sección 10.1, ec. (10.2), p. 208 (PDF p. 86), Sección 10.4 (*Resumen*), p. 218 (PDF p. 96).
- **Clasificación de unicidad:** `UNICIDAD_CONDICIONADA`

### Enunciado y opciones originales

> ¿En qué tipo de problemas se suelen aplicar los métodos de Penalización?
>
> a.En problemas lineales con restricciones de desigualdad e igualdad.
> b.En problemas no lineales con restricciones de igualdad.
> c.En problemas lineales con restricciones de igualdad.
> d.En problemas no lineales con restricciones de desigualdad e igualdad.

### Base teórica en el temario

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En el Cuadro 6.1 (p. 129 / PDF p. 7) y en la Sec. 10.4 (p. 218 / PDF p. 96) clasifica *Penalización y Lagrangiano aumentado*: «Problemas: **No lineales**; Variables: Reales». En la Sec. 10.1 (ec. 10.2, p. 208 / PDF p. 86), la penalización cuadrática $p_{\text{quadratic}}(\mathbf{x})=\sum_{j=1}^m \max(g_j(\mathbf{x}),0)^2 + \sum_{i=1}^\ell h_i(\mathbf{x})^2$ se formula conjuntamente para desigualdades ($g_j\le 0$) e igualdades ($h_i=0$) (y en la p. 211 hace lo mismo para $p_{L_1}$).
- **Interpretación del auditor:** `d.` describe exactamente el ámbito completo definido en el Cap. 10. Sin embargo, dado que la opción `b.` (*«En problemas no lineales con restricciones de igualdad»*) es un subconjunto estrictamente verdadero del dominio de aplicación de `d.` (p. ej. Ejemplo 10.2 p. 210 y Algoritmo 28 p. 212 sobre igualdades) y el enunciado *no* añade la coletilla «Elige la opción más adecuada», conviene clasificarla como `UNICIDAD_CONDICIONADA` al criterio de «descripción completa del ámbito del temario» (frente a la alternativa incompleta `b.`).

### Análisis de las cuatro alternativas

- **d) (`En problemas no lineales con restricciones de desigualdad e igualdad.`) — Opción marcada actualmente (`d`), correcta por alcance completo:**
  - Refleja exactamente la combinación del Cuadro 6.1 (p. 129), ec. (10.2) (p. 208) y Sec. 10.4 (p. 218).
- **a) (`En problemas lineales con restricciones de desigualdad e igualdad.`) — Falsa según el temario:**
  - *Qué afirma:* que se suelen aplicar a problemas lineales.
  - *Qué dice el temario:* los problemas lineales se resuelven con Simplex o punto interior (Cuadro 6.1 p. 129, Sec. 10.4 p. 218), no con métodos de penalización (que pierden la linealidad y provocan mal condicionamiento innecesario).
  - *Posible condición de validez:* ninguna como método habitual («se suelen aplicar»).
- **b) (`En problemas no lineales con restricciones de igualdad.`) — Parcialmente cierta, pero incompleta:**
  - *Qué afirma:* que se aplican a problemas no lineales con restricciones de igualdad.
  - *Qué dice el temario:* en efecto se aplican a igualdades (p. ej. Ej. 10.2 p. 210 y Lagrangiano aumentado Sec. 10.2 p. 211), pero también se aplican exactamente igual a restricciones de desigualdad (Ej. 10.1 p. 209, Fig. 10.1 p. 211, ec. 10.2 p. 208).
  - *Por qué se descarta frente a `d.` / condición:* es incompleta frente a `d.`, que abarca el ámbito entero de (10.2); solo sería defendible si se asumiera Lagrangiano aumentado estándar (10.3) sin conversión por holguras de desigualdades (p. 213), pero la pregunta pregunta por «métodos de Penalización» en general.
- **c) (`En problemas lineales con restricciones de igualdad.`) — Falsa según el temario:**
  - *Qué afirma:* lineales con igualdades.
  - *Qué dice el temario:* ni son el ámbito habitual (lineales usan Simplex/punto interior, p. 218) ni se limitan a igualdades.
  - *Posible condición de validez:* ninguna.

### Comprobación de unicidad y suficiencia del enunciado

- **Alternativas potencialmente correctas:** `1` (`d`, bajo el criterio de alcance completo del temario; `b.` es un subcaso verdadero pero incompleto).
- **Suficiencia del enunciado:** Condicionada a preferir la respuesta completa (`d.`) sobre la subcategoría verdadera pero incompleta (`b.`), ya que el enunciado no especifica «Elige la opción más adecuada».

---

## Revisión de las 7 preguntas excluidas del banco corregible (sin reincorporación)

De acuerdo con las decisiones editoriales previas, `7` de las `53` preguntas originales de `Parcial_2oh.pdf` quedaron excluidas de `parcial-2/practica/index.html`. A continuación se verifica si alguna lo fue precisamente por falta de unicidad de respuesta y si todas las exclusiones fueron adecuadas.

### P07 (excluida por duplicación literal — NO por falta de unicidad)
- **Página en `Parcial_2oh.pdf`:** p. 2.
- **Motivo de exclusión:** Repetición palabra por palabra de `P06` en la misma página 2 (*«¿Cómo se determina si una solución es factible en programación entera?»*).
- **Evaluación de unicidad y adecuación:** Como pregunta aislada tendría `UNICIDAD_CONFIRMADA` en `d.` (véase `P06`). No se excluyó por ambigüedad ni por múltiples claves, sino para evitar un duplicado literal en el banco de práctica. **Exclusión adecuada (mantener excluida).**

### P11 (excluida **precisamente por falta de unicidad / conflicto de convención**)
- **Página en `Parcial_2oh.pdf`:** pp. 2–3 (*«¿Qué sucede si el parámetro de barrera (ρ) en un método de Punto Interior se hace extremadamente pequeño?»*).
- **Motivo de unicidad:** En `Apuntes Tema 3.pdf` (Cap. 10, ec. 10.5 y Algoritmo 29, p. 214 / PDF p. 92), el término de barrera es $\frac{1}{\rho}p_{\text{barrier}}(\mathbf{x})$, por lo que un $\rho$ extremadamente pequeño hace $1/\rho\to\infty$ y la función objetivo deja de ser relevante (`c.`). En cambio, bajo la convención inversa empleada en otras formulaciones ($f + \mu\,p_{\text{barrier}}$ con $\mu\to 0^+$), un parámetro pequeño produce mal condicionamiento (`d.`, p. 222). Dada la tensión existente en el examen entre ambas parametrizaciones (`P14`, `P41`), sin fórmula explícita `P11` permanece ambigua. **Exclusión totalmente adecuada (mantener excluida).**

### P15 (excluida **por problema de unicidad y contradicción con el temario**)
- **Página en `Parcial_2oh.pdf`:** p. 3 (*«¿Cuál es una ventaja de los métodos de Punto Interior sobre otros métodos de optimización con restricciones? Elige la opción más adecuada: a. Todas las otras opciones son correctas...»*).
- **Motivo de unicidad:** La opción `b.` (*«Son menos sensibles a la elección del punto de partida»*) está **contradicha explícitamente** por `Apuntes Tema 3.pdf` (p. 214: requieren punto inicial estrictamente factible, a veces difícil de hallar; Ej. 10.4 p. 220: en no convexos dependen del punto inicial), lo que invalida `a.`. La opción `c.` (manejar gran número de variables y restricciones, pp. 186, 216) es la mejor respaldada, pero `d.` (*«Suelen converger más rápidamente»*) queda indeterminada al no especificar respecto a qué método se compara (p. 173 dice que el Simplex «es muy rápido»). No es seguro sin clave oficial si el examen esperaba `c.` o erróneamente `a.`. **Exclusión totalmente adecuada (mantener excluida).**

### P21 (excluida por truncamiento grave de opción + divergencia metodológica)
- **Página en `Parcial_2oh.pdf`:** p. 4 (*«En la formulación de un problema de regresión L1 como programación lineal, ¿por qué se introducen dos variables auxiliares no negativas para representar cada residuo?»*).
- **Evaluación de unicidad y adecuación:** La opción `c.` está `[truncada en el original]` (*«c.Para sustituir los coeficientes de regresión por variables en»*). Además, `Apuntes Tema 3.pdf` (Sec. 8.6.1, ec. 8.7, p. 175) utiliza **una** sola variable auxiliar $s_i$ por residuo, no dos ($r_i^+, r_i^-$), y la opción `a.` confunde ligeramente «valor absoluto mediante la diferencia» (en rigor $r_i = r_i^+ - r_i^-$ y $|r_i| = r_i^+ + r_i^-$). Su exclusión obedece tanto al defecto editorial de `c.` como a la falta de correspondencia limpia con el método de `Apuntes Tema 3.pdf`. **Exclusión adecuada (mantener excluida).**

### P33 (excluida **precisamente por falta de unicidad / ambigüedad real entre `b.` y `d.`**)
- **Página en `Parcial_2oh.pdf`:** pp. 6–7 (*«En los métodos de Penalización, ¿qué efecto tiene aumentar el parámetro de penalización (ρ)?»*).
- **Motivo de unicidad:** Descartadas `a.` y `c.`, tanto `b.` (*«Mejora la precisión de la solución encontrada»*, convergencia $O(1/\rho)$ de las pp. 208, 210, aunque limitada en aritmética finita por mal condicionamiento en la p. 209) como `d.` (*«Hace que la función objetivo se adapte más al límite de las restricciones»*, paráfrasis imprecisa de la pared abrupta en la frontera de la Fig. 10.1 p. 211) tienen sustento parcial y objeciones técnicas. Al poder defenderse ambas como intención del redactor (`POSIBLE_RESPUESTA_MULTIPLE` / `ENUNCIADO_AMBIGUO`), no admite clave única verificable. **Exclusión totalmente adecuada (mantener excluida).**

### P41 (excluida por opción corrupta + inversión de convención de $\rho$)
- **Página en `Parcial_2oh.pdf`:** p. 8 (*«En los métodos de Punto Interior basados en barreras logarítmicas, ¿qué ocurre con la trayectoria de soluciones cuando el parámetro de barrera (ρ) disminuye progresivamente hacia cero?»*).
- **Evaluación de unicidad y adecuación:** La opción `a.` repite textualmente el enunciado íntegro en lugar de ofrecer una cuarta alternativa; además el enunciado usa la convención $\rho \to 0^+$ opuesta a la ec. (10.5) de `Apuntes Tema 3.pdf` (p. 214), donde $\rho\to\infty$. Aunque `b.` describe la trayectoria central cuando el peso de barrera tiende a cero, no es apta para un test de cuatro opciones por su corrupción editorial y contradicción de notación. **Exclusión adecuada (mantener excluida).**

### P42 (excluida **precisamente por falta de unicidad por omisión min/max**)
- **Página en `Parcial_2oh.pdf`:** p. 8 (*«¿Qué representa el límite superior en el método de Ramificación y Acotación?»*).
- **Motivo de unicidad:** El enunciado **no especifica si el problema es de minimización o maximización**. En minimización (Sec. 9.1 p. 188, Algoritmo 26 p. 191), la mejor solución entera conocida (`y_best`) es la **cota superior** global (`a.`), mientras las relajaciones dan cotas inferiores. En maximización (Ejemplo 9.3 p. 192 —único punto del texto donde aparece literalmente «cota superior»—), «el valor de cada relajación es una cota superior del valor entero en esa rama» (`a.` sería la cota *inferior* y `d.` correspondería a la cota superior inicial global). Al faltar esa hipótesis esencial, el enunciado es `ENUNCIADO_AMBIGUO` y carece de clave única. **Exclusión totalmente adecuada (mantener excluida).**
