# 3.2 Multiplicadores de Lagrange

**Fuente principal:** Tema 3, pp. 13–21.  
**Preguntas relacionadas:** Q04–Q05, Q47, Q64, Q71–Q72.

## 1. Una restricción de igualdad

Para

\[
\min_x f(x)\quad\text{sujeto a }h(x)=0,
\]

la diapositiva presenta la condición de gradientes paralelos

\[
\nabla f(x^*)=\lambda\nabla h(x^*).
\]

La interpretación geométrica (pp. 14–15) es que, en un extremo restringido regular, una curva/superficie de nivel de \(f\) es tangente al conjunto \(h(x)=0\). Por eso los vectores normales \(\nabla f\) y \(\nabla h\) son paralelos.

El Lagrangiano de las diapositivas es

\[
\mathcal L(x,\lambda)=f(x)-\lambda h(x).
\]

Las ecuaciones de estacionariedad son

\[
\nabla_x\mathcal L=\nabla f-\lambda\nabla h=0,\qquad
\partial_\lambda\mathcal L=-h(x)=0.
\]

El signo elegido delante de \(\lambda h\) es una convención; cambiarlo solo cambia el signo del multiplicador.

### Qué significan los símbolos

- \(x\): variables de decisión.
- \(f(x)\): función objetivo.
- \(h(x)\): restricción de igualdad, escrita como \(h(x)=0\).
- \(\lambda\): multiplicador asociado a esa igualdad.
- \(\mathcal L\): función auxiliar cuyas ecuaciones estacionarias reúnen objetivo y restricción.

## 2. Varias igualdades

Para \(h_i(x)=0,\ i=1,\ldots,\ell\), las diapositivas definen

\[
\mathcal L(x,\lambda)=f(x)-\sum_{i=1}^{\ell}\lambda_i h_i(x)
=f(x)-\lambda^\top h(x).
\]

Hay un multiplicador por restricción. Se resuelve \(\nabla_x\mathcal L=0\) junto con todas las igualdades.

## 3. Ejemplos y lectura geométrica

- **Circunferencia** (p. 14): minimizar \(x_1+x_2\) sujeto a \(x_1^2+x_2^2=2\). Las curvas de nivel lineales tocan la circunferencia en el extremo.
- **Curva sobre superficie** (pp. 15–17): se construye el Lagrangiano, se derivan las variables y el multiplicador, y se reporta un candidato numérico.
- **Esfera y distancias** (p. 19): los ejercicios convierten “punto más cercano” en minimizar una distancia (o su cuadrado) bajo una igualdad geométrica.
- **Intersecciones** (p. 20): varias igualdades geométricas requieren varios multiplicadores.
- **Producción en tres fábricas** (pp. 148–149): el coste separable cuadrático y la igualdad \(x+y+z=1100\) producen las ecuaciones \(6x=\lambda,\ 2y=\lambda,\ 4z=\lambda\). En el punto interior, se igualan los costes marginales de las fábricas; la diapositiva deriva además la distribución numérica. La relación de costes marginales se usa como conocimiento teórico, sin entregar el ejercicio resuelto como práctica. **Discrepancia de la fuente:** los costes de p. 148 suman una constante de 900, pero el modelo de p. 149 escribe +1100; el error cambia el coste total en 200, pero no las derivadas ni Q72.

Los ejercicios también ilustran que se puede comparar la formulación de Lagrange con la eliminación/sustitución cuando sea posible. No es necesario memorizar el desarrollo numérico para reconocer el método.

## 4. Condición necesaria no equivale a solución

### Aclaración matemática del auditor — no literal en la diapositiva

La condición de Lagrange es necesaria para un extremo local si se cumple una condición de regularidad (por ejemplo, \(\nabla h(x^*)\ne0\) para una igualdad escalar). No es suficiente por sí sola: los puntos estacionarios pueden ser máximos, mínimos o puntos que no son extremos. Para concluir, se compara el objetivo entre candidatos o se usan condiciones de segundo orden.

Las diapositivas en p. 11 sí comprueban la Hessiana reducida en el ejemplo de sustitución; el enunciado general de p. 13 no presenta las hipótesis ni condiciones suficientes. En preguntas de examen, no atribuir suficiencia a la ecuación \(\nabla f=\lambda\nabla h\).

## 5. Interpretación de \(\lambda\)

En problemas paramétricos, un multiplicador suele relacionarse con la sensibilidad del valor óptimo ante cambios en el lado derecho de una restricción. Esa interpretación requiere regularidad y una convención de signo coherente.

**Límite de atribución:** la pregunta de sensibilidad aparece en el examen de referencia del primer parcial, no como explicación desarrollada en las diapositivas de Tema 3. Trátese como conocimiento previo/referencia de estilo; no como una definición textual de estas diapositivas.

## 6. Desigualdades y restricciones activas

La sección de penalización (p. 117) vuelve a la interpretación de multiplicadores para \(g(x)\le0\). Si la restricción no es activa en el extremo, el dibujo muestra \(\nabla f(x^*)=0\); si es activa, muestra un balance entre \(\nabla f\) y \(\nabla g\). El Lagrangiano generalizado se presenta en pp. 119–120.

### Aclaración matemática del auditor

La formulación completa de KKT para minimizar con \(g_i(x)\le0\) incluye multiplicadores \(\mu_i\ge0\), factibilidad, estacionariedad y complementariedad \(\mu_i g_i(x)=0\); para igualdades, los \(\lambda_j\) son libres. Las diapositivas no escriben todas estas condiciones en conjunto. Es una aclaración externa de rigor, no una transcripción del temario literal.

## 7. Preguntas asociadas

- Q04 pregunta por la interpretación de la condición de primer orden y su carácter necesario.
- Q05 pregunta por el término de varias igualdades.
- Q71 interpreta la Hessiana definida positiva del ejemplo reducido de pp. 10–11.
- Q72 reconoce la condición de costes marginales iguales del ejemplo de pp. 148–149.
- Q36 cubre signo/dominio del multiplicador de desigualdad, tal como se formula en la parte de dualidad.
- Q47 compara método local y conclusión global.

