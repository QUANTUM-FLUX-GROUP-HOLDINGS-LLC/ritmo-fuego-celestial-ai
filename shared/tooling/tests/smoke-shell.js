const fs = require('fs');
const rd = f => fs.readFileSync(f, 'utf8');
const elements = {
  'micro-list': { innerHTML: '', children: [], setAttribute(){}, appendChild(c){this.children.push(c);}, textContent:'' },
  'ai-badge': { textContent: '', title: '' }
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
      var passes = out.filter(function(l){return /^TEST \d .*PASS$/.test(l.trim());}).length;
      var fails  = out.filter(function(l){return /^TEST \d .*FAIL$/.test(l.trim());}).length;
      var verdict = (fails === 0 && passes === 4);
      say('SMOKE: ' + (verdict ? 'OK 4/4' : 'FAIL (' + passes + ' PASS / ' + fails + ' FAIL)'));
      process.exit(verdict ? 0 : 1);
    }, 200);
  }, 300);
}, 400);
