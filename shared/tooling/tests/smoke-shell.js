const fs = require('fs');
const rd = f => fs.readFileSync(f, 'utf8');
// Stub de nodos con FIDELIDAD de DOM: innerHTML='' LIMPIA children (vacuna S05 —
// el stub de propiedad plana acumulaba hijos y hacia fallar tests con motor sano).
function mkNode() {
  const node = {
    children: [],
    setAttribute(){}, appendChild(c){ this.children.push(c); },
    textContent: '', title: '', className: '', href: '', tagName: '', attrs: {},
    addEventListener(){}
  };
  Object.defineProperty(node, 'innerHTML', {
    get(){ return this._ih || ''; },
    set(v){ this._ih = v; if (v === '') { this.children.length = 0; } }
  });
  return node;
}
const elements = {
  'micro-list': mkNode(),
  'ai-badge': mkNode(),
  'lang-toggle': mkNode()
};
const mkEl = (tag) => ({ tagName: tag, className:'', href:'', textContent:'', title:'', children:[], attrs:{},
  setAttribute(k,v){this.attrs[k]=v;}, appendChild(c){this.children.push(c);}, addEventListener(){} });
global.document = {
  readyState: 'complete',
  getElementById(id){ return elements[id] || null; },
  createElement: mkEl,
  addEventListener(){}
};
global.window = global;
// Locale determinista (S03): el smoke fuerza el idioma por variable inyectable
// del engine — JAMAS por el locale del runner (bug cazado en remoto: verde en
// es-ES local, rojo en el runner en-US porque el engine cargaba en.json).
global.RFC_SHELL_FORCE_LANG = 'es';
try { Object.defineProperty(globalThis, 'navigator', { value: { languages: ['es-ES'], language: 'es-ES' }, configurable: true }); } catch (e) {}
global.console.log = () => {};

const serve = u => ({
  'config.json': () => JSON.parse(rd('config.json')),
  'index.json': () => JSON.parse(rd('index.json')),
  'i18n/es.json': () => JSON.parse(rd('i18n/es.json')),
  'i18n/en.json': () => JSON.parse(rd('i18n/en.json'))
}[u]);

global.fetch = (url) => new Promise((resolve,reject)=>{
  const u = String(url);
  if (serve(u)) resolve({ok:true, json:()=>Promise.resolve(serve(u)())});
  else reject(new Error('fetch failed (stub)'));
});
global.AbortController = class { constructor(){this.signal={};} abort(){} };

eval(rd('engine.js'));
eval(rd('maintenance.js'));
eval(rd('script.js'));

const realLog = console.error; // stdout normal
const out = [];
const say = (s) => { out.push(s); realLog(s); };

