# 3.5 Programación entera

**Fuente principal:** Tema 3, pp. 81–115 y ejercicios de repaso pp. 159–175.  
**Preguntas relacionadas:** Q25–Q35, Q49–Q50, Q54–Q63, Q69.

## 1. Tipos de variables

- **Programación entera:** las variables de decisión son enteras.
- **Programación lineal entera:** objetivo y restricciones lineales con variables enteras.
- **Programación lineal entera-mixta:** algunas variables son enteras y otras reales (pp. 81, 84).
- **Binarias:** \(x_i\in\{0,1\}\) representan decisiones sí/no.

La solución continua de una relajación sirve como cota y guía de búsqueda, pero no necesariamente es factible para el modelo entero.

## 2. Redondeo no resuelve el problema entero

Las pp. 82–83 comparan óptimos continuos con puntos de la retícula. Redondear coordenadas puede:

1. violar una restricción;
2. producir una solución entera factible que no sea la mejor;
3. perder información de la geometría discreta.

Por eso el valor del óptimo relajado no reemplaza la búsqueda sobre puntos enteros.

## 3. Ramificación y acotación

Se resuelve una relajación lineal. Si una variable entera sale fraccionaria, por ejemplo \(x_i^*=3.4\), se crean dos subproblemas:

\[
x_i\le\lfloor x_i^*\rfloor=3,\qquad x_i\ge\lceil x_i^*\rceil=4.
\]

Cada subproblema hereda las restricciones previas. Se resuelven sus relajaciones, se descartan nodos inviables y se usa la cota del objetivo para podar ramas que no pueden mejorar una solución entera incumbente (pp. 85–94).

### Sentido de las cotas

- En **minimización**, la relajación LP da una cota inferior del valor entero del nodo.
- En **maximización**, la relajación LP da una cota superior.

Una rama solo se poda si esa cota no puede mejorar la incumbente. El ejemplo de las diapositivas maximiza; el pseudocódigo de p. 95 usa linprog en modo de minimización. Para maximizar con un solver que minimiza se cambia el signo del objetivo o se invierte coherentemente el criterio de cota.

### Límites del pseudocódigo de p. 95

El esquema enseña la idea, pero la línea 3 inicializa \(x_{\rm best}\leftarrow x\) con la solución de la relajación LP antes de la comprobación de integralidad de la línea 8. La solución relajada puede ser fraccionaria y, por tanto, no factible para el problema entero. Si se agota la cola sin encontrar una solución entera, la línea 31 puede devolver ese punto fraccionario como \(x_{\rm best}\). El pseudocódigo impreso no trata correctamente el caso de no encontrar una incumbente entera. Esta observación describe el código de la diapositiva; no lo sustituye por una implementación corregida.

Tampoco especifica tolerancia numérica para decidir si una variable es entera ni gestiona explícitamente una relajación inicial inviable/no acotada. La igualdad exacta de coma flotante \(x\in\mathbb Z^n\) no debe implementarse sin tolerancia. Si no se encuentra ninguna solución entera, la respuesta conceptual correcta es informar que no se halló una solución entera, no devolver el óptimo relajado como solución del problema entero.

## 4. Modelado con binarias

Para decisiones:

- exactamente una alternativa: \(\sum_i x_i=1\);
- como máximo una: \(\sum_i x_i\le1\);
- al menos una: \(\sum_i x_i\ge1\);
- \(j\) solo si se elige \(i\): \(x_j\le x_i\) (p. 102).

La última desigualdad permite \(x_i=1,x_j=0\) o ambas 1, pero prohíbe \(x_i=0,x_j=1\).

## 5. Entero acotado con binarias

La diapositiva p. 103 usa

\[
x=y_1+2y_2+\cdots+ny_n,\quad
\sum_{i=1}^{n}y_i\le1,\quad y_i\in\{0,1\}.
\]

Esto codifica \(x\in\{0,1,\ldots,n\}\) mediante selección tipo unaria: como máximo una \(y_i\) puede valer 1. No codifica enteros arbitrarios sin cota ni enteros negativos.

## 6. Modelos clásicos mostrados

- **Mochila:** elegir ítems \(x_i\in\{0,1\}\), maximizar valor \(\sum_i v_ix_i\), limitar peso \(\sum_i w_ix_i\le W\) (p. 101).
- **Dos mochilas:** variables \(x_i,y_i\), dos límites de peso y \(x_i+y_i\le1\) para impedir duplicar un ítem (p. 105).
- **Inversión:** \(x_i=1\) activa una inversión; la suma de desembolsos no supera el presupuesto (p. 107).
- **Cobertura:** abrir estaciones con \(x_j\in\{0,1\}\), minimizar su número y exigir que cada ciudad tenga una estación alcanzable dentro del umbral (p. 110).
- **N reinas:** una binaria por casilla, a lo sumo una reina por fila, columna y diagonal (p. 111).
- **Sudoku:** una binaria por combinación casilla/dígito; restricciones de unicidad en filas, columnas y bloques y fijación de pistas dadas (p. 113).
- **Asignación:** \(x_{ij}=1\) asigna persona \(i\) a tarea \(j\); cada tarea se asigna a una persona y se minimiza el tiempo total (p. 115).

Estos ejemplos se usan para reconocer estructura y restricciones. No se incluyen sus soluciones prácticas.

## 7. Costes fijos y Big-M

Si \(y_i\in\{0,1\}\) activa una actividad con coste fijo, puede usarse \(x_i\le M_i y_i\). Cuando \(y_i=0\), fuerza \(x_i=0\); cuando \(y_i=1\), permite producir hasta \(M_i\). En lotes mínimos, se añade \(x_i\ge L_i y_i\), con \(L_i\) mínimo si se activa.

El ejemplo de vehículos (pp. 168–169) modela que un tipo es viable si se producen al menos 1.000 unidades; el de juguetes (pp. 170–172) liga producción, costes de puesta en marcha y selección de una planta. \(M_i\) debe ser una cota válida, no un número arbitrariamente pequeño.

## 8. Otros modelos de repaso

- Transporte fábrica–centro: cantidades enteras/no negativas, oferta y demanda (pp. 159–160); la fuente tiene discrepancia de capacidad e índices.
- Docencia: cada asignatura se asigna a un profesor, respetando capacidades y prohibiciones (pp. 161–163).
- Tarifas: \(y_i\) activa el coste fijo si se usa una compañía; \(x_i\le200y_i\) liga minutos y uso (pp. 164–165). Q50 pregunta solo por esta relación. La fuente dice «máximo de 200 minutos» pero modela una igualdad de 200, y expresa las tarifas variables en «céntimos» mientras el objetivo las usa como euros; véase el análisis de ambas discrepancias en la auditoría.
- Vehículos: los beneficios se dan como 2.000/3.000/4.000 euros por unidad, pero el objetivo usa coeficientes 2/3/4 y el resultado se expresa en euros; declarar si el objetivo está en miles de euros (pp. 168–169).
- Turnos: \(x_j\) representa personas que empiezan el día \(j\); cada demanda diaria suma los turnos que cubren ese día (pp. 166–167).
- Publicidad: enteros de anuncios, presupuestos, mínimos, máximos y lógica de incompatibilidad (pp. 173–175).

## 9. Preguntas asociadas

Q25–Q35 cubren dominios, relajación, ramificación, cotas y modelos clásicos; Q54–Q63 amplían las construcciones binarias y modelos de repaso; Q69 aborda Big-M. Q49–Q50 y Q59–Q62 aplican el modelado a enunciados.

