// maintenance.js — Health check periódico + mensaje de mantenimiento (VISION 2.6.3)
// Ritmo Fuego Celestial AI — Serie S01
//
// Ciclo: cada health_check_interval_sec (config.json, 45 s) re-ping
// todos los micros y re-renderiza. La recuperación es re-detección,
// no autocuración (VISION 5.2): un micro que vuelve aparece en el
// próximo ciclo — sin prometer "< 60 s garantizados".

(function () {
  'use strict';

  var Maintenance = {};

  Maintenance.timer = null;

  // ── Ciclo periódico: pingAll + render, con guard de doble arranque ──
  Maintenance.start = function (intervalSec) {
    var sec = (typeof intervalSec === 'number' && intervalSec > 0)
      ? intervalSec
      : 45;
    if (Maintenance.timer) { return; }  // idempotente: un solo ciclo vivo
    Maintenance.timer = setInterval(function () {
      if (window.RFCShellEngine) {
        window.RFCShellEngine.pingAll().then(function () {
          window.RFCShellEngine.render();
        }).catch(function (err) {
          console.error('[shell-maintenance] ciclo falló:', err);
        });
      }
    }, sec * 1000);
    console.log('[shell-maintenance] ciclo iniciado:', sec, 's');
  };

  Maintenance.stop = function () {
    if (Maintenance.timer) {
      clearInterval(Maintenance.timer);
      Maintenance.timer = null;
    }
  };

  window.RFCShellMaintenance = Maintenance;

})();
