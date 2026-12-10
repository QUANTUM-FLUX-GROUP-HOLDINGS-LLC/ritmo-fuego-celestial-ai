// transcript-engine.js — Delta del micro preaching (ROADMAP F3.2, Serie S07)
// La predicación se lee mientras suena: carga transcript_url por fetch desde el
// content store y devuelve texto acompañante. CERO referencias a la raíz (VISION 2.6.4).

(function () {
  'use strict';

  var Transcript = {};

  Transcript.loadingMessage = function () {
    var engine = window.RFCPreachingEngine;
    return engine ? engine.t('ui.transcript_loading') : '…';
  };

  Transcript.unavailableMessage = function () {
    var engine = window.RFCPreachingEngine;
    return engine ? engine.t('ui.transcript_unavailable') : '—';
  };

  // URL absoluta de la transcripción: content_store_base + series_id + '/' + sermon.transcript_url
  Transcript.transcriptURL = function (series, sermon) {
    var engine = window.RFCPreachingEngine;
    var base = (engine && engine.state.config && engine.state.config.content_store_base) || '';
    var ser = series && series.series_id ? series.series_id + '/' : '';
    return base + ser + sermon.transcript_url;
  };

  Transcript.load = function (series, sermon) {
    return fetch(Transcript.transcriptURL(series, sermon), {
      method: 'GET',
      headers: { 'Accept': 'application/json' },
      cache: 'no-store'
    }).then(function (res) {
      if (!res.ok) { throw new Error('HTTP ' + res.status); }
      return res.json();
    }).then(function (doc) {
      // Formato esperado (contrato F2.1): { "sermon_id": …, "language": …, "segments": [ { "t": …, "text": … } ] }
      if (!doc || !Array.isArray(doc.segments)) {
        throw new Error('transcript sin segments');
      }
      var lines = [];
      for (var i = 0; i < doc.segments.length; i++) {
        var seg = doc.segments[i];
        lines.push(seg && typeof seg.text === 'string' ? seg.text : '');
      }
      return lines.join('\n');
    });
  };

  window.RFCPreachingTranscript = Transcript;

})();
