# Resumen de unicidad de respuesta — Examen oficial (`Parcial_2oh.pdf`)

> **Alcance:** `46` preguntas oficiales incorporadas en `parcial-2/practica/index.html` (de `P01`–`P53`, excluidas `P07`, `P11`, `P15`, `P21`, `P33`, `P41`, `P42`).  
> **Referencia académica principal:** `Apuntes Tema 3.pdf` (Capítulos 6–10; páginas impresas 123–223 / páginas PDF 1–101).  
> **Actualización de cierre definitivo:** esta tabla refleja las claves definitivas tras la auditoría definitiva: `P14` corregida de `c` a `a` bajo la convención $1/\rho$ de `Apuntes Tema 3.pdf`, y `P19` configurada como respuesta múltiple estricta (`b`, `d`).

---

## 1. Contadores finales por categoría obligatoria

| Clasificación de unicidad | N.º de preguntas | Porcentaje (sobre 46) | Preguntas |
|---|---:|---:|---|
| `UNICIDAD_CONFIRMADA` | 23 | 50,0 % | `P01`, `P04`, `P06`, `P09`, `P16`, `P17`, `P20`, `P24`, `P26`, `P28`, `P30`, `P31`, `P32`, `P36`, `P38`, `P39`, `P40`, `P44`, `P45`, `P46`, `P47`, `P51`, `P52` |
| `UNICIDAD_CONDICIONADA` | 22 | 47,8 % | `P02`, `P03`, `P05`, `P08`, `P10`, `P12`, `P13`, `P14`, `P18`, `P22`, `P23`, `P25`, `P27`, `P29`, `P34`, `P35`, `P37`, `P43`, `P48`, `P49`, `P50`, `P53` |
| `POSIBLE_RESPUESTA_MULTIPLE` | 1 | 2,2 % | `P19` |
| `ENUNCIADO_AMBIGUO` | 0 | 0,0 % | *(ninguna entre las 46 incorporadas; las ambiguas `P11`, `P33`, `P42` ya estaban excluidas)* |
| `CLAVE_INCORRECTA` | 0 | 0,0 % | — |
| `NO_VERIFICABLE` | 0 | 0,0 % | — |
| **Total auditado en aplicación** | **46** | **100,0 %** | `P01`–`P53` (sin las `7` excluidas) |

---

## 2. Tabla resumen de las 46 preguntas incorporadas

