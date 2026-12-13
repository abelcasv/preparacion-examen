# Preparación teórica del segundo parcial — Optimización y Heurística

Este paquete organiza el contenido examinable de Tema 3. La fuente oficial revisada es [Tema 3 - Métodos con restricciones.pdf](parcial-2/diapositivas/Tema%203%20-%20Métodos%20con%20restricciones.pdf), de 175 páginas. El PDF del primer parcial se usa solo para reconocer el estilo de test; no contiene una clave oficial.

## Orden recomendado de estudio

1. [Introducción y transformaciones](apuntes/01-introduccion.md): problema restringido, intervalos y sustitución directa.
2. [Multiplicadores de Lagrange](apuntes/02-multiplicadores-lagrange.md): una/varias igualdades, geometría, estacionariedad y ejemplos.
3. [Programación lineal](apuntes/03-programacion-lineal.md): convexidad, forma estándar, holguras y modelado.
4. [Simplex](apuntes/04-simplex.md): bases, pivote, test de razón y Fases I/II.
5. [Regresión robusta](apuntes/05-regresion-robusta.md): normas \(L_1\), \(L_\infty\), regresión y formulaciones lineales.
6. [Programación entera](apuntes/06-programacion-entera.md): relajación, branch-and-bound, binarias y modelos.
7. [Penalización y dualidad](apuntes/07-penalizacion-y-dualidad.md): Lagrangiano, primal/dual, indicador y penalización cuadrática.
8. [Métodos de punto interior](apuntes/08-punto-interior.md): barreras, dominio, parámetro, parada y convención fmincon.
9. Resolver [preguntas por tema](preguntas/preguntas-por-tema.md), consultar [preguntas globales](preguntas/preguntas-globales.md) y justificar cada opción con las [soluciones razonadas](preguntas/soluciones-razonadas.md).
10. Repasar la [matriz de cobertura](auditoria/matriz-cobertura-175-paginas.md) y el [registro de errores de fuente](auditoria/errores-y-correcciones-fuente.md).

## Índice de entregables

### Apuntes

- [01 — Introducción](apuntes/01-introduccion.md)
- [02 — Multiplicadores de Lagrange](apuntes/02-multiplicadores-lagrange.md)
- [03 — Programación lineal](apuntes/03-programacion-lineal.md)
- [04 — Simplex](apuntes/04-simplex.md)
- [05 — Regresión robusta](apuntes/05-regresion-robusta.md)
- [06 — Programación entera](apuntes/06-programacion-entera.md)
- [07 — Penalización y dualidad](apuntes/07-penalizacion-y-dualidad.md)
- [08 — Punto interior](apuntes/08-punto-interior.md)

### Preguntas y auditoría

- [Banco por tema: 74 preguntas](preguntas/preguntas-por-tema.md)
- [Selección global: 16 preguntas](preguntas/preguntas-globales.md)
- [Soluciones razonadas para las 74 preguntas](preguntas/soluciones-razonadas.md)
- [Matriz de cobertura de 175 páginas y conceptos](auditoria/matriz-cobertura-175-paginas.md)
- [Errores matemáticos, conceptuales y de formulación](auditoria/errores-y-correcciones-fuente.md)
- [Informe final de autoverificación](auditoria/informe-final-autoverificacion.md)
- [Informe preliminar anterior](informe-auditoria-preliminar-segundo-parcial.md), conservado como antecedente y no como dictamen final.

## Atribución y uso de los ejercicios

Los apuntes identifican el material del profesor y separan con rótulos visibles las aclaraciones del auditor, como condiciones matemáticas que completan un esquema o correcciones de erratas. El registro de auditoría distingue lo impreso, la corrección, la interpretación de estudio y la posibilidad de pregunta.

Los ejercicios de Tema 3 se revisaron para extraer estructura, variables, restricciones, interpretación geométrica y funcionamiento de métodos. Este paquete no incluye un examen práctico, código Matlab ni desarrollos numéricos completos de los ejercicios.

## Aviso de erratas fuente

El PDF docente contiene errores y datos contradictorios que no se han modificado. Para estudiar, usa las fórmulas y reglas corregidas en los apuntes y revisa el registro antes de usar las diapositivas 11, 50, 95, 135, 145–147, 150, 160, 164–165 y 168–169. En los casos donde no puede conocerse la intención (por ejemplo, restricciones ausentes o variables con dimensión inconsistente), el material no presenta la respuesta impresa como válida.
