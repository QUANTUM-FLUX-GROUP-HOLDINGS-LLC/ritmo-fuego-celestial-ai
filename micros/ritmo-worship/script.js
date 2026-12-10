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
      window.RFCWorshipRouter.listen(App.route);
    }).catch(function (err) {
      console.error('[worship-app] boot falló:', err);
      App.showError('No pudimos cargar el catálogo. Reintentando…');
    });
  };

  App.route = function (route) {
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
    var root = document.getElementById('view');
    var cat = window.RFCWorshipEngine.state.catalog;
    root.innerHTML = '';
    var h = document.createElement('h2');
    h.textContent = 'Álbumes';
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
      meta.textContent = alb.tracks.length + ' tracks · ' + alb.language;
      card.appendChild(title);
      card.appendChild(meta);
      grid.appendChild(card);
    }
    root.appendChild(grid);
  };

  App.renderAlbum = function (album) {
    var root = document.getElementById('view');
    root.innerHTML = '';

    var back = document.createElement('a');
    back.href = '#/';
    back.className = 'back-link';
    back.textContent = '← Álbumes';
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
    var root = document.getElementById('view');
    var cat = window.RFCWorshipEngine.state.catalog;
    root.innerHTML = '';

    var back = document.createElement('a');
    back.href = '#/';
    back.className = 'back-link';
    back.textContent = '← Álbumes';
    root.appendChild(back);

    var h = document.createElement('h2');
    h.textContent = 'Género: ' + genre;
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
      empty.textContent = 'Sin tracks en este género aún.';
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
