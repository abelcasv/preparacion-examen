# Banco de preguntas por tema

74 preguntas originales, cuatro alternativas y una única respuesta. Las claves están indicadas para autoestudio; el razonamiento de la correcta y de cada distractor está en [soluciones-razonadas.md](soluciones-razonadas.md). Las páginas citadas son las diapositivas de origen. Cuando una pregunta usa una corrección matemática o una aclaración del auditor, se señala expresamente en el registro de correcciones.

## 3.1 Introducción y 3.2 Lagrange

### Q01 — Forma de un problema restringido
**Origen:** p. 4.

¿Cuál representa la forma general de minimización que introduce el tema?

a) Minimizar \(f(x)\) con \(h_i(x)\le0\) y \(g_j(x)=0\).  
b) Minimizar \(f(x)\) sujeto a \(h_i(x)=0\) y \(g_j(x)\le0\).  
c) Minimizar \(f(x)\) únicamente sobre \(x\ge0\), sin otras restricciones.  
d) Minimizar \(h_i(x)\) sujeto a \(f(x)=0\).

**Clave:** b.

### Q02 — Alcance de la transformación sigmoide
**Origen:** p. 6; corrección de rigor registrada en auditoría.

Para \(a<b\), la transformación \(s_{a,b}(\hat x)=a+(b-a)/(1+e^{-\hat x})\), con \(\hat x\) finito, toma valores en:

a) \([a,b]\), incluidos ambos extremos.  
b) \((a,b)\), sin alcanzar los extremos.  
c) \((-\infty,\infty)\).  
d) \([0,1]\), independientemente de \(a,b\).

**Clave:** b.

### Q03 — Sustitución directa
**Origen:** p. 9.

Para despejar \(x_n\) de \(c_1x_1+\cdots+c_nx_n=0\), ¿qué se requiere?

a) Que \(c_n\ne0\).

b) Que \(c_n=0\).  
c) Que todos los \(c_i\) sean positivos.  
d) Que la función objetivo sea lineal.

**Clave:** a.

### Q04 — Condición de Lagrange
**Origen:** pp. 13, 16.

En un candidato regular a extremo local de \(f(x)\) sujeto a una igualdad \(h(x)=0\), ¿qué sistema de primer orden se estudia?

a) \(\nabla f(x)=0\), sin imponer la restricción.

b) \(h(x)=0\) y \(\nabla f(x)=\lambda\nabla h(x)\).

c) \(f(x)=\lambda h(x)\), sin derivar.  
d) \(\nabla f(x)\perp\nabla h(x)\).

**Clave:** b.

### Q05 — Varias igualdades
**Origen:** p. 18.

Para \(h_i(x)=0,\ i=1,\ldots,\ell\), ¿qué Lagrangiano corresponde a la convención de la diapositiva?

a) \(\mathcal L=f+\prod_i\lambda_i h_i\).  
b) \(\mathcal L=f-\sum_i\lambda_i h_i\).  
c) \(\mathcal L=f-\sum_i h_i\), sin multiplicadores.  
d) \(\mathcal L=\sum_i\lambda_i f\).

**Clave:** b.

## 3.3 Programación lineal

### Q06 — Definición de programación lineal
**Origen:** p. 23.

¿Qué condición caracteriza a un problema de programación lineal?

a) La función objetivo es lineal, pero las restricciones pueden ser arbitrariamente no lineales.  
b) La función objetivo y todas las restricciones son lineales.  
c) Todas las variables deben ser enteras.  
d) La función objetivo debe ser cuadrática y convexa.

**Clave:** b.

### Q07 — Convexidad de la región factible
**Origen:** pp. 24–25.

¿Por qué la región factible de un problema definido por desigualdades lineales es convexa?

a) Porque es intersección de semiespacios convexos.  
b) Porque toda función objetivo lineal tiene un único mínimo.  
c) Porque cualquier poliedro es acotado.  
d) Porque las restricciones eliminan todos los puntos interiores.

**Clave:** a.

### Q08 — Conversión de una desigualdad
**Origen:** p. 31.

¿Qué desigualdad equivalente de sentido \(\le\) se obtiene de \(Ax\ge b\)?

a) \(Ax\le-b\).  
b) \(-Ax\le-b\).  
c) \(-Ax\ge b\).  
d) \(Ax=b\).

**Clave:** b.

### Q09 — Variable de holgura
**Origen:** pp. 33–34.

¿Cómo se convierte \(Ax\le b\) en igualdad usando una holgura?

a) \(Ax-s=b,\ s\le0\).  
b) \(Ax+s=b,\ s\ge0\).  
c) \(Ax+s=b,\ s\le0\).  
d) \(Ax=b\), eliminando la desigualdad sin variable adicional.

