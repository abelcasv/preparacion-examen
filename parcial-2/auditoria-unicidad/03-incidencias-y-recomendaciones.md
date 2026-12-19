# Incidencias de unicidad y recomendaciones de uso y estudio

Este documento clasifica las incidencias detectadas al auditar la unicidad de las `46` preguntas oficiales integradas en `parcial-2/practica/index.html` y propone medidas pedagógicas o de configuración **sin modificar nunca los enunciados ni las opciones originales de `Parcial_2oh.pdf`**.

---

> **Actualización de cierre definitivo:** siguiendo la auditoría definitiva posterior y el cierre de la preparación, **`P19`** ya está configurada en la aplicación como pregunta de **respuesta múltiple estricta (`b` y `d` obligatorias)**, **`P14`** se corrigió de clave `c` a **`a`** conforme a la convención $1/\rho$ de `Apuntes Tema 3.pdf`, y **`P14`, `P19`, `P22`, `P48` y `P50`** muestran avisos previos visibles (`preNotice`).

## 1. Preguntas con respuesta múltiple (`1` de `46`)

### `P19` — Regresión $L_1$ formulada como programación lineal (`b.` y `d.`)
- **Clave definitiva en la app:** **`b`, `d`** (selección múltiple estricta: ambas obligatorias).
- **Alternativas defendibles en `Apuntes Tema 3.pdf`:** **`b.` (`Método Simplex`)** y **`d.` (`Método de Punto Interior`)**.
- **Motivo académico:** El texto docente menciona expresamente el método Simplex al linealizar la norma $L_1$ (Sec. 8.6.1 p. 175, variante especializada de Barrodale y Roberts en p. 186, resumen Sec. 10.4 p. 218). Sin embargo, el mismo capítulo formula la regresión lineal $L_1$ explícitamente para resolverla con `linprog` (Sec. 8.6.3, pp. 176–177) tras definir en la Sec. 8.4.6 (p. 174) que `linprog` «por defecto, utiliza un método de punto interior o un método dual Simplex», y reiterar en las pp. 186 y 216 que los métodos de punto interior resuelven programación lineal de forma competitiva.
- **Resolución aplicada:** Configurada en la aplicación como respuesta múltiple estricta que exige marcar conjuntamente `b` y `d` (marcar una sola es incorrecto) y acompañada de aviso previo visible.

---

## 2. Nota histórica sobre corrección de clave (`P14`: de `c` a `a`)

En la primera revisión se había asignado provisionalmente la clave `c` a `P14` al detectar la frase «en las últimas iteraciones»; en el cierre definitivo, al contrastar directamente con la ec. (10.5) de `Apuntes Tema 3.pdf`, se corrigió la clave a **`a`** (única pregunta que cambió de clave respecto a la integración inicial).

---

## 3. Preguntas ambiguas (`0` de `46`) o dependientes de convenciones y supuestos omitidos (`22` `UNICIDAD_CONDICIONADA`)

Ninguna de las `46` preguntas incorporadas presenta una ambigüedad insalvable de tipo `ENUNCIADO_AMBIGUO` (las preguntas genuinamente ambiguas —`P11`, `P33` y `P42`— y las defectuosas —`P15`, `P21` y `P41`— ya habían sido excluidas). Sin embargo, **`22` preguntas (`47,8 %`)** dependen de convenciones del curso, correcciones tipográficas o supuestos implícitos que conviene clasificar según su impacto académico:

### 3.1. Impacto alto (convención invertida o hipótesis omitidas sustanciales) — `2` preguntas

1. **`P14` (p. 3 — reducción excesiva de $\rho$ en Punto Interior, clave definitiva `a`)**
   - *Problema y resolución:* `Apuntes Tema 3.pdf` (Cap. 10, ec. 10.5, p. 214) divide por $\rho$ ($\frac{1}{\rho}p_{\text{barrier}}$): al disminuir $\rho$ crece $1/\rho$ y la barrera pasa a dominar la función objetivo (`a.`). Aunque el enunciado añade «en las últimas iteraciones» (propio de parametrizaciones externas $\mu\,p_{\text{barrier}}$ con $\mu\to 0^+$, donde inicialmente se valoró `c`), en la consolidación definitiva se corrige la clave a **`a`** con aviso previo obligatorio explicando la formulación $1/\rho$.
