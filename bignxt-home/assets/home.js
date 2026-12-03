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

  // corporate page: module picker and proposal form
  var form = document.getElementById('bn-form');
  if (form) {
    var $ = function (id) { return document.getElementById(id); };
    var mods = [].slice.call(document.querySelectorAll('.bn .mod')), tray = $('bn-tray'), near = false;
    var key = function (b) { return b.dataset.mod + ' (' + b.dataset.uni + ')'; };
    var chosen = [];
    var draw = function () {
      mods.forEach(function (b) { b.setAttribute('aria-pressed', chosen.indexOf(key(b)) > -1); });
      var ul = $('bn-picked');
      ul.textContent = '';
      chosen.forEach(function (c) { var li = document.createElement('li'); li.textContent = c; ul.appendChild(li); });
      $('bn-none').hidden = chosen.length > 0;
      $('bn-count').textContent = chosen.length + (chosen.length === 1 ? ' module' : ' modules') + ' in your stack';
      tray.hidden = !chosen.length || near;
      form.elements.modules.value = chosen.join('\n');
    };
    mods.forEach(function (b) {
      b.addEventListener('click', function () {
        var k = key(b), n = chosen.indexOf(k);
        if (n > -1) chosen.splice(n, 1); else chosen.push(k);
        draw();
      });
    });
    new IntersectionObserver(function (e) { near = e[0].isIntersecting; draw(); }).observe($('proposal'));
    var mail = function () {
      var v = form.elements, body = ['Name: ' + v.name.value, 'Email: ' + v.email.value, 'Company: ' + v.company.value, 'People to train: ' + v.size.value, '', v.need.value, '', 'Modules:', v.modules.value].join('\n');
      location.href = 'mailto:contact@bignxt.com?subject=' + encodeURIComponent('Corporate training: ' + v.company.value) + '&body=' + encodeURIComponent(body);
      $('bn-sent').textContent = 'Your email app should open with the request filled in. Press send there to finish, or write to contact@bignxt.com.';
    };
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var url = form.getAttribute('action'), btn = form.querySelector('button');
      if (!url) return mail();
      btn.disabled = true;
      fetch(url, { method: 'POST', body: new FormData(form) }).then(function (r) { if (!r.ok) throw 0; return r.json(); }).then(function (j) {
        if (!j.success) throw 0;
        $('bn-sent').textContent = 'Thank you. Your request has been sent to our team.';
        form.reset(); chosen = []; draw();
      }).catch(mail).then(function () { btn.disabled = false; });
    });
  }
})();
