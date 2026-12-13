# Soluciones razonadas del banco tipo test

Cada inciso indica por qué la clave es correcta y por qué cada distractor no lo es. Las aclaraciones del auditor se identifican como tales; no se atribuyen al profesor. Referencias de página: PDF oficial de Tema 3.

## Q01–Q24

### Q01 — b
- a) Incorrecta: intercambia los papeles de igualdades y desigualdades.
- b) Correcta: la formulación de p. 4 separa \(h_i(x)=0\) de \(g_j(x)\le0\).
- c) Incorrecta: \(x\ge0\) es solo una posible restricción de dominio, no la forma general.
- d) Incorrecta: convierte la función objetivo en restricción y minimiza una restricción.

### Q02 — b
- a) Incorrecta: para \(\hat x\) finito la sigmoide no alcanza ninguno de los extremos.
- b) Correcta: \(0<(1+e^{-\hat x})^{-1}<1\), así que la imagen es el intervalo abierto \((a,b)\).
- c) Incorrecta: el escalado y traslado la mantienen entre \(a\) y \(b\).
- d) Incorrecta: solo coincide con \([0,1]\) cuando \(a=0,b=1\), y aun así no alcanza los extremos.

### Q03 — a
- a) Correcta: solo se puede despejar \(x_n\) al dividir por \(c_n\ne0\).
- b) Incorrecta: con \(c_n=0\), esa variable desaparece de la igualdad.
- c) Incorrecta: no se requiere que los coeficientes sean positivos.
- d) Incorrecta: el despeje depende de la igualdad, no de la linealidad del objetivo.

### Q04 — b
- a) Incorrecta: ignora la restricción y solo sería la estacionariedad del problema sin ella.
- b) Correcta: junto con \(h(x)=0\), la condición de gradientes paralelos es la ecuación de Lagrange bajo regularidad.
- c) Incorrecta: igualar valores de función no es la condición de primer orden.
- d) Incorrecta: la relación no es perpendicularidad; el gradiente de \(f\) es paralelo al normal \(\nabla h\).

### Q05 — b
- a) Incorrecta: el producto de multiplicadores no representa la suma de restricciones independientes.
- b) Correcta: es la convención \(\mathcal L=f-\sum_i\lambda_i h_i\) de p. 18.
- c) Incorrecta: omite multiplicadores y no pondera restricciones por separado.
- d) Incorrecta: multiplica la función objetivo repetidamente y elimina las restricciones.

### Q06 — b
- a) Incorrecta: todas las restricciones deben ser lineales también.
- b) Correcta: objetivo y restricciones lineales definen una PL; los dominios se declaran aparte.
- c) Incorrecta: las variables enteras corresponden a una PL entera/mixta.
- d) Incorrecta: una función cuadrática no es objetivo lineal.

### Q07 — a
- a) Correcta: cada semiespacio definido por una desigualdad lineal es convexo y la intersección conserva convexidad.
- b) Incorrecta: una función lineal puede tener múltiples óptimos o no tener óptimo finito.
- c) Incorrecta: un poliedro puede ser no acotado.
- d) Incorrecta: las restricciones no eliminan necesariamente los puntos interiores.

### Q08 — b
- a) Incorrecta: cambia el signo solo del lado derecho y no conserva equivalencia.
- b) Correcta: multiplicar ambos lados de \(Ax\ge b\) por \(-1\) invierte el sentido: \(-Ax\le-b\).
- c) Incorrecta: al multiplicar por \(-1\) también debe invertirse la desigualdad.
- d) Incorrecta: convierte una desigualdad en igualdad y altera el conjunto factible.

### Q09 — b
- a) Incorrecta: el signo de la variable y la igualdad no codifican la holgura no negativa usual.
- b) Correcta: \(s=b-Ax\ge0\), equivalente a \(Ax\le b\).
- c) Incorrecta: \(s\le0\) permitiría que \(Ax>b\).
- d) Incorrecta: \(Ax=b\) restringe a la frontera, no a toda la desigualdad.

