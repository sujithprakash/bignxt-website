(function () {
  var root = document.querySelector('.stackpage');
  if (!root) return;
  var all = function (s) { return [].slice.call(root.querySelectorAll(s)); };
  var $ = function (id) { return document.getElementById(id); };

  // catalogue: search and filters
  var f = { kind: '', field: '', uni: '' }, limit = 6, rows = all('.row'), opts = all('.side button'), q = $('bn-q');
  var text = rows.map(function (r) { return r.querySelector('.tx').textContent.toLowerCase(); });
  function key(b) { return Object.keys(f).filter(function (k) { return k in b.dataset; })[0]; }
  function match(i, skip) {
    var r = rows[i].dataset;
    return Object.keys(f).every(function (k) { return k === skip || !f[k] || f[k].split(' ').indexOf(r[k]) > -1 || f[k] === r[k]; }) &&
      q.value.toLowerCase().split(/\s+/).every(function (w) { return text[i].indexOf(w) > -1; });
  }
  function filter() {
    var hit = 0;
    rows.forEach(function (r, i) { var ok = match(i); if (ok) hit++; r.hidden = !ok || hit > limit; });
    opts.forEach(function (b) {
      var k = key(b), v = b.dataset[k];
      b.setAttribute('aria-pressed', f[k] === v);
      // an option that would give no results is switched off, unless it is the one chosen
      b.disabled = !!v && f[k] !== v && !rows.some(function (r, i) { return r.dataset[k] === v && match(i, k); });
    });
    $('bn-found').textContent = hit + (hit === 1 ? ' programme' : ' programmes');
    $('bn-empty').hidden = hit > 0;
    $('bn-more').hidden = hit <= limit;
  }
  function reset() { f.kind = f.field = f.uni = ''; q.value = ''; limit = 6; }
  opts.forEach(function (b) { b.addEventListener('click', function () { var k = key(b); f[k] = b.dataset[k]; limit = 6; filter(); }); });
  q.addEventListener('input', function () { limit = 6; filter(); });
  $('bn-clear').addEventListener('click', function () { reset(); filter(); q.focus(); });
  $('bn-more').addEventListener('click', function () { limit += 6; filter(); });
  all('[data-jump]').forEach(function (b) {
    b.addEventListener('click', function () { reset(); f.kind = b.dataset.jump; filter(); $('programmes').scrollIntoView(); });
  });
  filter();

  // plan and proposal form
  var form = $('bn-form'), adds = all('.add'), chosen = [], near = false;
  function draw() {
    adds.forEach(function (b) { var on = chosen.indexOf(b.dataset.item) > -1; b.setAttribute('aria-pressed', on); b.textContent = on ? 'In team plan' : 'Add for team'; });
    var ul = $('bn-picked');
    ul.textContent = '';
    chosen.forEach(function (c) { var li = document.createElement('li'); li.textContent = c; ul.appendChild(li); });
    $('bn-none').hidden = chosen.length > 0;
    $('bn-count').textContent = chosen.length + ' in your team plan';
    $('bn-tray').hidden = !chosen.length || near;
    form.elements.modules.value = chosen.join('\n');
  }
  adds.forEach(function (b) {
    b.addEventListener('click', function () {
      var n = chosen.indexOf(b.dataset.item);
      if (n > -1) chosen.splice(n, 1); else chosen.push(b.dataset.item);
      draw();
    });
  });
  new IntersectionObserver(function (e) { near = e[0].isIntersecting; draw(); }).observe($('proposal'));
  function mail() {
    var v = form.elements, body = ['Name: ' + v.name.value, 'Email: ' + v.email.value, 'Company: ' + v.company.value, 'People to train: ' + v.size.value, '', v.need.value, '', 'Plan:', v.modules.value].join('\n');
    location.href = 'mailto:contact@bignxt.com?subject=' + encodeURIComponent('Corporate training: ' + v.company.value) + '&body=' + encodeURIComponent(body);
    $('bn-sent').textContent = 'Your email app should open with the request filled in. Press send there to finish, or write to contact@bignxt.com.';
  }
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
})();
