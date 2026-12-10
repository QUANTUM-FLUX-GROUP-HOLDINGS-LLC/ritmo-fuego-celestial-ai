// maintenance.js — ciclo de re-integridad del micro ritmo-preaching (VISION §3)
// Serie S07. Réplica del molde worship (S06/S07). Un micro no pinge healths
// (eso es del shell): su mantenimiento propio es re-verificar el catálogo bajo
// demanda. Mínimo, autónomo.

(function () {
  'use strict';

  var Maintenance = {};

  // Re-carga del catálogo bajo demanda (futuro: botón refresh en la UI)
  Maintenance.reloadCatalog = function () {
    var engine = window.RFCPreachingEngine;
    if (!engine) { return Promise.resolve(null); }
    return engine.boot().then(function () {
      if (window.RFCPreachingRouter) {
        window.RFCPreachingRouter.listen(function () {});
      }
      return window.RFCPreachingApp.boot();
    });
  };

  window.RFCPreachingMaintenance = Maintenance;

})();
