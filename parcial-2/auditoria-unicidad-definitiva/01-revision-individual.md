# Revisión académica definitiva de unicidad y respuestas múltiples (`22` condicionadas + `P19`)

> **Objeto de revisión:** las `22` preguntas clasificadas en la auditoría anterior como `UNICIDAD_CONDICIONADA` (`P02`, `P03`, `P05`, `P08`, `P10`, `P12`, `P13`, `P14`, `P18`, `P22`, `P23`, `P25`, `P27`, `P29`, `P34`, `P35`, `P37`, `P43`, `P48`, `P49`, `P50`, `P53`) más **`P19`** (`POSIBLE_RESPUESTA_MULTIPLE`), contrastadas directamente frente a `Parcial_2oh.pdf`, `Apuntes Tema 3.pdf` (Capítulos 6–10, pp. 123–223 / PDF pp. 1–101), `01-transcripcion-examen.md`, `02-solucionario-razonado.md` y `parcial-2/auditoria-unicidad/*`.  
> **Criterios aplicados:** `A. Respuesta única confirmada`, `B. Respuesta múltiple confirmada`, `C. Respuesta única condicionada`, `D. Distractor plausible` (nivel de opción), `E. Enunciado ambiguo o insuficiente`.  
> **Alcance de modificación:** documento exclusivamente analítico; no se modifica ningún archivo existente del banco, solucionario ni aplicación.

---

## P02

- **Página en `Parcial_2oh.pdf`:** p. 1 · **Clave actual en app:** `c`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `c` · **Opciones distractoras:** `a`, `b`, `d`
- **Contraste con auditoría previa:** Se **mantiene** la clasificación condicionada (`UNICIDAD_CONDICIONADA` → `C. Respuesta única condicionada`).

### Enunciado y opciones literales

> Si en un problema de optimización hay una restricción de intervalo de la forma -8 ≤ x ≤ 4, ¿cuál de las siguientes transformaciones se podría utilizar para eliminarla?
>
> a.x = -8 + 12 z.
> b.x = -8 + 12 cos(θ).
> c.x = -2 + 12 z/(1 + z2).
> d.x = 12/(1 + ez).

### Interpretación literal del enunciado

Se pregunta qué fórmula entre `a.`–`d.` define una transformación $\tau:\mathbb{R}\to\mathbb{R}$ cuya imagen cubra la restricción de intervalo $[-8, 4]$ (y permita así sustituir $x=\tau(z)$ optimizando sobre $z\in\mathbb{R}$ sin restricciones).

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** En el Cap. 6, Sec. 6.4.1, ec. (6.3) y (6.4) (p. 130 / PDF p. 8), se exige encontrar $\tau(\hat{x})$ definida en $\mathbb{R}$ cuya imagen sea $[a,b]$ y se proponen la transformación racional $t_{a,b}(\hat{x})=\frac{b+a}{2}+\frac{b-a}{2}\frac{2\hat{x}}{1+\hat{x}^2}$ (imagen $[a,b]$) y la sigmoide $s_{a,b}(\hat{x})=a+\frac{b-a}{1+e^{-\hat{x}}}$ (imagen $(a,b)$).
- **Interpretación matemática:** Con $a=-8$ y $b=4$: $\frac{b+a}{2}=-2$ y $b-a=12$, de modo que $t_{-8,4}(z)=-2+\frac{12z}{1+z^2}$ tiene imagen exacta $[-8,4]$. En `Parcial_2oh.pdf` (p. 1) faltan tipográficamente los superíndices en `1 + z2` (`c.`) y `1 + ez` (`d.`).
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **a) (`x = -8 + 12 z.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Para $z\in\mathbb{R}$, su imagen es $(-\infty,\infty)$, por lo que no elimina $-8\le x\le 4$ (requeriría imponer $0\le z\le 1$).
- **b) (`x = -8 + 12 cos(θ).`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Como $\cos(\theta)\in[-1,1]$, su imagen es $[-20,4]$, saliéndose por debajo de $-8$ (p. ej. $\theta=\pi \implies x=-20$).
- **c) (`x = -2 + 12 z/(1 + z2).`) — Correcta condicionada a lectura tipográfica ($z^2$):**
  - *Responde al enunciado:* Sí, **únicamente** si la errata impresa `z2` se lee como $z^2$ (conforme a la ec. 6.3, p. 130). Si se leyera literalmente como $2z$ o una variable $z_2$, no acotaría la variable.
- **d) (`x = 12/(1 + ez).`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Leyendo `ez` como $e^z$ (ec. 6.4 sin el término $+a$), su imagen es $(0,12)$, que ni alcanza $[-8,0]$ ni queda acotada por $4$.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Leer `z2` como $z^2$ (y `ez` como $e^z$). El propio enunciado y la coincidencia exacta con los coeficientes $-2$ y $12$ de la ec. (6.3) permiten resolver la lectura sin inventar hipótesis ajenas al texto.
- **Compatibilidad simultánea:** Ninguna otra opción es compatible con $[-8,4]$. Resultado: **única condicionada (`C`)**, clave `c`.

---

## P03

- **Página en `Parcial_2oh.pdf`:** p. 1 · **Clave actual en app:** `a`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `a` · **Opciones distractoras:** `b`, `c` *(D: distractor plausible)*, `d`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada` y se clasifica formalmente `c.` como **`D. Distractor plausible`**.

### Enunciado y opciones literales

> Si deseamos encontrar el mínimo de la función f(x, y) = x2 + y2, sujeta a la restricción x + y = 10, ¿cuál de los siguientes métodos es el más sencillo de aplicar?
>
> a. Despejamos y = 10 - x, sustituimos en f(x, y) y resolvemos como si fuera un problema univariable.
> b.El método Simplex, ya que al tratarse de una restricción lineal encontraría una solución en muy pocas iteraciones.
> c.El método de los multiplicadores de Lagrange, ya que es un problema no lineal con restricciones de igualdad.
> d.El método de punto interior, ya que solo necesita una barrera para eliminar la restricción.

### Interpretación literal del enunciado

Se pide identificar **cuál es el método más sencillo de aplicar** (superlativo comparativo) para minimizar $f(x,y)=x^2+y^2$ sujeto a $x+y=10$.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 6, p. 125 (PDF p. 3), Sec. 6.4.2 y Ejemplo 6.3, pp. 132–133 (PDF pp. 10–11): al tener una igualdad lineal en la que se despeja explícitamente una variable, el problema se reduce a uno sin restricciones en $n-1$ variables, estrategia calificada como «las técnicas más sencillas» (p. 125) y reiterada en el resumen de la Sec. 10.4 (p. 217 / PDF p. 95): «Son las más sencillas».
- **Interpretación matemática:** Despejar $y=10-x$ convierte el problema en $\min_x (x^2+(10-x)^2)$, cuya derivada en 1 variable da $4x-20=0 \implies x=5, y=5$. Lagrange requiere plantear $\mathcal{L}(x,y,\lambda)$ y resolver un sistema $3\times 3$. En `Parcial_2oh.pdf`, `x2 + y2` carece de superíndices ($x^2+y^2$).
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **a) (`Despejamos y = 10 - x, sustituimos en f(x, y) y resolvemos como si fuera un problema univariable.`) — Correcta condicionada a lectura tipográfica ($x^2+y^2$) y criterio de sencillez:**
  - *Responde al enunciado:* Sí, es un procedimiento exacto y explícitamente catalogado como el más sencillo en pp. 125, 132–133 y 217.
- **b) (`El método Simplex, ya que al tratarse de una restricción lineal encontraría una solución en muy pocas iteraciones.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. La función objetivo $x^2+y^2$ es cuadrática no lineal, lo que excluye el método Simplex (p. 128, 160). (Incluso bajo la lectura errónea literal $2x+2y$, no correspondería al mínimo convexo pretendido.)
- **c) (`El método de los multiplicadores de Lagrange, ya que es un problema no lineal con restricciones de igualdad.`) — `D. Distractor plausible` (verdadera como aplicabilidad, no responde al superlativo «más sencillo»):**
  - *Responde al enunciado:* No completamente. Es cierto que Lagrange (Cap. 7, p. 141) resuelve problemas no lineales con igualdades y obtiene $(5,5)$, pero introduce una variable adicional $\lambda$ y exige un sistema $3\times 3$, siendo objetivamente más laborioso que sustituir $y=10-x$ en una ecuación de una variable. Solo sería válida si el enunciado preguntara «un método aplicable» en vez del «más sencillo».
- **d) (`El método de punto interior, ya que solo necesita una barrera para eliminar la restricción.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. En la Sec. 10.3 (p. 214 / PDF p. 92) el texto afirma expresamente que los métodos de barrera «no pueden tratar directamente restricciones de igualdad».

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Leer `x2 + y2` como $x^2+y^2$ y aplicar el criterio docente de sencillez relativa entre 1D por sustitución (`a.`) y sistema $3\times 3$ de Lagrange (`c.`). Ambas son resolubles con el propio enunciado y los apuntes.
- **Compatibilidad simultánea:** `a.` y `c.` son incompatibles bajo el superlativo «el más sencillo»: `c.` queda descartada como `D. Distractor plausible`. Resultado: **única condicionada (`C`)**, clave `a`.

---

## P05

- **Página en `Parcial_2oh.pdf`:** p. 1 · **Clave actual en app:** `d`
- **Clasificación definitiva:** `A. Respuesta única confirmada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a`, `b` *(D: distractor plausible)*, `c`
- **Contraste con auditoría previa:** **Reclasificada a `A. Respuesta única confirmada`** (antes `UNICIDAD_CONDICIONADA`). Al preguntar cómo se mueve el Simplex *«de una solución básica factible a otra»*, el movimiento entre dos vértices distintos se produce siempre a lo largo de una arista (`d.`); la observación de degeneración ($b_p=0$, p. 173) cambia de base manteniendo el *mismo* vértice, por lo que no refuta el enunciado literal, y `b.` es solo un `D. Distractor plausible`.

### Enunciado y opciones literales

> ¿Cómo se mueve el método Simplex de una solución básica factible a otra?
>
> a.Siguiendo la dirección de máximo descenso de la función objetivo.
> b.Resolviendo un sistema de ecuaciones lineales.
> c.Utilizando un método de gradiente conjugado.
> d.Realizando una búsqueda a lo largo de una arista del poliedro formado por las restricciones.

### Interpretación literal del enunciado

Se pregunta por el mecanismo geométrico/algorítmico mediante el cual el método Simplex pasa de una solución básica factible (un vértice del poliedro factible) a otra solución básica factible adyacente.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 8, Sec. 8.4 (p. 166 / PDF p. 44): el Simplex «recorre los vértices de la región factible, pasando en cada iteración a un vértice vecino [...] los que comparten todas las variables básicas salvo una», y señala que para una base fijada $\mathbf{A}_{\mathcal{B}}\mathbf{x}_{\mathcal{B}}=\mathbf{b}$. En Sec. 8.4.2 (p. 168 / PDF p. 46): se entra una única variable no básica $x_q=t\ge 0$ mientras las básicas varían linealmente $x_i = y_{i0}-y_{iq}t$ hasta anularse la variable saliente. En Sec. 8.4.5 (p. 173 / PDF p. 51): en caso degenerado ($b_p=0$), el pivoteo cambia la base sin moverse de vértice.
- **Interpretación matemática:** Hacer crecer una sola variable no básica $x_q=t\ge 0$ manteniendo $x_j=0$ para el resto de no básicas describe el rayo unidimensional a lo largo de una arista del poliedro factible que conecta el vértice actual con el vértice vecino (cuando $t>0$, pasando de un punto/vértice a otro).
- **Conocimiento externo:** Ninguno esencial (la noción geométrica de «arista» entre vértices vecinos ya aparece en Sec. 8.2, Fig. 8.2, p. 162 / PDF p. 40).

### Evaluación individual de las cuatro opciones

- **d) (`Realizando una búsqueda a lo largo de una arista del poliedro formado por las restricciones.`) — Correcta única:**
  - *Responde al enunciado:* Sí, completamente. Captura exactamente el paso entre una solución básica factible (vértice) y la adyacente mediante incremento de una variable no básica (p. 166, 168). *(La degeneración $b_p=0$ cambia de base sin desplazarse a otro vértice, por lo que no contradice el paso «de una SBF a otra» distinta.)*
