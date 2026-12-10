// router.js — Enrutado por hash del micro ritmo-worship (VISION §3)
// Serie S06. Rutas: #/ (home) · #/album/:album_id · #/genre/:genre
// Sin framework: parse del location.hash y dispatch.

(function () {
  'use strict';

  var Router = {};

  Router.routes = [
    { pattern: /^#\/$/,             name: 'home' },
    { pattern: /^#\/album\/([\w-]+)$/, name: 'album', param: 'album_id' },
    { pattern: /^#\/genre\/([\w-]+)$/,  name: 'genre',  param: 'genre' }
  ];

  Router.parse = function (hash) {
    var h = String(hash || '#/');
    for (var i = 0; i < Router.routes.length; i++) {
      var r = Router.routes[i];
      var m = h.match(r.pattern);
      if (m) {
        var route = { name: r.name };
        if (r.param) { route[r.param] = m[1]; }
        return route;
      }
    }
    return { name: 'home' };  // fallback: hash desconocido → home, sin error
  };

  Router.listen = function (onChange) {
    window.addEventListener('hashchange', function () {
      onChange(Router.parse(location.hash));
    });
    // arranque inicial
    onChange(Router.parse(location.hash));
  };

  window.RFCWorshipRouter = Router;

})();
