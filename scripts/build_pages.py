#!/usr/bin/env python3
from pathlib import Path
import shutil

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'_site'
if OUT.exists(): shutil.rmtree(OUT)
OUT.mkdir()

# Root public files.
for name in ['index.html','catalogo-aut.html','estructura.html','infografias.html','404.html','.nojekyll']:
    p=ROOT/name
    if p.exists(): shutil.copy2(p,OUT/name)

# Public directories. Management files, historical audits and workflows are intentionally excluded.
for d in sorted(ROOT.glob('AUT-[0-9][0-9][0-9]')):
    if d.is_dir(): shutil.copytree(d,OUT/d.name)
for name in ['locations','assets','recursos','documentos']:
    p=ROOT/name
    if p.exists() and p.is_dir(): shutil.copytree(p,OUT/name)

count=sum(1 for p in OUT.rglob('*') if p.is_file())
print(f'GitHub Pages artifact: {OUT}')
print(f'Public files: {count}')
