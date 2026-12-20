// engine.js — Motor del micro ritmo-study (VISION §3: carpeta autónoma)
// Serie S107. Réplica del molde worship/preaching/meditation (S06/S07/S08):
// carga data/index.json por fetch, URLs de audio desde config, i18n propio.
// CERO referencias a la raíz (VISION 2.6.4).
// Delta study (ADR 0004): studios expositivos multi-parte (studies), con
// progreso por parte; sin loop/fade — el estudio se escucha en orden.

(function () {
  'use strict';

  var Engine = {};

  Engine.state = {
    config: null,
    catalog: null,   // data/index.json (series/estudios)
    current: null,   // estudio en reproducción
    lang: null,      // idioma UI resuelto (es|en)
    dict: null       // i18n/<lang>.json
  };

  Engine.SUPPORTED = { es: true, en: true };

  // Idioma UI del micro (Serie S07): prioridad explícita del shell (RFC_SHELL_FORCE_LANG) > ya forzado > localStorage > navegador > default_language del config.
  Engine.resolveLang = function () {
    var supported = Object.keys(Engine.SUPPORTED);
    if (typeof window.RFC_SHELL_FORCE_LANG === 'string'
        && Engine.SUPPORTED[window.RFC_SHELL_FORCE_LANG]) {
      return window.RFC_SHELL_FORCE_LANG;
    }
    if (Engine.state.lang && Engine.SUPPORTED[Engine.state.lang]) {
      return Engine.state.lang; // ya forzado
    }
    var saved = null;
    try { saved = window.localStorage.getItem('RFC_MICRO_LANG'); } catch (e) { saved = null; }
    if (saved && Engine.SUPPORTED[saved]) { return saved; }
    var nav = (window.navigator && (window.navigator.userLanguage || window.navigator.language)) || '';
    var nav2 = String(nav).toLowerCase().split('-')[0];
    if (Engine.SUPPORTED[nav2]) { return nav2; }
    if (Engine.state.config && Engine.state.config.default_language) {
      var def = String(Engine.state.config.default_language).toLowerCase();
      if (Engine.SUPPORTED[def]) { return def; }
    }
    return supported[0];
  };

  Engine.log = function () {
    if (window.console && console.log) {
      console.log.apply(console, ['[study-engine]'].concat([].slice.call(arguments)));
    }
  };

  Engine.fetchJSON = function (url) {
    return fetch(url, {
      method: 'GET',
      headers: { 'Accept': 'application/json' },
      cache: 'no-store'
    }).then(function (res) {
      if (!res.ok) { throw new Error('HTTP ' + res.status); }
      return res.json();
    });
  };

  Engine.boot = function () {
    return Promise.all([
      Engine.fetchJSON('config.json'),
      Engine.fetchJSON('data/index.json')
    ]).then(function (pair) {
      Engine.state.config = pair[0];
      Engine.state.catalog = pair[1];
      // i18n (Serie S07): cargar el diccionario del idioma resuelto
      var lang = Engine.resolveLang();
      return Engine.fetchJSON('i18n/' + lang + '.json').then(function (dict) {
        Engine.state.lang = lang;
        Engine.state.dict = dict;
        Engine.log('boot OK —', countStudies(pair[1]), 'estudios, lang', lang);
        return Engine.state.catalog;
      });
    });

    function countStudies(cat) {
      var n = 0;
      var series = (cat && cat.series) || [];
      for (var i = 0; i < series.length; i++) { n += series[i].studies.length; }
      return n;
    }
  };

  // Cambio de idioma UI (Serie S07): fuerza idioma soportado, persiste, recarga diccionario.
  Engine.setForceLang = function (lang) {
    var norm = String(lang || '').toLowerCase().split('-')[0];
    if (!Engine.SUPPORTED[norm]) {
      return Promise.reject(new Error('unsupported language: ' + lang));
    }
    Engine.state.lang = norm;
    try { window.localStorage.setItem('RFC_MICRO_LANG', norm); } catch (e) { /* storage puede faltar */ }
    return Engine.fetchJSON('i18n/' + norm + '.json').then(function (dict) {
      Engine.state.dict = dict;
      return norm;
    });
  };

  // Traducción de claves UI (Serie S07): 'ui.series', 'header.tagline', …
  // S113: fallback opcional — si el diccionario aún no cargó (boot fallido),
  // el usuario ve el texto por defecto y no la llave cruda 'ui.load_failed'.
  Engine.t = function (key, fallback) {
    var d = Engine.state.dict;
    if (!d) { return fallback || key; }
    var parts = String(key).split('.');
    var cur = d;
    for (var i = 0; i < parts.length; i++) {
      if (cur == null || typeof cur !== 'object') { return fallback || key; }
      cur = cur[parts[i]];
    }
    return (typeof cur === 'string') ? cur : (fallback || key);
  };

  // URL absoluta de audio: content_store_base + series_id + '/' + study.audio_url
  Engine.audioURL = function (series, study) {
    var base = (Engine.state.config && Engine.state.config.content_store_base) || '';
    var ser = series && series.series_id ? series.series_id + '/' : '';
    return base + ser + study.audio_url;
  };

  Engine.setPlaying = function (series, study) {
    Engine.state.current = { series: series, study: study };
  };

  // ── Favoritos (Serie S12, item 3a): réplica del molde worship, storage propio ──
  // La clave vive bajo el id del micro — dos micros nunca comparten storage.
  Engine.FAV_KEY = 'RFC_STUDY_FAVORITES';

  Engine.getFavorites = function () {
    try {
      var raw = window.localStorage.getItem(Engine.FAV_KEY);
      var list = raw ? JSON.parse(raw) : [];
      return Array.isArray(list) ? list : [];
    } catch (e) { return []; }
  };

  Engine.isFavorite = function (studyId) {
    return Engine.getFavorites().indexOf(studyId) !== -1;
  };

  Engine.toggleFavorite = function (studyId) {
    var list = Engine.getFavorites();
    var i = list.indexOf(studyId);
    if (i !== -1) {
      list.splice(i, 1);
    } else {
      list.push(studyId);
    }
    try { window.localStorage.setItem(Engine.FAV_KEY, JSON.stringify(list)); } catch (e) { /* storage puede faltar */ }
    return Engine.isFavorite(studyId);
  };

  window.RFCStudyEngine = {
    boot: Engine.boot,
    state: Engine.state,
    audioURL: Engine.audioURL,
    setPlaying: Engine.setPlaying,
    setForceLang: Engine.setForceLang,
    t: Engine.t,
    resolveLang: Engine.resolveLang,
    SUPPORTED: Engine.SUPPORTED,
    getFavorites: Engine.getFavorites,
    isFavorite: Engine.isFavorite,
    toggleFavorite: Engine.toggleFavorite
  };

})();
