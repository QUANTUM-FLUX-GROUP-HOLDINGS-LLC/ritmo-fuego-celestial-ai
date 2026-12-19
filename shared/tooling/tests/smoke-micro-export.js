// smoke-micro-export.js — SMOKE del canal de export de localStorage a archivo (Serie S27)
// Ritmo Fuego Celestial AI
//
// Prueba Maintenance.exportStorage() en los CUATRO micros reales (no espejos):
// nombre de archivo denunciante por micro, integridad del payload JSON
// (micro + favoritos + idioma UI), armado del botón con degradación elegante,
// y supervivencia ante storage denegado (modo privado). Exit real.
//
// Ejecutar: node shared/tooling/tests/smoke-micro-export.js

'use strict';

var RESULTS = [];
function check(name, cond) {
  RESULTS.push({ name: name, pass: !!cond });
  console.log((cond ? '  ✅' : '  ❌') + ' ' + name);
}

function makeWindow(opts) {
  var store = opts.store || {};
  var clicks = 0;
  var lastAnchor = null;
  var lastBlobParts = null;
  var btn = {
    hidden: true, attrs: {}, textContent: 'default',
    addEventListener: function (ev, fn) { this._fn = fn; },
    getAttribute: function (k) { return this.attrs[k]; },
    setAttribute: function (k, v) { this.attrs[k] = v; }
  };
  var w = {
    localStorage: {
      getItem: function (k) { return (k in store) ? store[k] : null; },
      setItem: function (k, v) { store[k] = String(v); }
    },
    Blob: function (parts, o) { lastBlobParts = parts; this.parts = parts; },
    URL: {
      createObjectURL: function () { return 'blob:smoke'; },
      revokeObjectURL: function () { w.__revoked = true; }
    },
    document: {
      readyState: 'complete',
      getElementById: function (id) { return id === 'btn-export-storage' ? btn : null; },
      createElement: function () {
        return {
          href: '', download: '',
          click: function () { clicks++; },
          appendChild: function () {}, removeChild: function () {}
        };
      },
      addEventListener: function () {},
      body: { appendChild: function (x) { lastAnchor = x; }, removeChild: function () {} }
    },
    __store: store, __btn: btn, __clicks: function () { return clicks; },
    __anchor: function () { return lastAnchor; },
    __blobParts: function () { return lastBlobParts; }
  };
  return w;
}

function loadMicro(w, scriptPath, engineHandle, favKey) {
  var fs = require('fs');
  global.window = w;
  // (S39 fix) El mock replica el objeto público REAL del engine: expone
  // getFavorites() (que lee localStorage por dentro), jamás FAV_KEY — el
  // mock anterior se regalaba FAV_KEY y tapó el defecto de S27 durante 11 sesiones.
  w[engineHandle] = {
    getFavorites: function () {
      try {
        var raw = w.localStorage.getItem(favKey);
        var list = raw ? JSON.parse(raw) : [];
        return Array.isArray(list) ? list : [];
      } catch (e) { return []; }
    },
    t: function (k) { return k === 'ui.export_button' ? 'Save my favorites (JSON)' : k; },
    boot: function () { return Promise.resolve({}); }
  };
  // IIFE sobre window real del arnés: eval con require limpio
  var code = fs.readFileSync(scriptPath, 'utf8');
  /* eslint-disable no-eval */
  eval(code);
  /* eslint-enable no-eval */
}

var MICROS = [
  ['micros/ritmo-worship', 'RFCWorshipEngine', 'RFCWorshipMaintenance', 'RFC_WORSHIP_FAVORITES', 'ritmo-worship', 'rfc-worship-storage-'],
  ['micros/ritmo-preaching', 'RFCPreachingEngine', 'RFCPreachingMaintenance', 'RFC_PREACHING_FAVORITES', 'ritmo-preaching', 'rfc-preaching-storage-'],
  ['micros/ritmo-meditation', 'RFCMeditationEngine', 'RFCMeditationMaintenance', 'RFC_MEDITATION_FAVORITES', 'ritmo-meditation', 'rfc-meditation-storage-'],
  ['micros/ritmo-study', 'RFCStudyEngine', 'RFCStudyMaintenance', 'RFC_STUDY_FAVORITES', 'ritmo-study', 'rfc-study-storage-']
];

