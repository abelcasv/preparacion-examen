# Transcripción literal del examen oficial — Segundo parcial (`Parcial_2oh.pdf`)

> **Fuente transcrita:** `Parcial_2oh.pdf` (10 páginas, 53 preguntas en total: 52 únicas y 1 duplicado literal).  
> **Referencia académica asociada:** `Apuntes Tema 3.pdf` (Parte II: Capítulos 6 a 10, pp. 123–223).  
> **Criterio de transcripción:** Este documento reproduce literalmente los enunciados y las alternativas tal como aparecen impresos en `Parcial_2oh.pdf`, conservando el orden original (`a.`–`d.`), las erratas tipográficas (`z2`, `ez`, `x2 + y2`, `sin2(z)`, `e(-z)` sin superíndice), las opciones truncadas o corruptas (`P21` opción `c.`, `P41` opción `a.`) y la pregunta duplicada (`P06` y `P07`). Las anomalías detectadas al inspeccionar visualmente las páginas se documentan aparte en el campo **Observaciones de transcripción**, sin alterar el texto fuente.  
> **Aviso:** Este análisis se ubica en una carpeta separada y no sustituye ni modifica el banco anterior de 74 preguntas ni los 8 apuntes previos.

---

## P01
**Página:** p. 1

En los métodos de Punto Interior, ¿qué papel juega la función de barrera?

a.Garantizar que las soluciones no salgan del espacio factible.
b.Penalizar las restricciones lineales del problema.
c.Simplificar la función objetivo para problemas no lineales.
d.Forzar las soluciones a moverse hacia los bordes del espacio factible.

**Observaciones de transcripción:** Ninguna; texto y formato íntegros en la p. 1.

---

## P02
**Página:** p. 1

Si en un problema de optimización hay una restricción de intervalo de la forma -8 ≤ x ≤ 4, ¿cuál de las siguientes transformaciones se podría utilizar para eliminarla?

a.x = -8 + 12 z.
b.x = -8 + 12 cos(θ).
c.x = -2 + 12 z/(1 + z2).
d.x = 12/(1 + ez).

**Observaciones de transcripción:** Defectos tipográficos comprobados visualmente en el PDF: en `c.`, `z2` aparece impreso sin superíndice (representando $z^2$); en `d.`, `ez` aparece impreso sin superíndice (representando $e^z$). El intervalo `-8 ≤ x ≤ 4` presenta un salto de línea tras `x` en el original.

---

## P03
**Página:** p. 1

Si deseamos encontrar el mínimo de la función f(x, y) = x2 + y2, sujeta a la restricción x + y = 10, ¿cuál de los siguientes métodos es el más sencillo de aplicar?

a. Despejamos y = 10 - x, sustituimos en f(x, y) y resolvemos como si fuera un problema univariable.
b.El método Simplex, ya que al tratarse de una restricción lineal encontraría una solución en muy pocas iteraciones.
c.El método de los multiplicadores de Lagrange, ya que es un problema no lineal con restricciones de igualdad.
d.El método de punto interior, ya que solo necesita una barrera para eliminar la restricción.

**Observaciones de transcripción:** Defecto tipográfico comprobado visualmente: `f(x, y) = x2 + y2` aparece sin superíndices en el PDF (representando $x^2 + y^2$). La opción `a.` incluye un espacio tras el punto a diferencia de `b.`–`d.`.

---

## P04
**Página:** p. 1

En un problema de programación entera resuelto mediante Ramificación y Acotación, ¿por qué la solución óptima de la relajación lineal proporciona una cota del valor óptimo del problema entero?

a.Porque la relajación lineal elimina soluciones factibles del problema entero y reduce el espacio de búsqueda.
b.Porque la relajación lineal amplía la región factible al permitir valores continuos en variables enteras, por lo que su óptimo no puede ser peor que el óptimo entero en un problema de maximización.
c.Porque ambas formulaciones tienen necesariamente la misma solución óptima.
d.Porque la relajación lineal garantiza que todas las variables enteras adopten valores enteros en alguna iteración del Simplex.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 1.

