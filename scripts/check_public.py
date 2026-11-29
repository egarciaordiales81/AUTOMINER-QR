#!/usr/bin/env python3
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import sys

ROOT=Path(__file__).resolve().parents[1]/'_site'
class P(HTMLParser):
    def __init__(self): super().__init__(); self.refs=[]
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t=='a' and a.get('href'): self.refs.append(a['href'])
        if t in {'img','script','source','video','audio'} and a.get('src'): self.refs.append(a['src'])
        if t=='link' and a.get('href'): self.refs.append(a['href'])

def resolve(base,val):
    val=val.strip()
    if not val or val.startswith(('#','mailto:','tel:','javascript:','data:')): return None
    p=urlsplit(val)
    if p.scheme or p.netloc: return None
    raw=unquote(p.path)
    if not raw: return None
    target=(ROOT/raw.lstrip('/')) if raw.startswith('/') else (base.parent/raw).resolve()
    try: target.relative_to(ROOT.resolve())
    except ValueError: return None
    if target.is_dir(): target=target/'index.html'
    return target

broken=[]
for html in ROOT.rglob('*.html'):
    p=P(); p.feed(html.read_text(encoding='utf-8',errors='ignore'))
    for ref in p.refs:
        target=resolve(html,ref)
        if target is not None and not target.exists(): broken.append((html.relative_to(ROOT),ref))
if broken:
    print('Broken public references:')
    for x in broken[:50]: print(x[0], '->', x[1])
    sys.exit(1)
print(f'PUBLIC VALIDATION: PASS · {sum(1 for _ in ROOT.rglob("*.html"))} HTML · 0 broken local references')
