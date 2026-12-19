# Solucionario razonado del examen oficial — Segundo parcial (`Parcial_2oh.pdf`)

> **Fuente examinada:** `Parcial_2oh.pdf` (10 páginas, 53 preguntas: `P01`–`P53`).  
> **Referencia académica principal:** `Apuntes Tema 3.pdf` (Parte II: *Optimización con Restricciones*, Capítulos 6 a 10, páginas impresas 123–223, correspondientes a las páginas 1–101 del PDF; relación exacta: $\text{p. impresa} = \text{p. PDF} + 122$).  
> **Aviso:** Las preguntas clasificadas como `REQUIERE_REVISION` (`P11`, `P15`, `P33`, `P41`, `P42`) mantienen su clave expresamente pendiente y **no deben incorporarse como preguntas corregibles** en la aplicación sin decisión previa del usuario.

## Convención de atribución y estados de verificación

En cada análisis se separan explícitamente tres planos:
- **Contenido explícito de los apuntes del profesor:** definiciones, ecuaciones, teoremas, algoritmos y ejemplos que figuran literalmente en `Apuntes Tema 3.pdf`.
- **Interpretación matemática:** deducción algebraica o conceptual rigurosa necesaria para conectar el enunciado con la teoría cuando el examen usa una redacción resumida o diferente.
- **Aclaración o corrección del auditor:** observación sobre erratas tipográficas, diferencias de notación entre el examen y los apuntes, hipótesis omitidas o defectos de edición del examen.

Estados utilizados:
- `VERIFICADA`: respuesta única claramente respaldada por `Apuntes Tema 3.pdf`.
- `VERIFICADA_CON_OBSERVACION`: respuesta justificable con seguridad, pero existe errata menor, matiz de notación, hipótesis implícita, duplicado o defecto de edición que debe documentarse.
- `REQUIERE_REVISION`: ambigüedad real, información insuficiente, contradicción o defecto que impide fijar una clave única con suficiente seguridad.

---

## P01
- **Página en examen:** p. 1
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10 (*Métodos de Penalización y de Punto Interior*), Introducción, p. 207 (PDF p. 85); Sección 10.3 (*Métodos de punto interior*), pp. 213–214 (PDF pp. 91–92).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 207 se indica que los métodos de punto interior o de barrera «añaden un término que impide salir de la región factible. Las soluciones se acercan al óptimo desde dentro». En la p. 213 se especifica que la función barrera $p_{\text{barrier}}(\mathbf{x})$ es continua en el interior de la región factible y tiende a infinito cuando $\mathbf{x}$ se acerca a la frontera de alguna restricción, de modo que «en lugar de castigar los puntos infactibles, impiden que la búsqueda salga de la región factible».
- **Interpretación matemática:** Como la barrera diverge a $+\infty$ al aproximarse a la frontera desde el interior ($g_j(\mathbf{x})\to 0^-$), el término $\frac{1}{\rho}p_{\text{barrier}}(\mathbf{x})$ actúa como un muro que mantiene todos los iterados dentro del conjunto factible (siempre que se parta de un punto interior y el paso no cruce la barrera, p. 214).

**Análisis de las cuatro opciones:**
- a) **Correcta:** reproduce directamente la función de la barrera descrita en las pp. 207 y 213–214 (impedir que las soluciones salgan del espacio factible).
- b) **Incorrecta:** penalizar puntos fuera corresponde a los métodos de penalización exterior (Sec. 10.1, p. 208), no a los de barrera; además, punto interior se aplica también a restricciones no lineales (p. 217–218).
- c) **Incorrecta:** la barrera no simplifica algebraicamente $f(\mathbf{x})$, sino que le suma $\frac{1}{\rho}p_{\text{barrier}}(\mathbf{x})$ para eliminar las restricciones de desigualdad (ec. 10.5, p. 214).
- d) **Incorrecta:** hace lo contrario: para $\rho$ pequeño mantiene la solución alejada de la frontera y solo al aumentar $\rho\to\infty$ permite acercarse al borde si el óptimo está allí (p. 214).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante; la p. 214 precisa que además debe controlarse el paso de la búsqueda sin restricciones para no saltar al otro lado de la barrera.

---

## P02
- **Página en examen:** p. 1
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6 (*Introducción a la Optimización con Restricciones*), Sección 6.4.1 (*Restricciones de tipo intervalo*), ecuaciones (6.3) y (6.4), p. 130 (PDF p. 8).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** Para la restricción $a \le x \le b$ (ec. 6.2, p. 130), la transformación racional (6.3) es $t_{a,b}(\hat{x})=\frac{b+a}{2}+\frac{b-a}{2}\frac{2\hat{x}}{1+\hat{x}^2}$, cuya imagen cubre el intervalo cerrado $[a,b]$.
- **Interpretación matemática:** Sustituyendo $a=-8$ y $b=4$ en (6.3): $\frac{b+a}{2}=\frac{4+(-8)}{2}=-2$ y $\frac{b-a}{2}\cdot 2 = (b-a) = 4-(-8)=12$. Por tanto, $x = -2 + \frac{12z}{1+z^2}$, cuya imagen exacta es $[-8,4]$ (alcanza $-8$ en $z=-1$ y $4$ en $z=1$).
- **Aclaración del auditor:** En la captura del PDF, la opción `c.` imprime `1 + z2` sin superíndice (debe leerse $1+z^2$) y la opción `d.` imprime `1 + ez` sin superíndice (debe leerse $1+e^z$).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** $x=-8+12z$ es una función afín no acotada con imagen $\mathbb{R}$, no $[-8,4]$.
- b) **Incorrecta:** como $\cos(\theta)\in[-1,1]$, $x=-8+12\cos(\theta)$ toma valores en $[-20,4]$, saliéndose por debajo de $-8$.
- c) **Correcta:** corresponde exactamente a la transformación racional (6.3) de la p. 130 con $a=-8$ y $b=4$ (con $z^2$ escrito sin superíndice como `z2`).
- d) **Incorrecta:** $x=\frac{12}{1+e^z}$ (leyendo `ez` como $e^z$) toma valores en $(0,12)$ para $z\in\mathbb{R}$, olvidando sumar el extremo inferior $a=-8$ de la ec. (6.4); para que fuera la sigmoide correcta debería ser $-8+\frac{12}{1+e^{-z}}$.

**Ambigüedades, erratas o supuestos no especificados:** Errata tipográfica menor por pérdida de superíndices en `z2` y `ez`.

---

## P03
- **Página en examen:** p. 1
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.4 (*Transformaciones para eliminar restricciones*), p. 129 (PDF p. 7), Sección 6.4.2 (*Sustitución directa*) y Ejemplo 6.3, pp. 132–133 (PDF pp. 10–11); Capítulo 10, Sección 10.4 (*Resumen*), p. 217 (PDF p. 95).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 132 (Sec. 6.4.2) se explica que cuando una restricción de igualdad permite despejar una variable explícitamente ($c_n\ne 0$), se sustituye en la función objetivo y se reduce el problema a uno sin restricciones con $n-1$ variables. El Ejemplo 6.3 (p. 133) aplica precisamente este método a una función objetivo cuadrática con una restricción lineal de igualdad, reduciéndolo a un problema cuadrático sin restricciones. En la p. 217 se califica la sustitución directa como una de las técnicas «más sencillas» cuando la igualdad permite despejar una variable.
- **Interpretación matemática:** Despejando $y=10-x$ se obtiene $F(x)=x^2+(10-x)^2$, cuya derivada $F'(x)=4x-20=0$ da directamente $x=5, y=5$ sin variables adicionales ni multiplicadores.
- **Aclaración del auditor:** En la captura del PDF, `f(x, y) = x2 + y2` aparece impreso sin superíndices (debe leerse $x^2+y^2$).

**Análisis de las cuatro opciones:**
- a) **Correcta:** la sustitución directa reduce inmediatamente el problema a una variable sin restricciones ni multiplicadores (p. 132–133, 217).
- b) **Incorrecta:** la función objetivo $x^2+y^2$ es cuadrática (no lineal), por lo que el método Simplex no es aplicable (p. 128, 160).
- c) **Incorrecta:** los multiplicadores de Lagrange también resuelven el problema, pero añaden una incógnita adicional ($\lambda$) formando un sistema de $3\times 3$, por lo que no es el método más sencillo frente al despeje directo de una igualdad lineal (pp. 129, 132, 217).
- d) **Incorrecta:** los métodos de punto interior o barrera se aplican a desigualdades y «no pueden tratar directamente restricciones de igualdad» (Sec. 10.3, p. 214).

**Ambigüedades, erratas o supuestos no especificados:** Errata tipográfica menor en `x2 + y2` (sin superíndices).

---

## P04
- **Página en examen:** p. 1
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9 (*Programación Entera*), Sección 9.1 (*Formulación*), p. 188 (PDF p. 66); Sección 9.3, Ejemplo 9.3, p. 192 (PDF p. 70).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 188 se define la *relajación lineal* como el problema obtenido al eliminar la condición de integralidad: «Como su región factible contiene a la del problema entero, su valor óptimo es una cota: en un problema de minimización, $z_{\text{relajado}}\le z_{\text{entero}}$». En la p. 192 (Ejemplo 9.3) se añade para maximización: «Al tratarse de una maximización, las cotas funcionan al revés: el valor de cada relajación es una cota superior del valor entero en esa rama».
- **Interpretación matemática:** Si $\mathcal{X}_{\text{entero}} \subseteq \mathcal{X}_{\text{relajado}}$, entonces $\max_{\mathbf{x}\in\mathcal{X}_{\text{relajado}}} f(\mathbf{x}) \ge \max_{\mathbf{x}\in\mathcal{X}_{\text{entero}}} f(\mathbf{x})$, por lo que el óptimo relajado nunca puede ser peor (menor en maximización) que el óptimo entero.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** la relajación elimina restricciones de integralidad, por lo que *amplía* la región factible en vez de reducirla (p. 188).
- b) **Correcta:** describe con exactitud la contención de regiones factibles y el sentido de la cota en maximización (pp. 188, 192).
- c) **Incorrecta:** en general los óptimos difieren y el óptimo continuo suele ser fraccionario (Ejemplos 9.1, 9.2 y 9.3, pp. 188–193).
- d) **Incorrecta:** el Simplex sobre la relajación no garantiza soluciones enteras en general (salvo casos especiales como matrices totalmente unimodulares con $\mathbf{b}$ entero, p. 205).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P05
- **Página en examen:** p. 1
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8 (*Programación Lineal*), Sección 8.2, p. 162 (PDF p. 40); Sección 8.4 (*El método Simplex*), pp. 166–168 (PDF pp. 44–46); Sección 8.4.5, p. 173 (PDF p. 51).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 166 se afirma que el método Simplex «se mueve de forma inteligente entre vértices vecinos, que son los que comparten todas las variables básicas salvo una». En la p. 168 se parametriza la transición al introducir $x_q = t \ge 0$ con $x_i = y_{i0} - y_{iq}t$ para las básicas hasta que se anula la primera variable saliente.
- **Interpretación matemática:** Mantener nulas las demás $n-m-1$ variables no básicas y aumentar una única variable no básica $x_q=t\ge 0$ desde $t=0$ hasta el mínimo cociente admisible $b_p/a_{pq}$ desplaza el punto en una recta unidimensional de la frontera que conecta dos vértices adyacentes: geométricamente, recorre una arista del poliedro factible.
- **Aclaración del auditor:** Dos matices de rigor respecto a los apuntes: (1) el término «arista» en relación con la transición del Simplex no aparece en Sec. 8.4 (aunque sí en Sec. 8.2, p. 162, para soluciones múltiples), sino «vértices vecinos»; (2) en caso de degeneración ($b_p=0$, Sec. 8.4.5 p. 173), «el pivoteo cambia la base sin moverse de vértice» (paso de longitud $t=0$).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** el Simplex se mueve por vértices/aristas eligiendo una variable no básica entrante (por coste reducido negativo), no siguiendo el gradiente $-\mathbf{c}$ en el interior.
- b) **Incorrecta:** resolver $\mathbf{A}_{\mathcal{B}}\mathbf{x}_{\mathcal{B}}=\mathbf{b}$ permite calcular el punto correspondiente a una base ya elegida (p. 166), pero no describe cómo se desplaza el algoritmo de un vértice factible al vecino ni cómo selecciona la dirección de avance.
- c) **Incorrecta:** el gradiente conjugado es un método para problemas sin restricciones, ajeno al Simplex.
- d) **Correcta:** recoge la interpretación geométrica estándar del paso de pivoteo entre vértices vecinos en el poliedro factible (con la salvedad de paso nulo en vértices degenerados).

**Ambigüedades, erratas o supuestos no especificados:** Uso de «búsqueda a lo largo de una arista» (interpretación geométrica equivalente al movimiento entre vértices vecinos) y omisión del caso degenerado ($b_p=0$).

---

## P06
- **Página en examen:** p. 2
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Definición 6.1 (*Región factible*), p. 126 (PDF p. 4); Capítulo 9, Introducción, p. 187 (PDF p. 65) y Sección 9.1, p. 188 (PDF p. 66).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la Definición 6.1 (p. 126), un punto es factible si cumple todas las restricciones. En el Capítulo 9 (p. 187) se distingue explícitamente: «Programación entera: todas las variables son enteras», frente a «Programación lineal entera mixta (PLEM): unas variables son enteras y otras, reales». En la p. 188 se formaliza $\mathbf{x}\in\mathbb{Z}^n$ para programación entera pura y $\mathbf{x}_{\mathcal{D}}\in\mathbb{Z}^{|\mathcal{D}|}, \mathbf{x}_{\mathcal{C}}\in\mathbb{R}^{|\mathcal{C}|}$ para el problema mixto.
- **Aclaración del auditor:** Esta pregunta aparece **duplicada literalmente** en la misma página 2 como `P07`. Además, responde específicamente a *programación entera (pura)*, diferenciándola expresamente del caso mixto descrito en `c.`.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** falsa porque `b.` y `c.` son incorrectas.
- b) **Incorrecta:** la factibilidad no requiere minimizar el objetivo (confunde factibilidad con optimalidad) ni exige que la función objetivo tenga coeficientes enteros (p. ej., Ejemplo 9.2 p. 189 tiene $0{,}64x_2$).
- c) **Incorrecta:** describe un problema con variables *mixtas* (enteras y continuas), no de programación entera pura donde todas las variables deben ser enteras (p. 187–188).
- d) **Correcta:** exige simultáneamente satisfacer todas las restricciones y que las variables sean enteras.

