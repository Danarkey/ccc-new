/* Cairns Convention Centre: site behaviour
   Kept deliberately small. Each block maps to something Elementor does natively:
   1. Mobile menu + dropdowns  -> Nav Menu widget
   2. Tabs                     -> Tabs widget (room browser, capacity selector)
   3. Filter pills             -> Loop Grid + Taxonomy Filter
   4. View toggle              -> Loop Grid layout switch (or two Loop Grids in tabs)
   5. Space finder slider      -> custom code or a filter plugin (flagged for the build)
   6. Homepage scroll reveal   -> Motion Effects > Entrance animation
   7. Experiential components (Plan) -> Motion Effects + small HTML widget (picker, chapter bar)
   8. Experiential components (Why Cairns) -> Motion Effects + HTML widgets (reasons counter, split reveal, map)
   9. Flight globe (Why Cairns)  -> HTML widget (canvas globe + route list)
  10. Burii band (cinders)      -> Motion Effects + HTML widget (cinders canvas)
  11. Give back (turtle, reef)  -> HTML widgets (scene SVGs + script)
  12. Experiential components (Rooms and spaces) -> HTML widgets + Motion Effects (building tour, space finder, rail, VR portal)
  13. Experiential Menus (hero parallax, drifting gallery) -> Motion Effects + HTML widget for the gallery rows
   Accordions use native <details>, so they need no script. */
(function () {
  'use strict';

  // 1. Mobile menu and dropdowns
  var header = document.querySelector('.c-header');
  if (header) {
    var burger = header.querySelector('.c-header__burger');
    if (burger) burger.addEventListener('click', function () {
      var open = header.classList.toggle('is-open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    header.querySelectorAll('.c-nav__toggle').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var item = btn.closest('.c-nav__item');
        var open = item.classList.toggle('is-open');
        btn.setAttribute('aria-expanded', open ? 'true' : 'false');
      });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') header.querySelectorAll('.c-nav__item.is-open').forEach(function (i) { i.classList.remove('is-open'); });
    });
  }

  // 2. Tabs: [data-tabs] contains [role=tab][aria-controls] and [role=tabpanel]
  document.querySelectorAll('[data-tabs]').forEach(function (group) {
    var tabs = Array.prototype.slice.call(group.querySelectorAll('[role="tab"]')).filter(function (t) { return t.closest('[data-tabs]') === group; });
    function select(tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        if (panel) panel.hidden = !on;
      });
    }
    tabs.forEach(function (tab, i) {
      tab.addEventListener('click', function () { select(tab); });
      tab.addEventListener('keydown', function (e) {
        var d = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0;
        if (!d) return;
        e.preventDefault();
        var next = tabs[(i + d + tabs.length) % tabs.length];
        next.focus(); select(next);
      });
    });
  });

  // 3. Filter pills: [data-filter] buttons with data-value; items [data-filter-item] with data-cats="a b"
  document.querySelectorAll('[data-filter]').forEach(function (bar) {
    var scope = document.getElementById(bar.getAttribute('data-filter'));
    if (!scope) return;
    bar.querySelectorAll('[data-value]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        bar.querySelectorAll('[data-value]').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        var v = btn.getAttribute('data-value');
        var shown = 0;
        scope.querySelectorAll('[data-filter-item]').forEach(function (item) {
          var cats = (item.getAttribute('data-cats') || '').split(' ');
          var hide = v !== 'all' && cats.indexOf(v) === -1;
          item.classList.toggle('is-hidden', hide);
          if (!hide) shown++;
        });
        var empty = scope.querySelector('[data-filter-empty]');
        if (empty) empty.hidden = shown > 0;
      });
    });
  });

  // 4. View toggle: [data-views] buttons with data-view set data-view on the target
  document.querySelectorAll('[data-views]').forEach(function (bar) {
    var target = document.getElementById(bar.getAttribute('data-views'));
    bar.querySelectorAll('[data-view]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        bar.querySelectorAll('[data-view]').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        var v = btn.getAttribute('data-view');
        if (!target) return;
        target.setAttribute('data-view', v);
        target.querySelectorAll('[data-view-panel]').forEach(function (p) { p.hidden = p.getAttribute('data-view-panel') !== (v === 'calendar' ? 'calendar' : 'cards'); });
      });
    });
  });

  // 5. Space finder: guests slider + layout pills rank rooms by capacity
  document.querySelectorAll('[data-finder]').forEach(function (finder) {
    var range = finder.querySelector('input[type="range"]');
    var out = finder.querySelector('output');
    var layout = 'banquet';
    var label = finder.querySelector('[data-finder-label]');
    function update() {
      var n = parseInt(range.value, 10);
      if (out) out.textContent = n.toLocaleString('en-AU');
      if (label) label.textContent = 'Suggested for ' + n.toLocaleString('en-AU') + ' guests · ' + layout;
      var rooms = Array.prototype.slice.call(finder.querySelectorAll('[data-room]'));
      var fits = rooms.map(function (r) { return { el: r, cap: parseInt(r.getAttribute('data-' + layout) || '0', 10) }; });
      var best = null;
      fits.forEach(function (f) { if (f.cap >= n && (!best || f.cap < best.cap)) best = f; });
      fits.forEach(function (f) {
        var ok = f.cap >= n;
        f.el.classList.toggle('is-out', !ok);
        f.el.classList.toggle('is-best', f === best);
        var badge = f.el.querySelector('.c-finder__fit');
        if (badge) badge.textContent = !ok ? 'Too small' : f === best ? 'Best fit' : (f.cap > n * 2.5 ? 'Large option' : 'Good fit');
        var cap = f.el.querySelector('[data-cap]');
        if (cap) cap.textContent = f.cap ? 'Up to ' + f.cap.toLocaleString('en-AU') + ' ' + layout : 'Not suited to ' + layout;
        var bar = f.el.querySelector('.c-finder__bar i');
        if (bar) bar.style.width = Math.min(100, f.cap ? (n / f.cap) * 100 : 0) + '%';
      });
      fits.sort(function (a, b) { return (b.cap >= n) - (a.cap >= n) || a.cap - b.cap; })
        .forEach(function (f) { f.el.parentNode.appendChild(f.el); });
    }
    finder.querySelectorAll('[data-layout]').forEach(function (b) {
      b.addEventListener('click', function () {
        layout = b.getAttribute('data-layout');
        finder.querySelectorAll('[data-layout]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        update();
      });
    });
    if (range) { range.addEventListener('input', update); update(); }
  });

  // Placeholder forms: stop the page reloading in the local build
  document.querySelectorAll('form[data-demo]').forEach(function (f) {
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var btn = f.querySelector('[type="submit"]');
      if (btn) { btn.dataset.label = btn.dataset.label || btn.innerHTML; btn.innerHTML = 'Thanks, this is a demo form'; setTimeout(function () { btn.innerHTML = btn.dataset.label; }, 2200); }
    });
  });
})();

/* Homepage: subtle fade-up of page elements as they scroll into view.
   Skipped for reduced-motion users and automated screenshots (canvas thumbnails). */