- **a) (`Siguiendo la dirección de máximo descenso de la función objetivo.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. El Simplex no sigue $-\mathbf{c}$ por el interior ni proyecta $-\mathbf{c}$; pivota entre vértices vecinos (pp. 166–168).
- **b) (`Resolviendo un sistema de ecuaciones lineales.`) — `D. Distractor plausible` (procedimiento estático verdadero para evaluar una base, pero no responde a cómo se mueve de una a otra):**
  - *Responde al enunciado:* No. Resolver $\mathbf{A}_{\mathcal{B}}\mathbf{x}_{\mathcal{B}}=\mathbf{b}$ (p. 166) obtiene las coordenadas de *una* base ya elegida, pero no describe el mecanismo de transición ni la dirección de movimiento de una solución básica factible a otra (elección de variable entrante $c_q<0$, recorrido lineal unidimensional y criterio de cociente mínimo para no perder factibilidad). Además el algoritmo opera por eliminación Gauss-Jordan de pivoteo sobre la tabla (pp. 167–168).
- **c) (`Utilizando un método de gradiente conjugado.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. El gradiente conjugado es un método de optimización sin restricciones ajeno a PL.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Ninguna hipótesis omitida invalidante; el propio enunciado es autosuficiente.
- **Compatibilidad simultánea:** `b.` es un distractor plausible que no responde a la transición; solo `d.` contesta al enunciado. Resultado: **única confirmada (`A`)**, clave `d`.

---

## P08

- **Página en `Parcial_2oh.pdf`:** p. 2 · **Clave actual en app:** `c`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `c` · **Opciones distractoras:** `a` *(D: distractor plausible)*, `b`, `d`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`, precisando la condición exacta y catalogando `a.` como `D. Distractor plausible`.

### Enunciado y opciones literales

> ¿Cómo se incorpora una restricción a la función objetivo en un método de Penalización?
>
> a.Restando un término de penalización que es negativo cuando la restricción se viola.
> b.Multiplicando la función objetivo por un factor de penalización.
> c.Añadiendo un término de penalización que es positivo cuando la restricción se viola.
> d.Añadiendo una restricción adicional al problema.

### Interpretación literal del enunciado

Se pregunta por la regla mediante la cual una restricción pasa a formar parte de la función objetivo en el método de penalización.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 6, ec. (6.1) (p. 126 / PDF p. 4): la forma estándar de todo problema con restricciones es **minimizar $f(\mathbf{x})$**. Cap. 10, Sec. 10.1, ec. (10.1)–(10.2) (p. 208 / PDF p. 86): «sustituir el término infinito por una función de penalización $p(\mathbf{x})$, que se anula en los puntos factibles y es positiva en los infactibles, multiplicada por un parámetro $\rho > 0$: minimizar $f(\mathbf{x}) + \rho p(\mathbf{x})$».
- **Interpretación matemática:** Si un problema fuese de maximización directa sin convertir a minimización ($\min -f$), o si alguien definiera artificialmente una «función negativa» $q(\mathbf{x})<0$ en puntos infactibles y escribiera $f(\mathbf{x}) - \rho q(\mathbf{x})$, algebraicamente el resultado en minimización sería idéntico a sumar $\rho (-q(\mathbf{x})) > 0$. Sin embargo, en el temario, $p(\mathbf{x})$ siempre es no negativa ($p\ge 0$) y se *añade* en minimización.
- **Conocimiento externo:** Ninguno requerido; la convención de signos $p(\mathbf{x})\ge 0$ proviene íntegramente del temario.

### Evaluación individual de las cuatro opciones

- **c) (`Añadiendo un término de penalización que es positivo cuando la restricción se viola.`) — Correcta condicionada a minimización estándar y $p(\mathbf{x})\ge 0$:**
  - *Responde al enunciado:* Sí, reproduce exactamente la ecuación (10.1) y definición de la p. 208 bajo minimización estándar.
- **a) (`Restando un término de penalización que es negativo cuando la restricción se viola.`) — `D. Distractor plausible` (equivalencia aritmética con convención contraria a los apuntes):**
  - *Responde al enunciado:* No bajo el temario. Aunque $-(-r) = +r$ en aritmética, la p. 208 define expresamente que una función de penalización «es positiva en los infactibles» (ec. 10.2) y se suma a $f(\mathbf{x})$ (ec. 10.1). No existe en los apuntes una definición de «término de penalización negativo».
- **b) (`Multiplicando la función objetivo por un factor de penalización.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. La penalización en (10.1) es aditiva, no multiplicativa (multiplicar incluso fallaría si $f(\mathbf{x})<0$ o $f(\mathbf{x})=0$).
- **d) (`Añadiendo una restricción adicional al problema.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. El método elimina las restricciones convirtiéndolo en una secuencia sin restricciones (pp. 207–208, 218).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** El enunciado omite explicitar «en un problema de minimización» y la convención $p(\mathbf{x})\ge 0$; ambas son la convención uniforme de toda la Parte II del profesor (ec. 6.1 y 10.1), lo que permite resolver `c.` sin introducir hipótesis extrañas al curso.
- **Compatibilidad simultánea:** `a.` y `c.` obedecen a convenciones de signo mutuamente excluyentes para el término de penalización. Resultado: **única condicionada (`C`)**, clave `c`.

---

## P10

- **Página en `Parcial_2oh.pdf`:** p. 2 · **Clave actual en app:** `c`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `c` · **Opciones distractoras:** `a`, `b`, `d`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`.

### Enunciado y opciones literales

> ¿Cuál es la interpretación geométrica de la condición ∇f = λ∇g en un problema de optimización con una restricción?
>
> a.Las funciones f y g tienen derivadas parciales iguales.
> b.La función f tiene un punto de inflexión.
> c.Las curvas de nivel de f y g son tangentes en el punto óptimo.
> d.La restricción no afecta el valor de f.

### Interpretación literal del enunciado

Se pregunta qué significa geométricamente la condición $\nabla f = \lambda\nabla g$ en optimización restringida con una sola restricción.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 7, Sec. 7.1.1, ec. (7.2), Fig. 7.1 y Ej. 7.1 (pp. 142–143 / PDF pp. 20–21): para una igualdad $h(\mathbf{x})=0$, la condición $\nabla f(\mathbf{x}^*)=\lambda\nabla h(\mathbf{x}^*)$ significa literalmente que «en el mínimo la curva de nivel de $f$ que pasa por $\mathbf{x}^*$ es tangente a la restricción» (y en Fig. 7.1 y Ej. 7.1 también en el máximo). Teo. 7.1 (p. 144): requiere diferenciabilidad continua y regularidad $\nabla h(\mathbf{x}^*)\ne\mathbf{0}$.
- **Interpretación matemática:** El examen escribe $g$ para la restricción en lugar de $h$ (en `Apuntes Tema 3.pdf`, $h=0$ es igualdad y $g\le 0$ es desigualdad, donde la ecuación lleva signo $-\nabla f = \mu\nabla g$ con $\mu\ge 0$ cuando es activa). Además, la ecuación $g(\mathbf{x})=0$ es en sí misma la curva/superficie de nivel $0$ de $g$, y la tangencia ocurre cuando $\nabla f\ne \mathbf{0}, \nabla g\ne\mathbf{0}$ en todo punto estacionario restringido (mínimo, máximo o silla), no exclusivamente en un único «punto óptimo».
- **Conocimiento externo:** Ninguno relevante.

### Evaluación individual de las cuatro opciones

- **c) (`Las curvas de nivel de f y g son tangentes en el punto óptimo.`) — Correcta condicionada (notación $g$, regularidad y punto estacionario):**
  - *Responde al enunciado:* Sí, reproduce la interpretación geométrica de la p. 142 bajo las tres condiciones señaladas (restricción de igualdad denotada por $g$, regularidad $\nabla g\ne\mathbf{0}$ y $\nabla f\ne\mathbf{0}$, y lectura de «punto óptimo» como candidato estacionario).