2. **`P22` (p. 5 — adaptación de minimización con igualdades al método Simplex, clave `b`)**
   - *Problema y resolución:* `b.` (*«Se resuelve directamente sin modificaciones»*) omite requisitos de las Sec. 8.3–8.4.4 (pp. 164, 171): linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y **disponer de una base factible inicial** (si no se dispone de ella, puede ser necesario introducir variables artificiales y usar una Fase de inicio, p. 171). Incorpora aviso previo visible (`preNotice`) en la aplicación.

### 3.2. Impacto medio (erratas tipográficas, convenciones de signo/notación, sentido min/max o respuesta más completa) — `17` preguntas

| Grupo | Preguntas | Motivo concreto | Resolución recomendada sin alterar el enunciado |
|---|---|---|---|
| **Erratas tipográficas de PDF** | `P02`, `P03`, `P27` | Pérdida de superíndices: `z2`/`ez` (`P02`), `x2 + y2` (`P03`), `e(-z)`/`sin2(z)` (`P27`). En `P03` además `c.` (Lagrange) es válida aunque menos sencilla que `a.`. | Mantener los avisos previos (`preNotice`) ya presentes en la app aclarando la notación con superíndices. |
| **Convención de notación o signos de tabla** | `P08`, `P10`, `P12`, `P13`, `P49` | `P08`: presupone minimización y $p(\mathbf{x})\ge 0$ (frente a `a.` algebraicamente equivalente con signo invertido). `P10`: usa $g$ para igualdad ($h$ en Cap. 7), regularidad y «punto óptimo» por estacionario. `P12`: depende de la convención de costes reducidos de `Apuntes Tema 3.pdf` y excluye celda $-z$. `P13`: el PL optimiza conjuntamente $(a,b,s_i)$, aunque solo $s_i$ está en $\mathbf{f}$. `P49`: atribuye a derivar respecto a $\boldsymbol{\lambda}$ el paralelismo (impone $h_i=0$) y generaliza el caso de 1 igualdad. | En `P10`: mantener `preNotice`. En `P08`, `P12`, `P13`, `P49`: añadir o reforzar nota explicativa en estudio recordando la convención exacta del Cap. 7/8/10. |
| **Sentido min/max, fase o hipótesis de teorema omitidos** | `P18`, `P23`, `P25`, `P35` | `P18`: supone Fase II (en Fase I $z^*=0$ significa factibilidad) y objetivo neto. `P23`: «siempre» omite hipótesis del Teorema 8.1 (existencia de óptimo/vértices) y óptimos múltiples en aristas. `P25`: omite minimización y búsqueda de un solo óptimo. `P35`: dice «función objetivo» por «función objetivo modificada con barrera» en minimización desde el interior. | Mantener observación de estudio y añadir advertencia breve en `P18`/`P25` indicando expresamente la fase y el sentido asumidos. |
| **Apoyo externo al temario o lectura laxa** | `P37`, `P43`, `P48`, `P50`, `P53` | `P37`: exige lectura laxa de «de forma independiente» (`c.`) pese al acoplamiento por `y_best`. `P43`: `a.` es cierta en sentido trivial algebraico para $\sum|r_i|$ aunque irrelevante frente a sensibilidad (`c.`). `P48`: «Gestión de inventario» (`a.`) no se cita literalmente en el Cap. 9. `P50`: el caso sin atípicos se infiere de mediana vs media (p. 186) bajo ruido simétrico. `P53`: `b.` es subconjunto verdadero pero incompleto de `d.`, y el enunciado omite «Elige la opción más adecuada». | Documentar en la ficha de estudio la precisión correspondiente (ver Apartado 4 sobre los **4 casos nuevos** detectados en esta auditoría). |

### 3.3. Impacto bajo (matiz geométrico o de terminación finita) — `3` preguntas

- **`P05` (p. 1):** «a lo largo de una arista» expresa geométricamente el paso a un vértice vecino (p. 166), omitiendo el caso degenerado ($b_p=0$, p. 173).
- **`P29` (p. 6):** presupone terminación tras agotar un árbol finito (y cabe recordar que el Algoritmo 26 literal de p. 191 inicializa `x_best` con la relajación raíz).
- **`P34` (p. 7):** extiende al Cap. 9 la definición de «no acotado» del Cap. 8 (p. 162) y requiere leer «crecer o decrecer» según la dirección de optimización.

---

## 4. Preguntas que necesitan advertencia explícita para estudiar

