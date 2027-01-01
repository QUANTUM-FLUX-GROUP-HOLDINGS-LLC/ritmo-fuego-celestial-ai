// engine.js — Capa de salud GLOBAL del shell (VISION 2.6.3, §5.3)
// Ritmo Fuego Celestial AI — Serie S01
//
// Contrato: pings fetch() paralelos a cada health_url de index.json,
// timeout 5 s, devuelve el mapa de salud. Cero imports de micros,
// cero backend: el motor de verdad vive en el cliente.
// El health check en cliente NO puede avisar de su propia muerte
// (VISION 5.3) — el monitor externo vigila al shell (tercera capa).

(function () {
  'use strict';

  var Engine = {};

  // ── Config: se lee de config.json al boot; nada hardcodeado ──
  Engine.CONFIG_URL = 'config.json';
  Engine.INDEX_URL = 'index.json';
  Engine.I18N_DIR = 'i18n/';

  Engine.state = {
    config: null,          // repo_base, content_store_base, intervalos
    index: null,           // registro de micros (index.json)
    health: {},            // { microId: { ok, status, elapsedMs, checkedAt } }
    lang: 'es',
    messages: null         // i18n cargado según navigator.language
  };

  // ── Utilidades mínimas (vanilla, sin dependencias) ──
  Engine.log = function () {
    if (window.console && console.log) {
      console.log.apply(console, ['[shell-engine]'].concat([].slice.call(arguments)));
    }
  };

  Engine.fetchJSON = function (url, timeoutMs) {
    var t = (typeof timeoutMs === 'number') ? timeoutMs : 5000;
    return fetch(url, {
      method: 'GET',
      headers: { 'Accept': 'application/json' },
      cache: 'no-store',
      mode: 'cors',
      signal: Engine._timeoutSignal(t)
    }).then(function (res) {
      if (!res.ok) { throw new Error('HTTP ' + res.status); }
      return res.json();
    });
  };

  Engine._timeoutSignal = function (ms) {
    if (typeof AbortController === 'undefined') { return undefined; }
    var ctrl = new AbortController();
    setTimeout(function () { ctrl.abort(); }, ms);
    return ctrl.signal;
  };

  // ── Boot: config + index en paralelo; luego i18n y primer ping ──
  Engine.boot = function () {
    return Promise.all([
      Engine.fetchJSON(Engine.CONFIG_URL),
      Engine.fetchJSON(Engine.INDEX_URL)
    ]).then(function (pair) {
      Engine.state.config = pair[0];
      Engine.state.index = pair[1];
      Engine.state.lang = Engine.detectLang(Engine.state.index.micros.length ? Engine.state.index : null);
      return Engine.loadMessages(Engine.state.lang).catch(function () {
        // i18n falló → fallback silencioso a claves en duro mínimo (título y errores)
        return null;
      });
    }).then(function (msgs) {
      Engine.state.messages = msgs;
      Engine.log('boot OK —', Engine.state.index.micros.length, 'micro(s) registrados');
      return Engine.pingAll();
    });
  };

  // ── Detección de idioma: RFC_SHELL_FORCE_LANG inyectable > navigator.languages ──
  // La variable inyectable hace al shell determinista en tests (S03) y es la
  // semilla del selector manual de idioma — el entorno NO decide la prueba.
  Engine.detectLang = function () {
    var supported = ['es', 'en'];
    if (typeof window.RFC_SHELL_FORCE_LANG === 'string'
        && supported.indexOf(window.RFC_SHELL_FORCE_LANG) !== -1) {
      return window.RFC_SHELL_FORCE_LANG;
    }
    var navLangs = (navigator.languages && navigator.languages.length)
      ? navigator.languages
      : [navigator.language || 'es'];
    for (var i = 0; i < navLangs.length; i++) {
      var base = String(navLangs[i] || '').toLowerCase().split('-')[0];
      if (supported.indexOf(base) !== -1) { return base; }
    }
    return 'es';
  };

  Engine.loadMessages = function (lang) {
    return Engine.fetchJSON(Engine.I18N_DIR + lang + '.json').then(function (m) {
      if (!m || !m.shell) { throw new Error('i18n inválido: ' + lang); }
      return m;
    });
  };

  // ── Ping paralelo a TODOS los health_url (timeout de config) ──
  // La señal de verdad: 200 OK en < timeout → micro vivo (§5.3).
  // Un health.json estático confirma deploy, no vida — el ping decide.
  // S110: un 200 con status 'built' (construido, sin deploy) o 'down' NO es
  // vida — el micro queda oculto. Solo 'ok' y 'degraded' lo dejan visible;
  // ausencia de status se lee como 'ok' (compatibilidad con stubs previos).
  Engine.ping = function (micro) {
    var timeoutMs = (Engine.state.config && Engine.state.config.health_timeout_sec)
      ? Engine.state.config.health_timeout_sec * 1000
      : 5000;
    var started = Date.now();
    return Engine.fetchJSON(micro.health_url, timeoutMs).then(function (health) {
      var st = (health && health.status) ? health.status : 'ok';
      var alive = (st === 'ok' || st === 'degraded');
      return {
        ok: alive,
        status: st,
        elapsedMs: Date.now() - started,
        checkedAt: new Date().toISOString()
      };
    }).catch(function (err) {
      Engine.log('ping FAIL', micro.id, String(err && err.message));
      return {
        ok: false,
        status: 'down',
        elapsedMs: Date.now() - started,
        checkedAt: new Date().toISOString()
      };
    });
  };

  Engine.pingAll = function () {
    var micros = (Engine.state.index && Engine.state.index.micros) || [];
    var ids = micros.map(function (m) { return m.id; });
    var started = Date.now();
    return Promise.all(
      micros.map(function (m) { return Engine.ping(m); })
    ).then(function (results) {
      results.forEach(function (r, i) { Engine.state.health[ids[i]] = r; });
      Engine.log('pingAll done en', Date.now() - started, 'ms —', ids.join(', '));
      return Engine.state.health;
    });
  };

  // ── Render: la lista SOLO con los vivos; caídos ocultos (degradación) ──
  // §5.2: todos caídos → mensaje global de mantenimiento; parciales → nota.
  Engine.render = function () {
    var root = document.getElementById('micro-list');
    if (!root) { return; }

    var msgs = Engine.state.messages || {};
    var alive = [], down = 0;
    var micros = (Engine.state.index && Engine.state.index.micros) || [];
    for (var i = 0; i < micros.length; i++) {
      var h = Engine.state.health[micros[i].id];
      if (h && h.ok) { alive.push({ micro: micros[i], status: (h.status || 'ok') }); }
      else { down++; }
    }

    root.innerHTML = '';

    // Todos caídos → mantenimiento traducido, JAMÁS un error crudo (§2.6.4.5)
    if (alive.length === 0 && down > 0) {
      var box = document.createElement('div');
      box.className = 'maintenance';
      box.setAttribute('role', 'alert');
      var p1 = document.createElement('p');
      p1.textContent = (msgs.maintenance && msgs.maintenance.all_down) || 'Los micros están en mantenimiento.';
      var p2 = document.createElement('p');
      p2.className = 'recovery-note';
      p2.textContent = (msgs.maintenance && msgs.maintenance.recovery_note) || '';
      box.appendChild(p1); box.appendChild(p2);
      root.appendChild(box);
      Engine._setBadge(0);
      Engine._renderLangToggle();
      return;
    }

    // Lista de vivos
    var ul = document.createElement('ul');
    ul.className = 'micro-cards';
    for (var j = 0; j < alive.length; j++) {
      ul.appendChild(Engine._renderMicroCard(alive[j]));
    }
    root.appendChild(ul);

    // Parcial → nota discreta de degradación (§5.2)
    if (down > 0) {
      var note = document.createElement('p');
      note.className = 'partial-note';
      note.textContent = (msgs.maintenance && msgs.maintenance.partial) || '';
      root.appendChild(note);
    }

    Engine._setBadge(alive.length);
    Engine._renderLangToggle();
  };

  // S119: la página estática en inglés (en/index.html) inyecta RFC_SHELL_EN_LINKS
  // y el enlace al micro aterriza en su versión en inglés (index-en.html).
  // Mismo patrón que RFC_SHELL_FORCE_LANG: la página declara, el engine obedece.
  Engine._microHref = function (micro) {
    if (window.RFC_SHELL_EN_LINKS === true) { return micro.path + 'index-en.html'; }
    return micro.path;
  };

  Engine._renderMicroCard = function (entry) {
    var micro = entry.micro;
    var li = document.createElement('li');
    li.className = 'micro-card';
    li.setAttribute('data-status', entry.status || 'ok');
    var a = document.createElement('a');
    a.href = Engine._microHref(micro);
    var name = document.createElement('span');
    name.className = 'micro-name';
    name.textContent = Engine._microLabel(micro.id);
    if (entry.status === 'degraded') {
      var st = document.createElement('span');
      st.className = 'micro-status';
      var msgs = Engine.state.messages || {};
      st.textContent = ' · ' + ((msgs.shell && msgs.shell.degraded) || 'degraded');
      name.appendChild(st);
    }
    var arrow = document.createElement('span');
    arrow.className = 'arrow';
    arrow.textContent = '→';
    a.appendChild(name); a.appendChild(arrow);
    li.appendChild(a);
    return li;
  };

  Engine._microLabel = function (id) {
    // Solo lo que el shell sabe del micro: el id del registro (2.6.4.4).
    // Las descripciones ricas viven dentro de cada micro — no aquí.
    var labels = {
      'ritmo-worship': 'Worship',
      'ritmo-preaching': 'Preaching',
      'ritmo-meditation': 'Meditation',
      'ritmo-study': 'Study'
    };
    return labels[id] || id;
  };

  Engine._setBadge = function (aliveCount) {
    var badge = document.getElementById('ai-badge');
    if (!badge) { return; }
    var msgs = Engine.state.messages || {};
    badge.textContent = (msgs.shell && msgs.shell.badge_ai) || '';
    badge.title = aliveCount + '/' + ((Engine.state.index && Engine.state.index.micros.length) || 0);
  };

  // ── Selector manual de idioma (S05): escribe la variable inyectable y re-boota ──
  // La UI escribe, el engine re-resuelve i18n + render. Sin localStorage por
  // decreto de minimalismo: el navegador ya habla su idioma; el toggle es
  // override de sesión, no preferencia persistida.
  Engine.setForceLang = function (lang) {
    var supported = ['es', 'en'];
    if (supported.indexOf(lang) === -1) {
      Engine.log('setForceLang: idioma no soportado:', lang);
      return Promise.resolve(false);
    }
    window.RFC_SHELL_FORCE_LANG = lang;
    return Engine.loadMessages(lang).then(function (msgs) {
      Engine.state.lang = lang;
      Engine.state.messages = msgs;
      if (document.documentElement) { document.documentElement.lang = lang; }  // S113: lang dinámico real
      Engine.render();
      Engine._renderLangToggle();
      return true;
    });
  };

  // ── Render del toggle: dos botones, el activo marcado ──
  Engine._renderLangToggle = function () {
    var holder = document.getElementById('lang-toggle');
    if (!holder) { return; }
    holder.innerHTML = '';
    var langs = [['es', 'ES'], ['en', 'EN']];
    for (var i = 0; i < langs.length; i++) {
      var btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'lang-btn' + (Engine.state.lang === langs[i][0] ? ' lang-btn-active' : '');
      btn.setAttribute('lang', langs[i][0]);
      btn.textContent = langs[i][1];
      btn.addEventListener('click', function () {
        window.RFCShellEngine.setForceLang(this.getAttribute('lang'));
      });
      holder.appendChild(btn);
    }
  };

  // ── Exportar solo la superficie pública ──
  window.RFCShellEngine = {
    boot: Engine.boot,
    pingAll: Engine.pingAll,
    state: Engine.state,
    render: Engine.render,
    detectLang: Engine.detectLang,
    loadMessages: Engine.loadMessages,
    setForceLang: Engine.setForceLang
  };

})();
