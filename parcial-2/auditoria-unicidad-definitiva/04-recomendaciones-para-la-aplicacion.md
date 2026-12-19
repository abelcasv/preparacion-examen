# Especificación de correcciones para la aplicación (`parcial-2/practica/index.html`)

> **Estado actual (consolidado e implementado):** las decisiones definitivas de este documento ya se han integrado en los Markdown fuente (`02-solucionario-razonado.md`), en `scripts/build_practica.py`, en `scripts/practica_template.html`, en `parcial-2/practica/index.html` y en `tests/test_build_practica.py`.

---

## 1. Cambios estructurales y de clave implementados (`5` preguntas)

### 1.1. **`P14`** — Corrección de clave `c` → `a` bajo convención `1/ρ` de `Apuntes Tema 3.pdf` (**IMPLEMENTADO**)
- **Estado final:** clave única **`a`** con `preNotice` visible antes de responder.
- **Motivo:** en `Apuntes Tema 3.pdf` (Cap. 10, ec. 10.5 y Algoritmo 29, p. 214), la influencia de la barrera es proporcional a `1/ρ`: disminuir `ρ` incrementa `1/ρ` y la barrera domina la función objetivo (`a.`); aumentar `ρ` disminuye `1/ρ`. Se actualizó el `preNotice` para explicar esta convención sin contradecir `a.` (conservando en el solucionario el historial de la clave provisional `c` basada en $\mu\to 0^+$).

### 1.2. **`P19`** — Soporte de respuesta múltiple estricta (`b` y `d` simultáneas) (**IMPLEMENTADO**)
- **Estado final:** `B. Respuesta múltiple confirmada` (`correctOptionIds: ["b", "d"]`, `multipleChoice: true`) con `preNotice` visible.
- **Motivo:** Tanto `b. Método Simplex` (pp. 175, 186, 218) como `d. Método de Punto Interior` (algoritmo por defecto de `linprog` en p. 174 usado para regresión $L_1$ en pp. 176–177, y competitivo en PL en pp. 186 y 216) responden completamente al enunciado literal al mismo nivel conceptual.
- **Implementación en el motor:** el generador lee `Respuesta propuesta: \`b\`, \`d\`` desde el solucionario; la app renderiza botones tipo casilla con botón `Comprobar respuesta` en corrección inmediata, evalúa como **correcta únicamente si se marcan ambas (`b` y `d`)** e **incorrecta si solo se marca una**, e integra `P19` con `Repetir preguntas falladas` y `localStorage`.

### 1.3. **`P22`** — Aviso previo visible sobre base factible inicial y Fase I (**IMPLEMENTADO**)
- **Estado final:** clave única **`b`** con `preNotice` visible antes de responder.
- **Motivo:** la forma de igualdad (8.3) (p. 164) ya minimiza sobre $\mathbf{Ax}=\mathbf{b}$, pero requiere linealidad, $\mathbf{x},\mathbf{b}\ge\mathbf{0}$ y **una base factible inicial**; si no se dispone de ella, puede ser necesario introducir variables artificiales y usar una fase de inicio (Sec. 8.4.4, p. 171), sin afirmar que siempre hagan falta ni que todo problema entre directo.

### 1.4. **`P48`** — Aviso previo diferenciando fuentes en aplicaciones de programación entera (**IMPLEMENTADO**)
- **Estado final:** clave única **`d`** con `preNotice` visible y explicación ampliada.
- **Motivo:** `b.` (producción) y `c.` (logística y transporte) figuran expresamente en el Cap. 9 (pp. 187, 198, 203–205), mientras que `a.` (*Gestión de inventario*) se justifica como aplicación adicional conocida (cantidades enteras/lotes, variables binarias y costes fijos con $M$ grande, p. 195), sin atribuirla literalmente al texto.

### 1.5. **`P50`** — Aviso previo sobre regresión $L_1$ vs $L_2$ sin atípicos (**IMPLEMENTADO**)
- **Estado final:** clave única **`d`** (respuesta esperada condicionada del examen) con `preNotice` estadístico explícito.
- **Motivo:** no se presenta como teorema matemático que $L_1$ y $L_2$ produzcan resultados similares sin atípicos; esa similitud depende de las características de los datos y del modelo de ruido (p. ej., ruido simétrico donde media y mediana condicionadas coinciden, p. 186).

---

## 2. Explicaciones y claves únicas mantenidas (`P12` y demás preguntas sin cambio de clave)

- **`P12` (clave única `d`):** reforzada la explicación sobre el criterio de costes reducidos no negativos ($c_j \ge 0$) para minimización (pp. 168–170), descartando expresamente `a.` como segunda alternativa.
- **`P08` (`c`), `P43` (`c`), `P53` (`d`):** mantienen sus claves únicas sin cambios (conservando trazabilidad previa sin ampliar alcance innecesariamente).
