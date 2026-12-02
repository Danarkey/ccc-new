/* Website canvas for the Cairns Convention Centre build.
   Reads window.CCC_MANIFEST (assets/canvas/manifest.js, written by _build/build.py).
   Thumbnails and component positions come from _build/measure.py; without them the
   canvas falls back to live page frames when you zoom in. */
(function () {
  'use strict';
  var M = window.CCC_MANIFEST || { pages: [], components: {}, sections: [] };
  var MEAS = M.measure || { pages: {}, comps: {}, mock: {} };
  var DEV = { d: { w: 1440, est: 6200 }, x: { w: 1086, est: 6000 }, t: { w: 1024, est: 7000 }, m: { w: 390, est: 14000 } };
  var THUMB_W = { d: 432, x: 434, t: 430, m: 234 };
  var GAP = 160, SIDE_GAP = 60, ROW_GAP = 560, MAX_LIVE = 6;
  var MOCK_FULL = window.CCC_MOCK_FULL || function (m) { return 'mockups/' + m + '.png'; };
  var SITE_HOME = window.CCC_HOME || 'index.html';
  var S = { tab: 'site', device: 'd', mode: 'build', outlines: false, z: 0.05, x: 40, y: 80, sel: null, selCid: null, selComp: null, opacity: 0.5, diff: false, query: '' };

  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var world = $('#cv-world'), stage = $('#cv-stage'), tree = $('#cv-tree'), ins = $('#cv-inspector');
  var pagesById = {}; M.pages.forEach(function (p) { pagesById[p.id] = p; });
  var boards = [], bounds = { x: 0, y: 0, w: 1000, h: 1000 }, live = [];
  var compKeys = Object.keys(M.components);
  var usage = {}; M.pages.forEach(function (p) { p.components.forEach(function (c) { usage[c.c] = usage[c.c] || {}; usage[c.c][p.id] = (usage[c.c][p.id] || 0) + 1; }); });

  function slug(id) { return id.replace(/[^a-z0-9]+/g, '-') || 'home'; }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function plain(s) { var d = document.createElement('div'); d.innerHTML = s || ''; return d.textContent; }
  function compName(k) { return (M.components[k] || {}).name || k; }
  function measured(p, dev) { var m = MEAS.pages[p.id]; return m && m[dev]; }
  function pageH(p, dev) { var m = measured(p, dev); return (m && m.h) || DEV[dev].est; }
  function mockH(p, w) { var s = MEAS.mock[p.mockup]; return s ? Math.round(s[1] * w / s[0]) : null; }
  function mockVersion(p) { var m = /_v(\d+)$/.exec(p.mockup || ''); return m ? 'v' + m[1] : ''; }
  function toast(msg) { var t = $('#cv-toast'); t.textContent = msg; t.hidden = false; clearTimeout(toast.t); toast.t = setTimeout(function () { t.hidden = true; }, 2600); }

  /* ---------------- Layout ---------------- */
  function groupsOf() {
    var order = [], map = {};
    M.pages.forEach(function (p) {
      var g = plain(p.group) || p.section;
      if (!map[g]) { map[g] = []; order.push(g); }
      map[g].push(p);
    });
    return order.map(function (g) { return { name: g, pages: map[g] }; });
  }

  function layout() {
    world.innerHTML = ''; boards = []; live = [];
    if (S.tab === 'components') layoutComponents(); else layoutSite();
    var minX = Infinity, minY = Infinity, maxX = -Infinity, maxY = -Infinity;
    boards.forEach(function (b) { minX = Math.min(minX, b.x); minY = Math.min(minY, b.y); maxX = Math.max(maxX, b.x + b.w); maxY = Math.max(maxY, b.y + b.h); });
    bounds = boards.length ? { x: minX, y: minY - 400, w: maxX - minX, h: maxY - minY + 400 } : { x: 0, y: 0, w: 1000, h: 1000 };
    refreshBoxes(); markSelection(); applyFilter(); scheduleLOD();
  }

  function rowLabel(text, sub, x, y, cls) {
    var l = document.createElement('div');
    l.className = cls || 'cv-row-label';
    l.style.left = x + 'px'; l.style.top = y + 'px';
    l.innerHTML = esc(text) + (sub ? '<small>' + esc(sub) + '</small>' : '');
    world.appendChild(l);
  }

  function layoutSite() {
    var dev = S.device, w = DEV[dev].w;
    // One block per site section (like the A3 exports), sub-groups inside it; blocks are shelf-packed.
    var secName = {}; (M.sections || []).forEach(function (s2) { secName[s2[0]] = s2[1]; });
    var bySec = {}, secOrder = [];
    M.pages.forEach(function (p) { if (p.id === 'components') return; if (!bySec[p.section]) { bySec[p.section] = []; secOrder.push(p.section); } bySec[p.section].push(p); });
    var blocks = secOrder.map(function (sec) {
      var items = [], x = 0, h = 0, lastG = null;
      bySec[sec].forEach(function (p) {
        var g = plain(p.group) || '';
        var bh = pageH(p, dev), mh = p.mockup ? (mockH(p, w) || bh) : 0;
        var mode = (S.mode !== 'build' && !p.mockup) ? 'build' : S.mode;
        var bw = mode === 'side' ? w * 2 + SIDE_GAP : w;
        var ph = mode === 'mock' ? mh : mode === 'side' ? Math.max(bh, mh) : bh;
        if (lastG !== null && g !== lastG) x += GAP * 2;
        items.push({ p: p, dx: x, w: bw, h: ph, bh: bh, mh: mh, mode: mode, sub: g !== lastG && g !== (secName[sec] || '') && g !== plain(secName[sec] || '') ? g : null });
        lastG = g; x += bw + GAP; h = Math.max(h, ph);
      });
      return { name: plain(secName[sec] || sec), count: bySec[sec].length, items: items, w: x - GAP, h: h };
    });
    var area = 0; blocks.forEach(function (b) { area += (b.w + GAP * 10) * (b.h + ROW_GAP); });
    var aspect = Math.max(1, stage.clientWidth / Math.max(1, stage.clientHeight));
    var maxW = Math.sqrt(area * aspect);
    var widest = 0, narrowest = Infinity;
    blocks.forEach(function (b) { widest = Math.max(widest, b.w); narrowest = Math.min(narrowest, b.w); });
    maxW = Math.max(maxW, widest + narrowest + GAP * 10);
    var x = 0, y = 0, shelfH = 0;
    blocks.forEach(function (bl) {
      if (x > 0 && x + bl.w > maxW) { x = 0; y += shelfH + ROW_GAP * 3; shelfH = 0; }
      rowLabel(bl.name, bl.count + (bl.count === 1 ? ' page' : ' pages'), x, y, 'cv-row-label');
      bl.items.forEach(function (it) {
        if (it.sub) rowLabel(it.sub, '', x + it.dx, y, 'cv-row-label cv-row-label--sub');
        var b = { kind: 'page', id: it.p.id, page: it.p, x: x + it.dx, y: y, w: it.w, h: it.h, fw: w, bh: it.bh, mh: it.mh, mode: it.mode };
        makePageBoard(b); boards.push(b);
      });
      x += bl.w + GAP * 10; shelfH = Math.max(shelfH, bl.h);
    });
  }

  function makePageBoard(b) {
    var p = b.page, dev = S.device, el = document.createElement('div');
    el.className = 'cv-ab'; el.dataset.id = p.id;
    el.style.cssText = 'left:' + b.x + 'px;top:' + b.y + 'px;width:' + b.w + 'px;height:' + b.h + 'px;--w:' + b.w;
    var meta = [mockVersion(p), plain(p.elementor || '')].filter(Boolean).join(' · ');
    el.innerHTML = '<div class="cv-ab__label"><b>' + esc(plain(p.title)) + '</b>' + (p.template ? '<em>Template</em>' : '') + '<i>' + esc(meta) + '</i></div>';
    b.el = el; b.frames = {};
    if (b.mode !== 'mock') {
      var f = frame('build', 0, b.fw, b.bh);
      var m = measured(p, dev);
      if (m) { var im = document.createElement('img'); im.src = 'assets/canvas/thumbs/' + slug(p.id) + '-' + dev + '.jpg'; im.alt = ''; im.loading = 'lazy'; im.decoding = 'async'; f.appendChild(im); b.hasThumb = true; }
      else f.insertAdjacentHTML('beforeend', '<div class="cv-frame__empty">Zoom in to load the live page</div>');
      var bx = document.createElement('div'); bx.className = 'cv-boxes'; bx.style.width = b.fw + 'px'; bx.style.height = b.bh + 'px'; f.appendChild(bx);
      b.frames.build = f; b.boxes = bx; el.appendChild(f);
    }
    if (b.mode !== 'build' && p.mockup) {
      var left = b.mode === 'side' ? b.fw + SIDE_GAP : 0;
      var mf = frame(b.mode === 'overlay' ? 'mock cv-frame--overlay' : 'mock', left, b.fw, b.mode === 'overlay' ? b.bh : b.mh);
      var mi = document.createElement('img'); mi.alt = ''; mi.loading = 'lazy'; mi.decoding = 'async';
      mi.src = MEAS.mock[p.mockup] ? 'assets/canvas/mock/' + p.mockup + '.jpg' : MOCK_FULL(p.mockup);
      mi.dataset.full = MOCK_FULL(p.mockup);
      if (!MEAS.mock[p.mockup]) mi.dataset.isFull = '1';
      mi.dataset.thumb = MEAS.mock[p.mockup] ? 'assets/canvas/mock/' + p.mockup + '.jpg' : '';
      mi.onerror = function () {
        if (!mi.dataset.isFull) { mi.dataset.isFull = '1'; mi.src = mi.dataset.full; return; }
        mi.dataset.full = '';
        if (mi.dataset.thumb) mi.src = mi.dataset.thumb; else mf.insertAdjacentHTML('beforeend', '<div class="cv-frame__empty">Mockup not found. The full-size PNGs live in the mockups folder inside this site.</div>');
      };
      mf.appendChild(mi);
      if (b.mode === 'overlay') { mf.style.opacity = S.opacity; mf.style.mixBlendMode = S.diff ? 'difference' : 'normal'; }
      b.frames.mock = mf; el.appendChild(mf);
    }
    world.appendChild(el);
  }

  function frame(kind, left, w, h) {
    var f = document.createElement('div');
    f.className = 'cv-frame cv-frame--' + kind;
    f.style.cssText = 'left:' + left + 'px;width:' + w + 'px;height:' + h + 'px';
    return f;
  }

  function layoutComponents() {
    var mob = S.device === 'm', dk = mob ? 'm' : 'd', w = DEV[dk].w, cols = mob ? 6 : 3;
    var x = 0, y = 0, rowH = 0, i = 0;
    rowLabel('Component library', compKeys.length + ' components · ' + (mob ? 'mobile 390' : 'desktop 1440'), 0, 0);
    compKeys.forEach(function (k, n) {
      var cm = MEAS.comps[k] && MEAS.comps[k][dk];
      var h = cm ? Math.max(40, cm.h) : 600;
      var b = { kind: 'comp', id: 'comp:' + k, comp: k, x: x, y: y, w: w, h: h, fw: w, bh: h };
      var el = document.createElement('div');
      el.className = 'cv-ab'; el.dataset.id = b.id;
      el.style.cssText = 'left:' + x + 'px;top:' + y + 'px;width:' + w + 'px;height:' + h + 'px;--w:' + w;
      var used = Object.keys(usage[k] || {}).length;
      el.innerHTML = '<div class="cv-ab__label"><b>' + String(n + 1).padStart(2, '0') + ' ' + esc(compName(k)) + '</b><i>.c-' + esc(k) + ' · ' + used + (used === 1 ? ' page' : ' pages') + '</i></div>';
      var f = frame('build', 0, w, h);
      if (cm) { var im = document.createElement('img'); im.src = 'assets/canvas/comp/' + k + '-' + dk + '.jpg'; im.alt = ''; im.loading = 'lazy'; f.appendChild(im); }
      else f.insertAdjacentHTML('beforeend', '<div class="cv-frame__empty" style="font-size:28px">' + esc(compName(k)) + '<br>Open the component library to see it live</div>');
      el.appendChild(f); b.el = el; b.frames = { build: f }; world.appendChild(el);
      boards.push(b);
      rowH = Math.max(rowH, h); i++;
      if (i % cols === 0) { x = 0; y += rowH + 320; rowH = 0; } else x += w + GAP;
    });
  }

  /* ---------------- View transform ---------------- */
  function apply() {
    world.style.transform = 'translate(' + S.x + 'px,' + S.y + 'px) scale(' + S.z + ')';
    world.style.setProperty('--z', S.z);
    world.style.setProperty('--inv', 1 / S.z);
    var k = Math.min(22, Math.max(10, 520 * S.z)) / 22;
    world.style.setProperty('--lab', k / S.z);
    $('#cv-zoom-label').textContent = (S.z < 0.1 ? (S.z * 100).toFixed(1) : Math.round(S.z * 100)) + '%';
    world.classList.toggle('is-far', S.z < 0.035);
    scheduleLOD();
  }
  function clampZ(z) { return Math.min(2, Math.max(0.01, z)); }
  function zoomAt(f, cx, cy) {
    var nz = clampZ(S.z * f);
    S.x = cx - (cx - S.x) * (nz / S.z); S.y = cy - (cy - S.y) * (nz / S.z); S.z = nz; apply();
  }
  var anim = null;
  function animateTo(t) {
    cancelAnimationFrame(anim);
    var from = { x: S.x, y: S.y, z: S.z }, start = performance.now(), dur = 320;
    (function step(now) {
      var k = Math.min(1, (now - start) / dur), e = 1 - Math.pow(1 - k, 3);
      S.x = from.x + (t.x - from.x) * e; S.y = from.y + (t.y - from.y) * e; S.z = from.z + (t.z - from.z) * e; apply();
      if (k < 1) anim = requestAnimationFrame(step);
    })(start);
  }
  function fitAll(instant) {
    var vw = stage.clientWidth, vh = stage.clientHeight, pad = 60;
    var z = clampZ(Math.min((vw - pad * 2) / bounds.w, (vh - pad * 2) / bounds.h));
    var t = { z: z, x: (vw - bounds.w * z) / 2 - bounds.x * z, y: pad - bounds.y * z };
    if (instant) { S.x = t.x; S.y = t.y; S.z = t.z; apply(); } else animateTo(t);
  }
  function boardOf(id) { for (var i = 0; i < boards.length; i++) if (boards[i].id === id) return boards[i]; return null; }
  function zoomToBoard(b, topY) {
    if (!b) return;
    var vw = stage.clientWidth, z = clampZ(Math.min((vw - 80) / b.w, b.kind === 'comp' ? 1 : 0.9));
    animateTo({ z: z, x: (vw - b.w * z) / 2 - b.x * z, y: 70 - (b.y + (topY || 0)) * z });
  }
  function zoomToCid(p, cid) {
    var b = boardOf(p.id), m = measured(p, S.device), box = null;
    if (m) m.boxes.forEach(function (x) { if (x.cid === cid) box = x; });
    zoomToBoard(b, box ? Math.max(0, box.y - 40) : 0);
  }

  /* ---------------- Level of detail: live frames when zoomed in ---------------- */
  var lodT = null;
  function scheduleLOD() { clearTimeout(lodT); lodT = setTimeout(updateLOD, 140); }
  function visibleRect(b, left, w, h) {
    var sx = (b.x + left) * S.z + S.x, sy = b.y * S.z + S.y, sw = w * S.z, sh = h * S.z;
    var vw = stage.clientWidth, vh = stage.clientHeight;
    if (sx + sw < -200 || sy + sh < -200 || sx > vw + 200 || sy > vh + 200) return null;
    return { sx: sx, sy: sy, sw: sw, sh: sh, d: Math.abs(sx + sw / 2 - vw / 2) + Math.max(0, sy) };
  }
  function updateLOD() {
    var want = [], dev = S.tab === 'components' ? (S.device === 'm' ? 'm' : 'd') : S.device;
    boards.forEach(function (b) {
      var f = b.frames.build;
      if (f) {
        var r = visibleRect(b, 0, b.fw, b.bh);
        var need = r && (r.sw > THUMB_W[dev] * 1.35 || (!b.hasThumb && b.kind === 'page' && r.sw > 140));
        if (b.kind === 'comp' && r && r.sw < 760) need = false;
        if (need) want.push({ b: b, d: r.d });
      }
      var mf = b.frames.mock;
      if (mf) {
        var mr = visibleRect(b, b.mode === 'side' ? b.fw + SIDE_GAP : 0, b.fw, b.mh || b.bh), img = mf.querySelector('img');
        if (mr && mr.sw > 520 && img && img.dataset.full && !img.dataset.isFull) { img.dataset.isFull = '1'; img.src = img.dataset.full; }
      }
    });
    want.sort(function (a, c) { return a.d - c.d; });
    var keep = want.slice(0, b_max()).map(function (x) { return x.b; });
    live = live.filter(function (b) {
      if (keep.indexOf(b) >= 0) return true;
      var ifr = b.frames.build.querySelector('iframe'); if (ifr) ifr.remove();
      return false;
    });
    keep.forEach(function (b) {
      if (live.indexOf(b) >= 0) return;
      var f = b.frames.build, ifr = document.createElement('iframe');
      ifr.title = b.kind === 'page' ? plain(b.page.title) : compName(b.comp);
      ifr.setAttribute('tabindex', '-1');
      if (b.kind === 'page') {
        ifr.src = b.page.path; ifr.style.width = b.fw + 'px'; ifr.style.height = b.bh + 'px';
      } else {
        var cm = MEAS.comps[b.comp] && MEAS.comps[b.comp][dev];
        var cy = (cm && cm.y) || 0;
        ifr.src = 'components.html'; ifr.style.width = b.fw + 'px'; ifr.style.height = (b.bh + cy + 200) + 'px'; ifr.style.top = -cy + 'px';
        if (!cy) return;
      }
      ifr.onload = function () { ifr.classList.add('is-ready'); };
      f.insertBefore(ifr, b.boxes || null);
      live.push(b);
    });
  }
  function b_max() { return MAX_LIVE; }

  /* ---------------- Component outlines ---------------- */
  function refreshBoxes() {
    boards.forEach(function (b) {
      if (!b.boxes) return;
      var p = b.page, m = measured(p, S.device);
      var show = S.outlines || S.selComp || b.id === S.sel;
      b.boxes.innerHTML = '';
      b.boxes.classList.toggle('is-quiet', !S.outlines);
      if (!show || !m) return;
      var html = '';
      m.boxes.forEach(function (x) {
        var cls = 'cv-box' + (S.selComp === x.c ? ' is-match' : '') + (b.id === S.sel && S.selCid === x.cid ? ' is-sel' : '');
        html += '<div class="' + cls + '" data-cid="' + x.cid + '" data-c="' + x.c + '" style="top:' + x.y + 'px;height:' + x.h + 'px"><span>' + esc(compName(x.c)) + '</span></div>';
      });
      b.boxes.innerHTML = html;
    });
  }

  /* ---------------- Selection ---------------- */
  function selectPage(id, cid, zoom) {
    S.sel = id; S.selCid = cid || null; showIns(true); document.body.classList.remove('show-tree');
    markSelection(); refreshBoxes(); renderInspector(); syncHash();
    if (zoom) { var p = pagesById[id]; if (cid) zoomToCid(p, cid); else zoomToBoard(boardOf(id)); }
  }
  function selectComp(k, zoom) {
    S.selComp = k; showIns(true); document.body.classList.remove('show-tree'); if (S.tab === 'components') S.sel = 'comp:' + k;
    markSelection(); refreshBoxes(); renderInspector(); syncHash();
    if (zoom && S.tab === 'components') zoomToBoard(boardOf('comp:' + k));
  }
  function markSelection() {
    boards.forEach(function (b) { b.el.classList.toggle('is-sel', b.id === S.sel); });
    $$('.cv-item[data-page]').forEach(function (i) { i.classList.toggle('is-sel', i.dataset.page === S.sel && !i.dataset.cid); });
    $$('.cv-item[data-cid]').forEach(function (i) { i.classList.toggle('is-sel', i.dataset.page === S.sel && +i.dataset.cid === S.selCid); });
    $$('.cv-item[data-comp]').forEach(function (i) { i.classList.toggle('is-sel', i.dataset.comp === S.selComp); });
  }
  function orderedIds() { return boards.map(function (b) { return b.id; }); }
  function step(d) {
    var ids = orderedIds(), i = ids.indexOf(S.sel), n = ids[(i + d + ids.length) % ids.length];
    if (S.tab === 'components') selectComp(n.slice(5), true); else selectPage(n, null, true);
  }

  /* ---------------- Left panel ---------------- */
  var openPages = {};
  function renderTree() {
    var q = S.query.toLowerCase(), html = '';
    if (S.tab === 'components') {
      $('#cv-left-title').textContent = 'Components';
      html += '<div class="cv-group">';
      compKeys.forEach(function (k, n) {
        var name = compName(k), used = Object.keys(usage[k] || {}).length;
        if (q && (name + ' ' + k).toLowerCase().indexOf(q) < 0) return;
        html += '<button class="cv-item" data-comp="' + k + '"><span class="cv-item__caret">' + String(n + 1).padStart(2, '0') + '</span><span class="cv-item__name">' + esc(name) + '</span><span class="cv-item__badge">' + used + '</span></button>';
      });
      tree.innerHTML = html + '</div>';
    } else {
      $('#cv-left-title').textContent = 'Pages';
      groupsOf().forEach(function (g) {
        var rows = '';
        g.pages.forEach(function (p) {
          var t = plain(p.title);
          var compHit = q && p.components.some(function (c) { return compName(c.c).toLowerCase().indexOf(q) >= 0; });
          if (p.id === 'components') return;
        if (q && t.toLowerCase().indexOf(q) < 0 && p.id.indexOf(q) < 0 && !compHit) return;
          var open = openPages[p.id] || compHit;
          rows += '<button class="cv-item' + (open ? ' is-open' : '') + '" data-page="' + p.id + '"><span class="cv-item__caret" data-toggle>&#9654;</span><span class="cv-item__name">' + esc(t) + '</span>' +
            (p.template ? '<span class="cv-item__badge cv-item__badge--tpl">TPL</span>' : '') + '<span class="cv-item__badge">' + p.components.length + '</span></button>';
          if (open) {
            rows += '<div class="cv-sub">';
            p.components.forEach(function (c, i) {
              if (compHit && compName(c.c).toLowerCase().indexOf(q) < 0) return;
              rows += '<button class="cv-item" data-page="' + p.id + '" data-cid="' + c.cid + '"><span class="cv-item__name">' + (i + 1) + '. ' + esc(compName(c.c)) + (c.v ? ' <small>(' + esc(c.v) + ')</small>' : '') + '</span></button>';
            });
            rows += '</div>';
          }
        });
        if (rows) html += '<div class="cv-group"><div class="cv-group__title"><span>' + esc(g.name) + '</span><span>' + g.pages.length + '</span></div>' + rows + '</div>';
      });
      tree.innerHTML = html || '<p class="cv-empty" style="padding:12px">No pages match.</p>';
    }
    markSelection();
  }
  tree.addEventListener('click', function (e) {
    var it = e.target.closest('.cv-item'); if (!it) return;
    if (it.dataset.comp) { selectComp(it.dataset.comp, true); return; }
    var id = it.dataset.page;
    if (it.dataset.cid) { selectPage(id, +it.dataset.cid, true); return; }
    if (e.target.closest('[data-toggle]')) { openPages[id] = !openPages[id]; renderTree(); return; }
    openPages[id] = true; selectPage(id, null, true); renderTree();
  });

  function applyFilter() {
    var q = S.query.toLowerCase();
    boards.forEach(function (b) {
      var name = b.kind === 'page' ? plain(b.page.title) + ' ' + b.page.id + ' ' + b.page.components.map(function (c) { return compName(c.c); }).join(' ') : compName(b.comp) + ' ' + b.comp;
      b.el.classList.toggle('is-dim', !!q && name.toLowerCase().indexOf(q) < 0);
    });
  }

  /* ---------------- Inspector ---------------- */
  function narrow() { return window.innerWidth <= 1200; }
  function showIns(on) { document.body.classList.toggle('show-ins', !!on && narrow()); }
  function renderInspector() {
    renderInspectorInner();
    addClose();
  }
  function addClose() { if (narrow() && !ins.querySelector('.cv-ins-close')) ins.insertAdjacentHTML('afterbegin', '<button class="cv-ins-close" data-act="close-ins" aria-label="Close details">&times;</button>'); }
  function renderInspectorInner() {
    if (S.tab === 'tokens') { ins.innerHTML = '<div class="cv-ins cv-empty"><h2>Design tokens</h2><p>Every colour, font, size and radius comes from <code>assets/css/tokens.css</code>. The names match Elementor\'s globals so they can be entered into Site Settings one to one.</p></div>'; return; }
    if (S.tab === 'components' && S.selComp) return renderCompInspector(S.selComp);
    var p = S.sel && pagesById[S.sel];
    if (!p) {
      if (S.selComp) return renderCompInspector(S.selComp);
      var tpl = M.pages.filter(function (x) { return x.template; }).length;
      var withMock = M.pages.filter(function (x) { return x.mockup; }).length;
      ins.innerHTML = '<div class="cv-ins cv-empty"><span class="cv-ins__kicker">Overview</span><h2>Cairns Convention Centre website</h2>' +
        '<div class="cv-stat-row"><div><strong>' + M.pages.length + '</strong><span>pages</span></div><div><strong>' + compKeys.length + '</strong><span>components</span></div><div><strong>' + tpl + '</strong><span>templates</span></div></div>' +
        '<p>Every page here is the live HTML build, laid out by section like the A3 exports. ' + withMock + ' pages have an approved mockup to compare against.</p>' +
        '<h3>Ways to look</h3><p><b>Build</b> shows the HTML pages. <b>Mockups</b> shows the approved PNGs. <b>Side by side</b> pairs them. <b>Overlay</b> lays the mockup over the build at 1086px so differences stand out.</p>' +
        '<h3>Components</h3><p>Tick <b>Components</b> to outline every building block. Click a page, then any outline, to see the Elementor element it becomes and where else it is used.</p>' +
        '<div class="cv-btns"><a class="cv-btn" href="components.html" target="_blank" rel="noopener">Component library &#8599;</a><a class="cv-btn" href="' + SITE_HOME + '" target="_blank" rel="noopener">Open the site &#8599;</a></div>' +
        '<p style="font-size:11.5px">Built ' + esc(M.built || '') + '.</p></div>';
      return;
    }
    var uniq = {}; p.components.forEach(function (c) { uniq[c.c] = 1; });
    var sel = null; p.components.forEach(function (c) { if (c.cid === S.selCid) sel = c; });
    var html = '<div class="cv-ins"><span class="cv-ins__kicker">' + esc(plain(p.group || p.section)) + '</span><h2>' + esc(plain(p.title)) + '</h2><div class="cv-ins__path">/' + esc(p.path) + '</div>' +
      '<div class="cv-btns"><a class="cv-btn cv-btn--primary" href="' + esc(p.path) + '" target="_blank" rel="noopener">Open page &#8599;</a>' +
      (p.mockup ? '<a class="cv-btn" href="' + esc(MOCK_FULL(p.mockup)) + '" target="_blank" rel="noopener">Mockup &#8599;</a><button class="cv-btn" data-act="compare">Compare</button>' : '') + '</div>' +
      '<dl><dt>Mockup</dt><dd>' + (p.mockup ? esc(p.mockup) : 'None') + '</dd><dt>Elementor</dt><dd>' + esc(plain(p.elementor)) + '</dd>' +
      (p.template ? '<dt>Template for</dt><dd>' + esc(plain(p.template)) + '</dd>' : '') + '<dt>Height</dt><dd>' + pageH(p, S.device).toLocaleString('en-AU') + ' px at ' + DEV[S.device].w + '</dd></dl>' +
      '<div class="cv-stat-row"><div><strong>' + p.components.length + '</strong><span>sections</span></div><div><strong>' + Object.keys(uniq).length + '</strong><span>components</span></div><div><strong>' + (p.template ? 'Yes' : 'No') + '</strong><span>template</span></div></div>';
    if (sel) {
      var info = M.components[sel.c] || {};
      html += '<h3><span>Selected</span></h3><div class="cv-el"><strong>' + esc(compName(sel.c)) + (sel.v ? ' · ' + esc(sel.v) : '') + '</strong>.c-' + esc(sel.c) + '<br><br><b>Elementor:</b> ' + esc(info.elementor || '') + '<br><span style="color:var(--cv-dim)">' + esc(info.notes || '') + '</span></div>' +
        '<div class="cv-btns"><button class="cv-btn" data-act="everywhere" data-c="' + sel.c + '">Show on every page</button></div>';
    }
    html += '<h3><span>Sections on this page</span><span>' + p.components.length + '</span></h3><ul class="cv-list">';
    p.components.forEach(function (c, i) {
      var info = M.components[c.c] || {};
      html += '<li><button data-cid="' + c.cid + '" data-c="' + c.c + '" class="' + (c.cid === S.selCid ? 'is-sel' : '') + '"><span class="n">' + (i + 1) + '</span><span><b>' + esc(compName(c.c)) + '</b>' + (c.v ? ' <small style="display:inline">(' + esc(c.v) + ')</small>' : '') + '<small>' + esc(info.elementor || '') + '</small></span></button></li>';
    });
    ins.innerHTML = html + '</ul></div>';
  }
  function renderCompInspector(k) {
    var info = M.components[k] || {}, u = usage[k] || {}, ids = Object.keys(u), total = ids.reduce(function (a, id) { return a + u[id]; }, 0);
    var html = '<div class="cv-ins"><span class="cv-ins__kicker">Component</span><h2>' + esc(compName(k)) + '</h2><div class="cv-ins__path">.c-' + esc(k) + '</div>' +
      '<div class="cv-el"><strong>Elementor</strong>' + esc(info.elementor || '') + '</div><div class="cv-el"><strong>Notes</strong>' + esc(info.notes || '') + '</div>' +
      '<div class="cv-btns"><a class="cv-btn cv-btn--primary" href="components.html#sg-' + k + '" target="_blank" rel="noopener">Component library &#8599;</a>' +
      (S.tab === 'site' ? '<button class="cv-btn" data-act="clear">Clear highlight</button>' : '<button class="cv-btn" data-act="sitemap" data-c="' + k + '">Show on the site map</button>') + '</div>' +
      '<div class="cv-stat-row"><div><strong>' + ids.length + '</strong><span>pages</span></div><div><strong>' + total + '</strong><span>instances</span></div><div><strong>' + (Object.keys(variantsOf(k)).length || 1) + '</strong><span>variants</span></div></div>';
    var vs = variantsOf(k);
    if (Object.keys(vs).length) html += '<h3><span>Variants in use</span></h3><p style="font-size:12px;line-height:1.7">' + Object.keys(vs).map(function (v) { return esc(v || 'default') + ' <span style="color:var(--cv-dim)">(' + vs[v] + ')</span>'; }).join(' · ') + '</p>';
    html += '<h3><span>Used on</span><span>' + ids.length + '</span></h3><ul class="cv-list">';
    ids.forEach(function (id) { var p = pagesById[id]; html += '<li><button data-goto="' + id + '" data-c="' + k + '"><span class="n">' + u[id] + '&times;</span><span><b>' + esc(plain(p.title)) + '</b><small>' + esc(plain(p.group || p.section)) + '</small></span></button></li>'; });
    ins.innerHTML = html + '</ul></div>'; addClose();
  }
  function variantsOf(k) { var v = {}; M.pages.forEach(function (p) { p.components.forEach(function (c) { if (c.c === k && c.v) v[c.v] = (v[c.v] || 0) + 1; }); }); return v; }
  ins.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return;
    if (b.dataset.act === 'close-ins') { showIns(false); return; }
    if (b.dataset.act === 'compare') { setMode('side'); setTimeout(function () { zoomToBoard(boardOf(S.sel)); }, 60); return; }
    if (b.dataset.act === 'everywhere') { S.selComp = b.dataset.c; refreshBoxes(); renderCompInspector(b.dataset.c); toast(compName(b.dataset.c) + ': highlighted on every page'); fitAll(); return; }
    if (b.dataset.act === 'clear') { S.selComp = null; refreshBoxes(); renderInspector(); return; }
    if (b.dataset.act === 'sitemap') { var c = b.dataset.c; setTab('site'); S.selComp = c; refreshBoxes(); renderCompInspector(c); fitAll(); return; }
    if (b.dataset.goto) {
      var id = b.dataset.goto, c2 = b.dataset.c;
      if (S.tab !== 'site') setTab('site');
      S.selComp = c2;
      var p = pagesById[id], first = null; p.components.forEach(function (c) { if (!first && c.c === c2) first = c; });
      selectPage(id, first && first.cid, true); return;
    }
    if (b.dataset.cid) { selectPage(S.sel, +b.dataset.cid, true); }
  });
  ins.addEventListener('mouseover', function (e) {
    var b = e.target.closest('button[data-cid]'); $$('.cv-box.is-hot').forEach(function (x) { x.classList.remove('is-hot', 'is-match'); });
    if (!b || !S.sel) return;
    var bd = boardOf(S.sel); if (!bd || !bd.boxes) return;
    var box = bd.boxes.querySelector('.cv-box[data-cid="' + b.dataset.cid + '"]'); if (box && !box.classList.contains('is-match')) box.classList.add('is-hot', 'is-match');
  });

  /* ---------------- Tokens board ---------------- */
  function renderTokens() {
    var T = M.tokens || { colors: [], type: [], layout: [] };
    var sw = T.colors.map(function (c) { return '<div class="cv-swatch"><span style="background:' + esc(c.value) + '"></span><div><strong>' + esc(c.label || c.name) + '</strong><code>--' + esc(c.name) + '</code><small>' + esc(c.value) + (c.note ? ' · ' + esc(c.note) : '') + '</small></div></div>'; }).join('');
    var ty = T.type.map(function (r) { return '<tr><td><code>--' + esc(r.name) + '</code></td><td>' + esc(r.d) + '</td><td>' + esc(r.t || r.d) + '</td><td>' + esc(r.m || r.t || r.d) + '</td><td><span style="font-family:Source Sans 3;font-weight:' + (r.name.indexOf('h') > 0 || r.name.indexOf('display') > 0 ? 700 : 430) + ';font-size:' + esc(r.d) + ';color:#003B5C;line-height:1.1">Aa</span></td></tr>'; }).join('');
    var lay = T.layout.map(function (r) { return '<tr><td><code>--' + esc(r.name) + '</code></td><td>' + esc(r.d) + '</td><td>' + esc(r.t || r.d) + '</td><td>' + esc(r.m || r.t || r.d) + '</td><td>' + esc(r.note || '') + '</td></tr>'; }).join('');
    $('#cv-tokens').innerHTML = '<div class="cv-tok"><h2>Design tokens</h2><p>Every value on the site comes from <code>assets/css/tokens.css</code>. Names follow Elementor\'s globals, so each line maps straight into <b>Site Settings</b>. Change a value there and the whole site follows.</p>' +
      '<h3>Global Colors</h3><div class="cv-swatches">' + sw + '</div>' +
      '<h3>Typography (Source Sans 3, formerly Source Sans Pro)</h3><table class="cv-table"><thead><tr><th>Token</th><th>Desktop</th><th>Tablet &le;1024</th><th>Mobile &le;767</th><th>Sample</th></tr></thead><tbody>' + ty + '</tbody></table>' +
      '<h3>Layout, spacing and shape</h3><table class="cv-table"><thead><tr><th>Token</th><th>Desktop</th><th>Tablet</th><th>Mobile</th><th>Used for</th></tr></thead><tbody>' + lay + '</tbody></table>' +
      '<h3>Elementor set-up checklist</h3><ol class="cv-checklist">' +
      '<li><b>Site Settings &gt; Global Colors:</b> primary, secondary, text and accent as above, then add each custom colour with the same name.</li>' +
      '<li><b>Site Settings &gt; Global Fonts:</b> Source Sans 3 for Primary (700), Secondary (600), Text (430) and Accent (650), with the tablet and mobile sizes above.</li>' +
      '<li><b>Site Settings &gt; Layout:</b> content width 1200px, widget space 20px, breakpoints tablet 1024px and mobile 767px.</li>' +
      '<li><b>Site Settings &gt; Buttons:</b> fully rounded, 15px / 650, orange primary; save navy, outline and light styles as global widgets or classes.</li>' +
      '<li><b>Custom CSS classes:</b> paste each component\'s <code>c-</code> class into the container\'s CSS Classes field so <code>components.css</code> rules carry across.</li></ol></div>';
  }

  /* ---------------- Controls ---------------- */
  function setTab(tab) {
    S.tab = tab; S.sel = null; S.selCid = null; if (tab !== 'site') S.selComp = tab === 'components' ? S.selComp : null;
    $$('.cv-tabs button').forEach(function (b) { b.setAttribute('aria-selected', b.dataset.tab === tab ? 'true' : 'false'); });
    var tok = tab === 'tokens';
    $('#cv-tokens').hidden = !tok; world.style.display = tok ? 'none' : '';
    $('.cv-controls').style.visibility = tok ? 'hidden' : '';
    var mobComps = Object.keys(MEAS.comps || {}).some(function (k) { return MEAS.comps[k].m; });
    $$('#cv-device button').forEach(function (b) { b.disabled = tab === 'components' && (b.dataset.device === 'x' || b.dataset.device === 't' || (b.dataset.device === 'm' && !mobComps)); });
    $$('#cv-mode button').forEach(function (b) { b.disabled = tab === 'components'; });
    if (tab === 'components' && (S.device === 'x' || S.device === 't' || (S.device === 'm' && !mobComps))) S.device = 'd';
    if (tok) renderTokens();
    syncControls(); renderTree(); renderInspector();
    if (!tok) { layout(); fitAll(true); }
    if (tab === 'components' && S.selComp) { S.sel = 'comp:' + S.selComp; markSelection(); }
    syncHash();
  }
  function setDevice(d) { S.device = d; syncControls(); var keep = S.sel; layout(); S.sel = keep; markSelection(); refreshBoxes(); renderInspector(); if (keep && boardOf(keep)) zoomToBoard(boardOf(keep)); else fitAll(true); syncHash(); }
  function setMode(m) {
    if (m === 'overlay' && S.device !== 'x') { S.device = 'x'; toast('Switched to 1086px, the mockups\' width, so the overlay lines up'); }
    S.mode = m; $('#cv-overlay-ui').hidden = m !== 'overlay';
    syncControls(); var keep = S.sel; layout(); S.sel = keep; markSelection(); refreshBoxes();
    if (keep && boardOf(keep)) zoomToBoard(boardOf(keep)); else fitAll(true);
    syncHash();
  }
  function syncControls() {
    $$('#cv-device button').forEach(function (b) { b.classList.toggle('is-on', b.dataset.device === S.device); });
    $$('#cv-mode button').forEach(function (b) { b.classList.toggle('is-on', b.dataset.mode === S.mode); });
    $('#cv-outlines').checked = S.outlines;
  }
  $$('.cv-tabs button').forEach(function (b) { b.addEventListener('click', function () { setTab(b.dataset.tab); }); });
  $$('#cv-device button').forEach(function (b) { b.addEventListener('click', function () { setDevice(b.dataset.device); }); });
  $$('#cv-mode button').forEach(function (b) { b.addEventListener('click', function () { setMode(b.dataset.mode); }); });
  $('#cv-outlines').addEventListener('change', function (e) { S.outlines = e.target.checked; refreshBoxes(); });
  $('#cv-zoom-in').addEventListener('click', function () { zoomAt(1.25, stage.clientWidth / 2, stage.clientHeight / 2); });
  $('#cv-zoom-out').addEventListener('click', function () { zoomAt(0.8, stage.clientWidth / 2, stage.clientHeight / 2); });
  $('#cv-zoom-label').addEventListener('click', function () { zoomAt(1 / S.z, stage.clientWidth / 2, stage.clientHeight / 2); });
  $('#cv-fit').addEventListener('click', function () { fitAll(); });
  $('#cv-pages-btn').addEventListener('click', function () { document.body.classList.toggle('show-tree'); showIns(false); });
  $('#cv-opacity').addEventListener('input', function (e) { S.opacity = e.target.value / 100; $$('.cv-frame--overlay').forEach(function (f) { f.style.opacity = S.opacity; }); });
  $('#cv-diff').addEventListener('change', function (e) { S.diff = e.target.checked; $$('.cv-frame--overlay').forEach(function (f) { f.style.mixBlendMode = S.diff ? 'difference' : 'normal'; }); });
  $('#cv-search').addEventListener('input', function (e) { S.query = e.target.value.trim(); renderTree(); applyFilter(); });
  $('#cv-help-close').addEventListener('click', function () { $('#cv-help').remove(); try { localStorage.setItem('cv-help', '1'); } catch (x) {} });
  try { if (localStorage.getItem('cv-help')) $('#cv-help').remove(); } catch (x) {}

  /* ---------------- Pointer and keyboard ---------------- */
  var drag = null, space = false;
  stage.addEventListener('pointerdown', function (e) {
    if (e.button !== 0 && e.button !== 1) return;
    drag = { x: e.clientX, y: e.clientY, sx: S.x, sy: S.y, moved: false, target: e.target };
    stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener('pointermove', function (e) {
    if (!drag) return;
    var dx = e.clientX - drag.x, dy = e.clientY - drag.y;
    if (!drag.moved && Math.abs(dx) + Math.abs(dy) > 4) { drag.moved = true; stage.classList.add('is-panning'); }
    if (drag.moved) { S.x = drag.sx + dx; S.y = drag.sy + dy; apply(); }
  });
  stage.addEventListener('pointerup', function () {
    if (!drag) return;
    var d = drag; drag = null; stage.classList.remove('is-panning');
    if (d.moved || S.tab === 'tokens') return;
    var box = d.target.closest && d.target.closest('.cv-box'), ab = d.target.closest && d.target.closest('.cv-ab');
    if (box && ab) { selectPage(ab.dataset.id, +box.dataset.cid, false); openPages[ab.dataset.id] = true; renderTree(); return; }
    if (ab) { if (ab.dataset.id.indexOf('comp:') === 0) selectComp(ab.dataset.id.slice(5)); else { selectPage(ab.dataset.id); openPages[ab.dataset.id] = true; renderTree(); } return; }
    S.sel = null; S.selCid = null; markSelection(); refreshBoxes(); renderInspector(); showIns(false); document.body.classList.remove('show-tree'); syncHash();
  });
  stage.addEventListener('dblclick', function (e) {
    var ab = e.target.closest('.cv-ab'); if (!ab) return;
    var b = boardOf(ab.dataset.id), r = stage.getBoundingClientRect();
    var topY = Math.max(0, (e.clientY - r.top - S.y) / S.z - b.y - 200);
    zoomToBoard(b, topY);
  });
  stage.addEventListener('wheel', function (e) {
    if (S.tab === 'tokens') return;
    e.preventDefault();
    var r = stage.getBoundingClientRect();
    if (e.ctrlKey || e.metaKey) zoomAt(Math.exp(-e.deltaY * (e.deltaMode ? 0.05 : 0.0035)), e.clientX - r.left, e.clientY - r.top);
    else { S.x -= e.deltaX * (e.deltaMode ? 30 : 1); S.y -= e.deltaY * (e.deltaMode ? 30 : 1); apply(); }
  }, { passive: false });
  window.addEventListener('keydown', function (e) {
    if (/input|textarea|select/i.test(document.activeElement.tagName)) return;
    var k = e.key;
    if (k === 'ArrowRight' || k === 'ArrowDown') { e.preventDefault(); step(1); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp') { e.preventDefault(); step(-1); }
    else if (k === '0') fitAll();
    else if (k === '1') zoomAt(1 / S.z, stage.clientWidth / 2, stage.clientHeight / 2);
    else if (k === '+' || k === '=') zoomAt(1.25, stage.clientWidth / 2, stage.clientHeight / 2);
    else if (k === '-') zoomAt(0.8, stage.clientWidth / 2, stage.clientHeight / 2);
    else if (k === 'o' || k === 'O') { S.outlines = !S.outlines; syncControls(); refreshBoxes(); }
    else if (k === 'f' || k === 'F') { if (S.sel) zoomToBoard(boardOf(S.sel)); }
    else if (k === 'Escape') { S.sel = null; S.selCid = null; S.selComp = null; markSelection(); refreshBoxes(); renderInspector(); }
  });
  window.addEventListener('resize', scheduleLOD);

  /* ---------------- Deep links ---------------- */
  function syncHash() {
    if (window.CCC_NO_HASH) return;
    var h = 'tab=' + S.tab + '&device=' + S.device + '&mode=' + S.mode + (S.sel && S.sel.indexOf('comp:') ? '&page=' + encodeURIComponent(S.sel) : '') + (S.selComp ? '&comp=' + S.selComp : '');
    try { history.replaceState(null, '', '#' + h); } catch (x) {}
  }
  function readHash() {
    var o = {}; location.hash.replace(/^#/, '').split('&').forEach(function (kv) { var p = kv.split('='); if (p[0]) o[p[0]] = decodeURIComponent(p[1] || ''); });
    if (DEV[o.device]) S.device = o.device;
    if (['build', 'mock', 'side', 'overlay'].indexOf(o.mode) >= 0) S.mode = o.mode;
    if (o.comp && M.components[o.comp]) S.selComp = o.comp;
    return o;
  }

  /* ---------------- Start ---------------- */
  var h = readHash();
  $('#cv-built').textContent = M.pages.length + ' pages · ' + compKeys.length + ' components · built ' + (M.built || '');
  $('#cv-overlay-ui').hidden = S.mode !== 'overlay';
  setTab(['site', 'components', 'tokens'].indexOf(h.tab) >= 0 ? h.tab : 'site');
  if (h.page && pagesById[h.page] && S.tab === 'site') { openPages[h.page] = true; renderTree(); selectPage(h.page, null, true); }
  if (!MEAS.pages || !Object.keys(MEAS.pages).length) toast('No thumbnails yet: zoom in on a page to load it live');
})();