- **a) (`Las funciones f y g tienen derivadas parciales iguales.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. $\nabla f = \lambda\nabla g$ exige proporcionalidad (paralelismo), no igualdad ($\lambda=1$ es solo un caso particular aislado; p. ej. Ej. 7.1 tiene $\lambda=\pm 1/2$).
- **b) (`La función f tiene un punto de inflexión.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. El paralelismo de gradientes caracteriza extremos restringidos (incluso para $f$ lineal sin puntos de inflexión como en el Ej. 7.1).
- **d) (`La restricción no afecta el valor de f.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Por Sec. 7.1.4 (p. 146), $\frac{df^*}{dc}=\lambda^*$: si $\lambda^*\ne 0$, la restricción modifica directamente la posición del óptimo y el valor óptimo.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Leer $g$ como restricción de igualdad activa/regular ($\nabla g\ne\mathbf{0}$) frente a la notación $h$ del Cap. 7, y entender «punto óptimo» en sentido de extremo/estacionario regular. El contexto de Lagrange del propio enunciado permite resolverlo sin ambigüedad entre opciones.
- **Compatibilidad simultánea:** Ninguna otra alternativa es correcta. Resultado: **única condicionada (`C`)**, clave `c`.

---

## P12

- **Página en `Parcial_2oh.pdf`:** p. 3 · **Clave definitiva en app:** `d` *(respuesta única confirmada)*
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a` *(D: distractor plausible)*, `b`, `c`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`, clasificando `a.` formalmente como `D. Distractor plausible` (fuera de la convención de tabla de los apuntes).

### Enunciado y opciones literales

> ¿Qué representa el criterio de optimalidad en el método Simplex para problemas de minimización?
>
> a.Todos los coeficientes en la fila de la función objetivo son menores o iguales a cero.
> b.Las variables de holgura se han eliminado del modelo.
> c.Todos los coeficientes en la tabla Simplex son positivos.
> d.Todos los coeficientes en la fila de la función objetivo son mayores o iguales a cero.

### Interpretación literal del enunciado

Se pregunta por la condición de parada (optimalidad) observable en la fila de la función objetivo de la tabla Simplex cuando se minimiza.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 8, Sec. 8.4.2 (p. 168 / PDF p. 46): «Si todos los costes reducidos son no negativos, $c_j \ge 0$, ninguna variable puede mejorar la función objetivo y la solución actual es óptima. En la esquina inferior derecha de la tabla se acumula el valor $-z$». Algoritmo 25 (p. 169 / PDF p. 47): `while ∃ c_j < 0`. Ejemplo 8.4 (p. 170) y Ejemplo 8.5 (p. 173, donde en la tabla final de la Fase I/II aparece $-7/2$ en la celda derecha $-z$).
- **Interpretación matemática:** La última fila de la tabla en el temario contiene los costes reducidos $c_j = \partial z/\partial x_j$ de las variables (para $\min$), de modo que parar requiere $c_j \ge 0$ para toda variable $j$. No aplica a la celda del término independiente $-z$ (última columna de esa fila), que será negativa siempre que $z^* > 0$.
- **Conocimiento externo:** En otros manuales clásicos de Investigación Operativa que escriben la fila objetivo como $z - \sum c_j x_j = 0$ (pasando los costes reducidos restando al lado izquierdo), los coeficientes impresos en esa fila para minimización son $\le 0$ (`a.`).

### Evaluación individual de las cuatro opciones

- **d) (`Todos los coeficientes en la fila de la función objetivo son mayores o iguales a cero.`) — Correcta condicionada (convención de tabla del curso y solo coeficientes de variables):**
  - *Responde al enunciado:* Sí, dentro de la convención exacta de la Sec. 8.4.2–8.4.3 de `Apuntes Tema 3.pdf` y excluyendo el término independiente $-z$.
- **a) (`Todos los coeficientes en la fila de la función objetivo son menores o iguales a cero.`) — `D. Distractor plausible` (verdadero en otra convención bibliográfica o en maximización directa, falso en el temario del curso):**
  - *Responde al enunciado:* No según `Apuntes Tema 3.pdf`, que fija explícitamente la convención $c_j\ge 0$ para minimización (pp. 168–170).
- **b) (`Las variables de holgura se han eliminado del modelo.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Las holguras forman parte del modelo en forma de igualdad y pueden seguir siendo básicas $>0$ en el óptimo si la restricción no es activa (Ejercicio 8.4, p. 182: $s_2=1$).
- **c) (`Todos los coeficientes en la tabla Simplex son positivos.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. El cuerpo de la tabla contiene habitualmente ceros y números negativos (véase tabla óptima de p. 170: $-1/15, -1/6, 0$).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Depende de adoptar la convención de costes reducidos $+c_j$ de `Apuntes Tema 3.pdf` (pp. 168–170: todos los costes reducidos no negativos $c_j\ge 0$ indican optimalidad en minimización), excluyendo la celda $-z$. La opción `a.` ($\le 0$) **no** es segunda respuesta válida bajo el temario. Dentro de la asignatura es resoluble unívocamente hacia `d.`.
- **Compatibilidad simultánea:** `a.` y `d.` son mutuamente excluyentes (excepto en el caso nulo $c_j=0$ para todo $j$). Resultado: **única condicionada (`C`)**, clave `d`.

---

## P13

- **Página en `Parcial_2oh.pdf`:** p. 3 · **Clave definitiva en app:** `d` *(respuesta única confirmada)*
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a` *(D: distractor plausible)*, `b`, `c`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`.

### Enunciado y opciones literales

> Si utilizamos programación lineal para resolver un problema de regresión L1, ¿qué variables se optimizan?
>
> a.Las pendientes de las rectas de regresión.
> b.La correlación entre las variables.
> c.Los residuos al cuadrado.
> d.Variables auxiliares que minimizan los errores absolutos.

### Interpretación literal del enunciado

Se pregunta qué variables aparecen sometidas a optimización cuando un problema de regresión $L_1$ se formula como programación lineal.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 8, Sec. 8.6.1 y 8.6.3, ec. (8.7) (pp. 175–177 / PDF pp. 53–55): en la formulación PL de la regresión lineal $f(x;a,b)=ax+b$ con norma $L_1$, las incógnitas son el vector completo $(a,b,s_1,\dots,s_N)^\top$, la función objetivo es $\min_{a,b,\mathbf{s}} \sum_{i=1}^N s_i$ con vector de costes $\mathbf{f}=(0,0,1,\dots,1)^\top$, y las restricciones son $ax_i+b-s_i\le y_i$ y $-ax_i-b-s_i\le -y_i$.
- **Interpretación matemática:** En sentido estricto de PL, *todas* las componentes de $(a,b,s_1,\dots,s_N)^\top$ son variables de decisión que se optimizan conjuntamente. Sin embargo, únicamente las variables auxiliares $s_1,\dots,s_N$ llevan coeficiente no nulo ($=1$) en la función objetivo linealizada ($\min \sum s_i$).
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **d) (`Variables auxiliares que minimizan los errores absolutos.`) — Correcta condicionada (alude a las variables con coste no nulo en la función objetivo del PL):**
  - *Responde al enunciado:* Sí bajo la interpretación estándar del examen («las variables que se minimizan explícitamente en el objetivo del PL linealizado $L_1$», p. 176), aunque $(a,b)$ también son variables de decisión libres acopladas por las restricciones.
- **a) (`Las pendientes de las rectas de regresión.`) — `D. Distractor plausible` (parcialmente cierta para el parámetro $a$, pero incompleta e imprecisa):**
  - *Responde al enunciado:* No completamente. (1) En una recta de regresión $ax+b$ hay *una* pendiente $a$ (no «rectas» en plural) junto al término independiente $b$; omitir $b$ y las variables auxiliares $s_i$ deja fuera precisamente el elemento característico de la formulación PL de $L_1$ (pp. 175–177). (2) Además `a.` tampoco menciona el criterio $L_1$ (también en $L_2$ o $L_\infty$ se ajustan pendientes).
- **b) (`La correlación entre las variables.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. La correlación no es variable de decisión ni se optimiza en (8.7).
- **c) (`Los residuos al cuadrado.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Corresponde a la norma $L_2$ (mínimos cuadrados, p. 175).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Leer «qué variables se optimizan» con foco en las variables que representan los términos minimizados en la función objetivo de la formulación PL de $L_1$ (ec. 8.7, p. 176). Frente a los defectos de `a.` (plural impreciso, omite $b$ y omite la linealización $L_1$), solo `d.` es seleccionable.
- **Compatibilidad simultánea:** En el modelo completo $(a,b,\mathbf{s})$, `a.` sería un subconjunto mal formulado de las variables del modelo y no una respuesta completa equivalente a `d.`. Resultado: **única condicionada (`C`)**, clave `d`.

---

## P14

- **Página en `Parcial_2oh.pdf`:** p. 3 · **Clave definitiva en app:** `a` *(corregida desde `c` en el cierre definitivo)*
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** **`a`** · **Opciones distractoras:** `b`, `c` *(D: distractor de parametrización externa $\mu\,p_{\text{barrier}}$)*, `d`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`, pero **se corrige la clave de `c` a `a`** para alinear estrictamente la resolución con la convención $1/\rho$ de `Apuntes Tema 3.pdf` (Cap. 10, ec. 10.5 y Algoritmo 29, p. 214), evitando confundirla con formulaciones externas que multiplican directamente por el parámetro.

### Enunciado y opciones literales

> En un método de Punto Interior, ¿por qué puede resultar problemático reducir excesivamente el parámetro de barrera (ρ) en las últimas iteraciones?
>
> a.Porque la función de barrera pasa a dominar completamente la función objetivo.
> b.Porque las derivadas de la función de barrera desaparecen y el algoritmo pierde toda capacidad de optimización.
> c.Porque pueden aparecer problemas de condicionamiento numérico al aproximarse a la frontera de la región factible.
> d.Porque la región factible se transforma automáticamente en una región no convexa.

### Interpretación literal del enunciado

Se pregunta qué problema surge cuando el parámetro de barrera $\rho$ se reduce excesivamente, apareciendo en el enunciado la frase «en las últimas iteraciones».

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 10, Sec. 10.3, ec. (10.5) y Algoritmo 29 (p. 214 / PDF p. 92): el profesor escribe $\min_{\mathbf{x}} f(\mathbf{x}) + \frac{1}{\rho}\,p_{\text{barrier}}(\mathbf{x})$, donde la influencia de la barrera es proporcional a $1/\rho$: «Para valores pequeños de $\rho$, la barrera mantiene la solución alejada de la frontera; al aumentar $\rho$, su influencia disminuye en el interior y la solución se acerca a la del problema original» (y Ejemplo 10.4, p. 215 / PDF p. 93). Notas y referencias (p. 222 / PDF p. 100): los métodos clásicos de barrera sufrieron mal condicionamiento al acercarse a la frontera ($1/\rho \to 0^+$ cuando $\rho$ crece demasiado).
- **Interpretación matemática y corrección de cierre:** Bajo la convención $1/\rho$ del temario del profesor, disminuir $\rho$ **aumenta** $1/\rho$ (incrementa la influencia de la barrera hasta dominar completamente $f(\mathbf{x})$, opción **`a.`**), mientras que aumentar $\rho$ disminuye $1/\rho$. *Nota histórica:* en revisiones anteriores se propuso provisionalmente `c.` leyendo «en las últimas iteraciones» según la parametrización alternativa $f(\mathbf{x})+\mu\,p_{\text{barrier}}(\mathbf{x})$ con $\mu\to 0^+$. En la consolidación definitiva prevalece estrictamente la convención $1/\rho$ de `Apuntes Tema 3.pdf`, corrigiéndose la clave de `c` a **`a`**.
- **Conocimiento externo:** Conocimiento de contraste: otras referencias (p. ej. Nocedal y Wright, cap. 19) escriben $\mu\,p_{\text{barrier}}(\mathbf{x})$ con $\mu\to 0^+$, convención distinta que no debe mezclarse con la ec. (10.5) del curso.

### Evaluación individual de las cuatro opciones

- **a) (`Porque la función de barrera pasa a dominar completamente la función objetivo.`) — Correcta definitiva (`a`, bajo la convención $1/\rho$ de ec. 10.5):**
  - *Responde al enunciado:* Sí bajo la formulación oficial $f(\mathbf{x}) + \frac{1}{\rho}\,p_{\text{barrier}}(\mathbf{x})$ (p. 214): al disminuir excesivamente $\rho$, aumenta $1/\rho$ y la barrera pasa a dominar el objetivo, alejando la solución del óptimo original.
- **c) (`Porque pueden aparecer problemas de condicionamiento numérico al aproximarse a la frontera de la región factible.`) — `D. Distractor plausible` (cierta solo bajo una parametrización externa $\mu\,p_{\text{barrier}}$ con $\mu\to 0^+$, opuesta a la ec. 10.5):**
  - *Responde al enunciado:* No bajo la convención $1/\rho$ de `Apuntes Tema 3.pdf`: en la p. 214 acercarse a la frontera y provocar mal condicionamiento ocurre cuando $\rho$ **aumenta** excesivamente ($1/\rho \to 0^+$), no al reducirlo. *(Históricamente fue la clave provisional `c`, sustituida en el cierre por `a`.)*
