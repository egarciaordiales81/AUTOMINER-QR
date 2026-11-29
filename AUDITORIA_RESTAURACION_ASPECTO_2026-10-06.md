# AUTOMINER-QR · Auditoría de restauración de aspecto · 06/10/2026

## Objetivo

Restaurar el aspecto visual de la penúltima versión del proyecto, conservando las mejoras ya incorporadas en las fichas AUT y en las láminas LOC, sin introducir cambios de diseño, estilos, navegación o maquetación global.

## Base visual de referencia

La reconstrucción se realiza a partir de `AUTOMINER_QR_GITHUB_SEMIFINAL_CORREGIDA_VISUAL_LOC_FOTOS_2026-10-06`, utilizada como referencia exacta de aspecto.

## Comparación visual

Se compararon todos los archivos fuente `.html`, `.css` y `.js` de la nueva versión con la versión de referencia.

- Archivos visuales modificados respecto a la referencia: **0**
- Archivos visuales ausentes: **0**
- Archivos visuales adicionales: **0**

Por tanto, la estructura visual, estilos y maquetación son idénticos a la penúltima versión.

## Fotografías AUT

- AUT activas: **34**
- Fotografías de detalle visibles en páginas principales AUT: **87**
- Fotografías de detalle en fichas técnicas: **87**
- Discrepancias entre página principal y ficha técnica: **0**

Se conservan las fotografías incorporadas durante la revisión anterior sin modificar la apariencia general del sitio.

## Láminas LOC

Las siete láminas pueden abrirse en una página/pestaña independiente mediante enlace sobre la propia imagen.

En las localizaciones previamente problemáticas se conserva además el enlace explícito de descarga de la penúltima versión:

- LOC-02: apertura independiente + descarga
- LOC-04: apertura independiente + descarga
- LOC-05: apertura independiente + descarga
- LOC-06: apertura independiente + descarga

LOC-01, LOC-03 y LOC-07 permanecen exactamente como en la versión visual de referencia.

## Correcciones previas conservadas

- AUT-006: radiadores seccionales de hierro fundido pintado.
- AUT-010: puerta cortafuego de acero pintado con núcleo interior de lana de roca.

## Validación final

- `scripts/validate_repo.py`: **VALIDATION: PASS**
- `scripts/build_pages.py`: compilación completada
- `scripts/check_public.py`: **PUBLIC VALIDATION: PASS**
- HTML públicos: **412**
- Referencias locales rotas: **0**

El directorio `_site` se elimina del paquete porque es un artefacto reproducible.

## Resultado

La versión `AUTOMINER_QR_GITHUB_SEMIFINAL_RESTAURADA_ASPECTO_2026-10-06` conserva exactamente el aspecto de la penúltima versión y mantiene las mejoras fotográficas y funcionales solicitadas.
