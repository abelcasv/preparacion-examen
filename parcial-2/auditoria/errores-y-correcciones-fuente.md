# Auditoría de errores, correcciones y límites de atribución

## Convención de lectura

- **En la fuente / contenido del profesor:** describe fielmente lo que se imprime; no se ha modificado el PDF.
- **Corrección del auditor:** comprobación matemática independiente.
- **Interpretación de estudio:** regla segura aplicada en los apuntes y preguntas de este paquete.
- **Posible examen:** posibilidad razonable, no predicción ni atribución al profesor.

Los PDF originales permanecen intactos. Las correcciones siguientes solo se aplican al material de estudio creado aquí.

## Hallazgos comprobados en Tema 3

### 1. Transformaciones de un intervalo — pp. 6–8

**Fuente:** se presentan un mapa racional y uno sigmoide para \(a\le x\le b\), con gráficas del mapa y de la función transformada.

**Corrección del auditor:** el mapa
\[
t_{a,b}(\hat x)=\frac{a+b}{2}+\frac{b-a}{2}\frac{2\hat x}{1+\hat x^2}
\]
tiene imagen \([a,b]\), alcanza los extremos en \(\hat x=\pm1\), pero no es inyectivo. El mapa sigmoide
\[
s_{a,b}(\hat x)=a+\frac{b-a}{1+e^{-\hat x}}
\]
solo tiene imagen \((a,b)\) para argumentos finitos.

**Estudio:** no afirmar que la sigmoide cubre los extremos ni que el mapa racional es uno-a-uno. Si el mínimo del intervalo cerrado está en un extremo, la sigmoide no lo alcanza en un valor transformado finito. Esto último es una aclaración matemática del auditor.

**Posible examen:** rangos, extremos, inyectividad y efecto de la reparametrización.

### 2. Lagrange para igualdades — pp. 13–18

**Fuente:** condición \(\nabla f(x)=\lambda\nabla h(x)\), Lagrangiano para una igualdad y extensión a varias; p. 17 da un candidato numérico.

**Corrección del auditor:** la condición de Lagrange es necesaria para un extremo local solo bajo regularidad pertinente; por sí sola no certifica mínimo local ni global. “Minimizar el Lagrangiano” es abreviatura imprecisa si se entiende como minimización ordinaria simultánea sobre \(x,\lambda\): se buscan puntos estacionarios en \(x\) y factibles en \(\lambda\). Un candidato numérico requiere comparar candidatos o comprobar curvatura para clasificarlo.

**Estudio:** aprender el sistema y la lectura geométrica, sin atribuir suficiencia a la ecuación. En p. 11 sí se calcula una Hessiana reducida positiva definida para el ejemplo concreto tras sustitución.

**Posible examen:** sistema de primer orden, multiplicadores y diferencia entre condición necesaria y suficiente. La regularidad se etiqueta como aclaración del auditor.

**Errata adicional verificada en p. 11:** después de sustituir \(x_3=4-x_1-x_2\), la función es \(\phi=x_1^2+2x_2^2+(4-x_1-x_2)^2\). Su Hessiana matemática exacta es \(\nabla^2\phi=\begin{bmatrix}4&2\\2&6\end{bmatrix}\). La diapositiva la rotula \(H\), pero imprime \(\begin{bmatrix}2&1\\1&3\end{bmatrix}\), la mitad de la matriz de segundas derivadas. Ambas son definidas positivas (determinantes 20 y 5), así que la conclusión de mínimo único sigue siendo correcta; la matriz y determinante impresos no son la Hessiana literal. Los apuntes y Q71 usan la Hessiana derivada y señalan la discrepancia.

### 3. Bases y degeneración — pp. 42, 45

**Fuente:** se elige una base de \(m\) variables y se fijan las restantes en cero.

**Corrección del auditor:** hace falta rango fila completo y submatriz básica cuadrada no singular. La solución es factible si \(A_B^{-1}b\ge0\). En una solución básica degenerada una variable básica puede ser cero, por lo que puede haber más de \(n-m\) componentes nulas.

