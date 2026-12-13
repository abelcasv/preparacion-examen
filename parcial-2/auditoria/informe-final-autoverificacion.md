# Informe final de autoverificación

**Estado:** paquete de preparación teórica revisado y trazado; erratas de las diapositivas aisladas y corregidas en la interpretación de estudio.  
**Fuente principal:** Tema 3 - Métodos con restricciones.pdf, 175 páginas.  
**Referencia de estilo:** 1 parcial oh (1).pdf, 9 páginas, sin solucionario oficial.  
**Fecha de revisión:** 13 de diciembre de 2026.

## Alcance e inventario

En las carpetas disponibles estaban los PDF originales del segundo parcial y los materiales del primer parcial. No se hallaron apuntes ni un banco existente del segundo parcial. En respuesta al encargo adjunto se construyó un paquete teórico nuevo, sin alterar los PDF ni el informe preliminar previo.

Se revisaron las 175 páginas de Tema 3 en texto y visualmente, incluyendo fórmulas, gráficas, diagramas, tablas, algoritmos, código, ejemplos, portada/separadores y los ejercicios de repaso. También se revisaron las nueve páginas del examen de referencia. La matriz registra una fila consecutiva por cada página y explica por qué las páginas de navegación no añaden teoría independiente.

## Entregables verificados

- Ocho archivos de apuntes alineados con las secciones oficiales 3.1–3.7.
- Banco por tema con **74 preguntas originales**, cuatro alternativas y una clave por pregunta.
- Selección integradora de **16 preguntas globales**, enlazadas mediante identificadores estables.
- Soluciones razonadas para las 74 preguntas, explicando la alternativa correcta y cada uno de los tres distractores.
- Matriz de cobertura con **175 filas de página**, referencias a apuntes y preguntas y observaciones de erratas.
- Matriz de conceptos con asignación a preguntas y estado de atribución.
- Registro de correcciones verificadas frente a la fuente.
- README con índice y orden de estudio.

## Cobertura por sección

| Bloque | Páginas | Cobertura de estudio | Preguntas |
|---|---:|---|---:|
| Introducción y transformaciones | 1–11 | Problema restringido, mapas de intervalo, sustitución y Hessiana reducida | Q01–Q03, Q47, Q51, Q71, Q73 |
| Multiplicadores de Lagrange | 12–21 | Una/varias igualdades, lectura geométrica, estacionariedad y ejemplos | Q04–Q05, Q47 |
| Programación lineal | 22–40 | Linealidad, convexidad, geometría, forma estándar, holguras y modelado | Q06–Q10, Q52, Q70 |
| Simplex | 41–61 | Base, factibilidad, pivote, razón, optimalidad, Fase I/II y formulación | Q11–Q18, Q46, Q53 |
| Regresión robusta | 62–79 | L1/L∞, valores absolutos, epígrafes, ajuste lineal/polinómico y outliers | Q19–Q24, Q74 |
| Programación entera | 80–115 y 159–175 | Relajación, poda, cotas, binarias, mochila, cobertura, asignación, turnos, Big-M y lógica | Q25–Q35, Q46, Q48–Q50, Q54–Q63, Q68–Q69 |
| Penalización y dualidad | 116–135 | Indicador, Lagrangiano, primal/dual, cota débil y penalización | Q36–Q40, Q44, Q64–Q65 |
| Punto interior y síntesis | 136–158 | Barreras, dominio, parámetro, parada, fmincon y repaso | Q41–Q48, Q66–Q67 |

La columna de página de la [matriz completa](matriz-cobertura-175-paginas.md) da el cruce más fino; no se usa el resumen por secciones como sustituto de la trazabilidad página a página.

## Comprobaciones de fórmulas y conceptos

Se volvió a derivar independientemente la cuadrática de pp. 10–11. La Hessiana literal es \(\begin{bmatrix}4&2\\2&6\end{bmatrix}\); la diapositiva imprime la mitad \(\begin{bmatrix}2&1\\1&3\end{bmatrix}\) bajo la etiqueta H. Ambas son definidas positivas, así que la conclusión de mínimo único se mantiene. Esta errata adicional se incorporó en apuntes, pregunta y registro de fuente.

Se comprobaron los signos y dominios de: sustitución de desigualdades, holguras/superávit, descomposición de variables libres, prueba de razón del Simplex, factibilidad de Fase I, cotas min/max en branch-and-bound, epígrafes L1/L∞, activación binaria, complementariedad, penalización, barreras y convención \(c(x)\le0\), \(c_{\rm eq}(x)=0\). Las correcciones o precisiones que no aparecen literalmente en las diapositivas están etiquetadas como aclaraciones del auditor.

## Verificación estructural del banco

Se comprobó automáticamente que:

- existen exactamente los identificadores Q01–Q74, sin duplicados;
- cada pregunta tiene cuatro opciones a)–d) y una clave;
- cada identificador tiene una solución correspondiente;
- todas las soluciones comentan a), b), c) y d);
- las 74 claves de soluciones coinciden con las claves del banco;
- las 16 preguntas globales corresponden a preguntas existentes;
- la matriz contiene exactamente las páginas 1–175, en orden y sin huecos.

