# 3.1 Introducción a la optimización con restricciones

**Fuente principal:** Tema 3, pp. 4–11.  
**Preguntas relacionadas:** Q01–Q03, Q47, Q51, Q71, Q73.

## 1. Problema general

Las diapositivas plantean el problema

\[
\min_{x\in\mathbb R^n} f(x)
\quad\text{sujeto a}\quad
h_i(x)=0\;(i=1,\ldots,\ell),\qquad
g_j(x)\le 0\;(j=1,\ldots,m).
\]

- \(x\) es el vector de decisión; \(f\) es el objetivo.
- Las ecuaciones \(h_i(x)=0\) son restricciones de igualdad.
- Las desigualdades \(g_j(x)\le0\) limitan los puntos admisibles.
- La **región factible** es el conjunto de puntos que satisface todas las restricciones.

El objetivo de resolverlo es encontrar un punto factible de menor valor objetivo. Las diapositivas agrupan las estrategias en dos familias: transformar el problema para eliminar restricciones y aplicar métodos específicos para problemas restringidos (p. 4).

## 2. Restricción de intervalo

Para una variable con \(a\le x\le b\), una opción es reemplazarla por una variable libre \(\hat x\) y un mapa \(x=t_{a,b}(\hat x)\). La diapositiva presenta dos mapas (p. 6):

\[
t_{a,b}(\hat x)=\frac{a+b}{2}+\frac{b-a}{2}\frac{2\hat x}{1+\hat x^2},
\qquad
s_{a,b}(\hat x)=a+\frac{b-a}{1+e^{-\hat x}}.
\]

La primera fracción \(2\hat x/(1+\hat x^2)\) está entre \(-1\) y \(1\), así que \(t_{a,b}\) no sale de \([a,b]\). La gráfica de p. 8 muestra que el mapa no es uno-a-uno: distintos valores de \(\hat x\) pueden dar el mismo \(x\).

La sigmoide satisface \(a<s_{a,b}(\hat x)<b\) para todo \(\hat x\) finito. Por tanto, parametriza el interior abierto, no los extremos de la restricción cerrada.

### Aclaración matemática del auditor

Si el mínimo original está en \(a\) o \(b\), la formulación con sigmoide no lo alcanza para ningún \(\hat x\) finito; solo puede aproximarlo cuando \(\hat x\) tiende a infinito. La transformación puede cambiar la existencia de un minimizador aunque preserve el ínfimo. Esta observación es una aclaración de rigor, no una frase literal de la diapositiva.

## 3. Ejemplo de transformación

En pp. 7–8 se estudia

\[
\min_{2\le x\le6} x\sin x.
\]

Se sustituye \(x=t_{2,6}(\hat x)\) y se minimiza la función compuesta \(t_{2,6}(\hat x)\sin(t_{2,6}(\hat x))\). Las gráficas comparan el problema original y el transformado. El mapa racional no es inyectivo; por eso un mismo punto \(x\) puede aparecer representado por más de un \(\hat x\). No interpretar esos valores de \(\hat x\) como soluciones distintas del problema original.

## 4. Sustitución directa de una igualdad

Si una igualdad es lineal en una de las variables,

\[
c_1x_1+\cdots+c_nx_n=0,\qquad c_n\ne0,
\]

se puede despejar

\[
x_n=-\frac{c_1x_1+\cdots+c_{n-1}x_{n-1}}{c_n}
\]

y sustituirlo en \(f\). Se obtiene un problema sin esa restricción y con una variable menos (p. 9). La condición \(c_n\ne0\) es necesaria para despejar esa variable; puede elegirse otra variable cuyo coeficiente no sea cero.

### Ejemplo de las diapositivas

\[
\min x_1^2+2x_2^2+x_3^2
\quad\text{s.a.}\quad x_1+x_2+x_3=4.
\]

Se despeja \(x_3=4-x_1-x_2\) y se minimiza

\[
\phi(x_1,x_2)=x_1^2+2x_2^2+(4-x_1-x_2)^2.
\]

Al imponer \(\nabla\phi=0\), las diapositivas obtienen
\((x_1,x_2,x_3)=(8/5,4/5,8/5)\), valor \(32/5\). **Corrección de notación de la diapositiva:** para la función reducida escrita arriba, la Hessiana matemática (matriz de segundas derivadas) es
\[
\nabla^2\phi=\begin{bmatrix}4&2\\2&6\end{bmatrix}.
\]
En p. 11 se imprime \(H=\begin{bmatrix}2&1\\1&3\end{bmatrix}\), que es la mitad de esa Hessiana, no la Hessiana literal. Ambas matrices son definidas positivas (determinantes 20 y 5, respectivamente), así que la conclusión del profesor de mínimo único de la cuadrática reducida es correcta; el factor no cambia el signo de curvatura. La discrepancia queda registrada en [errores y correcciones](../auditoria/errores-y-correcciones-fuente.md).

## 5. Qué método conviene reconocer

- **Intervalo acotado:** la clase de diapositiva presenta una reparametrización de la variable.
- **Igualdad lineal fácil de despejar:** sustitución directa elimina la restricción y reduce la dimensión.
- **Igualdades no lineales o varias restricciones:** la sección siguiente introduce multiplicadores de Lagrange.
- **Desigualdades lineales:** se desarrollan en programación lineal/Simplex.
- **Variables enteras:** la formulación requiere técnicas de programación entera.

La lista es una organización de métodos mostrados por el profesor; la aplicabilidad concreta depende de la forma matemática del problema.

## 6. Errores que no deben memorizarse

- No afirmar que la sigmoide cubre los extremos \(a,b\): no lo hace con parámetros finitos.
- No confundir la variable transformada \(\hat x\) con la variable original \(x\).
- No usar sustitución directa si el coeficiente elegido es cero o si el despeje no representa todas las soluciones factibles.
- Una condición de primer orden identifica candidatos; la convexidad/curvatura u otra comprobación decide si son mínimos.