**Clave:** b.

### Q10 — Variable libre
**Origen:** pp. 32, 37.

¿Cómo se representa una variable \(x_k\in\mathbb R\) mediante variables no negativas?

a) \(x_k=x_k^++x_k^-\), con ambas no negativas.  
b) \(x_k=x_k^+-x_k^-\), con ambas no negativas.  
c) \(x_k=x_k^+\) y se impone \(x_k^-\le0\).  
d) Se sustituye por una variable binaria.

**Clave:** b.

## 3.4 Método Simplex

### Q11 — Solución básica
**Origen:** pp. 42, 45.

En forma \(Ax=b,\ x\ge0\), ¿cómo se obtiene la solución asociada a una base \(\mathcal B\) no singular?

a) Se fijan las básicas en cero y se resuelven las no básicas.  
b) Se fija \(x_{\mathcal V}=0\) y se calcula \(x_{\mathcal B}=A_{\mathcal B}^{-1}b\).  
c) Se fija \(x_{\mathcal B}=b\), independientemente de \(A\).  
d) Se invierte la matriz completa \(A\), aunque no sea cuadrada.

**Clave:** b.

### Q12 — Intercambio en un pivote
**Origen:** pp. 48–49.

¿Qué significa pivotear en el método Simplex?

a) Intercambiar una variable no básica que entra en la base por una básica que sale, mediante operaciones de fila.  
b) Cambiar la función objetivo por la suma de las restricciones.  
c) Convertir todas las variables en enteras.  
d) Eliminar una restricción activa sin comprobar equivalencia.

**Clave:** a.

### Q13 — Optimalidad de una tabla canónica
**Origen:** p. 50.

Con la convención de minimización de la diapositiva, ¿cuándo para el Simplex por optimalidad?

a) Cuando todas las variables no básicas tienen coste reducido no negativo.  
b) Cuando todas las variables básicas son cero.  
c) Cuando queda algún coste reducido negativo.  
d) Cuando la matriz de restricciones deja de tener filas.

**Clave:** a.

### Q14 — Test de razón correcto
**Origen:** pp. 49–50; corrección del test impreso.

Al entrar una columna \(q\), ¿qué filas pueden competir para salir y cuál es el criterio?

a) Todas las filas con \(a_{pq}<0\); escoger la mayor razón.  
b) Solo filas con \(a_{pq}>0\); escoger la menor razón factible \(b_p/a_{pq}\).  
c) Solo filas con \(a_{pq}=0\); escoger la menor razón.  
d) Cualquier fila, ya que el pivote siempre conserva factibilidad.

**Clave:** b.

### Q15 — No acotación en el pivote
**Origen:** p. 50; interpretación matemática del algoritmo.

Si existe una columna entrante con coste reducido que mejora el objetivo, pero todos sus coeficientes en las filas básicas son no positivos, ¿qué indica el test de razón?

a) Que el problema es necesariamente inviable.  
b) Que no hay variable saliente que limite ese movimiento; el problema es no acotado en esa dirección.  
c) Que se ha alcanzado el óptimo.  
d) Que debe añadirse una variable artificial.

**Clave:** b.

### Q16 — Resultado positivo de Fase I
**Origen:** pp. 52–55; regla matemática necesaria para completar el método.

Si al terminar Fase I el mínimo de la suma de variables artificiales es estrictamente positivo, ¿qué se concluye?

a) El problema original no tiene punto factible.  
b) El problema tiene infinitos óptimos.  
c) Se inicia Fase II con el objetivo artificial.  
d) La relajación entera es óptima.

**Clave:** a.

### Q17 — Resultado cero de Fase I
**Origen:** pp. 53–56.

Si Fase I obtiene valor cero, ¿cuál es el paso conceptual siguiente?

a) Declarar que la función objetivo original ya es mínima.  
b) Recuperar un punto factible para las variables originales y continuar con el objetivo original, gestionando artificiales residuales.  
c) Mantener para siempre la suma de artificiales como objetivo.  
d) Redondear las variables básicas.

**Clave:** b.

### Q18 — Fase II
**Origen:** p. 56.

¿Qué objetivo se optimiza en la Fase II?

a) El objetivo original del problema.  
b) La suma de variables artificiales, aunque ya sea cero.  
c) La suma de variables básicas.  
d) El número de restricciones.

**Clave:** a.

## Miniproyecto de regresión robusta

### Q19 — Norma \(L_1\)
**Origen:** p. 64.

¿Cuál es la norma \(L_1\) de \(r\in\mathbb R^M\)?

a) \(\max_i |r_i|\).  
b) \(\sum_i |r_i|\).  
c) \(\sum_i r_i^2\).  
d) \(\sqrt{\sum_i r_i}\).