La comprobación estructural se complementó con resolución matemática independiente y lectura de cada distractor. Una coincidencia de claves no sustituye ese razonamiento; las razones están escritas pregunta por pregunta en [soluciones razonadas](../preguntas/soluciones-razonadas.md).

## Segunda pasada en busca de omisiones

La segunda pasada revisó expresamente los conceptos que podían quedar ocultos en páginas visuales o de ejercicios: mapa racional y sigmoide; geometría de óptimos; degeneración; prueba de razón y Fase I; matrices de regresión; N reinas/Sudoku; selección como máximo/mínimo/exactamente una; dos mochilas; restricciones de asignación docente; turnos rotativos de cinco días; lotes mínimos; selección de una planta; dependencia lógica entre anuncios; costes/unidades; ejercicio cuadrático de producción; y los defectos del ejemplo de barrera y ejercicios no lineales.

Se añadieron preguntas específicas para el bracketing de p. 5, polinomios de pp. 77–79, degeneración, reglas de modelos binarios, parada de barrera, costes marginales y Hessiana reducida. Las páginas de ejercicios se utilizan solo para conceptos/modelado; no se entregan soluciones numéricas completas ni implementaciones.

**Omisiones detectadas y cerradas durante la preparación:** la primera versión del banco dejaba sin pregunta propia la transformación racional, degeneración, alternativas binarias “a lo sumo/al menos una”, las dos mochilas, N reinas/Sudoku, asignación docente, turnos, lote mínimo, selección de planta, incompatibilidad publicitaria, condición de parada de barrera, polinomios y búsqueda por intervalo. Se añadieron Q51–Q74 y sus soluciones. La omisión de dominio de p. 135 y las inconsistencias de pp. 146–147 y 150 no se convierten en hechos de estudio: quedan señaladas y excluidas como respuestas fiables.

## Errores de fuente y correcciones aplicadas al estudio

El registro documenta y comprueba, entre otros:

- las transformaciones de intervalo y sus extremos (pp. 6–8);
- la matriz Hessiana escalada a la mitad en p. 11;
- hipótesis de Lagrange y límites de la conclusión de primer orden (pp. 13–18);
- hipótesis de base/degeneración (pp. 42, 45);
- condición incompleta del test de razón y ausencia de caso no acotado (pp. 49–50);
- criterio de salida de Fase I (pp. 52–56);
- mezcla de convención de maximización/minimización en branch-and-bound (pp. 87–95);
- dominio de codificación unaria (p. 103);
- diferencia entre indicador, multiplicador y KKT completo (pp. 117–121);
- factibilidad finita de la penalización y dominio ausente (pp. 125–128, 135);
- punto estrictamente factible y variable/criterio de parada de barrera (pp. 137–143);
- identificador indefinido en fmincon y restricciones/soluciones incompatibles (pp. 144–150);
- numeración interna errónea y discrepancias de índices, unidades y escalas (pp. 26–175, según detalle).

Las erratas que tienen una reparación matemática inequívoca se corrigen en el material de estudio. Donde no se puede conocer la intención original —por ejemplo, las restricciones omitidas de p. 146, el signo conflictivo de p. 147 o la variable \(x_4\) de p. 150— la salida impresa queda expresamente excluida como respuesta válida; no se inventa una “corrección del profesor”.

## Estilo del examen de referencia

El examen de primer parcial presenta 48 preguntas con signo de interrogación, cuatro alternativas frecuentes y mezcla de definiciones, algoritmos, fórmulas y cálculos cortos. No tiene respuestas oficiales marcadas. Se detectaron preguntas ambiguas o incompletas sobre bisección, learning rate, búsqueda exacta/CG, convexidad, Newton, tasa de aprendizaje, fórmula de Newton vectorial, RMSProp y criterios de parada. El análisis y las limitaciones están detallados en [errores y correcciones de fuente](errores-y-correcciones-fuente.md). No se presume la clave que quiso el docente.

## Correcciones necesarias y límites que permanecen

**En los documentos de preparación:** se corrigieron las fórmulas verificables, se añadieron los conceptos que no tenían pregunta específica y se aclararon las atribuciones. No se encontraron errores de clave o distractores con segunda respuesta defendible tras las revisiones registradas.

**En los PDF oficiales:** permanecen intactos, conforme a la instrucción. Hay erratas visibles cuya intención no se puede resolver solo con el documento. Para esas páginas, estudia la regla matemática indicada en la auditoría y no uses la respuesta numérica impresa como verdad. Se requiere confirmación del profesor únicamente si se necesita saber cuál era el enunciado original pretendido.

**Incertidumbre de examen:** no se puede garantizar la distribución real de preguntas ni que toda precisión externa del auditor coincida con el énfasis del docente. Por eso el paquete separa contenido literal, corrección matemática, aclaración externa e inferencia de examen. No se utilizó información externa como si fuese una afirmación del profesor.

## Dictamen

La preparación teórica nueva queda **aprobada para estudio con las salvedades de fuente claramente aisladas**: cobertura completa trazada, preguntas con clave única revisadas y soluciones justificadas. No se certifica que los PDF del profesor estén libres de errores ni se afirma cuál era la intención detrás de los enunciados defectuosos; esas limitaciones quedan visibles y no contaminan las respuestas del banco.
