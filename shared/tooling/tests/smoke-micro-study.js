// smoke-micro-study.js — criterios VISION §2.6.4/§3 del micro ritmo-study
// Serie S107 (ADR 0004, F6.5). Réplica del smoke del molde (S06/S07/S08).
// Boots the micro in isolation (only its own files — proves §2.6.4.1), routes
// home/series/audience, plays (URL construction), delta study (progreso por
// parte), i18n setLang, favoritos, graceful falls.

const fs = require('fs');
const path = require('path');
const MICRO = 'micros/ritmo-study';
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
  'audience-nav': mkNode(), 'loading-note': mkNode()
};
elements.player.load = () => {};
elements.player.play = () => Promise.resolve();
elements.player.pause = () => { elements.player.paused = true; };

global.document = {
  readyState: 'complete',
  documentElement: { lang: '' },
  getElementById(id) { return elements[id] || null; },
  createElement: mkNode,
  addEventListener() {}
};
global.window = global;
global.RFC_SHELL_FORCE_LANG = 'es';
var __store = {};
global.localStorage = {
  getItem: function (k) { return (k in __store) ? __store[k] : null; },
  setItem: function (k, v) { __store[k] = String(v); }
};
global.addEventListener = () => {};
global.location = { hash: '#/' };
global.console.log = () => {};

