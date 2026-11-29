# AUTOMINER-QR

Proyecto docente de la **Escuela Politécnica de Mieres · Universidad de Oviedo** para conectar elementos reales del edificio con materiales, recursos minerales, procesos de transformación, propiedades, sostenibilidad y economía circular.

## Estructura actual

- **7 localizaciones (LOC)**.
- **60 elementos (ELM)**.
- **34 fichas AUT activas**, numeradas correlativamente de `AUT-001` a `AUT-034`.
- **33 fichas de recursos** en `recursos/data/recursos.json`.
- **34 infografías AUT uniformizadas** en PNG, JPG y PDF, a 1536 × 1024 px.
- **34 quizzes** uniformizados con **6 preguntas interactivas y autocorrección**.
- **34 bibliografías** uniformizadas con **8 referencias por AUT** (272 referencias visibles).
- La antigua ficha de travertino está fuera del árbol público y se conserva en `historico/`.

## Navegación

- `index.html` · portada general.
- `estructura.html` · relación LOC → ELM → AUT.
- `catalogo-aut.html` · catálogo de fichas AUT.
- `infografias.html` · galería de infografías.
- `locations/` · páginas de las 7 localizaciones.
- `AUT-001/` … `AUT-034/` · fichas didácticas.
- `recursos/` · recursos mundiales y base estadística.

## Estado técnico

La validación actual confirma **412 HTML públicos**, **0 enlaces o recursos locales rotos**, **0 imágenes sin `alt`** y **0 páginas sin `viewport`**. El proyecto está en fase de **release candidate editorial**: el contenido AUT esencial está cerrado; quedan multimedia, criterio final de láminas LOC, metadatos/accesibilidad/rendimiento y, al final, congelación de URLs y QR definitivos.

Consulta `docs/AUDITORIA_COMPLETA_2026-10-04.md` para la auditoría vigente.