**Clave:** b.

### Q20 — Norma \(L_\infty\)
**Origen:** p. 64.

¿Qué cantidad minimiza directamente una formulación \(L_\infty\)?

a) La suma de los residuos con signo.  
b) El mayor valor absoluto entre los residuos.  
c) La suma de cuadrados de todos los parámetros.  
d) El número de observaciones.

**Clave:** b.

### Q21 — Epígrafe del valor absoluto
**Origen:** pp. 65–67.

¿Qué restricciones expresan \(|r_i|\le s_i\)?

a) \(r_i\le s_i,\ -r_i\le s_i,\ s_i\ge0\).  
b) \(r_i=s_i,\ s_i\le0\).  
c) \(r_i\le s_i,\ r_i\ge s_i\).  
d) \(r_i^2\le s_i\), sin condición de signo.

**Clave:** a.

### Q22 — Regresión lineal \(L_1\)
**Origen:** pp. 70–71.

Para ajustar \(ax+b\) a \((x_i,y_i)\), ¿qué objetivo corresponde a regresión \(L_1\)?

a) Minimizar \(\sum_i |ax_i+b-y_i|\).  
b) Minimizar \(\max_i(ax_i+b-y_i)\), sin valor absoluto.  
c) Minimizar \(\sum_i (ax_i+b)^2\), ignorando \(y_i\).  
d) Minimizar \(\sum_i x_i\).

**Clave:** a.

### Q23 — Regresión lineal \(L_\infty\)
**Origen:** pp. 74–75.

¿Qué formulación epigráfica modela la minimización del máximo error absoluto?

a) Minimizar \(t\) sujeto a \(-t\le ax_i+b-y_i\le t\) para todo \(i\).  
b) Minimizar \(\sum_i t_i\), sin ligar \(t_i\) con los residuos.  
c) Minimizar el intercepto \(b\).  
d) Imponer \(ax_i+b=y_i\) para cada dato, siempre.

**Clave:** a.

### Q24 — Diferencia entre \(L_1\) y \(L_\infty\)
**Origen:** pp. 63–78.

¿Qué comparación es correcta?

a) \(L_1\) suma errores absolutos; \(L_\infty\) minimiza el peor error absoluto.  
b) Ambas minimizan exactamente la suma de cuadrados.  
c) \(L_\infty\) elimina cualquier influencia de outliers porque usa un máximo.  
d) \(L_1\) solo se puede usar si no hay ruido.

**Clave:** a.

## 3.5 Programación entera

### Q25 — Modelo entero-mixto
**Origen:** pp. 81, 84.

¿Qué distingue un modelo lineal entero-mixto?

a) Todas las variables son reales.  
b) Algunas variables son enteras y otras reales, con objetivo y restricciones lineales.  
c) La función objetivo no es lineal.  
d) Solo contiene variables binarias y ninguna restricción.

**Clave:** b.

### Q26 — Relajación y candidato inicial
**Origen:** pp. 82–83, 95; aclaración del auditor sobre el pseudocódigo impreso.

¿Qué afirmación describe correctamente la solución de la relajación lineal y la inicialización \(x_{\rm best}\leftarrow x\) del pseudocódigo de p. 95?

a) La solución relajada siempre satisface la integralidad, así que puede devolverse directamente.

b) La relajación da una cota, pero su solución puede ser fraccionaria; si se agota la cola sin hallar una solución entera, el pseudocódigo puede devolver esa solución fraccionaria inicial.

c) Una solución relajada fraccionaria demuestra que el problema entero es inviable.

d) La inicialización de \(x_{\rm best}\) convierte automáticamente \(x\) en entero.

**Clave:** b.

### Q27 — Ramificación
**Origen:** pp. 85–90.

Si una variable entera toma el valor fraccionario \(x_i^*=3.4\) en la relajación, ¿qué ramas estándar se crean?

a) \(x_i=3.4\) y \(x_i=0\).  
b) \(x_i\le3\) y \(x_i\ge4\).  
c) \(x_i\le4\) y \(x_i\ge3\).  
d) \(x_i\) se elimina del modelo.

**Clave:** b.

### Q28 — Poda para minimización
**Origen:** pp. 93–95.

Si se busca una sola solución óptima de minimización y la cota inferior de una rama es igual o mayor que el valor de la incumbente, ¿qué puede hacerse?

a) Podar la rama: no puede mejorar el valor incumbente.  
b) Expandirla siempre, aunque la cota sea peor.  
c) Cambiar el problema a maximización.  
d) Redondear su relajación y aceptarla automáticamente.

**Clave:** a.