### Q10 — b
- a) Incorrecta: una suma de dos no negativos solo representa valores no negativos.
- b) Correcta: todo real puede escribirse como parte positiva menos parte negativa, ambas no negativas.
- c) Incorrecta: la condición \(x_k^-\le0\) contradice su no negatividad salvo en cero.
- d) Incorrecta: una variable binaria no representa una variable real libre.

### Q11 — b
- a) Incorrecta: intercambia las definiciones de básicas y no básicas.
- b) Correcta: fijadas las no básicas a cero, se resuelve \(A_Bx_B=b\) con \(A_B\) no singular.
- c) Incorrecta: la solución depende de las columnas de la base, no solo de \(b\).
- d) Incorrecta: \(A\) puede ser rectangular; se invierte la submatriz básica cuadrada.

### Q12 — a
- a) Correcta: el pivote introduce una no básica, expulsa una básica y actualiza la tabla con operaciones de fila.
- b) Incorrecta: la función objetivo no se sustituye por la suma de restricciones.
- c) Incorrecta: Simplex resuelve PL continua; no impone integridad.
- d) Incorrecta: no se puede eliminar una restricción sin preservar equivalencia.

### Q13 — a
- a) Correcta: con la convención de minimización usada en la tabla, costes reducidos no negativos indican que ninguna variable no básica mejora el objetivo.
- b) Incorrecta: las variables básicas pueden ser positivas en el óptimo.
- c) Incorrecta: un coste reducido negativo señala una dirección de mejora con esta convención.
- d) Incorrecta: la cantidad de filas no determina optimalidad.

### Q14 — b
- a) Incorrecta: usar coeficientes negativos no limita el aumento factible de la variable entrante.
- b) Correcta: solo \(a_{pq}>0\) limita el paso manteniendo \(x_B\ge0\); se elige la menor razón admisible.
- c) Incorrecta: un coeficiente nulo no define un límite mediante el cociente.
- d) Incorrecta: un pivote arbitrario puede producir variables básicas negativas.

### Q15 — b
- a) Incorrecta: ausencia de límite en la dirección de mejora no demuestra inviabilidad; ya se parte de una solución factible.
- b) Correcta: si no hay coeficiente limitante positivo, la variable entrante puede crecer sin que una básica llegue a cero, por lo que el objetivo mejora sin cota.
- c) Incorrecta: la columna fue elegida precisamente por mejorar el objetivo.
- d) Incorrecta: añadir artificiales no soluciona la falta de cota de una dirección factible.

### Q16 — a
- a) Correcta: si el mínimo de la suma de artificiales sigue positivo, las restricciones originales no admiten un punto factible.
- b) Incorrecta: el valor positivo no significa multiplicidad de óptimos.
- c) Incorrecta: Fase II usa el objetivo original y solo se inicia tras lograr valor cero.
- d) Incorrecta: la conclusión es sobre factibilidad, no sobre integridad.

### Q17 — b
- a) Incorrecta: valor cero de Fase I acredita factibilidad, no optimalidad del objetivo original.
- b) Correcta: se conserva la solución factible original, se retiran/gestionan artificiales residuales y se restaura el objetivo original.
- c) Incorrecta: mantener el objetivo artificial no resolvería el problema original.
- d) Incorrecta: redondear no es un paso del método Simplex.

### Q18 — a
- a) Correcta: Fase II optimiza el objetivo original desde una base factible.
- b) Incorrecta: la suma de artificiales sirve para encontrar factibilidad en Fase I.
- c) Incorrecta: la suma de básicas no es el objetivo planteado.
- d) Incorrecta: el número de restricciones no es un objetivo de optimización.

### Q19 — b
- a) Incorrecta: esa es la norma \(L_\infty\).
- b) Correcta: \(\|r\|_1=\sum_i|r_i|\).
- c) Incorrecta: es suma de cuadrados, no norma \(L_1\).
- d) Incorrecta: puede no ser real y omite valores absolutos.