(function () {
  if (!document.body.classList.contains('page-home') || navigator.webdriver) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var groups = [
    '.c-hero-home__title, .c-hero-home .c-btn-row',
    '.c-intro-split__grid > *',
    '.c-cards .l-grid > *',
    '.c-whats-on-home .c-section-head, .c-whats-on-home__top',
    '.c-whats-on-home__cal, .c-whats-on-home__eyebrow, .c-whats-on-home__list > :not(.c-whats-on-home__empty), .c-whats-on-home__signup, .c-whats-on-home__more',
    '.c-bento .c-section-head',
    '.c-bento__grid > *',
    '.c-enquiry__grid > *',
    '.c-ack .l-container > *',
    '.c-partners .l-container > *'
  ];
  var pending = [];
  groups.forEach(function (sel) {
    var n = 0;
    document.querySelectorAll('main ' + sel).forEach(function (el) {
      el.setAttribute('data-reveal', '');
      el.style.setProperty('--reveal-delay', Math.min(n++, 6) * 90 + 'ms');
      pending.push(el);
    });
  });
  document.documentElement.classList.add('has-reveal');
  var queued = false;
  function check() {
    queued = false;
    var limit = window.innerHeight * 0.92;
    pending = pending.filter(function (el) {
      if (!el.offsetParent && !el.offsetHeight) return true;   // hidden (e.g. filtered out): try later
      if (el.getBoundingClientRect().top < limit) { el.classList.add('is-revealed'); return false; }
      return true;
    });
    if (!pending.length) { window.removeEventListener('scroll', queue); window.removeEventListener('resize', queue); document.removeEventListener('click', queue); }
  }
  function queue() { if (!queued) { queued = true; setTimeout(check, 30); } }
  window.addEventListener('scroll', queue, { passive: true });
  window.addEventListener('resize', queue);
  document.addEventListener('click', function () { setTimeout(queue, 0); });
  setTimeout(check, 60);
})();

// 7. Experiential Plan components: layered hero, type picker, tall cards,
//    parallax band, chapter bar. Elementor: Motion Effects covers the
//    parallax; the picker and chapter bar need this as a small HTML widget.
(function () {
  'use strict';
  var D = document;
  if (!D.querySelector('.c-hero-layered, .c-type-picker, .c-tall-cards, .c-parallax-band, .c-chapter-bar')) return;
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.webdriver;  // no motion in automated screenshots (canvas thumbnails)
  var mob = window.matchMedia('(max-width: 767px)');
  function $$(s, c) { return Array.prototype.slice.call((c || D).querySelectorAll(s)); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function prog(el) { var r = el.getBoundingClientRect(), vh = window.innerHeight; return (vh - r.top) / (vh + r.height); }
  if (!RM) D.documentElement.classList.add('has-motion');

  // Reveal on scroll
  var sel = '.c-hero-layered__copy > *, .c-hero-layered__jump a, .c-type-picker .c-section-head > div, .c-type-picker__help, .c-tall-cards .c-section-head > div, .c-tall-cards__card, .c-parallax-band__copy > *';
  // Plan page: gentle fade-up for the rest of the sections too
  if (D.querySelector('.c-hero-layered')) sel += ', main > section:not(.c-hero-layered) .c-section-head > *, .c-stats--ruled .c-stat, .c-panels__row, .c-ready-card, .c-cards .l-grid > .c-card, .c-resource-tiles__group > h3, .c-rtile, .c-faq details, .c-newsletter__box, .c-enquiry__grid > *';
  var rv = $$(sel);
  if (!RM && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { threshold: 0.12 });
    rv.forEach(function (el) {
      var i = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.classList.add('u-reveal'); el.style.transitionDelay = (Math.min(i, 6) * 90) + 'ms'; io.observe(el);
      // once shown, hand the element back its own hover transitions
      el.addEventListener('transitionend', function done(ev) {
        if (ev.target !== el || ev.propertyName !== 'opacity' || !el.classList.contains('is-in')) return;
        el.classList.remove('u-reveal', 'is-in'); el.style.transitionDelay = ''; el.removeEventListener('transitionend', done);
      });
    });
  }

  // Event-type picker: click, or scroll to set the active type
  var pickers = $$('.c-type-picker').map(function (p) {
    var items = $$('.c-type-picker__item', p), imgs = $$('.c-type-picker__visual img', p), cap = p.querySelector('.c-type-picker__cap'), cur = 0;
    function set(i) {
      if (i === cur && items[i].classList.contains('is-active')) return; cur = i;
      items.forEach(function (t, k) { t.classList.toggle('is-active', k === i); });
      imgs.forEach(function (m, k) { m.classList.toggle('is-active', k === i); });
      if (cap) cap.textContent = items[i].querySelector('.c-type-picker__title').textContent;
    }
    items.forEach(function (t, i) { t.addEventListener('click', function () { set(i); }); });
    return function () {
      if (mob.matches) return;
      var best = 0, bd = 1e9, vh = window.innerHeight;
      items.forEach(function (t, i) { var d = Math.abs(t.getBoundingClientRect().top + 60 - vh * 0.38); if (d < bd) { bd = d; best = i; } });
      set(best);
    };
  });

  // Chapter bar
  if (navigator.webdriver) $$('.c-chapter-bar').forEach(function (b) { b.style.display = 'none'; });  // keep it out of full-page canvas screenshots
  var bar = navigator.webdriver ? null : D.querySelector('.c-chapter-bar'), links = bar ? $$('a', bar) : [], targets = links.map(function (a) { return D.querySelector(a.getAttribute('href')); });
  var end = bar ? D.querySelector(bar.getAttribute('data-end') || '.c-enquiry') : null;

  var hero = D.querySelector('.c-hero-layered'), hbg = hero && hero.querySelector('.c-hero-layered__bg'), hcopy = hero && hero.querySelector('.c-hero-layered__copy'), fl = hero ? $$('.c-hero-layered__float', hero) : [];
  var rot = [-3, 2, 4];

  function frame() {
    var y = window.scrollY, vh = window.innerHeight;
    pickers.forEach(function (f) { f(); });
    if (bar) {
      var endTop = end ? end.getBoundingClientRect().top : 1e9;
      bar.classList.toggle('is-visible', y > vh * 0.8 && endTop > vh * 0.6);
      var act = -1; targets.forEach(function (el, i) { if (el && el.getBoundingClientRect().top < vh * 0.5) act = i; });
      links.forEach(function (a, i) { a.classList.toggle('is-active', i === act); });
    }
    if (RM) return;
    if (hero && y < vh * 1.5) {
      hbg.style.transform = 'translate3d(0,' + (y * 0.4) + 'px,0) scale(1.08)';
      hcopy.style.transform = 'translate3d(0,' + (-y * 0.12) + 'px,0)';
      hcopy.style.opacity = clamp(1 - y / (vh * 0.8), 0, 1);
      fl.forEach(function (f, i) { var s = parseFloat(f.getAttribute('data-speed')) || 0.5; f.style.transform = 'translate3d(0,' + (-y * s) + 'px,0) rotate(' + (rot[i] * (1 - y / vh)) + 'deg)'; });
    }
    $$('.c-tall-cards__card img').forEach(function (im) { im.style.transform = 'translate3d(0,' + ((prog(im.parentNode) - 0.5) * -70) + 'px,0)'; });
    $$('.c-parallax-band__bg').forEach(function (b) { b.style.transform = 'translate3d(0,' + ((prog(b.parentNode) - 0.5) * -140) + 'px,0)'; });
  }
  var ticking = false;
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { frame(); ticking = false; }); } }, { passive: true });
  window.addEventListener('resize', frame);
  frame();
})();

