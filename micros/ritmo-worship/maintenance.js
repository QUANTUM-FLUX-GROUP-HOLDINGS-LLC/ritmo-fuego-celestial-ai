// maintenance.js — ciclo de re-integridad del micro ritmo-worship (VISION §3)
// Serie S06. Un micro no pinge healths (eso es del shell): su mantenimiento
// propio es re-verificar el catálogo si el usuario lo pide. Mínimo, autónomo.

(function () {
  'use strict';

  var Maintenance = {};

  // Re-carga del catálogo bajo demanda (futuro: botón refresh en la UI)
  Maintenance.reloadCatalog = function () {
    var engine = window.RFCWorshipEngine;
    if (!engine) { return Promise.resolve(null); }
    return engine.boot().then(function () {
      if (window.RFCWorshipRouter) {
        window.RFCWorshipRouter.listen(function () {});
      }
      return window.RFCWorshipApp.boot();
    });
  };

  window.RFCWorshipMaintenance = Maintenance;

})();
