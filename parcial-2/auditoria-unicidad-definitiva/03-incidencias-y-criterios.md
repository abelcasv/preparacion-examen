# Incidencias, contradicciones y criterios aplicados (`23` preguntas revisadas)

Este documento sintetiza las decisiones de criterio aplicadas sobre las `22` preguntas condicionadas y `P19`, expone las contradicciones detectadas entre `Parcial_2oh.pdf` y `Apuntes Tema 3.pdf`, y clasifica explícitamente cada opción dudosa como respuesta múltiple, condición necesaria o distractor plausible (`D`).

---

## 1. Criterios diferenciales respecto a la auditoría anterior

En `parcial-2/auditoria-unicidad/` se habían incluido bajo `UNICIDAD_CONDICIONADA` cuatro preguntas cuya duda procedía en realidad de **distractores plausibles (`D`)** o de notas de implementación que no invalidan la unicidad del enunciado literal. Aplicando estrictamente la pregunta decisiva de esta fase (*«¿Responde completamente al enunciado tal como está escrito o requiere cambiarlo?»*), se establecen **4 reclasificaciones a `A. Respuesta única confirmada`**:

1. **`P05` (`d.`):** pregunta cómo se mueve el Simplex **«de una solución básica factible a otra»**. El desplazamiento de un vértice a otro distinto en el poliedro siempre recorre una arista (`d.`); la degeneración ($b_p=0$, p. 173) cambia la base sin moverse a otra solución básica factible en $\mathbb{R}^n$, y `b.` (*«Resolviendo un sistema de ecuaciones lineales»*) es solo un `D. Distractor plausible` (calcula las coordenadas de una base ya fijada, no explica cómo transita de una a otra).
2. **`P29` (`d.`):** plantea explícitamente **«si [...] no se encuentra una solución entera en ninguna rama»**, es decir, un árbol completo exhaustivo sin soluciones enteras. Por la propiedad exacta de partición sin pérdida de puntos enteros (p. 190), el problema es necesariamente infactible (`d.`). La deficiencia del pseudocódigo del Algoritmo 26 (p. 191, `x_best ← x`) es una nota de programación, no una ambigüedad del enunciado ni una condición sobre la verdad de `d.`.
3. **`P43` (`c.`):** pregunta **«¿Cómo afecta un valor atípico en los datos a la regresión basada en la norma L1?»**. Solo `c.` responde al comportamiento característico de sensibilidad frente a $L_2$ (pp. 175, 178). La alternativa `a.` (*«Modifica la función objetivo»*) es un **`D. Distractor plausible`**: es una perogrullada vacía respecto a $\sum|ax_i+b-y_i|$ que ni explica *cómo* afecta un atípico en $L_1$ ni se cumple siquiera sobre el vector de costes $\mathbf{f}=(0,0,1,\dots,1)^\top$ del PL (pp. 176–177) al perturbar un valor $y_k$.
4. **`P53` (`d.`):** pregunta **«¿En qué tipo de problemas se suelen aplicar los métodos de Penalización?»**. Tanto el Cuadro 6.1 (p. 129) como la ec. (10.2) (p. 208) y la Sec. 10.4 (p. 218) los definen y aplican de forma general a **problemas no lineales con restricciones de desigualdad e igualdad** (`d.`). La opción `b.` (*«no lineales con restricciones de igualdad»*) recorta arbitrariamente la mitad de la ec. (10.2) y funciona como **`D. Distractor plausible`** incompleto, no como respuesta válida simultánea.

---

## 2. Incidencias mayores y contradicciones entre examen y temario

### 2.1. `P19` — Doble respuesta válida al mismo nivel conceptual (`B. Respuesta múltiple confirmada`: `b` y `d` obligatorias)
- **Corrección factual verificada en `Parcial_2oh.pdf` (p. 4):** la opción `d.` es literalmente **`Método de Punto Interior`**, **NO `linprog`**. (`linprog` no aparece en ninguna alternativa de `P19`.)
- **Resolución aplicada en el cierre definitivo:**
  - Tanto `b. Método Simplex` como `d. Método de Punto Interior` están al **mismo nivel conceptual** (ambas son algoritmos/familias de métodos matemáticos para resolver PL) y ambas cuentan con respaldo explícito en `Apuntes Tema 3.pdf` (Simplex en pp. 175, 186, 218; Punto Interior por defecto en `linprog` en pp. 174, 176–177, 186, 216).
  - En consecuencia, `P19` queda configurada en la aplicación como **pregunta de selección múltiple estricta** que exige marcar exactamente **`b` y `d`** (marcar solo una se evalúa como incorrecto).

