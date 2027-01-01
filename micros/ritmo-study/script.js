// script.js — Lógica de UI del micro ritmo-study (VISION §3)
// Serie S107. Réplica del molde worship/preaching/meditation (S06/S07/S08):
// render de home (series), series (estudios), audience (filtro); player fijo.
// Delta study (ADR 0004): studios expositivos multi-parte con PROGRESO por parte
// (marcar escuchado) — sin loop/fade: el estudio se escucha en orden.
// Sin framework, sin imports externos.

(function () {
  'use strict';

  var App = {};

  App.boot = function () {
    var engine = window.RFCStudyEngine;
    if (!engine) {
      console.error('[study-app] engine.js no cargó');
      return;
    }
    engine.boot().then(function () {
      App.applyHeader();
      App.renderAudienceNav();
      window.RFCStudyRouter.listen(App.route);
    }).catch(function (err) {
      console.error('[study-app] boot falló:', err);
      App.showError(engine.t('ui.load_failed', 'No pudimos cargar el catálogo. Reintentando…'));
    });
  };

  // Chips de audiencia navegables (Serie S12, item 3b): réplica del molde.
  App.renderAudienceNav = function () {
    var engine = window.RFCStudyEngine;
    var nav = document.getElementById('audience-nav');
    if (!nav) { return; }
    var seen = {};
    var order = [];
    var cat = engine.state && engine.state.catalog;
    if (!cat) { return; }
    for (var i = 0; i < cat.series.length; i++) {
      var studies = cat.series[i].studies || [];
      for (var j = 0; j < studies.length; j++) {
        var a = studies[j].audience;
        if (a && !seen[a]) {
          seen[a] = true;
          order.push(a);
        }
      }
    }
    nav.innerHTML = '';
    if (order.length === 0) { return; }
    for (var k = 0; k < order.length; k++) {
      var chip = document.createElement('a');
      chip.className = 'genre-chip';
      chip.href = '#/audience/' + encodeURIComponent(order[k]);
      chip.textContent = order[k];
      nav.appendChild(chip);
    }
  };

  // Encabezado/estáticos traducibles (Serie S07): se repintan al cambiar de idioma.
  App.applyHeader = function () {
    var engine = window.RFCStudyEngine;
    var map = [
      ['tagline', 'header.tagline'],
      ['ai-badge', 'header.badge_ai'],
      ['now-playing', 'header.select_study'],
      ['loading-note', 'header.loading']
    ];
    for (var i = 0; i < map.length; i++) {
      var el = document.getElementById(map[i][0]);
      if (el) { el.textContent = engine.t(map[i][1]); }
    }
    var nav = document.getElementById('audience-nav');
    if (nav) { nav.setAttribute('aria-label', engine.t('header.audience_nav')); }
  };

  // Cambio de idioma UI (Serie S07): re-resuelve i18n + re-render.
  App.setLang = function (lang) {
    var engine = window.RFCStudyEngine;
    return engine.setForceLang(lang).then(function (ok) {
      App.applyHeader();
      if (document.documentElement) { document.documentElement.lang = ok; }  // S113: lang dinámico real
      App.route(window.RFCStudyRouter.parse(window.location.hash));
      return ok;
    });
  };

  // Marca el chip activo del nav (aria-current + clase active) según la ruta actual.
  // Compara con endsWith: chip.href es relativo en el stub de tests y absoluto en el navegador.
  App.markActiveNav = function (route) {
    var nav = document.getElementById('audience-nav');
    if (!nav) { return; }
    var activeHref = null;
    if (route && route.name === 'audience' && route.audience) {
      activeHref = '#/audience/' + encodeURIComponent(route.audience);
    }
    var chips = nav.children || [];
    for (var i = 0; i < chips.length; i++) {
      var chip = chips[i];
      if (activeHref && typeof chip.href === 'string' && chip.href.endsWith(activeHref)) {
        chip.setAttribute('aria-current', 'page');
        chip.className = 'genre-chip active';
      } else {
        chip.setAttribute('aria-current', 'false');
        chip.className = 'genre-chip';
      }
    }
  };

  App.route = function (route) {
    App.markActiveNav(route);
    if (route.name === 'series') {
      var series = App.findSeries(route.series_id);
      if (series) { App.renderSeries(series); return; }
    }
    if (route.name === 'audience') {
      App.renderAudience(route.audience);
      return;
    }
    App.renderHome();
  };

  App.findSeries = function (id) {
    var series = window.RFCStudyEngine.state.catalog.series;
    for (var i = 0; i < series.length; i++) {
      if (series[i].series_id === id) { return series[i]; }
    }
    return null;
  };

  App.renderHome = function () {
    var engine = window.RFCStudyEngine;
    var root = document.getElementById('view');
    var cat = engine.state.catalog;
    root.innerHTML = '';
    var h = document.createElement('h2');
    h.textContent = engine.t('ui.series');
    root.appendChild(h);

    var grid = document.createElement('div');
    grid.className = 'series-grid';
    for (var i = 0; i < cat.series.length; i++) {
      var ser = cat.series[i];
      var card = document.createElement('a');
      card.className = 'series-card';
      card.href = '#/series/' + ser.series_id;
      var title = document.createElement('span');
      title.className = 'series-title';
      title.textContent = ser.title;
      var meta = document.createElement('span');
      meta.className = 'series-meta';
      meta.textContent = ser.studies.length + ' ' + engine.t(ser.studies.length === 1 ? 'ui.studies_unit_one' : 'ui.studies_unit_many') + ' · ' + ser.language;
      card.appendChild(title);
      card.appendChild(meta);
      grid.appendChild(card);
    }
    if (cat.series.length === 0) {
      // S113 (3.4b): catálogo vacío → estado vacío traducido, no una rejilla en blanco
      var empty = document.createElement('p');
      empty.className = 'empty';
      empty.textContent = engine.t('ui.empty_catalog', 'No hay contenido publicado todavía.');
      root.appendChild(empty);
      return;
    }
    root.appendChild(grid);
  };

  App.renderSeries = function (series) {
    var engine = window.RFCStudyEngine;
    var root = document.getElementById('view');
    root.innerHTML = '';

    var back = document.createElement('a');
    back.href = '#/';
    back.className = 'back-link';
    back.textContent = '← ' + engine.t('ui.series');
    root.appendChild(back);

    var h = document.createElement('h2');
    h.textContent = series.title;
    root.appendChild(h);

    var list = document.createElement('ul');
    list.className = 'meditation-list';
    for (var i = 0; i < series.studies.length; i++) {
      list.appendChild(App.renderStudy(series, series.studies[i]));
    }
    root.appendChild(list);
  };

  App.renderAudience = function (audience) {
    var engine = window.RFCStudyEngine;
    var root = document.getElementById('view');
    var cat = engine.state.catalog;
    root.innerHTML = '';

    var back = document.createElement('a');
    back.href = '#/';
    back.className = 'back-link';
    back.textContent = '← ' + engine.t('ui.series');
    root.appendChild(back);

    var h = document.createElement('h2');
    h.textContent = engine.t('ui.audience_label') + audience;
    root.appendChild(h);

    var list = document.createElement('ul');
    list.className = 'meditation-list';
    var count = 0;
    for (var i = 0; i < cat.series.length; i++) {
      var ser = cat.series[i];
      for (var j = 0; j < ser.studies.length; j++) {
        if (ser.studies[j].audience === audience) {
          list.appendChild(App.renderStudy(ser, ser.studies[j]));
          count++;
        }
      }
    }
    if (count === 0) {
      var empty = document.createElement('p');
      empty.className = 'empty';
      empty.textContent = engine.t('ui.empty_audience');
      root.appendChild(empty);
    }
    root.appendChild(list);
  };

  App.renderStudy = function (series, study) {
    var engine = window.RFCStudyEngine;
    var li = document.createElement('li');
    li.className = 'meditation-item';

    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'play-btn';
    btn.textContent = '▶ ' + study.title;
    btn.addEventListener('click', function () {
      App.play(series, study);
    });
    li.appendChild(btn);

    // Favorito (Serie S12, item 3a): réplica del molde — corazón, storage propio
    var fav = document.createElement('button');
    fav.type = 'button';
    fav.className = 'fav-btn' + (engine.isFavorite(study.study_id) ? ' active' : '');
    fav.textContent = engine.isFavorite(study.study_id) ? '♥' : '♡';
    fav.setAttribute('aria-label', engine.t('ui.favorite_toggle'));
    fav.setAttribute('data-study-id', study.study_id);
    fav.addEventListener('click', function () {
      var on = engine.toggleFavorite(study.study_id);
      fav.textContent = on ? '♥' : '♡';
      fav.className = 'fav-btn' + (on ? ' active' : '');
    });
    li.appendChild(fav);

    var meta = document.createElement('span');
    meta.className = 'meditation-meta';
    meta.textContent = ' · ' + study.language + ' · ' + study.duration_min + ' min · ' + study.audience
      + ' · ' + engine.t('ui.part_of') + ' ' + study.part + '/' + study.total_parts;
    li.appendChild(meta);

    return li;
  };

  // ── Delta study (ADR 0004): PROGRESO por parte — el estudio se escucha en orden ──
  // Estado persistido en localStorage con clave propia del micro (dos micros
  // nunca comparten storage, S12 §2). Guarda los study_id escuchados.
  App.PROGRESS_KEY = 'RFC_STUDY_PROGRESS';

  App.getProgress = function () {
    try {
      var raw = window.localStorage.getItem(App.PROGRESS_KEY);
      var list = raw ? JSON.parse(raw) : [];
      return Array.isArray(list) ? list : [];
    } catch (e) { return []; }
  };

  App.isListened = function (studyId) {
    return App.getProgress().indexOf(studyId) !== -1;
  };

  App.markListened = function (studyId) {
    var list = App.getProgress();
    var i = list.indexOf(studyId);
    if (i !== -1) { list.splice(i, 1); } else { list.push(studyId); }
    try { window.localStorage.setItem(App.PROGRESS_KEY, JSON.stringify(list)); } catch (e) { /* storage puede faltar */ }
    return App.isListened(studyId);
  };

  App.play = function (series, study) {
    var engine = window.RFCStudyEngine;
    var player = document.getElementById('player');
    if (!player) { return; }
    engine.setPlaying(series, study);
    player.src = engine.audioURL(series, study);
    player.load();
    player.play().catch(function (err) {
      console.error('[study-app] play falló (audio aún no publicado):', err);
    });
    var now = document.getElementById('now-playing');
    if (now) {
      now.textContent = study.title + ' — ' + study.ai_disclosure + ' · watermark: ' + study.watermark_id;
    }
    App.markListened(study.study_id);
  };

  App.showError = function (msg) {
    var root = document.getElementById('view');
    if (!root) { return; }
    root.innerHTML = '';
    var box = document.createElement('div');
    box.className = 'load-failed';
    box.setAttribute('role', 'alert');
    var p = document.createElement('p');
    p.textContent = msg;
    box.appendChild(p);
    root.appendChild(box);
  };

  window.RFCStudyApp = App;

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', App.boot);
  } else {
    App.boot();
  }

})();