### Q29 — Seleccionar exactamente una alternativa
**Origen:** p. 102.

Con binarias \(x_i\), ¿qué restricción exige seleccionar exactamente una alternativa?

a) \(\sum_i x_i=1\).  
b) \(\sum_i x_i\le0\).  
c) \(\sum_i x_i\ge n+1\).  
d) \(x_i\in\mathbb R\).

**Clave:** a.

### Q30 — Dependencia entre binarias
**Origen:** p. 102.

¿Qué desigualdad expresa «elegir j solo si se elige i»?

a) \(x_i\le x_j\).  
b) \(x_j\le x_i\).  
c) \(x_i+x_j\le0\).  
d) \(x_i=x_j+1\).

**Clave:** b.

### Q31 — Codificación unaria
**Origen:** p. 103.

Con \(x=y_1+2y_2+\cdots+ny_n\), \(y_i\in\{0,1\}\) y \(\sum_i y_i\le1\), ¿qué dominio de \(x\) queda representado?

a) Cualquier entero positivo.  
b) Los enteros \(0,1,\ldots,n\).  
c) Todos los reales entre 0 y n.  
d) Solo el valor \(n\).

**Clave:** b.

### Q32 — Mochila
**Origen:** p. 101.

En el modelo binario de mochila, ¿qué representa \(x_i=1\)?

a) Que el objeto \(i\) se selecciona; el peso total debe respetar la capacidad.  
b) Que el objeto se divide en fracciones arbitrarias.  
c) Que se aumenta la capacidad de la mochila.  
d) Que su valor se resta de la función objetivo.

**Clave:** a.

### Q33 — Cobertura de conjuntos
**Origen:** pp. 108–110.

En el modelo de estaciones, ¿qué exige la restricción de cada ciudad?

a) Que al menos una estación seleccionada esté dentro del umbral de tiempo.  
b) Que exactamente dos estaciones se ubiquen en cada ciudad.  
c) Que todas las distancias sean iguales.  
d) Que se maximice el número total de estaciones.

**Clave:** a.

### Q34 — Asignación de tareas
**Origen:** pp. 114–115.

En el modelo mostrado, ¿qué restricción garantiza que cada tarea la realice exactamente una persona?

a) \(\sum_i x_{ij}=1\) para cada tarea \(j\).  
b) \(\sum_j x_{ij}=1\) para cada persona, aunque el modelo no lo imponga.  
c) \(x_{ij}\in\mathbb R\) sin restricciones.  
d) \(\sum_i\sum_j x_{ij}=0\).

**Clave:** a.

### Q35 — Coste fijo y activación
**Origen:** pp. 164–165, 168–172.

¿Qué logra la relación \(x_i\le M_i y_i\), con \(x_i\ge0\) y \(y_i\in\{0,1\}\)?

a) Si \(y_i=0\), fuerza \(x_i=0\); si \(y_i=1\), permite \(x_i\) hasta \(M_i\).  
b) Obliga a que \(x_i=M_i\) en todos los casos.  
c) Hace que \(y_i\) sea una variable continua.  
d) Garantiza \(x_i\ge1\) cuando \(y_i=1\).

**Clave:** a.

## 3.6 Penalización y dualidad

### Q36 — Multiplicador de desigualdad
**Origen:** pp. 117–120.

Para la convención \(g_i(x)\le0\), ¿qué signo impone el problema dual/primal de las diapositivas al multiplicador de desigualdad?

a) \(\mu_i\ge0\).  
b) \(\mu_i\le0\) siempre.  
c) \(\mu_i=0\) para toda restricción.  
d) \(\mu_i\) debe ser entero.

**Clave:** a.

### Q37 — Dualidad débil
**Origen:** p. 121.

Para una minimización factible, ¿qué relación da la cota débil entre el óptimo dual \(d^*\) y el primal \(p^*\)?

a) \(d^*\le p^*\).  
b) \(p^*\le d^*\) en todo problema.  
c) \(d^*=p^*\) sin hipótesis.  
d) \(d^*=-p^*\).

**Clave:** a.

### Q38 — Indicador de inviabilidad
**Origen:** p. 118.

¿Qué hace la función con valor \(+\infty\) fuera de la región factible?

a) Excluye del mínimo los puntos inviables.  
b) Premia los puntos que violan restricciones.  
c) Convierte toda restricción en igualdad.  
d) Cambia el signo de la función objetivo.

**Clave:** a.

### Q39 — Penalización cuadrática
**Origen:** p. 124.

¿Qué término penaliza una desigualdad \(g_i(x)\le0\) en la diapositiva?

a) \(\max(g_i(x),0)^2\).  
b) \(g_i(x)\), incluso si es negativo y factible.  
c) \(-g_i(x)^2\).  
d) Una constante independiente de x.

