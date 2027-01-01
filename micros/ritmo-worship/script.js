// script.js — Lógica de UI del micro ritmo-worship (VISION §3)
// Serie S06. Render de home (albumes), album (tracks), genre (filtro);
// player fijo con <audio controls> nativo. Sin framework, sin imports externos.

(function () {
  'use strict';

  var App = {};

  App.boot = function () {
    var engine = window.RFCWorshipEngine;
    if (!engine) {
      console.error('[worship-app] engine.js no cargó');
      return;
    }
    engine.boot().then(function () {
      App.applyHeader();
      App.renderGenreNav();
      window.RFCWorshipRouter.listen(App.route);
    }).catch(function (err) {
      console.error('[worship-app] boot falló:', err);
      App.showError(window.RFCWorshipEngine.t('ui.load_failed', 'No pudimos cargar el catálogo. Reintentando…'));
    });
  };

  // Chips de género navegables (Serie S07, item 4 de la cola): del config.genres
  // al DOM — antes la nav existía pero nadie la pintaba. Links reales a #/genre/:g.
  App.renderGenreNav = function () {
    var engine = window.RFCWorshipEngine;
    var nav = document.getElementById('genre-nav');
    if (!nav) { return; }
    var genres = (engine.state.config && engine.state.config.genres) || [];
    nav.innerHTML = '';
    if (genres.length === 0) { return; }
    for (var i = 0; i < genres.length; i++) {
      var chip = document.createElement('a');
      chip.className = 'genre-chip';
      chip.href = '#/genre/' + encodeURIComponent(genres[i]);
      chip.textContent = genres[i];
      nav.appendChild(chip);
    }
  };

  // Encabezado/estáticos traducibles (Serie S07): se repintan al cambiar de idioma.
  App.applyHeader = function () {
    var engine = window.RFCWorshipEngine;
    var map = [
      ['tagline', 'header.tagline'],
      ['ai-badge', 'header.badge_ai'],
      ['now-playing', 'header.select_track'],
      ['loading-note', 'header.loading']
    ];
    for (var i = 0; i < map.length; i++) {
      var el = document.getElementById(map[i][0]);
      if (el) { el.textContent = engine.t(map[i][1]); }
    }
    var nav = document.getElementById('genre-nav');
    if (nav) { nav.setAttribute('aria-label', engine.t('header.genre_nav')); }
  };

  // Cambio de idioma UI (Serie S07, molde S05): re-resuelve i18n + re-render.
  // Devuelve la promesa de setForceLang; idioma inválido se rechaza sin romper la vista.
  App.setLang = function (lang) {
    var engine = window.RFCWorshipEngine;
    return engine.setForceLang(lang).then(function (ok) {
      App.applyHeader();
      if (document.documentElement) { document.documentElement.lang = ok; }  // S113: lang dinámico real
      App.renderGenreNav();
      App.route(window.RFCWorshipRouter.parse(window.location.hash));
      return ok;
    });
  };

  // Marca el chip activo del nav (aria-current + clase active) según la ruta actual.
  // Compara con endsWith: chip.href es relativo en el stub de tests y absoluto en el navegador.
  App.markActiveNav = function (route) {
    var nav = document.getElementById('genre-nav');
    if (!nav) { return; }
    var activeHref = null;
    if (route && route.name === 'genre' && route.genre) {
      activeHref = '#/genre/' + encodeURIComponent(route.genre);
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
    var engine = window.RFCWorshipEngine;
    var cat = engine.state.catalog;
    var root = document.getElementById('view');
    if (!root) { return; }

    if (route.name === 'album') {
      var album = App.findAlbum(route.album_id);
      if (album) { App.renderAlbum(album); return; }
    }
    if (route.name === 'genre') {
      App.renderGenre(route.genre);
      return;
    }
    App.renderHome();
  };

  App.findAlbum = function (id) {
    var albums = window.RFCWorshipEngine.state.catalog.albums;
    for (var i = 0; i < albums.length; i++) {
      if (albums[i].album_id === id) { return albums[i]; }
    }
    return null;
  };

  App.renderHome = function () {
    var engine = window.RFCWorshipEngine;
    var root = document.getElementById('view');
    var cat = window.RFCWorshipEngine.state.catalog;
    root.innerHTML = '';
    var h = document.createElement('h2');
    h.textContent = engine.t('ui.albums');
    root.appendChild(h);

    var grid = document.createElement('div');
    grid.className = 'album-grid';
    for (var i = 0; i < cat.albums.length; i++) {
      var alb = cat.albums[i];
      var card = document.createElement('a');
      card.className = 'album-card';
      card.href = '#/album/' + alb.album_id;
      var title = document.createElement('span');
      title.className = 'album-title';
      title.textContent = alb.title;
      var meta = document.createElement('span');
      meta.className = 'album-meta';
      meta.textContent = alb.tracks.length + ' ' + engine.t(alb.tracks.length === 1 ? 'ui.tracks_unit_one' : 'ui.tracks_unit_many') + ' · ' + alb.language;
      card.appendChild(title);
      card.appendChild(meta);
      grid.appendChild(card);
    }
    if (cat.albums.length === 0) {
      // S113 (3.4b): catálogo vacío → estado vacío traducido, no una rejilla en blanco
      var empty = document.createElement('p');
      empty.className = 'empty';
      empty.textContent = engine.t('ui.empty_catalog', 'No hay contenido publicado todavía.');
      root.appendChild(empty);
      return;
    }
    root.appendChild(grid);
  };

  App.renderAlbum = function (album) {
    var engine = window.RFCWorshipEngine;
    var root = document.getElementById('view');
    root.innerHTML = '';

    var back = document.createElement('a');
    back.href = '#/';
    back.className = 'back-link';
    back.textContent = '← ' + engine.t('ui.albums');
    root.appendChild(back);

    var h = document.createElement('h2');
    h.textContent = album.title;
    root.appendChild(h);

    var list = document.createElement('ul');
    list.className = 'track-list';
    for (var i = 0; i < album.tracks.length; i++) {
      list.appendChild(App.renderTrack(album, album.tracks[i]));
    }
    root.appendChild(list);
  };

  App.renderGenre = function (genre) {
    var engine = window.RFCWorshipEngine;
    var root = document.getElementById('view');
    var cat = window.RFCWorshipEngine.state.catalog;
    root.innerHTML = '';

    var back = document.createElement('a');
    back.href = '#/';
    back.className = 'back-link';
    back.textContent = '← ' + engine.t('ui.albums');
    root.appendChild(back);

    var h = document.createElement('h2');
    h.textContent = engine.t('ui.genre_label') + genre;
    root.appendChild(h);

    var list = document.createElement('ul');
    list.className = 'track-list';
    var count = 0;
    for (var i = 0; i < cat.albums.length; i++) {
      var alb = cat.albums[i];
      for (var j = 0; j < alb.tracks.length; j++) {
        if (alb.tracks[j].genre === genre) {
          list.appendChild(App.renderTrack(alb, alb.tracks[j]));
          count++;
        }
      }
    }
    if (count === 0) {
      var empty = document.createElement('p');
      empty.className = 'empty';
      empty.textContent = engine.t('ui.empty_genre');
      root.appendChild(empty);
    }
    root.appendChild(list);
  };

  App.renderTrack = function (album, track) {
    var engine = window.RFCWorshipEngine;
    var li = document.createElement('li');
    li.className = 'track-item';

    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'play-btn';
    btn.textContent = '▶ ' + track.title;
    btn.addEventListener('click', function () {
      App.play(album, track);
    });
    li.appendChild(btn);

    // Favorito (Serie S08, item 3): corazón en cada track, estado real del storage
    var fav = document.createElement('button');
    fav.type = 'button';
    fav.className = 'fav-btn' + (engine.isFavorite(track.track_id) ? ' active' : '');
    fav.textContent = engine.isFavorite(track.track_id) ? '♥' : '♡';
    fav.setAttribute('aria-label', engine.t('ui.favorite_toggle'));
    fav.setAttribute('data-track-id', track.track_id);
    fav.addEventListener('click', function () {
      var on = engine.toggleFavorite(track.track_id);
      fav.textContent = on ? '♥' : '♡';
      fav.className = 'fav-btn' + (on ? ' active' : '');
    });
    li.appendChild(fav);

    var meta = document.createElement('span');
    meta.className = 'track-meta';
    meta.textContent = ' · ' + track.language + ' · ' + Math.round(track.duration_sec / 60) + ' min · ' + track.genre;
    li.appendChild(meta);

    return li;
  };

  App.play = function (album, track) {
    var engine = window.RFCWorshipEngine;
    var player = document.getElementById('player');
    if (!player) { return; }
    engine.setPlaying(album, track);
    player.src = engine.audioURL(album, track);
    player.load();
    player.play().catch(function (err) {
      console.error('[worship-app] play falló (audio aún no publicado):', err);
    });
    var now = document.getElementById('now-playing');
    if (now) {
      now.textContent = track.title + ' — ' + track.ai_disclosure + ' · watermark: ' + track.watermark_id;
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

  window.RFCWorshipApp = App;

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', App.boot);
  } else {
    App.boot();
  }

})();