**Ambigüedades, erratas o supuestos no especificados:** Aparece duplicada literalmente como `P07` en la p. 2. Debe mantenerse la distinción estricta entre programación entera pura (`d.`) y mixta (`c.`).

---

## P07
- **Página en examen:** p. 2
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d` *(duplicado literal exacto de `P06`)*
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Definición 6.1, p. 126 (PDF p. 4); Capítulo 9, Introducción, p. 187 (PDF p. 65) y Sección 9.1, p. 188 (PDF p. 66).

**Resolución y atribución:**
- **Aclaración del auditor:** `P07` es una repetición literal palabra por palabra de `P06` en la página 2 de `Parcial_2oh.pdf`. Su justificación matemática y la evaluación de sus cuatro opciones son idénticas a las de `P06`. En la fase de integración en la aplicación, esta entrada duplicada no debe añadirse como segunda pregunta independiente.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** idéntica a `P06` a).
- b) **Incorrecta:** idéntica a `P06` b).
- c) **Incorrecta:** idéntica a `P06` c) (describe variables mixtas, no programación entera pura).
- d) **Correcta:** idéntica a `P06` d).

**Ambigüedades, erratas o supuestos no especificados:** Duplicado literal de `P06`.

---

## P08
- **Página en examen:** p. 2
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1 (*Métodos de penalización*), ecuación (10.1), p. 208 (PDF p. 86).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 208 se formula el método de penalización sustituyendo el término infinito por una función de penalización $p(\mathbf{x})$ «que se anula en los puntos factibles y es positiva en los infactibles, multiplicada por un parámetro $\rho > 0$»: $\min_{\mathbf{x}} f(\mathbf{x}) + \rho\, p(\mathbf{x})$ (ec. 10.1).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** los apuntes definen $p(\mathbf{x}) > 0$ en puntos infactibles y la *suman* a $f(\mathbf{x})$ (ec. 10.1 y 10.2, p. 208). (Nota: aunque algebraicamente restar un negativo equivale a sumar un positivo, la convención explícita del curso es añadir un término positivo.)
- b) **Incorrecta:** el término de penalización se suma a $f(\mathbf{x})$, no la multiplica.
- c) **Correcta:** coincide exactamente con la ecuación (10.1) y la definición de $p(\mathbf{x})$ de la p. 208.
- d) **Incorrecta:** el método de penalización elimina las restricciones del problema sustituyéndolas por un término en el objetivo, no añade nuevas restricciones.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna (asume problema de minimización estándar como en la ec. 6.1 y 10.1 de los apuntes).

---

## P09
- **Página en examen:** p. 2
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3 (*Métodos de punto interior*), pp. 213–215 (PDF pp. 91–93).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 213 se define la barrera logarítmica $p_{\text{barrier}}(\mathbf{x}) = -\sum_{j=1}^m \log(-g_j(\mathbf{x}))$ si $g_j(\mathbf{x})\le 0$ ($\infty$ en otro caso), y en la p. 214 se explica que en el interior $g_j(\mathbf{x})<0$ está bien definida y «cuando $g_j(\mathbf{x})\to 0^-$, ambas barreras tienden a $+\infty$», impidiendo que la búsqueda salga de la región factible. Se añade que la logarítmica es la más utilizada «por sus buenas propiedades teóricas y numéricas».

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** fuera de la región factible el logaritmo de argumento negativo no está definido en $\mathbb{R}$ y la función barrera vale $\infty$ (pp. 213–214), no actúa sin penalizar.
- b) **Incorrecta:** la implementación exige encontrar un punto inicial estrictamente factible y controlar la longitud de paso para no cruzar la frontera donde el logaritmo no está definido (p. 214).
- c) **Incorrecta:** tener derivada sencilla no explica el papel de barrera (el rasgo esencial que mantiene la factibilidad es la divergencia a $+\infty$ en la frontera).
- d) **Correcta:** explica directamente el mecanismo de barrera (crecimiento rápido hacia $+\infty$ cerca de los bordes para evitar violar las restricciones).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P10
- **Página en examen:** p. 2
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 7 (*Multiplicadores de Lagrange y Condiciones de Optimalidad*), Sección 7.1.1 (*Interpretación geométrica*), ecuación (7.2), Figura 7.1 y Ejemplo 7.1, pp. 142–143 (PDF pp. 20–21); Capítulo 6, Ejemplo 6.4, p. 134 (PDF p. 12).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 142 (Sec. 7.1.1) se deduce $\nabla f(\mathbf{x}^*)=\lambda\nabla h(\mathbf{x}^*)$ (ec. 7.2) y se afirma: «Geométricamente, en el mínimo la curva de nivel de $f$ que pasa por $\mathbf{x}^*$ es tangente a la restricción» (y en la Fig. 7.1 / Ej. 7.1 también en el máximo).
- **Aclaración del auditor:** Dos precisiones respecto a los apuntes: (1) el examen usa $g$ para la restricción de igualdad ($\nabla f = \lambda \nabla g$), mientras que `Apuntes Tema 3.pdf` reserva $h(\mathbf{x})=0$ para igualdades y $g(\mathbf{x})\le 0$ para desigualdades (donde la condición es $-\nabla f = \mu\nabla g$ con $\mu\ge 0$ si es activa, p. 147); (2) la tangencia se refiere estrictamente a las curvas/superficies de nivel de $f$ y de $g$ (la superficie $g(\mathbf{x})=0$ es una curva de nivel de $g$), y ocurre en todo punto estacionario restringido (mínimos, máximos o sillas), no únicamente en mínimos óptimos (p. 143, 154).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** los gradientes son paralelos/proporcionales ($\nabla f = \lambda\nabla g$), no iguales (salvo el caso particular $\lambda=1$).
- b) **Incorrecta:** la igualdad de primer orden no caracteriza puntos de inflexión.
- c) **Correcta:** recoge literalmente la interpretación geométrica de tangencia entre curvas de nivel de la p. 142.
- d) **Incorrecta:** precisamente si la restricción está actuando ($\lambda\ne 0$), condiciona la posición del óptimo frente al problema sin restricciones.

**Ambigüedades, erratas o supuestos no especificados:** Cambio de letra $g$ en lugar de $h$ respecto a la notación de los apuntes y alusión genérica al «punto óptimo» aunque la condición es necesaria de primer orden.

---

## P11
- **Página en examen:** pp. 2–3
- **Estado de verificación:** `REQUIERE_REVISION`
- **Respuesta propuesta:** `Pendiente (no incorporar como corregible)`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3, ecuación (10.5) y Algoritmo 29, p. 214 (PDF p. 92); Notas y referencias, p. 222 (PDF p. 100).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En `Apuntes Tema 3.pdf` (ec. 10.5, p. 214), el problema de barrera se formula como
  $$\min_{\mathbf{x}}\; f(\mathbf{x}) + \frac{1}{\rho}\, p_{\text{barrier}}(\mathbf{x}),$$
  donde $\rho > 0$ **se va incrementando** ($\rho \leftarrow \gamma\rho$ en el Algoritmo 29). «Para valores pequeños de $\rho$, la barrera mantiene la solución alejada de la frontera; al aumentar $\rho$, su influencia disminuye en el interior y la solución se acerca a la del problema original» (p. 214). En la p. 222 se menciona que los métodos de barrera sufrieron históricamente «problemas de mal condicionamiento».
- **Aclaración del auditor (conflicto de convención):** Existen dos convenciones estándar en la literatura:
  1. **Convención de `Apuntes Tema 3.pdf` ($f + \frac{1}{\rho}p_{\text{barrier}}$, con $\rho$ creciente):** si $\rho \to 0^+$, el peso $\frac{1}{\rho} \to +\infty$, por lo que el término de barrera domina por completo sobre $f(\mathbf{x})$ (empuja hacia el centro analítico de la región factible). Bajo esta convención literal de los apuntes, la opción **c.** (*«La función objetivo deja de ser relevante»*) está directamente justificada.
  2. **Convención inversa ($f + \rho\, p_{\text{barrier}}$, con $\rho$ decreciente hacia $0^+$):** esta es la convención que el propio redactor del examen usa expresamente en `P14` (*«reducir excesivamente el parámetro de barrera ($\rho$) en las últimas iteraciones»*) y en `P41` (*«cuando el parámetro de barrera ($\rho$) disminuye progresivamente hacia cero»*). Bajo esta convención inversa, cuando $\rho$ se hace extremadamente pequeño, la trayectoria se pega a la frontera de la región factible y aparecen problemas de mal condicionamiento numérico e inestabilidad, lo que justifica la opción **d.** (*«El algoritmo puede generar errores numéricos y volverse inestable»*).
- Debido a que el enunciado no especifica la fórmula usada ($1/\rho$ frente a $\rho$), **no es posible determinar de forma unívoca** si la clave pretendida es `c` (coherente con los apuntes nuevos) o `d` (coherente con la convención usada en `P14` y `P41`).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** ni un $\frac{1}{\rho}$ enorme ni un $\rho$ diminuto aceleran de forma fiable la convergencia; o bien impiden acercarse al óptimo en la frontera, o bien mal condicionan el sistema.
- b) **Incorrecta:** bajo la convención de los apuntes, $\rho$ pequeño aleja la solución de la *frontera* hacia el interior de la región factible (nunca fuera de la región factible, p. 214); bajo la convención inversa, acerca a la frontera sin salir de ella.
- c) **Candidata bajo la convención de `Apuntes Tema 3.pdf` (ec. 10.5):** con $\frac{1}{\rho}\to\infty$, la barrera domina y el peso relativo de $f(\mathbf{x})$ se vuelve despreciable.
- d) **Candidata bajo la convención inversa del propio examen (`P14`, `P41`):** con $\rho\to 0^+$ en $f+\rho\,p_{\text{barrier}}$, acercarse demasiado a la frontera provoca mal condicionamiento e inestabilidad numérica (p. 222).

**Ambigüedades, erratas o supuestos no especificados:** Contradicción directa de notación del parámetro $\rho$ entre `Apuntes Tema 3.pdf` (peso $1/\rho$, $\rho$ crece) y otras preguntas del mismo examen (`P14`, `P41`, donde $\rho$ disminuye en las últimas iteraciones). **No incorporar como pregunta corregible.**

---

## P12
- **Página en examen:** p. 3
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.2 (*Forma canónica y pivoteo*), p. 168 (PDF p. 46); Algoritmo 25, p. 169 (PDF p. 47); Ejemplo 8.4, p. 170 (PDF p. 48).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 168 se establece literalmente para problemas de minimización en forma de igualdad: «Si todos los costes reducidos son no negativos, $c_j \ge 0$, ninguna variable puede mejorar la función objetivo y la solución actual es óptima». El bucle `while ∃ c_j < 0` del Algoritmo 25 (p. 169) se detiene precisamente cuando todos los costes reducidos cumplen $c_j \ge 0$.
- **Aclaración del auditor:** El criterio de optimalidad para minimización en el temario exige que todos los costes reducidos $c_j$ (los coeficientes de las variables en la fila de la función objetivo) sean mayores o iguales a cero ($c_j \ge 0$, excluyendo la celda derecha $-z$, que puede ser negativa cuando el mínimo $z^* > 0$, como en el Ejemplo 8.5, p. 173). La opción `a.` ($\le 0$) **no es una segunda respuesta correcta**: contradice la convención del Algoritmo 25 y solo aparece en formulaciones externas con signo opuesto ($z - \sum c_j x_j = 0$) o en maximización directa.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** no es válida en `Apuntes Tema 3.pdf`; corresponde a formulaciones bibliográficas externas con signo invertido en la fila objetivo o a problemas de maximización directa, opuestas al criterio de minimización $c_j \ge 0$ de la p. 168.
- b) **Incorrecta:** las variables de holgura pueden permanecer en la base con valor positivo en el óptimo si la restricción correspondiente no es activa (p. ej., $s_2=1$ en Ejercicio 8.4, p. 182).
- c) **Incorrecta:** los coeficientes del cuerpo de la tabla Simplex ($\mathbf{A}_{\mathcal{B}}^{-1}\mathbf{A}$) pueden ser negativos o nulos en el óptimo (véase tabla final de p. 170: $-1/15$, $-1/6$, $0$).
- d) **Correcta:** refleja exactamente el criterio de optimalidad de costes reducidos no negativos ($c_j \ge 0$) para minimización en la p. 168.

**Ambigüedades, erratas o supuestos no especificados:** Sujeta a la convención de tabla de los apuntes (minimización con costes reducidos $+c_j$) y referida a los coeficientes de las variables (no al término independiente $-z$). Se confirma `d` como respuesta única y se descarta expresamente `a` como segunda alternativa.

---

## P13
- **Página en examen:** p. 3
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.6.1 y Sección 8.6.3 (*Regresión lineal con normas $L_1$ y $L_\infty$*), ecuación (8.7), pp. 175–177 (PDF pp. 53–55).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la Sec. 8.6.3 (p. 176), al formular la regresión lineal $L_1$ como programación lineal, el vector de incógnitas es $(a, b, s_1, \dots, s_N)^\top$, la función objetivo es $\min_{a,b,\mathbf{s}} \sum_{i=1}^N s_i$ y el vector de costes es $\mathbf{f}=(0, 0, 1, \dots, 1)^\top$, sujeto a $ax_i + b - y_i \le s_i$ y $-ax_i - b + y_i \le s_i$.
- **Aclaración del auditor:** En rigor, el problema de programación lineal optimiza *conjuntamente* las variables del modelo $(a,b)$ y las variables auxiliares $(s_1,\dots,s_N)$ (las restricciones acoplan unas con otras). La opción `d.` se refiere específicamente a las variables que aparecen con coeficiente no nulo en la función objetivo linealizada ($\sum s_i$), por lo que resulta la única opción defendible frente a los distractores.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** omite el término independiente $b$ (o parámetros del modelo polinómico/N-dimensional) y las variables auxiliares $s_i$ que constituyen la función objetivo del PL.
- b) **Incorrecta:** la correlación no forma parte de las variables de decisión del PL en regresión $L_1$.
- c) **Incorrecta:** minimizar la suma de residuos al cuadrado corresponde a la norma $L_2$ (mínimos cuadrados), no a $L_1$ (p. 175).
- d) **Correcta:** en la formulación PL (8.7), la función objetivo minimiza la suma de las variables auxiliares $s_i$ que acotan los errores absolutos (pp. 175–177).

**Ambigüedades, erratas o supuestos no especificados:** Redacción ligeramente imprecisa al decir «qué variables se optimizan» cuando $(a,b)$ también son variables de decisión del PL aunque con coste cero en $\mathbf{f}$.

---

## P14
- **Página en examen:** p. 3
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3, ecuación (10.5) y Algoritmo 29, p. 214 (PDF p. 92); Ejemplo 10.4, p. 215 (PDF p. 93); Notas y referencias, p. 222 (PDF p. 100).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la ec. (10.5) y el Algoritmo 29 (p. 214), el término de barrera se multiplica por $1/\rho$: $\min_{\mathbf{x}} f(\mathbf{x}) + \frac{1}{\rho}\,p_{\text{barrier}}(\mathbf{x})$, donde el parámetro $\rho > 0$ aumenta en cada iteración ($\rho \leftarrow \gamma\rho$). El texto establece expresamente: «Para valores pequeños de $\rho$, la barrera mantiene la solución alejada de la frontera; al aumentar $\rho$, su influencia disminuye en el interior y la solución se acerca a la del problema original». En el Ejemplo 10.4 (p. 215) se verifica analíticamente que la convergencia al óptimo $x^* = 0$ en la frontera ocurre cuando $\rho \to \infty$ (peso $1/\rho \to 0^+$).
- **Aclaración del auditor y corrección definitiva:** Bajo la convención oficial $1/\rho$ de `Apuntes Tema 3.pdf`, al disminuir $\rho$ aumenta $1/\rho$ y la barrera pasa a dominar la función objetivo (`a.`), mientras que al aumentar $\rho$ disminuye $1/\rho$. *Nota histórica de revisión:* en versiones preliminares de este análisis se había propuesto `c.` interpretando la cláusula «en las últimas iteraciones» como indicio de una parametrización externa invertida $f(\mathbf{x}) + \mu\,p_{\text{barrier}}(\mathbf{x})$ con $\mu \to 0^+$. En la consolidación definitiva se adopta de forma prioritaria e inequívoca la convención $1/\rho$ de los apuntes del profesor (`a.`), evitando confundirla con otras formulaciones de barrera que multiplican directamente por el parámetro.

**Análisis de las cuatro opciones:**
- a) **Correcta:** bajo la formulación de `Apuntes Tema 3.pdf` (ec. 10.5, p. 214), la influencia de la barrera es proporcional a $1/\rho$; al reducir excesivamente $\rho$, el factor $1/\rho$ crece y el término de barrera pasa a dominar sobre $f(\mathbf{x})$, alejando la solución de la frontera y del óptimo del problema original.
- b) **Incorrecta:** al acercarse a la frontera ($g_j(\mathbf{x})\to 0^-$), la barrera $-\log(-g_j)$ y sus derivadas $\propto 1/(-g_j)$ y $1/g_j^2$ crecen hacia infinito, no desaparecen (pp. 213–215).
- c) **Incorrecta (bajo la convención 1/ρ de los apuntes):** en la ec. (10.5) (p. 214), aproximarse a la frontera y sufrir mal condicionamiento numérico (p. 222) ocurre cuando $\rho$ **aumenta** excesivamente ($1/\rho \to 0^+$), no al reducir $\rho$. *(Históricamente se había valorado `c.` suponiendo una convención externa inversa $\rho_{\text{examen}} = 1/\rho_{\text{apuntes}} \to 0^+$, descartada en el cierre para alinear la clave con `Apuntes Tema 3.pdf`.)*
- d) **Incorrecta:** la región factible original del problema no cambia ni pierde convexidad por variar $\rho$.

**Ambigüedades, erratas o supuestos no especificados:** El enunciado incluye la expresión «en las últimas iteraciones», propia de parametrizaciones externas del tipo $f(\mathbf{x})+\mu\,p_{\text{barrier}}(\mathbf{x})$ con $\mu\to 0^+$, frente a la formulación $f(\mathbf{x})+\frac{1}{\rho}\,p_{\text{barrier}}(\mathbf{x})$ ($\rho\to\infty$) de `Apuntes Tema 3.pdf` (p. 214). Siguiendo estrictamente la convención $1/\rho$ del profesor, la clave definitiva se corrige de `c` a `a`, con advertencia previa visible en la aplicación.

---

## P15
- **Página en examen:** p. 3
- **Estado de verificación:** `REQUIERE_REVISION`
- **Respuesta propuesta:** `Pendiente (no incorporar como corregible)`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.5, p. 173 (PDF p. 51) y Notas, p. 186 (PDF p. 64); Capítulo 10, Sección 10.3, p. 214 (PDF p. 92), Sección 10.3.1, p. 216 (PDF p. 94), Ejemplo 10.4, p. 220 (PDF p. 98) y Notas, p. 222 (PDF p. 100).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:**
  - Sobre **punto de partida (`b.`)**: la p. 214 afirma expresamente que el método «necesita un punto inicial estrictamente factible, que a veces no es fácil de encontrar»; además, el Ejemplo 10.4 (p. 220) demuestra en un problema no convexo que «los métodos locales de este capítulo solo garantizan encontrar mínimos locales, y el resultado depende del punto inicial». Por tanto, `b.` **contradice los apuntes**.
  - Sobre **tamaño del problema (`c.`)**: en la p. 186 se indica que los métodos de punto interior «tienen complejidad polinómica y son competitivos con el Simplex en problemas grandes», y en la p. 216 que para PL «resuelven el problema en un número de iteraciones que crece de forma polinómica con su tamaño y, en la práctica, casi independiente de él (típicamente, entre 20 y 60 iteraciones)».
  - Sobre **rapidez de convergencia (`d.`)**: en la p. 173 se dice que en la práctica el Simplex «es muy rápido», y en la p. 222 se menciona que los métodos clásicos de barrera cayeron en desuso por mal condicionamiento hasta los métodos primal-dual modernos. No se establece en los apuntes que punto interior «converja más rápidamente» en general que otros métodos.
- **Aclaración del auditor:** Aunque `c.` es claramente la opción mejor respaldada por los apuntes nuevos y `b.` está refutada en pp. 214 y 220, en exámenes tipo test de estilo similar suele aparecer la tentación de marcar `a.` (*«Todas las otras opciones son correctas»*) bajo una lectura poco rigurosa de los métodos primal-dual infactibles (que no están desarrollados en los apuntes). Ante la contradicción textual de `b.` frente a `Apuntes Tema 3.pdf` y la falta de especificación en `d.` («más rápidamente» ¿respecto a qué método?), no se puede certificar sin clave oficial si el examen esperaba `c` o `a`.

**Análisis de las cuatro opciones:**
- a) **Cuestionable / contradicha por apuntes:** incluiría `b.`, que contradice pp. 214 y 220 de `Apuntes Tema 3.pdf`.
- b) **Contradicha por apuntes:** exigen punto inicial estrictamente factible (p. 214) y en problemas no convexos dependen del punto inicial (Ej. 10.4, p. 220).
- c) **Mejor respaldada por apuntes:** complejidad polinómica y número de iteraciones casi independiente del tamaño en PL (pp. 186, 216).
- d) **Ambigua:** cierta frente a métodos de primer orden o penalización con mal condicionamiento, pero incompleta sin especificar el método de comparación y el contexto (PL vs. PNL).

**Ambigüedades, erratas o supuestos no especificados:** Presencia de `«Todas las otras opciones son correctas»` combinada con una afirmación falsa según los apuntes (`b.`) y otra imprecisa (`d.`). **No incorporar como corregible.**

---

## P16
- **Página en examen:** pp. 3–4
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.2, p. 128 (PDF p. 6); Capítulo 9, Introducción, p. 187 (PDF p. 65) y Sección 9.1, p. 188 (PDF p. 66).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 187 se define: «Programación lineal entera mixta (PLEM): unas variables son enteras y otras, reales», bajo un objetivo y restricciones lineales (en la p. 128 también se define PEM en el bloque de programación lineal: «como la anterior, pero todas o algunas de las variables deben tomar valores enteros»). En la p. 188 se muestra el modelo mixto $\min \mathbf{c}^\top\mathbf{x}$ s.a. $\mathbf{Ax}=\mathbf{b}, \mathbf{x}\ge\mathbf{0}, \mathbf{x}_{\mathcal{D}}\in\mathbb{Z}^{|\mathcal{D}|}, \mathbf{x}_{\mathcal{C}}\in\mathbb{R}^{|\mathcal{C}|}$.
- **Aclaración del auditor:** En optimización general también existe la programación entera mixta no lineal (MINLP), pero tanto en la p. 128 como en la p. 187 de los apuntes el término aparece circunscrito al ámbito lineal.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** aunque un problema con variables enteras no puede resolverse directamente con descenso por gradiente, esa característica negativa no define qué significa «entera mixta».
- b) **Incorrecta:** no es un conjunto de métodos no lineales, sino una clase de problemas (y en los apuntes es lineal).
- c) **Incorrecta:** el adjetivo «mixta» alude a la mezcla de tipos de variables (enteras y continuas), no a mezclar métodos de resolución.
- d) **Correcta:** reproduce exactamente la definición de PLEM de las pp. 128 y 187–188.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante (se da por sobreentendido el contexto lineal de la asignatura).

---

## P17
- **Página en examen:** p. 4
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1, p. 208 (PDF p. 86) y Sección 10.1.2, p. 209 (PDF p. 87).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 208 se define que $p(\mathbf{x})$ «se anula en los puntos factibles y es positiva en los infactibles». En la p. 209 (tras el Algoritmo 27) se indica literalmente: «El bucle se puede detener también cuando la penalización es suficientemente pequeña, $p(\mathbf{x}) < \epsilon$, es decir, cuando el punto es factible con la precisión deseada».

**Análisis de las cuatro opciones:**
- a) **Correcta:** coincide casi palabra por palabra con el criterio $p(\mathbf{x}) < \epsilon$ de la p. 209.
- b) **Incorrecta:** los métodos basados en gradiente minimizan la función penalizada $f(\mathbf{x})+\rho p(\mathbf{x})$, no verifican la factibilidad por sí mismos.
- c) **Incorrecta:** el parámetro $\rho$ en los métodos de penalización *aumenta* ($\rho \leftarrow \gamma\rho \to \infty$), nunca converge a cero (p. 209).
- d) **Incorrecta:** el propósito del método de penalización es precisamente evitar resolver directamente el problema restringido original.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna (conviene recordar que en penalización cuadrática las soluciones intermedias son normalmente infactibles, por lo que $p(\mathbf{x})\approx 0$ indica factibilidad dentro de tolerancia $\epsilon$).

---

## P18
- **Página en examen:** p. 4
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.1, p. 160 (PDF p. 38); Sección 8.4.4, p. 171 (PDF p. 49); Sección 8.4.5, p. 173 (PDF p. 51).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la Sec. 8.1 (p. 160) la función objetivo representa «el beneficio a maximizar o el coste a minimizar». En la Sec. 8.4.4 (p. 171), en la Fase I, un mínimo igual a $0$ significa que el problema original es *factible* (y si es positivo, es infactible). En la Sec. 8.4.5 (p. 173), las soluciones múltiples se detectan por un coste reducido nulo en alguna no básica, y no por el valor de $z^*$.
- **Interpretación matemática:** Si la función objetivo de un problema de PL (ya en fase de optimización / Fase II) representa el beneficio neto o coste total, un valor óptimo $z^*=0$ significa que en la solución óptima ese objetivo neto es cero (no genera beneficio ni coste neto).
- **Aclaración del auditor:** El enunciado presenta dos omisiones importantes: (1) presupone que estamos en la **Fase II** (fase de optimización sobre el objetivo original) con interpretación económica de beneficio/coste; si estuviéramos en la **Fase I** (p. 171), un valor óptimo de $0$ en la suma de variables artificiales significa que el problema original tiene solución factible; (2) matemáticamente, que el beneficio neto sea cero podría darse también cuando ingresos y costes son positivos pero se compensan entre sí. Aun así, las opciones `b.`, `c.` y `d.` son todas matemáticamente falsas, por lo que `a.` es la única aceptable por descarte y sentido económico del tema.

**Análisis de las cuatro opciones:**
- a) **Correcta (bajo interpretación económica estándar en Fase II):** si $z^*$ mide beneficio o coste total, $z^*=0$ indica beneficio/coste neto nulo.
- b) **Incorrecta:** la existencia de múltiples soluciones óptimas se relaciona con costes reducidos nulos en variables no básicas (p. 173), no con que el valor óptimo sea cero.
- c) **Incorrecta:** la infactibilidad en Fase I ocurre cuando el mínimo de la suma de artificiales es *positivo* ($>0$), no cero (p. 171); en Fase II, si hay óptimo finito el problema es factible.
- d) **Incorrecta:** $\mathbf{x}=\mathbf{0}$ puede no ser solución o puede haber variables básicas positivas con objetivo nulo (p. ej. si sus costes son 0 o se cancelan).

**Ambigüedades, erratas o supuestos no especificados:** Presupone fase de optimización (no Fase I) e interpretación económica directa de la función objetivo.

---

## P19
- **Página en examen:** p. 4
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `b`, `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.6.1, p. 175 (PDF p. 53); Sección 8.4.6, p. 174 (PDF p. 52); Sección 8.6.3, pp. 176–177 (PDF pp. 54–55); Notas, p. 186 (PDF p. 64); Capítulo 10, Sección 10.3.1, p. 216 (PDF p. 94) y Sección 10.4, p. 218 (PDF p. 96).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 175 se dice explícitamente al transformar el problema de norma $L_1$: «Es un problema lineal que podemos resolver con el método Simplex»; en la p. 186 se cita la variante especializada de Barrodale y Roberts y en la p. 218 se vuelve a asociar al método Simplex. A su vez, en la Sec. 8.6.3 (pp. 176–177) la regresión $L_1$ se formula expresamente «Para resolverlo con `linprog`» (Ejemplo 8.6), y la Sec. 8.4.6 (p. 174) indica que `linprog` «por defecto, utiliza un método de punto interior o un método dual Simplex», además de destacarse en pp. 186 y 216 la competitividad de punto interior en programación lineal.
- **Aclaración del auditor (respuesta múltiple):** Dado que el enunciado pregunta qué método se utiliza comúnmente para resolver problemas de regresión $L_1$ **formulados como programación lineal**, tanto `b.` (*Método Simplex*) como `d.` (*Método de Punto Interior*) son algoritmos estándar válidos para resolver PL y cuentan con respaldo directo en el temario. *Nota histórica:* inicialmente se había asignado únicamente la clave `b`; en la consolidación definitiva `P19` se configura como **pregunta de respuesta múltiple** que exige marcar exactamente ambas (`b` y `d`).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** las variables $(a, b, s_1, \dots, s_N)$ de la regresión $L_1$ son continuas (reales), no enteras (pp. 176–177).
- b) **Correcta:** asociación explícita en `Apuntes Tema 3.pdf` (pp. 175, 186 y 218) como método clásico para la formulación PL de $L_1$.
- c) **Incorrecta:** las normas $L_1$ y $L_\infty$ «no son diferenciables», por lo que no se resuelven directamente con Lagrange clásico (p. 175).
- d) **Correcta:** algoritmo moderno estándar para programación lineal (pp. 186, 216) y opción por defecto junto a dual Simplex en `linprog` (p. 174), herramienta con la que el curso resuelve la regresión $L_1$ (pp. 176–177).

