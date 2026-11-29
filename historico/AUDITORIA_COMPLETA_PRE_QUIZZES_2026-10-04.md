# AUTOMINER-QR · Auditoría completa de cierre

**Fecha:** 04/10/2026  
**Versión auditada:** `AUTOMINER_QR_GITHUB_ACTUALIZADO_RECODIFICADO_2026-10-04`

## 1. Resumen ejecutivo

El proyecto está estructuralmente muy avanzado y ya puede considerarse en **fase de cierre editorial**. La arquitectura LOC → ELM → AUT está íntegra, la antigua AUT-007 (Travertino) se ha retirado del árbol público y las fichas posteriores se han recodificado de forma correlativa. El proyecto público queda con **34 AUT (AUT-001–AUT-034), 60 ELM y 7 LOC**.

La validación automática da **0 enlaces o recursos locales rotos**, **0 imágenes sin `alt`** y **0 páginas sin `viewport`**. Las **34 infografías AUT** están integradas en **PNG, JPG y PDF** y normalizadas a **1536 × 1024 px**. También se han actualizado las referencias AUT visibles en las láminas LOC y en las infografías de recursos después de la recodificación.

El proyecto todavía no está listo para considerarlo release final porque quedan tareas docentes, bibliográficas y de publicación, además de cuatro coherencias de contenido que conviene resolver antes de congelar los QR.

## 2. Cambios consolidados en esta versión

- Integración de las nuevas infografías AUT uniformizadas.
- Validación e integración de la última infografía, originalmente AUT-035 · Pinturas arquitectónicas.
- Retirada del árbol público de la antigua **AUT-007 · Travertino**.
- Recodificación de las antiguas AUT-008–AUT-035 como **AUT-007–AUT-034**.
- Actualización de referencias AUT en HTML, estructura LOC/ELM, recursos, JSON y documentación vigente.
- Actualización de códigos embebidos en las **láminas LOC**.
- Actualización de códigos embebidos en las **33 infografías de recursos**.
- Sincronización de la sección “Presencia en AUTOMINER-QR” de las fichas de recursos con `recursos.json`.
- Limpieza de documentación de estado actual; los documentos de validación histórica se trasladan a `historico/`.

El mapa completo de equivalencias se conserva en `docs/MAPA_AUT_RECODIFICADO_2026-10-04.md`.

## 3. Integridad estructural y técnica

| Comprobación | Resultado |
|---|---:|
| AUT activas | **34** |
| Rango AUT | **AUT-001–AUT-034** |
| LOC | **7** |
| ELM | **60** |
| HTML públicos auditados | **412** |
| Enlaces/recursos locales rotos | **0** |
| Páginas con imágenes sin `alt` | **0** |
| Páginas sin `viewport` | **0** |
| Infografías AUT con PNG/JPG/PDF | **34/34** |
| Infografías AUT a 1536 × 1024 | **34/34** |
| Recursos en `recursos.json` | **33** |
| Infografías de recursos presentes | **33/33** |

Las páginas generales LOC y los directorios ELM coinciden: LOC-01 = 8, LOC-02 = 7, LOC-03 = 9, LOC-04 = 10, LOC-05 = 7, LOC-06 = 10 y LOC-07 = 9 ELM.

## 4. Pendientes de prioridad alta

### 4.1. Completar dos quizzes

Quedan dos AUT que no siguen el formato interactivo de 8 preguntas del resto del proyecto:

- **AUT-026 · Composite cementicio para pavimentos interiores**: mantiene 4 preguntas abiertas.
- **AUT-028 · Acero inoxidable**: mantiene 4 preguntas abiertas.

Deben transformarse en cuestionarios interactivos de 8 preguntas con corrección automática, siguiendo el patrón de las otras AUT.

### 4.2. Coherencias materiales/documentales · RESUELTO

**AUT-006 · Radiadores seccionales de hierro fundido.** Identificación histórica posteriormente corregida a **hierro fundido pintado**; el grado exacto de fundición y el fabricante/modelo siguen sin documentarse.

**AUT-008 y AUT-009 · Caliza ornamental pulida.** Cerradas definitivamente como **caliza ornamental pulida** para revestimientos y pavimentos interiores, respectivamente. La única cautela conservada es la **variedad petrográfica/comercial exacta**, que no se atribuye sin documentación específica.

**AUT-029 · Placas acústicas de viruta de madera mineralizada.** Unificada con la infografía validada: el ligante mineral se identifica como **cemento / ligante cementicio**. Se mantienen como no documentadas únicamente su **formulación y dosificación exactas**. La asociación de recursos se ha trasladado de magnesita a cemento.

### 4.3. Fotografías AUT-024 y AUT-025 · RESUELTO

Las fotografías reales aportadas para **AUT-024 · Ladrillo cerámico** y **AUT-025 · PYL y tabiquería seca** ya están integradas en sus páginas generales y fichas técnicas. Se han retirado de estas páginas los textos que las presentaban como “imagen didáctica de referencia”. En AUT-025 se mantiene únicamente la cautela técnica de que una partición cerrada no permite comprobar visualmente el número de placas, la perfilería o el aislamiento interior.

### 4.4. Criterio visual de “Otros materiales” en las láminas LOC

Las páginas LOC sí son coherentes y muestran los 60 ELM, pero las láminas no siguen un único criterio:

- LOC-01 y LOC-03 incluyen visualmente el ELM “Otros materiales”.
- LOC-02, LOC-04, LOC-05, LOC-06 y LOC-07 lo omiten de la lámina, aunque sí existe en la página y estructura.

Antes del release conviene decidir una regla única: **incluir “Otros materiales” en todas las láminas** o **tratarlo siempre como capa transversal fuera de la lámina**.

### 4.5. Tamaño/aspecto de las láminas LOC

La presentación visual es coherente, pero los ficheros no tienen un tamaño uniforme. En particular, **LOC-02 sigue siendo 2048 × 725 px**, mientras LOC-01/03/05/06 son 1536 × 1024 y LOC-04/07 son 1800 × 1080. Como ya se había planteado igualar LOC-02 al formato general, esta normalización sigue siendo una tarea de cierre si se quiere homogeneidad física real y no solo visual/CSS.

## 5. Pendientes docentes y bibliográficos

### 5.1. Vídeos docentes

No hay todavía archivos MP4/WEBM/MOV integrados. El déficit afecta a **34/34 AUT**. Es el bloque de contenido docente pendiente de mayor tamaño.

### 5.2. Bibliografía

**CERRADO (04/10/2026).** Las 34 AUT activas disponen ahora de **exactamente 8 referencias** cada una, combinando normativa técnica, bibliografía científico-técnica, manuales especializados y fuentes institucionales/sectoriales. Total visible: **272 referencias**. La verificación final de la edición vigente de cada norma se mantiene como control editorial previo a publicación institucional.

## 6. Recursos mundiales

La base contiene **33 recursos** y las 33 fichas tienen su infografía. Los 10 recursos que estaban pendientes de cierre estadístico ya están incorporados. Tras la recodificación se han vuelto a sincronizar:

- `recursos/data/recursos.json`;
- páginas individuales de recursos;
- `BASE_MAESTRA_RECURSOS.md`;
- asociaciones AUT de las infografías de recursos.

La comprobación de las secciones “Presencia en AUTOMINER-QR” frente a `recursos.json` da **0 discrepancias**.

## 7. Publicación web y metadatos

No son bloqueos funcionales, pero conviene resolverlos antes de la publicación institucional:

- **94 páginas** carecen todavía de `meta description`.
- **412/412 HTML** carecen de Open Graph.
- **412/412 HTML** carecen de `canonical`.
- **412/412 HTML** carecen de favicon declarado.

Los `canonical` deben añadirse **después de congelar la URL definitiva** de GitHub Pages. Open Graph y favicon pueden resolverse en la misma pasada.

## 8. QR definitivos

No existen todavía assets QR definitivos vinculados a las URLs finales. Las infografías uniformizadas incorporan el espacio visual de QR, pero la generación de códigos funcionales debe hacerse **solo después de congelar la estructura de URLs**, especialmente ahora que se ha realizado una recodificación completa de AUT.

Orden recomendado:

1. cerrar los cuatro puntos de coherencia material;
2. completar quizzes; bibliografía cerrada a 8 referencias por AUT;
3. definir criterio final de láminas LOC;
4. integrar vídeos;
5. congelar URLs;
6. generar QR;
7. comprobar físicamente una muestra de QR impresa y desde móvil.

## 9. Accesibilidad y experiencia móvil

La base técnica es buena: no faltan `alt` ni `viewport`. Falta una pasada manual de cierre para:

- contraste real de texto y botones;
- navegación completa por teclado y foco visible;
- jerarquía `h1/h2/h3` en páginas representativas;
- lectura de tablas en móvil;
- visualización de infografías en teléfonos y tabletas;
- pruebas con 200–400 % de zoom.

## 10. Peso y rendimiento

La copia de trabajo ronda los **300 MB** y el artefacto público está en el entorno de **290 MB**, principalmente por fotografías y por conservar simultáneamente PNG/JPG/PDF de las infografías. No bloquea la estructura del proyecto, pero es recomendable:

- optimizar fotografías JPG;
- mantener PNG de alta calidad solo donde aporte valor;
- conservar PDF como descarga y usar JPG/WebP optimizado para navegación;
- aplicar `loading="lazy"` de forma sistemática en galerías pesadas;
- volver a medir el tamaño después de integrar vídeos, que no deberían alojarse directamente en el repositorio si son pesados.

## 11. Orden recomendado para finalizar

1. **Completar quizzes AUT-026 y AUT-028**.
3. **Unificar “Otros materiales” y formato físico de las láminas LOC**.
4. **[CERRADO] Bibliografía unificada: 34/34 AUT con 8 referencias**.
5. **Integrar los 34 vídeos docentes**.
6. Pasada final de metadatos, accesibilidad y rendimiento.
7. Congelar URLs.
8. Generar y verificar QR definitivos.
9. Ejecutar build GitHub Pages, validación pública, ZIP/release y checksum final.

## 12. Dictamen

**Estado actual: proyecto funcional y estructuralmente cerrado, pero no todavía editorialmente final.** Los problemas restantes son concretos y localizados. No hay fallos de enlaces ni de arquitectura; el trabajo que queda se concentra en **dos quizzes, vídeos, uniformidad final de láminas y preparación de publicación/QR**.
