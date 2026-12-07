/* Cairns Convention Centre: site behaviour
   Kept deliberately small. Each block maps to something Elementor does natively:
   1. Mobile menu + dropdowns  -> Nav Menu widget
   2. Tabs                     -> Tabs widget (room browser, capacity selector)
   3. Filter pills             -> Loop Grid + Taxonomy Filter
   4. View toggle              -> Loop Grid layout switch (or two Loop Grids in tabs)
   5. Space finder slider      -> custom code or a filter plugin (flagged for the build)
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
