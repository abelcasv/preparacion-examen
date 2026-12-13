# Auditoría independiente — Segundo parcial de Optimización y Heurística

**Estado: PRELIMINAR; auditoría de cobertura no concluible.**  
Fecha: 13 de diciembre de 2026.  
Alcance disponible: PDF oficial Tema 3, 175 páginas; PDF de referencia del primer parcial, 9 páginas.

## Dictamen ejecutivo

He revisado las 175 páginas de las diapositivas mediante extracción de texto y revisión visual de todas ellas, incluidos gráficos, tablas, fórmulas, diagramas, pseudocódigo y ejemplos. También he leído las nueve páginas del examen de referencia.

La comparación solicitada **no puede certificarse**: en parcial-2 solo está Tema 3 - Métodos con restricciones.pdf. No están los apuntes de preparación ni el banco de preguntas del segundo parcial. Los apuntes y preguntas disponibles en parcial-1 pertenecen al primer parcial y no sirven como sustitutos. Por tanto:

- La cobertura de apuntes y banco frente a las diapositivas queda **sin verificar**, no «completa» ni «incompleta».
- No atribuyo omisiones o afirmaciones no respaldadas a materiales que no están disponibles.
- No puedo confirmar que los ejercicios prácticos se hayan convertido únicamente en preguntas teóricas.
- El PDF de referencia no incluye clave de respuestas; puedo juzgar la formulación, pero no contrastar sus soluciones con una clave.

Además, el PDF docente contiene errores verificables y ejercicios con condiciones o soluciones incorrectas/incompletas. Se detallan abajo. En consecuencia, este informe es un avance sustantivo, **no una auditoría satisfactoria del conjunto de preparación**. Para cerrar la auditoría se necesitan los apuntes y el banco de segundo parcial y, si existe, la clave de respuestas.

## Inventario comprobado

| Ruta | Contenido | Uso |
|---|---|---|
| ../diapositivas/Tema 3 - Métodos con restricciones.pdf | Fuente oficial, 175 páginas | Revisada completa, texto y visuales |
| ../../parcial-1/preguntas/1 parcial oh (1).pdf | Examen de referencia, 9 páginas | Revisado completo; no contiene respuestas marcadas ni clave |
| ../../parcial-1/diapositivas/Apuntes Introducción.pdf, Apuntes Tema2.pdf, Apuntes Motor Redes Neuronales.pdf | Apuntes de temas del primer parcial | No comparables con Tema 3 |
| Apuntes de Tema 3 y banco del segundo parcial | No encontrados en las carpetas disponibles | Pendientes imprescindibles |

## Cobertura página por página y sección

Cada página de la fuente oficial se revisó visualmente y mediante su texto. El estado de comparación con apuntes/banco es el mismo para todas: **pendiente; esos archivos no están disponibles**. La lista identifica el contenido que debe contrastarse.

### 3.1 Introducción y 3.2 Multiplicadores de Lagrange — páginas 1–21

| Pág. | Contenido |
|---:|---|
| 1 | Portada: Tema 3, métodos de optimización con restricciones. |
| 2 | Índice: introducción, Lagrange, programación lineal, Simplex, entera, penalización y punto interior. |
| 3 | Separador de la sección 3.1. |
| 4 | Forma general: minimizar con restricciones de igualdad/desigualdad; estrategias de resolución. |
| 5 | Restricción acotada y método de intervalo/bracketing; gráfica en [a,b]. |
| 6 | Dos transformaciones de intervalo acotado a variable libre; gráficas de los mapas. |
| 7 | Ejemplo x sin(x) con 2≤x≤6 y función transformada. |
| 8 | Gráficas de función original y transformada; candidatos numéricos. |
| 9 | Sustitución directa para una igualdad lineal y reducción dimensional. |
| 10 | Ejemplo cuadrático con x1+x2+x3=4 y sustitución de x3. |
| 11 | Condiciones de primer orden, solución, Hessiana y valor objetivo. |
| 12 | Separador de la sección 3.2. |
| 13 | Multiplicadores de Lagrange para una igualdad y condición de gradientes paralelos. |
| 14 | Ejemplo geométrico: minimizar x1+x2 sobre una circunferencia. |
| 15 | Segundo ejemplo de superficie/curva de nivel y condición de Lagrange. |
| 16 | Lagrangiano de igualdad y sistema de estacionariedad. |
| 17 | Derivadas del segundo ejemplo y solución numérica indicada. |
| 18 | Lagrangiano con varias igualdades. |
| 19 | Ejercicios: círculo y punto de esfera más próximo a un punto dado. |
| 20 | Ejercicios de igualdad lineal, distancia a intersección de planos y plano/cilindro. |
| 21 | Función bilineal restringida a circunferencia; dos candidatos ilustrados. |

