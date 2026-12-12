// maintenance.js — ciclo de re-integridad del micro ritmo-meditation (VISION §3)
// Serie S06. Un micro no pinge healths (eso es del shell): su mantenimiento
// propio es re-verificar el catálogo si el usuario lo pide. Mínimo, autónomo.
// Serie S27: gana exportStorage() — canal de export de localStorage a archivo
// (cola S26 §6 item 3, decretado por el mantenedor: "proceder con algo distinto").
// Pure client-side: Blob + canonical-URL download, cero red, cero servidor.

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

  // Export de localStorage a archivo (S27): favoritos + idioma UI del micro,
  // paquete versionado y denunciante de su origen. Devuelve el nombre del
  // archivo generado, o null si el navegador no tiene Blob/URL (degradación
  // elegante: el botón de la UI ya se esconde en ese caso).
  Maintenance.exportStorage = function () {
    var engine = window.RFCMeditationEngine;
    if (!engine || typeof window.Blob !== 'function'
        || typeof window.URL === 'undefined' || typeof window.URL.createObjectURL !== 'function') {
      return null;
    }
    // (S39 fix) FAV_KEY nunca fue expuesto en el objeto público del engine: leerlo
    // desde maintenance nacía getItem(undefined) → null → favorites: [] eterno.
    // Remiendo: usar getFavorites() del objeto público — la llave vive adentro.
    var favList = (engine && typeof engine.getFavorites === 'function')
      ? engine.getFavorites() : [];
    var langRaw = null;
    try { langRaw = window.localStorage.getItem('RFC_MICRO_LANG'); } catch (e) { langRaw = null; }
    var payload = {
      micro: 'ritmo-meditation',
      exported_at: new Date().toISOString(),
      favorites: favList,
      ui_lang: langRaw
    };
    var blob = new window.Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
    var url = window.URL.createObjectURL(blob);
    var a = window.document.createElement('a');
    a.href = url;
    a.download = 'rfc-meditation-storage-' + payload.exported_at.slice(0, 10) + '.json';
    window.document.body.appendChild(a);
    a.click();
    window.document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
    return a.download;
  };

  window.RFCMeditationMaintenance = Maintenance;

  // Wire del botón de export (S27): despierta solo si el canal existe de
  // verdad (Blob + URL). Sin canal, el botón queda hidden — degradación.
  // VACUNA ANTI-ENGINE-MUDO (cazada por el ojo del mantenedor): la etiqueta
  // i18n se aplica cuando el dict YA cargó; si engine.t() aún devuelve la
  // llave cruda (boot async en vuelo), se reintenta hasta que el diccionario
  // despierte — y se re-aplica en cada click por si el idioma cambió.
  var DEFAULT_EXPORT_LABEL = 'Guardar mis favoritos (JSON)';

  Maintenance.applyExportLabel = function () {
    var btn = window.document.getElementById('btn-export-storage');
    if (!btn) { return false; }
    try {
      var engine = window.RFCMeditationEngine;
      if (engine && typeof engine.t === 'function') {
        var label = engine.t('ui.export_button');
        if (typeof label === 'string' && label !== 'ui.export_button') {
          btn.textContent = label;
          return true;
        }
      }
    } catch (e) { /* etiqueta por defecto del HTML */ }
    return false;
  };

  (function wireExportButton() {
    var applied = false;
    function tryLabel(attempt) {
      if (Maintenance.applyExportLabel()) { applied = true; return; }
      if (attempt < 20) {  // ~5s máx: si el dict nunca llega, queda el default
        window.setTimeout(function () { tryLabel(attempt + 1); }, 250);
      }
    }
    function arm() {
      var btn = window.document.getElementById('btn-export-storage');
      if (!btn || btn.getAttribute('data-armed') === '1') { return; }
      if (typeof window.Blob !== 'function' || typeof window.URL === 'undefined'
          || typeof window.URL.createObjectURL !== 'function') { return; }
      btn.setAttribute('data-armed', '1');
      if (btn.textContent === '' ) { btn.textContent = DEFAULT_EXPORT_LABEL; }
      tryLabel(0);
      btn.addEventListener('click', function () {
        Maintenance.applyExportLabel();  // re-aplica: el idioma pudo cambiar
        Maintenance.exportStorage();
      });
      btn.hidden = false;
    }
    if (window.document.readyState === 'loading') {
      window.document.addEventListener('DOMContentLoaded', arm);
    } else {
      arm();
    }
  })();

})();
