# Informe final de auditoría — Segundo parcial de Optimización y Heurística

- **Dictamen:** LISTO CON LIMITACIONES DOCUMENTADAS
- **Fecha:** 13 de diciembre de 2026
- **Rama revisada:** feature/practica-interactiva
- **Fuente académica:** parcial-2/diapositivas/Tema 3 - Métodos con restricciones.pdf (175 páginas).
- **Referencia de estilo:** parcial-1/preguntas/1 parcial oh (1).pdf (9 páginas; sin clave oficial).

Esta auditoría de cierre sustituye el estado preliminar y la autoverificación anterior. Se revisaron las diapositivas en texto y visualmente; se compararon con los ocho apuntes, las 74 preguntas, las 16 globales, las 74 soluciones y la aplicación. La matriz [página por página](matriz-cobertura-175-paginas.md) conserva una fila por cada página.

## A. Correcciones realizadas

- **Preguntas Q03 y Q04:** reparada la transcripción partida de `\ne` y `\nabla`, que impedía leer dos condiciones matemáticas.
- **Q26 y solución:** conserva la distinción entre relajación y problema entero y ahora explica el fallo potencial de `xbest ← x` antes de comprobar integralidad en p. 95. Se deja claro que es una lectura crítica del pseudocódigo impreso, no una versión corregida de este.
- **Q50 y copia global:** acotada expresamente al enlace de activación; no afirma que la igualdad de 200 minutos, las unidades o la solución de pp. 164–165 sean correctas.
- **Apunte de programación entera:** ampliado el límite de p. 95, incluida la devolución potencial de un punto fraccionario cuando no se encuentra incumbente entera.
- **Apuntes de Lagrange y punto interior:** documentada la diferencia entre las constantes de coste de pp. 148–149 y su efecto solo en el total, no en las condiciones marginales.
- **Registro de errores y matriz:** añadidas las dos discrepancias de tarifas; la discrepancia de p. 95; el desfase de 200 en pp. 148–149; y la p. 62 a la lista de portada/separadores sin teoría independiente.
- **Aplicación:** regenerada desde el banco Markdown con las correcciones vigentes. Los PDF originales permanecen intactos.

## B. Auditoría académica

Se inspeccionaron las **175 páginas** del PDF, incluidas fórmulas, gráficos, esquemas, tablas, algoritmos, código y contenido de ejercicios. La matriz las enumera de 1 a 175, consecutivas y sin huecos. Las páginas 1–3, 12, 22, 41, 62, 80, 116, 136, 151 y 158 son portada, índice o separador y se justifican como páginas sin teoría independiente. Las páginas de ejercicios se emplean para reconocer modelos, dominios, restricciones y métodos; no se convierten en entregas de cálculo extenso o programación.

| Sección oficial | Páginas | Cobertura examinable comprobada |
|---|---:|---|
| 3.1 Introducción | 1–11 | Forma restringida, búsqueda en intervalo, mapas racional/sigmoide, sustitución y Hessiana reducida. |
| 3.2 Multiplicadores de Lagrange | 12–21 y ejemplo 148–149 | Igualdades, multiplicadores, geometría, estacionariedad, regularidad y costes marginales. |
| 3.3 Programación lineal | 22–40 | Linealidad, semiespacios, convexidad, geometría de óptimos, forma estándar, holguras y variables libres. |
| 3.4 Simplex | 41–61 | Bases, degeneración, pivote, costes reducidos, razón mínima, no acotación, Fase I/II y formulación. |
| Miniproyecto de regresión robusta | 62–79 | Normas L1/L∞, epígrafes, regresiones lineal/polinómica/N-dimensional y lectura de outliers. |
| 3.5 Programación entera y repaso | 80–115 y 159–175 | Relajación, ramificación, cotas, poda, binarias, modelos clásicos, transporte, asignación, turnos, Big-M y lógica. |
| 3.6 Penalización y dualidad | 116–135 | Restricciones activas, Lagrangiano, primal/dual, cota débil, penalización y factibilidad finita. |
| 3.7 Punto interior y síntesis | 136–158 | Barreras, dominio estricto, parámetro, parada, `fmincon` y resumen del tema. |

**Conceptos que requerían una corrección o mayor visibilidad y ya están cubiertos:** inicialización de la incumbente en p. 95; máximo frente a igualdad y céntimos frente a euros en pp. 164–165; suma de constantes 900 frente a +1100 en pp. 148–149; y notación rota de Q03/Q04. No se recomienda añadir preguntas adicionales: Q26 absorbe la limitación relevante de p. 95 sin aumentar artificialmente el banco.

**Atribución:** las diapositivas son la fuente de las afirmaciones del profesor. Las correcciones del auditor y aclaraciones externas —por ejemplo, suficiencia/regularidad, KKT completo, tolerancia y límites deducidos del pseudocódigo— están identificadas como tales en los apuntes, preguntas o auditoría; no se presentan como texto literal del profesor.

## C. Banco de preguntas