**Ambigüedades, erratas o supuestos no especificados:** Pregunta de respuesta múltiple en el banco oficial: requiere seleccionar **simultáneamente** `b` (Simplex) y `d` (Punto Interior); marcar solo una de las dos se evalúa como incorrecto.

---

## P20
- **Página en examen:** p. 4
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.4.2 (*Sustitución directa*), pp. 132–135 (PDF pp. 10–13).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En las pp. 134–135 se enumeran tres limitaciones de la sustitución directa: (1) «No siempre es posible despejar una variable de forma explícita (por ejemplo, de $x_1 e^{x_2} + x_2^3 x_1 = 1$)»; (2) «Al despejar pueden aparecer varias ramas»; (3) «No sirve, directamente, para restricciones de desigualdad».

**Análisis de las cuatro opciones:**
- a) **Correcta:** refleja la primera limitación explícita de la p. 134 (cuando las restricciones involucran las variables en formas complejas que impiden un despeje explícito o único).
- b) **Incorrecta:** los apuntes muestran en el Ejemplo 6.4 (pp. 133–134) cómo se aplica a una restricción no lineal y a una función objetivo no lineal (Ej. 6.3–6.4).
- c) **Incorrecta:** solo elimina las restricciones de igualdad de las que se logra despejar explícitamente una variable; no elimina automáticamente desigualdades ni todas las restricciones.
- d) **Incorrecta:** cada sustitución de una variable despejada *reduce* en uno la dimensión del problema ($n \to n-1$, p. 132), no la aumenta.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P21
- **Página en examen:** p. 4
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.3 (*Variables libres*), p. 164 (PDF p. 42) y Sección 8.6.1–8.6.3, pp. 175–176 (PDF pp. 53–54).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En `Apuntes Tema 3.pdf` (Sec. 8.6.1, ec. 8.7, p. 175), la linealización del valor absoluto $|r_i|$ se realiza introduciendo **una sola** variable auxiliar $s_i$ por residuo con dos restricciones $r_i \le s_i$ y $-r_i \le s_i$ (y minimizando $\sum s_i$). En la Sec. 8.3 (p. 164) se introduce la descomposición de una variable libre en dos no negativas como diferencia: $x = x^+ - x^-$ con $x^+, x^- \ge 0$.
- **Interpretación matemática:** En la formulación estándar alternativa del PL de norma $L_1$ (a la que alude el examen), cada residuo libre $r_i = ax_i + b - y_i$ se descompone en dos variables no negativas $r_i^+, r_i^- \ge 0$ mediante $r_i = r_i^+ - r_i^-$, y en el objetivo se minimiza $\sum_{i=1}^N (r_i^+ + r_i^-)$ (ya que en el óptimo al menos una de las dos es cero y su suma coincide con $|r_i|$).
- **Aclaración del auditor (tres anomalías importantes):**
  1. **Defecto de edición en PDF:** la opción `c.` está **truncada a mitad de frase** en `Parcial_2oh.pdf` (`c.Para sustituir los coeficientes de regresión por variables en`). Aun así, lo visible ya es falso (las auxiliares no sustituyen a los coeficientes de regresión $a,b$).
  2. **Diferencia metodológica frente a los apuntes nuevos:** `Apuntes Tema 3.pdf` linealiza $|r_i|$ con **una** variable $s_i$ (p. 175), no con dos variables $r_i^+, r_i^-$ por residuo.
  3. **Imprecisión matemática en `a.`:** `a.` afirma que se transforma «el valor absoluto del residuo [...] mediante la diferencia entre ambas variables»; en rigor, la *diferencia* $r_i^+ - r_i^-$ representa el *residuo con signo* $r_i$ (en la restricción de igualdad), mientras que el *valor absoluto* $|r_i|$ en el objetivo se representa mediante la *suma* $r_i^+ + r_i^-$. Pese a esa imprecisión y a los defectos señalados, `a.` es claramente la intención correcta y `b.`, `c.` y `d.` son falsas.

