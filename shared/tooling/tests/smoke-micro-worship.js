// smoke-micro-worship.js — criterios VISION §2.6.4/§3 del micro ritmo-worship
// Serie S06. Boots the micro in isolation (only its own files — proves §2.6.4.1:
// erasing the repo root does NOT break the micro), routes home/album/genre,
// plays (URL construction), falls gracefully on broken catalog.

const fs = require('fs');
const path = require('path');
const MICRO = 'micros/ritmo-worship';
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
  view: mkNode(), player: mkNode(), 'now-playing': mkNode(), 'genre-nav': mkNode()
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
// localStorage stub (Serie S08, item 3): storage real de memoria para favoritos — fidelidad del navegador
var __store = {};
global.localStorage = {
  getItem: function (k) { return (k in __store) ? __store[k] : null; },
  setItem: function (k, v) { __store[k] = String(v); },
  removeItem: function (k) { delete __store[k]; }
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
eval(rd('router.js'));
eval(rd('script.js'));

const realLog = console.error;
const out = [];
const say = s => { out.push(s); realLog(s); };
let rc = 1;

setTimeout(async () => {
  // TEST 1: boot in isolation — catalog loaded, 6 tracks counted
  const t1 = !!RFCWorshipEngine.state.catalog && out2count();
  function out2count() {
    const albums = RFCWorshipEngine.state.catalog.albums;
    let n = 0;
    albums.forEach(a => { n += a.tracks.length; });
    return n === 6;
  }
  say('TEST 1 (boot aislado, catálogo 6 tracks): ' + (t1 ? 'PASS' : 'FAIL'));

  // TEST 2: home renders 3 album cards
  RFCWorshipApp.route({ name: 'home' });
  const flat = JSON.stringify(elements.view.children);
  const t2 = flat.includes('fuego-vol-1') && flat.includes('still-vol-1') && flat.includes('aleluia-vol-1') && flat.includes('\u00c1lbumes')
    && flat.includes('4 tracks · ') && flat.includes('1 track · ');
  say('TEST 2 (home renderiza 3 álbumes): ' + (t2 ? 'PASS' : 'FAIL'));

  // TEST 3: album route renders its tracks
  RFCWorshipApp.route({ name: 'album', album_id: 'fuego-vol-1' });
  const flat3 = JSON.stringify(elements.view.children);
  const t3 = flat3.includes('Fuego Que No Consume') && flat3.includes('Cada Mañana') && flat3.includes('Lift My Eyes') && flat3.includes('Bondade');
  say('TEST 3 (álbum fuego-vol-1 renderiza 4 tracks): ' + (t3 ? 'PASS' : 'FAIL'));

  // TEST 4: genre route filters (rock → Still My Soul only)
  RFCWorshipApp.route({ name: 'genre', genre: 'rock' });
  const flat4 = JSON.stringify(elements.view.children);
  const t4 = flat4.includes('Still My Soul') && !flat4.includes('Fuego Que No Consume');
  say('TEST 4 (género rock filtra a Still My Soul): ' + (t4 ? 'PASS' : 'FAIL'));

  // TEST 5: play builds URL from content_store_base + album + track, sets now-playing with watermark
  const cat = RFCWorshipEngine.state.catalog;
  const album = cat.albums[0];
  const track = album.tracks[0];
  RFCWorshipApp.play(album, track);
  const t5 = elements.player.src === 'https://content.ritmofuegocelestialai.com/fuego-vol-1/trap/trap-vol-1-001-es.mp3'
    && elements['now-playing'].textContent.includes('watermark: ritmo-worship:fuego-vol-1:trap-vol-1-001:es:1.1.1');
  say('TEST 5 (play arma URL del content store + watermark visible): ' + (t5 ? 'PASS' : 'FAIL'));

  // TEST 6: unknown hash → home, sin error (fallback del router)
  const r = RFCWorshipRouter.parse('#/esta-ruta-no-existe');
  const t6 = r.name === 'home';
  say('TEST 6 (hash desconocido → home, sin error): ' + (t6 ? 'PASS' : 'FAIL'));

  // TEST 7 (Serie S07): setLang('en') re-resuelve i18n, re-renderiza home traducido y now-playing
  await RFCWorshipApp.setLang('en');
  const flat7 = JSON.stringify(elements.view.children);
  const t7 = flat7.includes('Albums')
    && !flat7.includes('\u00c1lbumes')
    && flat7.includes('fuego-vol-1')
    && elements['now-playing'].textContent === 'Select a track'
    && elements['genre-nav'].attrs['aria-label'] === 'Genres';
  say('TEST 7 (setLang en re-renderiza home + now-playing traducidos): ' + (t7 ? 'PASS' : 'FAIL'));

  // TEST 8 (Serie S07): idioma no soportado se rechaza y el render en curso no se rompe
  let rejected = false;
  try {
    await RFCWorshipApp.setLang('zh');
  } catch (e) {
    rejected = true;
  }
  RFCWorshipApp.route({ name: 'genre', genre: 'rock' });
  const flat8 = JSON.stringify(elements.view.children);
  const t8 = rejected
    && flat8.includes('Genre: rock')
    && flat8.includes('Still My Soul')
    && elements['genre-nav'].attrs['aria-label'] === 'Genres';
  say('TEST 8 (idioma no soportado rechazado sin romper render): ' + (t8 ? 'PASS' : 'FAIL'));

  // TEST 9 (Serie S07, item 4): chips de género pintados desde config.genres, links reales
  RFCWorshipApp.renderGenreNav();
  const flat9 = JSON.stringify(elements['genre-nav'].children);
  const t9 = flat9.includes('"trap"') && flat9.includes('"reverente"')
    && flat9.includes('#/genre/gospel') && elements['genre-nav'].children.length === 6;
  say('TEST 9 (nav pinta 6 chips de género con links #/genre/:g): ' + (t9 ? 'PASS' : 'FAIL'));

  // TEST 10 (Serie S08, item 3): favoritos persisten en localStorage y el corazón refleja el estado
  const cat10 = RFCWorshipEngine.state.catalog;
  const track10 = cat10.albums[0].tracks[0];
  RFCWorshipApp.route({ name: 'album', album_id: 'fuego-vol-1' });
  // Contrato público auditado: toggleFavorite ↔ storage ↔ isFavorite ↔ render (♥ en el DOM)
  const before = RFCWorshipEngine.isFavorite(track10.track_id);
  const after = RFCWorshipEngine.toggleFavorite(track10.track_id);
  const stored = JSON.parse(global.localStorage.getItem('RFC_WORSHIP_FAVORITES'));
  const persistedOk = stored[0] === track10.track_id && RFCWorshipEngine.getFavorites().length === 1;
  // El render marca el corazón activo para el track favorito
  RFCWorshipApp.route({ name: 'album', album_id: 'fuego-vol-1' });
  const flat10 = JSON.stringify(elements.view.children);
  const heartRendered = flat10.includes('♥') && flat10.includes('fav-btn active');
  // Cleanup: revertir y verificar el estado vacío
  RFCWorshipEngine.toggleFavorite(track10.track_id);
  const removed = RFCWorshipEngine.getFavorites().length === 0;
  const t10 = before === false && after === true && persistedOk && heartRendered && removed;
  say('TEST 10 (favoritos: toggle persiste en localStorage, render pinta ♥, reversión limpia): ' + (t10 ? 'PASS' : 'FAIL'));


  // TEST 11 (Serie S113, 3.4b): catálogo vacío → estado vacío traducido (no rejilla en blanco)
  // y lang dinámico reflejado en <html lang> tras setLang.
  cat.albums = [];
  RFCWorshipApp.renderHome();
  const flatEmpty = JSON.stringify(elements.view.children);
  const emptyOk = flatEmpty.includes('published yet');
  RFCWorshipApp.route({ name: 'home' });
  const langOk = document.documentElement.lang === 'en';
  say('TEST 11 (catálogo vacío → estado vacío traducido; html lang dinámico): ' + (emptyOk && langOk ? 'PASS' : 'FAIL'));

  const passes = out.filter(l => /^TEST \d+ .*PASS$/.test(l.trim())).length;
  const fails = out.filter(l => /^TEST \d+ .*FAIL$/.test(l.trim())).length;
  const verdict = (fails === 0 && passes === 11);
  say('SMOKE: ' + (verdict ? 'OK 11/11' : 'FAIL (' + passes + ' PASS / ' + fails + ' FAIL)'));
  process.exit(verdict ? 0 : 1);
}, 400);