// 8. Experiential Why Cairns components: statement hero, reasons counter,
//    split reveal, experience bento, compact city map.
//    Elementor: Motion Effects covers the parallax; the reasons counter,
//    split reveal and map each need their part of this as an HTML widget.
(function () {
  'use strict';
  var D = document;
  if (!D.querySelector('.c-hero-statement, .c-hero-layered__stats, .c-hero__glass, .c-reasons, .c-split-reveal, .c-experience-bento, .c-compact-map')) return;
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches || navigator.webdriver;  // no motion in automated screenshots (canvas thumbnails)
  var mob = window.matchMedia('(max-width: 767px)');
  function $$(s, c) { return Array.prototype.slice.call((c || D).querySelectorAll(s)); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function prog(el) { var r = el.getBoundingClientRect(), vh = window.innerHeight; return (vh - r.top) / (vh + r.height); }
  if (!RM) D.documentElement.classList.add('has-motion');

  // Reveal on scroll
  var rv = $$('.c-hero-statement__copy > *, .c-hero-statement__stat, .c-reasons .c-section-head > div, .c-experience-bento .c-section-head > div, .c-experience-bento__tile, .c-experience-bento__also, .c-compact-map .c-section-head > div, .c-compact-map__legend > div');
  var io = null;
  if (!RM && 'IntersectionObserver' in window) {
    io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { threshold: 0.12 });
    rv.forEach(function (el) {
      if (el.classList.contains('u-reveal')) return;
      var i = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.classList.add('u-reveal'); el.style.transitionDelay = (Math.min(i, 6) * 80) + 'ms'; io.observe(el);
    });
  }

  // Count-ups (skips anything with [placeholders] and years)
  function countUp(el) {  // animates every number in the text, so ranges like 4–5,000 count up together
    var txt = el.textContent, m = txt.match(/[\d,]+/);
    if (!m || txt.indexOf('[') >= 0 || /^\d{4}/.test(m[0])) return;
    var st = null;
    function frame(k) { return txt.replace(/\d[\d,]*/g, function (n) { return Math.round(parseInt(n.replace(/,/g, ''), 10) * k).toLocaleString('en-AU'); }); }
    function step(ts) { if (!st) st = ts; var k = clamp((ts - st) / 1500, 0, 1); k = 1 - Math.pow(1 - k, 3); el.textContent = k < 1 ? frame(k) : txt; if (k < 1) requestAnimationFrame(step); }
    el.textContent = frame(0); requestAnimationFrame(step);
  }
  if (!RM && 'IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { countUp(e.target); co.unobserve(e.target); } }); }, { threshold: 0.6 });
    $$('[data-count]').forEach(function (b) { co.observe(b); });
  }

  // Reasons counter
  var rs = $$('.c-reasons').map(function (sec) {
    var items = $$('.c-reasons__item', sec), big = sec.querySelector('.c-reasons__big em'), bar = sec.querySelector('.c-reasons__bar i'), cur = 0;
    return function () {
      var vh = window.innerHeight, best = 0, bd = 1e9;
      items.forEach(function (r, i) { var b = r.getBoundingClientRect(), d = Math.abs(b.top + b.height / 2 - vh * 0.45); if (d < bd) { bd = d; best = i; } });
      if (best === cur) return; cur = best;
      items.forEach(function (r, i) { r.classList.toggle('is-active', i === best); });
      if (big) big.textContent = best + 1;
      if (bar) bar.style.width = ((best + 1) / items.length * 100) + '%';
    };
  });

  var hero = D.querySelector('.c-hero-statement'), hbg = hero && hero.querySelector('.c-hero-statement__bg'), hcopy = hero && hero.querySelector('.c-hero-statement__copy');
  var splits = $$('.c-split-reveal');

  function frame() {
    var y = window.scrollY, vh = window.innerHeight;
    rs.forEach(function (f) { f(); });
    if (RM) return;
    if (hero && y < vh * 1.5) {
      hbg.style.transform = 'translate3d(0,' + (y * 0.4) + 'px,0) scale(1.08)';
      hcopy.style.transform = 'translate3d(0,' + (-y * 0.15) + 'px,0)';
      hcopy.style.opacity = clamp(1 - y / (vh * 0.7), 0, 1);
    }
    if (!mob.matches) splits.forEach(function (sp) {
      var r = sp.getBoundingClientRect(), p = clamp((vh * 0.95 - r.top) / (r.height * 0.75), 0, 1), gap = (1 - p) * 14;
      var l = sp.querySelector('.c-split-reveal__half--l'), rt = sp.querySelector('.c-split-reveal__half--r'), card = sp.querySelector('.c-split-reveal__card');
      l.style.transform = 'translate3d(' + (-gap) + '%,0,0)'; rt.style.transform = 'translate3d(' + gap + '%,0,0)';
      [l, rt].forEach(function (h) { h.querySelector('img').style.transform = 'scale(' + (1.25 - p * 0.15) + ')'; });
      var c = clamp((p - 0.35) * 2.5, 0, 1);
      card.style.opacity = c; card.style.transform = 'translate(-50%,-50%) scale(' + (0.9 + c * 0.1) + ')';
    });
    $$('.c-experience-bento__tile img').forEach(function (im) { im.style.transform = 'translate3d(0,' + ((prog(im.parentNode) - 0.5) * -60) + 'px,0)'; });
  }
  var ticking = false;
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { frame(); ticking = false; }); } }, { passive: true });
  window.addEventListener('resize', frame); frame();

  // Compact city map: click a place to zoom, draw the route and show the card
  $$('.c-compact-map').forEach(function (sec) {
    var map = sec.querySelector('.c-compact-map__map'), zoom = map.querySelector('.c-compact-map__zoom'), card = map.querySelector('.c-compact-map__card'),
        route = map.querySelector('.c-compact-map__route path'), pois = $$('.c-compact-map__poi', map), dots = $$('.c-compact-map__dot', map),
        pics = $$('.c-compact-map__pre img', map), cx = parseFloat(zoom.getAttribute('data-cx')), cy = parseFloat(zoom.getAttribute('data-cy'));
    function select(i) {
      var p = pois[i], px = parseFloat(p.getAttribute('data-x')), py = parseFloat(p.getAttribute('data-y'));
      pois.forEach(function (x, k) { x.classList.toggle('is-active', k === i); }); dots.forEach(function (x, k) { x.classList.toggle('is-active', k === i); });
      if (!mob.matches) {
        var mx = (px + cx) / 2, my = (py + cy) / 2, sx = Math.abs(px - cx), sy = Math.abs(py - cy);
        var s = Math.max(1.1, Math.min(2.6, Math.min(54 / Math.max(sx, 8), 80 / Math.max(sy, 8))));
        var tx = Math.min(0, Math.max(100 - 100 * s, 31 - mx * s)), ty = Math.min(0, Math.max(100 - 100 * s, 50 - my * s));
        zoom.style.transform = 'translate(' + tx + '%,' + ty + '%) scale(' + s + ')';
      }
      route.setAttribute('d', 'M' + cx + ',' + (cy * 0.5625) + ' L' + px + ',' + (py * 0.5625));
      card.querySelector('.c-compact-map__cat').textContent = p.getAttribute('data-cat');
      card.querySelector('h3').textContent = p.getAttribute('data-name');
      card.querySelector('.c-compact-map__time b').textContent = p.getAttribute('data-time');
      card.querySelector('.c-compact-map__body p').textContent = p.getAttribute('data-text');
      var src = pics[i] && pics[i].getAttribute('src');
      card.querySelector('.c-compact-map__photo').innerHTML = src ? '<img src="' + src + '" alt="">' : '<div class="c-ph">[Photo to come]</div>';
      map.classList.add('is-zoomed');
    }
    function reset() {
      zoom.style.transform = ''; map.classList.remove('is-zoomed');
      pois.forEach(function (x) { x.classList.remove('is-active'); }); dots.forEach(function (x) { x.classList.remove('is-active'); });
    }
    pois.forEach(function (p, i) { p.addEventListener('click', function () { select(i); }); });
    map.querySelector('.c-compact-map__close').addEventListener('click', reset);
    map.querySelector('.c-compact-map__reset').addEventListener('click', reset);
    D.addEventListener('keydown', function (e) { if (e.key === 'Escape' && map.classList.contains('is-zoomed')) reset(); });
    var chips = $$('.c-compact-map__filters button', sec);
    chips.forEach(function (b) {
      b.addEventListener('click', function () {
        chips.forEach(function (x) { x.classList.toggle('is-active', x === b); });
        var f = b.getAttribute('data-filter');
        pois.forEach(function (p, k) { p.classList.toggle('is-dim', k >= 0 && f !== 'All' && p.getAttribute('data-cat') !== f); });
      });
    });
  });
})();