### Q20 — b
- a) Incorrecta: suma con signo permite cancelaciones y no es norma \(L_\infty\).
- b) Correcta: \(\|r\|_\infty=\max_i|r_i|\), el peor error absoluto.
- c) Incorrecta: penaliza parámetros y no corresponde al residuo máximo.
- d) Incorrecta: el número de observaciones no mide el tamaño del residuo.

### Q21 — a
- a) Correcta: ambas desigualdades equivalen a \(-s_i\le r_i\le s_i\), con \(s_i\ge0\).
- b) Incorrecta: impone igualdad y signo incompatibles con una cota absoluta general.
- c) Incorrecta: no acota el valor absoluto por \(s_i\).
- d) Incorrecta: \(r_i^2\le s_i\) modela una cota cuadrática distinta.

### Q22 — a
- a) Correcta: cada residual es \(ax_i+b-y_i\) y \(L_1\) suma sus magnitudes.
- b) Incorrecta: omite valor absoluto y no minimiza el máximo error absoluto.
- c) Incorrecta: no mide discrepancia con los datos \(y_i\).
- d) Incorrecta: no contiene los parámetros ni residuos del ajuste.

### Q23 — a
- a) Correcta: las dos desigualdades equivalen a que cada residual absoluto no supere \(t\); minimizar \(t\) minimiza el máximo.
- b) Incorrecta: \(t_i\) no queda relacionado con los residuos.
- c) Incorrecta: minimizar solo \(b\) no controla los errores.
- d) Incorrecta: exige ajuste exacto, normalmente imposible con datos inconsistentes.

### Q24 — a
- a) Correcta: distingue suma de errores absolutos de máximo error absoluto.
- b) Incorrecta: ninguna de las dos formulaciones es suma de cuadrados.
- c) Incorrecta: el máximo puede quedar dominado por un valor atípico; no elimina su influencia.
- d) Incorrecta: \(L_1\) admite datos ruidosos y minimiza sus residuos absolutos.

## Q25–Q50

### Q25 — b
- a) Incorrecta: no habría variables enteras.
- b) Correcta: el modelo mixto combina variables enteras y reales, manteniendo objetivo/restricciones lineales.
- c) Incorrecta: una función no lineal queda fuera de programación lineal entera-mixta.
- d) Incorrecta: puede haber muchas variables y restricciones, no solo binarias.

### Q26 — b
- a) Incorrecta: relajar la integralidad amplía el conjunto factible; el óptimo relajado puede ser fraccionario.
- b) Correcta: la relajación proporciona una cota, pero su solución no necesariamente es factible para el problema entero. En p. 95, además, el pseudocódigo asigna esa solución a \(x_{\rm best}\) antes de comprobar integralidad; si la cola se agota sin hallar una solución entera, puede devolver el punto fraccionario inicial. Es una lectura crítica del pseudocódigo impreso, no una versión corregida del algoritmo.
- c) Incorrecta: que el óptimo de la relajación sea fraccionario no demuestra que no existan soluciones enteras factibles.
- d) Incorrecta: guardar la solución relajada como \(x_{\rm best}\) no la modifica ni la hace entera.
- **Atribución:** la cautela sobre el retorno se deduce del orden de las líneas del pseudocódigo de p. 95; la diapositiva no lo advierte.

### Q27 — b
- a) Incorrecta: la primera igualdad fija un valor fraccionario no permitido y no cubre los enteros factibles.
- b) Correcta: las ramas \(x_i\le\lfloor3.4\rfloor=3\) y \(x_i\ge\lceil3.4\rceil=4\) separan todos los valores enteros posibles.
- c) Incorrecta: ambas ramas se solapan y no excluyen el valor fraccionario 3.4.
- d) Incorrecta: eliminar la variable cambia el problema, no lo ramifica.