---

## P05
**Página:** p. 1

¿Cómo se mueve el método Simplex de una solución básica factible a otra?

a.Siguiendo la dirección de máximo descenso de la función objetivo.
b.Resolviendo un sistema de ecuaciones lineales.
c.Utilizando un método de gradiente conjugado.
d.Realizando una búsqueda a lo largo de una arista del poliedro formado por las restricciones.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 1.

---

## P06
**Página:** p. 2

¿Cómo se determina si una solución es factible en programación entera? Selecciona la respuesta más adecuada:

a.Todas las otras respuestas son correctas.
b.Si minimiza el valor de la función objetivo y ésta posee coeficientes enteros.
c.Si cumple con las restricciones lineales y no lineales aunque algunas variables sean continuas y otras enteras.
d.Si satisface todas las restricciones y las variables son enteras.

**Observaciones de transcripción:** Pregunta original (primera aparición). Aparece duplicada literalmente en la misma página 2 como `P07`. Debe distinguirse cuidadosamente «programación entera» (todas las variables enteras) frente a «programación entera mixta» (algunas continuas y otras enteras, descrita en `c.`).

---

## P07
**Página:** p. 2

¿Cómo se determina si una solución es factible en programación entera? Selecciona la respuesta más adecuada:

a.Todas las otras respuestas son correctas.
b.Si minimiza el valor de la función objetivo y ésta posee coeficientes enteros.
c.Si cumple con las restricciones lineales y no lineales aunque algunas variables sean continuas y otras enteras.
d.Si satisface todas las restricciones y las variables son enteras.

**Observaciones de transcripción:** **DUPLICADO LITERAL EXACTO DE P06** en la misma página 2 del PDF. Se conserva en la transcripción con identificador propio para mantener fidelidad al documento original.

---

## P08
**Página:** p. 2

¿Cómo se incorpora una restricción a la función objetivo en un método de Penalización?

a.Restando un término de penalización que es negativo cuando la restricción se viola.
b.Multiplicando la función objetivo por un factor de penalización.
c.Añadiendo un término de penalización que es positivo cuando la restricción se viola.
d.Añadiendo una restricción adicional al problema.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 2.

---

## P09
**Página:** p. 2

¿Por qué se utilizan funciones logarítmicas como barreras en los métodos de Punto Interior?

a.Porque no penalizan soluciones fuera del espacio factible.
b.Porque simplifican la implementación numérica del método.
c.Porque tienen una derivada sencilla de calcular.
d.Porque crecen rápidamente cerca de los bordes de la región factible, evitando violaciones de restricciones.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 2.

---

## P10
**Página:** p. 2

¿Cuál es la interpretación geométrica de la condición ∇f = λ∇g en un problema de optimización con una restricción?

a.Las funciones f y g tienen derivadas parciales iguales.
b.La función f tiene un punto de inflexión.
c.Las curvas de nivel de f y g son tangentes en el punto óptimo.
d.La restricción no afecta el valor de f.

**Observaciones de transcripción:** Expresión matemática verificada visualmente: `∇f = λ∇g`. Nótese que en `Apuntes Tema 3.pdf` (Cap. 7) la restricción de igualdad se denota $h(\mathbf{x})=0$ y $g(\mathbf{x})\le 0$ se reserva para desigualdades.

---

## P11
**Página:** pp. 2–3

¿Qué sucede si el parámetro de barrera (ρ) en un método de Punto Interior se hace extremadamente pequeño?

a.El algoritmo converge más rápido a la solución óptima.
b.La solución se aleja de la región factible.
c.La función objetivo deja de ser relevante.
d.El algoritmo puede generar errores numéricos y volverse inestable.

**Observaciones de transcripción:** La pregunta queda dividida por salto de página: enunciado y opciones `a.`–`b.` en p. 2; opciones `c.`–`d.` en p. 3. Símbolo verificado visualmente: `(ρ)`.