// 9. Flight globe (Why Cairns): a canvas globe of land dots with great-circle
//    routes from Cairns, filtered All / Domestic / International. Drag to
//    spin; the route list highlights and turns to each route.
//    Elementor: an HTML widget with this script. Reduced motion: no drift,
//    no moving planes, instant transitions.
(function () {
  'use strict';
  var RM = (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) || navigator.webdriver;
  var D = Math.PI / 180;
  function vec(lat, lon) { lat *= D; lon *= D; return [Math.cos(lat) * Math.cos(lon), Math.cos(lat) * Math.sin(lon), Math.sin(lat)]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function angDiff(a, b) { return ((a - b + 540) % 360) - 180; }
  function arcPts(a, b, n) {
    var w = Math.acos(Math.max(-1, Math.min(1, dot(a, b)))), s = Math.sin(w) || 1, h = 0.04 + 0.32 * w / Math.PI, out = [];
    for (var i = 0; i <= n; i++) {
      var t = i / n, k1 = Math.sin((1 - t) * w) / s, k2 = Math.sin(t * w) / s, r = 1 + h * Math.sin(Math.PI * t);
      out.push([(a[0] * k1 + b[0] * k2) * r, (a[1] * k1 + b[1] * k2) * r, (a[2] * k1 + b[2] * k2) * r]);
    }
    return out;
  }
  Array.prototype.forEach.call(document.querySelectorAll('.c-flight-globe'), function (sec) {
    var stage = sec.querySelector('.c-flight-globe__stage'), cv = stage && stage.querySelector('canvas'), dataEl = sec.querySelector('.c-flight-globe__data');
    if (!cv || !cv.getContext || !dataEl) return;
    var cfg = JSON.parse(dataEl.textContent), routes = cfg.routes, ctx = cv.getContext('2d');
    var hv = vec(cfg.home[0], cfg.home[1]), land = null, dpr = 1, font = getComputedStyle(sec).fontFamily;
    var VIEWS = { all: [152, -4, 1], intl: [150, 0, 1], dom: [138, -25, 1.9] };
    var view = { lon: 152, lat: -4, s: 1 }, target = { lon: 152, lat: -4, s: 1 };
    var filter = 'all', sel = -1, hover = -1, dragging = false, px = 0, py = 0, t0 = performance.now(), driftStart = 0, visible = false, raf = 0, started = false;
    routes.forEach(function (r, i) {
      r.v = vec(r.lat, r.lon); r.from = r.via >= 0 ? routes[r.via].v : hv;
      r.pts = arcPts(r.from, r.v, 72); r.p = 0; r.show = true; r.start = 0; r.ph = (i * 0.137) % 1;
    });
    var btns = sec.querySelectorAll('.c-flight-globe__filters button'), items = sec.querySelectorAll('.c-flight-globe__list li');
    stage.classList.add('is-live');

    fetch(stage.getAttribute('data-land')).then(function (r) { return r.json(); }).then(function (a) {
      land = new Float32Array(a.length / 2 * 3);
      for (var i = 0, j = 0; i < a.length; i += 2, j += 3) { var v = vec(a[i] / 10, a[i + 1] / 10); land[j] = v[0]; land[j + 1] = v[1]; land[j + 2] = v[2]; }
      if (!raf) draw(performance.now());
    }).catch(function () {});

    function size() {
      dpr = Math.min(2, window.devicePixelRatio || 1);
      var w = stage.clientWidth; cv.width = Math.round(w * dpr); cv.height = Math.round(w * dpr);
      if (!raf) draw(performance.now());
    }
    routes.forEach(function (r) { if (r.type === 'conn' && r.via >= 0) routes[r.via].hub = true; });
    // International also shows a domestic leg when it feeds an onward connection (Cairns > Sydney > Santiago)
    function show(r) { return filter === 'all' || (filter === 'dom' ? r.type === 'dom' : (r.type !== 'dom' || r.hub)); }
    function setFilter(f) {
      filter = f; sel = -1; var now = performance.now(), k = 0;
      routes.forEach(function (r) { var s = show(r); if (s && !r.show) r.start = now + (k++) * 60; r.show = s; });
      var v = VIEWS[f]; target.lon = v[0]; target.lat = v[1]; target.s = v[2]; driftStart = (now - t0) / 1000;
      Array.prototype.forEach.call(btns, function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-filter') === f ? 'true' : 'false'); });
      Array.prototype.forEach.call(items, function (li) { li.hidden = !(f === 'all' || li.getAttribute('data-type') === f); });
      markActive(); kick();
    }
    function focusRoute(i) {
      var r = routes[i], m = [r.from[0] + r.v[0], r.from[1] + r.v[1], r.from[2] + r.v[2]], l = Math.hypot(m[0], m[1], m[2]) || 1;
      target.lat = Math.asin(m[2] / l) / D; target.lon = Math.atan2(m[1], m[0]) / D;
      if (filter !== 'dom') target.s = r.type === 'dom' ? 1.5 : 1;
      driftStart = 1e9;
    }
    function markActive() {
      Array.prototype.forEach.call(sec.querySelectorAll('.c-flight-globe__list button'), function (b) { b.classList.toggle('is-active', +b.getAttribute('data-route') === sel); });
    }
    Array.prototype.forEach.call(btns, function (b) { b.addEventListener('click', function () { setFilter(b.getAttribute('data-filter')); }); });
    Array.prototype.forEach.call(sec.querySelectorAll('.c-flight-globe__list button'), function (b) {
      var i = +b.getAttribute('data-route');
      b.addEventListener('click', function () {
        if (sel === i) { sel = -1; var v = VIEWS[filter]; target.lon = v[0]; target.lat = v[1]; target.s = v[2]; driftStart = (performance.now() - t0) / 1000; }
        else { sel = i; focusRoute(i); }
        markActive(); kick();
      });
      b.addEventListener('mouseenter', function () { hover = i; kick(); });
      b.addEventListener('mouseleave', function () { hover = -1; kick(); });
      b.addEventListener('focus', function () { hover = i; kick(); });
      b.addEventListener('blur', function () { hover = -1; kick(); });
    });
    cv.addEventListener('pointerdown', function (e) { dragging = true; px = e.clientX; py = e.clientY; stage.classList.add('is-dragging', 'is-touched'); try { cv.setPointerCapture(e.pointerId); } catch (x) {} kick(); });
    cv.addEventListener('pointermove', function (e) {
      if (!dragging) return;
      var Rc = stage.clientWidth * 0.44 * view.s;
      view.lon -= (e.clientX - px) / Rc / D; view.lat = Math.max(-70, Math.min(70, view.lat + (e.clientY - py) / Rc / D));
      px = e.clientX; py = e.clientY; if (RM) draw(performance.now());
    });
    function endDrag() { if (!dragging) return; dragging = false; stage.classList.remove('is-dragging'); target.lon = view.lon; target.lat = view.lat; driftStart = (performance.now() - t0) / 1000 + 3; }
    cv.addEventListener('pointerup', endDrag); cv.addEventListener('pointercancel', endDrag);

    function kick() { if (RM) { routes.forEach(function (r) { r.p = r.show ? 1 : 0; }); view.lon = target.lon; view.lat = target.lat; view.s = target.s; draw(performance.now()); } else if (visible && !raf) raf = requestAnimationFrame(loop); }
    function loop(now) {
      raf = 0; if (!visible) return;
      var t = (now - t0) / 1000, k = 0.06, dt = t - driftStart, tl = target.lon;
      if (sel < 0 && filter !== 'dom' && dt > 0) tl += 30 * Math.sin(dt * 0.11);
      if (!dragging) { view.lon += angDiff(tl, view.lon) * k; view.lat += (target.lat - view.lat) * k; }
      view.s += (target.s - view.s) * k;
      routes.forEach(function (r) { r.p = r.show ? (now > r.start ? Math.min(1, r.p + 0.022) : r.p) : Math.max(0, r.p - 0.06); });
      draw(now);
      raf = requestAnimationFrame(loop);
    }
    function draw(now) {
      var w = cv.width, h = cv.height; if (!w) return;
      var cx = w / 2, cy = h / 2, R = w * 0.44 * view.s, t = (now - t0) / 1000;
      var la = view.lat * D, lo = view.lon * D, sla = Math.sin(la), cla = Math.cos(la), slo = Math.sin(lo), clo = Math.cos(lo);
      var C = [cla * clo, cla * slo, sla], E = [-slo, clo, 0], N = [-sla * clo, -sla * slo, cla];
      function P(p) { var x = dot(p, E), y = dot(p, N), z = dot(p, C); return [cx + R * x, cy - R * y, z, x * x + y * y]; }
      ctx.clearRect(0, 0, w, h);
      var g = ctx.createRadialGradient(cx - R * 0.35, cy - R * 0.4, R * 0.05, cx, cy, R);
      g.addColorStop(0, '#11618a'); g.addColorStop(0.7, '#023a59'); g.addColorStop(1, '#01263b');
      ctx.save(); ctx.shadowColor = 'rgba(127,227,239,.45)'; ctx.shadowBlur = 50 * dpr;
      ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.fillStyle = g; ctx.fill(); ctx.restore();
      if (land) {
        ctx.fillStyle = '#7FE3EF'; var ds = Math.max(1, Math.min(R * 0.0105, 3.4 * dpr)) / 2;
        for (var j = 0; j < land.length; j += 3) {
          var x = land[j] * E[0] + land[j + 1] * E[1], z = land[j] * C[0] + land[j + 1] * C[1] + land[j + 2] * C[2];
          if (z <= 0.02) continue;
          var y = land[j] * N[0] + land[j + 1] * N[1] + land[j + 2] * N[2];
          ctx.globalAlpha = 0.18 + 0.7 * z; ctx.beginPath(); ctx.arc(cx + R * x, cy - R * y, ds, 0, 6.2832); ctx.fill();
        }
        ctx.globalAlpha = 1;
      }
      var hi = hover >= 0 ? hover : sel;
      ctx.lineCap = 'round';
      routes.forEach(function (r, i) {
        if (r.p <= 0) return;
        var on = i === hi || (hi >= 0 && routes[hi].via === i && false), n = Math.max(1, Math.round(r.p * (r.pts.length - 1)));
        ctx.strokeStyle = on ? '#FC4C02' : r.type === 'dom' ? 'rgba(127,227,239,.95)' : r.type === 'conn' ? 'rgba(255,255,255,.5)' : 'rgba(255,255,255,.92)';
        ctx.lineWidth = (on ? 3 : r.type === 'conn' ? 1.2 : 1.8) * dpr * Math.min(1.4, view.s);
        ctx.setLineDash(r.type === 'conn' ? [4 * dpr, 5 * dpr] : []);
        ctx.beginPath(); var pen = false;
        for (var k = 0; k <= n; k++) {
          var q = P(r.pts[k]), vis = q[2] > 0 || q[3] > 1;
          if (vis) { if (pen) ctx.lineTo(q[0], q[1]); else ctx.moveTo(q[0], q[1]); pen = true; } else pen = false;
        }
        ctx.stroke(); ctx.setLineDash([]);
        if (!RM && r.p >= 1 && r.type !== 'conn') {
          var tt = (t * 0.28 + r.ph) % 1, q2 = P(r.pts[Math.round(tt * (r.pts.length - 1))]);
          if (q2[2] > 0 || q2[3] > 1) { ctx.fillStyle = on ? '#FC4C02' : '#fff'; ctx.globalAlpha = Math.sin(Math.PI * tt); ctx.beginPath(); ctx.arc(q2[0], q2[1], 2.6 * dpr, 0, Math.PI * 2); ctx.fill(); ctx.globalAlpha = 1; }
        }
      });
      ctx.textBaseline = 'middle';
      routes.forEach(function (r, i) {
        if (r.p < 0.95) return;
        var q = P(r.v); if (q[2] < 0.12) return;
        var on = i === hi;
        if (r.type === 'dom' && view.s < 1.35 && !on && !(r.hub && filter === 'intl')) { ctx.fillStyle = '#7FE3EF'; ctx.beginPath(); ctx.arc(q[0], q[1], 2.4 * dpr, 0, Math.PI * 2); ctx.fill(); return; }
        ctx.globalAlpha = Math.min(1, (q[2] - 0.12) * 5);
        ctx.fillStyle = on ? '#FC4C02' : r.type === 'dom' ? '#7FE3EF' : '#fff';
        ctx.beginPath(); ctx.arc(q[0], q[1], (on ? 4.5 : r.type === 'conn' ? 2.2 : 3.2) * dpr, 0, Math.PI * 2); ctx.fill();
        var label = r.n.toUpperCase() + (on && r.time ? '  ' + r.time : '');
        ctx.font = (on ? '800 ' : '700 ') + Math.round((on ? 13 : r.type === 'conn' ? 10 : 11) * dpr) + 'px ' + font;
        var left = q[0] > cx + R * 0.55, tw = ctx.measureText(label).width, lx = left ? q[0] - 8 * dpr - tw : q[0] + 8 * dpr, ly = q[1] + (r.side === 'b' ? 12 : r.side === 't' ? -12 : 0) * dpr;
        if (on) { ctx.fillStyle = 'rgba(0,37,58,.85)'; ctx.fillRect(lx - 5 * dpr, ly - 10 * dpr, tw + 10 * dpr, 20 * dpr); }
        ctx.fillStyle = on ? '#fff' : r.type === 'conn' ? 'rgba(255,255,255,.7)' : 'rgba(255,255,255,.95)';
        ctx.fillText(label, lx, ly);
        ctx.globalAlpha = 1;
      });
      var hubs = {};
      routes.forEach(function (r) {
        if (r.type !== 'conn' || r.p < 0.95 || r.via < 0 || hubs[r.via]) return;
        var hr = routes[r.via]; if (hr.p >= 0.95) return;
        hubs[r.via] = 1; var q = P(hr.v); if (q[2] < 0.12) return;
        ctx.fillStyle = 'rgba(255,255,255,.75)'; ctx.beginPath(); ctx.arc(q[0], q[1], 2.6 * dpr, 0, Math.PI * 2); ctx.fill();
        ctx.font = '700 ' + Math.round(10 * dpr) + 'px ' + font; ctx.fillText(hr.n.toUpperCase(), q[0] + 8 * dpr, q[1]);
      });
      var hq = P(hv);
      if (hq[2] > 0) {
        if (!RM) { var pr = (t % 1.8) / 1.8; ctx.strokeStyle = 'rgba(252,76,2,' + (1 - pr) + ')'; ctx.lineWidth = 2 * dpr; ctx.beginPath(); ctx.arc(hq[0], hq[1], (6 + pr * 18) * dpr, 0, Math.PI * 2); ctx.stroke(); }
        ctx.fillStyle = '#FC4C02'; ctx.beginPath(); ctx.arc(hq[0], hq[1], 6 * dpr, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = '#fff'; ctx.lineWidth = 2 * dpr; ctx.stroke();
        ctx.font = '800 ' + Math.round(15 * dpr) + 'px ' + font; var cw = ctx.measureText('CAIRNS').width;
        var bx = hq[0] - cw - 26 * dpr; if (bx < 4 * dpr) bx = hq[0] + 10 * dpr;
        ctx.fillStyle = '#FC4C02'; ctx.fillRect(bx, hq[1] + 8 * dpr, cw + 16 * dpr, 24 * dpr);
        ctx.fillStyle = '#fff'; ctx.fillText('CAIRNS', bx + 8 * dpr, hq[1] + 20 * dpr);
      }
    }
    size(); window.addEventListener('resize', size);
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        visible = es[0].isIntersecting;
        if (visible && !started) { started = true; var now = performance.now(); routes.forEach(function (r, i) { r.p = 0; r.start = now + 300 + i * 70; }); }
        kick();
      }, { threshold: 0.05 }).observe(stage);
    } else { visible = true; kick(); }
    if (RM) kick();
  });
})();

