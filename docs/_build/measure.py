"""
Optional: capture page thumbnails and component positions for canvas.html.

Needs Python Playwright (pip install playwright && playwright install chromium) and the
site served locally:  python3 -m http.server 8765  (run from the site folder)

  python3 _build/measure.py            # all pages
  python3 _build/measure.py home plan  # only these page ids

Writes assets/canvas/measure.json and thumbnails in assets/canvas/thumbs, comp and mock.
Then run build.py again so manifest.js picks the measurements up.
The canvas still works without this step: it falls back to live page frames.
"""
import os, sys, json, asyncio, re
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
BASE = os.environ.get('CCC_BASE', 'http://localhost:8765/')
OUT = os.path.join(ROOT, 'assets', 'canvas')
MOCKS = os.environ.get('CCC_MOCKUPS') or next((d for d in (os.path.join(ROOT, 'mockups'), os.path.join(os.path.dirname(ROOT), 'mockups')) if os.path.isdir(d)), os.path.join(ROOT, 'mockups'))
DEVICES = {'d': (1440, 0.30), 'x': (1086, 0.40), 't': (1024, 0.42), 'm': (390, 0.60)}

JS_BOXES = """() => {
  const all = [...document.querySelectorAll('[data-component]')];
  const top = all.filter(el => !el.parentElement.closest('[data-component]'));
  return { h: Math.ceil(document.documentElement.scrollHeight), boxes: top.map(el => { const r = el.getBoundingClientRect();
    return { cid: +el.dataset.cid, c: el.dataset.component, y: Math.round(r.top + scrollY), h: Math.round(r.height) }; }).filter(b => b.h > 0) };
}"""
JS_SG = """() => {
  const out = {}; const kids = [...document.querySelector('main').children];
  let cur = null, box = null;
  const add = (el) => { const r = el.getBoundingClientRect(); if (!r.height) return; const y = r.top + scrollY;
    box = box ? { y: Math.min(box.y, y), b: Math.max(box.b, y + r.height) } : { y, b: y + r.height }; };
  const flush = () => { if (cur && box) out[cur] = { y: Math.round(box.y), h: Math.round(box.b - box.y) }; box = null; };
  for (const el of kids) { if (el.classList.contains('sg-head')) { flush(); cur = el.dataset.sg; continue; } if (cur) add(el); }
  flush();
  const glob = { header: '.c-header', ack: '.c-ack', partners: '.c-partners', footer: '.c-footer' };
  for (const k in glob) { const el = document.querySelector(glob[k]); if (el) { const r = el.getBoundingClientRect(); out[k] = { y: Math.round(r.top + scrollY), h: Math.round(r.height) }; } }
  return out;
}"""
SCROLL = """async () => { const h = document.documentElement.scrollHeight; for (let y = 0; y < h; y += 700) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 90)); } window.scrollTo(0, 0); await document.fonts.ready; }"""

def load_manifest():
    with open(os.path.join(OUT, 'manifest.js')) as f:
        txt = f.read()
    return json.loads(txt[txt.index('{'):txt.rindex('}') + 1])

def thumb(png, out, scale):
    im = Image.open(png).convert('RGB')
    w, h = im.size
    im = im.resize((max(1, int(w * scale)), max(1, int(h * scale))), Image.LANCZOS)
    im.save(out, quality=62, optimize=True, progressive=True)

async def run(only):
    from playwright.async_api import async_playwright
    man = load_manifest()
    mpath = os.path.join(OUT, 'measure.json')
    meas = json.load(open(mpath)) if os.path.exists(mpath) else {}
    meas.setdefault('pages', {}); meas.setdefault('comps', {}); meas.setdefault('mock', {})
    for d in ('thumbs', 'comp', 'mock'):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    tmp = os.path.join(OUT, '_tmp.png')
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for key, (w, sc) in DEVICES.items():
            pg = await b.new_page(viewport={'width': w, 'height': 900})
            for page in man['pages']:
                if only and page['id'] not in only: continue
                await pg.goto(BASE + page['path'], wait_until='load')
                await pg.evaluate(SCROLL)
                await pg.wait_for_timeout(250)
                data = await pg.evaluate(JS_BOXES)
                await pg.screenshot(path=tmp, full_page=True)
                slug = re.sub(r'[^a-z0-9]+', '-', page['id']) or 'home'
                thumb(tmp, os.path.join(OUT, 'thumbs', f'{slug}-{key}.jpg'), sc)
                meas['pages'].setdefault(page['id'], {})[key] = data
                if page['id'] == 'components' and key in ('d', 'm'):
                    sg = await pg.evaluate(JS_SG)
                    full = Image.open(tmp).convert('RGB')
                    for ck, box in sg.items():
                        crop = full.crop((0, box['y'], w, min(full.size[1], box['y'] + box['h'])))
                        s2 = 0.5 if key == 'd' else 0.8
                        crop = crop.resize((int(crop.size[0] * s2), max(1, int(crop.size[1] * s2))), Image.LANCZOS)
                        crop.save(os.path.join(OUT, 'comp', f'{ck}-{key}.jpg'), quality=70, optimize=True)
                        meas['comps'].setdefault(ck, {})[key] = {'w': w, 'h': box['h'], 'y': box['y']}
                print(key, page['id'], data['h'], flush=True)
            await pg.close()
        await b.close()
    if os.path.exists(tmp): os.remove(tmp)
    # mockup thumbnails
    for page in man['pages']:
        m = page.get('mockup')
        src = os.path.join(MOCKS, m + '.png') if m else None
        if not src or not os.path.exists(src): continue
        im = Image.open(src).convert('RGB')
        meas['mock'][m] = list(im.size)
        im.resize((int(im.size[0] * 0.4), int(im.size[1] * 0.4)), Image.LANCZOS).save(os.path.join(OUT, 'mock', m + '.jpg'), quality=64, optimize=True, progressive=True)
    with open(mpath, 'w') as f:
        json.dump(meas, f)
    print('measure.json written')

if __name__ == '__main__':
    asyncio.run(run(set(sys.argv[1:])))