### Q28 — a
- a) Correcta: una cota inferior no menor que la incumbente no permite mejorarla en minimización.
- b) Incorrecta: expandir esa rama no puede producir un valor mejor que la cota ya conocida.
- c) Incorrecta: cambiar el sentido del problema no es poda.
- d) Incorrecta: una relajación redondeada no se acepta automáticamente.

### Q29 — a
- a) Correcta: con binarias, la suma igual a 1 selecciona exactamente una.
- b) Incorrecta: fuerza no seleccionar ninguna.
- c) Incorrecta: supera el número de alternativas si hay \(n\) binarias.
- d) Incorrecta: permitir reales no impone una decisión binaria.

### Q30 — b
- a) Incorrecta: permitiría \(x_j=1,x_i=0\), justo la combinación prohibida.
- b) Correcta: si \(x_j=1\), la desigualdad obliga \(x_i=1\); ambas son binarias.
- c) Incorrecta: fuerza ambas a cero y prohíbe también elegir \(i\) solo.
- d) Incorrecta: es incompatible con binarias en la mayoría de los casos y no expresa la implicación.

### Q31 — b
- a) Incorrecta: la codificación tiene límite superior \(n\).
- b) Correcta: ninguna \(y_i=1\) da 0; elegir como máximo un peso \(i\) representa cada entero \(1,\ldots,n\).
- c) Incorrecta: la suma ponderada de binarias no representa todos los reales del intervalo.
- d) Incorrecta: puede activarse cualquier \(y_i\), no solo \(y_n\).

### Q32 — a
- a) Correcta: la variable binaria representa inclusión del artículo y la capacidad limita el peso total.
- b) Incorrecta: eso sería una relajación continua, no mochila binaria.
- c) Incorrecta: la capacidad es un dato fijo, no una variable de selección.
- d) Incorrecta: el valor suele sumarse en el objetivo de maximización.

### Q33 — a
- a) Correcta: cada ciudad debe quedar cubierta por al menos una estación dentro del umbral.
- b) Incorrecta: el modelo no exige exactamente dos estaciones.
- c) Incorrecta: los tiempos entre ciudades no tienen que coincidir.
- d) Incorrecta: el modelo típico minimiza estaciones sujetas a cobertura, no maximiza su número.

### Q34 — a
- a) Correcta: sumar sobre personas para cada tarea y fijar 1 asigna cada tarea a exactamente una persona.
- b) Incorrecta: no es la condición pedida y el modelo no impone automáticamente esa igualdad por persona.
- c) Incorrecta: variables sin integridad permiten asignaciones fraccionarias.
- d) Incorrecta: fuerza cero asignaciones.

### Q35 — a
- a) Correcta: con \(x_i\ge0\), \(y_i=0\) fuerza \(x_i=0\); \(y_i=1\) permite el rango hasta \(M_i\).
- b) Incorrecta: la desigualdad no obliga a alcanzar \(M_i\).
- c) Incorrecta: la declaración binaria sigue siendo necesaria.
- d) Incorrecta: se necesita una cota inferior adicional para imponer lote mínimo positivo.

### Q36 — a
- a) Correcta: para la convención \(g_i(x)\le0\), los multiplicadores de desigualdad son no negativos.
- b) Incorrecta: contradice la convención del Lagrangiano dual de minimización.
- c) Incorrecta: un multiplicador puede ser positivo si la restricción es activa.
- d) Incorrecta: no se exige integridad al multiplicador.

### Q37 — a
- a) Correcta: dualidad débil da \(d^*\le p^*\) en minimización bajo la formulación correspondiente.
- b) Incorrecta: invierte la cota.
- c) Incorrecta: igualdad fuerte requiere hipótesis adicionales.
- d) Incorrecta: no hay regla general de cambio de signo entre óptimos.

### Q38 — a
- a) Correcta: al asignar \(+\infty\) a puntos inviables, no pueden mejorar un mínimo finito.
- b) Incorrecta: no premia la violación.
- c) Incorrecta: la función indicadora no transforma todas las restricciones en igualdades.
- d) Incorrecta: conserva la función objetivo en los puntos factibles.

