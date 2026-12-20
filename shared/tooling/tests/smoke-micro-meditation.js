// smoke-micro-meditation.js — criterios VISION §2.6.4/§3 del micro ritmo-meditation
// Serie S08. Réplica del smoke del molde (S06/S07). Boots the micro in isolation
// (only its own files — proves §2.6.4.1), routes home/series/audience, plays (URL
// construction), delta timer (loop/fade toggles + estado), i18n setLang, graceful falls.

const fs = require('fs');
const path = require('path');
const MICRO = 'micros/ritmo-meditation';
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
  'audience-nav': mkNode(), 'loading-note': mkNode(),
  'btn-loop': mkNode(), 'btn-fadeout': mkNode()
};
elements.player.load = () => {};
elements.player.play = () => Promise.resolve();
elements.player.pause = () => { elements.player.paused = true; };  // fidelidad del <audio> real (vacuna S05)

global.document = {
  readyState: 'complete',
  documentElement: { lang: '' },
  getElementById(id) { return elements[id] || null; },
  createElement: mkNode,
  addEventListener() {}
};
global.window = global;
global.RFC_SHELL_FORCE_LANG = 'es';      // shell canta es — escenario determinista (Serie S07)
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
  // TEST 1: boot in isolation — catalog loaded, 9 meditaciones counted
  const t1 = !!RFCMeditationEngine.state.catalog && out2count();
  function out2count() {
    const series = RFCMeditationEngine.state.catalog.series;
    let n = 0;
    series.forEach(s => { n += s.meditations.length; });
    return n === 9;
  }
  say('TEST 1 (boot aislado, catálogo 9 meditaciones): ' + (t1 ? 'PASS' : 'FAIL'));

  // TEST 2: home renders 3 series cards
  RFCMeditationApp.route({ name: 'home' });
  const flat = JSON.stringify(elements.view.children);
  const t2 = flat.includes('paz-vol-1') && flat.includes('ninos-vol-1') && flat.includes('teen-vol-1') && flat.includes('Series')
    && flat.includes('7 meditaciones · ') && flat.includes('1 meditación · ');
  say('TEST 2 (home renderiza 3 series): ' + (t2 ? 'PASS' : 'FAIL'));

  // TEST 3: series route renders its meditaciones (paz-vol-1 → 7, incluye Descanso en Salmos)
  RFCMeditationApp.route({ name: 'series', series_id: 'paz-vol-1' });
  const flat3 = JSON.stringify(elements.view.children);
  const t3 = flat3.includes('Descanso en Salmos') && flat3.includes('Rest in His Presence') && flat3.includes('शांति');
  say('TEST 3 (serie paz-vol-1 renderiza sus 7 meditaciones multilingües): ' + (t3 ? 'PASS' : 'FAIL'));

  // TEST 4: audience route filters (niños → Dios me cuida only)
  RFCMeditationApp.route({ name: 'audience', audience: 'niños' });
  const flat4 = JSON.stringify(elements.view.children);
  const t4 = flat4.includes('Dios me cuida') && !flat4.includes('Descanso en Salmos');
  say('TEST 4 (audiencia niños filtra a Dios me cuida): ' + (t4 ? 'PASS' : 'FAIL'));

  // TEST 5: play builds URL from content_store_base + series + meditation, sets now-playing with watermark
  const cat = RFCMeditationEngine.state.catalog;
  const series = cat.series[0];
  const meditation = series.meditations[0];
  RFCMeditationApp.play(series, meditation);
  const t5 = elements.player.src === 'https://content.ritmofuegocelestialai.com/paz-vol-1/dormir-salmos-001.mp3'
    && elements['now-playing'].textContent.includes('watermark: ritmo-meditation:paz-vol-1:dormir-salmos-001:es:1.1.1');
  say('TEST 5 (play arma URL del content store + watermark visible): ' + (t5 ? 'PASS' : 'FAIL'));

  // TEST 6 (delta meditation): toggle loop cambia player.loop y el estado del timer
  const before = elements.player.loop;
  const loopOn = RFCMeditationApp.toggleLoop();
  const t6 = loopOn === true && elements.player.loop === true && before !== undefined;
  say('TEST 6 (toggle loop enciende player.loop y timer.loop): ' + (t6 ? 'PASS' : 'FAIL'));

  // TEST 7 (delta meditation): fade-out programa el reloj sobre duration_min y apaga al terminar
  const fadeOn = RFCMeditationApp.toggleFadeout();
  RFCMeditationApp.play(series, meditation); // 5 min → reloj arranca
  const clockRunning = RFCMeditationApp.timer.interval !== null && RFCMeditationApp.timer.remaining_sec === 300;
  // Simular el final del fundido: adelantar el reloj a 1s y dejar correr el interval
  RFCMeditationApp.timer.remaining_sec = 1;
  await new Promise(r => setTimeout(r, 1300));
  const fadedOut = elements.player.paused === true && RFCMeditationApp.timer.interval === null
    && elements['now-playing'].textContent.includes('buenas noches');
  const t7 = fadeOn === true && clockRunning && fadedOut;
  say('TEST 7 (fade-out corre el reloj, funde y canta buenas noches): ' + (t7 ? 'PASS' : 'FAIL'));

  // TEST 8: unknown hash → home, sin error (fallback del router)
  const r = RFCMeditationRouter.parse('#/esta-ruta-no-existe');
  const t8 = r.name === 'home';
  say('TEST 8 (hash desconocido → home, sin error): ' + (t8 ? 'PASS' : 'FAIL'));

  // TEST 9 (Serie S07): setLang('en') re-resuelve i18n, re-renderiza home traducido y now-playing
  await RFCMeditationApp.setLang('en');
  const flat9 = JSON.stringify(elements.view.children);
  const t9 = flat9.includes('meditations') && flat9.includes('paz-vol-1')
    && elements['now-playing'].textContent === 'Select a meditation'
    && elements['audience-nav'].attrs['aria-label'] === 'Audiences';
  say('TEST 9 (setLang en re-renderiza home + fade_complete traducido): ' + (t9 ? 'PASS' : 'FAIL'));

  // TEST 10 (Serie S07): idioma no soportado se rechaza y el render en curso no se rompe
  let rejected = false;
  try {
    await RFCMeditationApp.setLang('zh');
  } catch (e) {
    rejected = true;
  }
  RFCMeditationApp.route({ name: 'audience', audience: 'niños' });
  const flat10 = JSON.stringify(elements.view.children);
  const t10 = rejected && flat10.includes('Audience: niños') && flat10.includes('Dios me cuida');
  say('TEST 10 (idioma no soportado rechazado sin romper render): ' + (t10 ? 'PASS' : 'FAIL'));

  // TEST 11 (Serie S12, item 3a): favoritos persisten en localStorage y el corazón refleja el estado
  const cat11 = RFCMeditationEngine.state.catalog;
  const med11 = cat11.series[0].meditations[0];
  RFCMeditationApp.route({ name: 'series', series_id: med11.series_id || 'paz-vol-1' });
  // Contrato público auditado: toggleFavorite ↔ storage ↔ isFavorite ↔ render (♥ en el DOM)
  const before11 = RFCMeditationEngine.isFavorite(med11.meditation_id);
  const after11 = RFCMeditationEngine.toggleFavorite(med11.meditation_id);
  const stored11 = JSON.parse(global.localStorage.getItem('RFC_MEDITATION_FAVORITES'));
  const persisted11 = stored11[0] === med11.meditation_id && RFCMeditationEngine.getFavorites().length === 1;
  // El render marca el corazón activo para la meditación favorita
  RFCMeditationApp.route({ name: 'series', series_id: med11.series_id || 'paz-vol-1' });
  const flat11 = JSON.stringify(elements.view.children);
  const heart11 = flat11.includes('♥') && flat11.includes('fav-btn active');
  // Cleanup: revertir y verificar el estado vacío
  RFCMeditationEngine.toggleFavorite(med11.meditation_id);
  const removed11 = RFCMeditationEngine.getFavorites().length === 0;
  const t11 = before11 === false && after11 === true && persisted11 && heart11 && removed11;
  say('TEST 11 (favoritos: toggle persiste en localStorage, render pinta ♥, reversión limpia): ' + (t11 ? 'PASS' : 'FAIL'));

  // TEST 12 (Serie S12, item 3b): chips de audiencia pintados del catálogo con links reales
  const nav12 = elements['audience-nav'];
  const navFlat12 = JSON.stringify(nav12.children);
  const adultos12 = navFlat12.includes('"adultos"') && navFlat12.includes('#/audience/adultos');
  const ninos12 = navFlat12.includes('"niños"') && navFlat12.includes('#/audience/' + encodeURIComponent('niños'));
  const teens12 = navFlat12.includes('"adolescentes"') && navFlat12.includes('#/audience/' + encodeURIComponent('adolescentes'));
  const count12 = nav12.children.length;
  const t12 = count12 === 3 && adultos12 && ninos12 && teens12;
  say('TEST 12 (nav pinta 3 chips de audiencia con links #/audience/:a): ' + (t12 ? 'PASS' : 'FAIL'));


  // TEST 13 (Serie S113, 3.4b): catálogo vacío → estado vacío traducido (no rejilla en blanco)
  // y lang dinámico reflejado en <html lang> tras setLang.
  RFCMeditationEngine.state.catalog.series = [];
  RFCMeditationApp.renderHome();
  const flatEmpty = JSON.stringify(elements.view.children);
  const emptyOk = flatEmpty.includes('published yet');
  RFCMeditationApp.route({ name: 'home' });
  const langOk = document.documentElement.lang === 'en';
  say('TEST 13 (catálogo vacío → estado vacío traducido; html lang dinámico): ' + (emptyOk && langOk ? 'PASS' : 'FAIL'));

  // TEST 14 (Serie S119): los chips del timer (loop/fade-out) se traducen con el
  // idioma — antes quedaban fijos en español (y en index-en.html se veían en es).
  await RFCMeditationApp.setLang('es');
  const chipsEs = elements['btn-loop'].textContent === '🔁 Repetir'
    && elements['btn-fadeout'].textContent === '🌙 Fundido para dormir';
  await RFCMeditationApp.setLang('en');
  const chipsEn = elements['btn-loop'].textContent === '🔁 Loop'
    && elements['btn-fadeout'].textContent === '🌙 Sleep fade-out';
  say('TEST 14 (chips del timer traducidos es↔en): ' + (chipsEs && chipsEn ? 'PASS' : 'FAIL'));

  const passes = out.filter(l => /^TEST \d+ .*PASS$/.test(l.trim())).length;
  const fails = out.filter(l => /^TEST \d+ .*FAIL$/.test(l.trim())).length;
  const verdict = (fails === 0 && passes === 14);
  say('SMOKE: ' + (verdict ? 'OK 14/14' : 'FAIL (' + passes + ' PASS / ' + fails + ' FAIL)'));
  process.exit(verdict ? 0 : 1);
}, 400);
