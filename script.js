// script.js — Lógica SOLO del shell: boot, manejo de error de carga (VISION 2.6.3)
// Ritmo Fuego Celestial AI — Serie S01
//
// Cadena de boot: engine.boot() → render + arranque del ciclo de
// mantenimiento con el intervalo de config.json (nunca hardcodeado).
// Si config/index no cargan (shell caído o red muerta) → mensaje
// traducido de load_failed con botón de reintento manual (§2.6.4.5).

(function () {
  'use strict';

  var App = {};

  App.boot = function () {
    var engine = window.RFCShellEngine;
    if (!engine) {
      console.error('[shell-app] engine.js no cargó — nada que hacer');
      return;
    }
    engine.boot().then(function () {
      engine.render();
      if (window.RFCShellMaintenance) {
        window.RFCShellMaintenance.start(
          engine.state.config && engine.state.config.health_check_interval_sec
        );
      }
    }).catch(function (err) {
      console.error('[shell-app] boot falló:', err);
      App.showLoadFailed();
    });
  };

  App.showLoadFailed = function () {
    var root = document.getElementById('micro-list');
    if (!root) { return; }
    var engine = window.RFCShellEngine;
    var msgs = (engine && engine.state && engine.state.messages) || {};
    var m = msgs.error || {};

    root.innerHTML = '';
    var box = document.createElement('div');
    box.className = 'load-failed';
    box.setAttribute('role', 'alert');

    var p = document.createElement('p');
    p.textContent = m.load_failed || 'No pudimos cargar la lista de micros. Reintentando…';
    box.appendChild(p);

    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'retry-btn';
    btn.textContent = m.retry || 'Reintentar';
    btn.addEventListener('click', function () {
      // Reintento manual: limpia el estado de error y re-boot completo
      window.location.reload();
    });
    box.appendChild(btn);
    root.appendChild(box);
  };

  window.RFCShellApp = App;

  // Auto-arranque al DOMContentLoaded
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', App.boot);
  } else {
    App.boot();
  }

})();
