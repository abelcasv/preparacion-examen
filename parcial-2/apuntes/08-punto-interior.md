# 3.7 Métodos de punto interior

**Fuente principal:** Tema 3, pp. 137–150.  
**Preguntas relacionadas:** Q41–Q45, Q66–Q67.

## 1. Idea de una función barrera

Para una desigualdad \(g_i(x)\le0\), una barrera crece sin límite al acercarse a la frontera desde el interior factible. Las diapositivas indican que debe ser continua y tender a infinito cerca del límite de una restricción (p. 137).

Se reemplaza

\[
\min f(x)\quad\text{s.a. }g_i(x)\le0
\]

por una sucesión de problemas sin restricciones

\[
\min_x f(x)+\frac1{\rho}p_{\rm barrier}(x),
\]

donde \(\rho\) va aumentando (p. 139). El coeficiente \(1/\rho\) disminuye; la solución se acerca al óptimo restringido desde el interior.

## 2. Barreras de las diapositivas

Para \(g_i(x)<0\):

- inversa: \(p(x)=-\sum_i1/g_i(x)\);
- logarítmica: \(p(x)=-\sum_i\log(-g_i(x))\).

Si \(g_i(x)\to0^-\), ambas crecen sin límite. La logarítmica está definida en el interior estricto, no en la frontera ni fuera del conjunto. La diapositiva representa fuera de la región un coste infinito (p. 138).

## 3. Caja y cotas

Para \(0\le x\le1\), las desigualdades son \(-x\le0\) y \(x-1\le0\). La barrera logarítmica suma

\[
-\log(x)-\log(1-x).
\]

En dos variables se suma un término por cada lado de cada intervalo (p. 142). El ejemplo de p. 141, \(|x|\le2\), usa las barreras de \(2-x\) y \(2+x\).

## 4. Diferencia frente a penalización exterior

- **Penalización cuadrática:** admite puntos inviables y los encarece; en el ejemplo \(x\ge5\), el óptimo penalizado finito queda por debajo de 5.
- **Barrera:** su dominio finito está dentro del conjunto estrictamente factible; las iteraciones de los problemas barrera no cruzan a través de la frontera si se mantienen en el dominio.

La diferencia está ilustrada en pp. 124–142. El método barrera requiere empezar en el interior estricto, o tener alguna estrategia para encontrarlo.

### Aclaración matemática del auditor

Si no existe un punto estrictamente factible (por ejemplo, las desigualdades fuerzan a que toda solución esté en la frontera), la barrera logarítmica estándar no puede iniciarse en un punto interior. Las diapositivas no desarrollan este caso.

## 5. Algoritmo y parámetros

El pseudocódigo de p. 143 repite:

1. minimizar \(f(x)+p_{\rm barrier}(x)/\rho\) empezando en el punto anterior;
2. calcular el cambio de iteración \(\delta=\|x_{\rm nuevo}-x_{\rm anterior}\|_2\);
3. duplicar \(\rho\);
4. parar cuando \(\delta\le\varepsilon\).

Al crecer \(\rho\), la barrera pesa menos y el minimizador se aproxima a la frontera óptima. El pseudocódigo declara \(N_{\rm iter}\), pero el lazo mostrado no lo utiliza; tampoco comprueba explícitamente el residuo de restricciones. Es una limitación del esquema, no un algoritmo que deba copiarse literalmente.

## 6. Ejemplos y casos de p. 140–150

Las pp. 140–142 comparan gráficamente soluciones con parámetros de barrera distintos. Las pp. 146–150 son ejercicios: aquí se extraen la lectura de dominios, restricciones y fronteras, pero no se desarrollan soluciones numéricas ni código. El ejercicio de coste cuadrático y producción de pp. 148–149 aplica Lagrange y se explica en [multiplicadores de Lagrange](02-multiplicadores-lagrange.md); p. 149 imprime una constante de coste incompatible con p. 148. El vector de solución de p. 150 es dimensionalmente inconsistente y se deja señalado en la auditoría.

La llamada a fmincon de p. 145 define la función como f, pero usa fun al llamar al optimizador. Es una errata de variable.

**Aclaración matemática del auditor:** una salida numérica de un optimizador local en un problema no convexo no certifica por sí sola el óptimo global. No se presenta como afirmación literal de la diapositiva.

## 7. Convención para restricciones en fmincon

La diapositiva p. 144 presenta restricciones no lineales como:

\[
c(x)\le0,\qquad c_{\rm eq}(x)=0.
\]

Las igualdades y desigualdades tienen campos separados. En este proyecto solo se incluye la convención conceptual, no una implementación práctica.

## 8. Preguntas asociadas

Q41–Q45 cubren dominio de barrera, definiciones inversa/logarítmica, parámetro, diferencias con penalización y la convención de restricciones no lineales. Q66–Q67 tratan punto inicial y parada del pseudocódigo.