**Análisis de las cuatro opciones:**
- a) **Correcta (con observaciones de formulación y rigor):** describe la descomposición de cada residuo en parte positiva y negativa no negativas (aunque en la formulación de dos variables $|r_i| = r_i^+ + r_i^-$ y $r_i = r_i^+ - r_i^-$, y los apuntes usan una única variable $s_i$).
- b) **Incorrecta:** los residuos pueden ser positivos o negativos (por encima o por debajo de la recta), no se fuerzan a positivos ni eso evitaría los atípicos.
- c) **Incorrecta y truncada en el original:** la frase queda cortada tras «en», y además las auxiliares representan los residuos, no los coeficientes de regresión.
- d) **Incorrecta:** la regresión $L_1$ minimiza únicamente la suma de errores absolutos, no los errores cuadráticos.

**Ambigüedades, erratas o supuestos no especificados:** Opción `c.` [truncada en el original] en el PDF; la técnica de dos variables por residuo no coincide con la usada en Sec. 8.6.1 de `Apuntes Tema 3.pdf` (que usa una sola $s_i$); imprecisión entre «diferencia» ($r_i$) y «suma» ($|r_i|$) en `a.`. Decisión aprobada: se excluye del banco corregible sin reconstruir la opción `c.`.

---

## P22
- **Página en examen:** p. 5
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.3 (*Forma de igualdad*, ec. 8.3), p. 164 (PDF p. 42); Sección 8.4, p. 166 (PDF p. 44); Sección 8.4.4 (*Fase de inicio*), p. 171 (PDF p. 49).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 164 se define la *forma de igualdad* (ec. 8.3): $\min_{\mathbf{x}} \mathbf{c}^\top \mathbf{x}$ sujeto a $\mathbf{Ax} = \mathbf{b}, \mathbf{x} \ge \mathbf{0}$, y se añade: «Es la forma que utiliza el método Simplex» (repetido en la p. 166). En la Sec. 8.4.4 (p. 171) se indica que cuando el problema no dispone de una base factible evidente —por ejemplo, en restricciones de igualdad sin variables de holgura que formen base identidad— es necesario introducir variables artificiales y resolver una **Fase de inicio** (tras asegurar $\mathbf{b}\ge\mathbf{0}$).
- **Aclaración del auditor:** La expresión «sin modificaciones» en `b.` solo resulta coherente respecto al tipo de objetivo (minimización) y forma de restricciones (igualdades) de la ec. (8.3) (sin convertir a maximización ni introducir holguras). En ningún caso significa que *cualquier* problema con igualdades pueda ejecutarse directamente sin preparación: además de la linealidad y de $\mathbf{x},\mathbf{b}\ge\mathbf{0}$, **es necesario disponer de una base factible inicial**; si no se dispone de ella, puede ser necesario introducir variables artificiales y utilizar una fase de inicio (Sec. 8.4.4, p. 171). Aun con esa simplificación, `a.`, `c.` y `d.` son claramente falsas en el temario.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** el algoritmo Simplex presentado en los apuntes minimiza (p. 164, 168); un problema de minimización no se convierte a maximización.
- b) **Correcta (bajo las hipótesis de ec. 8.3 y base factible inicial):** la forma estándar del Simplex en los apuntes ya minimiza sobre igualdades $\mathbf{Ax}=\mathbf{b}$ sin invertir el objetivo ni añadir holguras, siempre que se trate de un PL con $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y una base factible inicial disponible (si falta, puede requerir variables artificiales y Fase I, p. 171).
- c) **Incorrecta:** las variables de holgura convierten *desigualdades* en *igualdades*, no al revés (p. 164).
- d) **Incorrecta:** no se agrega ninguna restricción artificial de cota inferior al problema.

**Ambigüedades, erratas o supuestos no especificados:** «Sin modificaciones» omite la linealidad, la no negatividad de variables/lados derechos y el requisito de disponer de una base factible inicial (si falta, puede ser necesario introducir variables artificiales y usar una fase de inicio, Sec. 8.4.4, p. 171). Se mantiene la clave `b` con advertencia previa visible.

---

## P23
- **Página en examen:** p. 5
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.2, p. 128 (PDF p. 6); Capítulo 8, Sección 8.2 (*Propiedades geométricas*), Teorema 8.1 y Figura 8.2, pp. 161–162 (PDF pp. 39–40).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** El Teorema 8.1 (*Teorema fundamental de la programación lineal*, p. 162) enuncia: «Si un problema de programación lineal tiene solución óptima y su región factible tiene al menos un vértice, entonces existe un vértice de la región factible que es solución óptima». Asimismo, en la p. 128 se dice: «La región factible es un poliedro convexo, y el mínimo, si existe, se alcanza en uno de sus vértices».
- **Aclaración del auditor:** En la opción `b.`, la palabra «siempre» requiere dos matices señalados en la propia p. 162 (Figura 8.2): (1) el problema debe tener solución óptima (si es infactible o no acotado no existe óptimo) y vértice (en forma estándar/igualdad $\mathbf{x}\ge\mathbf{0}$ siempre hay vértices si es factible, pero en variables libres una banda entre dos rectas paralelas no tiene vértices); (2) si hay *infinitas soluciones* a lo largo de una arista o cara (Fig. 8.2), *existe* un punto extremo óptimo, aunque los puntos interiores de esa arista también son óptimos (no *todas* las soluciones óptimas son vértices, pero siempre hay al menos una en un vértice).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** la región factible de un PL es intersección de semiespacios/hiperplanos, por lo que es *siempre* un poliedro convexo (p. 161), nunca cóncavo.
- b) **Correcta (con la salvedad de existencia de óptimo/vértice y de óptimos múltiples en aristas):** recoge el Teorema 8.1 (p. 162).
- c) **Incorrecta:** los métodos de punto interior resuelven programación lineal en tiempo polinómico (pp. 173, 216, 218).
- d) **Incorrecta:** por definición, en PL la función objetivo y todas las restricciones son lineales (p. 160).

**Ambigüedades, erratas o supuestos no especificados:** El adverbio «siempre» en `b.` omite las hipótesis del Teorema 8.1 (existencia de solución y de vértice, y existencia de soluciones no extremas cuando hay empate en una arista/cara).

---

## P24
- **Página en examen:** p. 5
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.4 (*Fase de inicio*), ecuación (8.6) y Ejemplo 8.5, pp. 171–172 (PDF pp. 49–50).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 171 se explica que cuando la matriz $\mathbf{A}$ no contiene la identidad (igualdades o restricciones $\ge$), se introducen variables artificiales $\mathbf{y}\ge\mathbf{0}$ y se plantea el problema auxiliar $\min \sum y_i$ s.a. $\mathbf{Ax}+\mathbf{y}=\mathbf{b}, \mathbf{x}\ge\mathbf{0}, \mathbf{y}\ge\mathbf{0}$ (con $\mathbf{b}\ge\mathbf{0}$). «Este problema tiene un vértice inicial evidente, $\mathbf{x}=\mathbf{0}, \mathbf{y}=\mathbf{b}$, y lo resolvemos con la fase de optimización». Si el mínimo es 0 ($\mathbf{y}=\mathbf{0}$), se obtiene un vértice inicial factible del problema original.

