# Informe de auditoría del examen oficial — Segundo parcial (`Parcial_2oh.pdf`)

## 1. Alcance, fuentes y metodología

- **Examen auditado:** `Parcial_2oh.pdf` (10 páginas, **53 preguntas en total**: `P01`–`P53`, sin solucionario oficial marcado).
- **Referencia académica principal:** `Apuntes Tema 3.pdf` (Parte II: *Optimización con Restricciones*, Capítulos 6 a 10, páginas impresas 123–223 / páginas PDF 1–101).
- **Metodología:**
  1. Inspección visual de las **10 páginas** de `Parcial_2oh.pdf` y extracción/comprobación visual de todas las expresiones matemáticas, símbolos, subíndices, superíndices y saltos de página.
  2. Contraste de cada enunciado y de sus cuatro opciones con el texto, ecuaciones, algoritmos y ejemplos de `Apuntes Tema 3.pdf`.
  3. Separación estricta entre contenido literal de los apuntes, interpretación matemática necesaria y aclaraciones/correcciones del auditor.
  4. Clasificación conservadora en tres estados (`VERIFICADA`, `VERIFICADA_CON_OBSERVACION`, `REQUIERE_REVISION`), sin inventar claves en casos dudosos o defectuosos.

Para la transcripción literal íntegra véase [01-transcripcion-examen.md](01-transcripcion-examen.md), y para el análisis pregunta a pregunta véase [02-solucionario-razonado.md](02-solucionario-razonado.md).

---

## 2. Clasificación por estado de verificación

### 2.1. Preguntas `VERIFICADA` (26 preguntas, todas únicas)

Tienen una única respuesta claramente respaldada por `Apuntes Tema 3.pdf` sin defectos editoriales ni ambigüedades relevantes:

`P01`, `P04`, `P08`, `P09`, `P16`, `P17`, `P20`, `P24`, `P26`, `P28`, `P30`, `P31`, `P32`, `P36`, `P38`, `P39`, `P40`, `P43`, `P44`, `P45`, `P46`, `P47`, `P48`, `P51`, `P52`, `P53`.

### 2.2. Preguntas `VERIFICADA_CON_OBSERVACION` (22 preguntas en el documento: 21 únicas + 1 duplicado)

Su clave puede justificarse con seguridad, pero requieren documentar un defecto tipográfico, una diferencia de notación o formulación frente a `Apuntes Tema 3.pdf`, una hipótesis implícita, un duplicado o un truncamiento de distractor:

`P02`, `P03`, `P05`, `P06`, `P07` *(duplicado literal de `P06`)*, `P10`, `P12`, `P13`, `P14`, `P18`, `P19`, `P21`, `P22`, `P23`, `P25`, `P27`, `P29`, `P34`, `P35`, `P37`, `P49`, `P50`.

### 2.3. Preguntas `REQUIERE_REVISION` (5 preguntas, todas únicas)

Presentan contradicción de convención, ambigüedad real entre alternativas, error grave de edición u omisión de hipótesis crítica que impiden certificar una clave única sin intervención editorial. **No deben incorporarse como preguntas corregibles en la aplicación:**

`P11`, `P15`, `P33`, `P41`, `P42`.

---

## 3. Comprobación expresa de las anomalías señaladas

Todas las anomalías sospechadas han sido **confirmadas visualmente** en `Parcial_2oh.pdf`:

1. **Pregunta repetida literalmente («¿Cómo se determina si una solución es factible en programación entera?»):**
   - **Confirmado.** Aparece dos veces de forma consecutiva e idéntica en la **página 2**, correspondientes a **`P06`** y **`P07`**, con el mismo enunciado y las mismas cuatro opciones (`a.`–`d.`) en idéntico orden.
   - En la transcripción se conservan ambas (`P06` y `P07`) por fidelidad al PDF; en la futura integración a la app deberá incluirse una sola vez (`P06`).

