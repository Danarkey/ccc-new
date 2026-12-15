/* Audio visual page: channel strip, projector beams, PTZ readout, meters, room lighting and stream tiles. Loaded on plan/audio-visual only. */
(function () {
  var D = document, RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  D.documentElement.classList.add('js');
  function $(s, c) { return (c || D).querySelector(s); }
  function $$(s, c) { return [].slice.call((c || D).querySelectorAll(s)); }
  function cl(v) { return Math.max(0, Math.min(1, v)); }
  function prog(el) { var r = el.getBoundingClientRect(), vh = innerHeight; return cl((vh - r.top) / (vh + r.height)); }
  function inView(el) { var r = el.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; }

  // Reveals
  var rv = $$('.ah .wrap > *, .ch .k, .ch h2, .ch .lead, .spec, .svc .c, .mat, .faqchips span, .endcta .wrap > div');
  rv.forEach(function (el) { el.classList.add('rv'); });
  if (RM || !('IntersectionObserver' in window)) rv.forEach(function (e) { e.classList.add('in'); });
  else { var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .15 }); rv.forEach(function (e) { io.observe(e); }); }

  // Hero timecode
  var tc = $('.tc'), f = ((42 * 60 + 17) * 25) + 8;
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  if (tc && !RM) setInterval(function () { f++; var s = Math.floor(f / 25); tc.textContent = '00:' + pad(Math.floor(s / 60) % 60) + ':' + pad(s % 60) + ':' + pad(f % 25); }, 40);

  // Channel strip: active channel + level bars
  var links = $$('.strip a'), chans = links.map(function (a) { return D.querySelector(a.getAttribute('href')); });
  // Light: swatches + hex input
  var tint = $('.wash .tint'), hex = $('#hex'), sws = $$('.sw button');
  function setColour(h) { if (tint) tint.style.background = h; sws.forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-hex').toLowerCase() === h.toLowerCase()); }); if (hex) { hex.value = h.toUpperCase(); hex.classList.remove('bad'); } }
  sws.forEach(function (b) { b.addEventListener('click', function () { setColour(b.getAttribute('data-hex')); }); });
  var form = $('.hexin');
  if (form) form.addEventListener('submit', function () {
    var v = hex.value.trim(); if (v[0] !== '#') v = '#' + v;
    if (/^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(v)) setColour(v); else hex.classList.add('bad');
  });
  if (hex) hex.addEventListener('input', function () { var v = hex.value.trim(); if (v[0] !== '#') v = '#' + v; if (/^#[0-9a-f]{6}$/i.test(v)) setColour(v); });

  if (RM) return;

  // Screen: beams fade up and blend
  var scr = $('.scr'), beams = scr ? $$('.beam', scr) : [], pjs = scr ? $$('.pj', scr) : [], dim = scr && $('.dim', scr);
  // Camera: slow PTZ move
  var vf = $('.vf'), vfi = vf && $('img', vf), pan = $('.pan'), tilt = $('.tilt'), zoom = $('.zoom');
  // Sound meters
  var snd = $('.snd'), meters = snd ? $$('.meters s', snd) : [], lv = meters.map(function () { return 50; });
  // Stream tiles
  var tiles = $$('.tiles > div:not(.live)'); tiles.forEach(function (t) { t.classList.add('off'); });

  function onScroll() {
    var vh = innerHeight, act = 0;
    chans.forEach(function (c, i) { if (c && c.getBoundingClientRect().top < vh * 0.45) act = i; });
    links.forEach(function (a, i) { a.classList.toggle('on', i === act); });
    if (scr) {
      var p = cl((prog(scr) - 0.18) / 0.45);
      beams.forEach(function (b, i) { b.style.opacity = cl(p * 3 - i); });
      pjs.forEach(function (j, i) { var k = cl(p * 3 - i); j.style.opacity = 0.2 + 0.8 * k; j.style.transform = 'translateY(' + ((1 - k) * 10) + 'px)'; });
      if (dim) dim.style.transform = 'scaleX(' + (0.3 + 0.7 * cl(p * 1.4)) + ')';
    }
    if (vf) {
      var q = prog(vf), z = 1 + q * 0.35, pa = (q - 0.5) * 24, ti = (0.5 - q) * 8;
      vfi.style.transform = 'scale(' + z.toFixed(3) + ') translate(' + (-pa * 0.6).toFixed(1) + 'px,' + (ti * 2).toFixed(1) + 'px)';
      pan.textContent = 'PAN ' + (pa >= 0 ? '+' : '') + pa.toFixed(0) + '°';
      tilt.textContent = 'TILT ' + (ti >= 0 ? '+' : '') + ti.toFixed(0) + '°';
      zoom.textContent = 'ZOOM ' + (1 + q * 3.5).toFixed(1) + '×';
    }
    var hy = $('.tiles');
    if (hy) { var tp = cl((prog(hy) - 0.15) / 0.4); tiles.forEach(function (t, i) { t.classList.toggle('off', tp * tiles.length < i + 0.5); }); }
  }
  var tk = false; addEventListener('scroll', function () { if (!tk) { tk = true; requestAnimationFrame(function () { tk = false; onScroll(); }); } }, { passive: true });
  addEventListener('resize', onScroll); onScroll();

  // Meters and strip level bars bounce while visible
  var stripBars = $$('.strip a i s');
  setInterval(function () {
    if (snd && inView(snd)) meters.forEach(function (m, i) { lv[i] = Math.max(20, Math.min(96, lv[i] * 0.55 + (35 + Math.random() * 65) * 0.45)); m.style.height = lv[i].toFixed(0) + '%'; });
    stripBars.forEach(function (s) { s.style.height = (25 + Math.random() * 75).toFixed(0) + '%'; });
  }, 110);
})();
