# Matriz de clasificación definitiva — Auditoría de las 23 preguntas (`22` condicionadas + `P19`)

> **Alcance:** revisión definitiva de las `22` preguntas clasificadas antes como `UNICIDAD_CONDICIONADA` más `P19` (`POSIBLE_RESPUESTA_MULTIPLE`), y consolidado sobre las `46` preguntas oficiales integradas en `parcial-2/practica/index.html`.  
> **Criterios:** `A. Respuesta única confirmada`, `B. Respuesta múltiple confirmada`, `C. Respuesta única condicionada`, `D. Distractor plausible` (nivel de alternativa), `E. Enunciado ambiguo o insuficiente`.

---

## 1. Matriz definitiva de las 23 preguntas revisadas

| ID | Clasificación | Opciones correctas | Opciones distractoras | Condición necesaria | Corrección en la app |
|---|---|---|---|---|---|
| `P02` | `C. Respuesta única condicionada` | `c` | `a`, `b`, `d` | Lectura tipográfica `z2` $\equiv z^2$ y `ez` $\equiv e^z$ (el enunciado con ec. 6.3 p. 130 permite resolverla). | Mantener clave `c` y `preNotice` tipográfico actual. |
| `P03` | `C. Respuesta única condicionada` | `a` | `b`, `c` *(D: distractor plausible)*, `d` | Lectura tipográfica `x2 + y2` $\equiv x^2+y^2$ y criterio comparativo «más sencillo» frente a Lagrange `c` (resoluble por pp. 132, 217). | Mantener clave `a` y `preNotice` tipográfico actual. |
| `P05` | `A. Respuesta única confirmada` | `d` | `a`, `b` *(D: distractor plausible)*, `c` | Ninguna (el paso de una SBF a otra distinta sigue una arista; en degeneración no cambia de vértice, p. 173). | Sin cambios (mantener clave `d` y observación de degeneración). |
| `P08` | `C. Respuesta única condicionada` | `c` | `a` *(D: distractor plausible)*, `b`, `d` | Forma estándar de minimización (ec. 6.1) y definición $p(\mathbf{x})\ge 0$ (ec. 10.1 p. 208); resoluble por convención uniforme del temario. | Mantener clave `c`; reforzar explicación aclarando minimización y $p(\mathbf{x})\ge 0$ frente a `a`. |
| `P10` | `C. Respuesta única condicionada` | `c` | `a`, `b`, `d` | Leer $g(\mathbf{x})=0$ como igualdad regular ($\nabla g\ne\mathbf{0}$, Teo. 7.1 p. 144) frente a la notación $h$ del Cap. 7, y «punto óptimo» como candidato estacionario. | Mantener clave `c` y `preNotice` actual sobre notación $g$ vs $h$. |
| `P12` | `C. Respuesta única condicionada` | `d` | `a` *(D: distractor plausible)*, `b`, `c` | Criterio de costes reducidos $c_j\ge 0$ para minimización en `Apuntes Tema 3.pdf` (pp. 168–170), excluyendo celda $-z$; `a.` descartada. | Mantener clave única `d` con explicación precisa de costes reducidos. |
| `P13` | `C. Respuesta única condicionada` | `d` | `a` *(D: distractor plausible)*, `b`, `c` | Leer «qué variables se optimizan» como las variables de la función objetivo linealizada ($\sum s_i$ en ec. 8.7; el PL optimiza conjuntamente $(a,b,\mathbf{s})$). | Mantener clave `d` y observación actual. |
| `P14` | `C. Respuesta única condicionada` | `a` | `b`, `c` *(D: distractor plausible)*, `d` | Convención $1/\rho$ de ec. (10.5) p. 214 ($\frac{1}{\rho}p_{\text{barrier}}$: disminuir $\rho$ aumenta $1/\rho$ y la barrera domina), frente a «en las últimas iteraciones». | **Corregida de `c` a `a`** con `preNotice` coherente sobre `1/ρ`. |
| `P18` | `C. Respuesta única condicionada` | `a` | `b`, `c`, `d` | Suponer **Fase II** (en Fase I $z^*=0$ indica factibilidad, p. 171) e interpretación económica neta sin compensación. | Mantener clave `a` y observación actual sobre Fase II vs Fase I. |
| `P19` | `B. Respuesta múltiple confirmada` | `b`, `d` *(ambas obligatorias)* | `a`, `c` | Ninguna: tanto `b` (`Método Simplex`) como `d` (`Método de Punto Interior`) responden literalmente al enunciado exacto («formulados como programación lineal», pp. 174–177, 186, 216, 218). | **Implementado:** selección múltiple estricta que exige marcar `b` y `d` conjuntamente. |
| `P22` | `C. Respuesta única condicionada` | `b` | `a` *(D: distractor plausible)*, `c`, `d` | Linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y disponer de una base factible inicial (si falta, puede requerir artificiales/Fase I, p. 171); «sin modificaciones» acotado a ec. (8.3). | **Implementado:** `preNotice` visible aclarando base factible inicial y Fase I si falta. |
| `P23` | `C. Respuesta única condicionada` | `b` | `a`, `c`, `d` | Hipótesis del Teorema 8.1 (p. 162): existencia de solución óptima y de al menos un vértice, leyendo «siempre» como «existe al menos un punto extremo óptimo» ante aristas con empates. | Mantener clave `b` y observación actual. |
| `P25` | `C. Respuesta única condicionada` | `c` | `a`, `b`, `d` *(D: distractor plausible)* | Problema de minimización (deducible de límite inferior de nodo vs límite superior conocido) y búsqueda estándar de un óptimo (Alg. 26 p. 191). | Mantener clave `c` y observación actual. |
| `P27` | `C. Respuesta única condicionada` | `d` | `a`, `b`, `c` | Lectura tipográfica `sin2(z)` $\equiv \sin^2(z)$ y `e(-z)` $\equiv e^{-z}$, más $a\le b$ (resoluble por contexto con Ej. 6.7 p. 138). | Mantener clave `d` y `preNotice` tipográfico actual. |
| `P29` | `A. Respuesta única confirmada` | `d` | `a`, `b`, `c` | Ninguna (la premisa explícita «en ninguna rama» junto a la enumeración exacta sin pérdida entera de pp. 189–190 implica infactibilidad). | Sin cambios (mantener clave `d` y nota didáctica del Alg. 26). |
| `P34` | `C. Respuesta única condicionada` | `d` | `a`, `b`, `c` | Extender definición de Cap. 8 (p. 162) a PE y leer «crecer o decrecer» según sentido de mejora (max o min) sobre puntos enteros factibles. | Mantener clave `d` y observación actual. |
| `P35` | `C. Respuesta única condicionada` | `d` | `a`, `b`, `c` | Leer «función objetivo» en `d` como *función objetivo modificada con la barrera* en minimización desde el interior (Fig. 10.2 pp. 213–215). | Mantener clave `d` y observación actual. |
| `P37` | `C. Respuesta única condicionada` | `a` | `b` *(D: distractor plausible)*, `c` *(D: distractor plausible)*, `d` *(D: distractor plausible)* | Lectura laxa de «de forma independiente» en `c` como resolución separada de cada relajación lineal con `linprog` (p. 189–191), obviando el acoplamiento de poda por `y_best`. | Mantener clave `a` y observación actual sobre `c`. |
| `P43` | `A. Respuesta única confirmada` | `c` | `a` *(D: distractor plausible)*, `b`, `d` | Ninguna (`c` responde al efecto de sensibilidad en $L_1$ frente a $L_2$; `a` es trivial en $\sum|r_i|$ y falsa para $\mathbf{f}$ del PL al perturbar $y_k$). | Mantener clave `c`; reforzar explicación de `a` en ficha de revisión. |
| `P48` | `C. Respuesta única condicionada` | `d` | `a` *(D: distractor plausible)*, `b` *(D: distractor plausible)*, `c` *(D: distractor plausible)* | Diferenciar `b`, `c` (literales Cap. 9) de `a` (*Gestión de inventario*, aplicación adicional estándar: lotes discretos, binarias y costes fijos). | **Implementado:** mantener `d` con `preNotice` y explicación diferenciando fuentes. |
| `P49` | `C. Respuesta única condicionada` | `c` | `a`, `b` *(D: distractor plausible)*, `d` | Leer `c` como síntesis del caso $\ell=1$ igualdad (con $\ell>1$ es combinación lineal, p. 145) y recordar que $\partial\mathcal{L}/\partial\boldsymbol{\lambda}=\mathbf{0}$ impone $h_i=0$. | Mantener clave `c` y observación actual. |
| `P50` | `C. Respuesta única condicionada` | `d` | `a`, `b`, `c` *(D: distractor plausible)* | No es teorema: similitud $L_1\approx L_2$ sin atípicos depende de los datos y del modelo de ruido (ruido simétrico, p. 186); `d` es la respuesta esperada condicionada. | **Implementado:** mantener `d` condicionada con `preNotice` estadístico explícito. |
| `P53` | `A. Respuesta única confirmada` | `d` | `a`, `b` *(D: distractor plausible)*, `c` | Ninguna (`d` describe el ámbito completo del Cap. 10 en Cuadro 6.1 p. 129, ec. 10.2 p. 208 y Sec. 10.4 p. 218; `b` es un subcaso incompleto). | Mantener clave `d`; reforzar explicación de `b` señalando su carácter incompleto. |