| ID | Clave actual | Clasificación de unicidad | N.º alt. pot. correctas | Referencia principal en `Apuntes Tema 3.pdf` | Motivo de cualquier observación |
|---|---|---|---:|---|---|
| `P01` | `a` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 10, Intro p. 207 (PDF p. 85); Sec. 10.3 pp. 213–214 (PDF pp. 91–92) | Ninguna; `a` literal y distractores claramente falsos. |
| `P02` | `c` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 6, Sec. 6.4.1, ec. (6.3)–(6.4), p. 130 (PDF p. 8) | Errata tipográfica en PDF (`z2` por $z^2$ en `c.`, `ez` por $e^z$ en `d.`). |
| `P03` | `a` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 6, Sec. 6.4.2 y Ej. 6.3, pp. 132–133 (PDF pp. 10–11); Cap. 10, Sec. 10.4 p. 217 (PDF p. 95) | Errata tipográfica `x2 + y2` por $x^2+y^2$; requiere criterio comparativo «el más sencillo» frente a Lagrange (`c.`, válida pero más laboriosa). |
| `P04` | `b` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 9, Sec. 9.1 p. 188 (PDF p. 66); Sec. 9.3, Ej. 9.3 p. 192 (PDF p. 70) | Ninguna; `b.` explicita el sentido de maximización. |
| `P05` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 8, Sec. 8.4.1–8.4.2, pp. 166–168 (PDF pp. 44–46); Sec. 8.4.5 p. 173 (PDF p. 51) | Interpretación geométrica («arista» por «vértices vecinos»); omite el caso degenerado ($b_p=0$, donde cambia la base sin moverse de vértice); `b.` es solo cálculo auxiliar de una base. |
| `P06` | `d` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 6, Def. 6.1 p. 126 (PDF p. 4); Cap. 9, pp. 187–188 (PDF pp. 65–66) | Ninguna para unicidad (`b.` falsa y `c.` describe PLEM mixta, invalidando `a.`); duplicado literal `P07` ya excluido. |
| `P08` | `c` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 10, Sec. 10.1, ec. (10.1)–(10.2), p. 208 (PDF p. 86) | Omite «minimización» y convención $p(\mathbf{x})\ge 0$; algebraicamente restar un término negativo (`a.`) equivaldría a sumar un positivo, pero contradice la definición explícita del temario. |
| `P09` | `d` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 10, Sec. 10.3, pp. 213–215 (PDF pp. 91–93) | Ninguna; `c.` es propiedad colateral que no explica el papel de barrera y `b.` contradice los requisitos de la p. 214. |
| `P10` | `c` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 7, Sec. 7.1.1, ec. (7.2), Fig. 7.1, Ej. 7.1 y Teo. 7.1, pp. 142–144 (PDF pp. 20–22) | Usa $g$ para igualdad ($h$ en apuntes), asume regularidad ($\nabla g\ne\mathbf{0}$) y alude a «punto óptimo» aunque aplica a todo punto estacionario restringido. |
| `P12` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 8, Sec. 8.4.2 p. 168 (PDF p. 46); Alg. 25 p. 169 (PDF p. 47); Ej. 8.4–8.5 pp. 170, 173 (PDF pp. 48, 51) | Depende de la convención de signos de la tabla de `Apuntes Tema 3.pdf` (otra convención invierte a `a.`) y excluye la celda $-z$ de la esquina derecha. |
| `P13` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 8, Sec. 8.6.1 y 8.6.3, ec. (8.7), pp. 175–177 (PDF pp. 53–55) | El PL optimiza conjuntamente $(a,b,s_1,\dots,s_N)$, pero solo las auxiliares $s_i$ entran en la función objetivo ($\sum s_i$). |
| `P14` | `a` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 10, Sec. 10.3, ec. (10.5) y Alg. 29 p. 214 (PDF p. 92); Notas p. 222 (PDF p. 100) | **Corregida de `c` a `a` en cierre definitivo:** bajo la convención $\frac{1}{\rho}p_{\text{barrier}}$ de `Apuntes Tema 3.pdf`, reducir $\rho$ aumenta $1/\rho$ y la barrera domina el objetivo (`a.`); mantiene advertencia previa visible por la mención «en las últimas iteraciones». |
| `P16` | `d` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 6, Sec. 6.2 p. 128 (PDF p. 6); Cap. 9, pp. 187–188 (PDF pp. 65–66) | Ninguna en el temario (circumscrito a PLEM lineal; `a.` no define el concepto). |
| `P17` | `a` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 10, Sec. 10.1 p. 208 (PDF p. 86) y Sec. 10.1.2 p. 209 (PDF p. 87) | Ninguna; criterio literal $p(\mathbf{x})<\epsilon$ de la p. 209. |
| `P18` | `a` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 8, Sec. 8.1 p. 160 (PDF p. 38); Sec. 8.4.4 p. 171 (PDF p. 49); Sec. 8.4.5 p. 173 (PDF p. 51) | Presupone estar en **Fase II** (en Fase I $z^*=0$ significa factibilidad) e interpretación económica neta sin compensación. |
| `P19` | `b`, `d` | `POSIBLE_RESPUESTA_MULTIPLE` | 2 | Cap. 8, Sec. 8.4.6 p. 174 (PDF p. 52), Sec. 8.6.1 p. 175 (PDF p. 53), Sec. 8.6.3 pp. 176–177 (PDF pp. 54–55), Notas p. 186 (PDF p. 64); Cap. 10, p. 216, 218 (PDF p. 94, 96) | **Confirmada y configurada como respuesta múltiple estricta (`b` y `d` simultáneas):** `b.` (Simplex) se cita en pp. 175, 186 y 218, y `d.` (Punto Interior) resuelve PL mediante `linprog` (pp. 174, 176–177, 216). |
| `P20` | `a` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 6, Sec. 6.4.2, pp. 132–135 (PDF pp. 10–13) | Ninguna; primera limitación explícita de las pp. 134–135. |
| `P22` | `b` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 8, Sec. 8.3 ec. (8.3) p. 164 (PDF p. 42); Sec. 8.4 p. 166 (PDF p. 44); Sec. 8.4.4 p. 171 (PDF p. 49) | **Hipótesis omitidas:** «sin modificaciones» alude a la forma de igualdad (8.3), pero requiere linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y una base factible inicial (si falta, puede requerir variables artificiales y Fase I, p. 171). Lleva `preNotice`. |
| `P23` | `b` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 6, Sec. 6.2 p. 128 (PDF p. 6); Cap. 8, Sec. 8.2, Teo. 8.1 y Fig. 8.2, pp. 161–162 (PDF pp. 39–40) | «Siempre» en `b.` omite las hipótesis del Teorema 8.1 (existencia de óptimo y de vértice) y las soluciones múltiples no extremas sobre aristas/caras. |
| `P24` | `a` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 8, Sec. 8.4.4, ec. (8.6) y Ej. 8.5, pp. 171–172 (PDF pp. 49–50) | Ninguna; papel constructivo literal en Fase I. |
| `P25` | `c` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 9, Sec. 9.3, p. 190 (PDF p. 68) y Alg. 26, p. 191 (PDF p. 69) | Presupone problema de **minimización** (en maximización se invierten las cotas) y búsqueda de un único óptimo (no todos los empatados). |
| `P26` | `b` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 8, Sec. 8.4.1 p. 166 (PDF p. 44); Sec. 8.4.4 p. 171 (PDF p. 49) | Ninguna; definición literal de la p. 166. |
| `P27` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 6, Ej. propuesto 6.7, p. 138 (PDF p. 16); Sec. 6.4.1 p. 130 (PDF p. 8) | Errata tipográfica en PDF (`sin2(z)` por $\sin^2(z)$ en `d.`, `e(-z)` por $e^{-z}$ en `b.`) y supuesto $a\le b$. |
| `P28` | `b` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 10, Sec. 10.1.2–10.1.3 y Ej. 10.2, pp. 209–210 (PDF pp. 87–88) | Ninguna; formula con exactitud «puede no garantizar» y describe el equilibrio $\nabla f + 2\rho h\nabla h = \mathbf{0}$. |
| `P29` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 9, Sec. 9.3 y Alg. 26, pp. 189–191 (PDF pp. 67–69); Cap. 6, Def. 6.1 p. 126 (PDF p. 4) | Presupone terminación finita del árbol; conviene anotar que el pseudocódigo literal del Algoritmo 26 (p. 191) inicializa `x_best ← x` con la relajación continua sin devolver estado explícito de infactibilidad. |
| `P30` | `b` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 10, Intro p. 207 (PDF p. 85); Sec. 10.1.2–10.1.3, pp. 209–211 (PDF pp. 87–89) | Ninguna; resume el compromiso entre infactibilidad ($\rho$ pequeño) y mal condicionamiento ($\rho$ grande). |
| `P31` | `c` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 6, Sec. 6.3 p. 129 (PDF p. 7); Cap. 10, pp. 207–208, 218 (PDF pp. 85–86, 96) | Ninguna relevante («uno sin restricciones» resume la secuencia iterativa sin restricciones). |
| `P32` | `d` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 7, Intro y Sec. 7.1, pp. 141–146 (PDF pp. 19–24); Ej. 7.1 p. 143; Ej. 7.4 p. 154 (PDF p. 32) | Ninguna relevante (condición necesaria de primer orden sujeta a regularidad, con clasificación posterior). |
| `P34` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 8, Sec. 8.2 p. 162 (PDF p. 40) (extendido al Cap. 9) | Definición ubicada en el Cap. 8 (PL) y generalizada a PE; «crecer o decrecer» debe entenderse en la dirección de mejora (max o min) sobre puntos enteros factibles. |
| `P35` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 10, Sec. 10.3 y Fig. 10.2, pp. 213–215 (PDF pp. 91–93); Ej. 10.5 p. 216 (PDF p. 94) | «Función objetivo» en `d.` debe leerse como *función objetivo modificada con la barrera* en minimización acercándose desde el interior. |
| `P36` | `a` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 6, Cuadro 6.1 p. 129 (PDF p. 7); Cap. 10, Sec. 10.3–10.4, pp. 216–218 (PDF pp. 94–96) | Ninguna; `b.`, `c.` y `d.` son individualmente verdaderas pero incompletas frente a `a.` («Elige la opción más adecuada»). |
| `P37` | `a` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 9, Sec. 9.3 y Alg. 26, pp. 189–191 (PDF pp. 67–69) | Requiere leer `c.` («de forma independiente») en sentido laxo de resolución separada de cada relajación lineal, pues la poda depende de la incumbente global `y_best`. |
| `P38` | `a` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 9, pp. 187–191 (PDF pp. 65–69); Notas p. 205 (PDF p. 83) | Ninguna; el Simplex solo basta en la excepción de matrices totalmente unimodulares con $\mathbf{b}$ entero (p. 205). |
| `P39` | `c` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 8, Sec. 8.4.2 p. 168 (PDF p. 46); Alg. 25 p. 169 (PDF p. 47); Ej. 8.4 pp. 170–171 (PDF pp. 48–49) | Ninguna; describe directamente los costes reducidos $c_j$. |
| `P40` | `d` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 8, Sec. 8.2 y Fig. 8.2, pp. 161–162 (PDF pp. 39–40) | Ninguna; condición suficiente estándar coherente con la Fig. 8.2. |
| `P43` | `c` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 8, Sec. 8.6 p. 175 (PDF p. 53); Sec. 8.6.3 pp. 176–177 (PDF pp. 54–55); Ej. 8.6 p. 178 (PDF p. 56) | `a.` («Modifica la función objetivo») es literalmente cierta en sentido trivial para la suma $\sum|r_i|$ (falsa para el vector $\mathbf{f}$ del PL al perturbar $y_k$), pero irrelevante para explicar la sensibilidad frente a `c.`. |
| `P44` | `b` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 8, Sec. 8.4.5, p. 173 (PDF p. 51) | Ninguna; formula con rigor tanto las soluciones múltiples como el caso degenerado ($b_p=0$). |
| `P45` | `b` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 7, Sec. 7.1.2–7.1.3, pp. 143–145 (PDF pp. 21–23) | Ninguna; definición literal de $\nabla\mathcal{L}(\mathbf{x},\boldsymbol{\lambda})=\mathbf{0}$ (igualdades). |
| `P46` | `b` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 9, Sec. 9.3 p. 190 (PDF p. 68) y Ej. 9.3, pp. 192–193 (PDF pp. 70–71) | Ninguna; explicita «maximización» y «puede descartarse». |
| `P47` | `c` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 6, Sec. 6.4.2, Ej. 6.4 y limitaciones, pp. 132–135 (PDF pp. 10–13) | Ninguna; conclusión directa de la p. 135. |
| `P48` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 9, Intro p. 187 (PDF p. 65); Sec. 9.5 p. 195 (PDF p. 73); Ej. pp. 198, 203–204 (PDF pp. 76, 81–82); Notas p. 205 (PDF p. 83) | `b.` y `c.` son literales en Cap. 9; `a.` (*Gestión de inventario*) es aplicación adicional estándar (lotes/binarias/costes fijos). Lleva `preNotice` diferenciando fuentes. |
| `P49` | `c` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 7, Sec. 7.1.2–7.1.3, pp. 143–145 (PDF pp. 21–23) | Atribución imprecisa: derivar respecto a $\boldsymbol{\lambda}$ impone $h_i=0$ (es $\nabla_{\mathbf{x}}\mathcal{L}=\mathbf{0}$ lo que relaciona gradientes), y con $\ell>1$ restricciones hay combinación lineal, no paralelismo simple. |
| `P50` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 8, Sec. 8.6 p. 175 (PDF p. 53); Ej. 8.6 pp. 177–178 (PDF pp. 55–56); Notas p. 186 (PDF p. 64) | No es un teorema matemático: la similitud $L_1\approx L_2$ sin atípicos depende de los datos y del modelo de ruido (ruido simétrico, p. 186). Lleva `preNotice`. |
| `P51` | `b` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 10, Sec. 10.1.2, Alg. 27 p. 209 (PDF p. 87) | Ninguna; actualización literal $\rho\leftarrow\gamma\rho$ del Algoritmo 27. |
| `P52` | `c` | `UNICIDAD_CONFIRMADA` | 1 | Cap. 10, Sec. 10.3 y Alg. 29, p. 214 (PDF p. 92); Ej. 10.4 p. 220 (PDF p. 98) | Ninguna relevante («dentro» denota interior estricto frente a `b.` vértice y `d.` borde). |
| `P53` | `d` | `UNICIDAD_CONDICIONADA` | 1 | Cap. 6, Cuadro 6.1 p. 129 (PDF p. 7); Cap. 10, ec. (10.2) p. 208 (PDF p. 86) y Sec. 10.4 p. 218 (PDF p. 96) | `b.` (no lineales con restricciones de igualdad) es un subconjunto verdadero pero incompleto de `d.` (que cubre desigualdades e igualdades de la ec. 10.2), y el enunciado omite «Elige la opción más adecuada». |

