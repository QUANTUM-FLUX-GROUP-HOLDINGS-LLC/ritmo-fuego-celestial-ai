// smoke-micro-preaching.js — criterios VISION §2.6.4/§3 del micro ritmo-preaching
// Serie S07. Réplica del smoke del molde worship (S06/S07). Boots the micro in
// isolation (only its own files — proves §2.6.4.1: erasing the repo root does NOT
// break the micro), routes home/series/audience, plays (URL construction),
// transcript delta (graceful fail until F2.1), i18n setLang, falls gracefully.

const fs = require('fs');
const path = require('path');
const MICRO = 'micros/ritmo-preaching';
const rd = p => fs.readFileSync(path.join(MICRO, p), 'utf8');

// ── DOM stub with real fidelity (vaccine S05) ──
function mkNode() {
  const node = {
    children: [], tagName: '', className: '', href: '', textContent: '',
    title: '', attrs: {},
    setAttribute(k, v) { this.attrs[k] = v; },
    appendChild(c) { this.children.push(c); },
    addEventListener() {}
  };
  Object.defineProperty(node, 'innerHTML', {
    get() { return this._ih || ''; },
    set(v) { this._ih = v; if (v === '') { this.children.length = 0; } }
  });
  return node;
}
const elements = {
  view: mkNode(), player: mkNode(), 'now-playing': mkNode(),
  'audience-nav': mkNode(), 'transcript-panel': mkNode()
};
elements.player.load = () => {};
elements.player.play = () => Promise.resolve();

global.document = {
  readyState: 'complete',
  documentElement: { lang: '' },
  getElementById(id) { return elements[id] || null; },
  createElement: mkNode,
  addEventListener() {}
};
global.window = global;
global.RFC_SHELL_FORCE_LANG = 'es';      // shell canta es — escenario determinista del smoke (Serie S07)
// localStorage stub (Serie S12, item 3a): réplica del molde worship — favoritos en storage de memoria real
var __store = {};
global.localStorage = {
  getItem: function (k) { return (k in __store) ? __store[k] : null; },
  setItem: function (k, v) { __store[k] = String(v); }
};
global.addEventListener = () => {};           // window.addEventListener (hashchange)
global.location = { hash: '#/' };             // location.hash del router
global.console.log = () => {};