**Análisis de las cuatro opciones:**
- a) **Correcta:** describe exactamente el propósito de las variables artificiales en la Sec. 8.4.4 (pp. 171–172).
- b) **Incorrecta:** la suma de variables artificiales mide la violación de las igualdades respecto a $\mathbf{b}$ desde $\mathbf{x}=\mathbf{0}$, no la distancia al óptimo del problema original.
- c) **Incorrecta:** no es una penalización continua en el problema original, sino una fase auxiliar para hallar una base factible inicial (y también aparece cuando hay restricciones $\ge$, p. 171, 180).
- d) **Incorrecta:** todas las variables artificiales deben cumplir $\mathbf{y}\ge\mathbf{0}$ (ec. 8.6, p. 171).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P25
- **Página en examen:** p. 5
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.3 (*Métodos de ramificación y acotación*), pp. 190–191 (PDF pp. 68–69), Algoritmo 26.

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 190 se establece: «Si esta cota no mejora la mejor solución entera encontrada hasta el momento (la solución incumbente), el subproblema se descarta sin explorarlo, junto con todos los subproblemas que se generarían a partir de él». En el Algoritmo 26 (p. 191, minimización), solo se añade o actualiza si `y < y_best` (líneas 8, 15 y 20); si es igual (`y == y_best`), no mejora estrictamente y se poda.
- **Aclaración del auditor:** El enunciado habla de «límite inferior de un nodo» igual al «límite superior conocido», lo que presupone un problema de **minimización** (donde la relajación lineal da una cota inferior del subproblema y la incumbente da una cota superior global) y que basta encontrar *una* solución óptima (si se quisieran hallar *todas* las soluciones óptimas empatadas, no podría podarse en caso de igualdad).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** si la cota no mejora estrictamente la mejor solución entera ya conocida, ramificar no puede producir un valor estrictamente mejor, por lo que no se divide.
- b) **Incorrecta:** nunca se altera la función objetivo durante el árbol.
- c) **Correcta:** corresponde directamente al paso 3 del procedimiento de acotación (p. 190) y a las condiciones estrictas del Algoritmo 26 (p. 191).
- d) **Incorrecta:** en la estrategia estándar orientada a encontrar un óptimo, el nodo igualado a la incumbente se poda (no hace falta explorarlo porque ya conocemos una solución entera con ese mismo valor).

**Ambigüedades, erratas o supuestos no especificados:** Presupone problema de minimización y búsqueda de un óptimo (no enumeración de todos los óptimos alternativos).

---

## P26
- **Página en examen:** p. 5
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.1, p. 166 (PDF p. 44); Sección 8.4.4, p. 171 (PDF p. 49).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 166 se define literalmente: «Fase de inicio: encontrar un primer vértice (una solución básica factible)». Y en la p. 171 se desarrolla cómo hallar ese primer vértice (o concluir que el problema original es infactible si el mínimo auxiliar es positivo).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** la fase de inicio trabaja con un PL auxiliar en forma de igualdad ($\mathbf{Ax}+\mathbf{y}=\mathbf{b}, \mathbf{x},\mathbf{y}\ge\mathbf{0}$), sigue teniendo restricciones.
- b) **Correcta:** definición literal de la p. 166.
- c) **Incorrecta:** alcanzar la solución óptima del problema original es el objetivo de la *fase de optimización* (Fase II, p. 167, 172).
- d) **Incorrecta:** lejos de reducir el problema, introduce variables artificiales adicionales para construir la base inicial (p. 171).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P27
- **Página en examen:** p. 5
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Ejercicio propuesto 6.7, p. 138 (PDF p. 16); Sección 6.4.1, p. 130 (PDF p. 8).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En el Ejercicio propuesto 6.7 (p. 138) aparece literalmente la transformación: «Demuestra que la transformación $x = a + (b-a)\sin^2(\hat{x})$ elimina la restricción $a \le x \le b$».
- **Interpretación matemática:** Como $0 \le \sin^2(z) \le 1$ para todo $z\in\mathbb{R}$, cuando $\sin^2(z)=0$ se obtiene $x=a$, y cuando $\sin^2(z)=1$ se obtiene $x=b$; para valores intermedios $x$ recorre todo $[a,b]$ (suponiendo $a\le b$).
- **Aclaración del auditor:** En la captura del PDF, la opción `d.` imprime `sin2(z)` sin superíndice (debe leerse $\sin^2(z)$) y la opción `b.` imprime `e(-z)` sin superíndice (debe leerse $e^{-z}$).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** para $z\in\mathbb{R}$, $a+b\sin(z)$ toma valores en $[a-|b|, a+|b|]$, que en general no coincide con $[a,b]$ (p. ej. si $a=1, b=3$, varía en $[-2, 4]$).
- b) **Incorrecta:** $x=\frac{a+b}{1+e^{-z}}$ no es trigonométrica, su imagen es $(0, a+b)$ en lugar de $[a,b]$, y no alcanza los extremos.
- c) **Incorrecta:** como $\sin(z)\in[-1,1]$, $a+(b-a)\sin(z)$ varía en $[2a-b, b]$, saliéndose por debajo de $a$ (p. ej. si $a=1, b=3$, llega a $-1$).
- d) **Correcta:** coincide exactamente con la transformación trigonométrica del Ejercicio 6.7 (p. 138), con la errata tipográfica `sin2(z)` por $\sin^2(z)$.

**Ambigüedades, erratas o supuestos no especificados:** Errata tipográfica menor en `sin2(z)` y `e(-z)` por falta de superíndices; presupone $a \le b$.

---

## P28
- **Página en examen:** p. 6
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1.2–10.1.3 y Ejemplo 10.2, pp. 209–210 (PDF pp. 87–88).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En el Ejemplo 10.2 (p. 210, restricción de igualdad $x_1^2+x_2^2-2=0$) se comprueba que para $\rho=1, 10, 100$, la solución está fuera de la circunferencia a distancia proporcional a $1/\rho$: «En el mínimo de $F$, $\nabla f + 2\rho h \nabla h = \mathbf{0}$». En la Sec. 10.1.3 (p. 210) se explica el motivo general: «La penalización cuadrática necesita $\rho\to\infty$ para encontrar la solución exacta, porque cerca de la frontera la penalización crece muy despacio (es cuadrática en la violación) y siempre compensa violar un poco la restricción para disminuir $f$».

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** la ecuación (10.2) (p. 208) incluye expresamente el término $\sum_{i=1}^\ell h_i(\mathbf{x})^2$ para las restricciones de igualdad.
- b) **Correcta:** explica exactamente el compromiso entre la disminución de $f$ y el término cuadrático $\rho h^2$ para $\rho$ finito ($\nabla f + 2\rho h \nabla h = \mathbf{0}$ con $h\ne 0$ cuando $\lambda^* \ne 0$).
- c) **Incorrecta:** $\rho > 0$ aumenta hacia $+\infty$ (Algoritmo 27, p. 209); nunca se hace negativo.
- d) **Incorrecta:** también pueden resolverse mediante sustitución directa (Cap. 6), penalización exacta $L_1$ (p. 210–211) o Lagrangiano aumentado (Sec. 10.2, p. 211).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna (técnicamente, si la restricción fuera inactiva o tuviera multiplicador nulo $\lambda^*=0$, podría satisfacerse con $\rho$ finito; la pregunta dice «puede no garantizar», lo que es completamente exacto).

---

## P29
- **Página en examen:** p. 6
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.3 (*Métodos de ramificación y acotación*), pp. 189–191 (PDF pp. 67–69), Algoritmo 26.

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 189 se afirma que ramificación y acotación realiza una «enumeración implícita» y en la p. 190 que al ramificar «ninguna solución entera se pierde» y solo se descartan ramas cuando la relajación es infactible o no puede mejorar la solución entera incumbente ya hallada.
- **Interpretación matemática:** Si no se ha encontrado ninguna solución entera factible antes de que la cola quede vacía (por haberse descartado todas las ramas al resultar infactibles sus relajaciones), al no haberse perdido ninguna solución entera posible en las particiones ni haberse podado por cota (pues $y_{\text{best}}=\infty$ o $-\infty$), se concluye que el problema entero es infactible (no tiene solución).
- **Aclaración del auditor:** Dos matices importantes: (1) presupone que el árbol termina en un número finito de nodos (si la región continua es no acotada con infinitos valores fraccionarios sin solución entera, podría no terminar); (2) como ya se documentó en la auditoría anterior del repositorio sobre la versión previa de los apuntes, en el pseudocódigo literal del Algoritmo 26 (p. 191 de `Apuntes Tema 3.pdf`), la línea 3 inicializa `x_best ← x` (la solución de la relajación lineal, que puede ser fraccionaria) y falta una comprobación final para informar «sin solución entera» cuando no se actualizó `x_best`. Conceptualmente, sin embargo, la respuesta correcta del método es `d.`.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** los nodos descartados lo fueron por infactibilidad (o por tener peor cota que una incumbente entera ya encontrada, lo que aquí no ocurre); nunca se reexploran nodos podados correctamente.
- b) **Incorrecta:** el algoritmo no modifica las restricciones originales del problema para volverlo factible.
- c) **Incorrecta:** ramificación y acotación es un método exacto determinista que no depende de un punto inicial aleatorio.
- d) **Correcta:** si tras agotar todas las ramas sin pérdida de puntos enteros no existe ninguna solución entera factible, el problema es infactible (no tiene solución).

**Ambigüedades, erratas o supuestos no especificados:** Presupone terminación finita; el Algoritmo 26 impreso en la p. 191 no maneja explícitamente la devolución del estado «infactible» al inicializar `x_best ← x`.

---

## P30
- **Página en examen:** p. 6
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Introducción, p. 207 (PDF p. 85); Sección 10.1.2–10.1.3, pp. 209–211 (PDF pp. 87–89).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 209 se explica que un valor muy grande de $\rho$ produce «paredes muy abruptas en la frontera de la región, y el problema estaría muy mal condicionado: los métodos de descenso avanzarían muy despacio y los de Newton tendrían Hessianas casi singulares», por lo que en su lugar se utiliza una secuencia creciente de $\rho$ (Algoritmo 27); por otro lado, para $\rho$ pequeño la solución tiene un error de infactibilidad de orden $1/\rho$ (p. 210). En la p. 207 se señala que el Lagrangiano aumentado se introduce precisamente «para evitar los problemas numéricos de las penalizaciones grandes».

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** se aplican precisamente a problemas *no lineales* (Cuadro 6.1 p. 129, Sec. 10.4 p. 218).
- b) **Correcta:** refleja el compromiso crítico entre infactibilidad ($\rho$ pequeño) y mal condicionamiento numérico ($\rho$ grande) documentado en las pp. 207, 209–210.
- c) **Incorrecta:** la ecuación (10.2) (p. 208) maneja explícitamente tanto desigualdades como igualdades ($h_i(\mathbf{x})^2$).
- d) **Incorrecta:** no son métodos combinatorios de enumeración exponencial; resuelven una secuencia de optimizaciones continuas sin restricciones.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P31
- **Página en examen:** p. 6
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.3, p. 129 (PDF p. 7); Capítulo 10, Introducción, p. 207 (PDF p. 85), Sección 10.1, p. 208 (PDF p. 86) y Sección 10.4, p. 218 (PDF p. 96).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 218 (Sec. 10.4) se define literalmente: «Penalización y Lagrangiano aumentado: problemas no lineales con variables reales. Transforman el problema en una secuencia de problemas sin restricciones que se resuelven con otro método de minimización». En la p. 208 se formula el problema sin restricciones $\min_{\mathbf{x}} f(\mathbf{x}) + \rho p(\mathbf{x})$.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** no se agregan variables auxiliares de decisión; se modifica la función objetivo sobre las mismas variables $\mathbf{x}$.
- b) **Incorrecta:** funcionan también en problemas convexos (véase Ejemplo 10.1 y Figura 10.1, pp. 209, 211).
- c) **Correcta:** definición literal de las pp. 129, 207–208 y 218 (con la aclaración menor de que en la práctica se resuelve una secuencia de problemas sin restricciones para valores crecientes de $\rho$).
- d) **Incorrecta:** mantiene exactamente el mismo vector de variables $\mathbf{x}\in\mathbb{R}^n$.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante («uno sin restricciones» resume la familia frente a «secuencia de problemas sin restricciones»).

---

## P32
- **Página en examen:** p. 6
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 7, Introducción y Sección 7.1, pp. 141–145 (PDF pp. 19–23), Ejemplo 7.1, p. 143.

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 141 se afirma: «En este capítulo estudiamos primero el caso de restricciones de igualdad [...]». En el Ejemplo 7.1 (p. 143) se comprueba que «la condición (7.2) la cumplen tanto los mínimos como los máximos». En la Sec. 7.1.2 y 7.1.5 (pp. 143–146) se explica que el método halla puntos estacionarios restringidos (candidatos a mínimos y máximos, clasificables luego por evaluación o condiciones de segundo orden).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** el método trata específicamente problemas *con restricciones* (de igualdad; su extensión a desigualdades corresponde a las condiciones KKT, p. 141).
- b) **Incorrecta:** el sistema $\nabla\mathcal{L}=\mathbf{0}$ puede ser no lineal (véase Ejemplo 7.2, p. 144) y la función objetivo puede ser no lineal.
- c) **Incorrecta:** lejos de reducir variables, añade una variable $\lambda_i$ por cada restricción de igualdad (sistema de $n+\ell$ ecuaciones e incógnitas, p. 145).
- d) **Correcta:** recoge el propósito del método en el Cap. 7 (caracterizar candidatos a extremos —máximos y mínimos— bajo restricciones de igualdad, con el matiz de que en rigor halla puntos estacionarios bajo regularidad que deben clasificarse después).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante (condición necesaria de primer orden sujeta a regularidad/LICQ).

---