- **b) (`Porque las derivadas de la función de barrera desaparecen y el algoritmo pierde toda capacidad de optimización.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Al acercarse al borde ($g_j\to 0^-$), el gradiente ($\propto -1/g_j$) y la Hessiana ($\propto 1/g_j^2$) crecen hacia infinito, no desaparecen (pp. 213–215).
- **d) (`Porque la región factible se transforma automáticamente en una región no convexa.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Variar $\rho$ no altera la región factible $\mathcal{X}$.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Adoptar estrictamente la convención $1/\rho$ de `Apuntes Tema 3.pdf` (ec. 10.5, p. 214) pese a la mención «en las últimas iteraciones» del enunciado; requiere advertencia previa visible en la app coherente con `a`.
- **Compatibilidad simultánea:** `a.` y `c.` corresponden a sentidos opuestos del parámetro ($\frac{1}{\rho}$ vs $\mu$). Resultado bajo el temario del profesor: **única condicionada (`C`)**, clave definitiva **`a`**.

---

## P18

- **Página en `Parcial_2oh.pdf`:** p. 4 · **Clave actual en app:** `a`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `a` · **Opciones distractoras:** `b`, `c`, `d`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`.

### Enunciado y opciones literales

> En el método Simplex, ¿qué se interpreta si el valor óptimo de la función objetivo es cero?
>
> a.La solución óptima no genera beneficios ni costos.
> b.El problema tiene múltiples soluciones óptimas.
> c.No existe solución factible.
> d.Todas las variables básicas son cero.

### Interpretación literal del enunciado

Se pregunta qué interpretación corresponde al hecho de que el método Simplex alcance un valor óptimo $z^*=0$.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 8, Sec. 8.1 (p. 160 / PDF p. 38): al formular problemas lineales, la función objetivo expresa «el beneficio a maximizar o el coste a minimizar». Sec. 8.4.4 (*Fase de inicio*, p. 171 / PDF p. 49): si el mínimo del problema auxiliar $\min \sum y_i$ es $0$, «la solución proporciona un vértice del problema original» (es decir, el problema original es **factible**; si es positivo, es infactible). Sec. 8.4.5 (p. 173 / PDF p. 51): las múltiples soluciones óptimas se identifican por coste reducido nulo en alguna variable no básica.
- **Interpretación matemática:** Si se está en la fase principal de optimización (**Fase II**) con un objetivo neto económico ($z=\mathbf{c}^\top\mathbf{x}$ midiendo beneficio o coste), $z^*=0$ significa beneficio/coste neto nulo (aunque aritméticamente también puede ocurrir si beneficios positivos y costes positivos se cancelan entre sí). Si se estuviera en **Fase I**, $z^*_{\text{aux}}=0$ significaría factibilidad del problema original (ninguna opción `a.`–`d.` recoge eso).
- **Conocimiento externo:** Interpretación económica estándar de $z^*=0$ cuando $\mathbf{c}^\top\mathbf{x}$ modela beneficios o costes totales sin ingresos y costes compensados por separado.

### Evaluación individual de las cuatro opciones

- **a) (`La solución óptima no genera beneficios ni costos.`) — Correcta condicionada (Fase II + sentido económico neto sin compensación):**
  - *Responde al enunciado:* Sí bajo la interpretación económica de la Sec. 8.1 (p. 160) en Fase II (p. 172) y asumiendo ausencia de términos positivos/negativos que se anulen mutuamente.
- **b) (`El problema tiene múltiples soluciones óptimas.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Que $z^*=0$ no implica múltiples óptimos (p. ej. $\min x_1+x_2$ s.a. $x_1,x_2\ge 0$ tiene óptimo único en $(0,0)$ con $z^*=0$), y las soluciones múltiples se detectan por costes reducidos nulos en no básicas (p. 173).
- **c) (`No existe solución factible.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. En Fase I (p. 171), la infactibilidad corresponde a óptimo $>0$, nunca $=0$; y en Fase II la existencia de óptimo finito presupone factibilidad.
- **d) (`Todas las variables básicas son cero.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Puede haber variables básicas positivas con coste $0$ (como variables de holgura en restricciones inactivas) o variables con costes de signos opuestos cuya combinación valga $0$.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Suponer **Fase II** (optimización del problema original, no Fase I) e interpretación económica neta directa del objetivo. Aunque el enunciado omite la fase y tal sentido económico, `b.`, `c.` y `d.` son falsas en todo caso, por lo que entre las 4 alternativas solo `a.` resulta compatible.
- **Compatibilidad simultánea:** Ninguna otra opción es válida. Resultado: **única condicionada (`C`)**, clave `a`.

---

## P19

- **Página en `Parcial_2oh.pdf`:** p. 4 · **Clave definitiva en app:** `b`, `d` *(selección múltiple estricta; inicialmente `b`)*
- **Clasificación definitiva:** `B. Respuesta múltiple confirmada`
- **Opciones correctas:** **`b`**, **`d`** · **Opciones distractoras:** `a`, `c`
- **Contraste con auditoría previa:** Se **confirma definitivamente** como **`B. Respuesta múltiple confirmada`** (antes `POSIBLE_RESPUESTA_MULTIPLE`), resolviendo de manera expresa las cinco comprobaciones de la Sección 5 sobre `b.`, `d.` y `linprog`.

### Enunciado y opciones literales (verificados en `Parcial_2oh.pdf`, p. 4)

> ¿Qué método se utiliza comúnmente para resolver problemas de regresión L1 formulados como programación lineal?
>
> a.Método de Ramificación y Acotación.
> b.Método Simplex.
> c.Método de los Multiplicadores de Lagrange.
> d.Método de Punto Interior.

### Comprobación específica solicitada (Sección 5): `b) Método Simplex` vs `d)` y el papel de `linprog`

1. **Verificación literal de las opciones en `Parcial_2oh.pdf` (p. 4):**
   - La opción **`d.`** del examen original es literalmente **`Método de Punto Interior`**, **NO `linprog`**. (`linprog` no aparece en ninguna alternativa de `P19`.)
2. **Qué pregunta exactamente el enunciado:**
   - Pregunta qué **método** (algoritmo/familia algorítmica de resolución) se utiliza comúnmente cuando un problema de regresión $L_1$ **ya está formulado como programación lineal** (no pregunta por la formulación original no diferenciable, ni limita a problemas pequeños, ni pregunta qué función de MATLAB lo ejecuta).
3. **Qué significa cada opción (`b.` vs `d.`) y nivel conceptual:**
   - **`b. Método Simplex`:** algoritmo clásico de programación lineal (Cap. 8, Sec. 8.4, p. 166) que recorre vértices de un poliedro en forma de igualdad.
   - **`d. Método de Punto Interior`:** familia algorítmica moderna de programación lineal y convexa/no lineal (Cap. 8, pp. 173–174, 186; Cap. 10, Sec. 10.3.1, p. 216) basada en barreras/trayectoria central y pasos primal-dual de complejidad polinómica.
   - **Mismo nivel conceptual:** ambas opciones nombran **métodos algorítmicos generales de resolución de problemas de programación lineal** (`Método Simplex` y `Método de Punto Interior`), no se está mezclando un método matemático con una función de software.
4. **Por qué la presencia de `linprog` en `Apuntes Tema 3.pdf` constituye evidencia directa a favor de `d.` (y no confusión de categoría):**
   - En la Sec. 8.6.3 (*Regresión lineal con normas $L_1$ y $L_\infty$*, pp. 176–177 / PDF pp. 54–55), el profesor construye paso a paso las matrices $\mathbf{A}, \mathbf{b}, \mathbf{f}$ de la regresión $L_1$ específicamente «**Para resolverlo con `linprog`**», y en el Ejemplo 8.6 (p. 177) la resuelve invocando `linprog`.
   - Apenas tres páginas antes, en la Sec. 8.4.6 (p. 174 / PDF p. 52), al explicar qué algoritmo ejecuta `linprog`, el profesor escribe textualmente: «Por defecto, utiliza **un método de punto interior** o un método dual Simplex».
   - Y en las Notas de la p. 186 (PDF p. 64) y Sec. 10.3.1 (p. 216 / PDF p. 94) enfatiza que los **métodos de punto interior** tienen complejidad polinómica, son competitivos con el Simplex en problemas grandes (y en regresión $L_1$ con $N$ datos hay $N+2$ variables y $2N$ desigualdades, p. 176), y forman parte estándar de los solvers comerciales actuales (`Gurobi`, `CPLEX`, `HiGHS`).
5. **Conclusión sobre compatibilidad simultánea en el enunciado exacto:**
   - Una vez que el enunciado precisa **«formulados como programación lineal»**, cualquier método estándar de resolución común de PL es directamente válido: tanto `b.` (*Método Simplex*, citado expresamente en pp. 175, 186 y 218) como `d.` (*Método de Punto Interior*, algoritmo por defecto de `linprog` en p. 174 con el que el curso resuelve la regresión $L_1$ en pp. 176–177) **responden completamente al enunciado exacto sin modificarlo, sin añadir hipótesis y al mismo nivel conceptual**.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):**
  - *A favor de `b.`:* p. 175 (PDF p. 53: «Es un problema lineal que podemos resolver con el método Simplex»), p. 186 (PDF p. 64: variante de Barrodale y Roberts del Simplex para $L_1$), p. 218 (PDF p. 96: «Método Simplex [...] Permite resolver problemas como la regresión robusta con normas $L_1$ y $L_\infty$»).
  - *A favor de `d.`:* p. 174 (PDF p. 52: `linprog` «Por defecto, utiliza un método de punto interior o un método dual Simplex»), pp. 176–177 (PDF pp. 54–55: formulación de regresión $L_1$ «Para resolverlo con `linprog`» y Ejemplo 8.6 con `linprog`), p. 186 (PDF p. 64: punto interior competitivo en problemas grandes), p. 216 (PDF p. 94: punto interior en PL con 20–60 iteraciones).
- **Interpretación matemática:** Formulado en (8.7) (p. 175–176), el ajuste $L_1$ es un PL continuo convexo ordinario ($\min \mathbf{f}^\top \mathbf{z}$ s.a. $\mathbf{Az}\le\mathbf{b}$); tanto el algoritmo Simplex (primal/dual o especializado Barrodale-Roberts) como los métodos primal-dual de Punto Interior son métodos principales y de uso cotidiano para resolverlo.
- **Conocimiento externo:** Confirma igualmente que en paquetes estadísticos y de optimización (`R`, `MATLAB`, `SciPy/HiGHS`) tanto las variantes de Simplex como los métodos de punto interior (Portnoy-Koenker 1997) se usan comúnmente para regresión cuantílica / $L_1$, especialmente a mediana y gran escala.

### Evaluación individual de las cuatro opciones

- **a) (`Método de Ramificación y Acotación.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Ramificación y Acotación resuelve programación *entera* (Cap. 9, pp. 187–191); en (8.7) las variables $(a,b,s_1,\dots,s_N)$ son todas continuas/reales.
- **b) (`Método Simplex.`) — Correcta:**
  - *Responde al enunciado:* Sí, completamente. Citado de forma reiterada en pp. 175, 186 y 218 como método para la formulación PL de $L_1$.
- **c) (`Método de los Multiplicadores de Lagrange.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. La p. 175 descarta Lagrange/gradiente sobre la norma $L_1$ por no ser diferenciable, y tras formularla como PL de gran número de desigualdades tampoco se resuelve por enumeración clásica de Lagrange/KKT (p. 149, 207).
- **d) (`Método de Punto Interior.`) — Correcta:**
  - *Responde al enunciado:* Sí, completamente. Es uno de los dos algoritmos por defecto de `linprog` (p. 174), herramienta con la que el propio curso plantea y resuelve la regresión $L_1$ en las pp. 176–177, y método estándar de PL (pp. 186, 216). No es un mero distractor ni requiere cambiar el enunciado.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Ninguna hipótesis omitida: el enunciado especifica «formulados como programación lineal», condición suficiente para que **ambos `b.` y `d.` respondan literalmente al mismo nivel conceptual**.
- **Compatibilidad simultánea:** Completamente compatibles como métodos de uso común en PL. Resultado: **respuesta múltiple confirmada (`B`)**, opciones correctas **`b, d`** (en la aplicación deben marcarse **ambas** para considerarla correcta; marcar solo una es incorrecto).

---

## P22

