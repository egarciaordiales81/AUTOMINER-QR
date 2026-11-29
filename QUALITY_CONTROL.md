# Control de calidad del repositorio GitHub

El repositorio incluye un validador reproducible:

```bash
python scripts/validate_repo.py
```

El control estructural comprueba:
- 34 AUT activas;
- 7 LOC;
- 60 ELM en `estructura.html`;
- páginas estándar AUT;
- enlaces y recursos locales;
- ALT y viewport;
- estado de quizzes, bibliografía y metadatos.

El informe detallado se escribe en `docs/validation-report.json`.

Los pendientes editoriales se informan sin bloquear CI; los errores estructurales sí detienen el control automático.