## P33
- **Página en examen:** pp. 6–7
- **Estado de verificación:** `REQUIERE_REVISION`
- **Respuesta propuesta:** `Pendiente (no incorporar como corregible)`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1, p. 208 (PDF p. 86), Sección 10.1.2, pp. 209–210 (PDF pp. 87–88) y Figura 10.1, p. 211 (PDF p. 89).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 208 se afirma: «Cuanto mayor es $\rho$, más se castigan las violaciones de las restricciones y más se parece la solución de (10.1) a la del problema original». En la p. 210 se muestra que la solución converge a $x^*$ cuando $\rho\to\infty$ con un error que disminuye como $1/\rho$. Sin embargo, en la p. 209 se advierte que si $\rho$ es muy grande «el problema estaría muy mal condicionado». Además, la Figura 10.1 (p. 211) muestra que la función penalizada coincide con $f$ dentro de la región factible y «crece fuera, cada vez más deprisa al aumentar $\rho$».
- **Aclaración del auditor (ambigüedad entre `b.` y `d.`):**
  - Las opciones `a.` y `c.` son claramente falsas.
  - La opción **`b.` (*«Mejora la precisión de la solución encontrada»*)** coincide con la convergencia teórica de orden $1/\rho$ hacia el óptimo original (pp. 208, 210), aunque en aritmética finita un $\rho$ excesivo degrada el condicionamiento numérico (p. 209).
  - La opción **`d.` (*«Hace que la función objetivo se adapte más al límite de las restricciones»*)** es una paráfrasis imprecisa de cómo la función penalizada levanta una pared más abrupta en la frontera (Fig. 10.1, p. 211) o fuerza al minimizador a acercarse al límite de las restricciones.
  - Sin solucionario oficial, ambas (`b.` como efecto teórico de convergencia y `d.` como redacción coloquial del efecto sobre el objetivo penalizado) son defendibles como clave pretendida por un redactor de test, y ambas admiten objeciones técnicas. Por rigor, no se debe elegir arbitrariamente una.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** aumentar $\rho$ cambia el minimizador $\mathbf{x}^*(\rho)$ acercándolo al óptimo restringido (pp. 208–210).
- b) **Candidata ambigua:** respaldada por el acercamiento $O(1/\rho)$ al óptimo original (pp. 208, 210), aunque matizada por el mal condicionamiento si $\rho$ es excesivo (p. 209).
- c) **Incorrecta:** hace lo contrario: reduce la violación de las restricciones acercando la solución desde el exterior hacia la frontera factible (pp. 209–211).
- d) **Candidata ambigua:** formulación imprecisa («la función objetivo se adapte más al límite») que podría referirse al crecimiento abrupto de $f+\rho p$ en la frontera (Fig. 10.1) o al acercamiento de la solución a la frontera.

**Ambigüedades, erratas o supuestos no especificados:** Ambigüedad real entre `b.` y `d.` por redacción imprecisa de `d.` y ausencia de contexto sobre límites numéricos en `b.`. **No incorporar como corregible.**

---

## P34
- **Página en examen:** p. 7
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.2 (*Propiedades geométricas*), p. 162 (PDF p. 40) (concepto aplicado al Capítulo 9).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 162 se define para programación lineal: «Solución no acotada: la región no está acotada en la dirección de mejora de la función objetivo, que puede mejorarse indefinidamente».
- **Interpretación matemática:** Por extensión natural a programación entera, un problema entero (factible) es no acotado cuando existen puntos enteros factibles en los que la función objetivo puede crecer (en maximización) o decrecer (en minimización) indefinidamente sin cota finita.
- **Aclaración del auditor:** En los apuntes el término «solución no acotada» se define explícitamente en el Capítulo 8 (PL, p. 162), no en un apartado separado del Capítulo 9. Además, «puede crecer o decrecer infinitamente» es correcto según el problema sea de maximización (crecer) o de minimización (decrecer) sobre puntos enteros factibles (una región no acotada en sí misma sí puede tener óptimo finito si mejora en sentido contrario, como ocurre en el Ejercicio 8.3 p. 180).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** `d.` recoge adecuadamente la definición.
- b) **Incorrecta:** tener infinitas soluciones óptimas significa que hay infinitos puntos con el mismo valor óptimo finito, no que el problema sea no acotado (véase Fig. 8.2, p. 162).
- c) **Incorrecta:** no tener solución factible corresponde a un problema *infactible*, no «no acotado» (Def. 6.1 p. 126, p. 162).
- d) **Correcta:** coincide con el concepto de problema no acotado en la dirección de optimización (crecer en max, decrecer en min).

**Ambigüedades, erratas o supuestos no especificados:** Definición ubicada en Cap. 8 (PL) y generalizada a PE; la dirección («crecer o decrecer») depende de si el problema maximiza o minimiza.

---

## P35
- **Página en examen:** p. 7
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3 (*Métodos de punto interior*) y Figura 10.2, pp. 213–215 (PDF pp. 91–93).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 213 se indica que la función barrera $p_{\text{barrier}}(\mathbf{x})$ «tiende a infinito cuando $\mathbf{x}$ se acerca a la frontera de alguna restricción», y en la Figura 10.2 (p. 215) se muestra cómo la función modificada $(x+1)^2 - \frac{1}{\rho}\log(x)$ «tiende a infinito en $x=0$» al acercarse al límite del intervalo $x\ge 0$.
- **Aclaración del auditor:** En rigor, lo que aumenta abruptamente hacia $+\infty$ al acercarse a la frontera es la *función barrera* y la *función objetivo transformada con barrera* ($f(\mathbf{x})+\frac{1}{\rho}p_{\text{barrier}}(\mathbf{x})$), no la función objetivo original $f(\mathbf{x})$ aislada. Con esa lectura habitual en el contexto del método de barrera, `d.` es claramente la respuesta pretendida.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** la barrera no es constante; diverge a $+\infty$ en la frontera (p. 213–214).
- b) **Incorrecta:** al tender $p_{\text{barrier}}\to +\infty$ (con peso positivo $1/\rho > 0$), la función modificada aumenta abruptamente en minimización, no disminuye.
- c) **Incorrecta:** fuera de la región factible la barrera logarítmica ni siquiera está definida (vale $\infty$, pp. 213–214); el método nunca devuelve un punto exterior hacia dentro mediante la barrera.
- d) **Correcta (entendiendo la función objetivo aumentada/modificada con barrera):** describe el comportamiento asintótico ilustrado en las pp. 213–215.

**Ambigüedades, erratas o supuestos no especificados:** El enunciado dice «función objetivo» por «función objetivo modificada con la barrera» y «límites del intervalo» en referencia a las fronteras de restricción (p. ej. intervalo o caja, Ejemplos 10.4–10.5 pp. 214–216).

---

## P36
- **Página en examen:** p. 7
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Cuadro 6.1, p. 129 (PDF p. 7); Capítulo 10, Sección 10.3–10.4, pp. 213–218 (PDF pp. 91–96).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En el Cuadro 6.1 (p. 129) se indica para *Punto interior*: «Problemas: Lineales y no lineales». En la p. 216 (Sec. 10.3.1) se destaca su uso eficiente «para programación lineal» (métodos primal-dual, Karmarkar). En la p. 217 (Sec. 10.3.2) se presenta `fmincon` (punto interior por defecto) para restricciones no lineales (`c(x) <= 0`) y lineales (`Ax <= b`). En la p. 218 (Sec. 10.4) se resume: «Punto interior: problemas no lineales (y lineales) con restricciones de desigualdad».

**Análisis de las cuatro opciones:**
- a) **Correcta:** abarca los tres casos (`b.`, `c.` y `d.`), todos cubiertos explícitamente por los métodos de punto interior en las pp. 129 y 216–218.
- b) **Incorrecta por incompleta:** es cierta, pero también resuelven problemas no lineales.
- c) **Incorrecta por incompleta:** es cierta (con variables reales), pero también resuelven problemas lineales.
- d) **Incorrecta por incompleta:** es cierta (caso particular del anterior), pero no excluye los otros dos.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante (se sobreentiende variables reales y presencia de restricciones tratables por punto interior).

---

## P37
- **Página en examen:** p. 7
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.3 (*Métodos de ramificación y acotación*), pp. 189–191 (PDF pp. 67–69).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 189 se presenta el método como «una estrategia de *divide y vencerás*» basada en ramificación (dividir un problema en dos subproblemas más restringidos) y acotación (descartar subproblemas cuya relajación no mejora la incumbente). En la p. 190 se detalla el ciclo: seleccionar un subproblema, resolver su relajación lineal y descartarlo si es infactible o no mejora la incumbente.
- **Aclaración del auditor:** Respecto al matiz de la opción `c.` (*«Resolver los subproblemas de forma independiente»*), cada nodo/subproblema tiene su propia relajación lineal que se resuelve por separado con `linprog` (Algoritmo 26, p. 191), aunque el proceso global está coordinado por la cota de la incumbente compartida y la cola de prioridad. Con esa lectura natural de «divide y vencerás», las tres afirmaciones `b.`, `c.` y `d.` son ciertas y respaldan `a.`.

**Análisis de las cuatro opciones:**
- a) **Correcta:** agrupa los tres pilares descritos en la Sec. 9.3 (dividir por ramificación, resolver cada relajación y podar por acotación).
- b) **Incorrecta por incompleta:** describe solo la ramificación.
- c) **Incorrecta por incompleta:** describe solo la resolución de subproblemas relajados.
- d) **Incorrecta por incompleta:** describe solo la acotación/poda.

**Ambigüedades, erratas o supuestos no especificados:** «De forma independiente» en `c.` debe entenderse como resolución separada de la relajación de cada subproblema, aunque la poda dependa de la incumbente global.

---

## P38
- **Página en examen:** p. 7
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `a`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Introducción, p. 187 (PDF p. 65); Sección 9.1, p. 188 (PDF p. 66); Sección 9.3, pp. 189–191 (PDF pp. 67–69).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 187 se indica que aunque los problemas enteros son NP-difíciles, existen métodos «basados en resolver una secuencia de problemas lineales con métodos continuos como el Simplex. El más importante es el método de ramificación y acotación». En las pp. 188–191 se explica que se parte de la relajación lineal y se aplica ramificación y acotación resolviendo cada subproblema con `linprog` (Algoritmo 26). (Nota menor: el Algoritmo 26 trabaja con forma estándar `Ax <= b` mientras que el Simplex puro trabaja con forma de igualdad, p. 164, 191, pero `linprog` engloba ambos.)

**Análisis de las cuatro opciones:**
- a) **Correcta:** resume exactamente el enfoque del Capítulo 9 (relajación lineal + ramificación y acotación).
- b) **Incorrecta:** aplicar el Simplex una sola vez sobre la relajación no garantiza soluciones enteras (salvo matrices totalmente unimodulares, p. 205).
- c) **Incorrecta:** el gradiente conjugado es un método para problemas continuos sin restricciones.
- d) **Incorrecta:** precisamente la programación lineal es la herramienta básica dentro de ramificación y acotación (p. 187).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante.

---

## P39
- **Página en examen:** p. 8
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.2 (*Elección de la variable que entra*), p. 168 (PDF p. 46); Ejemplo 8.4, pp. 170–171 (PDF pp. 48–49).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 168 se explica que se añade a la tabla una fila con los coeficientes de la función objetivo «expresada en función de las variables no básicas, aplicándole también las operaciones de pivoteo. Los coeficientes de esta fila, $c_j$, se denominan *costes reducidos*, y son nulos para las variables básicas. Si un coste reducido es negativo, $c_q < 0$, aumentar $x_q$ disminuye la función objetivo».
- **Interpretación matemática:** Al escribir $z = z_{\text{actual}} + \sum_{j \in \mathcal{V}} c_j x_j$, cada coeficiente $c_j$ es exactamente $\partial z / \partial x_j$: la tasa de cambio del valor de la función objetivo $Z$ por unidad de aumento de cada variable no básica (manteniendo factibilidad en la base actual).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** el número de iteraciones no figura en la fila de la función objetivo.
- b) **Incorrecta:** los valores actuales de las variables básicas se leen en la columna del lado derecho $\mathbf{b}$ (p. 167, 170), no en la fila de costes reducidos.
- c) **Correcta:** describe exactamente el significado de los costes reducidos $c_j$ en la fila objetivo (p. 168, 171).
- d) **Incorrecta:** los coeficientes de la fila objetivo cambian en cada pivoteo al restar $\mathbf{c} \leftarrow \mathbf{c} - c_q \mathbf{A}_p$ (Algoritmo 25, línea 12, p. 169), y no representan los coeficientes originales de las restricciones.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna (como en `P12`, se refiere a los coeficientes de las variables en esa fila; la esquina inferior derecha acumula el valor de la función objetivo).

---

## P40
- **Página en examen:** p. 8
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.2 (*Propiedades geométricas*), pp. 161–162 (PDF pp. 39–40), Figura 8.2.

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 161 se define el poliedro (o *politopo*, si es acotado) como intersección finita de semiespacios e hiperplanos. En la p. 162 (Figura 8.2) se muestran los cuatro casos posibles de un PL: solución única, infinitas soluciones, solución no acotada y problema infactible.
- **Interpretación matemática:** Cada semiespacio $\{\mathbf{x}: \mathbf{w}_i^\top \mathbf{x} \le b_i\}$ e hiperplano es cerrado, por lo que su intersección (la región factible de un PL) es siempre cerrada. Si además es **acotada y no vacía**, entonces es un conjunto **compacto no vacío** de $\mathbb{R}^n$. Como la función objetivo $\mathbf{c}^\top\mathbf{x}$ es continua, por el teorema de Weierstrass alcanza necesariamente un mínimo y un máximo en la región factible (es decir, quedan descartados tanto «problema infactible» como «solución no acotada» de la Fig. 8.2).
- **Aclaración del auditor:** Es una condición *suficiente* (un problema con región factible no acotada también puede tener solución óptima si es acotado en la dirección de mejora, como en el Ejercicio 8.3 de la p. 180). Asimismo, el recurso al teorema de Weierstrass es justificación matemática estándar que complementa la clasificación geométrica de la p. 162.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** con $\mathbf{x}\ge\mathbf{0}$ el problema puede seguir siendo infactible (e.g., $x_1\le -1$) o no acotado (e.g., $\max x_1$).
- b) **Incorrecta:** un sistema $\mathbf{Ax}=\mathbf{b}$ puede ser incompatible (infactible) o permitir direcciones no acotadas.
- c) **Incorrecta:** toda función lineal es continua siempre, pero un PL puede carecer de solución por infactibilidad o no acotación (Fig. 8.2, p. 162).
- d) **Correcta:** una región factible no vacía y acotada en PL es compacta y garantiza la existencia de solución óptima finita.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante (condición suficiente, no necesaria).

---

