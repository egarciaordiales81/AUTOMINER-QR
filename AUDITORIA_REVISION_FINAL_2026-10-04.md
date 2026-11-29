# AUTOMINER-QR · Auditoría completa de la versión de revisión final

**Fecha:** 04/10/2026  
**Versión auditada:** `AUTOMINER_QR_GITHUB_REVISION_FINAL_2026-10-04`

## 1. Dictamen ejecutivo

La versión es **estructuralmente sólida y apta para revisión en GitHub**. La arquitectura docente principal está cerrada: **34 AUT, 60 ELM y 7 LOC**; las infografías AUT, quizzes y bibliografías están uniformizados; no hay enlaces o recursos locales rotos. El proyecto todavía no debe considerarse release institucional definitivo porque quedan **multimedia, cierre visual de láminas LOC, metadatos/accesibilidad/rendimiento y QR**.

## 2. Integridad estructural

| Comprobación | Resultado |
|---|---:|
| AUT activas | **34** |
| Rango AUT | **AUT-001–AUT-034** |
| LOC | **7** |
| ELM | **60** |
| HTML públicos | **412** |
| Ficheros públicos generados | **836** |
| Enlaces/recursos locales rotos | **0** |
| Páginas con imágenes sin `alt` | **0** |
| Páginas sin `viewport` | **0** |
| Rutas `/mnt/data` o `file://` expuestas | **0** |
| Marcas públicas de «borrador/provisional/pendiente de validación» | **0** |

El build de GitHub Pages se ha generado con `scripts/build_pages.py` y `scripts/check_public.py` informa **PASS · 412 HTML · 0 broken local references**.

## 3. AUT: homogeneidad docente

### Infografías

- **34/34 AUT** disponen de PNG, JPG y PDF.
- **34/34 PNG** tienen tamaño **1536 × 1024 px**.
- Se mantienen las fotografías reales y decisiones materiales consolidadas durante la revisión.

### Quizzes

- **34/34 AUT** tienen exactamente **6 preguntas**.
- Cada quiz contiene **24 opciones** (4 por pregunta).
- Todas las preguntas tienen una única respuesta marcada para autocorrección.
- La interfaz muestra corrección por pregunta, puntuación final **/6** y botón para repetir.
- AUT-026 y AUT-028 ya no conservan el antiguo cuestionario abierto de 4 preguntas.

### Bibliografía

- **34/34 AUT** tienen exactamente **8 referencias**.
- Total visible: **272 referencias**.
- Pendiente únicamente una comprobación editorial final de la **edición vigente** de normas antes de publicación institucional.

## 4. Coherencia de contenido

Se consideran cerradas las incoherencias prioritarias previamente detectadas:

- AUT-006: hierro fundido pintado; grado exacto de fundición y fabricante/modelo no documentados.
- AUT-008/AUT-009: caliza ornamental pulida; variedad exacta no atribuida sin documentación.
- AUT-029: viruta de madera mineralizada con **ligante cementicio**; formulación/dosificación exactas no documentadas.
- AUT-024/AUT-025: fotografías reales integradas en páginas HTML.

Persisten algunas **incertidumbres controladas y explícitas**, no contradicciones: por ejemplo, material exacto de determinados difusores/rejillas de AUT-016, composición técnica interna de AUT-017, clasificación EI concreta de puertas cortafuego o grado exacto de fundición/acero inoxidable. Estas cautelas son académicamente preferibles a atribuir composiciones no documentadas.

## 5. Localizaciones y láminas LOC

Las 7 páginas LOC ya comparten la misma estructura de navegación:

**Lámina general → Imágenes reales de referencia → Elementos constructivos y sistemas**.

El recuento de tarjetas coincide con la arquitectura: **8 / 7 / 9 / 10 / 7 / 10 / 9 ELM**.

Quedan dos decisiones de cierre visual:

1. **«Otros materiales»**: fijar si aparece en todas las láminas o si se trata siempre como capa transversal fuera de ellas.
2. **Formato físico de láminas**: actualmente conviven 1536×1024, 1800×1080 y, en LOC-02, 2048×725. No rompe la web porque CSS adapta la imagen, pero no existe uniformidad física de archivo.

## 6. Recursos mundiales

- **33 fichas de recursos**.
- **33/33 con infografía**.
- Se mantiene la base maestra `recursos/data/recursos.json` y las asociaciones AUT actualizadas tras la recodificación.

## 7. Multimedia — principal bloque docente pendiente

No se detecta ningún MP4/WEBM/MOV/M4V en las 34 AUT. La capa audiovisual sigue pendiente en **34/34 fichas**. Antes de alojar vídeos dentro del repositorio conviene decidir si se usarán GitHub Pages, una plataforma institucional o un servicio externo, por impacto en peso y ancho de banda.

## 8. Metadatos y publicación web

La base funcional es correcta, pero quedan tareas de release:

- **92 páginas** sin `meta description`.
- **412/412 HTML** sin Open Graph.
- **412/412 HTML** sin `canonical`.
- **412/412 HTML** sin favicon declarado.

El `canonical` debe añadirse después de conocer la URL pública definitiva. Open Graph, favicon y descripciones pueden completarse antes.

## 9. Accesibilidad

Automáticamente:

- 0 páginas con imágenes sin `alt`.
- 0 páginas sin `viewport`.

Pendiente revisión manual de:

- contraste;
- navegación por teclado y foco visible;
- jerarquía de encabezados;
- tablas/galerías en móvil;
- zoom 200–400 %;
- lectura de las infografías en pantallas pequeñas.

## 10. Peso y rendimiento

- Tamaño del árbol fuente, sin `_site`: aproximadamente **310 MB**.
- Artefacto público `_site`: aproximadamente **300 MB** (**836 ficheros**).
- No existen ficheros individuales próximos al límite de 100 MB de GitHub; los más pesados actuales son PDF de infografías, alrededor de 2,5–2,8 MB.

Para el release público conviene servir JPG/WebP optimizados en navegación y reservar PNG/PDF para descarga cuando sea necesario. La incorporación de vídeos debe diseñarse con especial atención al peso.

## 11. QR

No existen todavía ficheros QR funcionales independientes vinculados a las URLs finales. Los QR visibles dentro de algunas infografías deben tratarse como parte del diseño hasta congelar las rutas públicas.

Orden correcto:

1. terminar las decisiones LOC y publicación web;
2. desplegar GitHub Pages de prueba;
3. congelar URLs;
4. generar QR definitivos;
5. comprobarlos en móvil y en una prueba impresa.

## 12. Prioridades restantes para finalizar

1. **Cerrar criterio y formato final de láminas LOC.**
2. **Definir/integrar multimedia docente.**
3. **Completar metadatos, accesibilidad y optimización.**
4. **Revisar vigencia final de normas.**
5. **Congelar URL pública.**
6. **Generar y comprobar QR definitivos.**
7. Ejecutar una última auditoría y publicar el release final.

## 13. Estado

**RELEASE CANDIDATE PARA REVISIÓN: SÍ.**  
**RELEASE INSTITUCIONAL FINAL: TODAVÍA NO.**

La versión entregada en ZIP puede cargarse y revisarse en GitHub. El repositorio incluye workflows de validación y despliegue manual a Pages, y el build local actual pasa la comprobación de enlaces públicos.
