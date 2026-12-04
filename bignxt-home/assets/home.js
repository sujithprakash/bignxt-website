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
    btn.addEventListener('click', function (e) { e.stopPropagation(); var o = !isOpen(); if (o) closeDrops(btn); set(o); });
    document.addEventListener('click', function (e) { if (isOpen() && (!el.contains(e.target) || e.target.closest('a'))) set(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && isOpen()) { set(false); btn.focus(); } });
    btn._set = set;
  }
  var drops = [].slice.call(document.querySelectorAll('.bn [data-drop]'));
  function closeDrops(keep) { drops.forEach(function (b) { if (b !== keep && b._set && b.getAttribute('aria-expanded') === 'true') b._set(false); }); }
  drops.forEach(function (b) { var el = document.getElementById(b.getAttribute('aria-controls')); toggle(b, el, function (o) { el.hidden = !o; }); });
  var links = document.getElementById('bn-links');
  toggle(document.getElementById('bn-burger'), links, function (o) { links.classList.toggle('on', o); });

  // programme finder: prev/next areas, search, subject and duration
  var $ = function (id) { return document.getElementById(id); };
  var res = $('bn-res'), q = $('bn-q'), subj = $('bn-subj'), dur = $('bn-dur');
  function cur() { for (var i = 0; i < tabs.length; i++) if (tabs[i].getAttribute('aria-selected') === 'true') return i; return -1; }
  function showTab(i) { if (res) res.hidden = true; pick(tabs[(i + tabs.length) % tabs.length]); if (subj) subj.value = ''; }
  if ($('bn-prev')) {
    $('bn-prev').addEventListener('click', function () { var c = cur(); showTab(c < 0 ? 0 : c - 1); });
    $('bn-next').addEventListener('click', function () { var c = cur(); showTab(c + 1); });
    tabs.forEach(function (t) { t.addEventListener('click', function () { res.hidden = true; q.value = ''; dur.value = ''; subj.value = ''; }); });
  }
  function search(all) {
    var words = q.value.toLowerCase().trim().split(/\s+/).filter(Boolean), d = dur.value.split('-'), a = subj.value, hit = 0;
    if (!all && !words.length && !d[0]) { if (a) { showTab(tabs.indexOf($('bn-t-' + a))); subj.value = a; } else if (cur() < 0) showTab(0); return; }
    [].forEach.call(res.querySelectorAll('.pr'), function (r) {
      var m = +r.dataset.m, ok = words.every(function (w) { return r.dataset.x.indexOf(w) > -1; }) &&
        (!d[0] || (r.dataset.m && m >= +d[0] && m <= +d[1])) && (!a || r.dataset.area === a);
      r.hidden = !ok; if (ok) hit++;
    });
    tabs.forEach(function (t) { t.setAttribute('aria-selected', false); t.tabIndex = -1; $(t.getAttribute('aria-controls')).hidden = true; });
    tabs[0].tabIndex = 0;
    res.hidden = false;
    $('bn-found').textContent = hit + (hit === 1 ? ' programme' : ' programmes');
    $('bn-none').hidden = hit > 0;
  }
  if (res) {
    q.addEventListener('input', function () { search(); });
    dur.addEventListener('change', function () { search(); });
    subj.addEventListener('change', function () { search(); });
    $('bn-all').addEventListener('click', function () { q.value = ''; dur.value = ''; subj.value = ''; search(true); });
    $('bn-clear').addEventListener('click', function () { q.value = ''; dur.value = ''; subj.value = ''; showTab(0); q.focus(); });
  }

  // story carousels (arrows only when there is more to scroll)
  [].forEach.call(document.querySelectorAll('.bn .railwrap'), function (w) {
    var r = w.querySelector('.rail');
    function fit() { [].forEach.call(w.querySelectorAll('[data-rail]'), function (b) { b.hidden = r.scrollWidth <= r.clientWidth + 2; }); }
    fit(); addEventListener('resize', fit);
  });
  [].forEach.call(document.querySelectorAll('.bn [data-rail]'), function (b) {
    b.addEventListener('click', function () {
      var r = b.parentNode.querySelector('.rail'), card = r.firstElementChild;
      r.scrollBy({ left: +b.dataset.rail * (card.offsetWidth + 18), behavior: 'smooth' });
    });
  });

  // newsletter
  var sub = $('bn-sub');
  if (sub) sub.addEventListener('submit', function (e) {
    e.preventDefault();
    var url = sub.getAttribute('action'), email = sub.elements.email.value, ok = $('bn-sub-ok');
    function mail() { location.href = 'mailto:contact@bignxt.com?subject=' + encodeURIComponent('Newsletter sign-up') + '&body=' + encodeURIComponent('Please add ' + email + ' to the BIGNxt newsletter.'); ok.textContent = 'Your email app should open. Press send to finish.'; }
    if (!url) return mail();
    fetch(url, { method: 'POST', body: new FormData(sub) }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
      if (!j.success) throw 0; ok.textContent = 'Thank you. You are on the list.'; sub.reset();
    }).catch(mail);
  });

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
