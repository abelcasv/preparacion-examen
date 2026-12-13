# Miniproyecto: regresión lineal robusta

**Fuente principal:** Tema 3, pp. 63–79.  
**Preguntas relacionadas:** Q19–Q24, Q74.

## 1. Motivación y terminología

La presentación motiva el bloque con datos que pueden incluir valores atípicos (p. 63), y compara ajustes con normas \(L_1\) y \(L_\infty\) en rectas y polinomios. El modelo lineal es \(f(x;a,b)=ax+b\), con pendiente \(a\) e intercepto \(b\).

Para un vector \(r=(r_1,\ldots,r_M)\):

\[
\|r\|_1=\sum_{i=1}^{M}|r_i|,\qquad
\|r\|_\infty=\max_i|r_i|.
\]

- \(L_1\) minimiza la suma de errores absolutos.
- \(L_\infty\) minimiza el mayor error absoluto.

La gráfica de p. 64 muestra que distintas normas producen curvas ajustadas distintas sobre los mismos datos.

## 2. Valor absoluto como problema lineal

Para \(|u|\le s\), la forma equivalente es

\[
-s\le u\le s,\qquad s\ge0.
\]

Así, minimizar \(|5x+3|\) se convierte en minimizar \(s\) sujeto a
\(5x+3\le s,\ 5x+3\ge-s,\ s\ge0\) (p. 66).

## 3. Norma \(L_1\) de una expresión afín

Si \(r(x)=Ax+b\), se introduce \(s_i\) para cada componente:

\[
\min_{x,s}\sum_{i=1}^{M}s_i
\]
\[
a_i^\top x+b_i\le s_i,\qquad
a_i^\top x+b_i\ge -s_i,\qquad s_i\ge0.
\]

Esto minimiza \(\|Ax+b\|_1\) y es un PL cuando \(A,b\) son datos (pp. 67, 69). La tabla matricial de p. 71 organiza las variables del ajuste lineal y las dos desigualdades por observación.

## 4. Norma \(L_\infty\)

Se introduce una única variable \(t\), que limita todos los residuos:

\[
\min_{x,t}t
\quad\text{s.a.}\quad
-t\le a_i^\top x+b_i\le t\quad\forall i.
\]

Las restricciones fuerzan \(t\ge |a_i^\top x+b_i|\) para todos los datos; al minimizarlo se obtiene el mayor residuo absoluto mínimo (pp. 68–69, 74–75).

## 5. Regresión \(L_1\) y \(L_\infty\)

Para observaciones \((x_i,y_i)\), el residual de la recta es \(r_i=ax_i+b-y_i\).

- Ajuste \(L_1\): minimizar \(\sum_i|ax_i+b-y_i|\).
- Ajuste \(L_\infty\): minimizar \(\max_i|ax_i+b-y_i|\).

La presentación deriva formulaciones lineales y matrices (pp. 70–75), y extiende el modelo a polinomios (pp. 77–79). Para un polinomio de grado \(n\),
\[
f(x;\alpha)=\alpha_1x+\alpha_2x^2+\cdots+\alpha_nx^n+\alpha_{n+1},
\]
los valores de entrada \(x_i\) son datos; por ello cada residual es lineal en los coeficientes \(\alpha\), aunque el modelo no sea lineal en \(x\). En \(N\) dimensiones, la diapositiva usa un modelo afín \(f(\mathbf x;\alpha)=\sum_{k=1}^N\alpha_k x_k+\alpha_{N+1}\) (p. 79). Los ejercicios de implementación sirven para aprender la forma de las restricciones y la respuesta a outliers; no se desarrollan aquí soluciones de código.

## 6. Robustez: alcance y matiz

La diapositiva presenta el bloque como regresión robusta y lo motiva por outliers. La comparación matemática debe ser precisa:

- \(L_1\) reduce la influencia relativa de un error muy grande respecto a mínimos cuadrados, porque el coste crece linealmente con el residual.
- \(L_\infty\) protege el peor error en sentido minimax, pero puede quedar dominada por el punto más extremo, ya que el mayor residual determina directamente el objetivo.

**Aclaración del auditor:** no concluir que \(L_1\) y \(L_\infty\) son igualmente resistentes a outliers. Son criterios distintos; cuál resulta apropiado depende del objetivo estadístico. Esta explicación completa la lectura de las gráficas, pero no es una cita literal del profesor.

## 7. Preguntas asociadas

Q19–Q24 cubren definiciones de norma, epígrafes lineales, regresión y comparación de objetivos. Q74 comprueba por qué el ajuste polinómico sigue siendo lineal en sus coeficientes.

