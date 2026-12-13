# 3.6 Métodos de penalización y dualidad

**Fuente principal:** Tema 3, pp. 117–135.  
**Preguntas relacionadas:** Q36–Q40, Q44, Q64–Q65.

## 1. Restricciones de desigualdad

La sección parte de minimizar \(f(x)\) sujeto a \(g(x)\le0\). Una restricción es:

- **activa** en \(x^*\) si \(g(x^*)=0\);
- **inactiva** si \(g(x^*)<0\).

La figura de p. 117 contrasta un extremo en el interior, donde el gradiente de \(f\) se anula, y un extremo sobre el borde, donde el gradiente se equilibra con el normal a la restricción.

## 2. Lagrangiano de desigualdad

Para \(g_i(x)\le0\), las diapositivas usan

\[
\mathcal L(x,\mu)=f(x)+\sum_i\mu_i g_i(x),\qquad \mu_i\ge0.
\]

Para igualdades \(h_j(x)=0\), se agregan multiplicadores libres:

\[
\mathcal L(x,\mu,\lambda)
=f(x)+\sum_i\mu_i g_i(x)+\sum_j\lambda_j h_j(x).
\]

La diapositiva p. 119 expresa el problema primal como
\(\min_x\max_{\mu\ge0}\mathcal L(x,\mu)\). Si una desigualdad se viola, aumentar su multiplicador puede hacer crecer el Lagrangiano sin límite; si es factible, el máximo permite multiplicador cero para esa restricción.

### Aclaración de rigor del auditor

Las condiciones KKT completas incluyen factibilidad, estacionariedad, \(\mu_i\ge0\) y complementariedad \(\mu_i g_i(x)=0\). La diapositiva ilustra activa/inactiva, pero no escribe el sistema completo ni sus hipótesis de necesidad/suficiencia. No atribuir ese desarrollo como literal del profesor.

## 3. Dualidad

Las diapositivas definen la función dual como

\[
d(\mu,\lambda)=\inf_x\mathcal L(x,\mu,\lambda)
\]

y el problema dual como maximizarla con \(\mu\ge0\) (p. 121). La cota débil para el problema de minimización es

\[
d^*\le p^*,
\]

donde \(p^*\) es el óptimo primal y \(d^*\) el dual. La dualidad débil no garantiza igualdad.

**Aclaración del auditor:** la igualdad (dualidad fuerte) necesita hipótesis adicionales, típicamente convexidad y una condición de regularidad/interior apropiada. La fuente introduce la cota, pero no ofrece una lista general de condiciones fuertes.

El ejemplo de seno y \(x^2\le1\) (p. 122) acompaña la formulación y muestra familias de funciones Lagrangianas; se usa para leer primal/dual, no como una identidad que garantice igualdad en todo problema.

## 4. Penalización exacta como indicador de inviabilidad

La función ideal de p. 118 vale \(f(x)\) si \(g(x)\le0\) y \(+\infty\) si \(g(x)>0\). Así, cualquier punto inviable queda excluido. La diapositiva relaciona esta formulación con el término \(\mu g(x)\) y el maximizador \(\mu\ge0\) de p. 119.

**Cuidado:** minimizar \(f(x)+\mu g(x)\) con \(\mu\) fijo no equivale por sí solo al indicador infinito. La equivalencia requiere el máximo/supremo sobre el multiplicador no negativo.

## 5. Penalización cuadrática

Para \(g_i(x)\le0\) y \(h_j(x)=0\), la fuente usa

\[
p_{\rm quad}(x)=\sum_i\max(g_i(x),0)^2+\sum_j h_j(x)^2,
\]
\[
\min_x f(x)+\rho\,p_{\rm quad}(x).
\]

La penalización es cero si todas las restricciones se cumplen; aumenta cuando hay violación. Al crecer \(\rho\), el método da más peso a la factibilidad (pp. 124, 126–128).

### Ejemplo límite

Para minimizar \(x\) sujeto a \(x\ge5\), la penalización de p. 125 es

\[
\phi_\rho(x)=x+\rho\max(5-x,0)^2,\qquad
x_\rho=5-\frac1{2\rho}.
\]

Para cualquier \(\rho>0\) finito, \(x_\rho<5\), así que el punto penalizado no es factible. En el límite \(\rho\to\infty\), se aproxima al borde \(x=5\). La fórmula de la diapositiva es correcta; lo importante para estudiar es que la penalización cuadrática no fuerza factibilidad exacta a parámetro finito.

## 6. Ventajas y limitaciones

- Permite usar métodos de optimización sin restricciones sobre una función modificada.
- Penalizar demasiado poco puede dejar violaciones grandes.
- Penalizar demasiado puede deteriorar el acondicionamiento numérico.
- La fuente duplica \(\rho\) en un bucle con número prefijado de iteraciones (p. 128); el esquema no presenta una regla completa de parada basada en factibilidad.

## 7. Dominio del ejercicio p. 135

El objetivo contiene \(1/x_i^N\), pero no se escribe un dominio \(x_i>0\). Si \(N\) es impar, admitir valores negativos permite que el objetivo tienda a \(-\infty\) al aproximarse a cero por la izquierda. Para que el ejercicio de barrera tenga el sentido habitual, debe añadirse dominio positivo; esta es una observación matemática sobre la formulación, no una corrección ya incorporada en la fuente.

## 8. Preguntas asociadas

Q36–Q40 cubren signo del multiplicador, cota dual, indicador, penalización cuadrática y efectos de aumentar el parámetro. Q64–Q65 cubren complementariedad KKT (aclaración del auditor) y la forma de penalización.