### Q39 — a
- a) Correcta: solo penaliza cuando \(g_i(x)>0\), es decir, cuando se viola \(g_i(x)\le0\).
- b) Incorrecta: también modificaría el valor en el interior factible, con signo incluso negativo.
- c) Incorrecta: el signo negativo premiaría las violaciones grandes en valor absoluto.
- d) Incorrecta: no depende de la restricción y no penaliza incumplimientos.

### Q40 — c
- a) Incorrecta: el término \(1/(2\rho)\) se resta de 5.
- b) Incorrecta: solo se aproxima a 5 cuando \(\rho\) crece sin límite.
- c) Correcta: para todo \(\rho>0\) finito, \(1/(2\rho)>0\), luego \(x_\rho<5\) e incumple \(x\ge5\).
- d) Incorrecta: la fórmula depende explícitamente de \(\rho\).

### Q41 — a
- a) Correcta: \(-g(x)>0\) solo cuando \(g(x)<0\), interior estricto.
- b) Incorrecta: allí el logaritmo no tiene argumento positivo \(-g(x)\).
- c) Incorrecta: en la frontera el argumento es cero y el logaritmo diverge.
- d) Incorrecta: fuera del dominio estricto la expresión no es finita/real.

### Q42 — a
- a) Correcta: si \(g\to0^-\), entonces \(-1/g=1/|g|\to+\infty\).
- b) Incorrecta: el signo es positivo al aproximarse desde valores negativos.
- c) Incorrecta: no tiende a cero.
- d) Incorrecta: el valor depende de \(g\) y diverge en la frontera.

### Q43 — b
- a) Incorrecta: \(1/\rho\) disminuye cuando \(\rho>0\) aumenta.
- b) Correcta: disminuye el peso explícito de la barrera.
- c) Incorrecta: el coeficiente sigue siendo positivo.
- d) Incorrecta: sí varía con \(\rho\).

### Q44 — a
- a) Correcta: el ejemplo de penalización conserva un minimizador inviable finito, mientras la barrera se define en el interior estricto.
- b) Incorrecta: la penalización no da factibilidad exacta a todo parámetro finito.
- c) Incorrecta: invierte las funciones: la barrera excluye la frontera/exterior de su dominio y la penalización las encarece.
- d) Incorrecta: ambos enfoques modifican el problema objetivo.

### Q45 — a
- a) Correcta: la convención mostrada en p. 144 es \(c(x)\le0\), \(c_{\rm eq}(x)=0\).
- b) Incorrecta: intercambia las condiciones.
- c) Incorrecta: una desigualdad de esta forma se satisface con valores no positivos.
- d) Incorrecta: se admiten vectores de restricciones de ambas clases.

### Q46 — a
- a) Correcta: Simplex resuelve PL continua; branch-and-bound aborda integridad mediante relajaciones y ramificación.
- b) Incorrecta: asigna a ambos métodos problemas de clases equivocadas.
- c) Incorrecta: punto interior no es exclusivo de enteros y penalización no es exclusiva de \(L_1\).
- d) Incorrecta: branch-and-bound está motivado por decisiones enteras.

### Q47 — a
- a) Correcta: sustitución elimina una igualdad cuando puede despejarse; Lagrange la conserva en el sistema e introduce multiplicador.
- b) Incorrecta: Lagrange trata problemas con restricciones de igualdad.
- c) Incorrecta: el objetivo reducido puede seguir siendo no lineal.
- d) Incorrecta: ninguno de los dos métodos redondea variables enteras.

### Q48 — a
- a) Correcta: una relajación da cota inferior en minimización y superior en maximización.
- b) Incorrecta: usar siempre cota superior no justifica ambas reglas de poda.
- c) Incorrecta: un nodo fraccionario requiere análisis; la fracción determina dónde ramificar, no podar automáticamente.
- d) Incorrecta: redondear una cota destruye la validez de la comparación.