2. **Opción que repite el enunciado en la pregunta de trayectoria con barreras logarítmicas:**
   - **Confirmado.** En **`P41`** (página 8), la opción **`a.`** repite textualmente el enunciado completo (*«a.En los métodos de Punto Interior basados en barreras logarítmicas, ¿qué ocurre con la trayectoria de soluciones cuando el parámetro de barrera (ρ) disminuye progresivamente hacia cero?»*).
   - Además de tener solo tres alternativas reales útiles (`b.`, `c.`, `d.`), el enunciado utiliza la convención $\rho \to 0^+$ opuesta a la ecuación (10.5) de `Apuntes Tema 3.pdf`. Queda clasificada como **`REQUIERE_REVISION`**.

3. **Expresiones matemáticas extraídas/impresas incorrectamente en el PDF:**
   - **Confirmado visualmente.** En `Parcial_2oh.pdf` varias expresiones perdieron el formato de superíndice o subíndice ya en el PDF impreso:
     - `P02` (p. 1): `1 + z2` por $1+z^2$ en `c.`, y `1 + ez` por $1+e^z$ en `d.`.
     - `P03` (p. 1): `f(x, y) = x2 + y2` por $x^2+y^2$ en el enunciado.
     - `P27` (p. 5): `e(-z)` por $e^{-z}$ en `b.`, y `sin2(z)` por $\sin^2(z)$ en `d.`.
     - `P13`, `P19`, `P21`, `P43`, `P50`: `L1` y `L2` sin subíndices ($L_1$, $L_2$).
   - Adicionalmente, se descubrió otro defecto grave no listado previamente: en **`P21`** (p. 4), la opción **`c.`** está **truncada a mitad de frase** en el PDF (*«c.Para sustituir los coeficientes de regresión por variables en»*).

4. **Distinción entre programación entera pura y programación entera mixta:**
   - **Confirmado y aplicado estrictamente.** En `Apuntes Tema 3.pdf` (Cap. 9, pp. 187–188), la **programación entera (pura)** exige que *todas* las variables sean enteras ($\mathbf{x}\in\mathbb{Z}^n$), mientras que la **programación lineal entera mixta (PLEM)** separa variables discretas ($\mathbf{x}_{\mathcal{D}}\in\mathbb{Z}^{|\mathcal{D}|}$) y continuas ($\mathbf{x}_{\mathcal{C}}\in\mathbb{R}^{|\mathcal{C}|}$).
   - Esto permite descartar con rigor la opción `c.` de **`P06`/`P07`** (que mezcla variables continuas y enteras, describiendo factibilidad de un problema *mixto*, no de programación entera pura) y verificar **`P16`** (`d.`).

---

## 4. Errores, contradicciones y ambigüedades detectados en el examen

### 4.1. Conflicto sistemático de convención del parámetro de barrera $\rho$ (`P11`, `P14`, `P41`)

Este es el hallazgo conceptual más importante al contrastar `Parcial_2oh.pdf` con `Apuntes Tema 3.pdf`:

- En `Apuntes Tema 3.pdf` (Cap. 10, ec. 10.5 y Algoritmo 29, p. 214), el término de barrera se divide por $\rho$:
  $$\min_{\mathbf{x}}\; f(\mathbf{x}) + \frac{1}{\rho}\,p_{\text{barrier}}(\mathbf{x}),$$
  de modo que la influencia de la barrera es proporcional a $1/\rho$: al disminuir $\rho$ aumenta $1/\rho$ (la barrera domina la función objetivo y aleja el iterado de la frontera), y al aumentar $\rho$ ($\rho \to \infty$) disminuye $1/\rho$ y la solución se aproxima a la frontera del problema original.
- En cambio, parte de las redacciones del examen (`P14` y `P41`) emplean frases asociadas a la convención inversa habitual en otros cursos/textos ($\min f(\mathbf{x}) + \mu\, p_{\text{barrier}}(\mathbf{x})$ con $\mu \to 0^+$ en las últimas iteraciones).