## P41
- **Página en examen:** p. 8
- **Estado de verificación:** `REQUIERE_REVISION`
- **Respuesta propuesta:** `Pendiente (no incorporar como corregible)` *(candidata conceptual `b` solo si se repara el enunciado y la opción `a.`)*
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3, ec. (10.5) y Algoritmo 29, p. 214 (PDF p. 92); Sección 10.3.1 (*La trayectoria central y los métodos primal-dual*), p. 216 (PDF p. 94).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la Sec. 10.3.1 (p. 216) se explica que los puntos $\mathbf{x}^*(\rho)$ forman la *trayectoria central*, que termina en la solución del problema (aunque esté en la frontera), manteniendo todos los iterados en el interior estricto de la región factible (p. 214). Sin embargo, en la ec. (10.5) de los apuntes (p. 214) el parámetro $\rho$ **aumenta** ($\rho \to \infty$) porque el término de barrera lleva coeficiente $1/\rho$.
- **Aclaración del auditor (dos defectos graves):**
  1. **Opción `a.` corrupta en `Parcial_2oh.pdf`:** la opción `a.` repite textualmente el enunciado completo de la pregunta (*«a.En los métodos de Punto Interior basados en barreras logarítmicas, ¿qué ocurre con la trayectoria de soluciones cuando el parámetro de barrera ($\rho$) disminuye progresivamente hacia cero?»*). Por tanto, la pregunta tiene únicamente 3 alternativas reales y un error de maquetación evidente.
  2. **Inversión de convención de $\rho$ respecto a los apuntes:** el enunciado habla de que $\rho$ «disminuye progresivamente hacia cero», lo cual corresponde a la formulación $f(\mathbf{x}) + \rho\, p_{\text{barrier}}(\mathbf{x})$ (como en `P14`), inversa a $f(\mathbf{x}) + \frac{1}{\rho} p_{\text{barrier}}(\mathbf{x})$ de la ec. (10.5) de `Apuntes Tema 3.pdf` (donde disminuir $\rho$ hacia cero alejaría de la frontera hacia el centro analítico en lugar de acercarse al óptimo).
- Por ambos defectos simultáneos (opción `a.` corrupta y parámetro invertido frente a los apuntes nuevos), esta pregunta **no puede incorporarse como corregible** tal como está en el PDF.

**Análisis de las cuatro opciones:**
- a) **Corrupta en el PDF:** reproduce literalmente la pregunta en lugar de un distractor.
- b) **Candidata conceptual (solo bajo convención $\rho \to 0^+$ como peso de la barrera):** describe correctamente la convergencia de la trayectoria central hacia una solución situada en la frontera manteniéndose los iterados en el interior estricto (pp. 214, 216).
- c) **Incorrecta:** la trayectoria en métodos de barrera nunca abandona la región factible; eso ocurriría en métodos de penalización exterior (p. 208, 213).
- d) **Incorrecta:** la trayectoria depende de la función objetivo $f$ (tiende al óptimo $\mathbf{x}^*$ que minimiza $f$, no a un vértice arbitrario cercano al punto inicial).

**Ambigüedades, erratas o supuestos no especificados:** Error de edición en opción `a.` + contradicción de convención de $\rho$ respecto a `Apuntes Tema 3.pdf`. **No incorporar como corregible sin reparación explícita aprobada.**

---

## P42
- **Página en examen:** p. 8
- **Estado de verificación:** `REQUIERE_REVISION`
- **Respuesta propuesta:** `Pendiente (no incorporar como corregible)`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.1, p. 188 (PDF p. 66); Sección 9.3, p. 190 (PDF p. 68), Algoritmo 26, p. 191 (PDF p. 69) y Ejemplo 9.3, pp. 192–193 (PDF pp. 70–71).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** El papel de las cotas depende de si el problema **minimiza** o **maximiza**:
  - En **minimización** (Sec. 9.1 p. 188 y Algoritmo 26 p. 191, donde $z_{\text{relajado}} \le z_{\text{entero}}$): cualquier solución entera factible (y en particular la incumbente, `y_best`) proporciona una **cota superior** global del óptimo entero, mientras que las relajaciones lineales proporcionan **cotas inferiores** de cada subproblema.
  - En **maximización** (Ejemplo 9.3, p. 192): «Al tratarse de una maximización, las cotas funcionan al revés: el valor de cada relajación es una **cota superior** del valor entero en esa rama» (y la solución entera incumbente es una **cota inferior**). Es más, en la p. 192 es el *único* lugar de `Apuntes Tema 3.pdf` donde aparece literalmente la expresión «cota superior», y se aplica a la relajación lineal en maximización.
- **Aclaración del auditor:** El enunciado pregunta «¿Qué representa el límite superior en el método de Ramificación y Acotación?» **sin indicar si el problema es de minimización o de maximización**.
  - Si se sobreentiende **minimización** (como en el Algoritmo 26 y en `P25`), la respuesta es **`a.`** (*la mejor solución entera conocida hasta el momento*, es decir, la incumbente).
  - Si se interpreta en **maximización** (como en el Ejemplo 9.3 y en `P04`/`P46`), **`a.`** es falsa (la incumbente es el límite *inferior*), y la cota superior global inicial proviene de la relajación lineal del problema original (lo más próximo a **`d.`**, aunque en cada rama la cota superior es local a ese subproblema, no necesariamente global).
  - Al omitir esta hipótesis esencial, no existe una respuesta única objetivamente certificable sin asumir un sentido de optimización no declarado.

**Análisis de las cuatro opciones:**
- a) **Correcta solo si el problema es de minimización:** la mejor solución entera conocida (incumbente) acota superiormente el mínimo entero; pero en maximización es el límite *inferior*.
- b) **Incorrecta:** la peor solución posible dentro de un subproblema no define el límite superior estándar de Ramificación y Acotación.
- c) **Incorrecta:** en maximización la relajación de un subproblema da una cota superior local de esa rama, pero «la solución fraccional más alta» no es la definición correcta (ni tiene sentido en minimización, ni distingue si esa rama ya fue descartada).
- d) **Matizable solo en maximización (para la cota superior global inicial):** la solución óptima global del problema relajado inicial proporciona una cota superior global en maximización, pero no es el «límite superior» en minimización ni el límite local de los subproblemas posteriores.

**Ambigüedades, erratas o supuestos no especificados:** Omisión crítica del sentido de optimización (minimización vs. maximización), que invierte el significado de «límite superior» e «incumbente». **No incorporar como corregible.**

---

## P43
- **Página en examen:** p. 8
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.6 (*Aplicación: regresión lineal robusta*), p. 175 (PDF p. 53); Ejemplo 8.6 y Figura 8.3, p. 178 (PDF p. 56).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 175 se explica que el ajuste por mínimos cuadrados ($L_2$) «es muy sensible a los datos atípicos (*outliers*): un error grande pesa mucho al elevarse al cuadrado, y unos pocos puntos erróneos pueden desplazar mucho la solución. Una alternativa más robusta es minimizar la norma $L_1$, la suma de los valores absolutos de los residuos». En el Ejemplo 8.6 y la Figura 8.3 (p. 178) se verifica que «la regresión $L_1$ prácticamente ignora los datos atípicos y recupera la recta original. Los mínimos cuadrados se desvían notablemente hacia los datos atípicos».

**Análisis de las cuatro opciones:**
- a) **Incorrecta / insuficiente:** cualquier punto en el conjunto de entrenamiento forma parte de la suma en la función objetivo (no altera la estructura de la función objetivo ni responde comparativamente al impacto del outlier).
- b) **Incorrecta:** al contrario, en $L_2$ los errores grandes pesan cuadráticamente más que en $L_1$ (p. 175).
- c) **Correcta:** resume fielmente la robustez de $L_1$ frente a $L_2$ explicada en las pp. 175 y 178.
- d) **Incorrecta:** todos los puntos (incluidos los atípicos) participan en la suma $\sum_{i=1}^N |ax_i+b-y_i|$ (p. 176); la p. 178 dice que $L_1$ «prácticamente ignora» su efecto en la recta ajustada, no que los excluya del cálculo.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P44
- **Página en examen:** pp. 8–9
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.4.5 (*Casos especiales y eficiencia*), p. 173 (PDF p. 51).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 173 se describen dos situaciones directamente relevantes:
  - *Soluciones múltiples:* «si en la tabla óptima alguna variable no básica tiene coste reducido nulo, puede entrar en la base sin cambiar el valor de la función objetivo, y el problema tiene infinitas soluciones».
  - *Degeneración:* «si alguna variable básica vale cero ($b_p = 0$), el pivoteo cambia la base sin moverse de vértice ni mejorar la función objetivo».
- **Interpretación matemática:** Si en la tabla óptima una variable no básica tiene coste reducido $c_q=0$ y existe algún $a_{pq}>0$, al introducirla en la base se mantiene el mismo valor óptimo de $z^*$. Si el mínimo cociente de salida es positivo ($b_p/a_{pq} > 0$), se alcanza un vértice distinto con el mismo valor óptimo (infinitas soluciones en la arista entre ambos); pero si la base óptima es *degenerada* y el pivote corresponde a $b_p = 0$, la base cambia sin cambiar el punto $\mathbf{x}^*$ en el espacio de soluciones. (Además, si ningún $a_{iq} > 0$, ni siquiera se puede pivotar hacia un vértice distinto con paso finito, aunque haya una dirección extrema con pendiente nula.) Por ello la precisión de `b.` (*«Puede existir una solución óptima alternativa, aunque no necesariamente distinta en el espacio de soluciones»*) es rigurosamente exacta.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** un problema no acotado se detecta cuando un coste reducido es *negativo* ($c_q < 0$) y ningún elemento de su columna es positivo (p. 168–169, 173).
- b) **Correcta:** sintetiza con gran precisión tanto la posibilidad de soluciones óptimas múltiples como el caso degenerado en que el cambio de base no cambia $\mathbf{x}^*$.
- c) **Incorrecta:** mientras se respete la regla de cociente mínimo ($a_{pq}>0$), el pivoteo conserva $\mathbf{x}_{\mathcal{B}}\ge\mathbf{0}$ y la factibilidad.
- d) **Incorrecta:** una solución óptima con coste reducido nulo en no básica no implica automáticamente degeneración ni obliga a terminar porque haya degeneración (de hecho el algoritmo ya está en la tabla óptima porque $c_j \ge 0$ para todo $j$).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P45
- **Página en examen:** p. 9
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 7, Secciones 7.1.2 y 7.1.3 (*El Lagrangiano* y *Varias restricciones de igualdad*), pp. 143–145 (PDF pp. 21–23).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 143 se establece para una restricción: «Si buscamos los puntos estacionarios del Lagrangiano, $\nabla \mathcal{L}(\mathbf{x},\lambda)=\mathbf{0}$, obtenemos $\nabla_{\mathbf{x}}\mathcal{L} = \nabla f(\mathbf{x}) - \lambda\nabla h(\mathbf{x}) = \mathbf{0}$ y $\frac{\partial\mathcal{L}}{\partial\lambda} = -h(\mathbf{x}) = 0$». En la p. 145 se generaliza a $\ell$ restricciones de igualdad (sistema de $n+\ell$ ecuaciones con $n+\ell$ incógnitas).
- **Aclaración del auditor:** En los apuntes se usa la expresión «punto estacionario del Lagrangiano» (sinónimo de «punto crítico»). Nótese también que se refiere al Lagrangiano de restricciones de *igualdad* ($\mathcal{L}(\mathbf{x},\boldsymbol{\lambda})$); cuando hay desigualdades, las condiciones KKT no igualan $\partial\mathcal{L}/\partial\mu_j$ a cero en las restricciones inactivas (en su lugar exigen $\mu_j\ge 0$, $g_j\le 0$ y $\mu_j g_j=0$, p. 148).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** el método de Lagrange se aplica igualmente a restricciones lineales (véase Ejemplo 7.3, p. 145, con dos planos).
- b) **Correcta:** reproduce exactamente la condición $\nabla \mathcal{L}(\mathbf{x},\boldsymbol{\lambda}) = \mathbf{0}$ de las pp. 143–145.
- c) **Incorrecta:** no se impone que el valor de $f(\mathbf{x})$ sea cero, sino que se anule el gradiente de $\mathcal{L}$.
- d) **Incorrecta:** la condición de punto estacionario del Lagrangiano solo requiere diferenciabilidad de $f$ y $h_i$, no convexidad (véase Ejemplo 7.2, p. 144).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante (se entiende Lagrangiano de igualdades).

---