---

## P12
**Página:** p. 3

¿Qué representa el criterio de optimalidad en el método Simplex para problemas de minimización?

a.Todos los coeficientes en la fila de la función objetivo son menores o iguales a cero.
b.Las variables de holgura se han eliminado del modelo.
c.Todos los coeficientes en la tabla Simplex son positivos.
d.Todos los coeficientes en la fila de la función objetivo son mayores o iguales a cero.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 3.

---

## P13
**Página:** p. 3

Si utilizamos programación lineal para resolver un problema de regresión L1, ¿qué variables se optimizan?

a.Las pendientes de las rectas de regresión.
b.La correlación entre las variables.
c.Los residuos al cuadrado.
d.Variables auxiliares que minimizan los errores absolutos.

**Observaciones de transcripción:** Notación literal `L1` (por $L_1$, sin subíndice tipográfico).

---

## P14
**Página:** p. 3

En un método de Punto Interior, ¿por qué puede resultar problemático reducir excesivamente el parámetro de barrera (ρ) en las últimas iteraciones?

a.Porque la función de barrera pasa a dominar completamente la función objetivo.
b.Porque las derivadas de la función de barrera desaparecen y el algoritmo pierde toda capacidad de optimización.
c.Porque pueden aparecer problemas de condicionamiento numérico al aproximarse a la frontera de la región factible.
d.Porque la región factible se transforma automáticamente en una región no convexa.

**Observaciones de transcripción:** Símbolo verificado visualmente: `(ρ)`. La redacción («reducir excesivamente el parámetro de barrera (ρ) en las últimas iteraciones») presenta una tensión de notación frente a la ec. (10.5) de `Apuntes Tema 3.pdf` (donde el término de barrera es $\frac{1}{\rho}\,p_{\text{barrier}}(\mathbf{x})$); en la consolidación definitiva se adopta la convención $1/\rho$ de los apuntes del profesor (clave `a`).

---

## P15
**Página:** p. 3

¿Cuál es una ventaja de los métodos de Punto Interior sobre otros métodos de optimización con restricciones? Elige la opción más adecuada:

a.Todas las otras opciones son correctas.
b.Son menos sensibles a la elección del punto de partida.
c.Pueden manejar problemas con un gran número de variables y restricciones.
d.Suelen converger más rápidamente.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 3.

---

## P16
**Página:** pp. 3–4

¿Qué es la programación entera mixta?

a.Un tipo de problema de optimización que no se puede resolver a través de métodos basados en descenso por gradiente.
b.Se refiere a un conjunto de métodos de optimización no lineal para encontrar valores discretos.
c.Un problema donde se mezclan distintos tipos de métodos de optimización para encontrar soluciones enteras.
d.Un tipo de programación lineal donde algunas variables son enteras y otras son continuas.

**Observaciones de transcripción:** Dividida por salto de página: enunciado y opciones `a.`–`b.` en p. 3; opciones `c.`–`d.` en p. 4.

---

## P17
**Página:** p. 4

¿Cómo se verifica si una solución cumple con las restricciones en un Método de Penalización?

a.Evaluando que el valor de la función de penalización en la solución esté cerca de cero.
b.Aplicando un método de gradiente para evaluar las restricciones.
c.Comprobando si el parámetro de penalización converge a cero.
d.Resolviendo el problema original después de obtener una solución aproximada.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 4.

---

## P18
**Página:** p. 4

En el método Simplex, ¿qué se interpreta si el valor óptimo de la función objetivo es cero?

a.La solución óptima no genera beneficios ni costos.
b.El problema tiene múltiples soluciones óptimas.
c.No existe solución factible.
d.Todas las variables básicas son cero.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 4.

---

## P19
**Página:** p. 4

¿Qué método se utiliza comúnmente para resolver problemas de regresión L1 formulados como programación lineal?