**Impacto por pregunta (actualizado tras la consolidación definitiva):**
- **`P11`** (`REQUIERE_REVISION`): sin indicación temporal («en las últimas iteraciones») ni fórmula, un alumno que estudie por `Apuntes Tema 3.pdf` marcará **`c.`** (*«La función objetivo deja de ser relevante»*, pues $1/\rho \to \infty$), mientras que bajo la convención inversa de `P41` la respuesta sería **`d.`** (*«El algoritmo puede generar errores numéricos y volverse inestable»*). Se mantiene excluida.
- **`P14`** (`VERIFICADA_CON_OBSERVACION`, clave definitiva **`a`**): aplicando estrictamente la convención $1/\rho$ de `Apuntes Tema 3.pdf` (ec. 10.5 y Algoritmo 29, p. 214), reducir $\rho$ aumenta $1/\rho$ y hace que la barrera pase a dominar la función objetivo (`a.`). *(Nota histórica: provisionalmente se consideró la clave `c` bajo la convención externa inversa $\mu\to 0^+$ por la cláusula «en las últimas iteraciones»; en el cierre definitivo se corrige a `a` y se incorpora una advertencia previa visible sobre la formulación $1/\rho$.)*
- **`P41`** (`REQUIERE_REVISION`): combina esta inversión de convención con la opción `a.` corrupta (duplica el enunciado). Se mantiene excluida.

### 4.2. Otras preguntas que requieren revisión (`P15`, `P33`, `P42`)

- **`P15`** (p. 3 — ventaja de los métodos de Punto Interior): ofrece `a. Todas las otras opciones son correctas`, pero la opción **`b.`** (*«Son menos sensibles a la elección del punto de partida»*) está **contradicha explícitamente** por `Apuntes Tema 3.pdf` (p. 214: requieren un punto inicial estrictamente factible, a veces difícil de hallar; Ej. 10.4 p. 220: en no convexos dependen del punto inicial). La mejor respaldada es **`c.`** (pp. 186, 216), mientras **`d.`** es ambigua al no indicar frente a qué método se compara. No es seguro certificar si la clave del examen era `c` o (erróneamente) `a`.
- **`P33`** (pp. 6–7 — efecto de aumentar $\rho$ en Penalización): ambas opciones **`b.`** (*«Mejora la precisión de la solución encontrada»*) y **`d.`** (*«Hace que la función objetivo se adapte más al límite de las restricciones»*) tienen sustento parcial y objeciones: `b.` refleja la convergencia teórica $O(1/\rho)$ pero ignora el mal condicionamiento numérico para $\rho$ excesivo (p. 209), mientras `d.` es una formulación imprecisa del crecimiento abrupto de la función penalizada fuera de la frontera (Fig. 10.1, p. 211). Sin solucionario oficial no puede garantizarse cuál eligió el docente.
- **`P42`** (p. 8 — qué representa el límite superior en Ramificación y Acotación): **omite si el problema es de minimización o maximización**. En minimización (Algoritmo 26 p. 191, coherente con `P25`) la mejor solución entera conocida es la cota/límite superior (`a.`). En maximización (Ejemplo 9.3 p. 192 —único lugar de los apuntes donde aparece literalmente la frase «cota superior»—) la relajación lineal da la cota superior y la incumbente entera es la cota inferior. Sin esa hipótesis no hay clave única.

### 4.3. Defectos editoriales y de formulación en preguntas verificadas con observación