---

## 3. Situación de las 7 preguntas excluidas (confirmación sin reincorporación)

| ID | Página | Motivo principal de exclusión | ¿Excluida por falta de unicidad? | Valoración |
|---|---|---|---|---|
| `P07` | p. 2 | Duplicado literal exacto de `P06` | No (tendría `UNICIDAD_CONFIRMADA` en `d.`) | Exclusión adecuada. |
| `P11` | pp. 2–3 | Conflicto directo de convención de $\rho$ (`c.` bajo ec. 10.5 vs `d.` bajo convención inversa de `P14`/`P41`) | **Sí** | Exclusión adecuada. |
| `P15` | p. 3 | `a. Todas las otras...` incluye `b.`, contradicha por pp. 214 y 220; `d.` sin método de referencia frente a `c.` | **Sí** | Exclusión adecuada. |
| `P21` | p. 4 | Opción `c.` `[truncada en el original]`; uso de 2 variables por residuo distinto al de los apuntes (p. 175) e imprecisión en `a.` | Parcialmente (defecto editorial + rigor) | Exclusión adecuada. |
| `P33` | pp. 6–7 | Ambigüedad real entre `b.` ($O(1/\rho)$ vs mal condicionamiento) y `d.` (paráfrasis imprecisa de Fig. 10.1) | **Sí** | Exclusión adecuada. |
| `P41` | p. 8 | Opción `a.` repite literalmente el enunciado + convención invertida de $\rho$ frente a ec. (10.5) | Parcialmente (corrupción de opción + convención) | Exclusión adecuada. |
| `P42` | p. 8 | Omite si el problema es de minimización (`a.`) o maximización (cota superior de relajación, Ej. 9.3 p. 192) | **Sí** | Exclusión adecuada. |