a.Método de Ramificación y Acotación.
b.Método Simplex.
c.Método de los Multiplicadores de Lagrange.
d.Método de Punto Interior.

**Observaciones de transcripción:** Notación literal `L1` sin subíndice.

---

## P20
**Página:** p. 4

¿Cuál de las siguientes es una limitación del método de Sustitución Directa?

a.No es efectivo si las restricciones involucran a las variables en formas complejas.
b.Solo se aplica a funciones lineales.
c.Elimina automáticamente todas las restricciones del problema.
d.Aumenta la dimensión del problema haciendo que sea más complejo de resolver.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 4.

---

## P21
**Página:** p. 4

En la formulación de un problema de regresión L1 como programación lineal, ¿por qué se introducen dos variables auxiliares no negativas para representar cada residuo?

a.Para transformar el valor absoluto del residuo en una expresión lineal equivalente mediante la diferencia entre ambas variables.
b.Para garantizar que los residuos sean siempre positivos y evitar valores atípicos.
c.Para sustituir los coeficientes de regresión por variables en
d.Para minimizar simultáneamente los errores absolutos y los errores cuadráticos.

**Observaciones de transcripción:** **Defecto grave de edición comprobado visualmente:** la opción `c.` está [truncada en el original] a mitad de frase en el PDF (`c.Para sustituir los coeficientes de regresión por variables en`). No se reconstruye la opción y la pregunta queda excluida del banco corregible. Adicionalmente, `L1` aparece sin subíndice.

---

## P22
**Página:** p. 5

Si se desea minimizar una función objetivo con restricciones de igualdad, ¿cómo se adapta para resolverlo con el método Simplex?

a.Se convierte en un problema de maximización multiplicando la función objetivo por -1.
b.Se resuelve directamente sin modificaciones.
c.Se utiliza un conjunto de variables de holgura para convertir las restricciones en relaciones de desigualdad.
d.Se agrega una nueva restricción que garantiza una cota inferior.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 5.

---

## P23
**Página:** p. 5

¿Cuál es una de las principales características de un problema de programación lineal?

a.Su conjunto factible puede ser tanto convexo como cóncavo.
b.Su solución óptima siempre se encuentra en un punto extremo del conjunto factible.
c.No se puede resolver utilizando métodos de punto interior.
d.Su función objetivo es no lineal.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 5.

---

## P24
**Página:** p. 5

¿Cómo se interpreta una variable artificial en la primera fase del método Simplex?

a.Como un elemento auxiliar para construir una solución inicial factible.
b.Como una variable que mide la distancia entre la solución inicial y el óptimo.
c.Como una penalización para las restricciones de igualdad.
d.Como una variable de decisión adicional que puede tomar valores negativos.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 5.

---

## P25
**Página:** p. 5

En el método de Ramificación y Acotación, ¿qué sucede si el límite inferior de un nodo es igual al límite superior conocido?

a.El nodo se divide en subproblemas más pequeños.
b.Se modifica la función objetivo para ajustar los límites.
c.El nodo puede ser descartado porque no mejora la solución.
d.El nodo se explora para confirmar la solución.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 5.

---

## P26
**Página:** p. 5

¿Cuál es el objetivo de la fase de inicio en el método Simplex?

a.Transformar el problema en un problema de optimización sin restricciones.
b.Encontrar una solución factible inicial.
c.Encontrar una solución óptima al problema.
d.Simplificar el problema antes de aplicar el método Simplex.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 5.

---

## P27
**Página:** p. 5

En un problema de optimización con una restricción acotada entre dos valores constantes, ¿cómo podemos asegurar que la variable x esté dentro del intervalo [a, b] usando una transformación trigonométrica?

a.Definiendo x = a + b sin(z).
b.Definiendo x = (a + b)/(1 + e(-z)).
c.Definiendo x = a + (b - a) sin(z).
d.Definiendo x = a + (b - a) sin2(z).

