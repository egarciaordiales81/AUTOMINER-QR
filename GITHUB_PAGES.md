# Publicación en GitHub Pages

## Configuración recomendada
1. Crear el repositorio y subir **el contenido de esta carpeta a la raíz**.
2. Rama de producción: `main`.
3. `Settings` → `Pages`.
4. `Deploy from a branch`.
5. Branch: `main`.
6. Folder: `/ (root)`.
7. Guardar y comprobar la URL pública.

El archivo `.nojekyll` ya está incluido.

## Antes de publicar como versión final

Ejecutar:

```bash
python scripts/validate_repo.py
```

Después completar `RELEASE_CHECKLIST.md`.

## Antes de generar QR

No generar QR definitivos antes de fijar las rutas públicas. Primero:

1. completar contenido;
2. publicar;
3. verificar cada URL;
4. congelar rutas;
5. generar QR;
6. probarlos en distintos dispositivos.

## GitHub Actions

`.github/workflows/validate.yml` ejecuta la validación estructural en cada `push` y `pull_request`. El despliegue manual `.github/workflows/pages.yml` genera `_site/` con solo los contenidos públicos, excluyendo documentación interna, históricos y scripts.