### Q49 — a
- a) Correcta: los índices siguen el enunciado: tres fábricas \(i=1,2,3\) y dos centros \(j=1,2\).
- b) Incorrecta: intercambia las cantidades de fábricas y centros.
- c) Incorrecta: introduce un tercer centro inexistente.
- d) Incorrecta: omite dos fábricas.

### Q50 — a
- a) Correcta: \(F_i y_i\) cobra el fijo solo si se usa la compañía, y \(x_i\le M_i y_i\) liga uso y minutos. Esta pregunta evalúa únicamente ese enlace; no valida la igualdad total de minutos ni las unidades del ejemplo de pp. 164–165.
- b) Incorrecta: restar el fijo premia contratarlo y permite minutos sin activar la tarifa.
- c) Incorrecta: minutos no son una variable binaria.
- d) Incorrecta: cobraría el fijo a todas las compañías aun sin usarlas.

## Q51–Q70

### Q51 — b
- a) Incorrecta: aunque su imagen queda en \([a,b]\), el mapa no es biyectivo.
- b) Correcta: el término \(\hat x/(1+\hat x^2)\) alcanza \(\pm1/2\), de modo que se llega a ambos extremos; valores como \(\hat x\) y \(1/\hat x\) pueden dar la misma imagen, así que no es inyectiva.
- c) Incorrecta: la imagen está dentro del intervalo.
- d) Incorrecta: no es la sigmoide; el mapa racional puede alcanzar \(a,b\).

### Q52 — b
- a) Incorrecta: una región no acotada puede tener un único óptimo finito en un vértice, por ejemplo.
- b) Correcta: la región puede contener infinitos puntos y el objetivo seleccionar un único punto óptimo.
- c) Incorrecta: puede haber varios óptimos o no existir un óptimo finito.
- d) Incorrecta: convexidad no asegura existencia ni unicidad.

### Q53 — a
- a) Correcta: una solución básica factible es degenerada si alguna variable básica es cero.
- b) Incorrecta: las no básicas se fijan en cero por definición de la representación básica.
- c) Incorrecta: que haya más columnas que filas es habitual en la forma estándar y no define degeneración.
- d) Incorrecta: la región factible de PL es convexa.

### Q54 — b
- a) Incorrecta: obliga a elegir exactamente una, excluyendo la opción de no elegir.
- b) Correcta: la suma de binarias no supera uno.
- c) Incorrecta: obliga a seleccionar dos o más.
- d) Incorrecta: sin integridad se pueden elegir fracciones de alternativas.

### Q55 — a
- a) Correcta: la suma de binarias al menos uno impone una selección no vacía.
- b) Incorrecta: con no negatividad/binarias obliga a no elegir ninguna.
- c) Incorrecta: también impone selección vacía.
- d) Incorrecta: impide seleccionar cualquier alternativa.

### Q56 — a
- a) Correcta: al ser ambas binarias, la suma no mayor que uno prohíbe asignar el artículo a las dos mochilas.
- b) Incorrecta: solo fuerza alguna asignación, pero permite asignarlo a ambas.
- c) Incorrecta: fija precisamente la duplicación que se quiere evitar.
- d) Incorrecta: variables reales sin cotas no codifican pertenencia exclusiva.

### Q57 — a
- a) Correcta: se exige colocar \(N\) reinas con unicidad en filas/columnas y evitar conflictos diagonales.
- b) Incorrecta: más de una por fila viola las reglas del problema.
- c) Incorrecta: se colocan \(N\) reinas, no una por casilla.
- d) Incorrecta: sin exigir colocación, el modelo vacío sería trivial.

### Q58 — a
- a) Correcta: cada dígito aparece una vez en cada fila, columna y bloque, y las pistas iniciales quedan fijadas.
- b) Incorrecta: ignora las restricciones locales que definen Sudoku.
- c) Incorrecta: omite restricciones de columna y bloque.
- d) Incorrecta: las pistas son datos fijos del tablero.

