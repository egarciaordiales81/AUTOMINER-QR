# Verificación del borrador GitHub

El repositorio incluye un validador reproducible:

```bash
python scripts/validate_repo.py
```

La validación estructural comprueba:
- 34 AUT activas;
- 7 LOC;
- 60 ELM en `estructura.html`;
- páginas estándar AUT;
- enlaces y recursos locales;
- ALT y viewport;
- estado de quizzes, bibliografía y metadatos.

El informe detallado se escribe en `docs/validation-report.json`.

Los pendientes editoriales se informan pero no provocan fallo de CI. Los errores estructurales sí bloquean la validación.