MICROS.forEach(function (m) {
  var dir = m[0], engineHandle = m[1], maintHandle = m[2], favKey = m[3], micro = m[4], prefix = m[5];
  console.log('── ' + micro + ' ──');

  var w = makeWindow({});
  loadMicro(w, dir + '/maintenance.js', engineHandle, favKey);
  var M = w[maintHandle];

  check(micro + ': maintenance expone exportStorage', typeof M.exportStorage === 'function');

  // Payload con 2 favoritos
  w.__store[favKey] = JSON.stringify(['id-1', 'id-2']);
  w.__store['RFC_MICRO_LANG'] = 'es';
  var name = M.exportStorage();
  check(micro + ': export devuelve nombre ' + prefix + '*', name && name.indexOf(prefix) === 0);
  var payload = JSON.parse(w.__blobParts()[0]);
  check(micro + ': payload.micro correcto', payload.micro === micro);
  check(micro + ': payload.favorites intactos', JSON.stringify(payload.favorites) === JSON.stringify(['id-1', 'id-2']));
  check(micro + ': payload.ui_lang presente', payload.ui_lang === 'es');
  check(micro + ': anchor clicado y URL revocada', w.__clicks() >= 1 && w.__revoked === true);

  // Botón armado tras load
  var btn = w.__btn;
  check(micro + ': botón armado (data-armed=1)', btn.getAttribute('data-armed') === '1');
  check(micro + ': botón visible (hidden=false)', btn.hidden === false);
  check(micro + ': botón con etiqueta i18n', btn.textContent === 'Save my favorites (JSON)');

  // Click dispara export
  var before = w.__clicks();
  btn._fn();
  check(micro + ': click dispara export', w.__clicks() === before + 1);

  // Storage denegado (modo privado): sobrevive con favorites=[]
  var w2 = makeWindow({});
  w2.localStorage.getItem = function () { throw new Error('denied'); };
  loadMicro(w2, dir + '/maintenance.js', engineHandle, favKey);
  var name2 = w2[maintHandle].exportStorage();
  check(micro + ': storage denegado → export sobrevive', typeof name2 === 'string' && name2.indexOf(prefix) === 0);

  // VACUNA ANTI-ENGINE-MUDO (cazada por el ojo del mantenedor): engine.t()
  // devolviendo la llave cruda NO debe pintarse como etiqueta; el aplicador
  // devuelve false y el botón conserva su etiqueta por defecto. Cuando el
  // dict despierta, applyExportLabel() devuelve true y pinta la traducción.
  var w4 = makeWindow({});
  loadMicro(w4, dir + '/maintenance.js', engineHandle, favKey);
  var M4 = w4[maintHandle];
  check(micro + ': applyExportLabel expuesto', typeof M4.applyExportLabel === 'function');
  var btn4 = w4.__btn;
  btn4.textContent = 'Guardar mis favoritos (JSON)';  // default del HTML
  // Escena 1: dict en vuelo — t() devuelve la llave cruda
  w4[engineHandle].t = function (k) { return k; };
  var r1 = M4.applyExportLabel();
  check(micro + ': engine mudo → false y etiqueta intacta', r1 === false && btn4.textContent === 'Guardar mis favoritos (JSON)');
  // Escena 2: dict despierta — t() traduce
  w4[engineHandle].t = function (k) { return k === 'ui.export_button' ? 'Save my favorites (JSON)' : k; };
  var r2 = M4.applyExportLabel();
  check(micro + ': dict despierto → true y etiqueta traducida', r2 === true && btn4.textContent === 'Save my favorites (JSON)');

  // Sin Blob: degradación — null y botón sin armar
  var w3 = makeWindow({});
  delete w3.Blob;
  loadMicro(w3, dir + '/maintenance.js', engineHandle, favKey);
  check(micro + ': sin Blob → null', w3[maintHandle].exportStorage() === null);
  check(micro + ': sin Blob → botón queda oculto', w3.__btn.hidden === true);
});

var failed = RESULTS.filter(function (r) { return !r.pass; }).length;
console.log('── Resumen ──');
console.log('SMOKE EXPORT S27: ' + (RESULTS.length - failed) + '/' + RESULTS.length + ' PASS');
if (failed > 0) { process.exit(1); }