- **`P21`** (p. 4): además de tener la opción **`c.`** truncada en el PDF, describe la linealización de $|r_i|$ mediante **dos** variables auxiliares no negativas ($r_i^+, r_i^-$), mientras que `Apuntes Tema 3.pdf` (Sec. 8.6.1, p. 175) utiliza **una** sola variable $s_i$ con dos desigualdades. Además, `a.` confunde ligeramente «diferencia» ($r_i = r_i^+ - r_i^-$) con «valor absoluto» ($|r_i| = r_i^+ + r_i^-$).
- **`P10`** (p. 2): escribe $\nabla f = \lambda \nabla g$, usando $g$ para una restricción de igualdad (en los apuntes, Cap. 7 usa $h$ para igualdades y reserva $g$ para desigualdades).
- **`P12`** (p. 3): el criterio $c_j \ge 0$ aplica a los coeficientes de las variables en la tabla de los apuntes (excluyendo la esquina $-z$, que puede ser negativa).
- **`P13`** (p. 3): dice «qué variables se optimizan» cuando en realidad $(a,b)$ y $(s_1,\dots,s_N)$ se optimizan conjuntamente, aunque solo $s_i$ aparece en la función objetivo.
- **`P18`** (p. 4): asume Fase II y objetivo económico neto; en Fase I $z^*=0$ significa factibilidad del problema original (p. 171).
- **`P19`** (p. 4 — **respuesta múltiple `b` y `d`**): aunque `Apuntes Tema 3.pdf` vincula explícitamente la regresión $L_1$ al método Simplex (`b.`, pp. 175, 186, 218), también formula la regresión $L_1$ para resolverla con `linprog` (pp. 176–177), cuyo algoritmo por defecto incluye Punto Interior (`d.`, p. 174; pp. 186, 216). Al preguntar qué método se utiliza comúnmente para regresión $L_1$ formulada como PL, en el cierre definitivo ambas opciones (`b` y `d`) se configuran conjuntamente como respuesta múltiple obligatoria.
- **`P22`** (p. 5): «sin modificaciones» alude a la forma de igualdad (8.3) (minimización con $\mathbf{Ax}=\mathbf{b}$ sin pasar a maximización ni añadir holguras), pero presupone linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y disponer de una base factible inicial; si no se dispone de ella, puede ser necesario introducir variables artificiales y usar una Fase de inicio (p. 171).
- **`P23`** (p. 5): «siempre» en un punto extremo omite las hipótesis del Teorema 8.1 (existencia de óptimo y de vértice) y las soluciones múltiples no extremas en aristas/caras (p. 162).
- **`P25`** (p. 5): presupone minimización y búsqueda de un solo óptimo.
- **`P29`** (p. 6): se verifica conceptualmente (`d.`), si bien el Algoritmo 26 literal de la p. 191 inicializa `x_best ← x` con la relajación inicial antes de comprobar integralidad.
- **`P35`** (p. 7): «aumenta abruptamente el valor de la función objetivo» se refiere a la función objetivo *modificada con la barrera*, no a $f(x)$ sin barrera.
- **`P49`** (p. 10): describe gradientes paralelos (una igualdad) y atribuye conjuntamente a derivar respecto a $\mathbf{x}$ y $\boldsymbol{\lambda}$ el paralelismo, cuando derivar respecto a $\boldsymbol{\lambda}$ impone las restricciones $h_i(\mathbf{x})=0$.

---

## 5. Cuestiones que `Apuntes Tema 3.pdf` no permiten resolver por sí solos

1. **Resolución de las 5 preguntas `REQUIERE_REVISION` (`P11`, `P15`, `P33`, `P41`, `P42`):** los apuntes no bastan para resolverlas unívocamente porque el examen introduce convenciones opuestas (`P11`, `P41`), opciones corruptas (`P41`), contradicción con el texto (`P15`), redacciones ambiguas (`P33`) u omisión del sentido min/max (`P42`).
2. **Formulación $L_1$ con dos variables por residuo (`P21`):** `Apuntes Tema 3.pdf` (Sec. 8.6.1, ec. 8.7, p. 175) usa una única variable auxiliar $s_i$ por residuo; descomponer cada residuo como diferencia de dos no negativas ($r_i = r_i^+ - r_i^-$) requiere combinar la Sec. 8.3 (variables libres, p. 164) con conocimiento estándar de PL.
3. **Regresión $L_1$ vs. $L_2$ sin datos atípicos (`P50`):** los apuntes muestran el comportamiento con atípicos (Ej. 8.6 p. 178) y señalan que $L_1$ estima la mediana condicionada y $L_2$ la media (p. 186), pero no muestran explícitamente el caso sin atípicos; se concluye por teoría estadística estándar (media $\approx$ mediana bajo ruido simétrico sin *outliers*).
4. **Teorema de Weierstrass en PL acotada no vacía (`P40`):** los apuntes muestran gráficamente los cuatro casos en la Fig. 8.2 (p. 162) y definen politopo (p. 161), pero la garantía formal de existencia sobre un compacto no vacío requiere el teorema de Weierstrass estándar.
5. **Interpretación económica de $z^*=0$ (`P18`) y aplicaciones de inventario (`P48`):** se apoyan en conocimiento estándar de modelado en PL/PE además de los ejemplos del texto.

---

## 6. Dificultades de interpretación de las expresiones matemáticas en `Parcial_2oh.pdf`

