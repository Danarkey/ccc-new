"""
Build the Cairns Convention Centre static site.

  python3 _build/build.py            # writes every page, components.html and manifest.js
  python3 _build/measure.py          # optional: screenshots + component positions for the canvas

Page content lives in _build/pages_*.py. Components live in _build/ccc.py.
"""
import os, re, json, sys, importlib, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ccc
import photos  # noqa: F401  (alt text)

MODULES = ['pages_home', 'pages_plan', 'pages_visit', 'pages_whatson', 'pages_about', 'pages_news', 'pages_contact', 'pages_system']
SECTIONS = [('home', 'Home'), ('plan', 'Plan'), ('visit', 'Visit'), ('whats-on', "What's On"), ('about', 'About'), ('news-media', 'News & Media'), ('contact', 'Contact'), ('utility', 'Utility')]

def load_pages():
    pages = []
    for m in MODULES:
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name == m: continue
            raise
        pages.extend(mod.pages() if callable(getattr(mod, 'pages', None)) else mod.PAGES)
    return pages

import hashlib
_VER = {}
def ver(path):
    """Short content hash for cache-busting asset URLs (path relative to docs/)."""
    if path not in _VER:
        with open(os.path.join(ROOT, *path.split('/')), 'rb') as f:
            _VER[path] = hashlib.md5(f.read()).hexdigest()[:8]
    return path + '?v=' + _VER[path]

def rel(from_path, to_path):
    d = os.path.dirname(from_path)
    r = os.path.relpath(to_path, d or '.')
    return r.replace(os.sep, '/')

def render(p, by_id):
    head_section = p['section'] if p['section'] not in ('home', 'utility') else None
    crumbs = p.get('crumbs')
    body = ''.join(p['body'])
    bc = ccc.breadcrumb(crumbs) if crumbs else ''
    # Breadcrumb over a photo hero: white, laid over the top of the hero, hero runs up to the nav
    first = body.lstrip()
    if bc and (first.startswith('<section class="c-hero-layered') or first.startswith('<section class="c-hero-immersive') or first.startswith('<section class="c-hero c-hero--full') or first.startswith(('<div class="cx">\n<section class="shero"', '<div class="sx">\n<section class="ah"', '<div class="sx">\n<section class="fz"'))):
        bc = bc.replace('class="c-breadcrumb"', 'class="c-breadcrumb c-breadcrumb--overlay c-breadcrumb--overlay-full"', 1)
    elif bc and first.startswith('<section class="c-hero'):
        bc = bc.replace('class="c-breadcrumb"', 'class="c-breadcrumb c-breadcrumb--overlay"', 1)
    desc = p.get('desc') or f"{p['title']} at the Cairns Convention Centre, Tropical North Queensland."
    html = f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{p['title'] if p['id'] == 'home' else p['title'] + ' | Cairns Convention Centre'}</title>