- **Página en `Parcial_2oh.pdf`:** p. 5 · **Clave actual en app:** `b`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `b` · **Opciones distractoras:** `a` *(D: distractor plausible)*, `c`, `d`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`, destacando expresamente que el propio enunciado **NO basta** para justificar la omisión de la Fase I (p. 171) sin acotar el alcance de «sin modificaciones» a la ec. (8.3).

### Enunciado y opciones literales

> Si se desea minimizar una función objetivo con restricciones de igualdad, ¿cómo se adapta para resolverlo con el método Simplex?
>
> a.Se convierte en un problema de maximización multiplicando la función objetivo por -1.
> b.Se resuelve directamente sin modificaciones.
> c.Se utiliza un conjunto de variables de holgura para convertir las restricciones en relaciones de desigualdad.
> d.Se agrega una nueva restricción que garantiza una cota inferior.

### Interpretación literal del enunciado

Se pregunta qué transformación de adaptación requiere un problema de minimización con restricciones de igualdad para poder aplicarle el método Simplex.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 8, Sec. 8.3, ec. (8.3) (p. 164 / PDF p. 42): la *forma de igualdad* es $\min_{\mathbf{x}} \mathbf{c}^\top\mathbf{x}$ sujeto a $\mathbf{Ax}=\mathbf{b}, \mathbf{x}\ge\mathbf{0}$ y «Es la forma que utiliza el método Simplex» (repetido en Sec. 8.4, p. 166 / PDF p. 44). Sin embargo, la misma Sec. 8.3 (p. 164) indica transformar variables libres en $x^+-x^-$, y la Sec. 8.4.4 (*Fase de inicio*, p. 171 / PDF p. 49) dice literalmente: «Si el problema no tiene una base factible evidente (**por ejemplo, cuando las restricciones ya son de igualdad** o cuando hay restricciones de tipo $\ge$), necesitamos encontrar un primer vértice [...] La idea es introducir unas **variables artificiales $\mathbf{y}\ge\mathbf{0}$** y resolver el problema auxiliar [...] donde hemos supuesto $\mathbf{b}\ge\mathbf{0}$ (si algún $b_i<0$, basta con multiplicar su ecuación por $-1$)».
- **Interpretación matemática:** Existe una tensión real en la redacción de `b.`: en el sentido algebraico de comparar $\min +$ igualdades frente a maximización y holguras, ya coincide con la plantilla (8.3) («minimizar» y «igualdades»); pero *resolutivamente*, ejecutar directamente el Simplex presupone linealidad, $\mathbf{x}\ge\mathbf{0}$, $\mathbf{b}\ge\mathbf{0}$ y **disponer de una base factible inicial**. Si no se dispone de base factible inicial, puede ser necesario introducir variables artificiales y utilizar una fase de inicio (Sec. 8.4.4, p. 171), aunque no es correcto afirmar que siempre se necesiten variables artificiales ni que todo problema con igualdades entre directo sin preparación.
- **Conocimiento externo:** Confirma lo mismo: en forma estándar canónica con igualdades, el Simplex requiere invariablemente fase de arranque (dos fases o Gran M) salvo que ya exista una base identidad visible.

### Evaluación individual de las cuatro opciones

- **b) (`Se resuelve directamente sin modificaciones.`) — Correcta condicionada (alcance acotado a ec. 8.3 y base factible inicial disponible):**
  - *Responde al enunciado:* Condicionalmente. Solo es defendible entendiendo «sin modificaciones» respecto a ec. (8.3) (ni cambiar $\min$ a $\max$ ni añadir holguras a igualdades) asumiendo linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y una base factible inicial; si falta esta última, puede requerir variables artificiales y Fase I (p. 171).
- **a) (`Se convierte en un problema de maximización multiplicando la función objetivo por -1.`) — `D. Distractor plausible` (falsa en `Apuntes Tema 3.pdf`; cierta solo en textos cuyo Simplex maximiza):**
  - *Responde al enunciado:* No según los apuntes del curso. Tanto (8.3) (p. 164) como el Algoritmo 25 (p. 169) formulan el Simplex directamente para **minimizar**.
- **c) (`Se utiliza un conjunto de variables de holgura para convertir las restricciones en relaciones de desigualdad.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Las holguras convierten *desigualdades* en *igualdades*, exactamente lo inverso (p. 164).
- **d) (`Se agrega una nueva restricción que garantiza una cota inferior.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Ningún procedimiento del Cap. 8 agrega una restricción artificial de cota inferior.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Requiere asumir (1) linealidad, (2) $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y (3) disponer de una base factible inicial (si no se dispone de ella, puede requerir variables artificiales y Fase I, p. 171), entendiendo «sin modificaciones» solo frente a inversión de objetivo o holguras. **El enunciado NO permite deducir estas condiciones por sí solo**; se mantiene `b` únicamente porque `a.`, `c.` y `d.` son falsas en `Apuntes Tema 3.pdf`, con aviso previo visible en la app.
- **Compatibilidad simultánea:** `a.`, `c.` y `d.` son incompatibles e incorrectas frente al texto del curso. Resultado: **única condicionada (`C`)**, clave `b`.

---

## P23

- **Página en `Parcial_2oh.pdf`:** p. 5 · **Clave actual en app:** `b`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `b` · **Opciones distractoras:** `a`, `c`, `d`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`.

### Enunciado y opciones literales

> ¿Cuál es una de las principales características de un problema de programación lineal?
>
> a.Su conjunto factible puede ser tanto convexo como cóncavo.
> b.Su solución óptima siempre se encuentra en un punto extremo del conjunto factible.
> c.No se puede resolver utilizando métodos de punto interior.
> d.Su función objetivo es no lineal.

### Interpretación literal del enunciado

Se pregunta qué propiedad caracteriza a los problemas de programación lineal. La alternativa `b.` incluye el cuantificador absoluto **«siempre»**.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 6, Sec. 6.2 (p. 128 / PDF p. 6): «La región factible es un poliedro convexo, y el mínimo, si existe, se alcanza en uno de sus vértices». Cap. 8, Sec. 8.2, **Teorema 8.1** (p. 162 / PDF p. 40): «**Si** un problema de programación lineal **tiene solución óptima** y su región factible **tiene al menos un vértice**, entonces **existe** un vértice de la región factible que es solución óptima». Y en la Figura 8.2 (p. 162) enumera los casos de *Infinitas soluciones* (todos los puntos de una arista o cara), *No acotada* e *Infactible*.
- **Interpretación matemática:** Debido a «siempre», la afirmación literal `b.` falla sin condiciones si: (1) el PL es infactible o no acotado (no tiene solución óptima); (2) la región factible carece de vértices (p. ej. $\min x_1+x_2$ s.a. $1\le x_1+x_2\le 2$ con $x_1,x_2\in\mathbb{R}$ libres, una banda sin puntos extremos); o (3) hay soluciones óptimas múltiples a lo largo de una arista/cara (donde «su solución óptima» admite puntos interiores de la arista que *no* son extremos, aunque siempre *exista* un punto extremo óptimo).
- **Conocimiento externo:** Ninguno requerido; todas las excepciones constan explícitamente en el Teorema 8.1 y Figura 8.2 (p. 162).

### Evaluación individual de las cuatro opciones

- **b) (`Su solución óptima siempre se encuentra en un punto extremo del conjunto factible.`) — Correcta condicionada (hipótesis del Teorema 8.1):**
  - *Responde al enunciado:* Sí bajo las hipótesis explícitas del Teorema 8.1 (existencia de óptimo y existencia de vértice) e interpretando que al menos un óptimo se alcanza en un vértice/punto extremo.
- **a) (`Su conjunto factible puede ser tanto convexo como cóncavo.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. La intersección finita de semiespacios e hiperplanos es siempre un poliedro convexo (p. 161 / PDF p. 39).
- **c) (`No se puede resolver utilizando métodos de punto interior.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Punto interior resuelve PLs en tiempo polinómico (pp. 173, 174, 216, 218).
- **d) (`Su función objetivo es no lineal.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. En PL la función objetivo es lineal ($\mathbf{c}^\top\mathbf{x}$, p. 160).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Hipótesis del Teorema 8.1 (existencia de óptimo y de al menos un vértice, más lectura «existe un punto extremo óptimo» en casos de empate en aristas). Resoluble dentro de la doctrina estándar de la Sec. 8.2 (p. 162) frente a tres distractores abiertamente falsos.
- **Compatibilidad simultánea:** Ninguna otra opción es válida. Resultado: **única condicionada (`C`)**, clave `b`.

---

## P25

- **Página en `Parcial_2oh.pdf`:** p. 5 · **Clave actual en app:** `c`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `c` · **Opciones distractoras:** `a`, `b`, `d` *(D: distractor plausible)*
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`, formalizando `d.` como `D. Distractor plausible` en el caso de enumeración exhaustiva de óptimos empatados.

### Enunciado y opciones literales

> En el método de Ramificación y Acotación, ¿qué sucede si el límite inferior de un nodo es igual al límite superior conocido?
>
> a.El nodo se divide en subproblemas más pequeños.
> b.Se modifica la función objetivo para ajustar los límites.
> c.El nodo puede ser descartado porque no mejora la solución.
> d.El nodo se explora para confirmar la solución.

### Interpretación literal del enunciado

Se pregunta qué ocurre en Ramificación y Acotación cuando para un nodo se da igualdad entre su límite inferior y el límite superior global conocido. Nótese la expresión cautelosa «El nodo **puede** ser descartado...» en `c.`.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 9, Sec. 9.3 (p. 190 / PDF p. 68): «Si esta cota **no mejora** la mejor solución entera encontrada hasta el momento (la solución incumbente), el subproblema se descarta sin explorarlo». Algoritmo 26 (p. 191 / PDF p. 69, minimización): líneas 8, 15 y 20 exigen desigualdad estricta `y < y_best` (luego si `y == y_best`, no entra en la cola y se descarta). Ejemplo 9.3 (p. 192 / PDF p. 70): en maximización los roles de cota superior e inferior se invierten.
- **Interpretación matemática:** Que la relajación lineal de un nodo proporcione un *límite inferior* y la incumbente proporcione un *límite superior conocido* presupone implícitamente que el problema es de **minimización** (pues en maximización la relajación del nodo da una *cota superior*, p. 192). Asimismo, descartar en caso de igualdad presupone buscar *una* solución óptima (como hace el Algoritmo 26); si se buscasen *todas* las soluciones óptimas empatadas y el nodo tuviera solución fraccionaria con cota igual al óptimo ya conocido, tendría que explorarse, si bien el propio enunciado dice «**puede** ser descartado», lo que lo hace cierto bajo esa hipótesis estándar.
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **c) (`El nodo puede ser descartado porque no mejora la solución.`) — Correcta condicionada (minimización + búsqueda de un óptimo):**
  - *Responde al enunciado:* Sí, traduce literalmente «no mejora la mejor solución entera» de la p. 190 y `y_2 < y_best` del Algoritmo 26 (p. 191).
- **a) (`El nodo se divide en subproblemas más pequeños.`) — Incorrecta (falsa en el algoritmo estándar):**
  - *Responde al enunciado:* No. Ningún subproblema hijo puede tener valor entero estrictamente menor que la cota inferior del nodo padre, así que dividirlo no puede mejorar la incumbente conocida.
