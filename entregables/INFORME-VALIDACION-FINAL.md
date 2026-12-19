# Informe de Validación Final — Cierre Definitivo de Preparación (Parcial 2)

## 1. Resumen ejecutivo

Se ha completado la consolidación académica y técnica definitiva de la preparación del segundo parcial en `parcial-2/practica/index.html`, manteniendo intactas las `74` preguntas anteriores por tema (`Q01`–`Q74`), las `16` globales, los `8` apuntes en Markdown y los informes de auditoría cerrados en `parcial-2/auditoria/`.

El paquete de entrega incluye `46` preguntas del examen oficial (`Parcial_2oh.pdf`) integradas como colección separada (`45` de respuesta única y `1` de respuesta múltiple estricta) junto con las auditorías completas `parcial-2/auditoria-unicidad/` y `parcial-2/auditoria-unicidad-definitiva/`:

- **`P14` (corrección prioritaria `c` → `a`):** alineada con la convención `1/ρ` de `Apuntes Tema 3.pdf` (Cap. 10, ec. 10.5 y Algoritmo 29, p. 214), donde disminuir `ρ` aumenta `1/ρ` y hace que la barrera domine el objetivo (`a`), con `preNotice` visible coherente.
- **`P19` (selección múltiple estricta):** configurada con `multipleChoice: true` y `correctOptionIds: ["b", "d"]` (`Método Simplex` y `Método de Punto Interior`); solo puntúa como correcta si se marcan exactamente ambas alternativas.
- **`P12`:** confirmada clave única `d` (criterio de costes reducidos no negativos `c_j >= 0` en minimización), descartando `a` como segunda alternativa.
- **`P22`, `P48` y `P50`:** añaden avisos previos (`preNotice`) antes de responder y explicaciones consolidadas sobre base factible inicial / Fase I si falta (`P22`), diferenciación entre aplicaciones literales de los apuntes y gestión de inventario (`P48`), y dependencia estadística de datos y ruido sin elevar a teorema la similitud `L1`–`L2` (`P50`).

---

## 2. Validación real en navegador (escritorio y móvil)

### Entorno y alcance ejecutado

- **Navegador:** Chromium integrado ejecutado sobre el HTML final regenerado.
- **Origen servido:** `http://127.0.0.1:8769/index.html` mediante servidor HTTP estático temporal de solo lectura sobre `parcial-2/practica/` (cerrado al finalizar la verificación).
- **Motivo de no usar `file://` directamente:** el visor integrado bloquea el esquema `file:` por política de entorno; la autonomía 100 % offline de `parcial-2/practica/index.html` (sin `<script src=...>` ni `fetch(...)`) queda verificada mediante prueba automatizada.
- **Errores de consola:** `0` errores de consola y `0` excepciones (`pageerror`) en todas las comprobaciones.

### Escenarios comprobados en el cierre definitivo

1. **Modalidades de práctica y contadores (`1280×800`):**
   - `all` (`Banco completo anterior`): `74` preguntas.
   - `global` (`Preguntas globales anteriores`): `16` preguntas.
   - `topic` (`Un tema concreto`): `9` temas seleccionables con actualización dinámica del máximo.
   - `official` (`Examen oficial del curso anterior`): `46` preguntas en colección independiente.
   - Sin desbordamiento horizontal en portada (`1264,80 px <= 1280 px`).
2. **Examen oficial en modo corrección inmediata (`Al responder`):**
   - **`P14`:** antes de responder muestra `#question-warning` con la explicación `1/ρ` de `Apuntes Tema 3.pdf`; al elegir *«Porque la función de barrera pasa a dominar completamente la función objetivo.»* marca `.feedback.good` (`Respuesta correcta.`) y ficha `.audit-meta` (`VERIFICADA_CON_OBSERVACION`).
   - **`P19` (selección parcial y repetición de falladas):** antes de responder muestra el aviso previo de respuesta múltiple, botones `role="checkbox"` y `#confirm-multi-button` deshabilitado; marcar únicamente `Método Simplex.` habilita `#confirm-multi-button` sin autocorregir; al confirmarlo marca `.feedback.bad` (*«Respuesta incorrecta. Debes marcar exactamente todas las alternativas correctas...»*), ilumina ambas opciones válidas y detalla las dos `Correcta:` (`fuente B` y `fuente D`). Tras finalizar, `#retry-wrong` relanza `P19` (`1` pregunta), donde marcar simultáneamente `Método Simplex.` y `Método de Punto Interior.` y confirmar devuelve `.feedback.good` y `1/1` (`100%`) en resultados.
   - **`P22`, `P48` y `P50`:** comprobados sus respectivos carteles `#question-warning` visibles antes de responder (`base factible inicial` / Fase I en `P22`, fuentes e `inventario` en `P48` y advertencia estadística sobre no-teorema y modelo de ruido en `P50`).