**Estudio:** distinguir “no básica” de “básica con valor cero”. La presentación expone el caso típico, sin desarrollar degeneración.

### 4. Test de razón del Simplex — pp. 49–50

**Fuente:** el pseudocódigo escoge una columna entrante mejorante y expresa la fila saliente mediante una razón \(b_p/a_{pq}\ge0\).

**Corrección del auditor:** en la tabla canónica de la presentación y con \(x_B\ge0\), deben considerarse solo filas con \(a_{pq}>0\) y elegirse la menor razón admisible \(b_p/a_{pq}\). Una razón no negativa por sí sola no basta: puede incluir un denominador negativo y perder factibilidad al pivotear. Si ninguna fila tiene coeficiente positivo en la columna mejorante, no hay variable saliente y el objetivo mejora sin límite en esa dirección.

**Estudio:** usar el signo \(a_{pq}>0\), la razón mínima y el diagnóstico de no acotación. El signo del coste reducido depende de la convención; aquí la fuente usa minimización y escoge coste reducido negativo.

**Posible examen:** punto muy examinable porque el test impreso es insuficiente.

### 5. Fase I/Fase II — pp. 52–56

**Fuente:** se agregan artificiales y se minimiza su suma para hallar una base factible; después se retorna al objetivo original.

**Corrección del auditor:** óptimo de Fase I positivo implica inviabilidad; óptimo cero permite iniciar Fase II una vez retiradas o gestionadas artificiales residuales. Los lados derechos negativos deben normalizarse coherentemente antes de construir una base.

**Estudio:** Fase I busca factibilidad, no el óptimo original. Estas reglas completan matemáticamente el esquema impreso.

### 6. Branch-and-bound y convención min/max — pp. 85–97

**Fuente:** el árbol pp. 87–94 maximiza; el pseudocódigo p. 95 llama a un solucionador en modo de minimización y compara la cota con una incumbente bajo esa convención.

**Corrección del auditor:** en minimización la relajación da cota inferior y se poda cuando no puede mejorar la incumbente; en maximización se usa cota superior. Se puede invertir el objetivo cambiando su signo. En p. 87 el punto fraccionario es el óptimo de la relajación, no una solución entera óptima.

El esquema no especifica tolerancia numérica para probar integridad ni desarrolla todos los estados: relajación inviable/no acotada o ausencia de solución entera. La igualdad exacta en coma flotante no es un test robusto.

**Estudio:** separar el ejemplo de maximización del pseudocódigo de minimización; no mezclar los signos de poda.

### 7. Codificación unaria — p. 103

**Fuente:** \(x=y_1+2y_2+\cdots+ny_n\), \(y_i\in\{0,1\}\), con \(\sum_i y_i\le1\).

**Corrección del auditor:** representa solo \(x\in\{0,1,\ldots,n\}\), no un entero sin cota ni un entero negativo.

**Estudio:** declarar el dominio acotado y la selección de como máximo un peso.

### 8. Desigualdades, dualidad y KKT — pp. 117–121

**Fuente:** se ilustra una restricción activa/inactiva, se presenta el Lagrangiano de desigualdad, primal/dual y la cota \(d^*\le p^*\).

**Corrección del auditor:** para \(g_i(x)\le0\), las condiciones KKT usuales incluyen factibilidad, \(\mu_i\ge0\), estacionariedad y \(\mu_i g_i(x)=0\); multiplicadores de igualdad libres. Las diapositivas no reúnen el sistema completo. Dualidad débil no garantiza igualdad de óptimos; dualidad fuerte requiere hipótesis adicionales.

**Estudio:** no atribuir al profesor una lista completa de KKT ni afirmar \(d^*=p^*\) en todo problema. Q64 se marca como aclaración matemática externa.

### 9. Indicador de inviabilidad y multiplicadores — pp. 118–119