- **b) (`Se modifica la función objetivo para ajustar los límites.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. La función objetivo es fija en todo el árbol.
- **d) (`El nodo se explora para confirmar la solución.`) — `D. Distractor plausible` (solo tendría sentido si no se buscara una única solución óptima sino enumerar soluciones empatadas o comprobar si existe otro óptimo entero con igual coste):**
  - *Responde al enunciado:* No al funcionamiento estándar del método expuesto en pp. 190–191. La incumbente entera ya «confirma» que el valor óptimo es a lo sumo ese límite superior, y el algoritmo descarta el nodo cuando no mejora estrictamente (`y_2 < y_best`).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Problema de **minimización** (deducible por el propio par «límite inferior de un nodo» vs «límite superior conocido») y objetivo estándar de encontrar una solución óptima (Algoritmo 26). Bajo esas condiciones, `d.` queda descartada y solo `c.` responde.
- **Compatibilidad simultánea:** `c.` y `d.` prescriben acciones contrarias en el Algoritmo 26. Resultado: **única condicionada (`C`)**, clave `c`.

---

## P27

- **Página en `Parcial_2oh.pdf`:** p. 5 · **Clave actual en app:** `d`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a`, `b`, `c`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`.

### Enunciado y opciones literales

> En un problema de optimización con una restricción acotada entre dos valores constantes, ¿cómo podemos asegurar que la variable x esté dentro del intervalo [a, b] usando una transformación trigonométrica?
>
> a.Definiendo x = a + b sin(z).
> b.Definiendo x = (a + b)/(1 + e(-z)).
> c.Definiendo x = a + (b - a) sin(z).
> d.Definiendo x = a + (b - a) sin2(z).

### Interpretación literal del enunciado

Se pregunta qué fórmula **trigonométrica** parametriza todo el intervalo cerrado $[a,b]$ para $z\in\mathbb{R}$.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 6, Ejercicio propuesto 6.7 (p. 138 / PDF p. 16): «Demuestra que la transformación $x = a + (b-a)\sin^2(\hat{x})$ elimina la restricción $a \le x \le b$». Sec. 6.4.1 (p. 130 / PDF p. 8) plantea el problema con $a\le x\le b$ (ec. 6.2).
- **Interpretación matemática:** Con $a\le b$ y leyendo `sin2(z)` como $\sin^2(z)\in[0,1]$, se cumple $a + (b-a)\cdot 0 = a$ y $a + (b-a)\cdot 1 = b$, cubriendo $[a,b]$. En `Parcial_2oh.pdf`, faltan superíndices en `sin2(z)` (`d.`) y `e(-z)` (`b.`). Si `sin2(z)` se leyera literalmente como $\sin(2z)\in[-1,1]$, `d.` también fallaría (su imagen sería $[2a-b, b]$, igual que `c.`).
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **d) (`Definiendo x = a + (b - a) sin2(z).`) — Correcta condicionada a lectura tipográfica ($\sin^2(z)$) y $a\le b$:**
  - *Responde al enunciado:* Sí, es exactamente la transformación trigonométrica del Ejercicio 6.7 (p. 138) al restituir el superíndice $\sin^2(z)$.
- **a) (`Definiendo x = a + b sin(z).`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Imagen $[a-|b|, a+|b|] \ne [a,b]$ (p. ej. si $a=1, b=3$, da $[-2,4]$).
- **b) (`Definiendo x = (a + b)/(1 + e(-z)).`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Ni es trigonométrica ni su imagen es $[a,b]$ (da $(0, a+b)$ para $e^{-z}$).
- **c) (`Definiendo x = a + (b - a) sin(z).`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Como $\sin(z)\in[-1,1]$, su imagen es $[2a-b, b]$, saliéndose por debajo de $a$ siempre que $a<b$.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Leer `sin2(z)` como $\sin^2(z)$ y asumir $a \le b$ como en (6.2). El propio enunciado junto con el Ejercicio 6.7 permite resolverla con claridad.
- **Compatibilidad simultánea:** Ninguna otra opción es correcta. Resultado: **única condicionada (`C`)**, clave `d`.

---

## P29

- **Página en `Parcial_2oh.pdf`:** p. 6 · **Clave actual en app:** `d`
- **Clasificación definitiva:** `A. Respuesta única confirmada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a`, `b`, `c`
- **Contraste con auditoría previa:** **Reclasificada a `A. Respuesta única confirmada`** (antes `UNICIDAD_CONDICIONADA`). Al decir expresamente *«si en el método de Ramificación y Acotación no se encuentra una solución entera en ninguna rama»*, el enunciado ya supone un árbol completo recorrido donde todas las ramas terminaron sin solución entera; dado que la ramificación no pierde puntos enteros (p. 190), el problema es necesariamente infactible (`d.`). El error menor en el pseudocódigo del Algoritmo 26 (p. 191: inicializar `x_best ← x`) es una nota didáctica de implementación, no una condición de validez conceptual de la respuesta.

### Enunciado y opciones literales

> ¿Qué sucede si en el método de Ramificación y Acotación no se encuentra una solución entera en ninguna rama?
>
> a.Se vuelve a un nodo anterior que se haya descartado y se exploran los subproblemas de éste.
> b.Se ajustan las restricciones para relajar el problema.
> c.Se reinicia el método utilizando unas condiciones iniciales diferentes.
> d.El problema no tiene solución.

### Interpretación literal del enunciado

Se pregunta qué conclusión lógica se deduce cuando el procedimiento completo de Ramificación y Acotación explora todas sus ramas posibles y ninguna produce una solución entera factible.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 6, Def. 6.1 (p. 126 / PDF p. 4): si $\mathcal{X}=\emptyset$, «el problema es infactible (no tiene solución)». Cap. 9, Sec. 9.3 (pp. 189–190 / PDF pp. 67–68): la ramificación realiza una «enumeración implícita» donde «Ninguna solución entera se pierde, ya que cualquier entero cumple una de las dos condiciones [$x_i\le\lfloor x_i^*\rfloor$ o $x_i\ge\lceil x_i^*\rceil$]»; y los únicos descartes ocurren por relajación infactible o por cota que no mejora una incumbente entera ya existente. En el Algoritmo 26 (p. 191 / PDF p. 69), como observación de pseudocódigo, falta inicializar `x_best` a vacío/`None` en lugar de `x` de la relajación raíz si todo es infactible.
- **Interpretación matemática:** Si no se halló solución entera en *ninguna* rama, jamás existió incumbente entera que permitiera podar por cota; por tanto todas las ramas terminales murieron por infactibilidad de su relajación lineal, demostrando matemáticamente $\mathcal{X}_{\text{entero}}=\emptyset$. *(Incluso en el caso teórico patológico de región no acotada sin puntos enteros que no terminase nunca, tampoco tendría solución, por lo que `d.` sigue siendo cierta.)*
- **Conocimiento externo:** Ninguno necesario.

### Evaluación individual de las cuatro opciones

- **d) (`El problema no tiene solución.`) — Correcta única:**
  - *Responde al enunciado:* Sí, completamente, por enumeración implícita exacta sin pérdida de soluciones enteras (pp. 126, 189–190).
- **a) (`Se vuelve a un nodo anterior que se haya descartado y se exploran los subproblemas de éste.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Sin incumbente entera previa, los únicos nodos descartados lo fueron por infactibilidad lineal, por lo que ningún subproblema descendiente suyo puede ser factible.
- **b) (`Se ajustan las restricciones para relajar el problema.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. El método resuelve el problema dado sin alterar sus restricciones.
- **c) (`Se reinicia el método utilizando unas condiciones iniciales diferentes.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Ramificación y Acotación es un algoritmo exacto determinista desde una única relajación lineal raíz (Algoritmo 26, p. 191).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Ninguna hipótesis adicional necesaria respecto al enunciado literal («en ninguna rama»). La nota del pseudocódigo Algoritmo 26 es puramente informativa.
- **Compatibilidad simultánea:** Solo `d.` es correcta. Resultado: **única confirmada (`A`)**, clave `d`.

---

## P34

- **Página en `Parcial_2oh.pdf`:** p. 7 · **Clave actual en app:** `d`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a`, `b`, `c`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`.

### Enunciado y opciones literales

> ¿Qué significa que un problema de programación entera sea "no acotado"? Elige la opción más adecuada:
>
> a.Ninguna de las otras respuestas es correcta.
> b.Que tiene infinitas soluciones óptimas.
> c.Que no tiene solución factible.
> d.Que el valor de la función objetivo puede crecer o decrecer infinitamente.

### Interpretación literal del enunciado

Se pide seleccionar la definición más adecuada de problema «no acotado» en programación entera entre las cuatro opciones.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** La definición explícita de «Solución no acotada» figura en el Cap. 8 (PL, Sec. 8.2, p. 162 / PDF p. 40): «la región no está acotada en la dirección de mejora de la función objetivo, que puede mejorarse indefinidamente». El Cap. 9 (*Programación Entera*, pp. 187–205) no incluye una definición separada de «no acotado».
- **Interpretación matemática:** Trasladado a programación entera, un problema es no acotado cuando existen puntos enteros factibles en los que el objetivo puede crecer indefinidamente hacia $+\infty$ (si es maximización) o decrecer hacia $-\infty$ (si es minimización). En sentido técnico estricto, `d.` requiere entender «puede crecer o decrecer» *según sea maximización o minimización* y sobre *puntos enteros factibles* (puesto que en un problema de minimización en que $f$ puede crecer a $+\infty$ pero está acotada por debajo, como $\min x$ s.a. $x\ge 0, x\in\mathbb{Z}$, el mínimo es $0$ y *no* es «no acotado»).
- **Conocimiento externo:** Generalización estándar de la definición de PL (p. 162) al dominio discreto $\mathbf{x}\in\mathbb{Z}^n$ (o mixto).

### Evaluación individual de las cuatro opciones

- **d) (`Que el valor de la función objetivo puede crecer o decrecer infinitamente.`) — Correcta condicionada (en la dirección de mejora min/max sobre puntos enteros factibles):**
  - *Responde al enunciado:* Sí, con la condición citada (extensión natural del Cap. 8 p. 162 al Cap. 9 y lectura según sentido min/max).
- **a) (`Ninguna de las otras respuestas es correcta.`) — Incorrecta:**
  - *Responde al enunciado:* No. La opción `d.` expresa la noción docente estándar y el enunciado solicita «Elige la opción más adecuada».
- **b) (`Que tiene infinitas soluciones óptimas.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. En «infinitas soluciones óptimas» existe un valor óptimo *finito* alcanzado en infinitos puntos (Fig. 8.2 p. 162), mientras que en «no acotado» no existe óptimo finito.
- **c) (`Que no tiene solución factible.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Eso define un problema *infactible* (Def. 6.1 p. 126, Fig. 8.2 p. 162), opuesto a tener dirección factible ilimitada.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Extender al Cap. 9 la definición de la p. 162 y leer «crecer o decrecer» en la dirección de mejora del problema (max o min) sobre puntos enteros factibles. Frente a «Elige la opción más adecuada», el contexto permite resolverla hacia `d.`.
- **Compatibilidad simultánea:** Ninguna otra opción es válida. Resultado: **única condicionada (`C`)**, clave `d`.

---

## P35

- **Página en `Parcial_2oh.pdf`:** p. 7 · **Clave actual en app:** `d`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a`, `b`, `c`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`.

### Enunciado y opciones literales

> ¿Qué ocurre con la función de barrera cuando x se aproxima a uno de los límites del intervalo?
>
> a.Se mantiene constante.
> b.Disminuye el valor de la función objetivo.
> c.Si el punto x sale del intervalo hace que vuelva a entrar en la región factible.
> d.Aumenta abruptamente el valor de la función objetivo.

### Interpretación literal del enunciado

Se pregunta qué efecto se produce con la función de barrera cuando la variable $x$ se acerca a un extremo de una restricción de intervalo (aproximándose desde el interior factible).

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 10, Sec. 10.3 (pp. 213–215 / PDF pp. 91–93) y Ejemplo 10.5 (p. 216 / PDF p. 94): la función barrera $p_{\text{barrier}}(\mathbf{x})$ «Tiende a infinito cuando $\mathbf{x}$ se acerca a la frontera de alguna restricción». En la Figura 10.2 (p. 215), la función modificada $(x+1)^2-\frac{1}{\rho}\log(x)$ «tiende a infinito en $x=0$» al acercarse al límite $x=0$ del intervalo $x\ge 0$.
- **Interpretación matemática:** La función objetivo *original* $f(x)$ no cambia al variar $x$ (no se redefine $f(x)$); lo que crece asintóticamente hacia $+\infty$ es la *función barrera* y la *función objetivo modificada con la barrera* $F(x)=f(x)+\frac{1}{\rho}p_{\text{barrier}}(x)$ en un problema estándar de minimización desde el interior.
- **Conocimiento externo:** Ninguno necesario.

### Evaluación individual de las cuatro opciones

- **d) (`Aumenta abruptamente el valor de la función objetivo.`) — Correcta condicionada (entendiendo «función objetivo modificada con la barrera» en minimización desde el interior):**
  - *Responde al enunciado:* Sí, con la precisión terminológica necesaria de leer «función objetivo» en `d.` como la función objetivo aumentada/modificada $f+\frac{1}{\rho}p_{\text{barrier}}$ (Fig. 10.2, p. 215).
- **a) (`Se mantiene constante.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. $-\log(-g_j)$ y $-1/g_j$ divergen a $+\infty$ en la frontera (pp. 213–214).
- **b) (`Disminuye el valor de la función objetivo.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Al sumar $+\frac{1}{\rho}p_{\text{barrier}}(x)\to+\infty$, la función aumentada sube bruscamente en minimización, no baja (Fig. 10.2, p. 215).
- **c) (`Si el punto x sale del intervalo hace que vuelva a entrar en la región factible.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Fuera del intervalo factible la barrera logarítmica ni siquiera es real (vale $\infty$, pp. 213–214), por lo que no puede devolver un punto exterior al interior (eso distingue a las penalizaciones exteriores de las barreras).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Leer «valor de la función objetivo» en `d.` como el valor del objetivo penalizado por la barrera en minimización, acercándose desde el interior del intervalo. Frente a los tres distractores completamente falsos, el contexto permite resolver `d.`.
- **Compatibilidad simultánea:** Ninguna otra opción es válida. Resultado: **única condicionada (`C`)**, clave `d`.

---

## P37

- **Página en `Parcial_2oh.pdf`:** p. 7 · **Clave actual en app:** `a`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `a` · **Opciones distractoras:** `b` *(D: distractor plausible por incompleta)*, `c` *(D: distractor plausible incompleta/laxa)*, `d` *(D: distractor plausible por incompleta)*
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`, clasificando `b.`, `c.`, `d.` dentro de **`D. Distractor plausible`** (opciones parciales insuficientes frente a `a.`, con matiz en `c.`).

### Enunciado y opciones literales

> ¿En qué idea básica se fundamenta el método de Ramificación y Acotación? Elige la opción más adecuada:
>
> a.Todas las otras respuestas son correctas.
> b.Dividir el problema original en subproblemas más pequeños.
> c.Resolver los subproblemas de forma independiente.
> d.Eliminar los subproblemas que no pueden contener la solución óptima.

### Interpretación literal del enunciado

Se pregunta cuál es la idea fundamental de Ramificación y Acotación, pidiendo elegir la opción más adecuada entre `a.` («Todas las otras...») y las tres afirmaciones `b.`, `c.`, `d.`.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 9, Sec. 9.3 (pp. 189–191 / PDF pp. 67–69): «El método de ramificación y acotación [...] utiliza una estrategia de *divide y vencerás*. Se basa en dos operaciones: **Ramificación**: [...] dividimos el problema en dos subproblemas [...] **Acotación**: [...] si esta cota no mejora la mejor solución entera encontrada hasta el momento (la solución incumbente), el subproblema se descarta sin explorarlo». Y en la p. 190 / Algoritmo 26 (p. 191): la relajación lineal de cada subproblema extraído se resuelve separadamente con `linprog(c, A2, b2)`, pero el descarte utiliza la cota compartida `y_best` (de hecho la p. 192 advierte que `y_best` puede haber cambiado mientras el nodo esperaba en la cola).
- **Interpretación matemática:** `b.` (dividir) y `d.` (podar por acotación) son estrictamente verdaderas e incompletas por separado. En `c.`, la relajación lineal de cada nodo sí se resuelve independientemente como un LP autónomo, pero el árbol global no es puramente independiente porque la poda de nodos está acoplada por la incumbente compartida `y_best`.
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **a) (`Todas las otras respuestas son correctas.`) — Correcta condicionada (lectura laxa de `c.` como resolución separada de cada relajación lineal):**
  - *Responde al enunciado:* Sí bajo la lectura natural de *divide y vencerás* (p. 189): dividir en subproblemas (`b.`), resolver la relajación lineal de cada uno por separado (`c.`) y podar los que no pueden mejorar el óptimo (`d.`). Si `c.` se exigiera en sentido estricto de total ausencia de comunicación entre ramas (sin `y_best`), `a.` se invalidaría y quedarían `b.` y `d.` como partes sin opción combinada.