### 3.3 Programación lineal — páginas 22–40

| Pág. | Contenido |
|---:|---|
| 22 | Separador de la sección 3.3. |
| 23 | Definición/formulación de programación lineal. |
| 24 | Semiespacios y convexidad de las restricciones lineales; diagramas de niveles. |
| 25 | Convexidad de la región factible como intersección; polígono y politopo. |
| 26 | Ejemplo 3D con desigualdades y una igualdad; poliedro y objetivo. |
| 27 | Eliminación de x3, proyección de la región factible y candidato óptimo. |
| 28 | Formulación del problema de carpintería. |
| 29 | Región factible, rectas objetivo y solución de carpintería. |
| 30 | Resultados geométricos: óptimo único, múltiples, infinitos o inviabilidad. |
| 31 | Forma estándar: conversión de desigualdades/igualdades a Ax≤b, x≥0. |
| 32 | Variable libre escrita como diferencia de dos variables no negativas. |
| 33 | Holgura/superávit para pasar de desigualdades a igualdades. |
| 34 | Representación matricial mediante variables de holgura. |
| 35 | Ejemplo escalar de conversión de x≥1. |
| 36 | Ejemplo de PL y paso a igualdades con holguras. |
| 37 | Descomposición de variables libres en partes positiva y negativa. |
| 38 | Ejercicios 1–2: forma estándar y forma de igualdad. |
| 39 | Ejercicios 3–4: variables libres y forma de igualdad no negativa. |
| 40 | Ejercicios de modelado de producción y dieta. |

### 3.4 Simplex y miniproyecto de regresión robusta — páginas 41–79

| Pág. | Contenido |
|---:|---|
| 41 | Separador de la sección 3.4. |
| 42 | Simplex como recorrido por vértices para Ax=b, x≥0; bases y no básicas. |
| 43 | Ejercicios lineales con soluciones indicadas. |
| 44 | Producción de tubos, datos de capacidad y solución indicada. |
| 45 | Base/no base, solución básica y xB=AB⁻¹b. |
| 46 | Sistema de ecuaciones asociado a la base. |
| 47 | Eliminación Gauss–Jordan para obtener la solución básica. |
| 48 | Tabla canónica e intercambio de variable básica/no básica. |
| 49 | Elemento de pivote y actualizaciones Gauss–Jordan; factibilidad. |
| 50 | Pseudocódigo de la fase de optimización del Simplex. |
| 51 | Ejercicio de productos con solución numérica impresa. |
| 52 | Fase I: falta de base inicial de holguras. |
| 53 | Fase I como minimización de variables artificiales. |
| 54 | Ejemplo y tabla inicial con artificiales. |
| 55 | Pivote de Fase I y punto factible obtenido. |
| 56 | Fase II: función objetivo original desde punto factible. |
| 57 | Sintaxis y ejemplo de MATLAB linprog. |
| 58 | Ejercicio de PL con variable libre y solución indicada. |
| 59 | Ejercicio de maximización con solución/holguras indicadas. |
| 60 | Electrodomésticos, tabla de horas y solución indicada. |
| 61 | Mezcla de componentes y solución indicada. |
| 62 | Portada del miniproyecto de regresión lineal robusta. |
| 63 | Motivación por valores atípicos; datos de recta y parábola. |
| 64 | Normas L1 y L∞, definiciones y ajuste gráfico comparativo. |
| 65 | Transformación de \|x\|≤b en desigualdades lineales. |
| 66 | Minimizar el valor absoluto de 5x+3 mediante variable auxiliar. |
| 67 | Reformulación lineal de norma L1 de Ax+b. |
| 68 | Reformulación epigráfica de norma L∞ de Ax+b. |
| 69 | Comparación de formulaciones L1 y L∞. |
| 70 | Regresión lineal L1 para (xi,yi) y modelo ax+b. |
| 71 | Variables y matrices para llevar regresión L1 a PL. |
| 72 | Ejercicio de implementación L1, datos y outliers. |
| 73 | Gráficas comparativas de ajuste L1 y L∞. |
| 74 | Planteamiento de regresión L∞. |
| 75 | Variables y matriz de restricciones para regresión L∞. |
| 76 | Ejercicio de implementación L∞. |
| 77 | Generalización del modelo a polinomios. |
| 78 | Gráficas de ajustes polinómicos L1 y L∞. |
| 79 | Planteamiento de regresión robusta N-dimensional. |