**Clave:** a.

### Q40 — Factibilidad con parámetro finito
**Origen:** p. 125.

En el ejemplo de minimizar \(x\) sujeto a \(x\ge5\), la penalización cuadrática da \(x_\rho=5-1/(2\rho)\). Para \(\rho>0\) finito:

a) \(x_\rho>5\), así que siempre es factible.  
b) \(x_\rho=5\) exactamente.  
c) \(x_\rho<5\), así que aún viola la restricción.  
d) \(x_\rho\) no depende de \(\rho\).

**Clave:** c.

## 3.7 Punto interior

### Q41 — Dominio de barrera logarítmica
**Origen:** p. 138.

Para \(g(x)\le0\), ¿dónde es finita la barrera \(-\log(-g(x))\)?

a) Donde \(g(x)<0\), en el interior estricto.  
b) Donde \(g(x)>0\).  
c) Solo en \(g(x)=0\).  
d) Para todo x real.

**Clave:** a.

### Q42 — Barrera inversa
**Origen:** p. 138.

Para \(g(x)<0\), ¿qué comportamiento tiene \(-1/g(x)\) cuando \(g(x)\to0^-\)?

a) Tiende a \(+\infty\).  
b) Tiende a \(-\infty\).  
c) Tiende a cero desde valores negativos.  
d) Permanece exactamente igual a 1.

**Clave:** a.

### Q43 — Parámetro de barrera
**Origen:** p. 139.

Si el objetivo modificado es \(f(x)+p_{\rm barrier}(x)/\rho\) y \(\rho\) aumenta, ¿qué ocurre con el peso explícito de la barrera?

a) Aumenta porque \(1/\rho\) aumenta.  
b) Disminuye porque \(1/\rho\) disminuye.  
c) Se vuelve negativo.  
d) No cambia.

**Clave:** b.

## Preguntas globales e integradoras

### Q44 — Penalización frente a barrera
**Origen:** pp. 124–142.

¿Cuál diferencia conceptual está ilustrada por los ejemplos?

a) La penalización cuadrática puede aceptar un minimizador inviable finito; la barrera logarítmica se define en el interior estricto.  
b) Ambas fuerzan factibilidad exacta en cada parámetro finito.  
c) La barrera hace finito el coste fuera de la región y la penalización lo hace infinito.  
d) Ninguna modifica la función objetivo.

**Clave:** a.

### Q45 — Restricciones de fmincon
**Origen:** p. 144.

En la convención de la diapositiva para restricciones no lineales, ¿qué deben satisfacer las salidas?

a) \(c(x)\le0\) y \(c_{\rm eq}(x)=0\).  
b) \(c(x)=0\) y \(c_{\rm eq}(x)\le0\).  
c) Ambas deben ser estrictamente positivas.  
d) Solo se admite una igualdad.

**Clave:** a.

### Q46 — Elegir familia de método
**Origen:** pp. 42, 85–97, 152–157.

¿Qué correspondencia con los métodos del tema es correcta?

a) Simplex: PL continua; branch-and-bound: decisiones enteras/mixtas.  
b) Simplex: únicamente problemas no lineales; Lagrange: variables binarias.  
c) Punto interior: solo programación entera; penalización: solo regresión \(L_1\).  
d) Branch-and-bound: solo problemas sin restricciones.

**Clave:** a.

### Q47 — Sustitución y Lagrange
**Origen:** pp. 9–18.

¿Qué comparación entre sustitución directa y Lagrange es correcta?

a) La sustitución puede eliminar una igualdad si se despeja una variable; Lagrange conserva la restricción e introduce multiplicador(es).  
b) Lagrange solo funciona si no hay restricciones.  
c) Sustitución siempre reduce a un problema lineal.  
d) Ambos métodos eliminan variables enteras por redondeo.

**Clave:** a.

### Q48 — Cotas en branch-and-bound
**Origen:** pp. 86–95.

¿Qué regla es coherente al podar por cota?

a) Para minimización, usar cota inferior; para maximización, cota superior.  
b) Usar siempre cota superior tanto en min como en max.  
c) Podar cualquier nodo fraccionario sin resolver su relajación.  
d) Redondear la cota del nodo al entero más cercano.

**Clave:** a.

### Q49 — Índices de transporte
**Origen:** pp. 159–160; formulación corregida del enunciado.

Un modelo tiene tres fábricas y dos centros. Si \(x_{ij}\) es el envío desde fábrica \(i\) a centro \(j\), ¿qué dominios de índices corresponden?