**Fuente:** la función ideal vale infinito fuera del conjunto factible; se relaciona con \(f(x)+\mu g(x)\) y maximización sobre \(\mu\ge0\).

**Corrección del auditor:** un multiplicador fijo finito no hace infinito el coste de toda violación. La representación indicadora se recupera mediante el supremo sobre multiplicadores no negativos, no sustituyendo el indicador por un término de Lagrange con \(\mu\) fijo.

**Estudio:** distinguir indicador exacto, Lagrangiano y penalización cuadrática.

### 10. Penalización cuadrática — pp. 123–128

**Fuente:** se penalizan igualdades y desigualdades; en p. 125 para \(x\ge5\) se da \(x_\rho=5-1/(2\rho)\); en p. 128 se duplica \(\rho\) durante iteraciones prefijadas.

**Corrección del auditor:** la fórmula es correcta para \(\rho>0\), pero \(x_\rho<5\) para todo \(\rho\) finito; es inviable y se aproxima a la frontera al crecer \(\rho\). El pseudocódigo no prueba factibilidad ni aporta una regla completa de convergencia. Penalizaciones grandes pueden causar mal condicionamiento: aclaración numérica, no frase literal de la diapositiva.

**Estudio:** penalización cuadrática no fuerza factibilidad exacta a parámetro finito.

### 11. Dominio del ejercicio con potencias — p. 135

**Fuente:** el objetivo incluye \(1/x_i^N\) con una restricción sobre \(\sum_i x_i^2\), pero no declara \(x_i>0\).

**Corrección del auditor:** el objetivo no está definido en \(x_i=0\); para \(N\) impar, permitir negativos puede hacer que el objetivo tienda a \(-\infty\) cuando \(x_i\to0^-\). El dominio positivo parece necesario para la intención de barrera, pero no puede insertarse como si estuviera impreso.

**Estudio:** registrar la omisión de dominio y no usar el problema literal como ejemplo completamente especificado.

### 12. Barreras y pseudocódigo — pp. 137–143

**Fuente:** barreras inversa/logarítmica, objetivo \(f+p_{\rm barrier}/\rho\), aumento de \(\rho\), criterio de cambio entre iteraciones y declaración de \(N_{\rm iter}\).

**Corrección del auditor:** \(-\log(-g(x))\) solo es finita cuando \(g(x)<0\); se requiere punto estrictamente factible. En el bucle impreso, \(N_{\rm iter}\) no se utiliza y no se comprueba explícitamente el residuo de restricciones. Al aumentar \(\rho\), disminuye el peso \(1/\rho\).

**Estudio:** distinguir requisito de dominio y prueba de parada mostrada. La dificultad de hallar el punto interior no está desarrollada por las diapositivas.

### 13. fmincon — pp. 144–145

**Fuente:** p. 144 separa restricciones no lineales \(c(x)\le0\) y \(c_{\rm eq}(x)=0\). P. 145 define la función como f, pero la llamada usa fun.

**Corrección del auditor:** fun no está definido en el fragmento; la llamada debe usar el nombre definido o declarar el identificador faltante. Además, una salida de un optimizador local en problema no convexo no certifica optimalidad global.

**Estudio:** aprender la convención de restricciones y no copiar la llamada sin corregir la variable. La naturaleza local es aclaración del auditor.

### 14. Ejercicios con soluciones impresas — pp. 146–150

**p. 146, ejercicio 1. Fuente:** minimizar \(x_2(5+x_1)\), con \(x_1x_2\ge5\), \(x_1^2+x_2^2\le20\); se imprime \((4.3198,1.1575)\).

**Corrección del auditor:** no se declaran \(x_1,x_2\ge0\). El punto \((-4,-1.5)\) satisface las dos restricciones impresas: producto \(6\ge5\), cuadrados suman \(18.25\le20\), y el objetivo es \(-1.5\), menor que el objetivo positivo del punto impreso. Por tanto, el punto impreso no es óptimo global del problema tal como aparece. Añadir no negatividad sería una posible intención, no una corrección que se pueda asumir.

