# Conclusión de la auditoría de unicidad de respuesta

> **Objeto evaluado:** Las `46` preguntas del examen oficial (`Parcial_2oh.pdf`) integradas en `parcial-2/practica/index.html`, contrastadas frente a `Apuntes Tema 3.pdf` (Capítulos 6–10, pp. 123–223), `01-transcripcion-examen.md` y una revisión crítica independiente de `02-solucionario-razonado.md`.

---

> **Nota de consolidación (cierre definitivo):** tras la auditoría definitiva posterior (`parcial-2/auditoria-unicidad-definitiva/`) y la implementación en la aplicación, las conclusiones operativas vigentes son: **`P14`** corregida de `c` a **`a`** según la convención $1/\rho$ de `Apuntes Tema 3.pdf`, **`P19`** configurada como **respuesta múltiple estricta (`b` y `d` simultáneas)** en la app, y **`P14`, `P19`, `P22`, `P48` y `P50`** con avisos previos visibles (`preNotice`). Se conserva el detalle histórico de esta primera auditoría para trazabilidad.

## Respuestas expresas a las 8 cuestiones planteadas

### 1. ¿Cuántas de las 46 preguntas tienen una única respuesta confirmada?
- **`23` preguntas (`50,0 %`)** tienen clasificación **`UNICIDAD_CONFIRMADA`**: `P01`, `P04`, `P06`, `P09`, `P16`, `P17`, `P20`, `P24`, `P26`, `P28`, `P30`, `P31`, `P32`, `P36`, `P38`, `P39`, `P40`, `P44`, `P45`, `P46`, `P47`, `P51`, `P52`.
- En estas `23` preguntas, la opción marcada en la aplicación está respaldada por `Apuntes Tema 3.pdf` y las otras tres alternativas son inequívocamente incorrectas sin requerir correcciones tipográficas ni supuestos omitidos significativos.
- *(Nota respecto a `P06` y su alternativa «Todas las otras respuestas son correctas»: `b.` confunde factibilidad con optimalidad/coeficientes enteros y `c.` describe programación entera mixta, definida expresamente aparte en las pp. 187–188 frente a programación entera pura, por lo que `d.` es única sin ambigüedad.)*

### 2. ¿Cuántas tienen unicidad condicionada?
- **`22` preguntas (`47,8 %`)** tienen clasificación **`UNICIDAD_CONDICIONADA`**: `P02`, `P03`, `P05`, `P08`, `P10`, `P12`, `P13`, `P14`, `P18`, `P22`, `P23`, `P25`, `P27`, `P29`, `P34`, `P35`, `P37`, `P43`, `P48`, `P49`, `P50`, `P53`.
- En todas ellas existe una sola respuesta defendible dentro del marco docente, pero la pregunta depende de al menos una condición implícita o corrección tipográfica:
  - **Tensión de convención (`1`):** `P14` (corregida en el cierre definitivo de la clave provisional `c` a **`a`** siguiendo estrictamente el peso $1/\rho$ de `Apuntes Tema 3.pdf`, con aviso previo visible sobre la frase «en las últimas iteraciones»).
  - **Supuestos metodológicos o de fase/sentido omitidos (`12`):** `P05` (paso no degenerado), `P08` (minimización con $p\ge 0$), `P10` (notación $g$ por igualdad regular), `P12` (convención de tabla de los apuntes y exclusión de $-z$), `P13` (variables de la función objetivo linealizada), `P18` (Fase II y objetivo económico neto), `P22` (omisión de $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y Fase I con artificiales), `P23` (hipótesis del Teorema 8.1 y aristas), `P25` (minimización y un solo óptimo), `P29` (terminación finita), `P35` (objetivo modificado con barrera), `P49` (1 igualdad y rol de $\partial\mathcal{L}/\partial\boldsymbol{\lambda}$).
  - **Erratas tipográficas de PDF (`3`):** `P02` (`z2`/`ez`), `P03` (`x2 + y2` + criterio comparativo «el más sencillo» frente a Lagrange) y `P27` (`sin2(z)`/`e(-z)`).
  - **Apoyo estándar o alcance completo (`6`):** `P34` (extensión Cap. 8 → 9), `P37` (lectura laxa de «de forma independiente»), `P43` (sensibilidad frente a la trivialidad algebraica de `a.`), `P48` (*Gestión de inventario* como aplicación estándar ausente literalmente en Cap. 9), `P50` (inferencia desde mediana/media p. 186 bajo ruido simétrico sin atípicos), `P53` (alcance completo desigualdades+igualdades frente al subcaso verdadero `b.`).

### 3. ¿Cuántas podrían tener varias respuestas correctas?
- **`1` pregunta (`2,2 %`)** entre las `46` incorporadas presenta **`POSIBLE_RESPUESTA_MULTIPLE`**: **`P19`**.
- **Motivo:** aunque `b.` (*Método Simplex*) aparece explícitamente vinculada a la regresión $L_1$ en las pp. 175, 186 y 218, la Sec. 8.6.3 (pp. 176–177) plantea esa misma regresión para resolverla con `linprog`, y la Sec. 8.4.6 (p. 174) indica que `linprog` «por defecto, utiliza un **método de punto interior** o un método dual Simplex» (además de las pp. 186 y 216 sobre punto interior en PL). Así, `b.` y `d.` están ambas respaldadas en `Apuntes Tema 3.pdf`.
- *(Fuera de las `46`, las ya excluidas `P11` y `P33` presentaban también conflictos con dos candidatas defendibles, confirmando lo acertado de su exclusión previa.)*

