# Preguntas globales

Selección integradora del banco principal. Se conservan los mismos identificadores para enlazar cada pregunta con su razonamiento detallado en [soluciones-razonadas.md](soluciones-razonadas.md). Las aclaraciones externas aparecen marcadas como tales.

## Q44 — Penalización frente a barrera
**Origen:** pp. 124–142.

¿Cuál diferencia conceptual está ilustrada por los ejemplos?

a) La penalización cuadrática puede aceptar un minimizador inviable finito; la barrera logarítmica se define en el interior estricto.  
b) Ambas fuerzan factibilidad exacta en cada parámetro finito.  
c) La barrera hace finito el coste fuera de la región y la penalización lo hace infinito.  
d) Ninguna modifica la función objetivo.

**Clave:** a.

## Q45 — Restricciones de fmincon
**Origen:** p. 144.

En la convención de la diapositiva para restricciones no lineales, ¿qué deben satisfacer las salidas?

a) \(c(x)\le0\) y \(c_{\rm eq}(x)=0\).  
b) \(c(x)=0\) y \(c_{\rm eq}(x)\le0\).  
c) Ambas deben ser estrictamente positivas.  
d) Solo se admite una igualdad.

**Clave:** a.

## Q46 — Elegir familia de método
**Origen:** pp. 42, 85–97, 152–157.

¿Qué correspondencia con los métodos del tema es correcta?

a) Simplex: PL continua; branch-and-bound: decisiones enteras/mixtas.  
b) Simplex: únicamente problemas no lineales; Lagrange: variables binarias.  
c) Punto interior: solo programación entera; penalización: solo regresión \(L_1\).  
d) Branch-and-bound: solo problemas sin restricciones.

**Clave:** a.

## Q47 — Sustitución y Lagrange
**Origen:** pp. 9–18.

¿Qué comparación entre sustitución directa y Lagrange es correcta?

a) La sustitución puede eliminar una igualdad si se despeja una variable; Lagrange conserva la restricción e introduce multiplicador(es).  
b) Lagrange solo funciona si no hay restricciones.  
c) Sustitución siempre reduce a un problema lineal.  
d) Ambos métodos eliminan variables enteras por redondeo.

**Clave:** a.

## Q48 — Cotas en branch-and-bound
**Origen:** pp. 86–95.

¿Qué regla es coherente al podar por cota?

a) Para minimización, usar cota inferior; para maximización, cota superior.  
b) Usar siempre cota superior tanto en min como en max.  
c) Podar cualquier nodo fraccionario sin resolver su relajación.  
d) Redondear la cota del nodo al entero más cercano.

**Clave:** a.

## Q49 — Índices de transporte
**Origen:** pp. 159–160; formulación corregida del enunciado.

Un modelo tiene tres fábricas y dos centros. Si \(x_{ij}\) es el envío desde fábrica \(i\) a centro \(j\), ¿qué dominios de índices corresponden?

a) \(i=1,2,3\) y \(j=1,2\).  
b) \(i=1,2\) y \(j=1,2,3\).  
c) \(i=1,2,3\) y \(j=1,2,3\).  
d) \(i=1\) y \(j=1,2\).

**Clave:** a.

## Q50 — Activación de tarifa fija
**Origen:** pp. 164–165.

Tomando solo el enlace lógico de activación del ejemplo (sin validar la ecuación del total de minutos ni las unidades tarifarias, que discrepan entre las pp. 164–165), si \(x_i\ge0\) son minutos en compañía \(i\), \(y_i\) indica uso y hay tarifa fija, ¿qué forma liga minutos y activación?

a) Añadir coste fijo \(F_i y_i\) al objetivo y \(x_i\le M_i y_i\).  
b) Restar \(F_i y_i\) y permitir \(x_i>0\) cuando \(y_i=0\).  
c) Imponer \(x_i=y_i\) para que los minutos sean binarios.  
d) Quitar \(y_i\) y cobrar tarifa fija a todas las compañías.

**Clave:** a.

## Q52 — Región factible y conjunto óptimo
**Origen:** pp. 24–30.

¿Qué afirmación es correcta al interpretar los dibujos de programación lineal?

a) Una región factible no acotada obliga a que el objetivo tenga infinitos óptimos.  
b) Que la región factible tenga infinitos puntos no implica que haya infinitos óptimos.  
c) Todo problema factible tiene un único óptimo.  
d) La convexidad de la región garantiza que el mínimo existe y es único.

**Clave:** b.

## Q56 — No duplicar un objeto entre dos mochilas
**Origen:** pp. 104–105.