- **b) (`Dividir el problema original en subproblemas más pequeños.`) — `D. Distractor plausible` (parcialmente cierta e incompleta):**
  - *Responde al enunciado:* No completamente; describe solo la *ramificación*, omitiendo la *acotación* (`d.`).
- **c) (`Resolver los subproblemas de forma independiente.`) — `D. Distractor plausible` (parcialmente cierta en sentido laxo e incompleta):**
  - *Responde al enunciado:* No completamente; tomada sola omite tanto dividir como acotar, y en sentido estricto olvida el acoplamiento por `y_best` (pp. 190–192).
- **d) (`Eliminar los subproblemas que no pueden contener la solución óptima.`) — `D. Distractor plausible` (parcialmente cierta e incompleta):**
  - *Responde al enunciado:* No completamente; describe solo la *acotación*, omitiendo la *ramificación* (`b.`).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Leer «de forma independiente» en `c.` en el sentido de resolver cada relajación lineal aparte con `linprog` (sin exigir ausencia de comunicación vía `y_best`). Al pedir «Elige la opción más adecuada», solo `a.` abarca el algoritmo completo.
- **Compatibilidad simultánea:** `b.`, `c.` y `d.` son componentes parciales subsumidos en `a.`. Resultado: **única condicionada (`C`)**, clave `a`.

---

## P43

- **Página en `Parcial_2oh.pdf`:** p. 8 · **Clave actual en app:** `c`
- **Clasificación definitiva:** `A. Respuesta única confirmada`
- **Opciones correctas:** `c` · **Opciones distractoras:** `a` *(D: distractor plausible trivial)*, `b`, `d`
- **Contraste con auditoría previa:** **Reclasificada a `A. Respuesta única confirmada`** (antes `UNICIDAD_CONDICIONADA`). La opción `a.` (*«Modifica la función objetivo»*) es un **`D. Distractor plausible`**: es una perogrullada vacía respecto a la expresión $\sum |ax_i+b-y_i|$ que no responde al impacto específico en regresión $L_1$ (y es incluso **falsa** respecto al vector $\mathbf{f}=(0,0,1,\dots,1)^\top$ del PL cuando se perturba el valor $y_k$ de un dato existente). Solo `c.` responde al enunciado exacto.

### Enunciado y opciones literales

> ¿Cómo afecta un valor atípico en los datos a la regresión basada en la norma L1?
>
> a.Modifica la función objetivo.
> b.Tiene más influencia que en L2.
> c.Tiene menos influencia que en L2.
> d.Los valores atípicos no se tienen en cuenta al optimizar con L1.

### Interpretación literal del enunciado

Se pregunta por el efecto específico («¿Cómo afecta...?») que produce un *outlier* (valor atípico) en los datos sobre la regresión basada en norma $L_1$.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 8, Sec. 8.6 (p. 175 / PDF p. 53): «El ajuste de un modelo por mínimos cuadrados [$L_2$] es muy sensible a los datos atípicos (*outliers*): un error grande pesa mucho al elevarse al cuadrado, y unos pocos puntos erróneos pueden desplazar mucho la solución. Una alternativa más robusta es minimizar la norma $L_1$, la suma de los valores absolutos de los residuos». Sec. 8.6.3 (pp. 176–177 / PDF pp. 54–55): en la formulación PL de regresión $L_1$, los datos $y_i$ van al vector lado derecho $\mathbf{b}$ mientras $\mathbf{f}=(0,0,1,\dots,1)^\top$ permanece fijo si no cambia $N$. Ejemplo 8.6 y Figura 8.3 (p. 178 / PDF p. 56): «la regresión $L_1$ **prácticamente ignora** los datos atípicos y recupera la recta original. Los mínimos cuadrados se desvían notablemente hacia los datos atípicos».
- **Interpretación matemática:** Un residuo atípico de magnitud $M$ aporta $M$ a la pérdida $L_1$ (derivada de signo constante $\pm 1$ independiente de la magnitud de la desviación) frente a $M^2$ en $L_2$ (gradiente lineal creciente con $M$). De ahí que los atípicos tengan mucha menor influencia en $L_1$ que en $L_2$.
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **c) (`Tiene menos influencia que en L2.`) — Correcta única:**
  - *Responde al enunciado:* Sí, completamente; expresa directamente el comportamiento central demostrado en las pp. 175 y 178.
- **a) (`Modifica la función objetivo.`) — `D. Distractor plausible` (trivialidad aritmética inespecífica que no responde al «cómo afecta» en $L_1$):**
  - *Responde al enunciado:* No. Decir que cambiar o añadir un dato cambia la suma evaluada $\sum |ax_i+b-y_i|$ es una trivialidad aplicable a *todo* ajuste estadístico ($L_1, L_2, L_\infty$, redes neuronales, etc.) y no responde a qué efecto tiene sobre la regresión $L_1$; más aún, en la formulación lineal del curso (pp. 176–177), perturbar un dato $(x_k,y_k)$ existente modifica la matriz $\mathbf{A}$ y $\mathbf{b}$ sin siquiera cambiar el vector objetivo $\mathbf{f}=(0,0,1,\dots,1)^\top$.
- **b) (`Tiene más influencia que en L2.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. En $L_2$ el cuadrado amplifica el error del atípico (pp. 175, 178).
- **d) (`Los valores atípicos no se tienen en cuenta al optimizar con L1.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Todos los $N$ puntos entran en la suma y restricciones (pp. 176–177); la p. 178 dice «prácticamente ignora» en cuanto al desplazamiento de la recta en el Ej. 8.6, no los excluye del optimizador (un punto atípico en $x$ o múltiples atípicos sí pueden influir en la mediana condicionada).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Ninguna hipótesis adicional necesaria; el enunciado («¿Cómo afecta un valor atípico...?») se contesta única y cabalmente con `c.`.
- **Compatibilidad simultánea:** `a.` es un distractor plausible trivial que no responde a la pregunta. Resultado: **única confirmada (`A`)**, clave `c`.

---

## P48

- **Página en `Parcial_2oh.pdf`:** p. 9 · **Clave actual en app:** `d`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a` *(D: parcial)*, `b` *(D: parcial)*, `c` *(D: parcial)*
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`.

### Enunciado y opciones literales

> ¿En qué tipo de aplicaciones se podría utilizar la programación entera? Elige la opción más adecuada:
>
> a.Gestión de inventario.
> b.Planificación de la producción.
> c.Logística y transporte.
> d.Todas las otras respuestas son correctas.

### Interpretación literal del enunciado

Se pregunta en qué ámbitos de aplicación se puede emplear la programación entera, solicitando elegir la opción más adecuada entre tres campos concretos y «Todas las otras respuestas son correctas».

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 9, Intro (p. 187 / PDF p. 65): «el número de mesas que fabrica una carpintería [...] o el número de camiones que se envían a un destino [...] aparecen en **logística**, planificación de horarios, diseño de redes, finanzas y en muchos problemas combinatorios». Ejercicios del Cap. 9: planificación de producción (Ejemplo/Ej. 9.2 p. 198, Ej. 9.13 p. 203, Ej. 9.14 pp. 203–204) y transporte (Notas p. 205 / PDF p. 83). Sin embargo, el término literal **«Gestión de inventario»** (`a.`) **no aparece en `Apuntes Tema 3.pdf`** (sí costes fijos y lotes mediante técnica de la $M$ grande en Sec. 9.5, p. 195).
- **Interpretación matemática:** Como `b.` y `c.` figuran ambas explícitamente en el Cap. 9, ninguna alternativa individual puede ser la respuesta única correcta. Por ello la validez de `d.` descansa en diferenciar expresamente las aplicaciones respaldadas por los apuntes (`b.`, `c.`) frente a `a.` (*Gestión de inventario*), cuya modelización mediante programación entera se explica por cantidades discretas de lote/stock, variables binarias de pedido y costes fijos (cf. big-$M$ en Sec. 9.5, p. 195), sin atribuir esa mención literal al texto docente.
- **Conocimiento externo:** En Investigación Operativa estándar (Wolsey, citado en p. 205), la gestión de inventario (tamaños de lote discretos, costes fijos de pedido, niveles enteros de stock) es una de las aplicaciones clásicas más representativas de PE/PLEM.

### Evaluación individual de las cuatro opciones

- **d) (`Todas las otras respuestas son correctas.`) — Correcta condicionada (apoyo externo estándar para `a.`):**
  - *Responde al enunciado:* Sí, apoyando `b.` y `c.` directamente en el Cap. 9 y `a.` en conocimiento estándar de modelado con variables enteras/binarias.
- **a) (`Gestión de inventario.`) — `D. Distractor plausible` (cierta pero incompleta):**
  - *Responde al enunciado:* No como única opción, pues `b.` y `c.` están explícitamente en el Cap. 9.
- **b) (`Planificación de la producción.`) — `D. Distractor plausible` (cierta pero incompleta):**
  - *Responde al enunciado:* No como única opción, pues `c.` también aparece explícitamente en el Cap. 9 (pp. 187, 205).
- **c) (`Logística y transporte.`) — `D. Distractor plausible` (cierta pero incompleta):**
  - *Responde al enunciado:* No como única opción, pues `b.` también aparece explícitamente en el Cap. 9 (pp. 187, 198, 203–204).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Aceptar por conocimiento estándar de dominio que *Gestión de inventario* (`a.`) es aplicación de programación entera (no verificable literalmente solo con `Apuntes Tema 3.pdf`). Aceptado ese hecho indiscutible del dominio y existiendo `b.` y `c.` literales, solo `d.` contesta «Elige la opción más adecuada».
- **Compatibilidad simultánea:** `a.`, `b.` y `c.` quedan englobadas en `d.`. Resultado: **única condicionada (`C`)**, clave `d`.

---

## P49