// 10. Experiential Burii band: cinders (same canvas animation as the Burii page),
//     slow fire photo, floating dish photos, reveal.
//     Elementor: Motion Effects covers the photos; the cinders need this in an HTML widget.
(function () {
  'use strict';
  var bands = document.querySelectorAll('.c-burii-band');
  if (!bands.length || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var mob = window.matchMedia('(max-width: 767px)'), rot = [-4, 3, -2];
  // Cinders: glowing particles that drift up and flicker, drawn on a canvas sized to the band
  function cinders(host, layer, count) {
    var c = document.createElement('canvas'); layer.appendChild(c);
    var ctx = c.getContext('2d'), W, H, dpr = Math.min(window.devicePixelRatio || 1, 2), ps = [];
    function size() { W = host.offsetWidth; H = host.offsetHeight; c.width = W * dpr; c.height = H * dpr; c.style.width = W + 'px'; c.style.height = H + 'px'; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    function spawn(p, fresh) { p.x = Math.random() * W; p.y = fresh ? Math.random() * H : H + 20; p.r = Math.random() * 2.6 + 0.8; p.vy = -(Math.random() * 0.7 + 0.25) * (p.r / 2); p.vx = (Math.random() - 0.5) * 0.3; p.life = Math.random() * Math.PI * 2; p.hue = Math.random(); return p; }
    size(); for (var i = 0; i < count; i++) ps.push(spawn({}, true)); window.addEventListener('resize', size);
    var visible = true; if ('IntersectionObserver' in window) new IntersectionObserver(function (e) { visible = e[0].isIntersecting; }).observe(host);
    (function tick() {
      if (visible) {
        ctx.clearRect(0, 0, W, H); ctx.globalCompositeOperation = 'lighter';
        for (var i = 0; i < ps.length; i++) {
          var p = ps[i]; p.life += 0.03; p.x += p.vx + Math.sin(p.life) * 0.35; p.y += p.vy; if (p.y < -20) spawn(p, false);
          var a = Math.max(0, Math.min(1, p.y / H)) * 0.9 * (0.6 + 0.4 * Math.sin(p.life * 1.7)), col = p.hue > 0.5 ? '255,181,71' : '252,110,30';
          var g = ctx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * 4);
          g.addColorStop(0, 'rgba(255,230,170,' + a + ')'); g.addColorStop(0.25, 'rgba(' + col + ',' + a * 0.8 + ')'); g.addColorStop(1, 'rgba(' + col + ',0)');
          ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p.x, p.y, p.r * 4, 0, Math.PI * 2); ctx.fill();
        }
      }
      requestAnimationFrame(tick);
    })();
  }
  Array.prototype.forEach.call(bands, function (b) { var l = b.querySelector('.c-burii-band__embers'); if (l) cinders(b, l, parseInt(l.getAttribute('data-count'), 10) || 70); });
  if ('IntersectionObserver' in window) {
    document.documentElement.classList.add('has-motion');
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { threshold: 0.15 });
    Array.prototype.forEach.call(document.querySelectorAll('.c-burii-band__copy > *'), function (el, i) { el.classList.add('u-reveal'); el.style.transitionDelay = (i % 6) * 90 + 'ms'; io.observe(el); });
  }
  function frame() {
    var vh = window.innerHeight;
    Array.prototype.forEach.call(bands, function (b) {
      var r = b.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return;
      var p = (vh - r.top) / (vh + r.height) - 0.5;
      b.querySelector('.c-burii-band__bg').style.transform = 'translate3d(0,' + (p * -140) + 'px,0)';
      if (mob.matches) return;
      Array.prototype.forEach.call(b.querySelectorAll('.c-burii-band__dish'), function (d, i) {
        var s = parseFloat(d.getAttribute('data-speed')) || 0.2;
        d.style.transform = 'translate3d(0,' + (p * -600 * s) + 'px,0) rotate(' + (rot[i] * (1 - p)) + 'deg)';
      });
    });
  }
  var ticking = false;
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { frame(); ticking = false; }); } }, { passive: true });
  window.addEventListener('resize', frame); frame();
})();

