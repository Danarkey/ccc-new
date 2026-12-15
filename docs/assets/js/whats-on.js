/* What's On listing: scroll to load. Shows the first 9 events, then 6 more each time the end of the grid
   scrolls into view. Works with the category filters (site.js marks filtered-out cards .is-hidden). */
(function () {
  var marker = document.querySelector('[data-load-more]');
  if (!marker) return;
  var grid = document.getElementById(marker.getAttribute('data-load-more'));
  if (!grid) return;
  var FIRST = 9, STEP = 6, limit = FIRST;
  function apply() {
    var shown = 0, waiting = 0;
    grid.querySelectorAll('[data-filter-item]').forEach(function (card) {
      if (card.classList.contains('is-hidden')) { card.classList.remove('is-later'); return; }
      shown++;
      var later = shown > limit;
      card.classList.toggle('is-later', later);
      if (later) waiting++;
    });
    marker.hidden = waiting === 0;
    marker.textContent = waiting ? 'Loading more events' : '';
  }
  function more() { limit += STEP; apply(); }
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting && !marker.hidden) more(); });
    }, { rootMargin: '0px 0px 300px 0px' }).observe(marker);
  } else {
    limit = Infinity;
  }
  // A new filter starts again from the top of the list
  var bar = document.querySelector('[data-filter="' + grid.id + '"]');
  if (bar) bar.addEventListener('click', function (e) {
    if (e.target.closest('[data-value]')) setTimeout(function () { limit = FIRST; apply(); }, 0);
  });
  apply();
})();