### 3.5 Programación entera — páginas 80–115

| Pág. | Contenido |
|---:|---|
| 80 | Separador de la sección 3.5. |
| 81 | Entera, lineal entera y entera-mixta; relajación continua y redondeo. |
| 82 | Óptimo continuo frente a puntos enteros en un ejemplo geométrico. |
| 83 | Ejemplo donde redondear el óptimo continuo no da el óptimo entero. |
| 84 | Forma estándar, forma de igualdad y modelo entero-mixto. |
| 85 | Diagrama de ramificación en variable fraccionaria. |
| 86 | Esquema de branch-and-bound, cola y ramas con piso/techo. |
| 87 | Ejemplo entero de maximización y relajación lineal. |
| 88 | Primera ramificación en x1. |
| 89 | Soluciones de relajaciones de las ramas. |
| 90 | Segunda ramificación en x2. |
| 91 | Relajación factible e inviable de dos ramas. |
| 92 | Tercera ramificación en x1. |
| 93 | Cotas y soluciones de ramas finales. |
| 94 | Árbol completo y solución entera final. |
| 95 | Pseudocódigo de branch-and-bound para minimización. |
| 96 | Sintaxis de MATLAB intlinprog. |
| 97 | Ejemplo entero-mixto y llamada a intlinprog. |
| 98 | Ejercicio de selección con variable binaria. |
| 99 | Ejercicio de producción de muebles. |
| 100 | Enunciado del problema de la mochila. |
| 101 | Datos y formulación binaria de la mochila. |
| 102 | Selección de una, como máximo una, al menos una y dependencia. |
| 103 | Codificación unaria de entero acotado mediante binarias. |
| 104 | Enunciado de dos mochilas. |
| 105 | Formulación de dos mochilas y asignación única por artículo. |
| 106 | Enunciado de inversión de capital. |
| 107 | Modelo binario de inversión. |
| 108 | Cobertura de ciudades para estaciones de bomberos. |
| 109 | Tabla de tiempos entre ciudades. |
| 110 | Modelo de cobertura con binarias y límite de 15 minutos. |
| 111 | N reinas: filas, columnas, diagonales y tablero ilustrativo. |
| 112 | Ejercicio de Sudoku con tableros. |
| 113 | Modelo binario de Sudoku: dígitos, filas, columnas, bloques y celdas dadas. |
| 114 | Enunciado de asignación de tareas a personas. |
| 115 | Modelo de asignación binaria y función de coste. |

### 3.6 Penalización y dualidad — páginas 116–135

| Pág. | Contenido |
|---:|---|
| 116 | Separador de la sección 3.6. |
| 117 | Desigualdad, restricción activa/inactiva y dibujo de gradientes. |
| 118 | Función indicadora infinita de inviabilidad y transición a término de Lagrange. |
| 119 | Lagrangiano de desigualdad y problema primal min–max. |
| 120 | Lagrangiano generalizado para desigualdades e igualdades. |
| 121 | Forma primal/dual, función dual y cota d*≤p*. |
| 122 | Dualidad para minimizar seno con restricción cuadrática. |
| 123 | Concepto de añadir términos de penalización. |
| 124 | Penalización cuadrática para igualdades/desigualdades. |
| 125 | Ejemplo x≥5 y solución penalizada 5−1/(2ρ). |
| 126 | Penalización de igualdad aplicada a circunferencia. |
| 127 | Gráficas de objetivos con varios valores de ρ. |
| 128 | Algoritmo iterativo de penalización y actualización de ρ. |
| 129 | Ejercicio 1 de penalización. |
| 130 | Ejercicio 2 de penalización. |
| 131 | Ejercicio 3 de penalización. |
| 132 | Ejercicio 4 de penalización. |
| 133 | Ejercicio 5 de penalización. |
| 134 | Ejercicio 6 de penalización. |
| 135 | Ejercicio 7 con términos 1/xi^N. |

### 3.7 Punto interior, resumen y repaso — páginas 136–175