<meta name="description" content="{ccc.attr(desc)}">
<link rel="stylesheet" href="{{{{root}}}}{ver('assets/css/tokens.css')}">
<link rel="stylesheet" href="{{{{root}}}}{ver('assets/css/components.css')}">
{''.join(f'<link rel="stylesheet" href="{{{{root}}}}{ver('assets/css/' + c)}">' for c in p.get('css', []))}
</head>
<body class="page-{ccc.slug(p['id']) or 'home'}" data-page="{p['id']}" data-mockup="{p.get('mockup') or ''}">
<a class="skip-link" href="#main">Skip to content</a>
{ccc.header(head_section)}
<main id="main">
{bc}
{body}
</main>
{ccc.footer() if not p.get('no_footer') else ''}
<script src="{{{{root}}}}{ver('assets/js/site.js')}" defer></script>
{''.join(f'<script src="{{{{root}}}}{ver('assets/js/' + j)}" defer></script>' for j in p.get('js', []))}
</body>
</html>
'''
    # number each component instance so the canvas can find it
    n = [0]
    def num(m):
        n[0] += 1
        return f'{m.group(0)} data-cid="{n[0]}"'
    html = re.sub(r'data-component="[^"]+"', num, html)
    # links
    def fix(m):
        target = m.group(1)
        anchor = ''
        if '#' in target:
            target, anchor = target.split('#', 1)
            anchor = '#' + anchor
        if target == 'canvas':
            return 'href="' + rel(p['path'], 'canvas.html') + anchor + '"'
        if target in by_id:
            return 'href="' + rel(p['path'], by_id[target]['path']) + anchor + '"'
        return 'href="#' + (anchor[1:] if anchor else '') + '"' if anchor else 'href="#"'
    html = re.sub(r'href="@([^"]*)"', fix, html)
    root = rel(p['path'], 'x')[:-1]
    html = html.replace('{{root}}', root)
    return html

def components_of(html):
    out = []
    for m in re.finditer(r'<[a-z]+\b[^>]*\bdata-component="[^"]+"[^>]*>', html):
        tag = m.group(0)
        g = lambda a: (re.search(a + r'="([^"]*)"', tag) or [None, ''])[1]
        out.append({'c': g('data-component'), 'v': g('data-variant'), 'cid': int(g('data-cid') or 0), 'id': g(' id')})
    return out

def parse_tokens():
    css = open(os.path.join(ROOT, 'assets', 'css', 'tokens.css')).read()
    blocks = re.split(r'@media \(max-width: (\d+)px\)', css)
    root = blocks[0]
    over = {}
    for i in range(1, len(blocks), 2):
        for m in re.finditer(r'--([a-z0-9-]+):\s*([^;]+);', blocks[i + 1]): over.setdefault(m.group(1), {})[blocks[i]] = m.group(2).strip()
    colors, typ, lay = [], [], []
    for m in re.finditer(r'--([a-z0-9-]+):\s*([^;]+);[ \t]*(?:/\*\s*(.*?)\s*\*/)?', root):
        name, val, note = m.group(1), m.group(2).strip(), (m.group(3) or '')
        if name.startswith('e-global-color-'):
            label, _, rest = note.partition(':')
            colors.append({'name': name, 'value': val, 'label': label.strip() or name, 'note': rest.strip()})
        elif name.startswith('ccc-fs-') or name.startswith('ccc-lh-'):
            typ.append({'name': name, 'd': val, 't': over.get(name, {}).get('1024', ''), 'm': over.get(name, {}).get('767', '')})
        elif name.startswith('ccc-'):
            lay.append({'name': name, 'd': val[:60], 't': over.get(name, {}).get('1024', ''), 'm': over.get(name, {}).get('767', ''), 'note': note})
    return {'colors': colors, 'type': typ, 'layout': lay}

def heading_stops(html):
    """Headings match the homepage hero: a closing full stop (or ? / !) sits outside the aqua highlight, in the heading colour."""
    import re
    # Hero headings (h1) are the exception: their closing full stop stays in the aqua highlight.
    fix = lambda m: re.sub(r'([.!?])(</(?:em|span)>)', lambda s: s.group(2) + s.group(1), m.group(0))
    fix_h1 = lambda m: re.sub(r'([!?])(</(?:em|span)>)', lambda s: s.group(2) + s.group(1), m.group(0))
    html = re.sub(r'<h1[^>]*>.*?</h1>', fix_h1, html, flags=re.S)
    html = re.sub(r'<h[2-6][^>]*>.*?</h[2-6]>', lambda m: fix_h1(m) if 'keep-stop' in m.group(0)[:40] else fix(m), html, flags=re.S)
    return add_stops(html)

def add_stops(html):
    """Full stops on headings:
    - Hero headings (h1) always end in a full stop, inside the closing aqua highlight. Hero titles with no highlight
      (event, case study and room names) are left as written.
    - Every other heading (h2 to h6) has no closing full stop, unless it is a stylistic run of short sentences,
      e.g. 'Exceptional events. Seamless technology.' Question and exclamation marks are kept."""
    import re
    def plain(s): return re.sub(r'<[^>]+>', ' ', s).replace('&#46;', '.').replace('&nbsp;', ' ')
    def h1(m):
        open_, inner = m.group(1), m.group(2)
        txt = plain(inner).strip()
        if not txt or re.search(r'[.?!:]$', txt) or not re.search(r'</(em|span)>\s*$', inner): return m.group(0)
        return open_ + re.sub(r'(</(?:em|span)>)\s*$', r'.\1', inner) + '</h1>'
    def other(m):
        open_, inner, close = m.group(1), m.group(3), m.group(4)
        txt = re.sub(r'\s+', ' ', plain(inner)).strip()
        if 'keep-stop' in open_: return m.group(0)                    # hero-like frames keep their stop
        if not re.search(r'[^.]\.$', txt): return m.group(0)            # no single closing full stop
        if re.search(r'[.?!] \S', txt[:-1]): return m.group(0)          # stylistic: more than one sentence
        new = re.sub(r'(?:\.|&#46;)((?:\s*</[a-z]+>)*\s*)$', r'\1', inner, count=1)
        return open_ + new + close
    html = re.sub(r'(<h1[^>]*>)(.*?)</h1>', h1, html, flags=re.S)
    return re.sub(r'(<h([2-6])[^>]*>)(.*?)(</h\2>)', other, html, flags=re.S)

def write_component_map(manifest, used):
    """COMPONENTS.md: the Elementor mapping for every component, with where it is used."""
    where = {}
    for p in manifest['pages']:
        for c in p['components']:
            where.setdefault(c['c'], [])
            t = re.sub(r'<[^>]+>', '', p['title']).replace('&amp;', '&')
            if t not in where[c['c']]: where[c['c']].append(t)
    lines = ['# Component map for the Elementor build', '',
             'Generated by `_build/build.py`. One row per component in `assets/css/components.css`.',
             'The class goes in the Elementor container\'s *CSS Classes* field. See `components.html` for every component live.', '',
             '| # | Component | Class | Elementor | Pages | Notes |', '|---|---|---|---|---|---|']
    for i, (k, (name, el, notes)) in enumerate(ccc.COMPONENTS.items(), 1):
        pages = where.get(k, [])
        lines.append(f'| {i} | {name} | `.c-{k}` | {el} | {len(pages)} | {notes} |')
    lines += ['', '## Templates (one layout, many entries)', '']
    for p in manifest['pages']:
        if p['template']:
            t = re.sub(r'<[^>]+>', '', p['title']).replace('&amp;', '&')
            lines.append(f"- **{p['template']}**: sample page `{p['path']}` ({t})")
    with open(os.path.join(ROOT, 'COMPONENTS.md'), 'w') as f:
        f.write('\n'.join(lines) + '\n')

def main():
    pages = load_pages()
    by_id = {p['id']: p for p in pages}
    for p in pages:
        ccc.NAV_LABELS[p['id']] = p.get('nav', p['title'])
    manifest = {'built': datetime.datetime.now().strftime('%d %b %Y %H:%M'), 'sections': SECTIONS, 'pages': [], 'components': {}}
    for p in pages:
        html = heading_stops(render(p, by_id))
        out = os.path.join(ROOT, p['path'])
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, 'w', encoding='utf-8') as f:
            f.write(html)
        comps = components_of(html)
        manifest['pages'].append({
            'id': p['id'], 'title': p.get('nav', p['title']), 'path': p['path'], 'section': p['section'],
            'group': p.get('group', ''), 'mockup': p.get('mockup') or '', 'template': p.get('template') or '',
            'elementor': p.get('elementor', 'Page'), 'status': p.get('status', 'Built'), 'components': comps,
        })
    manifest['tokens'] = parse_tokens()
    for k, (name, el, notes) in ccc.COMPONENTS.items():
        manifest['components'][k] = {'name': name, 'elementor': el, 'notes': notes}
    # keep any measurements from a previous measure.py run
    mpath = os.path.join(ROOT, 'assets', 'canvas', 'measure.json')
    if os.path.exists(mpath):
        with open(mpath) as f: manifest['measure'] = json.load(f)
    os.makedirs(os.path.join(ROOT, 'assets', 'canvas'), exist_ok=True)
    with open(os.path.join(ROOT, 'assets', 'canvas', 'manifest.js'), 'w') as f:
        f.write('window.CCC_MANIFEST = ' + json.dumps(manifest, indent=1) + ';\n')
    # usage report
    used = {}
    for p in manifest['pages']:
        for c in p['components']: used[c['c']] = used.get(c['c'], 0) + 1
    unused = [k for k in ccc.COMPONENTS if k not in used]
    write_component_map(manifest, used)
    print(f'{len(pages)} pages written. Components used: {len(used)}. Unused: {unused}')

if __name__ == '__main__':
    main()
