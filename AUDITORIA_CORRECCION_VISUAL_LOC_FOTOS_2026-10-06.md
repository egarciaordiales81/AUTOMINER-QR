# AUTOMINER-QR · Auditoría de corrección conservadora LOC + fotografías · 06/10/2026

## 1. Criterio de reconstrucción

La versión se reconstruye desde **AUTOMINER_QR_GITHUB_SEMIFINAL_AUT010_LANA_ROCA_2026-10-06**, utilizada como referencia visual y funcional.

El objetivo de esta corrección es deliberadamente restrictivo: conservar la presentación anterior y aplicar únicamente las dos modificaciones solicitadas:

1. apertura en página/pestaña independiente y descarga de las láminas LOC que no disponían de esta funcionalidad;
2. visualización efectiva de la documentación fotográfica ya integrada en las fichas técnicas AUT también desde la página principal de cada AUT.

## 2. Elementos que permanecen idénticos a la versión de referencia

Se comprobó mediante comparación de archivos que permanecen sin cambios:

- `index.html` (portada);
- `catalogo-aut.html`;
- `estructura.html`;
- `infografias.html`;
- hojas de estilo globales, incluido `assets/site.css`;
- navegación y diseño general;
- páginas de recursos y ELM;
- subpáginas AUT distintas de `AUT-xxx/index.html`;
- **LOC-01, LOC-03 y LOC-07**, que ya tenían el comportamiento correcto.

No se ha realizado una remaquetación global ni se han regenerado las páginas mediante un parser HTML.

## 3. Corrección de las láminas LOC

Solo se modifican:

- **LOC-02**;
- **LOC-04**;
- **LOC-05**;
- **LOC-06**.

En los cuatro casos se conserva el bloque `figure.photo-card`, la clase `loc-lamina`, el tamaño de imagen, el pie de figura y la disposición original. La intervención se limita a:

- envolver la imagen con un enlace `target="_blank"` para abrir la lámina en página/pestaña independiente;
- añadir en el propio pie un enlace compacto **«Descargar lámina»** con atributo `download`.

Resultado: **4/4 LOC corregidas con apertura independiente y descarga**.

## 4. Fotografías AUT

Las galerías ya aprobadas e integradas en las 34 `ficha-tecnica.html` se sincronizan con las páginas principales `AUT-xxx/index.html` sin modificar las hojas de estilo.

Control de sincronización:

- imágenes de documentación fotográfica en `AUT-xxx/index.html`: **87**;
- imágenes de documentación fotográfica en `AUT-xxx/ficha-tecnica.html`: **87**;
- discrepancias entre ambas capas: **0**.

La base fotográfica conserva las **80 fotografías incorporadas durante la revisión fotográfica** y los **7 recursos fotográficos preexistentes** que ya formaban parte de las fichas correspondientes.

## 5. Alcance exacto de los cambios

Frente a la versión de referencia, los únicos archivos web modificados son:

- `AUT-001/index.html` a `AUT-034/index.html` (**34 archivos**);
- `locations/LOC-02/index.html`;
- `locations/LOC-04/index.html`;
- `locations/LOC-05/index.html`;
- `locations/LOC-06/index.html`.

Además se incorpora únicamente este archivo de auditoría. Por tanto, el resto del repositorio conserva el contenido de la versión semifinal AUT-010 tomada como base.

## 6. Validación

Resultado de `scripts/validate_repo.py`:

- AUT activas: **34**;
- LOC: **7**;
- ELM únicos: **60**;
- HTML fuente: **412**;
- referencias locales rotas: **0**;
- páginas con imágenes sin `alt`: **0**;
- resultado: **VALIDATION: PASS**.

Resultado tras `scripts/build_pages.py` + `scripts/check_public.py`:

- HTML públicos: **412**;
- referencias locales rotas: **0**;
- resultado: **PUBLIC VALIDATION: PASS**.

El directorio reproducible `_site` se elimina del paquete semifinal después de la comprobación, igual que en las versiones anteriores.

## 7. Conclusión

La versión **AUTOMINER_QR_GITHUB_SEMIFINAL_CORREGIDA_VISUAL_LOC_FOTOS_2026-10-06** recupera la presentación de la semifinal anterior y restringe los cambios a las funcionalidades expresamente solicitadas: documentación fotográfica AUT y apertura/descarga de LOC-02, LOC-04, LOC-05 y LOC-06.
