# AUTOMINER-QR · Auditoría semifinal · 05/10/2026

## 1. Resultado ejecutivo

**Estado global: APTO como versión semifinal para GitHub Pages.**

La versión auditada conserva la taxonomía activa de **34 fichas AUT**, **7 localizaciones LOC** y **60 elementos ELM únicos**. La validación estructural del repositorio finaliza con **PASS** y la compilación para GitHub Pages también finaliza con **PASS**, con **412 páginas HTML** y **0 referencias locales rotas**.

Esta versión incorpora la actualización fotográfica solicitada: las **34 fichas técnicas AUT** contienen ahora, de forma homogénea, el apartado **“Documentación fotográfica de detalle”**.

## 2. Actualización fotográfica

- 34/34 fichas AUT contienen exactamente una sección titulada **Documentación fotográfica de detalle**.
- Se incorporaron **80 fotografías nuevas optimizadas para web** a partir de las imágenes aportadas durante la revisión.
- Las fichas muestran en total **87 fotografías de detalle**: 80 nuevas y 7 ya existentes que se mantienen para AUT-006, AUT-023, AUT-024 y AUT-034.
- Todas las imágenes incluidas en las fichas disponen de texto `alt`.
- Las fotografías de publicación se guardan dentro de `AUT-xxx/assets/` con nombres normalizados y sin depender de archivos externos.
- Se mantienen descripciones prudentes cuando la fotografía no permite identificar aleaciones, formulaciones, clases resistentes o composiciones exactas.

## 3. Estructura y navegación

Resultado de `scripts/validate_repo.py`:

- AUT activos: **34**
- AUT archivados: **0**
- LOC: **7**
- ELM únicos en estructura: **60**
- HTML fuente: **412**
- Archivos fuente: **≈1.010**
- Enlaces/referencias locales rotas: **0**
- Páginas con imágenes sin `alt`: **0**
- Páginas sin `viewport`: **0**
- Resultado: **VALIDATION: PASS**

## 4. Compilación GitHub Pages

Se ejecutaron:

1. `python scripts/build_pages.py`
2. `python scripts/check_public.py`

Resultado:

- HTML públicos: **412**
- Referencias locales rotas en la compilación: **0**
- Resultado: **PUBLIC VALIDATION: PASS**

El directorio generado `_site` se elimina del paquete semifinal porque es un artefacto reproducible y GitHub Actions puede generarlo de nuevo.

## 5. Quizzes y bibliografía

- **34/34 quizzes** contienen **6 preguntas**.
- No existen AUT con quiz pendiente según el validador.
- **34/34 bibliografías** contienen **8 referencias**.
- No existen AUT con bibliografía por debajo del umbral de control.

## 6. Coherencia editorial

La interfaz pública se ha revisado para evitar etiquetas y mensajes propios del proceso interno de control. El contenido visible mantiene únicamente información docente, técnica y de navegación.


## 7. Corrección material AUT-006

La identificación de **AUT-006** se ha corregido de forma transversal a **radiadores seccionales de hierro fundido pintado**. La revisión alcanza la ficha completa, catálogo, estructura LOC/ELM, infografías y asociaciones de recursos.

- Se elimina AUT-006 de **bauxita** y **magnesita**.
- Se incorpora AUT-006 a **mineral de hierro** y **manganeso**, manteniendo **sílice industrial** por el aporte de silicio y **materia secundaria/no mineral** por chatarra ferrosa y recubrimientos.
- Se rehacen la cadena de valor, propiedades, sostenibilidad, quiz, bibliografía e infografía de AUT-006.
- La lámina general de LOC-03 y las infografías de recursos afectadas se sincronizan con la nueva identificación.
- No se asigna un grado concreto de fundición (gris, nodular u otro) ni fabricante/modelo sin documentación específica.

## 8. Bloques todavía pendientes antes de la versión definitiva

### Vídeos
Los **34 AUT** siguen sin vídeo. Es un pendiente previsto: la creación de vídeos y guiones es el siguiente bloque de trabajo y no se considera un error de esta versión semifinal.

### Metadatos web
El auditor detecta todavía:

- **76 páginas sin `meta description`**.
- **412 páginas sin Open Graph**.
- **412 páginas sin `canonical`**.
- **412 páginas sin favicon**.

No se ha forzado todavía `canonical` ni metadatos sociales porque conviene hacerlo cuando quede fijada la URL definitiva de GitHub Pages y la identidad gráfica final.

### Comprobación visual/manual
Antes de publicar como versión definitiva sigue siendo recomendable una revisión manual en navegador y móvil de:

- contraste de color;
- foco y navegación por teclado;
- zoom al 200 %;
- comportamiento responsive en móvil/tablet;
- carga de imágenes y PDFs en una conexión móvil real;
- lectura física de los QR definitivos cuando la URL final quede congelada.

### LOC
Las láminas LOC se mantienen sin redimensionados destructivos. Continúa siendo conveniente preservar sus relaciones de aspecto originales en cualquier revisión visual futura.

## 9. Conclusión

La versión **AUTOMINER_QR_GITHUB_SEMIFINAL_AUT006_HIERRO_FUNDIDO_2026-10-05** queda preparada como **base semifinal de trabajo y de subida a GitHub**, con la actualización fotográfica ya integrada y con validación estructural y de compilación satisfactoria.

Los pendientes restantes son principalmente editoriales y de publicación final: vídeos, metadatos sociales/canonical/favicon, prueba visual multiplataforma y fijación de URL/QR definitivos.