// 11. Give back: the turtle swims up past the reef to the shore as the band
//     scrolls through; the reef colours in and a rainforest tree grows at the end.
//     Elementor: keep this with the two SVGs in HTML widgets.
(function () {
  'use strict';
  var bands = document.querySelectorAll('.c-give-back');
  if (!bands.length) return;
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function clamp(v) { return Math.max(0, Math.min(1, v)); }
  Array.prototype.forEach.call(bands, function (band) {
    var path = band.querySelector('.c-give-back__trail'), swum = band.querySelector('.c-give-back__swum'),
        mover = band.querySelector('.c-give-back__mover'), marks = band.querySelectorAll('.c-give-back__mark'),
        reef = band.querySelector('.c-give-back__reef'), stage = band.querySelector('.c-give-back__svg'), pin = band.querySelector('.c-give-back__pin'),
        trees = band.querySelectorAll('.c-give-back__grow'), sprout = band.querySelector('.c-give-back__sprout');
    if (!path || !path.getTotalLength) return;
    var len = path.getTotalLength();
    // where along the path each sea stop sits (0 to 1); the land stop is the end of the path
    var at = Array.prototype.map.call(marks, function (m) {
      var tr = m.transform.baseVal.consolidate().matrix, best = 0, bd = 1e9;
      for (var s = 0; s <= 200; s++) { var p = path.getPointAtLength(len * s / 200), d = Math.pow(p.x - tr.e, 2) + Math.pow(p.y - tr.f, 2); if (d < bd) { bd = d; best = s / 200; } }
      return best;
    });
    at.push(0.97);
    swum.style.strokeDasharray = len;
    function light(i, on) { band.querySelectorAll('[data-stop="' + (i + 1) + '"]').forEach(function (el) { el.classList.toggle('is-lit', on); }); }
    function place(k, g) {
      var a = path.getPointAtLength(len * k), b = path.getPointAtLength(Math.min(len, len * k + 2)), c = path.getPointAtLength(Math.max(0, len * k - 2));
      var ang = Math.atan2(b.y - c.y, b.x - c.x) * 180 / Math.PI + 90;
      mover.setAttribute('transform', 'translate(' + a.x.toFixed(1) + ' ' + a.y.toFixed(1) + ') rotate(' + ang.toFixed(1) + ') scale(1.35)');
      swum.style.strokeDashoffset = len * (1 - k);
      at.forEach(function (f, i) { light(i, k >= f - 0.02); });
      if (reef) reef.classList.toggle('is-lit', k >= at[1] - 0.04);
      // tree growth runs on after the turtle surfaces (g: 0 to 1)
      if (sprout) sprout.style.setProperty('--sp', clamp(g * 4).toFixed(3));
      trees.forEach(function (tr, i) { var d = [0.05, 0.25, 0.35, 0.45, 0.55][i] || 0.5; tr.style.setProperty('--g', clamp((g - d) / 0.45).toFixed(3)); });
    }
    if (RM) { place(1, 1); return; }
    var ticking = false;
    function frame() {
      var vh = window.innerHeight, k, g;
      if (getComputedStyle(pin).position === 'sticky') {
        // desktop: the band is pinned; progress runs over its extra height
        var r = band.getBoundingClientRect(), p = clamp(-r.top / Math.max(1, r.height - vh));
        k = clamp(p / 0.68); g = clamp((p - 0.7) / 0.24);
      } else {
        // tablet and mobile: driven by where the scene sits in the viewport
        var s = stage.getBoundingClientRect();
        k = clamp((vh * 0.9 - s.top) / (vh * 0.65)); g = clamp((vh * 0.25 - s.top) / (vh * 0.2));
      }
      place(k, g);
      ticking = false;
    }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
    window.addEventListener('resize', frame); frame();
  });
})();