**p. 147, ejercicio 3. Fuente:** aparece \(0.1x_1-x_2>1\) y se imprime \((-0.7143,1.074)\).

**Corrección del auditor:** el lado izquierdo en ese punto es aproximadamente \(-1.1454\), que no satisface \(>1\). Signo, enunciado o respuesta requiere revisión; no memorizarlo como punto factible.

La desigualdad estricta \(>1\) también define una región abierta en esa frontera; aunque se corrigiera el punto, habría que comprobar si el ínfimo se alcanza antes de llamar “solución óptima” a un punto del borde.

**p. 150, ejercicio 6. Fuente:** una restricción incluye \(x_4^2\), pero el vector de solución impreso tiene solo \(x_1,x_2,x_3\).

**Corrección del auditor:** hay inconsistencia dimensional. Declarar \(x_4\) y su dominio o quitar el término; no hay evidencia para determinar cuál era la intención.

**Estudio:** extraer dominios, restricciones y métodos, no tratar las salidas impresas como soluciones certificadas.

### 15. Numeración interna del PDF — pp. 26, 27, 29, 31, 35, 38, 39, 43, 65, 66 y 156

**Fuente:** los pies de página indican “/173”, aunque el archivo PDF tiene 175 páginas.

**Corrección del auditor:** error de numeración, no matemático. La matriz usa el índice real 1–175.

### 16. Transporte — pp. 159–160

**Fuente:** el enunciado da tres fábricas con capacidades 1.000, 1.500 y 2.000, y dos centros con demandas 2.300 y 1.400. El modelo usa 1.200 para C e índices \(i=1,2\), \(j=1,2,3\), aunque hay tres fábricas/dos centros y el objetivo suma dos centros.

**Corrección del auditor:** texto y modelo discrepan. La dimensión consistente con el enunciado y objetivo es \(i=1,2,3\), \(j=1,2\); revisar la oferta de C (2.000 según el enunciado, 1.200 en el modelo). No elegir silenciosamente un dato.

**Estudio:** capacidades como \(\sum_jx_{ij}\le\) oferta y demandas como \(\sum_ix_{ij}\ge d_j\), manteniendo registrada la cifra en conflicto.

### 17. Máximo de minutos y unidades de tarifas — pp. 164–165

**Fuente:** p. 164 presenta tarifas variables de 0,25/0,21/0,22 «céntimos» por minuto y dice que el cliente establece un **límite máximo** de 200 minutos. P. 165 minimiza \(0{,}25x_1+0{,}21x_2+0{,}22x_3+16y_1+25y_2+18y_3\) y exige \(x_1+x_2+x_3=200\); la solución impresa asigna los 200 minutos a Vodafone y declara 62 euros.

**Corrección del auditor — dos discrepancias distintas:**

1. «Como máximo 200» se representa por \(x_1+x_2+x_3\le200\); la igualdad impresa exige exactamente 200. No son equivalentes. En el modelo sin una demanda mínima de llamadas ni obligación de usar el servicio, con tarifas positivas y variables no negativas, el problema con \(x_1+x_2+x_3\le200\) permite \(x_i=0,y_i=0\) y coste cero. No se puede inferir del PDF si el profesor pretendía imponer exactamente 200 minutos o incluir una demanda mínima omitida.
2. Si «céntimos» se toma literalmente, los coeficientes de coste en euros son 0,0025/0,0021/0,0022 por minuto. Con exactamente 200 minutos y el coste fijo solo al activar una compañía, Telefónica sería la opción más barata: \(16+200(0{,}0025)=16{,}50\) euros. El valor de 62 euros corresponde a las tasas tratadas como euros por minuto (25/21/22 céntimos), no a 0,25/0,21/0,22 céntimos. Si el máximo literal se mantiene sin demanda mínima, el coste mínimo sigue siendo cero al no realizar llamadas.