// ── fetch stub: ONLY the micro's own files resolve — nothing from the root ──
// This is the isolation test in flesh: if the micro asked for ../anything, it dies here.
global.fetch = (url) => new Promise((resolve, reject) => {
  const u = String(url);
  // Frontera en carne (VISION 2.6.4): cualquier ../ o ruta absoluta fuera del micro muere aqui
  if (u.startsWith('../') || u.startsWith('/') || u.includes('/micros/')) {
    reject(new Error('ISOLATION VIOLATION: ' + u));
    return;
  }
  const local = u.replace(/^\.\//, '');
  // Archivos propios del micro que el stub sirve (Serie S07: i18n/<lang>.json también):
  const candidates = ['config.json', 'data/index.json'];
  const isI18n = /^i18n\/(es|en)\.json$/.test(local);
  if ((candidates.includes(local) || isI18n) && fs.existsSync(path.join(MICRO, local))) {
    resolve({ ok: true, json: () => Promise.resolve(JSON.parse(rd(local))) });
  } else {
    reject(new Error('fetch failed (stub): ' + u));
  }
});

// ── Load ONLY the micro's scripts (root files never touched) ──
eval(rd('engine.js'));
eval(rd('transcript-engine.js'));
eval(rd('router.js'));
eval(rd('script.js'));

const realLog = console.error;
const out = [];
const say = s => { out.push(s); realLog(s); };
let rc = 1;

setTimeout(async () => {
  // TEST 1: boot in isolation — catalog loaded, 5 sermones counted
  const t1 = !!RFCPreachingEngine.state.catalog && out2count();
  function out2count() {
    const series = RFCPreachingEngine.state.catalog.series;
    let n = 0;
    series.forEach(s => { n += s.sermons.length; });
    return n === 5;
  }
  say('TEST 1 (boot aislado, catálogo 5 sermones): ' + (t1 ? 'PASS' : 'FAIL'));

  // TEST 2: home renders 5 series cards
  RFCPreachingApp.route({ name: 'home' });
  const flat = JSON.stringify(elements.view.children);
  const t2 = flat.includes('fe-vol-1') && flat.includes('job-vol-1') && flat.includes('amana-vol-1')
    && flat.includes('heroes-vol-1') && flat.includes('pastor-vol-1') && flat.includes('Series')
    && flat.includes('1 predicación · ') && flat.includes('1 predicaciones · ') === false;
  say('TEST 2 (home renderiza 5 series): ' + (t2 ? 'PASS' : 'FAIL'));

  // TEST 3: series route renders its sermon (fe-vol-1 → Fuego que no consume)
  RFCPreachingApp.route({ name: 'series', series_id: 'fe-vol-1' });
  const flat3 = JSON.stringify(elements.view.children);
  const t3 = flat3.includes('Fuego que no consume') && flat3.includes('daniel3-fuego-001-es.mp3') === false;
  say('TEST 3 (serie fe-vol-1 renderiza su sermón): ' + (t3 ? 'PASS' : 'FAIL'));

  // TEST 4: audience route filters (children → Noah only)
  RFCPreachingApp.route({ name: 'audience', audience: 'children' });
  const flat4 = JSON.stringify(elements.view.children);
  const t4 = flat4.includes('Noah and the Big Boat') && !flat4.includes('Fuego que no consume');
  say('TEST 4 (audiencia children filtra a Noah): ' + (t4 ? 'PASS' : 'FAIL'));

  // TEST 5: play builds URL from content_store_base + series + sermon, sets now-playing with watermark
  const cat = RFCPreachingEngine.state.catalog;
  const series = cat.series[0];
  const sermon = series.sermons[0];
  RFCPreachingApp.play(series, sermon);
  const t5 = elements.player.src === 'https://content.ritmofuegocelestialai.com/fe-vol-1/daniel3-fuego-001-es.mp3'
    && elements['now-playing'].textContent.includes('watermark: ritmo-preaching:fe-vol-1:daniel3-fuego-001:es:1.1.1');
  say('TEST 5 (play arma URL del content store + watermark visible): ' + (t5 ? 'PASS' : 'FAIL'));

  // TEST 6 (delta preaching): transcript aún no publicado → panel canta indisponibilidad, sin romper la UI
  await new Promise(r => setTimeout(r, 50));
  const t6 = elements['transcript-panel'].textContent.includes('aún no publicada');
  say('TEST 6 (transcript sin publicar → mensaje de indisponibilidad, sin error): ' + (t6 ? 'PASS' : 'FAIL'));

  // TEST 7: unknown hash → home, sin error (fallback del router)
  const r = RFCPreachingRouter.parse('#/esta-ruta-no-existe');
  const t7 = r.name === 'home';
  say('TEST 7 (hash desconocido → home, sin error): ' + (t7 ? 'PASS' : 'FAIL'));

  // TEST 8 (Serie S07): setLang('en') re-resuelve i18n, re-renderiza home traducido y now-playing
  await RFCPreachingApp.setLang('en');
  const flat8 = JSON.stringify(elements.view.children);
  const t8 = flat8.includes('1 sermon · ') && flat8.includes('fe-vol-1')
    && elements['now-playing'].textContent === 'Select a sermon'
    && elements['audience-nav'].attrs['aria-label'] === 'Audiences';
  say('TEST 8 (setLang en re-renderiza home + now-playing traducidos): ' + (t8 ? 'PASS' : 'FAIL'));

  // TEST 9 (Serie S07): idioma no soportado se rechaza y el render en curso no se rompe
  let rejected = false;
  try {
    await RFCPreachingApp.setLang('zh');
  } catch (e) {
    rejected = true;
  }
  RFCPreachingApp.route({ name: 'audience', audience: 'children' });
  const flat9 = JSON.stringify(elements.view.children);
  const t9 = rejected && flat9.includes('Audience: children') && flat9.includes('Noah');
  say('TEST 9 (idioma no soportado rechazado sin romper render): ' + (t9 ? 'PASS' : 'FAIL'));

  // TEST 10 (Serie S12, item 3a): favoritos persisten en localStorage y el corazón refleja el estado
  const cat10 = RFCPreachingEngine.state.catalog;
  const sermon10 = cat10.series[0].sermons[0];
  RFCPreachingApp.route({ name: 'series', series_id: sermon10.series_id || 'fe-vol-1' });
  // Contrato público auditado: toggleFavorite ↔ storage ↔ isFavorite ↔ render (♥ en el DOM)
  const before10 = RFCPreachingEngine.isFavorite(sermon10.sermon_id);
  const after10 = RFCPreachingEngine.toggleFavorite(sermon10.sermon_id);
  const stored10 = JSON.parse(global.localStorage.getItem('RFC_PREACHING_FAVORITES'));
  const persisted10 = stored10[0] === sermon10.sermon_id && RFCPreachingEngine.getFavorites().length === 1;
  // El render marca el corazón activo para el sermon favorito
  RFCPreachingApp.route({ name: 'series', series_id: sermon10.series_id || 'fe-vol-1' });
  const flat10 = JSON.stringify(elements.view.children);
  const heart10 = flat10.includes('♥') && flat10.includes('fav-btn active');
  // Cleanup: revertir y verificar el estado vacío
  RFCPreachingEngine.toggleFavorite(sermon10.sermon_id);
  const removed10 = RFCPreachingEngine.getFavorites().length === 0;
  const t10 = before10 === false && after10 === true && persisted10 && heart10 && removed10;
  say('TEST 10 (favoritos: toggle persiste en localStorage, render pinta ♥, reversión limpia): ' + (t10 ? 'PASS' : 'FAIL'));

  // TEST 11 (Serie S12, item 3b): chips de audiencia pintados del catálogo con links reales
  const nav11 = elements['audience-nav'];
  const navFlat11 = JSON.stringify(nav11.children);
  const adults11 = navFlat11.includes('"adultos"') && navFlat11.includes('#/audience/adultos');
  const fam11 = navFlat11.includes('"familias"') && navFlat11.includes('#/audience/familias');
  const children11 = navFlat11.includes('"children"') && navFlat11.includes('#/audience/children');
  const count11 = nav11.children.length;
  const t11 = count11 === 3 && adults11 && fam11 && children11;
  say('TEST 11 (nav pinta 3 chips de audiencia con links #/audience/:a): ' + (t11 ? 'PASS' : 'FAIL'));


  // TEST 12 (Serie S113, 3.4b): catálogo vacío → estado vacío traducido (no rejilla en blanco)
  // y lang dinámico reflejado en <html lang> tras setLang.
  RFCPreachingEngine.state.catalog.series = [];
  RFCPreachingApp.renderHome();
  const flatEmpty = JSON.stringify(elements.view.children);
  const emptyOk = flatEmpty.includes('published yet');
  RFCPreachingApp.route({ name: 'home' });
  const langOk = document.documentElement.lang === 'en';
  say('TEST 12 (catálogo vacío → estado vacío traducido; html lang dinámico): ' + (emptyOk && langOk ? 'PASS' : 'FAIL'));

  const passes = out.filter(l => /^TEST \d+ .*PASS$/.test(l.trim())).length;
  const fails = out.filter(l => /^TEST \d+ .*FAIL$/.test(l.trim())).length;
  const verdict = (fails === 0 && passes === 12);
  say('SMOKE: ' + (verdict ? 'OK 12/12' : 'FAIL (' + passes + ' PASS / ' + fails + ' FAIL)'));
  process.exit(verdict ? 0 : 1);
}, 400);