| Pág. | Contenido |
|---:|---|
| 136 | Separador de la sección 3.7. |
| 137 | Método barrera, comportamiento límite y propiedades indicadas. |
| 138 | Barrera inversa y logarítmica con gráfica. |
| 139 | Sustitución del problema restringido por objetivo barrera; aumento de ρ. |
| 140 | Ejemplo log-barrera para x≥0. |
| 141 | Ejemplo para intervalo simétrico [−2,2]. |
| 142 | Ejemplo de caja 2D y cuatro barreras logarítmicas. |
| 143 | Pseudocódigo de punto interior. |
| 144 | Sintaxis de MATLAB fmincon y restricciones no lineales. |
| 145 | Ejemplo MATLAB con elipse y parábola. |
| 146 | Ejercicios 1–2 y soluciones numéricas impresas. |
| 147 | Ejercicios 3–4 y soluciones numéricas impresas. |
| 148 | Producción en tres fábricas con costes cuadráticos. |
| 149 | Formulación, Lagrangiano y distribución de producción calculada. |
| 150 | Maximización con x4 en una restricción. |
| 151 | Separador de resumen. |
| 152 | Estrategias y transformaciones: resumen general. |
| 153 | Resumen Simplex, formas y regresión L1/L∞. |
| 154 | Resumen branch-and-bound, binarias, mochila, reinas y Sudoku. |
| 155 | Resumen de Lagrange. |
| 156 | Resumen de penalización y función cuadrática. |
| 157 | Resumen de punto interior y barrera logarítmica. |
| 158 | Separador de ejercicios de repaso. |
| 159 | Transporte de tres fábricas a dos centros: capacidades, demandas y distancias. |
| 160 | Modelo matemático del problema de transporte. |
| 161 | Asignación de cinco asignaturas a cuatro docentes y valoraciones. |
| 162 | Restricciones docentes y regla sobre dos asignaturas. |
| 163 | Modelo binario de asignación docente. |
| 164 | Tarifas telefónicas y costes fijos/variables. |
| 165 | Modelo de minutos y binarias de tarifa fija; solución impresa. |
| 166 | Turnos semanales y demanda de trabajadores por día. |
| 167 | Modelo entero de turnos de cinco días seguidos. |
| 168 | Producción de vehículos, recursos y beneficios. |
| 169 | Modelo de vehículos y solución indicada. |
| 170 | Selección de juguetes y una única planta. |
| 171 | Horas por planta/tipo y capacidades. |
| 172 | Modelo de producción, binarias y Big-M. |
| 173 | Enunciado de campaña publicitaria. |
| 174 | Tabla de anuncios, costes, límites y reglas. |
| 175 | Modelo entero-mixto de anuncios. |

## Omisiones que deben comprobarse en apuntes y banco

No afirmo que estas materias estén omitidas en los apuntes porque esos archivos no están presentes. Son contenidos de la fuente que la comparación debe cubrir expresamente:

1. Problema general; intervalos acotados, transformaciones t[a,b] y s, sustitución directa y reducción dimensional (pp. 4–11).
2. Multiplicadores para una y varias igualdades, sistema del Lagrangiano y ejemplos geométricos (pp. 13–21).
3. Convexidad, forma estándar, variable libre, holgura/superávit (pp. 23–40).
4. Base, soluciones básicas, pivote, prueba de razón, optimalidad, Fase I y linprog (pp. 42–57).
5. Formulaciones L1 y L∞, regresión lineal/polinómica/N-dimensional y representación matricial (pp. 63–79).
6. Relajación continua, límites del redondeo, programación entera/mixta, branch-and-bound e intlinprog (pp. 81–97).
7. Modelado binario: selección, dependencia, mochila, cobertura, reinas, Sudoku, asignación e inversión (pp. 98–115).
8. Restricciones activas/inactivas, Lagrangiano generalizado, primal/dual y cota débil, penalización (pp. 117–128).
9. Barreras inversa/logarítmica, dominio interior, algoritmo y fmincon (pp. 137–145).
10. Lectura teórica de transporte, asignación, tarifas con coste fijo, turnos, producción con lotes mínimos y anuncios (pp. 159–175).

El banco de segundo parcial deberá evaluarse en la siguiente pasada para detectar qué puntos no pregunta, si sus distractores están respaldados y si las soluciones son únicas y correctas. Esa evaluación está pendiente, no inferida.

## Errores matemáticos, conceptuales y de formulación

«En la diapositiva» reproduce el contenido del PDF docente. «Comprobación del auditor» es análisis matemático; no debe atribuirse como explicación adicional del profesor.