Con binarias \(x_i,y_i\) que indican si el objeto \(i\) va a la primera o a la segunda mochila, ¿qué impide ponerlo en ambas?

a) \(x_i+y_i\le1\).  
b) \(x_i+y_i\ge1\).  
c) \(x_i=y_i=1\).  
d) \(x_i,y_i\in\mathbb R\) sin cotas.

**Clave:** a.

## Q59 — Asignación docente: restricciones del reglamento
**Origen:** pp. 161–163.

¿Qué combinación refleja las reglas explícitas del ejemplo de asignación?

a) Cada asignatura se asigna a una persona; P1 recibe exactamente una; P2, P3 y P4 reciben entre una y dos; P3 no recibe A1 ni A2.  
b) Cada profesor recibe exactamente una asignatura y las asignaturas se pueden compartir.  
c) P3 debe impartir A1 y A2, y P1 no puede enseñar.  
d) Se permite dejar asignaturas sin cubrir si sube la valoración.

**Clave:** a.

## Q61 — Lote mínimo con variable de activación
**Origen:** pp. 168–169.

Para \(x_i\ge0\), producir unidades de un modelo solo si \(y_i=1\), y exigir un lote mínimo \(L_i\) cuando se activa, ¿qué pareja de ligaduras sirve junto con \(y_i\) binaria?

a) \(x_i\le U_i y_i\) y \(x_i\ge L_i y_i\).  
b) \(x_i\ge U_i y_i\) y \(x_i\le L_i y_i\).  
c) \(x_i=U_i+L_i\), independientemente de \(y_i\).  
d) \(y_i\le x_i\), sin ninguna cota superior.

**Clave:** a.

## Q63 — Incompatibilidad entre dos tipos de anuncio
**Origen:** pp. 173–175.

Con \(x_2\) como anuncios de TV nocturna, \(x_3\) como anuncios de periódico y \(y\in\{0,1\}\), ¿qué ligaduras impiden contratar ambos tipos a la vez?

a) \(x_3\le25y,\ x_2\le10(1-y)\).  
b) \(x_3\ge25y,\ x_2\ge10(1-y)\).  
c) \(x_2+x_3=1\).  
d) \(x_2\le10y,\ x_3\le25y\), que permite ambos positivos cuando \(y=1\).

**Clave:** a.

## Q64 — Complementariedad para desigualdades
**Origen:** pp. 117–120; aclaración matemática del auditor.

Para \(g_i(x)\le0\), ¿qué condición de complementariedad aparece en las condiciones KKT?

a) \(\mu_i g_i(x)=0\), con \(\mu_i\ge0\).  
b) \(\mu_i+g_i(x)=1\), con \(\mu_i\) entero.  
c) \(g_i(x)>0\) para todo \(i\).  
d) \(\mu_i g_i(x)=1\) para cada restricción.

**Clave:** a. **Es aclaración matemática**, no un sistema completo escrito literalmente en las diapositivas.

## Q67 — Parada del pseudocódigo de punto interior
**Origen:** p. 143.

¿Qué magnitud usa el pseudocódigo mostrado como criterio de parada?

a) El cambio \(\delta=\|x_{\rm nuevo}-x_{\rm anterior}\|_2\) frente a \(\varepsilon\).  
b) La suma de variables enteras.  
c) El número de restricciones activas, que debe ser cero.  
d) El residuo dual, aunque no se calcule.

**Clave:** a. La diapositiva declara \(N_{\rm iter}\), pero el bucle impreso no lo usa.

## Q71 — Curvatura reducida tras sustitución
**Origen:** pp. 10–11; se usa la Hessiana corregida por el auditor.

Al derivar la función reducida del ejemplo, se obtiene $H_\phi=\begin{bmatrix}4&2\\2&6\end{bmatrix}$. ¿Qué implica su definida positividad para el punto estacionario?

a) El punto estacionario es el mínimo único de la cuadrática reducida.  
b) El punto es necesariamente un máximo local.  
c) La restricción original deja de cumplirse.  
d) La Hessiana no aporta información sobre el tipo de extremo.

**Clave:** a.

## Q72 — Costes marginales en la asignación de producción
**Origen:** pp. 148–149.

Para minimizar \(3x^2+y^2+2z^2\) sujeto a \(x+y+z=1100\), ¿qué igualdad de primer orden resulta en el punto interior de Lagrange?

a) \(6x=2y=4z=\lambda\).  
b) \(3x=y=2z=1100\).  
c) \(x=y=z\) necesariamente.  
d) \(6x+2y+4z=0\).

**Clave:** a.