a) \(i=1,2,3\) y \(j=1,2\).  
b) \(i=1,2\) y \(j=1,2,3\).  
c) \(i=1,2,3\) y \(j=1,2,3\).  
d) \(i=1\) y \(j=1,2\).

**Clave:** a.

### Q50 — Activación de tarifa fija
**Origen:** pp. 164–165.

Tomando solo el enlace lógico de activación del ejemplo (sin validar la ecuación del total de minutos ni las unidades tarifarias, que discrepan entre las pp. 164–165), si \(x_i\ge0\) son minutos en compañía \(i\), \(y_i\) indica uso y hay tarifa fija, ¿qué forma liga minutos y activación?

a) Añadir coste fijo \(F_i y_i\) al objetivo y \(x_i\le M_i y_i\).  
b) Restar \(F_i y_i\) y permitir \(x_i>0\) cuando \(y_i=0\).  
c) Imponer \(x_i=y_i\) para que los minutos sean binarios.  
d) Quitar \(y_i\) y cobrar tarifa fija a todas las compañías.

**Clave:** a.

## Cobertura ampliada de conceptos y modelos

### Q51 — Transformación racional del intervalo
**Origen:** pp. 6–8.

Para \(a<b\), la transformación $t_{a,b}(\hat x)=(a+b)/2+(b-a)\hat x/(1+\hat x^2)$ tiene esta propiedad:

a) Es biyectiva de \(\mathbb R\) a \([a,b]\).  
b) Mantiene $t_{a,b}(\hat x)\in[a,b]$, pero no es inyectiva.  
c) Solo toma valores fuera de \([a,b]\).  
d) Es idéntica a la sigmoide y nunca alcanza los extremos.

**Clave:** b.

### Q52 — Región factible y conjunto óptimo
**Origen:** pp. 24–30.

¿Qué afirmación es correcta al interpretar los dibujos de programación lineal?

a) Una región factible no acotada obliga a que el objetivo tenga infinitos óptimos.  
b) Que la región factible tenga infinitos puntos no implica que haya infinitos óptimos.  
c) Todo problema factible tiene un único óptimo.  
d) La convexidad de la región garantiza que el mínimo existe y es único.

**Clave:** b.

### Q53 — Degeneración en una solución básica
**Origen:** pp. 42, 45.

¿Cuándo es degenerada una solución básica factible en forma estándar?

a) Cuando al menos una variable básica vale cero.  
b) Cuando todas las variables no básicas son positivas.  
c) Cuando la matriz de restricciones tiene más columnas que filas.  
d) Cuando la región factible no es convexa.

**Clave:** a.

### Q54 — Seleccionar como máximo una alternativa
**Origen:** p. 102.

Para binarias \(x_i\), ¿qué restricción permite elegir ninguna o una alternativa, pero nunca dos?

a) \(\sum_i x_i=1\).  
b) \(\sum_i x_i\le1\).  
c) \(\sum_i x_i\ge2\).  
d) \(x_i\in[0,1]\) sin integridad.

**Clave:** b.

### Q55 — Seleccionar al menos una alternativa
**Origen:** p. 102.

¿Qué restricción fuerza a que se elija al menos una alternativa binaria?

a) \(\sum_i x_i\ge1\).  
b) \(\sum_i x_i\le0\).  
c) \(\sum_i x_i=0\).  
d) \(x_i\le0\) para todo \(i\).

**Clave:** a.

### Q56 — No duplicar un objeto entre dos mochilas
**Origen:** pp. 104–105.

Con binarias \(x_i,y_i\) que indican si el objeto \(i\) va a la primera o a la segunda mochila, ¿qué impide ponerlo en ambas?

a) \(x_i+y_i\le1\).  
b) \(x_i+y_i\ge1\).  
c) \(x_i=y_i=1\).  
d) \(x_i,y_i\in\mathbb R\) sin cotas.

**Clave:** a.

### Q57 — Estructura del modelo de las N reinas
**Origen:** p. 111.

¿Qué condiciones esenciales expresa el modelo binario de N reinas?

a) Colocar \(N\) reinas, una por fila y columna, y como máximo una por diagonal conflictiva.  
b) Exactamente dos reinas por fila y ninguna restricción diagonal.  
c) Una reina en cada casilla del tablero.  
d) Minimizar el número de reinas sin exigir que haya alguna.

**Clave:** a.

### Q58 — Restricciones de Sudoku
**Origen:** pp. 112–113.

En la formulación binaria mostrada, ¿qué reglas debe respetar cada dígito?

a) Aparecer exactamente una vez en cada fila, columna y bloque, respetando las celdas dadas.  
b) Aparecer al menos una vez en todo el tablero, sin reglas por fila.  
c) Aparecer como máximo una vez en una fila, pero repetirse en columnas y bloques.  
d) Las pistas dadas se pueden cambiar si mejora el objetivo.