### 4. ¿Cuántas tienen enunciados ambiguos?
- **`0` preguntas (`0,0 %`)** dentro de las `46` incorporadas quedan clasificadas como `ENUNCIADO_AMBIGUO`.
- Las preguntas del examen original con ambigüedad insalvable (`P11`, `P33`, `P42`, además de `P15` y las corruptas `P21` y `P41`) ya habían sido correctamente excluidas antes de esta auditoría.

### 5. ¿Cuántas tienen una clave incorrecta?
- **Tras el cierre definitivo: `0` restantes (`1` detectada y corregida históricamente: `P14`, de `c` a `a`).** Durante la primera auditoría se había considerado provisionalmente `c` en `P14` bajo la convención externa inversa; al aplicar estrictamente la convención $1/\rho$ de la ec. (10.5) de `Apuntes Tema 3.pdf`, se corrigió la clave a **`a`**, y `P19` pasó a evaluarse como selección múltiple estricta (`b`, `d`).

### 6. ¿Cuántas no pueden verificarse?
- **`0` preguntas (`0,0 %`)** quedan como `NO_VERIFICABLE`. Todas las `46` han podido contrastarse directamente con `Apuntes Tema 3.pdf` (distinguiendo explícitamente los casos donde una deducción estándar o un término de dominio complementa al texto, como `P40`, `P48` o `P50`).

### 7. ¿Se puede utilizar el test actual como práctica fiable de respuesta única?
- **Sí, como práctica de estudio con advertencias, y con una reserva puntual para evaluación estricta de respuesta única:**
  - El banco actual **no contiene ninguna clave falsa** (`0` `CLAVE_INCORRECTA`) ni ninguna pregunta puramente no verificable o irrecuperablemente ambigua (`0` `ENUNCIADO_AMBIGUO`). En **`45` de las `46` preguntas (`97,8 %`)** existe una única respuesta correcta defendible bajo las convenciones y contexto de la asignatura.
  - No obstante, **casi la mitad (`22` de `46`)** son `UNICIDAD_CONDICIONADA` y dependen de supuestos no explicitados en el enunciado (especialmente `P14` por la inversión de $\rho$ y `P22` por omitir la Fase I), y **`P19` admite dos respuestas respaldadas por el temario (`b.` y `d.`)**.
  - En consecuencia:
    - Para **estudio guiado** (leyendo los avisos previos y las fichas de observación tras responder), el test es **fiable y formativo**.
    - Para utilizarlo como **simulacro estricto de respuesta única sin avisos**, conviene **excluir temporalmente `P19`** (y opcionalmente `P14` y `P22` si se exige pureza formal absoluta) y añadir notas breves a las `4` nuevas preguntas condicionadas (`P08`, `P43`, `P48`, `P53`).

### 8. ¿Qué preguntas deberían excluirse o advertirse?
- **Exclusión temporal recomendada en modo respuesta única estricto:** **`P19`** (`POSIBLE_RESPUESTA_MULTIPLE`: `b.` Simplex / `d.` Punto Interior).
- **Exclusión opcional bajo criterio estricto de redacción:** **`P14`** (convención invertida de $\rho$) y **`P22`** (omisión de la Fase I con variables artificiales de la p. 171).
- **Mantener excluidas definitivamente (`7` ya fuera de la app):** **`P07`**, **`P11`**, **`P15`**, **`P21`**, **`P33`**, **`P41`**, **`P42`** (confirmándose que `P11`, `P15`, `P33` y `P42` se excluyeron precisamente por problemas reales de unicidad/ambigüedad).
- **Advertir para el estudio:**
  - Mantener los avisos previos actuales (`P02`, `P03`, `P10`, `P14`, `P27`) y las observaciones existentes en `VERIFICADA_CON_OBSERVACION`.
  - Elevar a aviso previo la aclaración de **`P22`** (Fase I / ec. 8.3) y **`P19`** (Simplex frente a `linprog` con Punto Interior, si se conserva en modo estudio).
  - Incorporar nota de estudio a las **`4` nuevas preguntas detectadas como condicionadas** que figuraban sin observación: **`P08`**, **`P43`**, **`P48`** y **`P53`**.

---

## Confirmación de integridad del repositorio

Esta auditoría ha sido exclusivamente académica y de solo lectura sobre los materiales existentes: **no se ha modificado** ninguna de las `46` preguntas en la aplicación ni sus claves, `parcial-2/practica/index.html`, `scripts/`, `tests/`, `parcial-2/preguntas/`, los `8` apuntes previos, `parcial-2/auditoria/`, `parcial-2/analisis-examen-oficial/`, ni los entregables previos.