**Estudio:** distinguir el enunciado («máximo») del modelo impreso (igualdad) y conservar visible la discrepancia de unidades. Q50 solo pregunta por la ligadura lógica \(x_i\le M_i y_i\); no valida la ecuación de total de minutos, las unidades ni la solución impresa. No se altera la fuente ni se atribuye una intención al profesor.

### 18. Escala de beneficios — pp. 168–169

**Fuente:** beneficios tabulados de 2.000, 3.000 y 4.000 euros por vehículo; objetivo usa coeficientes 2, 3 y 4 y reporta 6.000.000 euros.

**Corrección del auditor:** el resultado concuerda si el objetivo está en miles de euros, pero no se declara la escala. Alternativamente, usar coeficientes 2.000, 3.000, 4.000 en euros.

**Estudio:** declarar unidad del objetivo y del valor óptimo.

### 19. Constante del coste de producción — pp. 148–149

**Fuente:** p. 148 define los costes como \((3x^2+200)+(y^2+400)+(2z^2+300)\), cuya suma constante es 900. P. 149 escribe en el modelo \(3x^2+y^2+2z^2+1100\).

**Comprobación del auditor:** hay una diferencia de 200 en la constante. En la distribución impresa \((x,y,z)=(200,600,300)\), el coste a partir del enunciado de p. 148 es 660.900; el modelo con +1100 daría 661.100. Como la constante no depende de las variables, no cambia las derivadas, el punto estacionario ni Q72, que pregunta solo por la igualdad de costes marginales.

**Estudio:** usar el objetivo sin constante para derivar Q72 y no memorizar el total de p. 149 como si coincidiera con los costes de p. 148. Se documenta el error sin cambiar el PDF.

### 20. Incumbente inicial en branch-and-bound — p. 95

**Fuente:** la línea 1 obtiene \([x,y]\) con la relajación LP; la línea 3 fija \(x_{\rm best}\leftarrow x\); la comprobación de integralidad aparece después, en la línea 8; la línea 31 devuelve \(x_{\rm best}\).

**Problema identificado:** la solución de la relajación pertenece al conjunto factible relajado, no necesariamente al conjunto factible entero. Si tras procesar la cola no se encuentra ninguna solución entera factible que reemplace la inicialización, el pseudocódigo puede devolver esa solución fraccionaria como «mejor». Por ello, el esquema no maneja correctamente el caso de que no haya incumbente entera. También deja sin especificar los estados de relajación inicial inviable/no acotada y una tolerancia numérica para integralidad.

**Aclaración del auditor:** es un análisis del orden literal del pseudocódigo, no una corrección silenciosa de la diapositiva. Conceptualmente, solo una solución factible entera puede ser incumbente; si termina la búsqueda sin encontrar una, debe informarse que no se encontró solución entera, no devolver el punto relajado como solución del problema entero.

**Estudio:** Q26 combina el papel de la relajación y esta limitación concreta. La nota distingue expresamente el algoritmo impreso de la interpretación correcta.

## Revisión del PDF de referencia del primer parcial

El examen tiene 9 páginas, 48 signos de interrogación, una afirmación sin alternativas y no incluye respuestas oficiales marcadas. Se utilizó para estudiar forma y estilo, no para inferir una clave.

