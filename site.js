/* Shop the Look — shared behaviour: announcement rotation, hero slideshow,
   nav drawer, live search, product-page gallery. No cart, no newsletter —
   checkout happens on the listing (Amazon / TikTok Shop) per item. */
(function () {
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---- announcement bar rotation ---- */
  var ann = $('#announceText');
  var headlines = [
    'The black-and-gum high-tops — $56 on TikTok Shop',
    'Autumn Capsule 01 — ten pieces, three looks, one colour',
    'Every link goes to the exact piece in the photo'
  ];
  var hi = 0;
  if (ann) setInterval(function () {
    hi = (hi + 1) % headlines.length;
    ann.style.opacity = 0;
    setTimeout(function () { ann.textContent = headlines[hi]; ann.style.opacity = 1; }, 250);
  }, 4000);

  /* ---- hero slideshow ---- */
  var slides = $$('.hero .slide');
  var dots = $$('.hero .dots i');
  var si = 0;
  if (slides.length > 1) setInterval(function () {
    slides[si].classList.remove('on'); if (dots[si]) dots[si].classList.remove('on');
    si = (si + 1) % slides.length;
    slides[si].classList.add('on'); if (dots[si]) dots[si].classList.add('on');
  }, 5000);

  /* ---- drawers + scrim ---- */
  var scrim = $('#scrim');
  function openDrawer(id) {
    var d = $(id); if (!d) return;
    d.classList.add('on'); if (scrim) scrim.classList.add('on');
    document.body.style.overflow = 'hidden';
  }
  function closeAll() {
    $$('.drawer').forEach(function (d) { d.classList.remove('on'); });
    var sb = $('#searchbar'); if (sb) sb.classList.remove('on');
    if (scrim) scrim.classList.remove('on');
    document.body.style.overflow = '';
  }
  $$('[data-open]').forEach(function (b) {
    b.addEventListener('click', function () { openDrawer(b.getAttribute('data-open')); });
  });
  $$('[data-close]').forEach(function (b) { b.addEventListener('click', closeAll); });
  if (scrim) scrim.addEventListener('click', closeAll);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });

  /* ---- live search over the capsule ---- */
  var PRODUCTS = window.SHOP_PRODUCTS || [];
  var input = $('#searchInput'), results = $('#searchResults');
  function renderSearch(q) {
    if (!results) return;
    q = (q || '').trim().toLowerCase();
    if (!q) { results.innerHTML = ''; return; }
    var hits = PRODUCTS.filter(function (p) {
      return (p.name + ' ' + p.cat + ' ' + p.detail).toLowerCase().indexOf(q) !== -1;
    }).slice(0, 6);
    results.innerHTML = hits.length ? hits.map(function (p) {
      return '<a href="' + p.url + '"><img src="' + p.img + '" alt=""><span><b>' + p.name +
        '</b><span>' + p.cat + '</span></span></a>';
    }).join('') : '<p style="grid-column:1/-1;color:#777;font-size:13px">No matches — try “knit”, “shoes” or “dress”.</p>';
  }
  if (input) input.addEventListener('input', function () { renderSearch(input.value); });

  /* ---- product page: gallery ---- */
  var main = $('#pdpMain');
  $$('.gallery .thumbs img').forEach(function (t) {
    t.addEventListener('click', function () {
      if (main) main.src = t.getAttribute('data-full') || t.src;
      $$('.gallery .thumbs img').forEach(function (x) { x.classList.remove('sel'); });
      t.classList.add('sel');
      var dots = $$('.gallery .dots i');
      var idx = parseInt(t.getAttribute('data-idx') || '0', 10);
      dots.forEach(function (d, i) { d.classList.toggle('on', i === idx); });
    });
  });
})();
