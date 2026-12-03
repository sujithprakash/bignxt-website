(function () {
  var root = document.querySelector('.stackpage');
  if (!root) return;
  var all = function (s) { return [].slice.call(root.querySelectorAll(s)); };
  var $ = function (id) { return document.getElementById(id); };

  // catalogue filters
  var kind = 'cert', field = '', open = false, rows = all('.row'), kinds = all('.kinds button'), fields = all('.fields button');
  function filter() {
    var here = rows.filter(function (r) { return r.dataset.kind === kind; });
    fields.forEach(function (b) {
      b.hidden = kind === 'pmi' || (b.dataset.field && !here.some(function (r) { return r.dataset.field === b.dataset.field; }));
      b.setAttribute('aria-pressed', b.dataset.field === field);
    });
    kinds.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.kind === kind); });
    var hit = here.filter(function (r) { return !field || r.dataset.field === field; });
    rows.forEach(function (r) { var n = hit.indexOf(r); r.hidden = n < 0 || (!open && n > 5); });
    $('bn-more').hidden = open || hit.length < 7;
    $('bn-more').firstChild.textContent = 'Show all ' + hit.length + ' ';
  }
  kinds.forEach(function (b) { b.addEventListener('click', function () { kind = b.dataset.kind; field = ''; open = false; filter(); }); });
  fields.forEach(function (b) { b.addEventListener('click', function () { field = b.dataset.field; filter(); }); });
  all('[data-jump]').forEach(function (b) {
    b.addEventListener('click', function () { kind = b.dataset.jump; field = ''; open = false; filter(); $('programmes').scrollIntoView(); });
  });
  $('bn-more').addEventListener('click', function () { open = true; filter(); });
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
