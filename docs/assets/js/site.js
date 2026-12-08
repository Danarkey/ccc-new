/* Cairns Convention Centre: site behaviour
   Kept deliberately small. Each block maps to something Elementor does natively:
   1. Mobile menu + dropdowns  -> Nav Menu widget
   2. Tabs                     -> Tabs widget (room browser, capacity selector)
   3. Filter pills             -> Loop Grid + Taxonomy Filter
   4. View toggle              -> Loop Grid layout switch (or two Loop Grids in tabs)
   5. Space finder slider      -> custom code or a filter plugin (flagged for the build)
   6. Homepage scroll reveal   -> Motion Effects > Entrance animation
   7. Experiential components (Plan) -> Motion Effects + small HTML widget (picker, chapter bar)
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
