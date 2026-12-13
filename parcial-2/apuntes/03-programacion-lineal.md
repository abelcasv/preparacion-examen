# 3.3 Programación lineal

**Fuente principal:** Tema 3, pp. 23–40 y modelos de repaso pp. 159–160.  
**Preguntas relacionadas:** Q06–Q10, Q49, Q52, Q68, Q70.

## 1. Definición y forma general

Una programación lineal (PL) tiene función objetivo lineal y restricciones lineales. La forma que presenta la diapositiva (p. 23) es

\[
\min_x c^\top x,\quad
w_i^\top x\le b_i,\quad
w_j^\top x\ge b_j,\quad
w_k^\top x=b_k,
\]

con los dominios de variables especificados en el modelo. Para maximizar se puede cambiar el signo de la función objetivo y minimizar su opuesto.

Cada desigualdad lineal define un semiespacio convexo. La región factible, al ser intersección de semiespacios y de hiperplanos, es convexa (pp. 24–25).

La función objetivo lineal es convexa y cóncava, propiedad matemática general.

### Aclaración matemática del auditor

Para un PL factible en forma estándar con óptimo finito, existe un óptimo en un vértice. El conjunto óptimo puede ser un punto, una arista/cara o una región completa; también puede no haber factibilidad o no existir cota finita. La geometría de p. 30 ilustra distintos resultados, pero no enuncia por sí sola el teorema general de vértice óptimo.

## 2. Forma estándar y conversiones

La forma estándar de las diapositivas es

\[
\min c^\top x\quad\text{s.a.}\quad Ax\le b,\quad x\ge0.
\]

Reglas útiles:

- \(Ax\ge b\) se convierte en \(-Ax\le-b\).
- \(Ax=b\) puede representarse como \(Ax\le b\) y \(-Ax\le-b\).
- Una variable libre \(x_k\in\mathbb R\) se escribe \(x_k=x_k^+-x_k^-\), con \(x_k^+,x_k^-\ge0\). El coeficiente del objetivo se duplica con signo opuesto y la columna de la restricción se duplica como \(A_k,-A_k\) (p. 32).

## 3. Holgura y superávit

Para pasar a forma de igualdad:

\[
Ax\le b\ \Longrightarrow\ Ax+s=b,\ s\ge0,
\]
\[
Ax\ge b\ \Longrightarrow\ Ax-s=b,\ s\ge0.
\]

\(s\) mide cuánto sobra respecto al límite en una restricción \(\le\); en una restricción \(\ge\), se resta una variable de superávit (p. 33). La función objetivo no cambia de coeficientes para \(s\): se agrega con coste cero (p. 34).

Una igualdad de partida no necesita holgura; sin embargo, para iniciar Simplex quizá haga falta una fase de búsqueda de base factible.

## 4. Geometría ilustrada

Las páginas 24–27 muestran semiplanos, polígono, politopo y un ejemplo con una igualdad en tres variables. La igualdad restringe los puntos a un plano; al eliminar una variable, se grafica la región proyectada. En p. 30 las rectas de nivel ilustran:

- óptimo único en un vértice;
- infinitos óptimos si una cara completa comparte el mejor valor;
- problema inviable si no existe intersección factible;
- imposibilidad de obtener mínimo finito si el objetivo mejora indefinidamente sobre la región factible.

No confundir múltiples soluciones óptimas con región factible infinita: son propiedades distintas.

## 5. Modelado lineal desde enunciados

Los ejemplos convierten recursos y producción en desigualdades:

- productos \(x_i\) y beneficio/coste lineal;
- recursos limitados: consumo por unidad × producción \(\le\) disponibilidad;
- requisitos mínimos: aporte por unidad × cantidad \(\ge\) demanda;
- cantidades no negativas.

En las páginas 28–29, por ejemplo, cada mesa y armario consume madera y horas; el objetivo maximiza beneficio. La práctica que se extrae es identificar unidades y sentido de cada restricción, no memorizar esa solución.

## 6. Modelos de transporte: repaso con errata

El modelo p. 160 usa \(x_{ij}\) para enviar unidades de fábrica \(i\) al centro \(j\). Con tres fábricas y dos centros, el índice correcto es \(i=1,2,3\), \(j=1,2\). Las restricciones de fábrica son cotas de oferta y las de centro cubren demandas. El texto y el modelo fuente discrepan en la capacidad de la fábrica C (2.000 frente a 1.200); además, la declaración final de índices está intercambiada. Véase el registro verificado de correcciones en auditoria/errores-y-correcciones-fuente.md.

## 7. Cuándo usar este bloque

Reconocer un problema como PL requiere linealidad de todos los términos de objetivo y restricciones, además de dominios compatibles. Si hay variables enteras/boolenas, el modelo pasa a programación lineal entera/mixta y no basta la relajación LP para asegurar integridad.

## 8. Preguntas asociadas

Q06–Q10 cubren linealidad, convexidad, conversión, holguras y variables libres; Q52 interpreta el conjunto óptimo; Q70 practica la descomposición no negativa; Q49 y Q68 cubren índices, oferta y demanda del transporte corregido.