| Páginas | Defecto o ambigüedad | Tratamiento en el banco nuevo |
|---|---|---|
| 1–2 | Bisección y varios mínimos sin hipótesis claras de intervalo/unimodalidad; “learning rate” mezcla posible adaptación por coordenada con búsqueda lineal de CG. | Las nuevas preguntas declaran método, dominio y convención. |
| 2 | Distractor “Einstein-Hosselhauer” no definido. | No se reutiliza sin fuente. |
| 4 | Búsqueda exacta puede asociarse a CG o Polak–Ribière; “más rápida/fácil” entre bisección y sección dorada depende del contexto. | Evitar comparaciones sin condiciones. |
| 4 | Convexidad no asegura existencia/unicidad; convergencia cuadrática de Newton requiere hipótesis locales. | No hacer garantías universales. |
| 4–5 | “Todas” incluye la ventaja general falsa de que SGD es más preciso/robusto. | Cada distractor se refuta por propiedad concreta. |
| 5 | Fórmula vectorial de Newton omite el gradiente; opciones verdadero/falso de convexidad duplicadas. | Fórmulas nuevas verificadas dimensional y algebraicamente. |
| 5–6 | Tasa puede reducirse o mantenerse; pregunta de derivada en mínimo no ofrece \(f'(x^*)=0\). | No crear falsa unicidad; enunciar condición completa. |
| 6–8 | Afirmación de CG/Polak–Ribière sin alternativas; fallo de Newton admite cambiar inicio o método. | Preguntas nuevas con respuesta única. |
| 8 | RMSProp no indica parámetros suficientes; criterio de intervalo mínimo usa símbolos no definidos. | No inventar datos ausentes ni presentar cálculo no reproducible. |
| 8–9 | Comparación “aproximada vs exacta” duplicada y formulada como absoluta. | Comparaciones centradas en una propiedad concreta. |

El análisis extendido se conserva en [el informe preliminar](informe-auditoria-preliminar-segundo-parcial.md).

## Lista de correcciones necesarias para estudiar con seguridad

- Usa la Hessiana derivada \(\begin{bmatrix}4&2\\2&6\end{bmatrix}\) en p. 11; la matriz impresa es la mitad, aunque conserva positividad.
- En Simplex, filtra filas por \(a_{pq}>0\), aplica la razón mínima y diagnostica no acotación si no hay fila saliente.
- Completa la interpretación de Fase I: mínimo positivo significa inviabilidad; mínimo cero permite pasar al objetivo original después de gestionar artificiales.
- Distingue la relajación LP del óptimo entero y cambia coherentemente el signo/cota entre minimización y maximización en branch-and-bound.
- Trata la codificación unaria como dominio acotado \(0,\ldots,n\); no la generalices a todo entero.
- Separa KKT/complementariedad y condiciones de dualidad fuerte como aclaraciones matemáticas, no como listas literales de las diapositivas.
- No atribuyas factibilidad exacta a penalizaciones cuadráticas finitas; una barrera logarítmica exige interior estricto.
- En p. 135 declara dominio positivo solo como interpretación correctiva; no asumas que está escrito.
- No uses como respuestas válidas las salidas incompatibles de pp. 146–147 ni el vector dimensionalmente inconsistente de p. 150.
- En transporte, usa \(i=1,2,3\), \(j=1,2\), y conserva visible el conflicto 2.000/1.200 de la capacidad C.
- Aclara las unidades telefónicas (euros por minuto frente a céntimos) y la escala de los beneficios de vehículos.
- En pp. 164–165, no confundas el máximo de 200 minutos con la igualdad de 200 del modelo; Q50 solo evalúa la ligadura de activación.
- En pp. 148–149, los costes suman 900 de constante, aunque p. 149 imprime 1100; el error no altera los costes marginales de Q72, pero sí el coste total.
- En p. 95, no trates la solución de relajación asignada inicialmente a \(x_{\rm best}\) como incumbente entera; el pseudocódigo puede devolverla fraccionaria si no halla una solución entera.
- Ignora “/173” como contador de página: el PDF tiene 175 páginas.
- No asumas una clave del examen de referencia; no existe una clave oficial en los archivos.

Las preguntas Q51–Q74 se añadieron para cubrir conceptos sin pregunta propia en el primer banco de preparación. El banco final no mantiene preguntas con dos respuestas defendibles tras la corrección de la incompatibilidad binaria de Q63; cada pregunta tiene razonamiento de todos sus distractores.

## Resultado

Las observaciones matemáticas del informe preliminar se retienen solo donde la fuente y el cálculo las sostienen. Los errores fuente no se corrigen dentro de los PDF originales. El material de estudio aplica las correcciones de forma visible y con atribución separada.