setTimeout(()=>{
  const root = elements['micro-list'];
  const flat = JSON.stringify(root.children);
  const okAllDown = flat.includes('mantenimiento') && !flat.includes('HTTP') && !flat.includes('Error');
  say('TEST 1 (todos caídos → mantenimiento traducido): ' + (okAllDown ? 'PASS' : 'FAIL'));
  say('  render: ' + flat.slice(0,160));

  RFCShellMaintenance.start(45); RFCShellMaintenance.start(45);
  say('TEST 2 (ciclo idempotente — un solo timer): ' + (RFCShellMaintenance.timer ? 'PASS' : 'FAIL'));

  RFCShellMaintenance.stop();
  root.children = [];
  global.fetch = (url)=>new Promise((res,rej)=>{
    const u=String(url);
    if (serve(u)) res({ok:true,json:()=>Promise.resolve(serve(u)())});
    else if (u.includes('worship')) res({ok:true,json:()=>Promise.resolve({status:'ok'})});
    else rej(new Error('down'));
  });
  RFCShellEngine.state.config=null; RFCShellEngine.state.index=null; RFCShellEngine.state.health={}; RFCShellEngine.state.messages=null;
  RFCShellApp.boot();
  setTimeout(()=>{
    const flat2 = JSON.stringify(elements['micro-list'].children);
    const partialOk = flat2.includes('Worship') && flat2.includes('no están disponibles') && !flat2.toLowerCase().includes('preaching');
    say('TEST 3 (1 vivo / resto caídos → lista parcial + nota): ' + (partialOk ? 'PASS' : 'FAIL'));
    say('  render: ' + flat2.slice(0,200));

    root.children=[];
    global.fetch = ()=>Promise.reject(new Error('index.json muerto'));
    RFCShellEngine.state.config=null; RFCShellEngine.state.index=null; RFCShellEngine.state.health={}; RFCShellEngine.state.messages=null;
    RFCShellApp.boot();
    setTimeout(()=>{
      const flat3 = JSON.stringify(elements['micro-list'].children);
      const failOk = flat3.includes('Reintentar') && flat3.includes('cargar la lista');
      say('TEST 4 (boot roto → load_failed + reintento): ' + (failOk ? 'PASS' : 'FAIL'));

      // ── TEST 5 (S05): el toggle de idioma re-renderiza traducido ──
      // Boot de nuevo con red viva (locales OK, health caídos) → mensaje en es;
      // clic en EN → i18n recargado → mensaje en en.
      elements['micro-list'].children = [];
      global.fetch = (url)=>new Promise((res,rej)=>{
        const u=String(url);
        if (serve(u)) res({ok:true,json:()=>Promise.resolve(serve(u)())});
        else rej(new Error('down'));
      });
      RFCShellEngine.state.config=null; RFCShellEngine.state.index=null; RFCShellEngine.state.health={}; RFCShellEngine.state.messages=null;
      RFCShellApp.boot();
      setTimeout(()=>{
        const before = JSON.stringify(elements['micro-list'].children);
        const esOk = before.includes('mantenimiento');
        RFCShellEngine.setForceLang('en').then((changed)=>{
          setTimeout(()=>{
            const after = JSON.stringify(elements['micro-list'].children);
            const toggleRendered = elements['lang-toggle'].children.length === 2;
            const activeBtn = elements['lang-toggle'].children.find(b => (b.className||'').includes('lang-btn-active'));
            const enOk = after.includes('maintenance') && !after.includes('mantenimiento');
            const t5 = esOk && changed === true && toggleRendered && activeBtn && (activeBtn.textContent === 'EN') && enOk;
            say('TEST 5 (toggle es→en re-renderiza traducido + botón activo): ' + (t5 ? 'PASS' : 'FAIL'));
            if (!t5) { say('  debug: esOk=' + esOk + ' changed=' + changed + ' toggle=' + toggleRendered + ' active=' + (activeBtn && activeBtn.textContent) + ' enOk=' + enOk); }

            // ── TEST 6 (S05): idioma inválido rechazado, sin re-render ──
            RFCShellEngine.setForceLang('fr').then((rejected)=>{
              const stillEn = JSON.stringify(elements['micro-list'].children).includes('maintenance');
              const t6 = (rejected === false) && stillEn;
              say('TEST 6 (idioma no soportado rechazado sin romper render): ' + (t6 ? 'PASS' : 'FAIL'));

              // ── TEST 7 (S110): un 200 con status 'built' NO es vida (micro oculto);
              // 'ok'/'degraded' sí lo son. El health.json estatico confirma deploy, no servicio.
              elements['micro-list'].children = [];
              global.fetch = (url)=>new Promise((res,rej)=>{
                const u=String(url);
                if (serve(u)) res({ok:true,json:()=>Promise.resolve(serve(u)())});
                else if (u.includes('worship')) res({ok:true,json:()=>Promise.resolve({status:'built'})});
                else if (u.includes('preaching')) res({ok:true,json:()=>Promise.resolve({status:'ok'})});
                else if (u.includes('meditation')) res({ok:true,json:()=>Promise.resolve({status:'degraded'})});
                else rej(new Error('down'));
              });
              RFCShellEngine.state.config=null; RFCShellEngine.state.index=null; RFCShellEngine.state.health={}; RFCShellEngine.state.messages=null;
              RFCShellApp.boot();
              setTimeout(()=>{
                const flat7 = JSON.stringify(elements['micro-list'].children);
                const t7 = (!flat7.includes('Worship')) && flat7.includes('Preaching')
                  && flat7.includes('Meditation') && (RFCShellEngine.state.health['ritmo-worship'].ok === false)
                  && (RFCShellEngine.state.health['ritmo-preaching'].ok === true);
                say('TEST 7 (200 con status built NO es vida; ok/degraded si): ' + (t7 ? 'PASS' : 'FAIL'));

                // ── TEST 8 (S119): la página en inglés (RFC_SHELL_EN_LINKS) enlaza a
                // index-en.html de cada micro; en la raíz (sin bandera) el enlace es el path.
                // Se mide por render() (superficie pública), no por helper interno.
                elements['micro-list'].children = [];
                window.RFC_SHELL_EN_LINKS = false;
                RFCShellEngine.state.messages = { maintenance: { all_down: 'm', recovery_note: '' }, shell: { badge_ai: 'b' } };
                RFCShellEngine.state.index = { micros: [{ id: 'ritmo-worship', path: 'micros/ritmo-worship/' }] };
                RFCShellEngine.state.health = { 'ritmo-worship': { ok: true } };
                RFCShellEngine.render();
                var flatEs = JSON.stringify(elements['micro-list'].children);
                elements['micro-list'].children = [];
                window.RFC_SHELL_EN_LINKS = true;
                RFCShellEngine.render();
                var flatEn = JSON.stringify(elements['micro-list'].children);
                window.RFC_SHELL_EN_LINKS = false;
                var t8 = flatEs.includes('micros/ritmo-worship/') && !flatEs.includes('index-en.html')
                  && flatEn.includes('micros/ritmo-worship/index-en.html');
                say('TEST 8 (S119: página en inglés enlaza a index-en.html; raíz al path): ' + (t8 ? 'PASS' : 'FAIL'));

                var passes = out.filter(function(l){return /^TEST \d+ .*PASS$/.test(l.trim());}).length;
                var fails  = out.filter(function(l){return /^TEST \d+ .*FAIL$/.test(l.trim());}).length;
                var verdict = (fails === 0 && passes === 8);
                say('SMOKE: ' + (verdict ? 'OK 8/8' : 'FAIL (' + passes + ' PASS / ' + fails + ' FAIL)'));
                process.exit(verdict ? 0 : 1);
              }, 250);
            });
          }, 250);
        });
      }, 300);
    }, 200);
  }, 300);
}, 400);
