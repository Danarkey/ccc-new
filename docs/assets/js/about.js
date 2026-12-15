/* About us page: scroll fly-in hero and section reveals. Loaded on about only. */
(function () {
  var D = document, RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  D.documentElement.classList.add('js');
  function $(s, c) { return (c || D).querySelector(s); }
  function $$(s, c) { return [].slice.call((c || D).querySelectorAll(s)); }
  function cl(v) { return Math.max(0, Math.min(1, v)); }
  function ease(k) { return k < .5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2; }

  var fz = $('.fz'), layers = $$('.fz-layer'), copies = $$('.fz-copy'), steps = $$('.fz-steps span'), alt = $('.fz-alt'), bar = $('.fz-bar s'), cue = $('.fz-cue');
  var ALT = [10000, 2000, 200, 0];
  function setStage(i) {
    copies.forEach(function (c, k) { c.classList.toggle('on', k === i); });
    steps.forEach(function (s, k) { s.classList.toggle('on', k === i); });
  }
  setStage(0);

  // Reveals
  var rv = $$('.facts .wrap > div:first-child > *, .facts .n div, .team .wrap > *, .team .c, .unite .wrap > div:first-child > *, .rap .wrap > *, .lg .wrap > div > *, .lg .n div, .more .wrap > *, .more a, .endb .wrap > div');
  rv.forEach(function (el, i) { el.classList.add('rv'); el.style.transitionDelay = (i % 5) * 70 + 'ms'; });
  if (RM || !('IntersectionObserver' in window)) rv.forEach(function (e) { e.classList.add('in'); });
  else { var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { threshold: .12 }); rv.forEach(function (e) { io.observe(e); }); }

  // Count-ups for the fact and network numbers
  var nums = $$('.facts .n b, .lg .n b, .rap .n b').filter(function (b) { return /\d/.test(b.textContent); });
  if (!RM && 'IntersectionObserver' in window) {
    var co = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return; co.unobserve(e.target);
        var el = e.target, txt = el.textContent, m = txt.match(/[\d,]+/), to = parseInt(m[0].replace(/,/g, ''), 10), pre = txt.slice(0, m.index), post = txt.slice(m.index + m[0].length), st = null;
        function step(ts) { if (!st) st = ts; var k = cl((ts - st) / 1400); k = 1 - Math.pow(1 - k, 3); el.textContent = pre + Math.round(to * k).toLocaleString('en-AU') + post; if (k < 1) requestAnimationFrame(step); }
        requestAnimationFrame(step);
      });
    }, { threshold: .6 });
    nums.forEach(function (n) { co.observe(n); });
  }

  if (RM) return;

  var stack = $$('.facts .stack .fig'), facts = $('.facts'), rapImg = $('.rap > img'), rap = $('.rap');
  function onScroll() {
    var vh = innerHeight;
    if (fz) {
      var r = fz.getBoundingClientRect(), total = r.height - vh, p = cl(-r.top / total);
      var seg = p * (layers.length - 1), i = Math.min(layers.length - 2, Math.floor(seg)), k = seg - i;
      layers.forEach(function (L, n) {
        var o = 0, s = 1;
        if (n === i) { o = 1; s = 1 + ease(k) * 0.9; }            // current photo dives in
        else if (n === i + 1) { o = cl((k - 0.55) / 0.4); s = 1.25 - 0.25 * ease(cl((k - 0.55) / 0.45)); }  // next photo fades up
        if (p >= 0.999 && n === layers.length - 1) { o = 1; s = 1; }
        L.style.opacity = o.toFixed(3); L.style.transform = 'scale(' + s.toFixed(3) + ')';
        L.style.zIndex = n === i + 1 ? 1 : 0;
      });
      var stage = p >= 0.999 ? layers.length - 1 : i + (k > 0.75 ? 1 : 0); setStage(stage);
      var a = ALT[i] + (ALT[i + 1] - ALT[i]) * ease(k);
      if (alt) alt.textContent = Math.round(a).toLocaleString('en-AU') + ' m';
      if (bar) bar.style.height = (p * 100).toFixed(1) + '%';
      if (cue) cue.style.opacity = p > 0.04 ? 0 : 0.75;
    }
    if (facts) {
      var fr = facts.getBoundingClientRect(), q = (vh - fr.top) / (vh + fr.height) - 0.5;
      stack.forEach(function (f, n) { f.style.transform = 'translate3d(0,' + (q * (n + 1) * -60).toFixed(1) + 'px,0)'; });
    }
    if (rap && rapImg) { var rr = rap.getBoundingClientRect(), qq = (vh - rr.top) / (vh + rr.height) - 0.5; rapImg.style.transform = 'translate3d(0,' + (qq * -80).toFixed(1) + 'px,0) scale(1.15)'; }
  }
  var tk = false; addEventListener('scroll', function () { if (!tk) { tk = true; requestAnimationFrame(function () { tk = false; onScroll(); }); } }, { passive: true });
  addEventListener('resize', onScroll); onScroll();
})();