| Tema asignado por la aplicación | Preguntas |
|---|---:|
| 3.1 Introducción | 7 |
| 3.2 Multiplicadores de Lagrange | 3 |
| 3.3 Programación lineal | 7 |
| 3.4 Método Simplex | 9 |
| Miniproyecto de regresión robusta | 7 |
| 3.5 Programación entera y modelado | 26 |
| 3.6 Penalización y dualidad | 8 |
| 3.7 Métodos de punto interior | 6 |
| Integración | 1 |
| **Total por tema** | **74** |
| **Banco global** | **16** |

Q03, Q04, Q26 y Q50 se modificaron; ninguna pregunta se retiró ni se añadió. Las 16 globales son una selección identificada del banco principal, no 16 preguntas nuevas. Se comprobó que sus enunciados, alternativas, clave y referencia coinciden con la fuente por tema.

## D. Soluciones

Se revisaron individualmente las 74 preguntas y se resolvió de nuevo cada caso que dependía de fórmula, signo, condición o interpretación. Cada pregunta tiene exactamente cuatro alternativas, una clave y cuatro explicaciones (correcta y tres distractores); el parser confirma correspondencia de claves. No queda una pregunta conocida con dos alternativas defendibles. Las formulaciones corregidas de Q14, Q49 y Q68 mantienen la atribución de auditoría indicada en sus archivos.

## E. Aplicación

La aplicación se regeneró a partir de los Markdown. `--check` confirma 74 preguntas, 16 globales y cuatro explicaciones por pregunta. La inspección interactiva en una ventana privada mostró la app abierta directamente con `file://`, sin recursos remotos para cargar preguntas. Se comprobó:

- respuesta inmediata errónea y señalización de la alternativa correcta con explicaciones;
- modo de corrección al finalizar, sin revelar la clave antes del cierre;
- un blanco contabilizado como «Sin responder», sin restarlo de la puntuación;
- repetición de la pregunta fallada, con contador reiniciado y alternativas mezcladas;
- etiquetas visuales mezcladas vinculadas a la identidad de origen y a su explicación;
- historial visible y nuevo intento iniciado con 0 respuestas, sin arrastrar el estado anterior.

La ventana privada aisló los datos de prueba del historial del perfil normal.

## F. Pruebas automatizadas y comprobaciones

- `python scripts/build_practica.py` — correcto; regeneró `index.html` con 74 preguntas.
- `python scripts/build_practica.py --check` — correcto: «index.html está actualizado: 74 preguntas, 16 globales y 4 explicaciones por pregunta».
- `python -m unittest discover -s tests -v` — **10 pruebas, todas OK**; incluye tamaños e identificadores, cuatro opciones, claves y explicaciones, subconjunto global, identidad al mezclar, DOM, generación, XSS y enlaces Markdown locales.
- `node --check` sobre el JavaScript ejecutable extraído del HTML — salida 0.
- Comprobación adicional del banco y matriz — 74 preguntas; 16 globales; todas las referencias de origen dentro de pp. 1–175; 175 filas de matriz consecutivas; sin problema de origen detectado.
- Inspección textual de fórmulas corruptas — Q03/Q04 reparadas; no se detectaron otras líneas rotas con el mismo patrón en apuntes, banco, soluciones o plantilla.

## G. Problemas pendientes y límites documentados

No se puede determinar la intención real del profesor donde el PDF es contradictorio; los PDF no se modificaron. Para estudiar, usa la explicación auditada y evita memorizar como correctas las salidas incompatibles. Permanecen documentados, entre otros:

- p. 11: matriz de segundas derivadas impresa por la mitad; la positividad no cambia.
- pp. 49–50 y 52–56: matices/fallos del test de razón y Fase I.
- p. 95: `xbest` puede ser fraccionaria y devolverse si no hay solución entera encontrada; faltan manejo de estados de solver y tolerancia.
- pp. 146–147: solución(es) impresas incompatibles con las restricciones; p. 146 no declara no negatividad y p. 147 falla la desigualdad estricta.
- p. 150: discrepancia dimensional de x4.
- pp. 159–160: índices intercambiados y capacidad de la fábrica C distinta entre texto/modelo.
- pp. 164–165: el máximo del texto pasa a igualdad en el modelo; «céntimos» se usan como euros por minuto.
- p. 149: constante 1100 no coincide con los 900 del enunciado p. 148; diferencia de 200 en el total.
- pp. 168–169: escala de beneficios no declarada claramente.
- El PDF del primer parcial no contiene clave oficial; no se infirió ninguna.

No se encontró otro defecto conocido del material de estudio que invalide una respuesta del banco tras las correcciones. La incertidumbre restante corresponde a erratas/ambigüedades de la fuente y al énfasis que el profesor dé en el examen.

## H. Dictamen final

**LISTO CON LIMITACIONES DOCUMENTADAS**

El banco, las soluciones, los apuntes y la app superaron las verificaciones estructurales, matemáticas, de sintaxis y de interacción registradas. El material es apto para estudiar si se consultan las salvedades de la auditoría en las páginas defectuosas; no se certifica que las diapositivas oficiales estén libres de errores ni se adivina la intención del profesor.