3. **Examen oficial en modo corrección al finalizar (`final`) sobre `P19`:**
   - `#confirm-multi-button` permanece oculto durante el test.
   - Marcar solo `Método de Punto Interior.` (1 de 2) → evaluada como `Incorrecta` al finalizar (`0%`).
   - Marcar combinación errónea (`Método de Ramificación y Acotación.` + `Método Simplex.`) → evaluada como `Incorrecta` al finalizar (`0%`).
   - Marcar exactamente ambas (`Método Simplex.` + `Método de Punto Interior.`) → evaluada como `Correcta` al finalizar (`100%`).
4. **Modos anteriores y persistencia en `localStorage`:**
   - Smoke tests en `global`, `topic` (`3.1 Introducción`) y `all` en modo inmediato: un único clic corrige al instante y `#multi-actions` permanece oculto.
   - Tras `page.reload()`, `#stats-summary` (`8 prácticas recientes · mejor porcentaje: 100%`) y `#stats-history` conservaron las ejecuciones guardadas.
5. **Vista móvil (`390×844`):**
   - Verificados portada (`375,20 px`), tarjeta de `P19` corregida con selección múltiple (`375,20 px`, banner y feedback `305,60 px`) y pantalla de resultados (`375,20 px`, `#review-list` `347,20 px`), todo `<= 390 px` sin desbordamiento horizontal.

### Historial de correcciones visuales previas conservado en pruebas de regresión

Se mantienen vigentes e integradas en plantilla, generador y pruebas las cuatro correcciones visuales de la validación inicial: rejilla `.review-item summary` en escritorio y móvil, eliminación de `P14` duplicado en título de revisión, notación Unicode sin macros LaTeX en `preNotice` (ni prefijos duplicados de explicación) y restauración de `document.title` al volver al inicio.

---

## 3. Pruebas automatizadas verificadas

- `python -B scripts/build_practica.py --check`: **OK** (`index.html está actualizado: 74 preguntas, 16 globales, 46 del examen oficial y 4 explicaciones por pregunta`).
- `python -B -m unittest discover -s tests -v`: **OK** (`Ran 16 tests` — las `10` pruebas originales en `PracticeBankTests` más `6` pruebas en `OfficialExamCollectionTests` actualizadas para validar `P12`, `P14`=`a` con `1/ρ`, `P19` múltiple `["b", "d"]`, `P22`/`P48`/`P50` y hooks de interfaz múltiple).
- `node --check` sobre el `<script>` ejecutable extraído de `parcial-2/practica/index.html`: **OK** (código de salida `0`).

---

## 4. Fuentes originales y autocontención del paquete (`revision-final-parcial-2.zip`)

- Se incluyen íntegros y sin modificar los dos PDF fuente del nuevo examen bajo `fuentes/Parcial_2oh.pdf` y `fuentes/Apuntes Tema 3.pdf`, junto con `parcial-2/apuntes/Apuntes-Segundo-Parcial-OH.pdf`.
- Se incorporan las dos carpetas de auditoría académica de unicidad (`parcial-2/auditoria-unicidad/` y `parcial-2/auditoria-unicidad-definitiva/`), además de los cuatro archivos de `parcial-2/analisis-examen-oficial/`.
- Para garantizar la autocontención completa y que `test_all_markdown_local_links_resolve` pase al extraer el ZIP en un directorio aislado (`46` archivos inventariados + `manifest.txt` = `47` entradas totales), se incluyen los `9` destinos originales de enlaces Markdown (`parcial-1/README.md`, `parcial-1/preguntas/1 parcial oh (1).pdf`, `6` PDF en `parcial-1/diapositivas/` y `parcial-2/diapositivas/Tema 3 - Métodos con restricciones.pdf`).
- Validado íntegramente desde extracción limpia en directorio temporal aislado: `zipfile.testzip()` = `None`, coincidencia exacta de los `46` tamaños y hashes SHA-256 del manifiesto, `python -B scripts/build_practica.py --check`, las `16` pruebas de `unittest` en verde y `node --check` con código `0`.

---

## 5. Limitaciones conocidas

1. **Apertura mediante `http://127.0.0.1` en el navegador del agente:** el navegador integrado restringe `file://` por política de sandbox, si bien la ausencia de `<script src=>` y `fetch(` está garantizada por test automático para uso offline directo.
2. **Compatibilidad retroactiva con `localStorage` heredado:** verificada por inspección de `normalizeSavedStats`/`questionKey` y pruebas automatizadas sobre el HTML generado; no se inyectó almacenamiento antiguo por consola durante la prueba visual.
3. **Notación LaTeX residual en explicaciones y apuntes:** por diseño 100 % offline sin MathJax/KaTeX, algunas fórmulas en explicaciones (`02-solucionario-razonado.md`) muestran código LaTeX plano, mientras que todos los `preNotice` usan Unicode limpio.
4. **Redundancia estética menor en `P22`:** el aviso previo muestra `"Aviso previo: Aviso sobre hipótesis: ..."` (contenido íntegro y legible).
5. **Preguntas excluidas (`7` de `53`):** `P07` (duplicado literal de `P06`), `P11`, `P15`, `P33`, `P41`, `P42` (`REQUIERE_REVISION`) y `P21` (`c` truncada en el original) permanecen fuera del banco interactivo y documentadas en `parcial-2/analisis-examen-oficial/`.
