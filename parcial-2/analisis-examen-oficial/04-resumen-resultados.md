# Resumen de resultados — Fase 1 (`Parcial_2oh.pdf`)

Este documento consolida las métricas cuantitativas, la distribución temática y el índice completo de las 53 preguntas analizadas en:
- [01-transcripcion-examen.md](01-transcripcion-examen.md) — Transcripción literal del examen oficial.
- [02-solucionario-razonado.md](02-solucionario-razonado.md) — Solucionario razonado y trazabilidad a `Apuntes Tema 3.pdf`.
- [03-informe-auditoria.md](03-informe-auditoria.md) — Informe de auditoría, anomalías y recomendaciones.

---

## 1. Métricas globales del examen

| Métrica | Cantidad | Detalle |
|---|---:|---|
| **Número total de preguntas del documento** | **53** | `P01`–`P53` a lo largo de las 10 páginas de `Parcial_2oh.pdf` |
| **Número de preguntas únicas** | **52** | Excluyendo el duplicado literal `P07` |
| **Número de duplicados** | **1** | `P07` (idéntica a `P06`, ambas en p. 2) |
| **Preguntas `VERIFICADA`** | **26** | Todas únicas |
| **Preguntas `VERIFICADA_CON_OBSERVACION`** | **22** *(21 únicas + 1 dup.)* | `21` únicas más `P07` (duplicado de `P06`) |
| **Preguntas `REQUIERE_REVISION`** | **5** | `P11`, `P15`, `P33`, `P41`, `P42` (todas únicas; clave pendiente) |
| **Preguntas integradas en la aplicación (Fase 2 / Cierre definitivo)** | **46** *(únicas)* | `26` `VERIFICADA` + `20` únicas `VERIFICADA_CON_OBSERVACION` (excluidas `P07`, `P21` `[truncada en el original]` y las 5 `REQUIERE_REVISION`; en el cierre definitivo se consolida `P14` a clave `a` bajo la convención $1/\rho$ de los apuntes y `P19` como respuesta múltiple estricta `b`, `d`) |

---

## 2. Distribución por capítulo de `Apuntes Tema 3.pdf`

| Capítulo de `Apuntes Tema 3.pdf` | Total en PDF | Únicas | `VERIFICADA` | `VERIFICADA_CON_OBSERVACION` | `REQUIERE_REVISION` |
|---|---:|---:|---:|---:|---:|
| Cap. 6 — Introducción y transformaciones | 5 | 5 | 2 | 3 | 0 |
| Cap. 7 — Multiplicadores de Lagrange y KKT | 4 | 4 | 2 | 2 | 0 |
| Cap. 8 — Programación Lineal, Simplex y Regresión $L_1$ | 15 | 15 | 6 | 9 | 0 |
| Cap. 9 — Programación Entera | 12 | 11 | 5 | 6 *(5 únicas + `P07`)* | 1 |
| Cap. 10 — Penalización y Punto Interior | 17 | 17 | 11 | 2 | 4 |
| **Total** | **53** | **52** | **26** | **22** *(21 únicas + `P07`)* | **5** |

---

## 3. Índice maestro de las 53 preguntas (`P01`–`P53`)

