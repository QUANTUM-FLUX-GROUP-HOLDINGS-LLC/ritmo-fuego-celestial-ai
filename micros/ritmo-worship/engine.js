// engine.js — Motor del micro ritmo-worship (VISION §3: carpeta autónoma)
// Serie S06. Carga data/index.json por fetch, arma la vista (albumes/tracks),
// reproduce con <audio> nativo. CERO referencias a la raíz (VISION 2.6.4).

(function () {
  'use strict';

  var Engine = {};

  Engine.state = {
    config: null,
    catalog: null,   // data/index.json
    current: null    // track en reproducción
  };

  Engine.log = function () {
    if (window.console && console.log) {
      console.log.apply(console, ['[worship-engine]'].concat([].slice.call(arguments)));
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
      Engine.log('boot OK —', countTracks(pair[1]), 'tracks');
      return Engine.state.catalog;
    });

    function countTracks(cat) {
      var n = 0;
      var albums = (cat && cat.albums) || [];
      for (var i = 0; i < albums.length; i++) { n += albums[i].tracks.length; }
      return n;
    }
  };

  // URL absoluta de audio: content_store_base + album_id + '/' + track.audio_url
  Engine.audioURL = function (album, track) {
    var base = (Engine.state.config && Engine.state.config.content_store_base) || '';
    var alb = album && album.album_id ? album.album_id + '/' : '';
    return base + alb + track.audio_url;
  };

  Engine.setPlaying = function (album, track) {
    Engine.state.current = { album: album, track: track };
  };

  window.RFCWorshipEngine = {
    boot: Engine.boot,
    state: Engine.state,
    audioURL: Engine.audioURL,
    setPlaying: Engine.setPlaying
  };

})();
