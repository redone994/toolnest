/* ToolNest shared helpers. No tracking, no network requests. */
(function () {
  'use strict';
  var TN = (window.TN = {});
  TN.$ = function (id) { return document.getElementById(id); };
  TN.fmtBytes = function (b) {
    if (!isFinite(b)) return '–';
    if (b < 1024) return b + ' B';
    var u = ['KB', 'MB', 'GB'], i = -1;
    do { b /= 1024; i++; } while (b >= 1024 && i < 2);
    return b.toFixed(b < 10 ? 2 : 1) + ' ' + u[i];
  };
  TN.status = function (el, msg, kind) {
    el.textContent = msg || '';
    el.className = 'status' + (kind ? ' ' + kind : '');
    el.hidden = !msg;
  };
  TN.copy = function (text, btn) {
    var done = function (ok) {
      if (!btn) return;
      if (!btn.dataset.label) btn.dataset.label = btn.textContent;
      btn.textContent = ok ? 'Copied!' : 'Copy failed';
      clearTimeout(btn._t);
      btn._t = setTimeout(function () { btn.textContent = btn.dataset.label; }, 1400);
    };
    var fallback = function () {
      var t = document.createElement('textarea');
      t.value = text; t.style.position = 'fixed'; t.style.opacity = '0';
      document.body.appendChild(t); t.select();
      var ok = false;
      try { ok = document.execCommand('copy'); } catch (e) {}
      t.remove(); done(ok);
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(function () { done(true); }, fallback);
    } else fallback();
  };
  TN.download = function (blob, name) {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = name;
    document.body.appendChild(a); a.click(); a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 2000);
  };
  TN.toBlob = function (canvas, type, q) {
    return new Promise(function (res) { canvas.toBlob(res, type, q); });
  };
  TN.loadImage = function (file) {
    return new Promise(function (res, rej) {
      var url = URL.createObjectURL(file), img = new Image();
      img.onload = function () { res({ img: img, url: url }); };
      img.onerror = function () { URL.revokeObjectURL(url); rej(new Error('This file could not be read as an image.')); };
      img.src = url;
    });
  };
  TN.baseName = function (n) { return n.replace(/\.[^.]+$/, '') || 'file'; };
  TN.ext = function (type) { return { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' }[type] || 'bin'; };
  TN.drop = function (zone, input, cb) {
    input.addEventListener('change', function () {
      var f = Array.prototype.slice.call(input.files);
      input.value = '';
      if (f.length) cb(f);
    });
    ['dragenter', 'dragover'].forEach(function (ev) {
      zone.addEventListener(ev, function (e) { e.preventDefault(); zone.classList.add('over'); });
    });
    ['dragleave', 'drop'].forEach(function (ev) {
      zone.addEventListener(ev, function (e) { e.preventDefault(); zone.classList.remove('over'); });
    });
    zone.addEventListener('drop', function (e) {
      var f = Array.prototype.slice.call(e.dataTransfer.files);
      if (f.length) cb(f);
    });
  };
  /* Reorderable file list used by PDF Merger and Image to PDF */
  TN.fileList = function (ul, items, onChange) {
    function render() {
      ul.textContent = '';
      items.forEach(function (it, i) {
        var li = document.createElement('li');
        var nm = document.createElement('span'); nm.className = 'nm'; nm.textContent = it.file.name;
        var sz = document.createElement('span'); sz.className = 'sz'; sz.textContent = TN.fmtBytes(it.file.size);
        li.appendChild(nm); li.appendChild(sz);
        [['↑', 'Move up', -1], ['↓', 'Move down', 1], ['✕', 'Remove', 0]].forEach(function (b) {
          var btn = document.createElement('button');
          btn.type = 'button'; btn.className = 'btn secondary small';
          btn.textContent = b[0]; btn.setAttribute('aria-label', b[1] + ' ' + it.file.name);
          btn.disabled = (b[2] === -1 && i === 0) || (b[2] === 1 && i === items.length - 1);
          btn.addEventListener('click', function () {
            if (b[2] === 0) items.splice(i, 1);
            else { var t = items[i]; items[i] = items[i + b[2]]; items[i + b[2]] = t; }
            render(); onChange && onChange();
          });
          li.appendChild(btn);
        });
        ul.appendChild(li);
      });
    }
    render();
    return render;
  };
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-copy]');
    if (!b) return;
    var t = TN.$(b.dataset.copy);
    var v = t ? ('value' in t ? t.value : t.textContent) : '';
    if (v) TN.copy(v, b);
  });

  /* Homepage search + category filters */
  var search = document.getElementById('tool-search');
  if (search) {
    var cards = Array.prototype.slice.call(document.querySelectorAll('#all-tools .card'));
    var chips = Array.prototype.slice.call(document.querySelectorAll('.chip'));
    var empty = document.getElementById('no-results');
    var cat = 'all';
    var apply = function () {
      var q = search.value.trim().toLowerCase(), shown = 0;
      cards.forEach(function (c) {
        var ok = (cat === 'all' || c.dataset.cat === cat) &&
          (!q || (c.dataset.name + ' ' + c.dataset.kw).indexOf(q) > -1);
        c.hidden = !ok; if (ok) shown++;
      });
      empty.hidden = shown > 0;
    };
    search.addEventListener('input', apply);
    chips.forEach(function (ch) {
      ch.addEventListener('click', function () {
        cat = ch.dataset.cat;
        chips.forEach(function (o) { o.setAttribute('aria-pressed', o === ch ? 'true' : 'false'); });
        apply();
      });
    });
  }
})();