### Q59 — a
- a) Correcta: cada tarea se cubre una vez, la carga de P1 es uno, las cargas de los otros tres quedan entre una y dos y P3 no recibe A1/A2.
- b) Incorrecta: P2–P4 pueden recibir más de una asignatura y las asignaturas no se comparten.
- c) Incorrecta: invierte las reglas del enunciado.
- d) Incorrecta: todas las asignaturas deben impartirse.

### Q60 — a
- a) Correcta: cada día se cubre sumando los grupos cuyo bloque de cinco jornadas incluye ese día y comparando con su demanda.
- b) Incorrecta: el número que empieza un día no tiene por qué igualar la demanda diaria.
- c) Incorrecta: el objetivo minimiza una plantilla no nula y debe cubrir demanda.
- d) Incorrecta: una cobertura semanal agregada podría dejar días concretos sin personal suficiente.

### Q61 — a
- a) Correcta: con \(x_i\ge0\), si \(y_i=0\), \(x_i=0\); si \(y_i=1\), queda \(L_i\le x_i\le U_i\).
- b) Incorrecta: las cotas quedan en orden inverso y no apagan correctamente.
- c) Incorrecta: no liga producción con activación ni con lote.
- d) Incorrecta: no proporciona límite superior y una implicación lineal simple no impone el intervalo requerido.

### Q62 — a
- a) Correcta: binarias que suman exactamente uno seleccionan una planta.
- b) Incorrecta: exigiría \(z_j=1\) para todas.
- c) Incorrecta: contradice la suma uno.
- d) Incorrecta: \(z_j\) son indicadores, no cantidades de producción.

### Q63 — a
- a) Correcta: si \(y=0\), \(x_3=0\); si \(y=1\), \(x_2=0\), por lo que ambos no pueden ser positivos a la vez.
- b) Incorrecta: las desigualdades inferiores no apagan una de las dos actividades.
- c) Incorrecta: obliga una suma igual a uno, una condición distinta y con unidades incompatibles si son conteos de anuncios.
- d) Incorrecta: si \(y=1\), ambas cantidades pueden ser positivas; por tanto, no impide la contratación simultánea.

### Q64 — a
- a) Correcta: complementariedad junto con \(\mu_i\ge0\) expresa que una restricción inactiva tiene multiplicador cero; la igualdad permite actividad y multiplicador positivo.
- b) Incorrecta: no es la ecuación KKT y no se exige multiplicador entero.
- c) Incorrecta: \(g_i(x)>0\) viola factibilidad.
- d) Incorrecta: imponer producto uno contradice complementariedad.
- **Atribución:** condición matemática estándar añadida por el auditor; la diapositiva ilustra actividad y Lagrangiano, pero no lista el sistema KKT completo.

### Q65 — a
- a) Correcta: \(h_i^2\) penaliza desviaciones de igualdad y \(\max(g_j,0)^2\) solo penaliza violaciones de desigualdad.
- b) Incorrecta: penaliza también desigualdades satisfechas y no es la expresión cuadrática indicada.
- c) Incorrecta: el signo negativo premiaría desviaciones de igualdad.
- d) Incorrecta: un término constante no cambia por incumplir restricciones.

### Q66 — a
- a) Correcta: el logaritmo requiere \(-g_i(x)>0\), es decir, \(g_i(x)<0\).
- b) Incorrecta: el exterior queda fuera del dominio real de la barrera.
- c) Incorrecta: en la frontera el logaritmo diverge.
- d) Incorrecta: la barrera se suma al objetivo original, no lo elimina.
- **Atribución:** la exigencia de punto inicial estrictamente factible es consecuencia del dominio; la diapositiva no desarrolla estrategias para encontrarlo.