**Clave:** a.

### Q59 — Asignación docente: restricciones del reglamento
**Origen:** pp. 161–163.

¿Qué combinación refleja las reglas explícitas del ejemplo de asignación?

a) Cada asignatura se asigna a una persona; P1 recibe exactamente una; P2, P3 y P4 reciben entre una y dos; P3 no recibe A1 ni A2.  
b) Cada profesor recibe exactamente una asignatura y las asignaturas se pueden compartir.  
c) P3 debe impartir A1 y A2, y P1 no puede enseñar.  
d) Se permite dejar asignaturas sin cubrir si sube la valoración.

**Clave:** a.

### Q60 — Turnos de cinco días seguidos
**Origen:** pp. 166–167.

Si \(x_j\) es el número de trabajadores que comienzan su bloque de cinco días el día \(j\), ¿qué expresa una restricción de cobertura diaria?

a) La suma de los grupos que trabajan ese día debe ser al menos la demanda de ese día.  
b) Cada \(x_j\) debe ser igual a la demanda del día \(j\).  
c) La suma de todos los \(x_j\) debe ser igual a cero.  
d) Basta imponer una cobertura semanal total, sin restricciones por día.

**Clave:** a.

### Q61 — Lote mínimo con variable de activación
**Origen:** pp. 168–169.

Para \(x_i\ge0\), producir unidades de un modelo solo si \(y_i=1\), y exigir un lote mínimo \(L_i\) cuando se activa, ¿qué pareja de ligaduras sirve junto con \(y_i\) binaria?

a) \(x_i\le U_i y_i\) y \(x_i\ge L_i y_i\).  
b) \(x_i\ge U_i y_i\) y \(x_i\le L_i y_i\).  
c) \(x_i=U_i+L_i\), independientemente de \(y_i\).  
d) \(y_i\le x_i\), sin ninguna cota superior.

**Clave:** a.

### Q62 — Selección de una única planta
**Origen:** pp. 170–172.

¿Qué impone \(\sum_j z_j=1,\ z_j\in\{0,1\}\) en el modelo de producción?

a) Se selecciona exactamente una planta.  
b) Se seleccionan todas las plantas.  
c) No se selecciona ninguna planta.  
d) Los \(z_j\) representan cantidades continuas producidas.

**Clave:** a.

### Q63 — Incompatibilidad entre dos tipos de anuncio
**Origen:** pp. 173–175.

Con \(x_2\) como anuncios de TV nocturna, \(x_3\) como anuncios de periódico y \(y\in\{0,1\}\), ¿qué ligaduras impiden contratar ambos tipos a la vez?

a) \(x_3\le25y,\ x_2\le10(1-y)\).  
b) \(x_3\ge25y,\ x_2\ge10(1-y)\).  
c) \(x_2+x_3=1\).  
d) \(x_2\le10y,\ x_3\le25y\), que permite ambos positivos cuando \(y=1\).

**Clave:** a.

### Q64 — Complementariedad para desigualdades
**Origen:** pp. 117–120; aclaración matemática del auditor.

Para \(g_i(x)\le0\), ¿qué condición de complementariedad aparece en las condiciones KKT?

a) \(\mu_i g_i(x)=0\), con \(\mu_i\ge0\).  
b) \(\mu_i+g_i(x)=1\), con \(\mu_i\) entero.  
c) \(g_i(x)>0\) para todo \(i\).  
d) \(\mu_i g_i(x)=1\) para cada restricción.

**Clave:** a. **Es aclaración matemática**, no un sistema completo escrito literalmente en las diapositivas.

### Q65 — Penalización cuadrática
**Origen:** p. 124.

Para \(\rho>0\), ¿qué forma penaliza una igualdad \(h_i(x)=0\) y una desigualdad \(g_j(x)\le0\) sin penalizar el lado factible de esta última?

a) \(\rho\sum_i h_i(x)^2+\rho\sum_j\max(g_j(x),0)^2\).  
b) \(\rho\sum_i h_i(x)+\rho\sum_jg_j(x)\) en todo punto.  
c) \(-\rho\sum_i h_i(x)^2\).  
d) Una constante que no depende de las restricciones.

**Clave:** a.

### Q66 — Barrera y punto inicial
**Origen:** pp. 137–143; limitación matemática del método mostrado.

¿Qué requisito práctico impone una barrera logarítmica estándar para \(g_i(x)\le0\)?

a) Empezar en un punto estrictamente factible, \(g_i(x)<0\) para las restricciones tratadas con barrera.  
b) Empezar necesariamente fuera de la región factible.  
c) Empezar sobre todas las fronteras, \(g_i(x)=0\).  
d) No evaluar nunca la función objetivo original.