| Pág. | En la diapositiva | Comprobación del auditor / corrección |
|---:|---|---|
| 6–8 | Se ofrecen dos transformaciones de a≤x≤b. | La transformación racional de p. 6 no es uno-a-uno: distintos valores de x̂ pueden representar el mismo x, como ilustra p. 8. La sigmoide solo toma valores en (a,b), no alcanza extremos de la restricción cerrada. Si el óptimo está en a o b, la reformulación tiene un ínfimo límite, no minimizador finito en x̂. Explicitarlo. |
| 13, 16–18 | «El mínimo se encuentra cuando» ∇f=λ∇h; se «minimiza el Lagrangiano». | Son condiciones necesarias de primer orden bajo regularidad, no suficientes para mínimo local/global. Mencionar regularidad del gradiente/Jacobiano y comprobación de segundo orden/candidatos. «Minimizar el Lagrangiano» es impreciso: se buscan puntos estacionarios respecto a x y λ. |
| 17 | Se da un único candidato numérico. | Sin justificar comparación global/segundo orden, la igualdad de Lagrange solo acredita estacionariedad. Aclarar si es solución local/global o candidato. |
| 42, 45 | Se presenta una base de m componentes y n−m ceros en cada vértice. | Se presupone rango fila completo de A y una base no singular. En degeneración puede haber más de n−m componentes nulas. Añadir hipótesis y distinguir ceros de básicas positivas. |
| 49–50 | La salida de fila se elige con min_p(b_p/a_pq≥0). | El test estándar exige a_pq>0 además de razón admisible. La condición impresa no basta: con b_p=0 y a_pq<0, la razón también es 0, pero el pivote puede perder factibilidad. Corregir el test. El pseudocódigo tampoco trata ausencia de fila saliente (no acotación) ni ciclos por degeneración. |
| 52–55 | Fase I minimiza suma de artificiales para encontrar factibilidad. | Falta la decisión explícita: óptimo positivo implica inviabilidad; si es cero, iniciar Fase II y retirar/gestionar artificiales que sigan básicas. Aclarar filas con lado derecho negativo. |
| 63–79 | El apartado se llama «Regresión lineal robusta» y presenta L1, L∞ y outliers. | Las formulaciones son LP. Aclaración matemática: L1 limita influencia relativa de errores grandes frente a mínimos cuadrados; L∞ minimiza el peor residual y puede quedar dominada por un outlier. No presentar ambas como igual de resistentes a outliers. Aclaración del auditor, no afirmación del profesor. |
| 86–95 | Branch-and-bound mediante relajaciones y cola. | El pseudocódigo p. 95 minimiza (linprog(c,...), poda con y<y_best), mientras el ejemplo maximiza. Explicar cambio de signo/cotas. x∈Z^n no es test numérico implementable sin tolerancia; faltan casos LP inviable/no acotado y ausencia de solución entera. Especificar selección de nodo y cota. En p. 87 el punto fraccionario de la relajación se llama x*; etiquetarlo como óptimo relajado. |
| 103 | x=y1+2y2+…+ny_n, sum yi≤1. | Codificación válida solo para entero acotado x∈{0,…,n}; no codifica entero general o negativo. Declarar dominio y exclusión mutua. |
| 117–121 | Se dibuja restricción activa/inactiva; aparecen Lagrangiano primal/dual. | Para gi(x)≤0, KKT requiere μi≥0, factibilidad, complementariedad μi gi(x)=0 y estacionariedad; los multiplicadores de igualdad λj son libres. El dibujo sugiere actividad, pero no se escribe el sistema. Dualidad solo da d*≤p*; no extrapolar igualdad sin hipótesis. Aclaración matemática del auditor. |
| 118–119 | Se reemplaza barrera infinita por μg(x), después se maximiza en μ≥0. | f+μg con μ fijo no es por sí solo penalización exterior que excluya toda violación. La equivalencia de la indicadora se recupera mediante supremo sobre μ≥0 de p. 119. No enseñar p. 118 como si bastara minimizar esa expresión a multiplicador fijo. |
| 125, 128 | Penalización cuadrática y actualización de ρ. | x*=5−1/(2ρ) es correcta para ρ>0, pero inviable (x*<5) para todo ρ finito. Señalar que aproxima y que ρ→∞ puede causar mal condicionamiento; p. 128 no verifica factibilidad/convergencia, solo fija iteraciones. |
| 135 | Minimizar N sum_i 1/xi^N con sum_i xi²≤10. | No se declara xi>0. Si N es impar, el objetivo puede tender a −∞ cuando xi→0−; si xi=0, no está definido. Añadir dominio positivo si esa era la intención. |
| 137–143 | Barreras y algoritmo de punto interior. | La barrera es finita en interior estricto gi(x)<0 y requiere punto estrictamente factible. No se discuten igualdad no lineal/ausencia de punto interior ni problemas numéricos al crecer ρ. El lazo p. 143 no usa N_iter declarado y no comprueba factibilidad/objetivo. |
| 145 | Se define f=@(x)… y se llama fmincon(fun,…). | Error de código: fun no se define; pasar f o definir fun. |
| 144–147 | Sintaxis de fmincon y ejercicios no lineales. | fmincon es un optimizador local; en problemas no convexos, la salida numérica no certifica por sí sola el óptimo global. Declarar el alcance de las soluciones impresas. Aclaración del auditor. |
| 146, ej. 1 | Min x2(5+x1), x1x2≥5, x1²+x2²≤20; x*=(4.3198,1.1575). | Faltan x1,x2≥0. El factible (−4,−1.5) da objetivo −1.5, menor que el objetivo positivo de la solución impresa. No es óptimo global del problema escrito. Añadir no negatividad si se quería restringir a rama positiva o corregir respuesta. |
| 147, ej. 3 | 0.1x1−x2>1; x*=(−0.7143,1.074). | No es factible: 0.1(−0.7143)−1.074≈−1.1454, no >1. Revisar signo/enunciado/solución y si el estricto > debe ser ≥. |
| 150, ej. 6 | Restricción incluye x4²; solución x*=(x1,x2,x3). | Inconsistencia dimensional: declarar x4 y dominio y dar x4* si procede, o quitar x4². Los tres términos impresos suman aproximadamente 3; x4=0 la haría factible. |
| 26, 27, 29, 31, 35, 38, 39, 43, 65, 66, 156 | Pie de página indica «… / 173». | El PDF contiene 175 páginas. Corregir los once pies de página. |
| 160 | Enunciado: tres fábricas con capacidades 1.000, 1.500 y 2.000; dos centros. | El modelo pone capacidad de C en 1.200, en conflicto con 2.000. Además declara i=1,2 y j=1,2,3 aunque hay tres fábricas y dos centros (el objetivo sí usa j=1,2). Corregir capacidad a 2.000 y declarar i=1,2,3; j=1,2. |
| 168–169 | La tabla da beneficios unitarios 2.000, 3.000 y 4.000 euros; el modelo usa 2, 3 y 4. | La solución 6.000.000 euros es coherente si el objetivo está expresado en miles de euros, pero el cambio de escala no se declara. Etiquetar unidades o usar coeficientes 2.000, 3.000 y 4.000. |
| 164–165 | Enunciado dice 0,25/0,21/0,22 «céntimos» por minuto; objetivo usa esos valores en euros. | Inconsistencia de unidades por factor 100 si «céntimos» es literal. Si se querían euros/min (25/21/22 céntimos), escribirlo así; de otro modo convertir céntimos a euros. La solución de 62 euros solo corresponde a tasas en euros. |

