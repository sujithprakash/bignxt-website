(function () {
  var tabs = [].slice.call(document.querySelectorAll('.bn [role=tab]'));
  function pick(t, focus) {
    tabs.forEach(function (x) {
      var on = x === t;
      x.setAttribute('aria-selected', on);
      x.tabIndex = on ? 0 : -1;
      document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
    });
    var row = t.parentNode;
    row.scrollLeft = t.offsetLeft - row.clientWidth / 2 + t.offsetWidth / 2;
    if (focus) t.focus({ preventScroll: true });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { pick(t); });
    t.addEventListener('keydown', function (e) {
      var d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (d) { e.preventDefault(); pick(tabs[(i + d + tabs.length) % tabs.length], true); }
    });
  });
  if (tabs[0]) pick(tabs[0]);

  function toggle(btn, el, apply) {
    if (!btn || !el) return;
    function set(open) { btn.setAttribute('aria-expanded', open); apply(open); }
    function isOpen() { return btn.getAttribute('aria-expanded') === 'true'; }
    btn.addEventListener('click', function (e) { e.stopPropagation(); set(!isOpen()); });
    document.addEventListener('click', function (e) { if (isOpen() && (!el.contains(e.target) || e.target.closest('a'))) set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) { set(false); btn.focus(); } });
  }
  var mega = document.getElementById('bn-mega'), links = document.getElementById('bn-links');
  toggle(document.getElementById('bn-prog'), mega, function (o) { mega.hidden = !o; });
  toggle(document.getElementById('bn-burger'), links, function (o) { links.classList.toggle('on', o); });

  var now = [].slice.call(document.querySelectorAll('.bn .now button'));
  now.forEach(function (b) {
    b.addEventListener('click', function () {
      now.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      var next = b.dataset.next.split(' ');
      document.querySelectorAll('.bn .lv').forEach(function (l) { l.classList.toggle('on', next.indexOf(l.id.slice(5)) > -1); });
    });
  });
  document.querySelectorAll('.bn .lv[data-tab]').forEach(function (l) {
    l.addEventListener('click', function () { pick(document.getElementById('bn-t-' + l.dataset.tab)); });
  });

  var w = document.getElementById('bn-word');
  if (w && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
    var words = w.dataset.words.split('|'), n = 0, len = words[0].length, step = -1;
    var tick = function () {
      len += step;
      w.textContent = words[n].slice(0, len) || '\u200b';
      var wait = step < 0 ? 45 : 85;
      if (len <= 0) { n = (n + 1) % words.length; step = 1; wait = 250; }
      else if (step > 0 && len >= words[n].length) { step = -1; wait = 2600; }
      setTimeout(tick, wait);
    };
    setTimeout(tick, 3000);
  }
})();
