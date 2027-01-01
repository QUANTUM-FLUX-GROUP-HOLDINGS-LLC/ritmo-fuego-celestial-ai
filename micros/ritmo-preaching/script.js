// script.js — Lógica de UI del micro ritmo-preaching (VISION §3)
// Serie S07. Réplica del molde worship (S06/S07): render de home (series),
// series (sermones), audience (filtro); player fijo + panel de transcripción.
// Sin framework, sin imports externos.

(function () {
  'use strict';

  var App = {};

  App.boot = function () {
    var engine = window.RFCPreachingEngine;
    if (!engine) {
      console.error('[preaching-app] engine.js no cargó');
      return;
    }
    engine.boot().then(function () {
      App.applyHeader();
      App.renderAudienceNav();
      window.RFCPreachingRouter.listen(App.route);
    }).catch(function (err) {
      console.error('[preaching-app] boot falló:', err);
      App.showError(engine.t('ui.load_failed', 'No pudimos cargar el catálogo. Reintentando…'));
    });
  };

  // Chips de audiencia navegables (Serie S12, item 3b): réplica del molde worship (S07 chips).
  // Del catálogo al DOM — la taxonomía vive en el contenido, no duplicada en config.
  // Links reales a #/audience/:a; repintado al cambiar de idioma vía applyHeader ya no aplica:
  // los nombres de audiencia son datos del catálogo, no traducciones de UI.
  App.renderAudienceNav = function () {
    var engine = window.RFCPreachingEngine;
    var nav = document.getElementById('audience-nav');
    if (!nav) { return; }
    var seen = {};
    var order = [];
    var cat = engine.state && engine.state.catalog;
    if (!cat) { return; }
    for (var i = 0; i < cat.series.length; i++) {
      var sermons = cat.series[i].sermons || [];
      for (var j = 0; j < sermons.length; j++) {
        var a = sermons[j].audience;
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
    var engine = window.RFCPreachingEngine;
    var map = [
      ['tagline', 'header.tagline'],
      ['ai-badge', 'header.badge_ai'],
      ['now-playing', 'header.select_sermon'],
      ['loading-note', 'header.loading']
    ];
    for (var i = 0; i < map.length; i++) {
      var el = document.getElementById(map[i][0]);
      if (el) { el.textContent = engine.t(map[i][1]); }
    }
    var nav = document.getElementById('audience-nav');
    if (nav) { nav.setAttribute('aria-label', engine.t('header.audience_nav')); }
  };

  // Cambio de idioma UI (Serie S07, molde S05): re-resuelve i18n + re-render.
  // Devuelve la promesa de setForceLang; idioma inválido se rechaza sin romper la vista.
  App.setLang = function (lang) {
    var engine = window.RFCPreachingEngine;
    return engine.setForceLang(lang).then(function (ok) {
      App.applyHeader();
      if (document.documentElement) { document.documentElement.lang = ok; }  // S113: lang dinámico real
      App.route(window.RFCPreachingRouter.parse(window.location.hash));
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
    var engine = window.RFCPreachingEngine;
    var cat = engine.state.catalog;
    var root = document.getElementById('view');
    if (!root) { return; }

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
    var series = window.RFCPreachingEngine.state.catalog.series;
    for (var i = 0; i < series.length; i++) {
      if (series[i].series_id === id) { return series[i]; }
    }
    return null;
  };

  App.renderHome = function () {
    var engine = window.RFCPreachingEngine;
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
      meta.textContent = ser.sermons.length + ' ' + engine.t(ser.sermons.length === 1 ? 'ui.sermons_unit_one' : 'ui.sermons_unit_many') + ' · ' + ser.language;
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
    var engine = window.RFCPreachingEngine;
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
    list.className = 'sermon-list';
    for (var i = 0; i < series.sermons.length; i++) {
      list.appendChild(App.renderSermon(series, series.sermons[i]));
    }
    root.appendChild(list);
  };

  App.renderAudience = function (audience) {
    var engine = window.RFCPreachingEngine;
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
    list.className = 'sermon-list';
    var count = 0;
    for (var i = 0; i < cat.series.length; i++) {
      var ser = cat.series[i];
      for (var j = 0; j < ser.sermons.length; j++) {
        if (ser.sermons[j].audience === audience) {
          list.appendChild(App.renderSermon(ser, ser.sermons[j]));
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

  App.renderSermon = function (series, sermon) {
    var engine = window.RFCPreachingEngine;
    var li = document.createElement('li');
    li.className = 'sermon-item';

    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'play-btn';
    btn.textContent = '▶ ' + sermon.title;
    btn.addEventListener('click', function () {
      App.play(series, sermon);
    });
    li.appendChild(btn);

    // Favorito (Serie S12, item 3a): réplica del molde worship — corazón, storage propio
    var fav = document.createElement('button');
    fav.type = 'button';
    fav.className = 'fav-btn' + (engine.isFavorite(sermon.sermon_id) ? ' active' : '');
    fav.textContent = engine.isFavorite(sermon.sermon_id) ? '♥' : '♡';
    fav.setAttribute('aria-label', engine.t('ui.favorite_toggle'));
    fav.setAttribute('data-sermon-id', sermon.sermon_id);
    fav.addEventListener('click', function () {
      var on = engine.toggleFavorite(sermon.sermon_id);
      fav.textContent = on ? '♥' : '♡';
      fav.className = 'fav-btn' + (on ? ' active' : '');
    });
    li.appendChild(fav);

    var meta = document.createElement('span');
    meta.className = 'sermon-meta';
    meta.textContent = ' · ' + sermon.language + ' · ' + sermon.duration_min + ' min · ' + sermon.audience;
    li.appendChild(meta);

    return li;
  };

  App.play = function (series, sermon) {
    var engine = window.RFCPreachingEngine;
    var player = document.getElementById('player');
    if (!player) { return; }
    engine.setPlaying(series, sermon);
    player.src = engine.audioURL(series, sermon);
    player.load();
    player.play().catch(function (err) {
      console.error('[preaching-app] play falló (audio aún no publicado):', err);
    });
    var now = document.getElementById('now-playing');
    if (now) {
      now.textContent = sermon.title + ' — ' + sermon.ai_disclosure + ' · watermark: ' + sermon.watermark_id;
    }
    // Transcripción acompañante (delta preaching): cargar transcript por fetch
    var panel = document.getElementById('transcript-panel');
    if (panel && window.RFCPreachingTranscript) {
      panel.textContent = window.RFCPreachingTranscript.loadingMessage();
      window.RFCPreachingTranscript.load(series, sermon).then(function (text) {
        panel.textContent = text;
      }).catch(function (err) {
        console.error('[preaching-app] transcript falló (aún no publicado):', err);
        panel.textContent = window.RFCPreachingTranscript.unavailableMessage();
      });
    }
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

  window.RFCPreachingApp = App;

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', App.boot);
  } else {
    App.boot();
  }

})();