**Observaciones de transcripción:** Defectos tipográficos comprobados visualmente: en `b.`, `e(-z)` aparece sin superíndice (representando $e^{-z}$); en `d.`, `sin2(z)` aparece sin superíndice (representando $\sin^2(z)$).

---

## P28
**Página:** p. 6

¿Por qué una penalización cuadrática aplicada a una restricción de igualdad puede no garantizar que la solución obtenida satisfaga exactamente dicha restricción para un valor finito del parámetro de penalización?

a.Porque las funciones cuadráticas no pueden representar restricciones de igualdad.
b.Porque el término de penalización puede admitir una violación residual distinta de cero cuando existe un equilibrio con la función objetivo.
c.Porque el parámetro de penalización debe disminuir hasta hacerse negativo.
d.Porque las restricciones de igualdad únicamente pueden resolverse mediante multiplicadores de Lagrange.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 6.

---

## P29
**Página:** p. 6

¿Qué sucede si en el método de Ramificación y Acotación no se encuentra una solución entera en ninguna rama?

a.Se vuelve a un nodo anterior que se haya descartado y se exploran los subproblemas de éste.
b.Se ajustan las restricciones para relajar el problema.
c.Se reinicia el método utilizando unas condiciones iniciales diferentes.
d.El problema no tiene solución.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 6.

---

## P30
**Página:** p. 6

¿Cuál es una limitación clave de los métodos de Penalización?

a.Requieren que todas las restricciones sean lineales.
b.La solución final depende críticamente del ajuste del parámetro de penalización.
c.No pueden manejar restricciones de igualdad.
d.Aumentan exponencialmente el tiempo de cómputo en problemas grandes.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 6.

---

## P31
**Página:** p. 6

¿Qué es un método de Penalización en optimización?

a.Un enfoque que elimina restricciones al agregar variables auxiliares.
b.Un método exclusivo para resolver problemas no convexos.
c.Una técnica para transformar un problema con restricciones en uno sin restricciones.
d.Una técnica para reducir el número de variables en un problema de optimización.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 6.

---

## P32
**Página:** p. 6

¿Cuál es el objetivo principal del método de los multiplicadores de Lagrange en problemas de optimización?

a.Minimizar una función no lineal con múltiples variables.
b.Resolver sistemas lineales de ecuaciones.
c.Reducir la complejidad de un problema de optimización.
d.Encontrar máximos y mínimos de una función sujeta a restricciones de igualdad.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 6.

---

## P33
**Página:** pp. 6–7

En los métodos de Penalización, ¿qué efecto tiene aumentar el parámetro de penalización (ρ)?

a.No tiene impacto en la solución.
b.Mejora la precisión de la solución encontrada.
c.Hace que la solución se aleje de las restricciones.
d.Hace que la función objetivo se adapte más al límite de las restricciones.

**Observaciones de transcripción:** Dividida por salto de página: enunciado y opción `a.` en p. 6; opciones `b.`–`d.` en p. 7. Símbolo verificado visualmente: `(ρ)`.

---

## P34
**Página:** p. 7

¿Qué significa que un problema de programación entera sea "no acotado"? Elige la opción más adecuada:

a.Ninguna de las otras respuestas es correcta.
b.Que tiene infinitas soluciones óptimas.
c.Que no tiene solución factible.
d.Que el valor de la función objetivo puede crecer o decrecer infinitamente.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 7.

---

## P35
**Página:** p. 7

¿Qué ocurre con la función de barrera cuando x se aproxima a uno de los límites del intervalo?

a.Se mantiene constante.
b.Disminuye el valor de la función objetivo.
c.Si el punto x sale del intervalo hace que vuelva a entrar en la región factible.
d.Aumenta abruptamente el valor de la función objetivo.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 7.

---

## P36
**Página:** p. 7

¿Qué tipos de problemas se pueden resolver con los métodos de Punto Interior? Elige la opción más adecuada:

