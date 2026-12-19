# Parcial 2 — guía de estudio

Guía de preparación teórica basada en las 175 páginas de [Tema 3 — Métodos con restricciones](diapositivas/Tema%203%20-%20M%C3%A9todos%20con%20restricciones.pdf). La [auditoría de fuente](auditoria/errores-y-correcciones-fuente.md) señala las erratas docentes y separa lo impreso de las correcciones matemáticas.

## Orden recomendado

1. [Introducción y transformaciones](apuntes/01-introduccion.md): problema restringido, mapas de intervalo y sustitución directa.
2. [Multiplicadores de Lagrange](apuntes/02-multiplicadores-lagrange.md): igualdades, geometría y estacionariedad.
3. [Programación lineal](apuntes/03-programacion-lineal.md): convexidad, formas y modelado.
4. [Simplex](apuntes/04-simplex.md): bases, pivote, razón y Fases I/II.
5. [Regresión robusta](apuntes/05-regresion-robusta.md): normas \(L_1\), \(L_\infty\) y ajustes.
6. [Programación entera](apuntes/06-programacion-entera.md): relajaciones, branch-and-bound, binarias y modelos.
7. [Penalización y dualidad](apuntes/07-penalizacion-y-dualidad.md): Lagrangiano, cotas duales e infeasibilidad.
8. [Punto interior](apuntes/08-punto-interior.md): barreras, dominio, parámetro y criterio de parada.

La [matriz de cobertura](auditoria/matriz-cobertura-175-paginas.md) permite localizar cada página del PDF. El [informe final de autoverificación](auditoria/informe-final-autoverificacion.md) resume el alcance y las limitaciones.

## Preguntas

- [Banco por tema: 74 preguntas](preguntas/preguntas-por-tema.md)
- [Preguntas globales: 16 preguntas](preguntas/preguntas-globales.md)
- [Soluciones razonadas de las 74 preguntas](preguntas/soluciones-razonadas.md)
- [Examen oficial del curso anterior: 46 preguntas integradas](analisis-examen-oficial/04-resumen-resultados.md) ([transcripción literal](analisis-examen-oficial/01-transcripcion-examen.md), [solucionario razonado](analisis-examen-oficial/02-solucionario-razonado.md), [auditoría](analisis-examen-oficial/03-informe-auditoria.md))

## Práctica interactiva

Abre [practica/index.html](practica/index.html) directamente en Chrome o Edge —por ejemplo, desde el Explorador de archivos con doble clic—. Funciona sin instalación, servidor ni conexión a Internet. Permite practicar un tema, el banco completo anterior (74), el conjunto global anterior (16) o la colección separada del examen oficial del curso anterior (46); aleatoriza preguntas y alternativas, admite selección múltiple estricta en `P19` (`b` y `d` simultáneas), explica las cuatro opciones y muestra las advertencias de auditoría cuando existen.

Los Markdown en `preguntas/` y `analisis-examen-oficial/` son la fuente de verdad. Para regenerar el HTML después de cambiar preguntas o soluciones, desde la raíz del repositorio ejecuta:

    python scripts/build_practica.py

Para validar que el HTML está actualizado y ejecutar las pruebas:

    python scripts/build_practica.py --check
    python -m unittest discover -s tests -v

En la última verificación, `--check` confirmó 74 preguntas del banco anterior, 16 globales, 46 del examen oficial y cuatro explicaciones por pregunta; todas las pruebas automatizadas pasaron. No se requiere ninguna biblioteca externa de Python. El historial de resultados, si el navegador permite localStorage en archivos locales, se guarda solo en ese navegador; la práctica funciona aunque el almacenamiento esté bloqueado. Las expresiones matemáticas aparecen en notación LaTeX como texto, sin composición tipográfica.

## Auditorías

- [Errores y correcciones de la fuente](auditoria/errores-y-correcciones-fuente.md)
- [Cobertura página por página y por concepto](auditoria/matriz-cobertura-175-paginas.md)
- [Informe final](auditoria/informe-final-autoverificacion.md)
- [Informe preliminar conservado como antecedente](auditoria/informe-auditoria-preliminar-segundo-parcial.md)

El directorio practica/ contiene la app generada; scripts/ y tests/ incluyen el generador y las comprobaciones.