// ── fetch stub: ONLY the micro's own files resolve — nothing from the root ──
global.fetch = (url) => new Promise((resolve, reject) => {
  const u = String(url);
  if (u.startsWith('../') || u.startsWith('/') || u.includes('/micros/')) {
    reject(new Error('ISOLATION VIOLATION: ' + u));
    return;
  }
  const local = u.replace(/^\.\//, '');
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
eval(rd('router.js'));
eval(rd('script.js'));

const realLog = console.error;
const out = [];
const say = s => { out.push(s); realLog(s); };
let rc = 1;

setTimeout(async () => {
  // TEST 1: boot in isolation — catalog loaded, 23 estudios counted
  const t1 = !!RFCStudyEngine.state.catalog && out2count();
  function out2count() {
    const series = RFCStudyEngine.state.catalog.series;
    let n = 0;
    series.forEach(s => { n += s.studies.length; });
    return n === 23;
  }
  say('TEST 1 (boot aislado, catálogo 23 estudios): ' + (t1 ? 'PASS' : 'FAIL'));

  // TEST 2: home renders the series card with plural/singular contract
  RFCStudyApp.route({ name: 'home' });
  const flat = JSON.stringify(elements.view.children);
  const t2 = flat.includes('study-romans') && flat.includes('Romanos') && flat.includes('23 estudios · ');
  say('TEST 2 (home renderiza la serie study-romans): ' + (t2 ? 'PASS' : 'FAIL'));

  // TEST 3: series route renders all 23 studies (incluye es/en/pt/zh/hi)
  RFCStudyApp.route({ name: 'series', series_id: 'study-romans' });
  const flat3 = JSON.stringify(elements.view.children);
  const t3 = flat3.includes('El Evangelio Como Potencia de Dios')
    && flat3.includes('The Gospel as the Power of God')
    && flat3.includes('सुसमाचार')
    && flat3.includes('福音——神的大能')
    && flat3.includes('O Evangelho Como Poder de Deus');
  say('TEST 3 (serie study-romans renderiza sus 23 estudios multilingües): ' + (t3 ? 'PASS' : 'FAIL'));

  // TEST 4: audience route filters (adultos → many; वयस्क → one)
  RFCStudyApp.route({ name: 'audience', audience: 'वयस्क' });
  const flat4 = JSON.stringify(elements.view.children);
  const t4 = flat4.includes('सुसमाचार') && !flat4.includes('El Evangelio Como Potencia de Dios');
  say('TEST 4 (audiencia वयस्क filtra al estudio hi): ' + (t4 ? 'PASS' : 'FAIL'));

  // TEST 5: play builds URL from content_store_base + series + study, sets now-playing with watermark
  const cat = RFCStudyEngine.state.catalog;
  const series = cat.series[0];
  const study = series.studies[0];
  RFCStudyApp.play(series, study);
  const t5 = elements.player.src === 'https://content.ritmofuegocelestialai.com/study-romans/study-romanos-01-es.mp3'
    && elements['now-playing'].textContent.includes('watermark: ritmo-study:study-romans:study-romans-01:es:1.1.1');
  say('TEST 5 (play arma URL del content store + watermark visible): ' + (t5 ? 'PASS' : 'FAIL'));

  // TEST 6 (delta study): play marca la parte como escuchada (progreso persistido)
  const progRaw = global.localStorage.getItem('RFC_STUDY_PROGRESS');
  const t6 = Array.isArray(JSON.parse(progRaw)) && JSON.parse(progRaw).includes('study-romanos-01-es')
    && RFCStudyApp.isListened('study-romanos-01-es') === true
    && RFCStudyApp.isListened('study-romans-01-en') === false;
  say('TEST 6 (progreso: play persiste la parte escuchada en RFC_STUDY_PROGRESS): ' + (t6 ? 'PASS' : 'FAIL'));

  // TEST 7 (delta study): markListened es un toggle limpio y reversible
  const back7 = RFCStudyApp.markListened('study-romanos-01-es');
  const t7 = back7 === false && RFCStudyApp.isListened('study-romanos-01-es') === false;
  say('TEST 7 (progreso: markListened revierte la marca limpia): ' + (t7 ? 'PASS' : 'FAIL'));

  // TEST 8: unknown hash → home, sin error (fallback del router)
  const r = RFCStudyRouter.parse('#/esta-ruta-no-existe');
  const t8 = r.name === 'home';
  say('TEST 8 (hash desconocido → home, sin error): ' + (t8 ? 'PASS' : 'FAIL'));

  // TEST 9 (Serie S07): setLang('en') re-resuelve i18n, re-renderiza home traducido
  await RFCStudyApp.setLang('en');
  const flat9 = JSON.stringify(elements.view.children);
  const t9 = flat9.includes('studies') && flat9.includes('study-romans')
    && elements['now-playing'].textContent === 'Select a study'
    && elements['audience-nav'].attrs['aria-label'] === 'Audiences';
  say('TEST 9 (setLang en re-renderiza home traducido): ' + (t9 ? 'PASS' : 'FAIL'));

  // TEST 10 (Serie S07): idioma no soportado se rechaza y el render en curso no se rompe
  let rejected = false;
  try {
    await RFCStudyApp.setLang('zh');
  } catch (e) {
    rejected = true;
  }
  RFCStudyApp.route({ name: 'audience', audience: 'adultos' });
  const flat10 = JSON.stringify(elements.view.children);
  const t10 = rejected && flat10.includes('Audience: adultos') && flat10.includes('El Evangelio Como Potencia de Dios');
  say('TEST 10 (idioma no soportado rechazado sin romper render): ' + (t10 ? 'PASS' : 'FAIL'));

  // TEST 11 (Serie S12, item 3a): favoritos persisten en localStorage y el corazón refleja el estado
  const med11 = RFCStudyEngine.state.catalog.series[0].studies[0];
  RFCStudyApp.route({ name: 'series', series_id: 'study-romans' });
  const before11 = RFCStudyEngine.isFavorite(med11.study_id);
  const after11 = RFCStudyEngine.toggleFavorite(med11.study_id);
  const stored11 = JSON.parse(global.localStorage.getItem('RFC_STUDY_FAVORITES'));
  const persisted11 = stored11[0] === med11.study_id && RFCStudyEngine.getFavorites().length === 1;
  RFCStudyApp.route({ name: 'series', series_id: 'study-romans' });
  const flat11 = JSON.stringify(elements.view.children);
  const heart11 = flat11.includes('♥') && flat11.includes('fav-btn active');
  RFCStudyEngine.toggleFavorite(med11.study_id);
  const removed11 = RFCStudyEngine.getFavorites().length === 0;
  const t11 = before11 === false && after11 === true && persisted11 && heart11 && removed11;
  say('TEST 11 (favoritos: toggle persiste en localStorage, render pinta ♥, reversión limpia): ' + (t11 ? 'PASS' : 'FAIL'));

  // TEST 12 (Serie S12, item 3b): chips de audiencia pintados del catálogo con links reales
  const nav12 = elements['audience-nav'];
  const navFlat12 = JSON.stringify(nav12.children);
  const t12 = nav12.children.length === 4
    && navFlat12.includes('#/audience/adultos')
    && navFlat12.includes('#/audience/adults')
    && navFlat12.includes('#/audience/' + encodeURIComponent('वयस्क'))
    && navFlat12.includes('#/audience/' + encodeURIComponent('成人'));
  say('TEST 12 (nav pinta 4 chips de audiencia con links #/audience/:a): ' + (t12 ? 'PASS' : 'FAIL'));

  // TEST 13 (ADR 0004): la parte / total de la serie se canta en la meta
  RFCStudyApp.route({ name: 'series', series_id: 'study-romans' });
  const flat13 = JSON.stringify(elements.view.children);
  const t13 = flat13.includes('Part 1/8') && flat13.includes('Part 8/8');
  say('TEST 13 (meta canta la parte de la serie: Part 1/8 … Part 8/8): ' + (t13 ? 'PASS' : 'FAIL'));


  // TEST 14 (Serie S113, 3.4b): catálogo vacío → estado vacío traducido (no rejilla en blanco)
  // y lang dinámico reflejado en <html lang> tras setLang.
  RFCStudyEngine.state.catalog.series = [];
  RFCStudyApp.renderHome();
  const flatEmpty = JSON.stringify(elements.view.children);
  const emptyOk = flatEmpty.includes('published yet');
  RFCStudyApp.route({ name: 'home' });
  const langOk = document.documentElement.lang === 'en';
  say('TEST 14 (catálogo vacío → estado vacío traducido; html lang dinámico): ' + (emptyOk && langOk ? 'PASS' : 'FAIL'));

  const passes = out.filter(l => /^TEST \d+ .*PASS$/.test(l.trim())).length;
  const fails = out.filter(l => /^TEST \d+ .*FAIL$/.test(l.trim())).length;
  const verdict = (fails === 0 && passes === 14);
  say('SMOKE: ' + (verdict ? 'OK 14/14' : 'FAIL (' + passes + ' PASS / ' + fails + ' FAIL)'));
  process.exit(verdict ? 0 : 1);
}, 400);