a.Todas las otras opciones son correctas.
b.Problemas donde la función objetivo y las restricciones son lineales.
c.Problemas donde la función objetivo y las restricciones son no lineales.
d.Problemas donde la función objetivo es no lineal y las restricciones son lineales.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 7.

---

## P37
**Página:** p. 7

¿En qué idea básica se fundamenta el método de Ramificación y Acotación? Elige la opción más adecuada:

a.Todas las otras respuestas son correctas.
b.Dividir el problema original en subproblemas más pequeños.
c.Resolver los subproblemas de forma independiente.
d.Eliminar los subproblemas que no pueden contener la solución óptima.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 7.

---

## P38
**Página:** p. 7

¿Cómo se puede utilizar la programación lineal para resolver problemas de optimización con variables enteras?

a.Relajando el problema a un problema de programación lineal estándar y luego utilizando técnicas de ramificación y acotación.
b.Utilizando el método Simplex.
c.Utilizando un método de gradiente conjugado.
d.La programación lineal no se puede utilizar para resolver problemas con variables enteras.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 7.

---

## P39
**Página:** p. 8

En el método Simplex, ¿qué representa la fila de la función objetivo (Z) en cada iteración?

a.El número de iteraciones realizadas hasta el momento.
b.El valor de las variables básicas actuales.
c.Las tasas de cambio del valor de Z con respecto a las variables no básicas.
d.Los coeficientes originales de las restricciones.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 8.

---

## P40
**Página:** p. 8

¿Qué garantiza la existencia de una solución óptima en programación lineal?

a.Que las variables sean todas mayores o iguales a cero.
b.Que las restricciones sean relaciones de igualdad.
c.Que la función objetivo sea continua.
d.Que la región factible sea acotada y no vacía.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 8.

---

## P41
**Página:** p. 8

En los métodos de Punto Interior basados en barreras logarítmicas, ¿qué ocurre con la trayectoria de soluciones cuando el parámetro de barrera (ρ) disminuye progresivamente hacia cero?

a.En los métodos de Punto Interior basados en barreras logarítmicas, ¿qué ocurre con la trayectoria de soluciones cuando el parámetro de barrera (ρ) disminuye progresivamente hacia cero?
b.La trayectoria puede aproximarse a una solución óptima situada en la frontera de la región factible, aunque las iteraciones permanezcan en su interior.
c.La trayectoria abandona progresivamente la región factible para reducir el valor de la función objetivo.
d.La trayectoria converge siempre al vértice más cercano al punto inicial, independientemente de la función objetivo.

**Observaciones de transcripción:** **Defecto grave de edición comprobado visualmente:** la opción `a.` repite literalmente el enunciado íntegro de la pregunta en lugar de proporcionar una alternativa de respuesta. Símbolo verificado visualmente: `(ρ)`.

---

## P42
**Página:** p. 8

¿Qué representa el límite superior en el método de Ramificación y Acotación?

a.La mejor solución entera conocida hasta el momento.
b.La peor solución posible dentro de un subproblema.
c.La solución fraccional más alta encontrada en un subproblema.
d.La solución óptima global para el problema relajado.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 8.

---

## P43
**Página:** p. 8

¿Cómo afecta un valor atípico en los datos a la regresión basada en la norma L1?

a.Modifica la función objetivo.
b.Tiene más influencia que en L2.
c.Tiene menos influencia que en L2.
d.Los valores atípicos no se tienen en cuenta al optimizar con L1.

**Observaciones de transcripción:** Notación literal `L1` y `L2` sin subíndice.

---

## P44
**Página:** pp. 8–9

¿Qué sucede en el método Simplex cuando una variable no básica presenta un coste reducido igual a cero en una solución básica óptima?

a.El problema necesariamente presenta una solución no acotada.
b.Puede existir una solución óptima alternativa, aunque no necesariamente distinta en el espacio de soluciones.
c.La solución básica actual deja de ser factible.
d.El algoritmo debe finalizar porque se ha producido una degeneración.