### Q67 — a
- a) Correcta: el pseudocódigo compara el desplazamiento entre iteraciones con \(\varepsilon\).
- b) Incorrecta: no hay variables enteras en este criterio.
- c) Incorrecta: no se pide que no haya restricciones activas.
- d) Incorrecta: el pseudocódigo mostrado no calcula residuo dual.

### Q68 — a
- a) Correcta: para cada centro \(j\), se suman los envíos entrantes y se exige cubrir su demanda.
- b) Incorrecta: cambia el índice y asigna demanda a fábricas.
- c) Incorrecta: una cota por ruta no asegura demanda total.
- d) Incorrecta: fuerza envío total nulo.

### Q69 — a
- a) Correcta: \(M_i\) debe permitir todo valor factible de \(x_i\) cuando se activa; una cota más ajustada suele fortalecer la relajación.
- b) Incorrecta: una cota demasiado pequeña puede eliminar soluciones válidas.
- c) Incorrecta: no existe requisito general \(M_i=1\).
- d) Incorrecta: un \(M_i\) negativo no codifica la activación pretendida.
- **Atribución:** la suficiencia de \(M\) aparece en la diapositiva; la conveniencia de ajustarlo es una aclaración de modelado.

### Q70 — a
- a) Correcta: si \(x\ge0\), se toma \(x^+=x,x^-=0\); si \(x<0\), \(x^+=0,x^-=-x\). También hay representaciones no únicas al sumar la misma cantidad a ambas partes.
- b) Incorrecta: la descomposición representa reales, no solo enteros positivos.
- c) Incorrecta: solo se obliga a cero si ambas partes se fijan a cero.
- d) Incorrecta: permitir \(x^->0\) es precisamente lo que representa valores negativos.

### Q71 — a
- a) Correcta: la Hessiana matemática corregida tiene menores principales \(4>0\) y determinante \(20>0\); es definida positiva, así que la cuadrática reducida es estrictamente convexa y su estacionario es su mínimo único.
- b) Incorrecta: curvatura positiva definida corresponde a mínimo, no máximo.
- c) Incorrecta: la sustitución se construyó imponiendo la igualdad original.
- d) Incorrecta: la Hessiana clasifica la curvatura; aquí la Hessiana correcta es \(\begin{bmatrix}4&2\\2&6\end{bmatrix}\). La fuente imprime la mitad \(\begin{bmatrix}2&1\\1&3\end{bmatrix}\), cuyo signo positivo aún permite la conclusión de curvatura.

### Q72 — a
- a) Correcta: las derivadas del Lagrangiano son \(6x-\lambda=0\), \(2y-\lambda=0\), \(4z-\lambda=0\).
- b) Incorrecta: confunde las derivadas marginales con los niveles de producción y no iguala el multiplicador.
- c) Incorrecta: los coeficientes cuadráticos difieren, por lo que las cantidades óptimas no tienen por qué ser iguales.
- d) Incorrecta: la estacionariedad iguala cada derivada a \(\lambda\); no exige que su suma sea cero.

### Q73 — a
- a) Correcta: p. 5 formula la búsqueda de intervalo para una función escalar en un intervalo acotado.
- b) Incorrecta: corresponde a una formulación de programación entera, no al problema de bracketing de la diapositiva.
- c) Incorrecta: una ecuación sin objetivo es un problema de raíces, no la minimización presentada.
- d) Incorrecta: no es el caso unidimensional acotado mostrado.

### Q74 — a
- a) Correcta: para datos \(x_i\) fijos, cada potencia \(x_i^k\) es un coeficiente conocido; el residual es lineal en los coeficientes desconocidos. Las formulaciones epigráficas de \(L_1\) y \(L_\infty\) convierten la pérdida en restricciones/objetivo lineales.
- b) Incorrecta: los coeficientes se estiman como variables reales; no se vuelven enteros por usar potencias.
- c) Incorrecta: un polinomio de grado mayor no es lineal como función de \(x\), aunque sí sea lineal en sus coeficientes.
- d) Incorrecta: minimizar el máximo residual no elimina las restricciones que lo definen.

