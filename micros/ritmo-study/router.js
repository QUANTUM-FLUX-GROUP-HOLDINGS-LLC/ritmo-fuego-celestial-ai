// router.js — Enrutado por hash del micro ritmo-study (VISION §3)
// Serie S107. Réplica del molde worship/preaching/meditation (S06/S07/S08).
// Rutas: #/ (home) · #/series/:series_id · #/audience/:audience
// Sin framework: parse del location.hash y dispatch.

(function () {
  'use strict';

  var Router = {};

  Router.routes = [
    { pattern: /^#\/$/,                  name: 'home' },
    { pattern: /^#\/series\/([\w-]+)$/,  name: 'series', param: 'series_id' },
    { pattern: /^#\/audience\/([\w-]+)$/, name: 'audience', param: 'audience' }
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

  window.RFCStudyRouter = Router;

})();