### 2.2. `P14` — Tensión de convención de $\rho$ resuelta por `Apuntes Tema 3.pdf` (`C. Respuesta única condicionada`: clave definitiva `a`)
- **Tensión detectada:** `Apuntes Tema 3.pdf` (Cap. 10, ec. 10.5 y Algoritmo 29, p. 214) formula $f(\mathbf{x})+\frac{1}{\rho}p_{\text{barrier}}(\mathbf{x})$, donde la influencia de la barrera es proporcional a $1/\rho$: al disminuir $\rho$, aumenta $1/\rho$ y la barrera domina el objetivo (**`a.`**); al aumentar $\rho$, disminuye $1/\rho$. En cambio, la cláusula «en las últimas iteraciones» del enunciado sugiere parametrizaciones externas del tipo $f(\mathbf{x})+\mu\,p_{\text{barrier}}(\mathbf{x})$ con $\mu\to 0^+$.
- **Decisión definitiva (prioridad a los apuntes del profesor):** en lugar de mantener la clave provisional `c` bajo la convención externa invertida, **se corrige la clave a `a`** conforme a la ec. (10.5) de `Apuntes Tema 3.pdf` y se muestra un aviso previo coherente explicando la formulación $1/\rho$ sin contradecir la clave `a`.

### 2.3. `P22` — Simplificación de «sin modificaciones» y base factible inicial (`C. Respuesta única condicionada`: `b`)
- **Problema:** el enunciado pregunta cómo se adapta un problema de minimización con restricciones de igualdad al método Simplex, y la clave `b.` afirma *«Se resuelve directamente sin modificaciones»*.
- **Criterio del temario:** la forma de igualdad (8.3) (p. 164) ya minimiza sobre igualdades $\mathbf{Ax}=\mathbf{b}$, pero presupone linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y **disponer de una base factible inicial**. Si no se dispone de ella, puede ser necesario introducir variables artificiales y usar una Fase de inicio (Sec. 8.4.4, p. 171) —sin que proceda afirmar ni que siempre hagan falta artificiales ni que cualquier problema con igualdades entre directo sin preparación—. Incorpora aviso previo visible antes de responder.

### 2.4. Defectos tipográficos y supuestos omitidos menores (`P02, P03, P08, P10, P12, P13, P18, P23, P25, P27, P34, P35, P37, P48, P49, P50`)
- **Erratas de PDF (`3`):** `P02` (`z2`/`ez`), `P03` (`x2 + y2`) y `P27` (`sin2(z)`/`e(-z)`). Ya cubiertas con avisos previos (`preNotice`), resolubles por el contexto de las fórmulas de Cap. 6.
- **Convenciones de notación o tabla (`5`):** `P08` (minimización y $p(\mathbf{x})\ge 0$), `P10` ($g$ en lugar de $h$ + regularidad), `P12` (signos de tabla $+c_j$ excluyendo celda $-z$), `P13` (variables con coste en objetivo linealizado frente a $(a,b)$ libres), `P49` (síntesis para 1 igualdad y rol de $\partial\mathcal{L}/\partial\boldsymbol{\lambda}=\mathbf{0}$).
- **Sentido min/max, fase o hipótesis de teorema (`4`):** `P18` (Fase II y objetivo neto), `P23` (hipótesis Teo. 8.1 ante «siempre»), `P25` (minimización y un óptimo), `P35` (objetivo modificado con barrera).
- **Extensión, lectura laxa o inferencia externa (`4`):** `P34` (definición Cap. 8 trasladada a Cap. 9 en dirección min/max), `P37` (lectura laxa de `c.` como relajación por nodo pese al acoplamiento de `y_best`), `P48` (*Gestión de inventario* en `a.` ausente literalmente en Cap. 9), `P50` (inferencia desde p. 186 bajo ruido simétrico gaussiano sin atípicos).

---

## 3. Catálogo completo de alternativas clasificadas como `D. Distractor plausible` (`18` opciones en `14` preguntas)

Estas alternativas contienen verdades parciales o válidas bajo convenciones externas, pero **no deben marcarse como correctas** porque no responden al enunciado exacto o pertenecen a otra convención ajena al temario del curso:

| Pregunta | Opción `D` | Qué tiene de cierto o plausible | Por qué NO debe aceptarse como respuesta correcta |
|---|---|---|---|
| `P03` | `c.` (Lagrange) | Lagrange sí resuelve el problema $\min x^2+y^2$ s.a. $x+y=10$. | No responde al superlativo **«¿cuál [...] es el más sencillo?»** (añade $\lambda$ y sistema $3\times 3$ frente al despeje 1D de `a.`, pp. 132, 217). |
| `P05` | `b.` (Sistema lineal) | En cada base del Simplex se cumple $\mathbf{A}_{\mathcal{B}}\mathbf{x}_{\mathcal{B}}=\mathbf{b}$ (p. 166). | Calcula el punto de *una* base ya dada; no describe cómo se mueve el algoritmo *de una SBF a otra* (arista/pivoteo, pp. 166–168). |
| `P08` | `a.` (Restar término negativo) | Algebraicamente $f - (-q) = f + q$. | Contradice la definición explícita del temario (ec. 10.1–10.2, p. 208), donde $p(\mathbf{x})\ge 0$ es positiva al violar restricciones y se **suma**. |
| `P12` | `a.` (Fila objetivo $\le 0$) | Verdadera en manuales externos que escriben $z-\mathbf{c}^\top\mathbf{x}=0$ o en maximización directa. | En la tabla de `Apuntes Tema 3.pdf` (pp. 168–170), los costes reducidos de minimización son $c_j \ge 0$ (`d.`). |
| `P13` | `a.` (Pendientes de rectas) | El parámetro $a$ de la recta $ax+b$ sí se optimiza en el modelo. | Omite el intercepto $b$ y, sobre todo, las variables auxiliares $s_i$ que constituyen la función objetivo del PL $L_1$ (pp. 175–177) y formula en plural («rectas»). |
| `P14` | `c.` (Mal condicionamiento al acercarse a la frontera) | Cierta únicamente bajo parametrizaciones externas $\mu\,p_{\text{barrier}}(\mathbf{x})$ con $\mu\to 0^+$ en últimas iteraciones (clave provisional anterior). | Bajo la convención $1/\rho$ de `Apuntes Tema 3.pdf` (ec. 10.5, p. 214), acercarse a la frontera ocurre al **aumentar** $\rho$ ($1/\rho\to 0^+$); al **reducir** $\rho$ la barrera domina el objetivo (`a.`). |
| `P22` | `a.` (Multiplicar por $-1$ a max) | Cierta solo en libros que formulan el Simplex exclusivamente para maximizar. | En `Apuntes Tema 3.pdf` (ec. 8.3 p. 164, Alg. 25 p. 169) el Simplex minimiza directamente. |
| `P25` | `d.` (Explorar para confirmar) | Tendría sentido si se buscasen *todas* las soluciones óptimas empatadas con nodo fraccionario. | En el Algoritmo 26 estándar (pp. 190–191) el nodo con cota igual a la incumbente no mejora estrictamente y se poda (`c.`). |
| `P37` | `b., c., d.` | Cada una describe una fase o aspecto verdadero de *divide y vencerás* en Cap. 9. | Son parciales/incompletas frente a `a.` («Todas las otras...»), y `c.` solo vale en sentido laxo por la incumbente compartida `y_best`. |
| `P43` | `a.` (Modifica función objetivo) | Trivialidad aritmética sobre la suma bruta $\sum|ax_i+b-y_i|$. | No responde a *cómo afecta* específicamente un atípico en $L_1$ frente a $L_2$, y es falsa sobre el vector $\mathbf{f}$ del PL (p. 176) al perturbar $y_k$. |
| `P48` | `a., b., c.` | Cada una nombra un ámbito real válido de aplicación de programación entera. | Ninguna es única porque `b.` y `c.` constan explícitamente en Cap. 9 y `a.` también aplica; `d.` engloba todas. |
| `P49` | `b.` (Simplificar eliminando restricciones) | Convierte un problema con restricciones en un sistema de ecuaciones $\nabla\mathcal{L}=\mathbf{0}$. | No «elimina» las restricciones ni simplifica en general: las ecuaciones $h_i(\mathbf{x})=0$ permanecen explícitamente en el sistema $n+\ell$ (p. 145). |
| `P50` | `c.` (Más exactas que $L_2$) | Cierta bajo errores con distribución de Laplace (colas pesadas sin outliers declarados). | Falsa en el escenario estándar con ruido gaussiano (como Ej. 8.6 p. 177), donde $L_2$ es de mínima varianza y $L_1$/$L_2$ dan resultados similares (`d.`). |
| `P53` | `b.` (No lineales con igualdades) | Los métodos de penalización también resuelven problemas con solo igualdades (Ej. 10.2). | Es una caracterización incompleta: la ec. (10.2) y el Cap. 10 aplican de forma general tanto a desigualdades como a igualdades (`d.`). |

---

## 4. Verificación sobre las `23` preguntas previamente confirmadas (`A`)

Ninguno de los análisis anteriores introduce contradicción ni reabre las `23` preguntas ya clasificadas como `UNICIDAD_CONFIRMADA` (`P01`, `P04`, `P06`, `P09`, `P16`, `P17`, `P20`, `P24`, `P26`, `P28`, `P30`, `P31`, `P32`, `P36`, `P38`, `P39`, `P40`, `P44`, `P45`, `P46`, `P47`, `P51`, `P52`). En particular, `P36` (*métodos de Punto Interior*, clave `a.`) y `P38` (*uso de PL para variables enteras*, clave `a.`) permanecen plenamente coherentes con los criterios aquí aplicados.