---

## 2. Resumen cuantitativo de las 23 preguntas revisadas

| Categoría (nivel de pregunta) | N.º (sobre 23) | % (sobre 23) | Preguntas |
|---|---:|---:|---|
| `A. Respuesta única confirmada` | **4** | 17,4 % | `P05`, `P29`, `P43`, `P53` *(promovidas desde `UNICIDAD_CONDICIONADA`)* |
| `B. Respuesta múltiple confirmada` | **1** | 4,3 % | `P19` (`b`, `d`) |
| `C. Respuesta única condicionada` | **18** | 78,3 % | `P02`, `P03`, `P08`, `P10`, `P12`, `P13`, `P14`, `P18`, `P22`, `P23`, `P25`, `P27`, `P34`, `P35`, `P37`, `P48`, `P49`, `P50` |
| `E. Enunciado ambiguo o insuficiente` | **0** | 0,0 % | — |
| **Total revisado** | **23** | **100,0 %** | |

- **Opciones clasificadas como `D. Distractor plausible` (nivel de alternativa):** **`18` opciones** en **`14` preguntas**:
  - `12` distractores plausibles individuales: `P03 (c)`, `P05 (b)`, `P08 (a)`, `P12 (a)`, `P13 (a)`, `P14 (c)`, `P22 (a)`, `P25 (d)`, `P43 (a)`, `P49 (b)`, `P50 (c)`, `P53 (b)`.
  - `6` opciones parcialmente ciertas pero incompletas en preguntas de «Todas las otras respuestas son correctas»: `P37 (b, c, d)` y `P48 (a, b, c)`.

