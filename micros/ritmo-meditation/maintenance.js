// maintenance.js — ciclo de re-integridad del micro ritmo-meditation (VISION §3)
// Serie S08. Réplica del molde worship/preaching (S06/S07). Un micro no pinge healths
// (eso es del shell): su mantenimiento propio es re-verificar el catálogo bajo
// demanda. Mínimo, autónomo.

(function () {
  'use strict';

  var Maintenance = {};

  // Re-carga del catálogo bajo demanda (futuro: botón refresh en la UI)
  Maintenance.reloadCatalog = function () {
    var engine = window.RFCMeditationEngine;
    if (!engine) { return Promise.resolve(null); }
    return engine.boot().then(function () {
      if (window.RFCMeditationRouter) {
        window.RFCMeditationRouter.listen(function () {});
      }
      return window.RFCMeditationApp.boot();
    });
  };

  window.RFCMeditationMaintenance = Maintenance;

})();