**Clave:** a.

### Q67 — Parada del pseudocódigo de punto interior
**Origen:** p. 143.

¿Qué magnitud usa el pseudocódigo mostrado como criterio de parada?

a) El cambio \(\delta=\|x_{\rm nuevo}-x_{\rm anterior}\|_2\) frente a \(\varepsilon\).  
b) La suma de variables enteras.  
c) El número de restricciones activas, que debe ser cero.  
d) El residuo dual, aunque no se calcule.

**Clave:** a. La diapositiva declara \(N_{\rm iter}\), pero el bucle impreso no lo usa.

### Q68 — Restricción de demanda en transporte
**Origen:** pp. 159–160; dimensiones e índices corregidos según el enunciado.

Si \(x_{ij}\) son envíos desde fábricas a centros y cada centro debe cubrir una demanda mínima \(d_j\), ¿qué forma expresa esa demanda?

a) \(\sum_i x_{ij}\ge d_j\) para cada centro \(j\).  
b) \(\sum_j x_{ij}=d_j\) para cada fábrica \(i\).  
c) \(x_{ij}\le d_j\) para toda ruta, sin sumar envíos.  
d) \(\sum_{i,j}x_{ij}=0\).

**Clave:** a.

### Q69 — Interpretación de M en Big-M
**Origen:** pp. 169, 172, 175.

Con \(x_i\ge0\) y \(y_i\) binaria, ¿qué propiedad debe tener la cota \(M_i\) en \(x_i\le M_i y_i\)?

a) Ser una cota superior válida para \(x_i\) cuando \(y_i=1\); una cota excesiva puede debilitar la formulación.  
b) Ser menor que cualquier producción factible.  
c) Ser necesariamente igual a 1.  
d) Ser negativa para apagar la variable binaria.

**Clave:** a. Que conviene evitar holgura excesiva es una aclaración de modelado.

### Q70 — Transformación de variable libre
**Origen:** pp. 32, 37.

Al sustituir \(x=x^+-x^-\), con \(x^+,x^-\ge0\), ¿qué puede afirmarse?

a) Cualquier \(x\in\mathbb R\) puede representarse, aunque la representación no es única.  
b) Solo se representan enteros positivos.  
c) Se obliga a \(x=0\).  
d) Se representa únicamente \(x\ge0\) con \(x^-=0\).

**Clave:** a.

### Q71 — Curvatura reducida tras sustitución
**Origen:** pp. 10–11; se usa la Hessiana corregida por el auditor.

Al derivar la función reducida del ejemplo, se obtiene $H_\phi=\begin{bmatrix}4&2\\2&6\end{bmatrix}$. ¿Qué implica su definida positividad para el punto estacionario?

a) El punto estacionario es el mínimo único de la cuadrática reducida.  
b) El punto es necesariamente un máximo local.  
c) La restricción original deja de cumplirse.  
d) La Hessiana no aporta información sobre el tipo de extremo.

**Clave:** a.

### Q72 — Costes marginales en la asignación de producción
**Origen:** pp. 148–149.

Para minimizar \(3x^2+y^2+2z^2\) sujeto a \(x+y+z=1100\), ¿qué igualdad de primer orden resulta en el punto interior de Lagrange?

a) \(6x=2y=4z=\lambda\).  
b) \(3x=y=2z=1100\).  
c) \(x=y=z\) necesariamente.  
d) \(6x+2y+4z=0\).

**Clave:** a.

### Q73 — Planteamiento de búsqueda por intervalo
**Origen:** p. 5.

¿Qué problema restringido presenta la diapositiva como caso de método de intervalo (bracketing)?

a) Minimizar una función escalar \(f(x)\) con \(x\in[a,b]\).  
b) Minimizar un objetivo lineal con todas las variables enteras.  
c) Resolver una igualdad \(h(x)=0\) sin función objetivo.  
d) Maximizar una función de dos variables sin restricciones.

**Clave:** a.

### Q74 — Regresión polinómica como PL
**Origen:** pp. 77–79.

Con observaciones \(x_i,y_i\) fijas, ¿por qué ajustar un polinomio de grado fijado con pérdida \(L_1\) o \(L_\infty\) puede formularse como programación lineal?

a) Porque cada residual es afín en los coeficientes del polinomio y los valores absolutos/máximo se linealizan con auxiliares.  
b) Porque elevar \(x_i\) a potencias convierte los coeficientes en variables enteras.  
c) Porque cualquier polinomio es lineal en \(x\), cualquiera que sea su grado.  
d) Porque la minimización del máximo residual elimina todas las restricciones.

**Clave:** a.