| ID | Pág. PDF | Cap. (`Apuntes Tema 3.pdf`) | Estado de verificación | Clave | Nota breve | Enlaces |
|---|---|---|---|---|---|---|
| P01 | p. 1 | Cap. 10 (Sec. 10.3) | `VERIFICADA` | `a` | Papel de barrera en Punto Interior | [Transc.](01-transcripcion-examen.md#p01) · [Sol.](02-solucionario-razonado.md#p01) |
| P02 | p. 1 | Cap. 6 (Sec. 6.4.1) | `VERIFICADA_CON_OBSERVACION` | `c` | Errata tipográfica `z2`, `ez` | [Transc.](01-transcripcion-examen.md#p02) · [Sol.](02-solucionario-razonado.md#p02) |
| P03 | p. 1 | Cap. 6 (Sec. 6.4.2) | `VERIFICADA_CON_OBSERVACION` | `a` | Errata tipográfica `x2 + y2` | [Transc.](01-transcripcion-examen.md#p03) · [Sol.](02-solucionario-razonado.md#p03) |
| P04 | p. 1 | Cap. 9 (Sec. 9.1, 9.3) | `VERIFICADA` | `b` | Cota por relajación lineal | [Transc.](01-transcripcion-examen.md#p04) · [Sol.](02-solucionario-razonado.md#p04) |
| P05 | p. 1 | Cap. 8 (Sec. 8.4) | `VERIFICADA_CON_OBSERVACION` | `d` | Término «arista» y caso degenerado | [Transc.](01-transcripcion-examen.md#p05) · [Sol.](02-solucionario-razonado.md#p05) |
| P06 | p. 2 | Cap. 9 (Intro, Sec. 9.1) | `VERIFICADA_CON_OBSERVACION` | `d` | PE pura vs. mixta; duplicada en P07 | [Transc.](01-transcripcion-examen.md#p06) · [Sol.](02-solucionario-razonado.md#p06) |
| P07 | p. 2 | Cap. 9 (Intro, Sec. 9.1) | `VERIFICADA_CON_OBSERVACION` | `d` | **Duplicado literal de P06** | [Transc.](01-transcripcion-examen.md#p07) · [Sol.](02-solucionario-razonado.md#p07) |
| P08 | p. 2 | Cap. 10 (Sec. 10.1) | `VERIFICADA` | `c` | Incorporación de penalización | [Transc.](01-transcripcion-examen.md#p08) · [Sol.](02-solucionario-razonado.md#p08) |
| P09 | p. 2 | Cap. 10 (Sec. 10.3) | `VERIFICADA` | `d` | Barrera logarítmica en bordes | [Transc.](01-transcripcion-examen.md#p09) · [Sol.](02-solucionario-razonado.md#p09) |
| P10 | p. 2 | Cap. 7 (Sec. 7.1.1) | `VERIFICADA_CON_OBSERVACION` | `c` | Usa $g$ en lugar de $h$ | [Transc.](01-transcripcion-examen.md#p10) · [Sol.](02-solucionario-razonado.md#p10) |
| P11 | pp. 2–3 | Cap. 10 (Sec. 10.3) | `REQUIERE_REVISION` | Pendiente | Choque de convención de $\rho$ (`c` vs `d`) | [Transc.](01-transcripcion-examen.md#p11) · [Sol.](02-solucionario-razonado.md#p11) |
| P12 | p. 3 | Cap. 8 (Sec. 8.4.2) | `VERIFICADA_CON_OBSERVACION` | `d` | Convención tabla y excluye celda $-z$ | [Transc.](01-transcripcion-examen.md#p12) · [Sol.](02-solucionario-razonado.md#p12) |
| P13 | p. 3 | Cap. 8 (Sec. 8.6.1, 8.6.3) | `VERIFICADA_CON_OBSERVACION` | `d` | Auxiliares en objetivo vs $(a,b)$ | [Transc.](01-transcripcion-examen.md#p13) · [Sol.](02-solucionario-razonado.md#p13) |
| P14 | p. 3 | Cap. 10 (Sec. 10.3, Notas) | `VERIFICADA_CON_OBSERVACION` | `a` | Convención $1/\rho$ de apuntes (corregida desde `c`) | [Transc.](01-transcripcion-examen.md#p14) · [Sol.](02-solucionario-razonado.md#p14) |
| P15 | p. 3 | Cap. 10 (Sec. 10.3) | `REQUIERE_REVISION` | Pendiente | `b` contradice apuntes; `d` ambigua | [Transc.](01-transcripcion-examen.md#p15) · [Sol.](02-solucionario-razonado.md#p15) |
| P16 | pp. 3–4 | Cap. 9 (Intro, Sec. 9.1) | `VERIFICADA` | `d` | Definición de PLEM | [Transc.](01-transcripcion-examen.md#p16) · [Sol.](02-solucionario-razonado.md#p16) |
| P17 | p. 4 | Cap. 10 (Sec. 10.1.2) | `VERIFICADA` | `a` | Verificación por $p(\mathbf{x})\approx 0$ | [Transc.](01-transcripcion-examen.md#p17) · [Sol.](02-solucionario-razonado.md#p17) |
| P18 | p. 4 | Cap. 8 (Sec. 8.1, 8.4.4–8.4.5) | `VERIFICADA_CON_OBSERVACION` | `a` | Presupone Fase II y sentido económico | [Transc.](01-transcripcion-examen.md#p18) · [Sol.](02-solucionario-razonado.md#p18) |
| P19 | p. 4 | Cap. 8 (Sec. 8.6.1, 8.6.3, Notas) | `VERIFICADA_CON_OBSERVACION` | `b`, `d` | Respuesta múltiple obligatoria: Simplex y Punto Interior | [Transc.](01-transcripcion-examen.md#p19) · [Sol.](02-solucionario-razonado.md#p19) |
| P20 | p. 4 | Cap. 6 (Sec. 6.4.2) | `VERIFICADA` | `a` | Limitación de sustitución directa | [Transc.](01-transcripcion-examen.md#p20) · [Sol.](02-solucionario-razonado.md#p20) |
| P21 | p. 4 | Cap. 8 (Sec. 8.3, 8.6.1) | `VERIFICADA_CON_OBSERVACION` | `a` | Opción `c.` truncada; 2 aux. vs $s_i$ | [Transc.](01-transcripcion-examen.md#p21) · [Sol.](02-solucionario-razonado.md#p21) |
| P22 | p. 5 | Cap. 8 (Sec. 8.3, 8.4.4) | `VERIFICADA_CON_OBSERVACION` | `b` | Requiere base factible inicial o Fase I | [Transc.](01-transcripcion-examen.md#p22) · [Sol.](02-solucionario-razonado.md#p22) |
| P23 | p. 5 | Cap. 8 (Teorema 8.1) | `VERIFICADA_CON_OBSERVACION` | `b` | «Siempre» omite hipótesis y aristas | [Transc.](01-transcripcion-examen.md#p23) · [Sol.](02-solucionario-razonado.md#p23) |
| P24 | p. 5 | Cap. 8 (Sec. 8.4.4) | `VERIFICADA` | `a` | Papel de variable artificial | [Transc.](01-transcripcion-examen.md#p24) · [Sol.](02-solucionario-razonado.md#p24) |
| P25 | p. 5 | Cap. 9 (Sec. 9.3, Alg. 26) | `VERIFICADA_CON_OBSERVACION` | `c` | Presupone minimización y 1 óptimo | [Transc.](01-transcripcion-examen.md#p25) · [Sol.](02-solucionario-razonado.md#p25) |
| P26 | p. 5 | Cap. 8 (Sec. 8.4.1, 8.4.4) | `VERIFICADA` | `b` | Objetivo de fase de inicio | [Transc.](01-transcripcion-examen.md#p26) · [Sol.](02-solucionario-razonado.md#p26) |
| P27 | p. 5 | Cap. 6 (Ej. 6.7) | `VERIFICADA_CON_OBSERVACION` | `d` | Errata tipográfica `sin2(z)`, `e(-z)` | [Transc.](01-transcripcion-examen.md#p27) · [Sol.](02-solucionario-razonado.md#p27) |
| P28 | p. 6 | Cap. 10 (Sec. 10.1.3) | `VERIFICADA` | `b` | Violación residual en $\rho$ finito | [Transc.](01-transcripcion-examen.md#p28) · [Sol.](02-solucionario-razonado.md#p28) |
| P29 | p. 6 | Cap. 9 (Sec. 9.3, Alg. 26) | `VERIFICADA_CON_OBSERVACION` | `d` | Nota sobre `x_best ← x` en Alg. 26 | [Transc.](01-transcripcion-examen.md#p29) · [Sol.](02-solucionario-razonado.md#p29) |
| P30 | p. 6 | Cap. 10 (Sec. 10.1.2) | `VERIFICADA` | `b` | Dependencia crítica de $\rho$ | [Transc.](01-transcripcion-examen.md#p30) · [Sol.](02-solucionario-razonado.md#p30) |
| P31 | p. 6 | Cap. 10 (Sec. 10.1, 10.4) | `VERIFICADA` | `c` | Concepto de penalización | [Transc.](01-transcripcion-examen.md#p31) · [Sol.](02-solucionario-razonado.md#p31) |
| P32 | p. 6 | Cap. 7 (Sec. 7.1) | `VERIFICADA` | `d` | Objetivo de Lagrange | [Transc.](01-transcripcion-examen.md#p32) · [Sol.](02-solucionario-razonado.md#p32) |
| P33 | pp. 6–7 | Cap. 10 (Sec. 10.1) | `REQUIERE_REVISION` | Pendiente | Ambigüedad real entre `b` y `d` | [Transc.](01-transcripcion-examen.md#p33) · [Sol.](02-solucionario-razonado.md#p33) |
| P34 | p. 7 | Cap. 9 (ext. Sec. 8.2) | `VERIFICADA_CON_OBSERVACION` | `d` | Definición en Cap. 8 extendida a PE | [Transc.](01-transcripcion-examen.md#p34) · [Sol.](02-solucionario-razonado.md#p34) |
| P35 | p. 7 | Cap. 10 (Sec. 10.3) | `VERIFICADA_CON_OBSERVACION` | `d` | Objetivo aumentado con barrera | [Transc.](01-transcripcion-examen.md#p35) · [Sol.](02-solucionario-razonado.md#p35) |
| P36 | p. 7 | Cap. 10 (Sec. 10.3–10.4) | `VERIFICADA` | `a` | Ámbito de Punto Interior | [Transc.](01-transcripcion-examen.md#p36) · [Sol.](02-solucionario-razonado.md#p36) |
| P37 | p. 7 | Cap. 9 (Sec. 9.3) | `VERIFICADA_CON_OBSERVACION` | `a` | Matiz sobre «independiente» en `c` | [Transc.](01-transcripcion-examen.md#p37) · [Sol.](02-solucionario-razonado.md#p37) |
| P38 | p. 7 | Cap. 9 (Intro, Sec. 9.3) | `VERIFICADA` | `a` | Relajación LP + Branch-and-Bound | [Transc.](01-transcripcion-examen.md#p38) · [Sol.](02-solucionario-razonado.md#p38) |
| P39 | p. 8 | Cap. 8 (Sec. 8.4.2) | `VERIFICADA` | `c` | Costes reducidos en fila objetivo | [Transc.](01-transcripcion-examen.md#p39) · [Sol.](02-solucionario-razonado.md#p39) |
| P40 | p. 8 | Cap. 8 (Sec. 8.2) | `VERIFICADA` | `d` | Región factible acotada y no vacía | [Transc.](01-transcripcion-examen.md#p40) · [Sol.](02-solucionario-razonado.md#p40) |
| P41 | p. 8 | Cap. 10 (Sec. 10.3.1) | `REQUIERE_REVISION` | Pendiente | Opción `a.` corrupta + $\rho$ invertido | [Transc.](01-transcripcion-examen.md#p41) · [Sol.](02-solucionario-razonado.md#p41) |
| P42 | p. 8 | Cap. 9 (Sec. 9.3) | `REQUIERE_REVISION` | Pendiente | Omite si es min (`a`) o max (`d`) | [Transc.](01-transcripcion-examen.md#p42) · [Sol.](02-solucionario-razonado.md#p42) |
| P43 | p. 8 | Cap. 8 (Sec. 8.6) | `VERIFICADA` | `c` | Menor influencia de atípicos en $L_1$ | [Transc.](01-transcripcion-examen.md#p43) · [Sol.](02-solucionario-razonado.md#p43) |
| P44 | pp. 8–9 | Cap. 8 (Sec. 8.4.5) | `VERIFICADA` | `b` | Óptimo alternativo y degeneración | [Transc.](01-transcripcion-examen.md#p44) · [Sol.](02-solucionario-razonado.md#p44) |
| P45 | p. 9 | Cap. 7 (Sec. 7.1.2–7.1.3) | `VERIFICADA` | `b` | Punto crítico/estacionario de $\mathcal{L}$ | [Transc.](01-transcripcion-examen.md#p45) · [Sol.](02-solucionario-razonado.md#p45) |
| P46 | p. 9 | Cap. 9 (Sec. 9.3, Ej. 9.3) | `VERIFICADA` | `b` | Poda por cota en maximización | [Transc.](01-transcripcion-examen.md#p46) · [Sol.](02-solucionario-razonado.md#p46) |
| P47 | p. 9 | Cap. 6 (Sec. 6.4.2) | `VERIFICADA` | `c` | Sustitución con función más compleja | [Transc.](01-transcripcion-examen.md#p47) · [Sol.](02-solucionario-razonado.md#p47) |
| P48 | p. 9 | Cap. 9 (Intro, Ej., Notas) | `VERIFICADA` | `d` | Prod./logíst. en apuntes; inventario estándar | [Transc.](01-transcripcion-examen.md#p48) · [Sol.](02-solucionario-razonado.md#p48) |
| P49 | p. 10 | Cap. 7 (Sec. 7.1.2–7.1.3) | `VERIFICADA_CON_OBSERVACION` | `c` | Matiz entre derivar en $\mathbf{x}$ y en $\boldsymbol{\lambda}$ | [Transc.](01-transcripcion-examen.md#p49) · [Sol.](02-solucionario-razonado.md#p49) |
| P50 | p. 10 | Cap. 8 (Sec. 8.6, Notas) | `VERIFICADA_CON_OBSERVACION` | `d` | Sin atípicos: $L_1 \approx L_2$ según datos/ruido (no teorema) | [Transc.](01-transcripcion-examen.md#p50) · [Sol.](02-solucionario-razonado.md#p50) |
| P51 | p. 10 | Cap. 10 (Alg. 27) | `VERIFICADA` | `b` | Incremento gradual de $\rho$ | [Transc.](01-transcripcion-examen.md#p51) · [Sol.](02-solucionario-razonado.md#p51) |
| P52 | p. 10 | Cap. 10 (Sec. 10.3, Alg. 29) | `VERIFICADA` | `c` | Punto inicial en interior estricto | [Transc.](01-transcripcion-examen.md#p52) · [Sol.](02-solucionario-razonado.md#p52) |
| P53 | p. 10 | Cap. 10 (Sec. 10.1, 10.4) | `VERIFICADA` | `d` | Ámbito de métodos de penalización | [Transc.](01-transcripcion-examen.md#p53) · [Sol.](02-solucionario-razonado.md#p53) |

---

## 4. Cumplimiento de restricciones de Fase 1

- No se modificó ningún archivo previo del repositorio (`README.md`, `parcial-1/*`, `parcial-2/apuntes/*`, `parcial-2/auditoria/*`, `parcial-2/preguntas/*`, `parcial-2/practica/index.html`, `scripts/*`, `tests/*`).
- No se integró ninguna pregunta nueva en la aplicación ni se realizaron operaciones Git de escritura.
- Todas las preguntas `REQUIERE_REVISION` quedaron expresamente pendientes, sin clave inventada.