// 12. Experiential Rooms and spaces: building tour, space finder, space rail,
//     VR portal. Elementor: each part can live in its own HTML widget.
(function () {
  'use strict';
  var D = document;
  if (!D.querySelector('.c-building-tour, .c-space-finder, .c-space-rail, .c-vr-portal, .c-download-cards')) return;
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches, mob = window.matchMedia('(max-width: 767px)');
  function $$(s, c) { return Array.prototype.slice.call((c || D).querySelectorAll(s)); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function prog(el) { var r = el.getBoundingClientRect(), vh = window.innerHeight; return (vh - r.top) / (vh + r.height); }
  function fmt(n) { return n.toLocaleString('en-AU'); }
  if (!RM) D.documentElement.classList.add('has-motion');

  // Reveal on scroll
  if (!RM && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { threshold: 0.12 });
    $$('.c-building-tour .c-section-head > div, .c-space-finder .c-section-head > div, .c-space-finder__panel, .c-space-finder__room, .c-space-rail .c-section-head > div, .c-space-rail__card, .c-vr-portal__copy > *, .c-download-cards .c-section-head > div, .c-download-cards__card').forEach(function (el) {
      if (el.classList.contains('u-reveal')) return;
      var i = Array.prototype.indexOf.call(el.parentNode.children, el); el.classList.add('u-reveal'); el.style.transitionDelay = Math.min(i, 6) * 80 + 'ms'; io.observe(el);
    });
  }

  // Building tour
  var tours = $$('.c-building-tour').map(function (sec) {
    var items = $$('.c-building-tour__item', sec), pins = $$('.c-building-tour__pin', sec), model = sec.querySelector('.c-building-tour__model'),
        card = sec.querySelector('.c-building-tour__card'), pre = $$('.c-building-tour__pre img', sec), shapes = $$('.c-building-tour__area', sec), cur = -1, manual = 0;
    function set(i, user) {
      if (user) manual = Date.now() + 1200;
      if (i === cur) return; cur = i; card.classList.remove('is-min');
      items.forEach(function (x, k) { x.classList.toggle('is-active', k === i); x.setAttribute('aria-pressed', k === i); });
      pins.forEach(function (p, k) { p.classList.toggle('is-active', k === i); });
      shapes.forEach(function (p) { p.classList.toggle('is-active', +p.getAttribute('data-i') === i); });
      model.style.transformOrigin = pins[i].style.left + ' ' + pins[i].style.top; model.classList.add('is-zoomed');
      var it = items[i];
      function fill() {
        card.querySelector('img').src = pre[i].getAttribute('src');
        card.querySelector('.c-building-tour__cap').innerHTML = it.getAttribute('data-cap');
        card.querySelector('h3').textContent = it.querySelector('b').textContent;
        card.querySelector('p').textContent = it.getAttribute('data-text');
        card.querySelector('.c-building-tour__caps').innerHTML = JSON.parse(it.getAttribute('data-rows')).map(function (r) { return '<div><strong>' + r[1] + '</strong><span>' + r[0] + '</span></div>'; }).join('');
        var a = card.querySelector('a'); if (a) a.setAttribute('href', it.getAttribute('data-href'));
        card.classList.remove('is-swapping');
      }
      if (RM) fill(); else { card.classList.add('is-swapping'); setTimeout(fill, 250); }
    }
    items.forEach(function (x, i) { x.addEventListener('click', function () { set(i, true); if (mob.matches) sec.querySelector('.c-building-tour__stage').scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }); }); });
    // clicking the active pin again minimises the card; clicking it once more brings it back
    pins.forEach(function (p, i) { p.addEventListener('click', function () { if (i === cur) { manual = Date.now() + 1200; card.classList.toggle('is-min'); } else set(i, true); }); });
    shapes.forEach(function (p) { p.addEventListener('click', function () { var i = +p.getAttribute('data-i'); if (i === cur) { manual = Date.now() + 1200; card.classList.toggle('is-min'); } else set(i, true); }); });
    set(0);
    return function () {
      if (mob.matches || Date.now() < manual) return;
      var vh = window.innerHeight, best = -1, bd = 1e9;
      items.forEach(function (x, i) { var r = x.getBoundingClientRect(), d = Math.abs(r.top + 40 - vh * 0.45); if (r.bottom > 0 && r.top < vh && d < bd) { bd = d; best = i; } });
      if (best >= 0) set(best);
    };
  });

  // Space finder
  $$('.c-space-finder').forEach(function (sec) {
    var range = sec.querySelector('input[type=range]'), out = sec.querySelector('output'), rooms = $$('.c-space-finder__room', sec),
        btns = $$('.c-space-finder__layouts button', sec), cta = sec.querySelector('.c-space-finder__panel .c-btn'), layout = 'banquet';
    btns.forEach(function (b) { if (b.getAttribute('aria-pressed') === 'true') layout = b.getAttribute('data-layout'); });
    function guests() { return Math.max(10, Math.round(10 * Math.pow(250, +range.value / 1000) / 10) * 10); }
    function render() {
      var g = guests(), caps = rooms.map(function (r) { return +r.getAttribute('data-' + layout) || 0; }), mx = Math.max.apply(null, caps) * 1.08 || 1, fits = 0;
      out.textContent = fmt(g);
      var pct = +range.value / 10; sec.querySelector('.c-space-finder__range b').style.width = pct + '%'; sec.querySelector('.c-space-finder__range i').style.left = pct + '%';
      rooms.forEach(function (r, k) {
        var c = caps[k], ok = c >= g; if (ok) fits++;
        r.classList.toggle('is-out', !ok);
        r.querySelector('.c-space-finder__bar b').style.width = (c / mx * 100) + '%';
        r.querySelector('.c-space-finder__bar i').style.left = Math.min(100, g / mx * 100) + '%';
        r.querySelector('.c-space-finder__meta').textContent = c ? fmt(c) + ' ' + layout + (c >= g * 1.8 ? ' · room to spare' : '') : 'Not offered for ' + layout;
        r.querySelector('.c-space-finder__tag').textContent = ok ? 'Fits ' + fmt(g) : 'Too small';
      });
      sec.querySelector('.c-space-finder__count').innerHTML = '<b>' + fits + (fits === 1 ? ' space' : ' spaces') + '</b> fit ' + fmt(g) + ' guests at ' + layout + '.' + (fits ? '' : ' Talk to us about a multi-space plan.');
      if (cta) { var h = cta.getAttribute('href').split('?')[0]; cta.setAttribute('href', h + '?guests=' + g + '&layout=' + layout); }
    }
    range.addEventListener('input', render);
    btns.forEach(function (b) { b.addEventListener('click', function () { layout = b.getAttribute('data-layout'); btns.forEach(function (x) { x.setAttribute('aria-pressed', x === b); }); render(); }); });
    render();
  });

  // Space rail: drag, arrows, progress
  $$('.c-space-rail').forEach(function (sec) {
    var track = sec.querySelector('.c-space-rail__track'), bar = sec.querySelector('.c-space-rail__progress b');
    function p() { var m = track.scrollWidth - track.clientWidth; bar.style.width = (m > 0 ? 18 + 82 * track.scrollLeft / m : 100) + '%'; }
    track.addEventListener('scroll', p, { passive: true }); window.addEventListener('resize', p); p();
    function by(d) { var c = track.querySelector('.c-space-rail__card'); track.scrollBy({ left: d * (c.offsetWidth + 20), behavior: RM ? 'auto' : 'smooth' }); }
    var pv = sec.querySelector('.c-space-rail__prev'), nx = sec.querySelector('.c-space-rail__next');
    if (pv) pv.addEventListener('click', function () { by(-1); }); if (nx) nx.addEventListener('click', function () { by(1); });
    track.addEventListener('keydown', function (e) { if (e.key === 'ArrowRight') { e.preventDefault(); by(1); } if (e.key === 'ArrowLeft') { e.preventDefault(); by(-1); } });
    var down = false, sx = 0, sl = 0, moved = false;
    track.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; moved = false; sx = e.clientX; sl = track.scrollLeft; track.classList.add('is-dragging'); });
    window.addEventListener('pointermove', function (e) { if (!down) return; var dx = e.clientX - sx; if (Math.abs(dx) > 4) moved = true; track.scrollLeft = sl - dx; });
    window.addEventListener('pointerup', function () { if (down) { down = false; track.classList.remove('is-dragging'); } });
    track.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } }, true);
    track.addEventListener('dragstart', function (e) { e.preventDefault(); });
  });

  // Scroll: building tour auto-select, VR portal opening
  var portals = $$('.c-vr-portal');
  function frame() {
    tours.forEach(function (f) { f(); });
    if (RM) return;
    portals.forEach(function (sec) {
      var k = clamp((prog(sec) - 0.15) / 0.6, 0, 1);
      sec.querySelector('.c-vr-portal__window').style.transform = 'scale(' + (0.55 + k * (mob.matches ? 2.2 : 2.6)) + ')';
      sec.querySelector('.c-vr-portal__ring').style.opacity = 1 - k * 1.4;
    });
  }
  var ticking = false;
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { frame(); ticking = false; }); } }, { passive: true });
  window.addEventListener('resize', frame); frame();
})();