---

## 3. Balance consolidado sobre las 46 preguntas oficiales integradas

Tras verificar expresamente que **ninguna de las `23` preguntas confirmadas en la auditoría previa (`P01, P04, P06, P09, P16, P17, P20, P24, P26, P28, P30, P31, P32, P36, P38, P39, P40, P44, P45, P46, P47, P51, P52`) queda contradicha** por los hallazgos sobre estas `23`, la situación definitiva de la colección oficial completa es:

| Clasificación definitiva | N.º (sobre 46) | % (sobre 46) | Desglose |
|---|---:|---:|---|
| `A. Respuesta única confirmada` | **27** | 58,7 % | `23` previas + `4` promovidas (`P05`, `P29`, `P43`, `P53`) |
| `B. Respuesta múltiple confirmada` | **1** | 2,2 % | `P19` (`b`, `d`) |
| `C. Respuesta única condicionada` | **18** | 39,1 % | `P02`, `P03`, `P08`, `P10`, `P12`, `P13`, `P14`, `P18`, `P22`, `P23`, `P25`, `P27`, `P34`, `P35`, `P37`, `P48`, `P49`, `P50` |
| `E. Enunciado ambiguo o insuficiente` | **0** | 0,0 % | *(las ambiguas `P11`, `P15`, `P33`, `P42` ya permanecen excluidas del banco)* |
| **Total integrado en la app** | **46** | **100,0 %** | `45/46` de clave única (`27 A + 18 C`, con `P14` corregida a `a`) + `1/46` múltiple estricta (`P19`: `b`, `d`) |
