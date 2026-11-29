#!/usr/bin/env python3
from __future__ import annotations
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, re, sys

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_ACTIVE_AUT = 34
EXPECTED_ARCHIVED = set()
EXPECTED_LOC = 7
EXPECTED_ELM = 60
STANDARD_AUT_PAGES = [
    'index.html','recursos-minerales.html','cadena-valor.html','propiedades.html',
    'sostenibilidad.html','infografia.html','ficha-tecnica.html','quiz.html','bibliografia.html'
]

class HTMLInfo(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]; self.images=[]; self.h1=[]; self._h1=False
        self.meta=[]; self.linktags=[]; self.radio=0; self.fieldsets=0
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='a' and a.get('href'): self.links.append(a['href'])
        if tag in ('img','script','source','video','audio') and a.get('src'): self.links.append(a['src'])
        if tag=='img': self.images.append(a)
        if tag=='link' and a.get('href'):
            self.links.append(a['href']); self.linktags.append(a)
        if tag=='meta': self.meta.append(a)
        if tag=='h1': self._h1=True
        if tag=='fieldset': self.fieldsets += 1
        if tag=='input' and a.get('type','').lower()=='radio': self.radio += 1
    def handle_endtag(self, tag):
        if tag=='h1': self._h1=False
    def handle_data(self, data):
        if self._h1 and data.strip(): self.h1.append(data.strip())

def parse_html(path: Path) -> tuple[HTMLInfo,str]:
    text=path.read_text(encoding='utf-8', errors='ignore')
    p=HTMLInfo(); p.feed(text)
    return p,text

def resolve_local(base: Path, value: str) -> Path | None:
    value=value.strip()
    if not value or value.startswith(('#','mailto:','tel:','javascript:','data:')):
        return None
    parts=urlsplit(value)
    if parts.scheme or parts.netloc:
        return None
    raw=unquote(parts.path)
    if not raw: return None
    if raw.startswith('/'):
        target=ROOT/raw.lstrip('/')
    else:
        target=(base.parent/raw).resolve()
    try:
        target.relative_to(ROOT.resolve())
    except ValueError:
        return None
    if target.is_dir(): target=target/'index.html'
    return target

def bib_count(path: Path) -> int:
    if not path.exists(): return 0
    txt=path.read_text(encoding='utf-8',errors='ignore')
    return len(re.findall(r'<li\b', txt, flags=re.I))

def aut_title(d: Path) -> str:
    p,_=parse_html(d/'index.html')
    return ' '.join(p.h1).strip() or d.name

def main() -> int:
    aut_dirs=sorted([p for p in ROOT.glob('AUT-[0-9][0-9][0-9]') if p.is_dir()])
    loc_dirs=sorted([p for p in (ROOT/'locations').glob('LOC-*') if p.is_dir()])
    htmls=[p for p in ROOT.rglob('*.html') if not ({'historico','_site'} & set(p.relative_to(ROOT).parts))]
    all_files=[p for p in ROOT.rglob('*') if p.is_file() and not ({'_site'} & set(p.relative_to(ROOT).parts))]

    broken=[]; no_alt=[]; no_viewport=[]; no_desc=[]; no_og=[]; no_canonical=[]; no_favicon=[]
    for html in htmls:
        p,txt=parse_html(html)
        for val in p.links:
            target=resolve_local(html,val)
            if target is not None and not target.exists():
                broken.append((html.relative_to(ROOT).as_posix(), val))
        for img in p.images:
            if 'alt' not in img: no_alt.append(html.relative_to(ROOT).as_posix())
        metas=p.meta
        if not any(m.get('name','').lower()=='viewport' for m in metas): no_viewport.append(html.relative_to(ROOT).as_posix())
        if not any(m.get('name','').lower()=='description' and m.get('content','').strip() for m in metas): no_desc.append(html.relative_to(ROOT).as_posix())
        if not any(m.get('property','').lower().startswith('og:') for m in metas): no_og.append(html.relative_to(ROOT).as_posix())
        if not any(l.get('rel','').lower()=='canonical' for l in p.linktags): no_canonical.append(html.relative_to(ROOT).as_posix())
        if not any('icon' in l.get('rel','').lower() for l in p.linktags): no_favicon.append(html.relative_to(ROOT).as_posix())

    matrix=[]
    for d in aut_dirs:
        code=d.name
        quiz=d/'quiz.html'; qp,qtext=parse_html(quiz) if quiz.exists() else (HTMLInfo(),'')
        missing=[f for f in STANDARD_AUT_PAGES if not (d/f).exists()]
        infogs=list((d/'assets').glob('*infografia*')) if (d/'assets').exists() else []
        videos=[]
        if (d/'assets').exists():
            videos=[p for p in (d/'assets').rglob('*') if p.suffix.lower() in {'.mp4','.webm','.mov','.m4v'}]
        matrix.append({
            'code':code,
            'title':aut_title(d),
            'archived':code in EXPECTED_ARCHIVED,
            'pages_complete':not missing,
            'missing_pages':missing,
            'quiz_fieldsets':qp.fieldsets,
            'quiz_radios':qp.radio,
            'quiz_final':qp.fieldsets==6 and qp.radio==24 and 'borrador' not in qtext.lower(),
            'bibliography_items':bib_count(d/'bibliografia.html'),
            'infographic_assets':len(infogs),
            'video_assets':len(videos),
        })

    active=[m for m in matrix if not m['archived']]
    # ELM count from structure rows is more reliable than folder count.
    structure=(ROOT/'estructura.html').read_text(encoding='utf-8',errors='ignore') if (ROOT/'estructura.html').exists() else ''
    elm_codes=set(re.findall(r'ELM-\d{2}\.\d{2}', structure))

    report={
        'aut_total_dirs':len(aut_dirs),
        'aut_active':len(active),
        'aut_archived':len(matrix)-len(active),
        'loc_count':len(loc_dirs),
        'elm_unique_in_structure':len(elm_codes),
        'html_count':len(htmls),
        'file_count':len(all_files),
        'broken_local_links':len(broken),
        'images_without_alt_pages':len(set(no_alt)),
        'pages_without_viewport':len(set(no_viewport)),
        'pages_without_meta_description':len(set(no_desc)),
        'pages_without_open_graph':len(set(no_og)),
        'pages_without_canonical':len(set(no_canonical)),
        'pages_without_favicon':len(set(no_favicon)),
        'quiz_pending':[m['code'] for m in active if not m['quiz_final']],
        'bibliography_under_4':[m['code'] for m in active if m['bibliography_items']<4],
        'video_missing':[m['code'] for m in active if m['video_assets']==0],
        'matrix':matrix,
        'broken_examples':broken[:30],
    }

    out=ROOT/'docs'/'validation-report.json'
    out.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')

    print(json.dumps({k:v for k,v in report.items() if k not in {'matrix','broken_examples'}},ensure_ascii=False,indent=2))
    hard_fail = (
        len(active)!=EXPECTED_ACTIVE_AUT or len(matrix)-len(active)!=0 or len(loc_dirs)!=EXPECTED_LOC or
        len(elm_codes)!=EXPECTED_ELM or len(broken)>0
    )
    if hard_fail:
        print('VALIDATION: FAIL', file=sys.stderr)
        return 1
    print('VALIDATION: PASS (estructura y enlaces locales). Los pendientes editoriales se informan sin bloquear.')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