| Pregunta | Texto literal impreso en PDF | Expresión matemática reconstruida | Impacto en la lectura |
|---|---|---|---|
| `P02` c) | `x = -2 + 12 z/(1 + z2).` | $x = -2 + \dfrac{12z}{1+z^2}$ | Medio: `z2` podría confundirse con $2z$ o una variable indexada $z_2$ si no se contrasta con ec. (6.3). |
| `P02` d) | `x = 12/(1 + ez).` | $x = \dfrac{12}{1+e^z}$ | Medio: `ez` podría leerse como producto $e\cdot z$ sin superíndice; no cambia la invalidez de `d.`. |
| `P03` enunc. | `f(x, y) = x2 + y2` | $f(x, y) = x^2 + y^2$ | Bajo/medio: `x2` podría confundirse con una variable $x_2$; el contexto `(x, y)` aclara que son cuadrados. |
| `P10` enunc. | `∇f = λ∇g` | $\nabla f(\mathbf{x}) = \lambda \nabla g(\mathbf{x})$ | Bajo: notación $g$ en lugar de $h$ para restricción de igualdad respecto a Cap. 7 de los apuntes. |
| `P11`, `P14`, `P41` | `parámetro de barrera (ρ)` | $f(\mathbf{x}) + \rho\, p_{\text{bar}}(\mathbf{x})$ vs. $f(\mathbf{x}) + \frac{1}{\rho}p_{\text{bar}}(\mathbf{x})$ | **Alto:** inversión de $\rho \leftrightarrow 1/\rho$ respecto a `Apuntes Tema 3.pdf` (ec. 10.5); provoca ambigüedad insalvable en `P11` y bloquea `P41`. |
| `P13`, `P19`, `P21`, `P43`, `P50` | `L1`, `L2` | Normas $L_1$ y $L_2$ | Nulo: subíndices planos legibles sin ambigüedad. |
| `P27` b) | `x = (a + b)/(1 + e(-z)).` | $x = \dfrac{a+b}{1+e^{-z}}$ | Bajo: pérdida de superíndice negativo; sigue siendo claramente incorrecta. |
| `P27` d) | `x = a + (b - a) sin2(z).` | $x = a + (b-a)\sin^2(z)$ | Medio: `sin2(z)` podría leerse como $\sin(2z)$ (cuya imagen sería $[2a-b, b]$, incorrecta) si no se verifica con el Ejercicio 6.7 (p. 138). |

---

## 7. Recomendaciones para la Fase 2 (antes de integrar en la aplicación)

1. **No incorporar en la app como preguntas corregibles:**
   - El duplicado **`P07`** (idéntico a `P06`).
   - Las **5 preguntas `REQUIERE_REVISION`** (`P11`, `P15`, `P33`, `P41`, `P42`), salvo que decidas reformular alguna expresamente (por ejemplo `P41`, reparando su opción `a.` y aclarando la convención de $\rho$, o `P42`, añadiendo «en un problema de minimización»).
2. **Decisión recomendada sobre `P21` y `P14`:**
   - En **`P21`**, la opción `c.` está truncada en el PDF original (*«...por variables en»*). Conviene decidir si se conserva anotando `[truncada en el original]`, si se completa editorialmente o si se excluye también del banco interactivo.
   - En **`P14`**, tras la consolidación definitiva con la convención $1/\rho$ de `Apuntes Tema 3.pdf` (ec. 10.5, p. 214, clave `a`), se mantiene en la práctica una advertencia previa visible explicando que reducir $\rho$ aumenta $1/\rho$ (la barrera domina el objetivo) y diferenciándolo de parametrizaciones alternativas del tipo $\mu\,p_{\text{barrier}}(\mathbf{x})$ con $\mu\to 0^+$.
3. **Normalización tipográfica en la app (si se aprueba en Fase 2):**
   - Al pasar las preguntas verificadas al formato de la app (`practica_template.html`), convendrá restaurar las expresiones matemáticas en LaTeX (`z^2`, `e^z`, `x^2+y^2`, `e^{-z}`, `\sin^2(z)`, `L_1`, `L_2`) dejando constancia de la corrección tipográfica respecto al PDF original.