## P46
- **Página en examen:** p. 9
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Sección 9.3, p. 190 (PDF p. 68) y Ejemplo 9.3, pp. 192–193 (PDF pp. 70–71).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 190 se establece que si la cota de la relajación de un subproblema «no mejora la mejor solución entera encontrada hasta el momento (la solución incumbente), el subproblema se descarta sin explorarlo». En la p. 192 (Ejemplo 9.3, maximización) se precisa que «el valor de cada relajación es una cota superior del valor entero en esa rama», y en la p. 193 (nodos LP6 con $z=410 < 420$ y LP7 con $z=400 < 420$) ambos nodos «se acotan» (se descartan).
- **Interpretación matemática:** Si la relajación lineal de un nodo maximiza y vale $\le z_{\text{incumbente}}$, toda solución entera dentro de ese subproblema tendrá un valor objetivo menor o igual que esa relajación y, por tanto, nunca podrá superar estrictamente a la incumbente ya conocida.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** dividirlo no puede mejorar su cota superior, pues añadir restricciones de ramificación solo puede mantener o empeorar (disminuir en maximización) el valor de la relajación.
- b) **Correcta:** criterio exacto de poda por cota en maximización (pp. 190, 192–193; con el matiz de buscar una solución óptima y no todas las empatadas si hay igualdad).
- c) **Incorrecta:** el valor óptimo de la relajación puede pertenecer a un punto con componentes fraccionarias, no tiene por qué ser entero.
- d) **Incorrecta:** nunca se modifican las restricciones originales del problema para generar una relajación distinta.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P47
- **Página en examen:** p. 9
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Sección 6.4.2 (*Sustitución directa*), pp. 133–135 (PDF pp. 11–13).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En el Ejemplo 6.4 (pp. 133–134), al sustituir una restricción cuadrática en una función cuadrática se obtiene un polinomio de grado 4 (ecuación cúbica al derivar), y en la p. 135 se explican las limitaciones de la sustitución directa (múltiples ramas, despejes imposibles) concluyendo: «Los multiplicadores de Lagrange, que estudiaremos en el próximo capítulo, resuelven estos problemas tratando todas las variables por igual y sin necesidad de despejar ninguna».

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** la restricción sigue siendo obligatoria y define la región factible; no puede eliminarse sin sustituirla equivalentemente o tratarla con otro método.
- b) **Incorrecta:** si la sustitución es válida, cualquier mínimo de la función transformada permite recuperar la variable despejada con (6.5) (p. 132), aunque la función sea más complicada de optimizar.
- c) **Correcta:** cuando la sustitución vuelve la función resultante difícil de manejar (múltiples ramas, raíces, ecuaciones no resolubles analíticamente), conviene aplicar otros métodos (numéricos o con restricciones como Lagrange, p. 135).
- d) **Incorrecta:** que una expresión sea más compleja algebraicamente no significa que el problema sea irresoluble.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P48
- **Página en examen:** p. 9
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 9, Introducción, p. 187 (PDF p. 65); Sección 9.5, p. 195 (PDF p. 73); Ejercicios resueltos y propuestos, pp. 198–204 (PDF pp. 76–82); Notas y referencias, p. 205 (PDF p. 83).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 187 se cita expresamente: «Los problemas de optimización con variables enteras se estudian en la programación entera, y aparecen en logística, planificación de horarios, diseño de redes, finanzas y en muchos problemas combinatorios», además de ejemplos de planificación de la producción (número de mesas en Ejercicio 9.2, p. 198; vehículos en Ejercicio 9.13, p. 203; juguetes en plantas en Ejercicio 9.14, pp. 203–204) y referencias al transporte (p. 205). La expresión «gestión de inventario» (`a.`) **no** aparece citada literalmente en los apuntes.
- **Aplicación adicional conocida (conocimiento estándar del dominio):** La gestión de inventario puede modelarse de forma natural mediante programación entera y entera mixta, porque las cantidades de pedido o almacenamiento suelen ser lotes/unidades enteras, las decisiones de reabastecimiento o activación de pedido se representan con variables binarias y los costes fijos de lanzamiento o pedido se incorporan mediante restricciones con técnica de la $M$ grande (análoga a la de la Sec. 9.5, p. 195). En consecuencia, tanto `b.` y `c.` (respaldadas directamente por los apuntes) como `a.` (aplicación adicional clásica) son válidas.

**Análisis de las cuatro opciones:**
- a) **Incorrecta (por incompleta; aplicación adicional conocida):** la gestión de inventario es modelable mediante programación entera (lotes discretos, decisiones binarias de pedido y costes fijos), aunque no figura literalmente con ese nombre en el Cap. 9; además `b.` y `c.` también son válidas.
- b) **Incorrecta (por incompleta; respaldada en los apuntes):** citada expresamente en pp. 187, 198, 203–204, pero no es la única área aplicable.
- c) **Incorrecta (por incompleta; respaldada en los apuntes):** logística y transporte aparecen expresamente en pp. 187 y 205, pero no es la única área aplicable.
- d) **Correcta:** reúne las aplicaciones respaldadas expresamente por los apuntes (`b.` producción y `c.` logística/transporte) junto con `a.` (aplicación estándar conocida de programación entera).

**Ambigüedades, erratas o supuestos no especificados:** Los apuntes citan expresamente planificación de la producción (`b.`) y logística/transporte (`c.`), pero no mencionan literalmente «gestión de inventario» (`a.`), que se valida como aplicación adicional conocida (cantidades discretas y costes fijos/variables binarias).

---

## P49
- **Página en examen:** p. 10
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 7, Secciones 7.1.2 y 7.1.3, pp. 143–145 (PDF pp. 21–23).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 143 se deriva el Lagrangiano $\mathcal{L}(\mathbf{x},\lambda)=f(\mathbf{x})-\lambda h(\mathbf{x})$ respecto a $\mathbf{x}$ y respecto a $\lambda$: «La primera ecuación es la condición de gradientes paralelos [$\nabla f(\mathbf{x})=\lambda\nabla h(\mathbf{x})$] y la segunda, la restricción [$h(\mathbf{x})=0$]». Con varias restricciones de igualdad (p. 145), $\nabla f(\mathbf{x}^*) = \sum_{i=1}^\ell \lambda_i\nabla h_i(\mathbf{x}^*)$ indica que $\nabla f$ es combinación lineal de los gradientes de las restricciones (y $\nabla_{\boldsymbol{\lambda}}\mathcal{L}=\mathbf{0}$ impone todas las igualdades).
- **Aclaración del auditor:** Dos matices de rigor respecto a la redacción de `c.`: (1) el paralelismo exacto $\nabla f = \lambda\nabla h$ corresponde al caso de *una* restricción de igualdad (con varias igualdades $\nabla f$ pertenece al subespacio generado por los gradientes de las restricciones, p. 145); (2) derivar respecto a los *multiplicadores* $\boldsymbol{\lambda}$ no impone el paralelismo de gradientes, sino las propias restricciones $h_i(\mathbf{x})=0$ (es la derivada respecto a $\mathbf{x}$ la que impone la relación entre gradientes). Aun con esa síntesis imprecisa en `c.`, las opciones `a.`, `b.` y `d.` son claramente falsas.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** no busca máximos sin restricciones; busca puntos estacionarios (candidatos a mínimos o máximos) que cumplen las restricciones (p. 143).
- b) **Incorrecta:** convierte el problema con restricciones en un sistema de $n+\ell$ ecuaciones estacionarias (p. 145), no elimina las restricciones ni reduce el problema por sí solo.
- c) **Correcta (con matiz de rigor):** recoge la condición geométrica fundamental del método (paralelismo en una restricción / combinación lineal de gradientes en varias, junto con la satisfacción de las restricciones al derivar respecto a $\boldsymbol{\lambda}$).
- d) **Incorrecta:** la diferenciabilidad continua de $f$ y $h$ es una hipótesis previa del Teorema 7.1 (p. 144), no un resultado obtenido al derivar $\mathcal{L}$.

**Ambigüedades, erratas o supuestos no especificados:** Atribución imprecisa del papel de derivar respecto a $\boldsymbol{\lambda}$ (impone $h_i=0$) y formulación de paralelismo propia del caso de una restricción.

---

## P50
- **Página en examen:** p. 10
- **Estado de verificación:** `VERIFICADA_CON_OBSERVACION`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 8, Sección 8.6, p. 175 (PDF p. 53); Ejemplo 8.6, pp. 177–178 (PDF pp. 55–56); Notas y referencias, p. 186 (PDF p. 64).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En las pp. 175 y 178 se explica que el ajuste $L_2$ es muy sensible a los datos atípicos mientras que $L_1$ los ignora prácticamente y recupera la recta original. En las Notas de la p. 186 se añade que «en estadística, la regresión $L_1$ es un caso particular de la regresión cuantil (estima la mediana condicionada en lugar de la media)». `Apuntes Tema 3.pdf` no demuestra un resultado general para datos sin atípicos.
- **Aclaración del auditor (sin convertirlo en teorema):** Que $L_1$ y $L_2$ produzcan resultados similares en ausencia de valores atípicos **no es una garantía ni un teorema matemático universal**: depende de las características de los datos y del modelo de ruido. Cuando los residuos siguen un ruido simétrico (por ejemplo, aproximadamente gaussiano, como en la componente sin atípicos del Ejemplo 8.6), la mediana condicionada ($L_1$) y la media condicionada ($L_2$) coinciden poblacionalmente y suelen ofrecer ajustes parecidos; en cambio, bajo distribuciones asimétricas o de colas pesadas (p. ej. Laplace), ambos ajustes o su eficiencia estadística pueden diferir. Se mantiene `d` como respuesta esperada del examen condicionada a ese contexto, acompañada de advertencia explícita.

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** la formulación $L_1$ (ec. 8.7) es un problema de programación lineal convexo que converge con normalidad haya o no valores atípicos.
- b) **Incorrecta:** el método de programación lineal para norma $L_1$ es aplicable a cualquier conjunto de datos $\{(x_i,y_i)\}_{i=1}^N$ (p. 176).
- c) **Incorrecta:** sin valores atípicos (y especialmente bajo ruido gaussiano, donde mínimos cuadrados tiene menor varianza), $L_1$ no garantiza soluciones más exactas que $L_2$.
- d) **Correcta (como respuesta esperada del examen, condicionada):** en datos lineales sin atípicos bajo un modelo de ruido simétrico (donde media y mediana condicionadas coinciden, p. 186), $L_1$ y $L_2$ suelen dar ajustes similares; no obstante, no es un teorema general y depende de la distribución del ruido y de los datos.

**Ambigüedades, erratas o supuestos no especificados:** No es un teorema matemático que $L_1$ y $L_2$ produzcan necesariamente resultados similares sin atípicos: la similitud depende de los datos y del modelo de ruido (ruido simétrico vs. asimétrico o de colas pesadas). Se conserva `d` como clave esperada del examen con advertencia visible para evitar interpretarlo como una garantía matemática universal.

---

## P51
- **Página en examen:** p. 10
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `b`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.1.2, Algoritmo 27 (*Método de penalización*), p. 209 (PDF p. 87).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 209 se explica: «se resuelve una secuencia de problemas con valores crecientes de $\rho$». El Algoritmo 27 ejecuta en cada iteración del bucle la línea 4: $\rho \leftarrow \gamma \rho$ (con valores por defecto $\rho=1, \gamma=2$, comentario: `Aumentamos la penalización`).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** en el Algoritmo 27 (p. 209), $\rho$ se multiplica de forma fija por un factor $\gamma > 1$ en cada iteración externa, no mediante un ajuste dinámico bidireccional según el progreso.
- b) **Correcta:** refleja literalmente la actualización $\rho \leftarrow \gamma \rho$ del Algoritmo 27 (p. 209).
- c) **Incorrecta:** disminuir $\rho$ relajaría el castigo sobre las violaciones en lugar de reforzarlo.
- d) **Incorrecta:** mantener $\rho$ constante solo permite converger en el Lagrangiano aumentado (Sec. 10.2, p. 212) o alcanzar el óptimo en penalizaciones exactas $L_1$ con $\rho > \|\boldsymbol{\lambda}^*\|_\infty$ (Sec. 10.1.3, p. 211), pero en el método estándar de penalización cuadrática $\rho$ debe crecer hacia $\infty$.

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.

---

## P52
- **Página en examen:** p. 10
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `c`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 10, Sección 10.3 y Algoritmo 29 (*Método de punto interior*), p. 214 (PDF p. 92).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En la p. 214 se afirma expresamente: «el método necesita un punto inicial *estrictamente factible*, que a veces no es fácil de encontrar», y en la línea 4 del Algoritmo 29 se anota como requisito `x estrictamente factible` (es decir, $g_j(\mathbf{x}) < 0$ para todo $j$, en el interior de la región factible).
- **Aclaración del auditor:** En la opción `c.`, la expresión «dentro de la región factible» debe entenderse con el rigor de los apuntes como *interior estricto* ($g_j(\mathbf{x})<0$, excluyendo la frontera donde la barrera no está definida o vale $+\infty$).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** no se conoce la solución óptima de antemano para inicializar cerca de ella (además el óptimo suele estar en la frontera, fuera del interior estricto).
- b) **Incorrecta:** los vértices pertenecen a la frontera de la región factible, donde al menos una restricción es activa ($g_j(\mathbf{x})=0$) y la barrera diverge a $+\infty$ (y además es propio del Simplex, no de punto interior).
- c) **Correcta:** coincide con el requisito de partir de un punto estrictamente factible en el interior de la región (p. 214).
- d) **Incorrecta:** en el borde de la región factible hay alguna restricción activa $g_j(\mathbf{x})=0$ y la función barrera vale $+\infty$ (no está definida para la logarítmica, pp. 213–214).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna relevante (requiere que «dentro» signifique interior estricto).

---

## P53
- **Página en examen:** p. 10
- **Estado de verificación:** `VERIFICADA`
- **Respuesta propuesta:** `d`
- **Referencia en `Apuntes Tema 3.pdf`:** Capítulo 6, Cuadro 6.1, p. 129 (PDF p. 7); Capítulo 10, Introducción, p. 207 (PDF p. 85), Sección 10.1, p. 208 (PDF p. 86) y Sección 10.4 (*Resumen*), p. 218 (PDF p. 96).

**Resolución y atribución:**
- **Contenido explícito de los apuntes del profesor:** En el Cuadro 6.1 (p. 129) y el resumen de la p. 218 (Sec. 10.4) se clasifica *Penalización y Lagrangiano aumentado* en: «problemas no lineales con variables reales». En la Sec. 10.1 (ec. 10.2, p. 208), la penalización cuadrática $p_{\text{quadratic}}(\mathbf{x}) = \sum_{j=1}^m \max(g_j(\mathbf{x}),0)^2 + \sum_{i=1}^\ell h_i(\mathbf{x})^2$ se formula explícitamente para problemas generales con restricciones tanto de desigualdad ($g_j \le 0$) como de igualdad ($h_i = 0$).

**Análisis de las cuatro opciones:**
- a) **Incorrecta:** para problemas lineales se emplean el método Simplex o los métodos de punto interior (pp. 129, 218).
- b) **Incorrecta por incompleta:** también se aplican de forma natural a restricciones de desigualdad mediante $\max(g_j(\mathbf{x}),0)^2$ (ec. 10.2, p. 208).
- c) **Incorrecta:** ni son el método habitual para problemas lineales ni se restringen solo a igualdades.
- d) **Correcta:** coincide exactamente con el ámbito del Cap. 10 (Cuadro 6.1 p. 129, ec. 10.2 p. 208 y resumen p. 218).

**Ambigüedades, erratas o supuestos no especificados:** Ninguna.