// 13. Experiential Menus: hero parallax, drifting gallery, reveals.
//     Elementor: Motion Effects covers the hero; the gallery rows need this as an HTML widget.
(function () {
  'use strict';
  var D = document;
  if (!D.querySelector('.c-hero-immersive, .c-intro-points, .c-provenance, .c-chef-statement, .c-drift-gallery')) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var mob = window.matchMedia('(max-width: 767px)');
  function $$(s) { return Array.prototype.slice.call(D.querySelectorAll(s)); }
  D.documentElement.classList.add('has-motion');
  // Hero: a gentle settle on load (photo eases in, copy rises in turn); CSS keyframes, so it runs once and never depends on scroll
  if (!navigator.webdriver && D.querySelector('.c-hero-immersive')) D.documentElement.classList.add('hero-load');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }); }, { threshold: 0.15 });
    $$('.c-intro-points__top > *, .c-intro-points__grid > div, .c-provenance__grid > *, .c-provenance__tile, .c-chef-statement__grid > *, .c-drift-gallery__head > *').forEach(function (el) {
      if (el.classList.contains('u-reveal')) return;
      var i = Array.prototype.indexOf.call(el.parentNode.children, el); el.classList.add('u-reveal'); el.style.transitionDelay = Math.min(i, 4) * 120 + 'ms'; io.observe(el);
    });
  }
  var heroBg = D.querySelector('.c-hero-immersive__bg'), gals = $$('.c-drift-gallery');
  function frame() {
    var vh = window.innerHeight;
    if (heroBg) { var r = heroBg.parentNode.getBoundingClientRect(); if (r.bottom > 0) heroBg.style.transform = 'translate3d(0,' + (-r.top * 0.08).toFixed(1) + 'px,0)'; }
    if (mob.matches) return;
    gals.forEach(function (g) {
      var r = g.getBoundingClientRect(); if (r.bottom < 0 || r.top > vh) return;
      var p = Math.min(Math.max((vh - r.top) / (vh + r.height), 0), 1);
      g.querySelector('.c-drift-gallery__row--a').style.transform = 'translateX(' + (-p * 420) + 'px)';
      g.querySelector('.c-drift-gallery__row--b').style.transform = 'translateX(' + ((p - 1) * 420) + 'px)';
    });
  }
  var ticking = false;
  window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(function () { frame(); ticking = false; }); } }, { passive: true });
  window.addEventListener('resize', frame); frame();
})();

// 360 tour embed: load the tour only when the visitor presses Start
(function () {
  document.querySelectorAll('.c-tour-embed__start').forEach(function (b) {
    b.addEventListener('click', function () {
      var frame = b.closest('.c-tour-embed__frame'), f = frame.querySelector('iframe'), cover = frame.querySelector('.c-tour-embed__cover');
      f.src = f.getAttribute('data-src'); frame.classList.add('is-playing');
      setTimeout(function () { cover.remove(); f.focus(); }, 500);
    });
  });
})();

// Local produce map: select a place on the map (or step through) to show its produce
(function () {
  document.querySelectorAll('.c-produce-atlas').forEach(function (sec) {
    var pins = [].slice.call(sec.querySelectorAll('.c-produce-atlas__pin')), places = [].slice.call(sec.querySelectorAll('.c-produce-atlas__place')),
        sel = sec.querySelector('.c-produce-atlas__select'), route = sec.querySelector('.c-produce-atlas__route'), panel = sec.querySelector('.c-produce-atlas__panel'), cur = 0;
    function set(i, scroll) {
      cur = (i + pins.length) % pins.length;
      pins.forEach(function (p, j) { p.classList.toggle('is-active', j === cur); p.setAttribute('aria-pressed', j === cur ? 'true' : 'false'); });
      places.forEach(function (a, j) { a.hidden = j !== cur; });
      sel.value = cur;
      route.setAttribute('x2', pins[cur].dataset.x); route.setAttribute('y2', pins[cur].dataset.y);
      route.classList.remove('is-drawn'); void route.getBoundingClientRect(); route.classList.add('is-drawn');
      if (scroll && window.matchMedia('(max-width: 900px)').matches) panel.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
    pins.forEach(function (p, j) { p.addEventListener('click', function () { set(j, true); }); });
    sel.addEventListener('change', function () { set(+sel.value, false); });
    sec.querySelectorAll('.c-produce-atlas__step').forEach(function (b) { b.addEventListener('click', function () { set(cur + (+b.dataset.step), false); }); });
  });
})();

/* YouTube videos: load the player only when the visitor presses play (youtube-nocookie, no tracking until then). */
(function () {
  document.querySelectorAll('.c-video__frame--yt').forEach(function (f) {
    var b = f.querySelector('.c-video__play');
    if (!b) return;
    b.addEventListener('click', function () {
      var i = document.createElement('iframe');
      i.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(f.getAttribute('data-yt')) + '?autoplay=1&rel=0';
      i.title = f.getAttribute('data-yt-title') || 'Video';
      i.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
      i.referrerPolicy = 'strict-origin-when-cross-origin';
      i.allowFullscreen = true;
      f.innerHTML = ''; f.appendChild(i); f.classList.add('is-playing');
    });
  });
})();