### Observaciones visuales

- Las gráficas pp. 5–8 muestran el mapeo de intervalos y que el primer mapeo no es inyectivo; la sigmoide excluye los extremos.
- Las pp. 14–15/19–21 ilustran tangencia/candidatos de Lagrange; no sustituyen regularidad ni suficiencia.
- Las pp. 24–30 ilustran semiespacios y convexidad; el punto y valor factible de p. 26–27 son coherentes.
- La tabla p. 50 merece corregirse antes de memorizar/codificar Simplex.
- Las pp. 63–78 deben distinguir pérdida L1 y peor error L∞.
- El árbol p. 94 es coherente con el ejemplo; p. 95 requiere aclarar min/max.
- Los modelos de transporte y teléfonos (pp. 159–165) no concuerdan plenamente con sus enunciados.

## Revisión del PDF de preguntas de referencia

El examen contiene **48 preguntas con signo de interrogación** y no presenta solucionario ni respuestas marcadas. También contiene una afirmación sobre Gradiente Conjugado/Polak–Ribière sin alternativas, y una pregunta de verdadero/falso con el par de opciones repetido. Como pertenece al primer parcial, esto caracteriza el formato de referencia; **no valida el banco del segundo parcial**.

| Página | Pregunta/defecto | Evaluación |
|---:|---|---|
| 1 | Métodos que adaptan learning rate: Adam, Gradiente Conjugado, RMSProp, «todas». | Ambigua si «learning rate» incluye el paso de búsqueda de métodos CG; distinguir adaptación por coordenada de tamaño de paso por búsqueda lineal. |
| 1–2 | Bisección con varios mínimos y algoritmo de cambio de signo. | Falta declarar unimodalidad/intervalo de acotamiento y si se pregunta por raíz de derivada o mínimo global. |
| 2 | Datos necesarios para Newton. | Gradiente+Hessiana es la intención. Aclarar Newton de optimización y cuándo se evalúa f para línea/parada. |
| 2 | «Einstein-Hosselhauer» frente a Newton en cuadrática. | Newton es la respuesta bajo Hessiana definida positiva; el distractor no está definido en el PDF. Confirmar que no sea errata. |
| 3 | Parada de Sección Dorada con tolerancia y máximo de iteraciones. | Aceptable si el algoritmo de clase usa ambas salvaguardas; precisar la convención enseñada. |
| 3 | «Búsqueda de Intervalo Mínimo» y «Cambio de Signo». | Se reutilizan distractores entre preguntas; terminología no definida aquí. Incluir algoritmo o esquema. |
| 4 | Búsqueda exacta: Polak–Ribière o Gradiente Conjugado. | Dos respuestas defendibles: PR es variante de CG no lineal y ambas pueden usar búsqueda exacta. Reformular. |
| 4 | Bisección frente a sección dorada: «más rápida y fácil». | Ambigua: depende del coste por evaluación y disponibilidad de derivada; «fácil» es subjetivo. |
| 4 | Implicación de convexidad para existencia/número de extremos. | Ninguna opción expresa resultado preciso. Convexidad no garantiza existencia sin hipótesis; todo mínimo local de función convexa es global, aunque puede haber varios minimizadores. Reescribir. |
| 4 | Ventaja de Newton: convergencia cuadrática. | Correcta solo localmente, bajo regularidad y punto inicial suficientemente próximo; incluir contexto. |
| 4–5 | Ventajas de SGD y «todas». | «Más preciso y robusto» no es ventaja general de SGD, así que «todas» es falsa. «Más rápido/menos memoria» y «más flexible» requieren contexto. |
| 5 | Fórmula de Newton. | La opción vectorial C aparece como x(k+1)=x(k)−H⁻¹f(x(k)), sin gradiente. Debe ser x(k+1)=x(k)−H(x(k))⁻¹∇f(x(k)); como está impresa no hay fórmula vectorial correcta. |
| 5 | Ajuste común de tasa: reducir exponencialmente o mantener constante. | Ambas estrategias son comunes; no hay respuesta única sin contexto. |
| 5 | Definición de convexidad. | La idea es correcta, pero se duplican dos veces las opciones «Verdadero/Falso». |
| 6 | Propiedad de f' cuando hay mínimo en (a,b). | Ninguna alternativa es condición necesaria general. En mínimo interior diferenciable se requiere f'(x*)=0; no es necesario que el signo cambie (función constante). |
| 6 | Afirmación de que paso de CG es exacto y PR lo calcula «con otro algoritmo». | Afirmación sin pregunta ni opciones; precisar la búsqueda de línea supuesta. |
| 7 | Ventaja de CG frente a máximo descenso. | La intención (menos iteraciones para cuadráticas SPD con búsqueda exacta) es defendible; declarar ese caso. |
| 7 | Búsqueda aproximada. | En general adecuada, pero evitar garantías absolutas y especificar Wolfe/Armijo si se evalúan. |
| 8 | Si Newton no converge: cambiar punto inicial o método. | Ambas acciones son razonables; respuesta no única. |
| 8 | Resultado numérico de RMSProp. | No indica beta/decay, epsilon, iteraciones, parada ni variante; no es reproducible. |
| 8 | Parada de búsqueda de intervalo mínimo: f(c)>f(b) y/o máximo de iteraciones. | Sin definir a,b,c y el algoritmo, no se puede comprobar el criterio; precisar el significado del OR. |
| 8–9 | Ventaja de aproximada frente a exacta. | «En general menos evaluaciones» puede ser la intención, no una garantía uniforme. Evitar duplicidad con p. 1. |