**Observaciones de transcripción:** Dividida por salto de página: enunciado y opción `a.` en p. 8; opciones `b.`–`d.` en p. 9.

---

## P45
**Página:** p. 9

¿Qué condiciones se deben cumplir para que un punto sea un punto crítico de la función Lagrangiana?

a.Las restricciones deben ser no lineales.
b.Las derivadas parciales del Lagrangiano con respecto a todas las variables y los multiplicadores de Lagrange deben ser iguales a cero.
c.La función objetivo debe ser igual a cero.
d.La función objetivo debe ser convexa.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 9.

---

## P46
**Página:** p. 9

En el método de Ramificación y Acotación aplicado a un problema de maximización, ¿qué consecuencia tiene que la relajación lineal de un nodo proporcione un valor objetivo inferior o igual al de la mejor solución entera conocida?

a.El nodo debe seguir dividiéndose porque todavía puede contener soluciones enteras.
b.El nodo puede descartarse porque no puede proporcionar una solución que mejore la mejor solución entera conocida.
c.El nodo debe considerarse automáticamente como una solución entera óptima.
d.Es necesario modificar las restricciones originales para obtener una nueva relajación lineal.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 9.

---

## P47
**Página:** p. 9

Cuando aplicamos el método de Sustitución Directa, ¿qué ocurre si la función resultante después de la sustitución es más compleja que la original?

a.La restricción es irrelevante y se elimina.
b.La solución óptima del problema original no se puede calcular a partir de la solución del problema transformado.
c.El problema puede requerir otros métodos de optimización.
d.No se puede resolver el problema.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 9.

---

## P48
**Página:** p. 9

¿En qué tipo de aplicaciones se podría utilizar la programación entera? Elige la opción más adecuada:

a.Gestión de inventario.
b.Planificación de la producción.
c.Logística y transporte.
d.Todas las otras respuestas son correctas.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 9.

---

## P49
**Página:** p. 10

¿Cuál es el propósito de derivar el Lagrangiano respecto a las variables del problema y a los multiplicadores de Lagrange?

a.Maximizar la función objetivo sin restricciones.
b.Simplificar el problema eliminando las restricciones.
c.Encontrar los puntos donde los gradientes de la función objetivo y las restricciones son paralelos.
d.Asegurar que se satisfagan las condiciones de continuidad y derivabilidad.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 10.

---

## P50
**Página:** p. 10

En la regresión robusta L1, ¿qué ocurre si los datos no tienen valores atípicos?

a.La solución no converge.
b.El método no es aplicable.
c.Se obtienen soluciones más exactas que con L2.
d.Los resultados son similares a la regresión L2.

**Observaciones de transcripción:** Notación literal `L1` y `L2` sin subíndice.

---

## P51
**Página:** p. 10

¿Qué sucede con el parámetro de penalización (ρ) en los métodos de Penalización a medida que el algoritmo progresa?

a.Se ajusta dinámicamente en función del progreso del algoritmo.
b.Se incrementa gradualmente.
c.Se disminuye gradualmente.
d.Se mantiene constante.

**Observaciones de transcripción:** Símbolo verificado visualmente: `(ρ)`.

---

## P52
**Página:** p. 10

¿Cómo se inicializa típicamente un método de Punto Interior para resolver problemas de optimización?

a.Desde un punto en la solución óptima aproximada.
b.Desde un vértice de la región factible.
c.Desde un punto arbitrario dentro de la región factible.
d.Desde un punto en el borde de la región factible.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 10.

---

## P53
**Página:** p. 10

¿En qué tipo de problemas se suelen aplicar los métodos de Penalización?

a.En problemas lineales con restricciones de desigualdad e igualdad.
b.En problemas no lineales con restricciones de igualdad.
c.En problemas lineales con restricciones de igualdad.
d.En problemas no lineales con restricciones de desigualdad e igualdad.

**Observaciones de transcripción:** Ninguna; texto y opciones íntegros en la p. 10.