- **Página en `Parcial_2oh.pdf`:** p. 10 · **Clave actual en app:** `c`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `c` · **Opciones distractoras:** `a`, `b` *(D: distractor plausible)*, `d`
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`, clasificando formalmente `b.` como `D. Distractor plausible`.

### Enunciado y opciones literales

> ¿Cuál es el propósito de derivar el Lagrangiano respecto a las variables del problema y a los multiplicadores de Lagrange?
>
> a.Maximizar la función objetivo sin restricciones.
> b.Simplificar el problema eliminando las restricciones.
> c.Encontrar los puntos donde los gradientes de la función objetivo y las restricciones son paralelos.
> d.Asegurar que se satisfagan las condiciones de continuidad y derivabilidad.

### Interpretación literal del enunciado

Se pregunta qué finalidad persigue igualar a cero (derivar) las derivadas parciales del Lagrangiano tanto respecto a las variables $\mathbf{x}$ como respecto a los multiplicadores $\boldsymbol{\lambda}$.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 7, Sec. 7.1.2 (p. 143 / PDF p. 21): $\nabla_{\mathbf{x}}\mathcal{L} = \nabla f(\mathbf{x})-\lambda\nabla h(\mathbf{x}) = \mathbf{0} \implies \nabla f(\mathbf{x})=\lambda\nabla h(\mathbf{x})$ y $\frac{\partial\mathcal{L}}{\partial\lambda}=-h(\mathbf{x})=0 \implies h(\mathbf{x})=0$; «La primera ecuación es la condición de gradientes paralelos y la segunda, la restricción [...] en general, son puntos de silla de $\mathcal{L}$». Sec. 7.1.3 (p. 145 / PDF p. 23): con $\ell$ igualdades, $\nabla f(\mathbf{x}^*)=\sum_{i=1}^\ell \lambda_i\nabla h_i(\mathbf{x}^*)$ («combinación lineal de los gradientes de las restricciones», sistema de $n+\ell$ ecuaciones e incógnitas). Teo. 7.1 (p. 144): continuidad de derivadas es hipótesis previa.
- **Interpretación matemática:** La opción `c.` comete dos imprecisiones de redacción respecto a las pp. 143–145: (1) solo en el caso de *una* igualdad ($\ell=1$) los gradientes de $f$ y $h$ son estrictamente *paralelos* (con varias igualdades $\nabla f$ pertenece al subespacio generado por los gradientes de las restricciones, no son paralelos); (2) derivar respecto a $\boldsymbol{\lambda}$ no impone paralelismo de gradientes sino las propias ecuaciones de restricción $h_i(\mathbf{x})=0$ (es $\nabla_{\mathbf{x}}\mathcal{L}=\mathbf{0}$ la que impone la relación entre gradientes).
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **c) (`Encontrar los puntos donde los gradientes de la función objetivo y las restricciones son paralelos.`) — Correcta condicionada (síntesis del caso $\ell=1$ e incluyendo tácitamente $h_i=0$ al derivar respecto a $\boldsymbol{\lambda}$):**
  - *Responde al enunciado:* Sí bajo la lectura resumida del caso básico de 1 restricción de la p. 143, teniendo presente que $\partial\mathcal{L}/\partial\boldsymbol{\lambda}=\mathbf{0}$ aporta las igualdades $h_i=0$ y en $\ell>1$ es combinación lineal (p. 145).
- **a) (`Maximizar la función objetivo sin restricciones.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Se buscan puntos estacionarios (candidatos a mínimos o máximos) cumpliendo las restricciones (p. 143).
- **b) (`Simplificar el problema eliminando las restricciones.`) — `D. Distractor plausible` (confunde transformar en sistema $\nabla\mathcal{L}=\mathbf{0}$ con «eliminar las restricciones» y simplificar):**
  - *Responde al enunciado:* No. Lejos de «eliminar» las restricciones (como hace la sustitución directa reduciendo a $n-1$ variables en p. 132), derivar $\mathcal{L}$ respecto a $\boldsymbol{\lambda}$ recupera explícitamente las ecuaciones $h_i(\mathbf{x})=0$ dentro de un sistema ampliado de $n+\ell$ ecuaciones e incógnitas (p. 145) que a menudo ni siquiera puede resolverse analíticamente (Ej. 7.2, p. 144).
- **d) (`Asegurar que se satisfagan las condiciones de continuidad y derivabilidad.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Que $f$ y $h$ tengan derivadas continuas es requisito previo del Teorema 7.1 (p. 144), no consecuencia de derivar $\mathcal{L}$.

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Entender `c.` como síntesis aproximada del caso de una restricción de igualdad (p. 143), recordando que la derivación respecto a $\boldsymbol{\lambda}$ garantiza $h_i(\mathbf{x})=0$. Por descarte riguroso de `a.`, `b.` y `d.`, es resoluble hacia `c.`.
- **Compatibilidad simultánea:** `b.` es falsa respecto al sistema ampliado de Lagrange (p. 145). Resultado: **única condicionada (`C`)**, clave `c`.

---

## P50

- **Página en `Parcial_2oh.pdf`:** p. 10 · **Clave actual en app:** `d`
- **Clasificación definitiva:** `C. Respuesta única condicionada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a`, `b`, `c` *(D: distractor plausible)*
- **Contraste con auditoría previa:** Se **mantiene** `C. Respuesta única condicionada`, formalizando `c.` como `D. Distractor plausible` (solo en ruido específico de Laplace no gaussiano).

### Enunciado y opciones literales

> En la regresión robusta L1, ¿qué ocurre si los datos no tienen valores atípicos?
>
> a.La solución no converge.
> b.El método no es aplicable.
> c.Se obtienen soluciones más exactas que con L2.
> d.Los resultados son similares a la regresión L2.

### Interpretación literal del enunciado

Se pregunta qué ocurre al aplicar regresión lineal robusta $L_1$ cuando los datos observados carecen de valores atípicos (*outliers*).

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 8, Sec. 8.6 (p. 175 / PDF p. 53) y Ejemplo 8.6 (pp. 177–178 / PDF pp. 55–56): muestra el comportamiento con un 20 % de datos atípicos sobre ruido gaussiano, donde $L_1$ recupera la recta real y $L_2$ se desvía. Notas y referencias (p. 186 / PDF p. 64): «En estadística, la regresión $L_1$ es un caso particular de la regresión cuantil (estima la mediana condicionada en lugar de la media)». **`Apuntes Tema 3.pdf` no trata explícitamente el caso sin atípicos.**
- **Interpretación matemática (no es un teorema):** Que $L_1$ y $L_2$ den resultados similares sin atípicos **no constituye un teorema matemático universal**: depende de las características de los datos y del modelo de ruido. Cuando el ruido es simétrico (p. ej. aproximadamente gaussiano, como el caso sin atípicos del Ejemplo 8.6), la mediana condicionada ($L_1$) y la media condicionada ($L_2$) coinciden poblacionalmente (`d.`). Si el ruido es asimétrico o de colas pesadas, los resultados o eficiencia pueden variar.
- **Conocimiento externo:** En inferencia estadística estándar: (1) bajo errores gaussianos sin *outliers*, $L_2$ es de mínima varianza, lo cual refuta `c.` en ese contexto; (2) bajo distribuciones de colas pesadas como Laplace, $L_1$ es más eficiente, y bajo asimetría media y mediana divergen. Por ello `d.` se mantiene como respuesta esperada del examen condicionada al contexto de ruido simétrico y acompañada de advertencia visible para no presentarla como garantía matemática universal.

### Evaluación individual de las cuatro opciones

- **d) (`Los resultados son similares a la regresión L2.`) — Correcta condicionada (ruido simétrico estándar / gaussiano sin atípicos):**
  - *Responde al enunciado:* Sí bajo el supuesto estadístico estándar implícito en la p. 186 y Ejemplo 8.6 (ruido simétrico normal sin datos atípicos).
- **a) (`La solución no converge.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. La formulación lineal (8.7) (pp. 175–177) es un PL convexo siempre factible y acotado ($s_i\ge 0$) haya o no atípicos.
- **b) (`El método no es aplicable.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. El modelo (8.7) aplica a cualquier muestra $\{(x_i,y_i)\}_{i=1}^N$.
- **c) (`Se obtienen soluciones más exactas que con L2.`) — `D. Distractor plausible` (falsa bajo ruido gaussiano estándar; solo sería cierta bajo distribuciones de colas pesadas tipo Laplace fuera del temario):**
  - *Responde al enunciado:* No bajo los supuestos del curso (donde el ruido del Ej. 8.6 p. 177 es gaussiano y p. 175 presenta $L_2$ como «la opción más habitual» salvo ante *outliers*).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Inferencia desde la p. 186 (mediana vs media condicionada) bajo ruido simétrico gaussiano estándar sin atípicos. No resoluble literalmente solo desde las pp. 175–178 sin esa deducción estadística estándar.
- **Compatibilidad simultánea:** `c.` y `d.` reflejan escenarios distributivos distintos; bajo el ruido gaussiano del Ejemplo 8.6 solo `d.` es correcta. Resultado: **única condicionada (`C`)**, clave `d`.

---

## P53

- **Página en `Parcial_2oh.pdf`:** p. 10 · **Clave actual en app:** `d`
- **Clasificación definitiva:** `A. Respuesta única confirmada`
- **Opciones correctas:** `d` · **Opciones distractoras:** `a`, `b` *(D: distractor plausible por incompleta)*, `c`
- **Contraste con auditoría previa:** **Reclasificada a `A. Respuesta única confirmada`** (antes `UNICIDAD_CONDICIONADA`). Al preguntar *«¿En qué tipo de problemas se suelen aplicar los métodos de Penalización?»*, el método se define y formula explícitamente en el temario para **problemas no lineales con restricciones de desigualdad e igualdad** (`d.`, Cuadro 6.1 p. 129, ec. 10.2 p. 208 y Sec. 10.4 p. 218); la opción `b.` restringe artificialmente su aplicación habitual solo a igualdades, constituyendo un **`D. Distractor plausible`** incompleto y falso como caracterización general.

### Enunciado y opciones literales

> ¿En qué tipo de problemas se suelen aplicar los métodos de Penalización?
>
> a.En problemas lineales con restricciones de desigualdad e igualdad.
> b.En problemas no lineales con restricciones de igualdad.
> c.En problemas lineales con restricciones de igualdad.
> d.En problemas no lineales con restricciones de desigualdad e igualdad.

### Interpretación literal del enunciado

Se pregunta cuál es la clase característica de problemas de optimización a los que se suelen aplicar los métodos de penalización.

### Planos de justificación

- **Evidencia textual del profesor (`Apuntes Tema 3.pdf`):** Cap. 6, Cuadro 6.1 (p. 129 / PDF p. 7): *Penalización y Lagrangiano aumentado* — Problemas: **No lineales**, Variables: Reales. Cap. 10, Intro (p. 207 / PDF p. 85): «métodos numéricos generales para problemas no lineales con restricciones». Sec. 10.1, ec. (10.2) (p. 208 / PDF p. 86): $p_{\text{quadratic}}(\mathbf{x})=\sum_{j=1}^m \max(g_j(\mathbf{x}),0)^2 + \sum_{i=1}^\ell h_i(\mathbf{x})^2$, tratando conjuntamente desigualdades e igualdades (al igual que $p_{\text{count}}$ y $p_{L_1}$ en pp. 208, 210–211). Sec. 10.4 (p. 218 / PDF p. 96): «Penalización y Lagrangiano aumentado: problemas no lineales con variables reales».
- **Interpretación matemática:** Los métodos de penalización exterior no discriminan entre desigualdades e igualdades (ec. 10.2); por tanto su ámbito natural y característico en el curso es `d.`, mientras `b.` recorta artificialmente las desigualdades.
- **Conocimiento externo:** Ninguno requerido.

### Evaluación individual de las cuatro opciones

- **d) (`En problemas no lineales con restricciones de desigualdad e igualdad.`) — Correcta única:**
  - *Responde al enunciado:* Sí, completamente; coincide con la formulación general de la ec. (10.2), Cuadro 6.1 y Sec. 10.4.
- **a) (`En problemas lineales con restricciones de desigualdad e igualdad.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No. Los problemas lineales se resuelven con Simplex o punto interior (Cuadro 6.1 p. 129, Sec. 10.4 p. 218).
- **b) (`En problemas no lineales con restricciones de igualdad.`) — `D. Distractor plausible` (subcaso verdadero pero incompleto y falso como descripción general):**
  - *Responde al enunciado:* No completamente. Aunque los métodos de penalización también resuelven problemas que solo tienen igualdades (Ej. 10.2 p. 210), *no* se aplican exclusivamente ni preferentemente solo a igualdades: toda su definición básica en Sec. 10.1 (ec. 10.1–10.2, Ej. 10.1 p. 209, Fig. 10.1 p. 211) cubre de forma nativa desigualdades e igualdades conjuntamente (`d.`). No debe aceptarse una descripción truncada habiendo una respuesta completa exacta.
- **c) (`En problemas lineales con restricciones de igualdad.`) — Incorrecta (falsa):**
  - *Responde al enunciado:* No; falla doblemente (ni lineales ni solo igualdades).

### Condición necesaria, compatibilidad simultánea y conclusión

- **Condición necesaria y suficiencia del enunciado:** Ninguna hipótesis omitida: el enunciado se resuelve inequívocamente con `d.` desde el Cuadro 6.1, la ec. (10.2) y la Sec. 10.4.
- **Compatibilidad simultánea:** `b.` es un subconjunto incompleto frente a la caracterización general correcta `d.`. Resultado: **única confirmada (`A`)**, clave `d`.