Parecen bien orientadas, con las salvedades señaladas, las preguntas de Hessiana definida positiva como condición suficiente en punto crítico, BFGS sin Hessiana exacta por iteración, Adam/RMSProp, gradiente como dirección de máxima subida, direcciones A-conjugadas para A SPD, región factible, convexidad de círculo/polígono, Fibonacci con presupuesto conocido, AdaGrad y corrección de sesgo de Adam. No hay clave para confirmar las respuestas que esperaba el docente.

## Preguntas adicionales candidatas para el banco del segundo parcial

Estas propuestas salen solo de las diapositivas; no afirmo que falten del banco porque ese archivo no se aportó. La respuesta esperada se incluye para evitar ambigüedad.

1. **Variable libre.** ¿Cómo se representa xk∈R en forma no negativa?  
   **Respuesta:** xk=xk⁺−xk⁻, con ambas partes no negativas.
2. **Restricción ≥.** ¿Cómo se convierte Ax≥b a forma ≤?  
   **Respuesta:** −Ax≤−b.
3. **Holgura.** ¿Qué se agrega a Ax≤b para obtener igualdad?  
   **Respuesta:** s≥0 y Ax+s=b.
4. **Simplex.** ¿Qué condición cumple una fila en la prueba de razón al entrar la columna q?  
   **Respuesta:** apq>0; elegir la menor razón admisible bp/apq.