### 4.1. Ya advertidas en la integración actual (`20` `VERIFICADA_CON_OBSERVACION` + `5` `preNotice`)
La aplicación muestra aviso previo antes de responder (`preNotice`) en **`P02`, `P03`, `P10`, `P14`, `P19`, `P22`, `P27`, `P48` y `P50`**, además de la ficha de observación en las **`20`** preguntas `VERIFICADA_CON_OBSERVACION` y la diferenciación de fuentes en **`P48`**.

### 4.2. Nuevas preguntas detectadas en esta auditoría que conviene advertir (`4` preguntas)
Cuatro preguntas que figuraban en la fase anterior como `VERIFICADA` sin observación pasan aquí a `UNICIDAD_CONDICIONADA` y se recomienda añadirles una breve nota de estudio en una futura actualización (si el usuario lo autoriza):

1. **`P08`:** advertir explícitamente que los apuntes trabajan en minimización estándar con penalización $p(\mathbf{x})\ge 0$ (ec. 10.1–10.2, p. 208), motivo por el cual `a.` se descarta pese a su equivalencia algebraica formal $-(-q)=+q$.
2. **`P43`:** advertir que `a.` (*«Modifica la función objetivo»*) puede resultar engañosa por ser literalmente cierta de forma trivial en $\sum |ax_i+b-y_i|$ (no así en $\mathbf{f}$ del PL), pero el objetivo de la pregunta es comparar sensibilidad entre $L_1$ y $L_2$ (`c.`).
3. **`P48`:** advertir que *Gestión de inventario* (`a.`) es aplicación estándar válida de programación entera aunque el término literal no aparezca en el Cap. 9 (sí *producción*, *logística* y *transporte*).
4. **`P53`:** advertir que `b.` es un caso particular verdadero (solo igualdades), pero incompleto respecto a `d.` que cubre la definición completa (desigualdades e igualdades, ec. 10.2 y p. 218).

Además, en **`P22`** conviene ascender su nota a aviso previo visible antes de responder (junto a `P14`) para evitar que un alumno confunda «sin modificaciones» con ausencia de Fase I / variables artificiales.

---

## 5. Preguntas recomendadas para exclusión temporal de la práctica estricta

1. **Exclusión temporal recomendada directamente (`1` pregunta):**
   - **`P19`:** es la única pregunta incorporada cuya clasificación es `POSIBLE_RESPUESTA_MULTIPLE` (`b.` y `d.` ambas respaldadas en `Apuntes Tema 3.pdf`). Hasta no decidir editorialmente si se añade un aviso que circunscriba la pregunta al método clásico del resumen de la p. 218 o si se excluye de tests estrictos de clave única, penalizar a quien responda `d.` (Punto Interior / `linprog`, p. 174) carece de justificación académica inequívoca.
2. **Candidatas opcionales a exclusión solo si se adopta criterio máximo de pureza (`2` preguntas adicionales):**
   - **`P14`:** aunque es resoluble mediante la referencia temporal «en las últimas iteraciones» y ya cuenta con aviso previo destacado en la app, usa la convención de $\rho$ invertida respecto a la ec. (10.5) de `Apuntes Tema 3.pdf`.
   - **`P22`:** su alternativa `b.` («sin modificaciones») simplifica en exceso la ec. (8.3) al omitir la Fase I (p. 171); es preferible conservarla **solo con aviso previo aclaratorio** y excluirla únicamente en modo de evaluación estricta sin pistas.
3. **Confirmación sobre las `7` preguntas ya excluidas:**
   - **`P07`, `P11`, `P15`, `P21`, `P33`, `P41`, `P42`** deben permanecer **excluidas** definitivamente (especialmente `P11`, `P15`, `P33` y `P42`, que sufren problemas reales de falta de unicidad o ambigüedad insalvable).

---

## 6. Resumen de acciones propuestas (todas sin tocar enunciados ni claves en esta fase)

1. Conservar intactos los `46` enunciados y opciones literales de `Parcial_2oh.pdf`.
2. Si autorizas una actualización menor posterior en la app:
   - Retirar o marcar claramente `P19` en el modo de examen estricto por doble respuesta (`b.` / `d.`).
   - Añadir nota de estudio a `P08`, `P43`, `P48` y `P53`, y elevar la aclaración de `P22` a aviso previo visible junto con el ya existente en `P14`.
3. Mantener excluidas las `7` preguntas originales (`P07`, `P11`, `P15`, `P21`, `P33`, `P41`, `P42`).
