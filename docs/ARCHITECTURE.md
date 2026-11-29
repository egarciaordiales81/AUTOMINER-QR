# Arquitectura del repositorio

```text
/
├── index.html                 # Portada
├── catalogo-aut.html          # Catálogo AUT
├── estructura.html            # Mapa LOC → ELM → AUT
├── infografias.html           # Galería
├── AUT-001/ ... AUT-034/      # Fichas didácticas
├── locations/LOC-01...07/     # Localizaciones y ELM
├── recursos/                  # Biblioteca transversal de materias primas/recursos
├── assets/                    # Activos globales e identidad institucional
├── documentos/               # Documentación institucional
├── docs/                      # Gestión y auditoría del proyecto
├── scripts/                   # Validación reproducible
├── .github/                   # Actions e Issues
└── historico/                 # Validaciones/documentos obsoletos conservados
```

## Patrón de una AUT

Cada AUT activa sigue, como mínimo, este patrón:

```text
AUT-XXX/
├── index.html
├── recursos-minerales.html
├── cadena-valor.html
├── propiedades.html
├── sostenibilidad.html
├── infografia.html
├── ficha-tecnica.html
├── quiz.html
├── bibliografia.html
└── assets/
```

## Regla de estabilidad de URLs

Una vez generados los QR, las rutas de `AUT-XXX/`, `locations/LOC-XX/` y recursos públicos deben considerarse estables. Cambios posteriores deben mantener redirecciones o compatibilidad para no invalidar soportes físicos ya instalados.