5. **Fase I.** ¿Qué significa un óptimo positivo de la suma de artificiales?  
   **Respuesta:** El sistema original es inviable.
6. **Redondeo.** ¿Por qué redondear el óptimo LP puede fallar en programación entera?  
   **Respuesta:** Puede violar restricciones y no garantiza el óptimo entero.
7. **Branch-and-bound.** En minimización, ¿cuándo se poda una rama por cota?  
   **Respuesta:** Cuando su cota inferior no puede mejorar la incumbente; mantener esa convención de forma consistente.
8. **Binarias.** ¿Qué desigualdad codifica «xj=1 solo si xi=1»?  
   **Respuesta:** xj≤xi para binarias.
9. **Mochila.** ¿Qué representa xi∈{0,1}?  
   **Respuesta:** Seleccionar/no seleccionar; el peso no supera capacidad y se maximiza valor.
10. **Norma L1.** ¿Qué auxiliares linealizan el residual ri?  
    **Respuesta:** ri≤si, −ri≤si, si≥0; minimizar suma si.
11. **Norma L∞.** ¿Cómo se modela el máximo residual absoluto?  
    **Respuesta:** Minimizar t con −t≤ri≤t para todo i.
12. **Penalización.** En x≥5, ¿la solución penalizada cumple la restricción para ρ finito?  
    **Respuesta:** No; x*=5−1/(2ρ)<5, y se aproxima al borde al aumentar ρ.
13. **Barrera logarítmica.** Para gi(x)≤0, ¿dónde es finita −log(−gi(x))?  
    **Respuesta:** En el interior estricto gi(x)<0.
14. **Dualidad.** ¿Qué relación de valores da la cota débil del problema de minimización?  
    **Respuesta:** d*≤p*; no afirmar igualdad sin hipótesis adicionales.
15. **MATLAB.** En fmincon, ¿qué significan c y ceq en una restricción no lineal?  
    **Respuesta:** c(x)≤0 y ceq(x)=0.

## Correcciones necesarias antes de certificar el paquete

### Material docente

- Corregir el test de pivote Simplex en p. 50 y especificar qué ocurre si no hay fila saliente.
- Completar Fase I con el test de inviabilidad y tratamiento de artificiales; declarar hipótesis de rango/base.
- Añadir regularidad y suficiencia a Lagrange, y μ≥0/complementariedad a desigualdades; precisar hipótesis de dualidad.
- Aclarar extremos en transformaciones de intervalo, dominio positivo de p. 135 y límites de penalización/barrera.
- Corregir fun en p. 145; enunciado/solución p. 146; restricción/respuesta p. 147; x4 en p. 150; modelo p. 160; unidades pp. 164–165.
- Corregir los once pies de página que indican 173 en un PDF de 175 páginas.

### Apuntes y banco del segundo parcial (pendientes de recibir)

- Elaborar cobertura página/diapositiva y verificarla una vez estén disponibles.
- Separar afirmaciones del profesor de aclaraciones externas; retirar o justificar afirmaciones sin respaldo.
- Contrastar fórmulas, algoritmos, condiciones, limitaciones y visuales.
- Revisar cada opción/distractor y clave con una solución independiente; exigir respuesta única.
- Etiquetar preguntas extraídas de ejercicios como teoría o como cálculo/código.
- Verificar representación de todos los bloques temáticos enumerados arriba.

## Conclusión

**La auditoría solicitada queda abierta.** Ya está terminada la revisión independiente de la fuente oficial y del examen de referencia; los hallazgos disponibles están documentados aquí. No se puede afirmar cobertura total ni ausencia de omisiones en apuntes/banco del segundo parcial mientras esos archivos no estén presentes. Las correcciones listadas son necesarias antes de presentar el paquete como libre de errores. Los documentos originales no se modificaron.
