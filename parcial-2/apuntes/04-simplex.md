# 3.4 Método Simplex

**Fuente principal:** Tema 3, pp. 42–61.  
**Preguntas relacionadas:** Q11–Q18, Q46, Q53.

## 1. Forma que usa Simplex

La presentación trabaja con

\[
\min c^\top x\quad\text{s.a.}\quad Ax=b,\quad x\ge0,
\]

donde \(A\) tiene \(m\) filas y \(n\) columnas, y se supone \(m\le n\) (p. 42). El método recorre soluciones básicas factibles, que son vértices del poliedro en la formulación estándar.

## 2. Base y solución básica

Se separan los índices de variables en:

- \(\mathcal B\): \(m\) variables básicas;
- \(\mathcal V\): \(n-m\) variables no básicas, fijadas en cero.

Si la matriz de columnas básicas \(A_{\mathcal B}\) es invertible, la solución básica es

\[
x_{\mathcal B}=A_{\mathcal B}^{-1}b,\qquad x_{\mathcal V}=0.
\]

Es factible si \(x_{\mathcal B}\ge0\). Las tablas de pp. 45–48 obtienen estas ecuaciones y su forma canónica mediante eliminación Gauss–Jordan.

### Aclaración del auditor sobre hipótesis

Hace falta rango fila completo y una selección de columnas básicas linealmente independiente. Si una variable básica vale cero, la solución puede ser degenerada y tener más componentes nulas que las \(n-m\) no básicas. La diapositiva presenta el caso típico, sin desarrollar degeneración.

## 3. Pivoteo

Al pivotear, entra una variable no básica \(q\) y sale una variable básica \(p\). El elemento de pivote es \(a_{pq}\). Se divide la fila pivote por \(a_{pq}\) y se elimina la columna \(q\) de las demás filas (p. 49).

En minimización, con la tabla canónica que usa el curso, el algoritmo de p. 50 selecciona una columna con coste reducido negativo. El test de razón correcto para conservar \(x\ge0\) es:

\[
\text{considerar solo filas con }a_{pq}>0,\qquad
p\in\arg\min_{i:a_{iq}>0}\frac{b_i}{a_{iq}}.
\]

La diapositiva p. 50 imprime una condición sobre la razón \(b_p/a_{pq}\ge0\), pero no exige \(a_{pq}>0\). Véase la corrección documentada en el informe de errores: el signo positivo del coeficiente de la columna entrante es necesario. Si no hay coeficiente positivo en esa columna, el objetivo puede mejorar sin límite en esa dirección y el problema es no acotado.

**Criterio de optimalidad de la tabla:** termina cuando no quedan costes reducidos negativos para la convención de minimización usada. El signo se invierte si se cambia la convención de la fila objetivo.

## 4. Fase de inicio y Fase I

Si las variables de holgura no producen una base factible inmediata, las diapositivas introducen variables artificiales \(y_i\) y resuelven

\[
\min\sum_i y_i,\qquad Ax+y=b,\quad x\ge0,\ y\ge0.
\]

La intención es encontrar un punto factible del problema original (pp. 52–55).

**Interpretación matemática necesaria para completar el algoritmo:**

- Si el óptimo de Fase I es positivo, no existe solución factible para las restricciones originales.
- Si el óptimo es cero, las variables originales satisfacen las restricciones; entonces se retiran/gestionan las artificiales y se inicia Fase II.
- Si una fila tiene lado derecho negativo, se debe normalizar el sentido antes de construir una base artificial consistente.

Estas reglas completan el propósito de la diapositiva, pero no están escritas completas en ella.

## 5. Fase II

Una vez alcanzada factibilidad, se vuelve al objetivo original (p. 56), se recalcula la fila de costes reducidos para la base obtenida y se continúa el Simplex hasta optimalidad o diagnóstico de no acotación.

## 6. Limitaciones que deben entenderse

- El método requiere un vértice/base factible inicial o una Fase I.
- Un problema puede ser inviable o no acotado; la tabla de iteraciones no produce siempre una solución óptima.
- En degeneración puede haber pivotes sin mejora estricta y, con reglas inadecuadas, ciclos.
- Los empates en variable entrante/saliente requieren una regla determinista para reproducibilidad.

La diapositiva muestra pivoteo Gauss–Jordan y factibilidad; no desarrolla reglas anticiclado.

## 7. Ejercicios y linprog

Los ejercicios pp. 43–61 ilustran cómo las restricciones se convierten en matrices, cómo las holguras aparecen en una solución y cómo se pasa de maximización a minimización. linprog se presenta como solucionador de PL (p. 57). Para este proyecto se extraen la forma del modelo y el sentido de los coeficientes; no se entregan implementaciones ni resoluciones numéricas independientes.

## 8. Preguntas asociadas

Q11–Q18 cubren solución básica, pivote, razón, optimalidad, Fase I y II y no acotación. Q53 cubre degeneración; Q46 relaciona el método con la clase de problema.

