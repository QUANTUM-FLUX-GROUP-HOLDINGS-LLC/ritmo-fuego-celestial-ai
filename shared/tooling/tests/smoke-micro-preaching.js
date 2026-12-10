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
  getElementById(id) { return elements[id] || null; },
  createElement: mkNode,
  addEventListener() {}
};
global.window = global;
global.RFC_SHELL_FORCE_LANG = 'es';      // shell canta es — escenario determinista del smoke (Serie S07)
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
    && flat.includes('heroes-vol-1') && flat.includes('pastor-vol-1') && flat.includes('Series');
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
  const t8 = flat8.includes('sermons') && flat8.includes('fe-vol-1')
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

  const passes = out.filter(l => /^TEST \d+ .*PASS$/.test(l.trim())).length;
  const fails = out.filter(l => /^TEST \d+ .*FAIL$/.test(l.trim())).length;
  const verdict = (fails === 0 && passes === 9);
  say('SMOKE: ' + (verdict ? 'OK 9/9' : 'FAIL (' + passes + ' PASS / ' + fails + ' FAIL)'));
  process.exit(verdict ? 0 : 1);
}, 400);
