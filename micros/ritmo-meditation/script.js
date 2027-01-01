// script.js — Lógica de UI del micro ritmo-meditation (VISION §3)
// Serie S08. Réplica del molde worship/preaching (S06/S07): render de home (series),
// series (meditaciones), audience (filtro); player fijo + delta timer/loop/fade.
// Sin framework, sin imports externos.

(function () {
  'use strict';

  var App = {};

  App.boot = function () {
    var engine = window.RFCMeditationEngine;
    if (!engine) {
      console.error('[meditation-app] engine.js no cargó');
      return;
    }
    engine.boot().then(function () {
      App.applyHeader();
      App.renderAudienceNav();
      App.wireTimerControls();
      window.RFCMeditationRouter.listen(App.route);
    }).catch(function (err) {
      console.error('[meditation-app] boot falló:', err);
      App.showError(engine.t('ui.load_failed', 'No pudimos cargar el catálogo. Reintentando…'));
    });
  };

  // Chips de audiencia navegables (Serie S12, item 3b): réplica del molde worship (S07 chips).
  // Del catálogo al DOM — la taxonomía vive en el contenido, no duplicada en config.
  App.renderAudienceNav = function () {
    var engine = window.RFCMeditationEngine;
    var nav = document.getElementById('audience-nav');
    if (!nav) { return; }
    var seen = {};
    var order = [];
    var cat = engine.state && engine.state.catalog;
    if (!cat) { return; }
    for (var i = 0; i < cat.series.length; i++) {
      var meditations = cat.series[i].meditations || [];
      for (var j = 0; j < meditations.length; j++) {
        var a = meditations[j].audience;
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

  // Botones loop/fade-out (delta S08): cableados al estado del timer, con texto
  // traducible en el aria-pressed que cuenta el estado real.
  App.wireTimerControls = function () {
    var engine = window.RFCMeditationEngine;
    var loopBtn = document.getElementById('btn-loop');
    var fadeBtn = document.getElementById('btn-fadeout');
    if (loopBtn) {
      loopBtn.addEventListener('click', function () {
        var on = App.toggleLoop();
        loopBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
        loopBtn.className = on ? 'timer-chip active' : 'timer-chip';
      });
    }
    if (fadeBtn) {
      fadeBtn.addEventListener('click', function () {
        var on = App.toggleFadeout();
        fadeBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
        fadeBtn.className = on ? 'timer-chip active' : 'timer-chip';
      });
    }
  };

  // Encabezado/estáticos traducibles (Serie S07): se repintan al cambiar de idioma.
  // S119: los chips del timer (loop/fade-out) entran al mapa — antes quedaban fijos en
  // español al cambiar de idioma (y en la página estática en inglés, index-en.html).
  App.applyHeader = function () {
    var engine = window.RFCMeditationEngine;
    var map = [
      ['tagline', 'header.tagline'],
      ['ai-badge', 'header.badge_ai'],
      ['now-playing', 'header.select_meditation'],
      ['loading-note', 'header.loading'],
      ['btn-loop', 'ui.timer_loop'],
      ['btn-fadeout', 'ui.timer_fadeout']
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
    var engine = window.RFCMeditationEngine;
    return engine.setForceLang(lang).then(function (ok) {
      App.applyHeader();
      if (document.documentElement) { document.documentElement.lang = ok; }  // S113: lang dinámico real
      App.route(window.RFCMeditationRouter.parse(window.location.hash));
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
    var engine = window.RFCMeditationEngine;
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
    var series = window.RFCMeditationEngine.state.catalog.series;
    for (var i = 0; i < series.length; i++) {
      if (series[i].series_id === id) { return series[i]; }
    }
    return null;
  };

  App.renderHome = function () {
    var engine = window.RFCMeditationEngine;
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
      meta.textContent = ser.meditations.length + ' ' + engine.t(ser.meditations.length === 1 ? 'ui.meditations_unit_one' : 'ui.meditations_unit_many') + ' · ' + ser.language;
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
    var engine = window.RFCMeditationEngine;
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
    for (var i = 0; i < series.meditations.length; i++) {
      list.appendChild(App.renderMeditation(series, series.meditations[i]));
    }
    root.appendChild(list);
  };

  App.renderAudience = function (audience) {
    var engine = window.RFCMeditationEngine;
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
      for (var j = 0; j < ser.meditations.length; j++) {
        if (ser.meditations[j].audience === audience) {
          list.appendChild(App.renderMeditation(ser, ser.meditations[j]));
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

  App.renderMeditation = function (series, meditation) {
    var engine = window.RFCMeditationEngine;
    var li = document.createElement('li');
    li.className = 'meditation-item';

    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'play-btn';
    btn.textContent = '▶ ' + meditation.title;
    btn.addEventListener('click', function () {
      App.play(series, meditation);
    });
    li.appendChild(btn);

    // Favorito (Serie S12, item 3a): réplica del molde worship — corazón, storage propio
    var fav = document.createElement('button');
    fav.type = 'button';
    fav.className = 'fav-btn' + (engine.isFavorite(meditation.meditation_id) ? ' active' : '');
    fav.textContent = engine.isFavorite(meditation.meditation_id) ? '♥' : '♡';
    fav.setAttribute('aria-label', engine.t('ui.favorite_toggle'));
    fav.setAttribute('data-meditation-id', meditation.meditation_id);
    fav.addEventListener('click', function () {
      var on = engine.toggleFavorite(meditation.meditation_id);
      fav.textContent = on ? '♥' : '♡';
      fav.className = 'fav-btn' + (on ? ' active' : '');
    });
    li.appendChild(fav);

    var meta = document.createElement('span');
    meta.className = 'meditation-meta';
    meta.textContent = ' · ' + meditation.language + ' · ' + meditation.duration_min + ' min · ' + meditation.audience;
    li.appendChild(meta);

    return li;
  };

  // ── Delta meditation (ROADMAP F3.3): timer/loop/fade — el reloj del descanso ──
  // La meditación no se busca: se programa. Loop con fade-out para dormir sin
  // quedarse despierto escuchando. Todo estado vive en App.timer, cero globals.

  App.timer = {
    loop: false,
    fadeout: false,
    remaining_sec: 0,
    interval: null
  };

  App.play = function (series, meditation) {
    var engine = window.RFCMeditationEngine;
    var player = document.getElementById('player');
    if (!player) { return; }
    engine.setPlaying(series, meditation);
    player.src = engine.audioURL(series, meditation);
    player.load();
    player.loop = App.timer.loop;
    player.volume = 1;
    player.play().catch(function (err) {
      console.error('[meditation-app] play falló (audio aún no publicado):', err);
    });
    var now = document.getElementById('now-playing');
    if (now) {
      now.textContent = meditation.title + ' — ' + meditation.ai_disclosure + ' · watermark: ' + meditation.watermark_id;
    }
    if (App.timer.fadeout && meditation.duration_min) {
      App.startFadeout(meditation.duration_min);
    }
  };

  App.toggleLoop = function () {
    App.timer.loop = !App.timer.loop;
    var player = document.getElementById('player');
    if (player) { player.loop = App.timer.loop; }
    return App.timer.loop;
  };

  App.toggleFadeout = function () {
    App.timer.fadeout = !App.timer.fadeout;
    return App.timer.fadeout;
  };

  // Fade-out: baja el volumen gradualmente durante el último tramo de la meditación.
  // Sin audio real aún, el reloj trabaja sobre duration_min del catálogo (contrato F2.1).
  App.startFadeout = function (durationMin) {
    if (App.timer.interval) { clearInterval(App.timer.interval); }
    App.timer.remaining_sec = durationMin * 60;
    var player = document.getElementById('player');
    App.timer.interval = setInterval(function () {
      App.timer.remaining_sec -= 1;
      if (App.timer.remaining_sec <= 0) {
        clearInterval(App.timer.interval);
        App.timer.interval = null;
        if (player) {
          player.pause();
          player.volume = 1;
        }
        var now = document.getElementById('now-playing');
        if (now) { now.textContent = window.RFCMeditationEngine.t('ui.fade_complete'); }
        return;
      }
      // Últimos 30 s: fade lineal a 0
      if (player && App.timer.remaining_sec <= 30) {
        player.volume = Math.max(0, App.timer.remaining_sec / 30);
      }
    }, 1000);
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

  window.RFCMeditationApp = App;

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', App.boot);
  } else {
    App.boot();
  }

})();
