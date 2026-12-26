/* ============================== Risk Studio scenario workspace (end-to-end mode) ============================== */
// Shared by index.html, decision-tree.html and tabletop.html. The source is shared/workspace.js; tools/sync_shared.py
// copies it into the three pages between the RS-SHARED markers. Edit the source, then run the tool.
//
// Standalone mode (the default): each page keeps its own document in its own browser storage key, as before.
// End-to-end mode: the Bowtie page is the entry point. Each scenario is a workspace that holds one bowtie, its decision
// trees and its tabletop exercise, stored under riskstudio.ws.<id>.<kind>. All three pages open the same scenario, the
// trees and the tabletop always follow that scenario's bowtie, and a bar under the header shows which scenario is open.
// Nothing here trusts what it reads: every page still runs its own normalize() on the documents it loads.
const RS = (() => {
  // The one place the app's version lives (semantic versioning, MAJOR.MINOR.PATCH). Bump it here, add a CHANGELOG.md entry,
  // then run tools/sync_shared.py. It is the app's version only: saved files have their own `version` (file format) field.
  const VERSION = '0.10.0', RELEASE_DATE = '2026-12-25';   // RELEASE_DATE is the day this version was released (YYYY-MM-DD), not today's date
  const REPO_URL = 'https://github.com/kociubi/risk-studio', LICENSE_URL = REPO_URL + '/blob/main/LICENSE', GUIDE_URL = REPO_URL + '/wiki';
  const MODE_KEY = 'riskstudio.mode', LIST_KEY = 'riskstudio.workspaces';
  const LEGACY = {bowtie:'bowtie-studio.v1', trees:'decision-trees.v1', tabletop:'tabletop.v1'};
  const KINDS = ['bowtie', 'trees', 'tabletop'];
  const PAGES = {bowtie:'index.html', trees:'decision-tree.html', tabletop:'tabletop.html'};
  const NAMES = {bowtie:'Bowtie', trees:'Decision trees', tabletop:'Tabletop'};
  const WS_RE = /^w[a-z0-9]{4,30}$/, SEED_RE = /^[a-z][a-z0-9_]{0,59}$/;
  const MAX_WS = 30;
  // Largest file each page opens (bowtie, decision trees and scenario files 8 MB, tabletop files 20 MB, settings files 1 MB): JSON.parse of a
  // huge file freezes the tab. tooLarge() gives the message shown instead, or '' when the file is small enough.
  const MAX_OPEN = {bowtie:8e6, trees:8e6, scenario:8e6, tabletop:20e6, settings:1e6};
  const tooLarge = (f, kind) => { const max = MAX_OPEN[kind] || 8e6, mb = n => { const v = n / 1e6; return (v >= 100 || Number.isInteger(v) ? Math.round(v) : v.toFixed(1)) + ' MB'; };
    return f && f.size > max ? `That file is ${mb(f.size)}, larger than the ${mb(max)} this page opens. Check that it is the right file.` : ''; };
  // Tab-only storage (File ▸ Keep work in this tab only, ON by default). Chrome and Edge give every page opened from disk
  // one shared localStorage, so any other HTML file you open can read it. With tab-only storage on, documents, scenarios,
  // owners, custom apps, hosting choices, hand-overs and AI draft notes go to this tab's sessionStorage instead: other tabs
  // and other pages can't read them, the three Risk Studio pages still share them in this tab, and they are gone when the
  // tab closes. Only the switch itself, display settings (panels, modes, sections) and the Bowtie page's settings lists
  // (owners, custom applications, hosting choices: settings, not work) stay in localStorage.
  // riskstudio.storage is 'tab' (on) or 'browser' (off); anything else counts as off. When it is missing, a browser with
  // no Risk Studio work in localStorage starts with it on; a browser that already holds work from before keeps using
  // localStorage until the person answers once whether to move that work into the tab (askToMove(), in init()), so
  // nothing they have is moved, or lost when the tab closes, without their say.
  const STORE_KEY = 'riskstudio.storage', ASKED = 'riskstudio.storageAsked';
  const LOCAL_ONLY = /^(riskstudio\.(storage|start|ls|display\.(bowtie|trees))|risk-studio\.mdTab|(bowtie-studio|decision-trees|tabletop)\.(panel|mode|sections|table|autosave|step|tableScope|xlDesc)|bowtie-studio\.(owners|apps|hosting))$/;
  // Moving between pages must never show an empty browser storage. Chromium on file:// pages sometimes gives the page it
  // navigates to an empty, separate localStorage (sessionStorage is intact and the real storage is untouched), and whatever
  // that page saves is lost; one reload shows the real storage again. So a tab that has seen Risk Studio's storage remembers
  // that in sessionStorage and keeps a marker in localStorage (both riskstudio.ls); a page that then finds the marker missing
  // reloads itself (at most 3 times; after that the storage really was emptied, for example from another tab, and the page
  // opens as it is). The first page in a tab can't tell a blank, separate storage from a new browser, so when it finds the
  // storage completely empty it reloads once to check (riskstudio.lsProbe): if it is still empty, it really is (a new
  // browser profile, or after Clear data) and the page marks the tab as seen; otherwise the reload showed the real storage.
  // Without that check, what the person did on that first page went into the separate storage and was lost.
  const SEEN = 'riskstudio.ls', RETRY = 'riskstudio.lsRetry', PROBE = 'riskstudio.lsProbe';
  // View or Edit follows you to the next page (see markInternal() and takeEdit()). Per tab, never moved to localStorage.
  const CARRY = 'riskstudio.carryEdit';
  const seen = () => { try { if (localStorage.getItem(SEEN) !== '1') localStorage.setItem(SEEN, '1'); sessionStorage.setItem(SEEN, '1'); } catch(e) {} };
  const reloading = (() => {
    try {
      if (localStorage.getItem(SEEN) === '1') { sessionStorage.removeItem(RETRY); sessionStorage.setItem(SEEN, '1'); return false; }
      if (sessionStorage.getItem(SEEN) !== '1') {   // first page in this tab
        if (localStorage.length > 0) { sessionStorage.removeItem(PROBE); seen(); return false; }
        if (sessionStorage.getItem(PROBE) !== '1') { sessionStorage.setItem(PROBE, '1'); location.reload(); return true; }
        sessionStorage.removeItem(PROBE); seen(); return false;   // still empty after one check: it really is
      }
      const n = +sessionStorage.getItem(RETRY) || 0;
      if (n >= 3) { sessionStorage.removeItem(RETRY); sessionStorage.removeItem(SEEN); return false; }
      sessionStorage.setItem(RETRY, String(n + 1));
      location.reload();
      return true;
    } catch(e) { return false; }
  })();
  const WORK_PREFIXES = ['bowtie-studio.', 'decision-trees.', 'tabletop.', 'riskstudio.', 'risk-studio.'];
  const localWork = () => { try { for (let i = 0; i < localStorage.length; i++) { const k = localStorage.key(i); if (k && WORK_PREFIXES.some(p => k.startsWith(p)) && !LOCAL_ONLY.test(k)) return true; } } catch(e) {} return false; };
  const pending = (() => {
    if (reloading) return false;
    try {
      if (localStorage.getItem(STORE_KEY) != null) return false;
      if (localWork()) return true;          // work from before: ask before moving it
      localStorage.setItem(STORE_KEY, 'tab'); return false;   // nothing stored yet: on
    } catch(e) { return false; }
  })();
  const tabOnly = () => { try { return localStorage.getItem(STORE_KEY) === 'tab'; } catch(e) { return false; } };
  const area = k => tabOnly() && !LOCAL_ONLY.test(String(k)) ? sessionStorage : localStorage;
  const get = k => { try { return area(k).getItem(k); } catch(e) { return null; } };
  const put = (k, v) => { if (reloading) return true; try { const st = area(k); st.setItem(k, v); if (st === localStorage) seen(); return true; } catch(e) { return false; } };
  const del = k => { if (reloading) return; try { area(k).removeItem(k); } catch(e) {} };
  // The pages use this in place of localStorage, so every read and write goes to the right place.
  const store = {getItem:get, setItem:(k, v) => { if (reloading) return; const st = area(k); st.setItem(k, v); if (st === localStorage) seen(); }, removeItem:del};
  const txt = (v, n) => typeof v === 'string' ? v.slice(0, n) : '';
  const own = (o, k) => typeof k === 'string' && Object.prototype.hasOwnProperty.call(o, k);
  const e = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const newId = () => 'w' + Date.now().toString(36) + Math.random().toString(36).slice(2, 7);
  const wsKey = (id, kind) => 'riskstudio.ws.' + id + '.' + kind;
  let cfg = {page:'', openModal:null, closeModal:null, toast:null, onExternal:null, beforeLeave:null, current:null};

  function readList(){
    let raw = null; try { raw = JSON.parse(get(LIST_KEY)); } catch(err) {}
    const list = [], seen = new Set();
    for (const w of (raw && Array.isArray(raw.list) ? raw.list.slice(0, MAX_WS) : [])) {
      if (!w || typeof w !== 'object' || typeof w.id !== 'string' || !WS_RE.test(w.id) || seen.has(w.id)) continue;
      seen.add(w.id);
      list.push({id:w.id, name:txt(w.name, 120) || 'Untitled scenario', seed:typeof w.seed === 'string' && SEED_RE.test(w.seed) ? w.seed : '',
        created:txt(w.created, 40), updated:txt(w.updated, 40), demo:w.demo === true});
    }
    const active = raw && typeof raw.active === 'string' && seen.has(raw.active) ? raw.active : (list[0] ? list[0].id : '');
    return {active, list};
  }
  const writeList = l => put(LIST_KEY, JSON.stringify(l));
  const active = () => { const l = readList(); return l.list.find(w => w.id === l.active) || null; };
  const isOn = () => get(MODE_KEY) === 'e2e' && !!active();
  // The storage key a page reads and writes for a kind of document: the scenario's in end-to-end mode, else the old one.
  const key = kind => { const w = isOn() ? active() : null; return w ? wsKey(w.id, kind) : LEGACY[kind]; };
  const read = kind => { try { const v = JSON.parse(get(key(kind))); return v && typeof v === 'object' && !Array.isArray(v) ? v : null; } catch(err) { return null; } };
  function touch(){
    const l = readList(), w = l.list.find(x => x.id === l.active); if (!w) return;
    w.updated = new Date().toISOString(); writeList(l);
  }
  // Save a page's document. In end-to-end mode, a full browser storage is reported once instead of failing silently.
  // Set once this page has started reloading because another tab changed the mode or scenario: from then on it must not
  // write its old documents (storage events for the new scenario's files can still arrive before the reload happens).
  // The scenario this page loaded with: a write for any other scenario (the open one changed in another tab) is dropped.
  let following = false;
  const loadedId = (() => { try { const a = readList().active; return get(MODE_KEY) === 'e2e' && a ? a : ''; } catch(err) { return ''; } })();
  const scenarioMoved = () => { try { const a = readList().active; return (get(MODE_KEY) === 'e2e' && a ? a : '') !== loadedId; } catch(err) { return false; } };
  function save(kind, json){
    if (following || scenarioMoved()) { following = true; return true; }
    const ok = put(key(kind), json);
    if (!ok && !save.warned && cfg.toast) { save.warned = true; cfg.toast('Browser storage is full: save this scenario to a file and delete old scenarios'); }
    if (ok && isOn()) { clearTimeout(save.t); save.t = setTimeout(touch, 1500); }
    return ok;
  }
  // Start a scenario from documents (raw JSON objects or null). Returns the new id, or '' when storage is full.
  // opts.demo: the scenario holds the sample bowtie the Bowtie page shows in a fresh browser, not the person's own work.
  // Such a scenario goes away when a real one starts, unless it was edited first (edited() below).
  function create(name, docs, seed, opts){
    const l = readList();
    if (!(opts && opts.demo)) for (const w of l.list.filter(x => x.demo)) { for (const k of KINDS) { del(wsKey(w.id, k)); del(wsKey(w.id, k) + '.unsaved'); } l.list = l.list.filter(x => x !== w); }
    if (l.list.length >= MAX_WS) { if (cfg.toast) cfg.toast('You have ' + MAX_WS + ' scenarios. Delete one first.'); return ''; }
    const id = newId(), now = new Date().toISOString();
    for (const k of KINDS) if (docs && docs[k]) { if (!put(wsKey(id, k), typeof docs[k] === 'string' ? docs[k] : JSON.stringify(docs[k]))) { for (const k2 of KINDS) del(wsKey(id, k2)); if (cfg.toast) cfg.toast('Browser storage is full: delete a scenario first'); return ''; } }
    l.list.unshift(Object.assign({id, name:txt(name, 120) || 'Untitled scenario', seed:typeof seed === 'string' && SEED_RE.test(seed) ? seed : '', created:now, updated:now}, opts && opts.demo ? {demo:true} : {}));
    l.active = id; writeList(l); put(MODE_KEY, 'e2e');
    return id;
  }
  function rename(id, name){ const l = readList(), w = l.list.find(x => x.id === id); if (!w) return; w.name = txt(name, 120).trim() || w.name; delete w.demo; writeList(l); }
  // The person changed something in the open scenario: it is theirs now, keep it.
  function edited(){ if (!isOn()) return; const l = readList(), w = l.list.find(x => x.id === l.active); if (w && w.demo) { delete w.demo; writeList(l); } }
  function remove(id){
    const l = readList(); if (!l.list.some(x => x.id === id)) return;
    for (const k of KINDS) { del(wsKey(id, k)); del(wsKey(id, k) + '.unsaved'); }
    l.list = l.list.filter(x => x.id !== id);
    if (l.active === id) l.active = l.list[0] ? l.list[0].id : '';
    writeList(l);
    if (!l.list.length) put(MODE_KEY, 'standalone');
  }
  const leave = () => { if (cfg.beforeLeave) try { cfg.beforeLeave(); } catch(err) {} };
  // Navigate a moment after the storage writes that come just before: a browser can drop a write made in the same instant
  // the page navigates away (seen in Chromium on file:// pages, where the next page then missed the new mode or scenario).
  const go = url => { markInternal(); setTimeout(() => { location.href = url; }, 120); };
  const reload = (page) => { leave(); go(page ? PAGES[page] : location.pathname.split('/').pop() || PAGES[cfg.page]); };
  function switchTo(id){ const l = readList(); if (!l.list.some(x => x.id === id)) return; l.active = id; writeList(l); put(MODE_KEY, 'e2e'); reload(); }
  // Turn end-to-end mode on. The first time, the bowtie open in standalone mode becomes the first scenario; its trees and
  // tabletop come along only when they are about the same bowtie. Standalone documents are copied, never moved.
  function turnOn(){
    leave();
    if (!readList().list.length) {
      let bt = null; try { bt = JSON.parse(get(LEGACY.bowtie)); } catch(err) {}
      // The Bowtie page may show a diagram it has not saved yet (a fresh browser): use the one on screen.
      let demo = false;
      if ((!bt || typeof bt !== 'object') && cfg.current) { try { bt = cfg.current(); demo = !!bt; } catch(err) { bt = null; } }
      if (!bt || typeof bt !== 'object') { put(MODE_KEY, 'e2e'); flag(); leave(); go(PAGES.bowtie + '#scenario=new'); return; }
      const top = s => String(s || '').trim().toLowerCase();
      const btTop = top(bt.topEvent && bt.topEvent.label), btTitle = top(bt.title);
      const docs = {bowtie:bt};
      try { const t = JSON.parse(get(LEGACY.trees)); if (t && t.btLink && top(t.btLink.title) && (top(t.btLink.title) === btTitle || top(t.btLink.title) === btTop)) docs.trees = t; } catch(err) {}
      try { const x = JSON.parse(get(LEGACY.tabletop)); if (x && x.bowtie && btTop && top(x.bowtie.topEvent) === btTop) docs.tabletop = x; } catch(err) {}
      if (!create(bt.title || (bt.topEvent && bt.topEvent.label) || 'First scenario', docs, '', {demo})) return;
    }
    put(MODE_KEY, 'e2e'); flag(); reload();
  }
  // After the page reloads, say what changed, so turning the mode on never looks like nothing happened.
  const flag = () => { try { sessionStorage.setItem('riskstudio.justOn', '1'); } catch(err) {} };
  function announce(){
    let f = null; try { f = sessionStorage.getItem('riskstudio.justOn'); sessionStorage.removeItem('riskstudio.justOn'); } catch(err) {}
    const w = isOn() ? active() : null;
    if (!f || !w || !cfg.toast) return;
    cfg.toast('End-to-end is on. Scenario: ' + w.name + '. Decision trees and Tabletop now follow this bowtie (see the purple bar).');
    const bar = document.getElementById('wsbar'); if (bar) { bar.classList.add('wsflash'); setTimeout(() => bar.classList.remove('wsflash'), 2600); }
  }
  // The Bowtie page in end-to-end mode with no scenario yet (the templates were closed without a pick): the bowtie on
  // screen becomes the first scenario, so the mode is never on without a scenario to show.
  function adoptCurrent(){
    if (get(MODE_KEY) !== 'e2e' || active() || !cfg.current) return false;
    let bt = null; try { bt = cfg.current(); } catch(err) {}
    if (!bt || typeof bt !== 'object') return false;
    if (!create(bt.title || (bt.topEvent && bt.topEvent.label) || 'First scenario', {bowtie:bt}, '', {demo:!get(LEGACY.bowtie)})) return false;
    flag(); reload(); return true;
  }
  const markOn = () => { if (get(MODE_KEY) !== 'e2e') put(MODE_KEY, 'e2e'); };
  function turnOff(){ leave(); put(MODE_KEY, 'standalone'); reload(); }

  /* ----- scenario files: one JSON file with all three documents ----- */
  function bundle(){
    const w = active(); if (!w) return null;
    const out = {format:'risk-studio-scenario', version:1, appVersion:VERSION, name:w.name, seed:w.seed, saved:new Date().toISOString()};
    for (const k of KINDS) { try { out[k] = JSON.parse(get(wsKey(w.id, k))); } catch(err) { out[k] = null; } }
    return out;
  }
  const fileName = n => (String(n || 'scenario').replace(/[^\w\- ]+/g, '').trim().replace(/\s+/g, '-').toLowerCase().slice(0, 70) || 'scenario') + '.scenario.json';
  async function saveFile(){
    const b = bundle(); if (!b) return;
    await writeJson(JSON.stringify(b, null, 1), fileName(b.name), 'Risk Studio scenario', 'Saved the scenario to ');
  }
  // Save JSON with the Save dialog where the browser has one (Chrome, Edge), else as a download.
  async function writeJson(json, name, description, savedTo){
    if (window.showSaveFilePicker) {
      try { const h = await window.showSaveFilePicker({suggestedName:name, types:[{description, accept:{'application/json':['.json']}}]}); const wr = await h.createWritable(); await wr.write(json); await wr.close(); if (cfg.toast) cfg.toast(savedTo + h.name); return; }
      catch(err) { if (err && err.name === 'AbortError') return; }
    }
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([json], {type:'application/json'})); a.download = name;
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 500);
    if (cfg.toast) cfg.toast('Downloaded ' + name);
  }
  const isBundle = v => !!v && typeof v === 'object' && v.format === 'risk-studio-scenario';
  // Import a scenario file as a new scenario. Each document must look like its page's format; the pages normalize them on load.
  function importBundle(v){
    if (!isBundle(v)) return 'That is not a Risk Studio scenario file';
    const docs = {}, ok = {bowtie:d => Array.isArray(d.threats) && Array.isArray(d.consequences), trees:d => Array.isArray(d.trees) && Array.isArray(d.actions), tabletop:d => d.format === 'tabletop' || Array.isArray(d.modules)};
    for (const k of KINDS) { const d = v[k]; if (d == null) continue; if (typeof d !== 'object' || Array.isArray(d) || !ok[k](d)) return 'The scenario file has a damaged ' + NAMES[k].toLowerCase() + ' part'; docs[k] = d; }
    if (!docs.bowtie) return 'The scenario file has no bowtie';
    const name = txt(v.name, 120) || (typeof docs.bowtie.title === 'string' ? docs.bowtie.title : '') || 'Imported scenario';
    if (!create(name, docs, typeof v.seed === 'string' ? v.seed : '')) return 'Could not store the scenario';
    viewAll(); return '';
  }
  // Opening a file opens it in View on every page (each page keeps its own Diagram, Table or Plan area), so whoever reads
  // shared work can't change it by accident. Edit switches back.
  function viewAll(){
    const g = k => { try { return store.getItem(k) || ''; } catch(e) { return ''; } }, p = (k, v) => { try { store.setItem(k, v); } catch(e) {} };
    for (const k of ['bowtie-studio.mode', 'decision-trees.mode']) { const m = g(k); p(k, m === 'table' || m === 'tview' ? 'tview' : 'view'); }
    const t = g('tabletop.mode').split(':')[0]; p('tabletop.mode', (['plan', 'table', 'present'].includes(t) ? t : 'plan') + ':view');
  }
  function openFile(){
    const inp = document.createElement('input'); inp.type = 'file'; inp.accept = '.json,application/json';
    inp.onchange = () => { const f = inp.files && inp.files[0]; if (!f) return; const big = tooLarge(f, 'scenario'); if (big) { cfg.toast && cfg.toast(big); return; }
      f.text().then(t => { let v = null; try { v = JSON.parse(t); } catch(err) {} const msg = importBundle(v); if (msg) { cfg.toast && cfg.toast(msg); return; } leave(); reload(); }); };
    inp.click();
  }

  /* ----- the bar under the header ----- */
  function summary(kind, id){
    let d = null; try { d = JSON.parse(get(wsKey(id, kind))); } catch(err) {}
    if (!d || typeof d !== 'object') return {ok:false, text:kind === 'bowtie' ? 'not started' : 'builds from the bowtie when you open it'};
    if (kind === 'bowtie') { const n = Array.isArray(d.threats) ? d.threats.length : 0, c = Array.isArray(d.consequences) ? d.consequences.length : 0; return {ok:true, text:n + ' threats, ' + c + ' consequences'}; }
    if (kind === 'trees') { const n = Array.isArray(d.trees) ? d.trees.length : 0; return {ok:n > 0, text:n + ' tree' + (n === 1 ? '' : 's')}; }
    let n = 0; for (const m of Array.isArray(d.modules) ? d.modules : []) n += m && Array.isArray(m.items) ? m.items.length : 0;
    return {ok:n > 0, text:n + ' timeline item' + (n === 1 ? '' : 's')};
  }
  function barHTML(){
    const l = readList(), w = l.list.find(x => x.id === l.active);
    if (!w) return '';
    const steps = KINDS.map((k, i) => { const s = summary(k, w.id); return `<a class="wsstep${k === cfg.page ? ' on' : ''}${s.ok ? ' ok' : ''}" href="${PAGES[k]}" title="${e(NAMES[k] + ': ' + s.text)}"><b>${i + 1}</b> ${e(NAMES[k])}<small>${e(s.text)}</small></a>` + (i < 2 ? '<span class="wsarrow" aria-hidden="true">→</span>' : ''); }).join('');
    return `<span class="wstag" title="End-to-end mode: the bowtie, its decision trees and the tabletop share one scenario">End-to-end</span>` +
      `<label class="wsname">Scenario <select id="wsSel" title="Switch scenario (all three pages follow)">${l.list.map(x => `<option value="${e(x.id)}"${x.id === w.id ? ' selected' : ''}>${e(x.name)}</option>`).join('')}</select></label>` +
      `<nav class="wssteps" aria-label="Scenario pages">${steps}</nav>` +
      `<span class="wsgrow"></span><div class="wsmenu"><button id="wsMore" aria-haspopup="menu" title="Scenario actions">Scenario ▾</button><div class="fpop wspop" role="menu" hidden>` +
      `<button data-ws="new" role="menuitem">New scenario…</button><button data-ws="rename" role="menuitem">Rename…</button><div class="fsep"></div>` +
      `<button data-ws="save" role="menuitem">Save scenario file…</button><button data-ws="open" role="menuitem">Open scenario file…</button><div class="fsep"></div>` +
      `<button data-ws="delete" role="menuitem">Delete this scenario…</button><button data-ws="off" role="menuitem">Switch to standalone mode</button></div></div>`;
  }
  function modeBtnHTML(){
    return isOn() ? `<span class="wsdot" aria-hidden="true"></span><span class="w-md">End-to-end</span>`
      : `<span class="wsdot off" aria-hidden="true"></span><span class="w-md">Standalone</span>`;
  }
  function renderBar(){
    const bar = document.getElementById('wsbar'), mb = document.getElementById('bWsMode');
    const on = isOn();
    document.body.classList.toggle('ws-on', on);
    if (mb) { mb.innerHTML = modeBtnHTML(); mb.title = on ? 'End-to-end mode: all pages share one scenario. Click to choose a mode.' : 'Standalone mode: each page has its own document. Click to choose a mode.'; mb.classList.toggle('on', on); }
    if (bar) { bar.hidden = !on; bar.innerHTML = on ? barHTML() : ''; }
  }
  function ask(title, body, buttons){
    if (!cfg.openModal) return;
    cfg.openModal(title, body, buttons.map((b, i) => `<button data-wsb="${i}"${b.primary ? ' class="primary"' : ''}>${e(b.label)}</button>`).join(''));
    const foot = document.getElementById('mFoot');
    if (foot) foot.querySelectorAll('[data-wsb]').forEach(el => { el.onclick = () => { const b = buttons[+el.dataset.wsb]; if (cfg.closeModal) cfg.closeModal(); if (b.go) b.go(); }; });
  }
  function chooseMode(){
    const on = isOn(), w = active();
    ask('End-to-end or standalone?',
      `<p><b>End-to-end</b>: the Bowtie page is where a scenario starts. Its decision trees and its tabletop exercise belong to the same scenario, and every page shows that scenario${w ? ` (now <b>${e(w.name)}</b>)` : ''}. A bar under the header names the scenario and links the three pages in order.</p>` +
      `<p><b>Standalone</b>: each page keeps its own document, as before. Pages link to each other only when you link them by hand.</p>` +
      `<p class="hint">Switching never deletes anything: standalone documents and scenarios are kept separately.${!on && !readList().list.length ? ' The first time, the bowtie open now becomes your first scenario, with its trees and tabletop when they are about the same bowtie.' : ''}</p>`,
      [{label:'Cancel'}, {label:on ? 'Keep end-to-end' : 'Keep standalone'}, {label:on ? 'Switch to standalone' : 'Turn on end-to-end', primary:true, go:on ? turnOff : turnOn}]);
  }
  function onMenu(act){
    const w = active(); if (!w) return;
    if (act === 'new') { if (cfg.page === 'bowtie' && cfg.newScenario) cfg.newScenario(); else { leave(); markInternal(); location.href = PAGES.bowtie + '#scenario=new'; } return; }
    if (act === 'rename') { ask('Rename scenario', `<label class="wslbl">Name<input type="text" id="wsNewName" maxlength="120" value="${e(w.name)}"></label>`, [{label:'Cancel'}, {label:'Rename', primary:true, go:() => {}}]);
      const inp = document.getElementById('wsNewName'), btn = document.querySelector('#mFoot [data-wsb="1"]');
      if (inp && btn) { inp.focus(); inp.select(); const go = () => { rename(w.id, inp.value); if (cfg.closeModal) cfg.closeModal(); renderBar(); }; btn.onclick = go; inp.onkeydown = ev => { if (ev.key === 'Enter') go(); }; }
      return; }
    if (act === 'save') { saveFile(); return; }
    if (act === 'open') { openFile(); return; }
    if (act === 'off') { turnOff(); return; }
    if (act === 'delete') ask('Delete this scenario?', `<p>This deletes <b>${e(w.name)}</b> from this browser: its bowtie, decision trees and tabletop exercise.</p><p class="hint">Files you saved are not touched. Save a scenario file first if you may want it back.</p>`,
      [{label:'Cancel'}, {label:'Save scenario file first', go:saveFile}, {label:'Delete', primary:true, go:() => { remove(w.id); reload(); }}]);
  }
  // The Bowtie page's settings lists used to follow tab-only storage into the tab. Now they stay in the browser, so a tab
  // that still holds them in sessionStorage moves them to localStorage once, unless the browser already has its own.
  const LIST_KEYS = ['bowtie-studio.owners', 'bowtie-studio.apps', 'bowtie-studio.hosting'];
  function keepListsInBrowser(){
    if (reloading) return;
    for (const k of LIST_KEYS) { try { const v = sessionStorage.getItem(k); if (v == null) continue; if (localStorage.getItem(k) == null) localStorage.setItem(k, v); sessionStorage.removeItem(k); } catch(err) {} }
  }
  function init(c){
    cfg = Object.assign(cfg, c);
    keepListsInBrowser();
    renderBar(); announce();
    const rb = document.getElementById('bRestoreLast'); if (rb) rb.style.display = hasLast() ? '' : 'none';
    const bar = document.getElementById('wsbar'), mb = document.getElementById('bWsMode');
    if (mb) mb.onclick = chooseMode;
    const ab = document.getElementById('bAbout'); if (ab) ab.addEventListener('click', openAbout);
    if (bar) {
      bar.addEventListener('change', ev => { if (ev.target.id === 'wsSel') switchTo(ev.target.value); });
      bar.addEventListener('click', ev => {
        const more = ev.target.closest('#wsMore'), item = ev.target.closest('[data-ws]'), pop = bar.querySelector('.wspop');
        if (more && pop) { const r = more.getBoundingClientRect(); pop.hidden = !pop.hidden; pop.style.top = (r.bottom + 4) + 'px'; pop.style.left = Math.max(8, r.right - 230) + 'px'; return; }
        if (item) { if (pop) pop.hidden = true; onMenu(item.dataset.ws); return; }
        if (ev.target.closest('.wsstep')) leave();
      });
      document.addEventListener('click', ev => { const pop = bar.querySelector('.wspop'); if (pop && !pop.hidden && !ev.target.closest('.wsmenu')) pop.hidden = true; });
    }
    // Another tab changed the mode or the open scenario: follow it. Another page saved a document of this scenario: tell the page.
    window.addEventListener('storage', ev => {
      if (following) return;
      if (scenarioMoved()) { following = true; markInternal(); location.reload(); return; }
      if (ev.key === MODE_KEY || (ev.key === LIST_KEY && (() => { try { return JSON.parse(ev.oldValue || '{}').active !== JSON.parse(ev.newValue || '{}').active; } catch(err) { return true; } })())) { following = true; markInternal(); location.reload(); return; }
      if (ev.key === LIST_KEY) { renderBar(); return; }
      const w = isOn() ? active() : null; if (!w || !ev.key) return;
      for (const k of KINDS) if (k !== cfg.page && ev.key === wsKey(w.id, k)) { renderBar(); if (cfg.onExternal) cfg.onExternal(k); }
    });
    // Tab-only storage: the File menu switch, and a question before the tab closes with work not saved to a file.
    const tb = document.getElementById('fTabOnly');
    if (tb) { tb.checked = tabOnly(); tb.addEventListener('change', () => chooseTabOnly(tb.checked)); }
    askToMove();
    document.addEventListener('click', ev => { const a = ev.target.closest && ev.target.closest('a[href]'); if (a && Object.values(PAGES).includes((a.getAttribute('href') || '').split(/[?#]/)[0])) markInternal(); }, true);
    window.addEventListener('beforeunload', ev => {
      if (!tabOnly() || Date.now() - internal < 5000 || !unsavedAnywhere()) return;
      ev.preventDefault(); ev.returnValue = '';
    });
    // Coming back with the browser's Back button can show a cached page: bring it up to date.
    window.addEventListener('pageshow', ev => { if (ev.persisted) { renderBar(); if (isOn() && cfg.onExternal) KINDS.filter(k => k !== cfg.page).forEach(k => cfg.onExternal(k)); } });
  }
  // Built-in end-to-end sets: a bowtie template with its decision trees and a tabletop exercise.
  // Keep in step with the bowtie TEMPLATES, the tree TEMPLATES and the tabletop EXERCISES (tests/test_e2e_sets.py checks).
  const SETS = {
    ransomware:{top:'Ransomware executes in the corporate network', area:'Cybersecurity', trees:['ransomware', 'priv']},
    bec:{top:'Fraudulent payment instruction accepted', area:'Cybersecurity', trees:['bec']},
    priv:{top:'Privileged account compromised', area:'Cybersecurity', trees:['priv', 'cloud']},
    supply:{top:'Malicious code or access via a trusted supplier', area:'Cybersecurity', trees:['supply']},
    ot:{top:'Compromise of ICS data historian server', area:'Cybersecurity', trees:['ot', 'scada_comms']},
    ami_mdms_disconnect:{top:'Unauthorized remote disconnect commands sent from the MDMS', area:'AMI', trees:['ami_disconnect', 'mdms_contain', 'mdms_reconnect']},
    ami_hes:{top:'Head-end system unavailable', area:'AMI', trees:['ami_hes', 'hes_ransom']},
    ami_firmware:{top:'Defective firmware deployed to the meter population', area:'AMI', trees:['ami_firmware', 'fw_supply']},
    ami_backhaul:{top:'Loss of backhaul between collectors and head-end', area:'AMI', trees:['ami_backhaul']},
    ami_data:{top:'Inaccurate meter data reaches billing', area:'AMI', trees:['meter_data_integrity']},
    di_app:{top:'Untrusted or faulty code executes on meters', area:'AMI 2.0', trees:['di_app']},
    field_local:{top:'Unauthorized or erroneous local meter change', area:'AMI 2.0', trees:['field_tool']},
    gm_derms:{top:'Unsafe or failed DER dispatch', area:'Grid modernization', trees:['derms_dispatch']},
    grid_scada:{top:'Loss of SCADA communications', area:'Grid modernization', trees:['scada_comms', 'ot']},
    grid_substation:{top:'Physical intrusion at a substation', area:'Grid modernization', trees:['grid_substation']},
    gm_dr:{top:'DR event fails to deliver the load reduction', area:'Grid modernization', trees:['dr_event']},
    dp_exfil:{top:'Sensitive data exfiltrated or exposed from the data platform', area:'Data platform', trees:['dp_exfil', 'pii']},
    dp_misconfig:{top:'Misconfigured storage or access exposes lake data', area:'Data platform', trees:['dp_misconfig']},
    dp_classification:{top:'Sensitive data held without classification or handling controls', area:'Data platform', trees:['dp_classification']},
    dp_insider:{top:'Insider or compromised account misuses platform access', area:'Data platform', trees:['dp_insider', 'priv']},
    dp_integrity:{top:'Corrupted or poisoned data drives wrong decisions', area:'Data platform', trees:['dp_integrity']},
    dp_ransomware:{top:'Ransomware or destruction takes the data platform offline', area:'Data platform', trees:['dp_ransomware', 'ransomware']},
    dp_privacy:{top:'Privacy or CEII regulatory violation from the data platform', area:'Data platform', trees:['dp_privacy']}
  };
  // Help tab text, shown on all three pages.
  const HELP = `
<h4>Standalone or end-to-end</h4>
<ul><li>The round button next to the page switch shows the mode. <b>Standalone</b> (gray): each page keeps its own document, as before, and links to the other pages only when you link them by hand. <b>End-to-end</b> (purple): the bowtie, its decision trees and the tabletop exercise belong to one <b>scenario</b>, and every page shows that scenario.</li>
<li>Each page shows one document at a time. A new tab opens every page blank; while you work, each page keeps its document in the tab (or, with <b>Keep work in this tab only</b> off, in the browser, and reopens it there). <b>New</b>, a template or starter, and <b>Open…</b> replace that page's document, and ask first (Cancel, Save first or Replace) when it has changes that are not saved to a file.</li>
<li>A file you open, or a scenario file, opens in <b>View</b> so nothing in it changes by accident (Table stays Table). Choose <b>Edit</b> to change it.</li>
<li>Moving to another page keeps <b>View</b> or <b>Edit</b>: the page switch, the scenario bar and the links between the pages (such as <b>Open in Bowtie</b>, <b>Open in Decision trees</b> and <b>Open tree</b>) open the next page in the one you were using. Each page keeps its own area (Diagram, Table, Plan or Present).</li>
<li>Switching modes never deletes anything. Standalone documents and scenarios are stored separately. The first time you turn end-to-end on, the bowtie open on the Bowtie page becomes your first scenario, with its trees and tabletop when they are about the same bowtie.</li></ul>
<h4>Working end to end</h4>
<ul><li><b>The bowtie is the entry point.</b> Start a scenario on the Bowtie page: <b>Scenario ▾ ▸ New scenario…</b>, <b>File ▸ New blank scenario</b> (a blank bowtie with empty trees and tabletop), a template, the guided builder, or opening a bowtie file. A bowtie about another top event asks whether to start a new scenario or replace this scenario's bowtie.</li>
<li>The purple bar under the header names the scenario and links the three pages in order: <b>1 Bowtie → 2 Decision trees → 3 Tabletop</b>, each with a short summary. A filled number means that page has content.</li>
<li><b>Decision trees</b> always link the scenario's bowtie. The first time you open them, they are built for you: the set's trees for an end-to-end set, otherwise the starter trees whose root is a threat or consequence in the bowtie, then a barrier starter tree for each barrier in the bowtie that has one, linked to that barrier.</li>
<li><b>Tabletop</b> always uses the scenario's bowtie and trees. The first time you open it, the exercise is built for you: the set's ready-made exercise, otherwise a draft with objectives, roles, modules, draft injects along the threat path, decision points from the trees and return-to-operations gates. Change the bowtie or trees and the exercise follows; the threat path, barrier play states and decision point links are kept by key.</li>
<li>Where the bowtie says systems are hosted (from the guided builder) shapes the exercise: a vendor-hosted system adds a vendor role, a vendor objective and a vendor assurance gate, and where the exercise has a hosting inject, a vendor inject (some exercises also add a decision on the vendor connection); a cloud-hosted one adds a cloud role and, where the exercise has one, a cloud tenant inject; on premises adds an on-premises inject where the exercise has one.</li>
<li><b>End-to-end sets</b> are marked in the Bowtie page's templates: cybersecurity, AMI, AMI 2.0, grid modernization and data platform scenarios, each with its bowtie, decision trees and a ready-made exercise. <b>Start end-to-end →</b> on a set card starts it as a new scenario; a set with systems to host opens the guided builder first, which says so and starts the scenario with <b>Create bowtie and start scenario</b>.</li></ul>
<h4>Scenarios</h4>
<ul><li>Switch scenarios with the list in the bar; all pages follow. With <b>Keep work in this tab only</b> off, other open tabs follow too; with it on, each tab keeps its own scenarios.</li>
<li><b>Scenario ▾</b> also has Rename, <b>Save scenario file…</b> (one <code>.scenario.json</code> file with all three documents), <b>Open scenario file…</b>, Delete and Switch to standalone. Each page's own File menu still saves just that page's document.</li>
<li>Scenarios live in this browser's storage. Save scenario files to keep or share them.</li></ul>
<h4>Which browser</h4>
<ul><li><b>Use Chrome or Edge.</b> Some features need them: saving straight back to the file you opened, <b>Save As…</b>, auto-save, and a connected templates folder. Other browsers, such as Firefox and Safari, download a copy each time you save instead.</li></ul>
<h4>Keeping your work in this tab only</h4>
<ul><li>Chrome and Edge give every page opened from disk one shared storage, so another HTML file you open in the same browser could read what Risk Studio keeps there. So by default (<b>File ▸ Keep work in this tab only</b>), Risk Studio keeps your diagrams, trees, exercises, scenarios, owners, custom apps and AI draft notes in this browser tab instead, where other tabs and pages can't read them. Display options (what each box shows, the theme) are saved with each document. If this browser already holds work from an earlier version, Risk Studio asks once whether to move it into the tab. To keep work in the browser's storage as before, turn the setting off in <b>File ▸ Settings…</b>.</li>
<li>The Bowtie, Decision trees and Tabletop pages still share your work while you move between them in that tab. A new tab starts empty, so stay in one tab, or save to a file and open it in the other tab. Your other settings stay in the browser: view choices, auto-save, and the Bowtie page's owners, custom applications and hosting choices. So owner names stay in this browser after the tab closes, until you use <b>Clear data from this browser…</b>.</li>
<li><b>When you close the tab, the work in it is gone</b> unless you saved it to a file (for scenarios, <b>Scenario ▾ ▸ Save scenario file…</b>). The page asks before the tab closes when a document has changes that aren't saved to a file. Turning the setting off moves the tab's work back into the browser's storage.</li>
<li>It is not encryption: anyone using your computer while the tab is open can see your work, and it does not protect against malware.</li></ul>
<h4>Settings</h4>
<ul><li><b>File ▸ Settings…</b> puts this page's display options (what each box shows, the theme), auto-save, <b>Keep work in this tab only</b> and <b>Clear data from this browser…</b> in one dialog. Changes apply at once and Undo takes them back. The same display options are also in the side panel's <b>Show</b> section when nothing is selected.</li>
<li><b>File ▸ About Risk Studio…</b> shows the version (semantic versioning, <code>MAJOR.MINOR.PATCH</code>) and its release date, the copyright, and links to the user guide, the source code and the license. Files you save also record the app version that wrote them (<code>appVersion</code>), next to their own format number. Older files without it still open.</li>
<li><b>Save settings to a file…</b> writes one file (<code>risk-studio.settings.json</code>) with your settings for all three pages: the display options of the bowtie and the decision trees, auto-save, the view each page remembers (Diagram, Table or Present, the side panel, open sections, table options), whether descriptions open on Edit or Preview, <b>Keep work in this tab only</b>, and the Bowtie page's lists: your owners, your custom applications and the hosting choices from the guided builder. It holds none of your documents.</li>
<li><b>Load settings from a file…</b>, on any page, says what the file will change and asks first, then reloads the page to apply it. Display options for another page are applied to the document open there the next time you open that page. Turning <b>Keep work in this tab only</b> on or off still asks its own question. When the file has owners, custom applications or hosting choices, choose <b>Add to my lists</b> (keeps yours and adds the file's; for the same application or system, the file's wins) or <b>Replace my lists</b> (uses only the file's, for each list the file has). Owners and applications used in the bowtie you have open stay either way. The lists take effect the next time the Bowtie page opens. A file that isn't a Risk Studio settings file, or is larger than 1 MB, is refused, and anything in it that isn't a known setting with an allowed value is ignored.</li></ul>
<h4>Opening files</h4>
<ul><li>Bowtie, decision trees and scenario files can be up to 8 MB, tabletop files up to 20 MB and settings files up to 1 MB. A larger file is refused with a message that gives its size, and the document on screen stays as it was.</li></ul>`;
  // A page opens blank when nothing is saved in this browser. localStorage riskstudio.start = 'sample' opens the samples
  // instead (the ransomware bowtie and tree, the MDMS exercise): the tests use it, and so can a demo browser.
  const sample = () => get('riskstudio.start') === 'sample';
  // Before New, a template, a starter or Open replaces the document on screen: if it has changes that are not saved to a
  // file, ask Cancel / Save first / Replace (the choice Ben made for the planner's Open in Bowtie). o: {what, name,
  // unsaved, save: async () => true when saved, go}. Nothing to lose (blank, just opened, just saved): go straight on.
  function guard(o){
    if (!o.unsaved || !cfg.openModal) { o.go(); return; }
    ask('Replace the open ' + o.what + '?',
      `<p>The ${e(o.what)} open now${o.name ? `, <b>${e(o.name)}</b>,` : ''} has changes that are not saved to a file.</p>` +
      `<p class="hint"><b>Replace</b> keeps it in Undo until you close the page, but nowhere else. <b>Save first</b> saves it to a file, then replaces it.</p>`,
      [{label:'Cancel'}, {label:'Save first', go:async () => { let ok = false; try { ok = await o.save(); } catch(err) {} if (ok) o.go(); else if (cfg.toast) cfg.toast('Not saved, so the open ' + o.what + ' was kept'); }},
       {label:'Replace', primary:true, go:o.go}]);
  }
  // Standalone pages open BLANK in every new browser tab. What an earlier session left in browser storage is not loaded:
  // the first page opened in a tab moves each page's draft to riskstudio.last.<kind> (a tab keeps reloading and moving
  // between pages normally; sessionStorage marks the tab). File ▸ Restore last session brings a draft back on request.
  // Opening a copy of the app from another folder or a fresh download therefore never shows old work (Chrome and Edge
  // share one storage for all file:// pages). End-to-end scenarios are chosen work and are left alone.
  const LAST = 'riskstudio.last.', TAB_KEY = 'riskstudio.tab';
  (function stashDrafts(){
    try { if (sessionStorage.getItem(TAB_KEY)) return; sessionStorage.setItem(TAB_KEY, '1'); } catch(err) { return; }
    if (isOn() || sample() || tabOnly()) return;  // tab-only storage: a new tab starts empty anyway
    for (const kind of Object.keys(LEGACY)) { const v = get(LEGACY[kind]); if (v && v !== '{}') put(LAST + kind, v); del(LEGACY[kind]); del(LEGACY[kind] + '.unsaved'); }
  })();
  const hasLast = () => !isOn() && !!get(LAST + cfg.page);
  function restoreLast(){
    const v = get(LAST + cfg.page); if (!v) return;
    if (put(LEGACY[cfg.page], v)) { del(LAST + cfg.page); markInternal(); location.reload(); } else if (cfg.toast) cfg.toast('Browser storage is full, so the last session could not be restored');
  }
  // File ▸ Clear data from this browser…: removes everything Risk Studio keeps in this browser (all three pages share it):
  // the open documents and their unsaved marks, scenarios, settings, custom apps and owners, imported templates and the
  // remembered templates folder. Keys are matched by Risk Studio's own prefixes, so other sites' data and other apps on the
  // same address are not touched. Files you saved are not touched. o: {what, name, unsaved, save: async () => true when saved}.
  const OWN_PREFIXES = ['bowtie-studio.', 'decision-trees.', 'tabletop.', 'riskstudio.', 'risk-studio.'];
  const OWN_DBS = ['bowtie-studio-templates', 'decision-trees-templates', 'tabletop-templates', 'risk-studio-templates'];
  const ownKeys = st => { const keys = []; try { for (let i = 0; i < st.length; i++) { const k = st.key(i); if (k && OWN_PREFIXES.some(p => k.startsWith(p))) keys.push(k); } } catch(err) {} return keys; };
  function clearAll(){
    for (const k of ownKeys(localStorage)) if (k !== STORE_KEY) { try { localStorage.removeItem(k); } catch(err) {} }  // the tab-only switch stays as chosen
    try { sessionStorage.clear(); } catch(err) {}
    OWN_DBS.forEach(n => { try { indexedDB.deleteDatabase(n); } catch(err) {} });
  }
  function clearData(o){
    o = o || {};
    const done = () => { clearAll(); markInternal(); location.href = location.pathname + location.search; };
    if (!cfg.openModal) { done(); return; }
    const btns = [{label:'Cancel'}];
    if (o.unsaved) btns.push({label:'Save first', go:async () => { let ok = false; try { ok = await o.save(); } catch(err) {} if (ok) done(); else if (cfg.toast) cfg.toast('Not saved, so nothing was cleared'); }});
    btns.push({label:'Clear data', primary:true, go:done});
    ask('Clear Risk Studio data from this browser?',
      '<p>This removes everything Risk Studio keeps in this browser, on every page (Bowtie, Decision trees and Tabletop):</p>' +
      '<ul><li>the diagram, trees and exercise you have open, and your scenarios</li><li>settings, custom applications, owners, and imported templates</li></ul>' +
      (o.unsaved ? `<p><b>${o.name ? e(o.name) : 'The open ' + e(o.what || 'document')} has changes that are not saved to a file</b>, and they will be lost.</p>` : '') +
      '<p class="hint">Files you saved or downloaded are not touched. Other sites and apps in this browser are not touched. The page reloads blank afterward.</p>', btns);
  }
  // Turn tab-only storage on or off. Everything Risk Studio keeps (apart from display settings) moves with it: on, from
  // localStorage into this tab, where it is no longer readable by other tabs or pages; off, from this tab back to localStorage.
  const SESSION_ONLY = [TAB_KEY, SEEN, RETRY, PROBE, ASKED, CARRY, 'riskstudio.justOn', 'risk-studio.dlNote'];  // always kept per tab: never moved to localStorage
  function setTabOnly(on){
    on = !!on; if (on === tabOnly()) { try { if (localStorage.getItem(STORE_KEY) == null) localStorage.setItem(STORE_KEY, on ? 'tab' : 'browser'); } catch(err) {} return true; }
    const from = on ? localStorage : sessionStorage, to = on ? sessionStorage : localStorage, moved = [];
    for (const k of ownKeys(from)) {
      if (LOCAL_ONLY.test(k) || SESSION_ONLY.includes(k)) continue;
      let v = null; try { v = from.getItem(k); } catch(err) {}
      if (v == null) continue;
      try { to.setItem(k, v); moved.push(k); }
      catch(err) { for (const m of moved) { try { to.removeItem(m); } catch(e2) {} } if (cfg.toast) cfg.toast('There is not enough room to move your work, so nothing was changed'); return false; }
    }
    try { localStorage.setItem(STORE_KEY, on ? 'tab' : 'browser'); } catch(err) { return false; }
    for (const k of moved) { try { from.removeItem(k); } catch(err) {} }
    return true;
  }
  function chooseTabOnly(want, after){
    const box = document.getElementById('fTabOnly');
    const done = () => { if (box) box.checked = tabOnly(); };
    const then = () => { done(); if (after) after(); };
    if (!cfg.openModal) { setTabOnly(want); done(); return; }
    if (want) ask('Keep your work in this tab only?',
      `<p>Risk Studio will keep your diagrams, trees, exercises, scenarios, owners and custom apps in <b>this browser tab only</b>, instead of storage that every page opened from disk can read.</p>` +
      `<ul><li>The Bowtie, Decision trees and Tabletop pages still share your work while you move between them in this tab.</li><li>Other tabs, and other pages you open, can't read it.</li><li><b>When you close the tab, your work is gone</b> unless you saved it to a file. The page asks first when there are changes that aren't saved to a file.</li></ul>` +
      `<p class="hint">What this browser holds now moves into this tab. Display settings stay as they are.</p>`,
      [{label:'Cancel', go:then}, {label:'Keep in this tab only', primary:true, go:() => { if (setTabOnly(true) && cfg.toast) cfg.toast('Your work now stays in this tab only. Save to a file before you close it.'); then(); }}]);
    else ask('Keep your work in the browser again?',
      `<p>Your work in this tab moves back into the browser's storage, where it stays after you close the tab. Other pages opened from disk can read it there.</p>`,
      [{label:'Cancel', go:then}, {label:'Keep in the browser', primary:true, go:() => { if (setTabOnly(false) && cfg.toast) cfg.toast('Your work is kept in the browser again'); then(); }}]);
    done();
  }
  // Settings file (File ▸ Settings… ▸ Save settings to a file / Load settings from a file): one JSON file for all three
  // pages with the display options of the open bowtie and trees, auto-save, the view choices each page remembers (panel,
  // area, sections, table options, tabletop step), the description tab, Keep work in this tab only, and the Bowtie page's
  // lists: owners, custom applications and the hosting choices from the guided builder. Documents never go in it. A loaded
  // file is untrusted: it is capped at 1 MB, only the fields listed here are read, each value is checked, and anything else
  // is ignored. The lists are applied by the Bowtie page itself when it next opens (takeLists()), with its own checks.
  const SETTINGS_FORMAT = 'risk-studio-settings', SETTINGS_VERSION = 1;
  const isBool = v => typeof v === 'boolean', isObj = v => !!v && typeof v === 'object' && !Array.isArray(v);
  const has = (o, k) => Object.prototype.hasOwnProperty.call(o, k);
  const oneOf = (...a) => v => a.includes(v);
  const boolMap = v => isObj(v) && Object.keys(v).length <= 100 && Object.entries(v).every(([k, x]) => /^[A-Za-z0-9_-]{1,60}$/.test(k) && isBool(x));
  const asStr = [v => v, s => s], asBool = [v => v ? '1' : '0', s => s === '1' ? true : s === '0' ? false : undefined];
  const asJson = [v => JSON.stringify(v), s => { try { return JSON.parse(s); } catch(err) { return undefined; } }];
  const panel = p => [p + '.panel', oneOf('open', 'collapsed'), asStr], autoSave = p => [p + '.autosave', isBool, asBool];
  // name in the file: [storage key, check, [to stored text, from stored text]]
  const PREFS = {
    bowtie:{autoSave:autoSave('bowtie-studio'), panel:panel('bowtie-studio'), area:['bowtie-studio.mode', oneOf('edit', 'view', 'table', 'tview'), asStr],
      sections:['bowtie-studio.sections', boolMap, asJson],
      table:['bowtie-studio.table', v => isObj(v) && Object.keys(v).length === 3 && oneOf('L', 'R')(v.side) && isBool(v.esc) && isBool(v.xlDesc), asJson]},
    trees:{autoSave:autoSave('decision-trees'), panel:panel('decision-trees'), area:['decision-trees.mode', oneOf('edit', 'view', 'table', 'tview'), asStr],
      sections:['decision-trees.sections', boolMap, asJson], tableScope:['decision-trees.tableScope', oneOf('tree', 'all'), asStr],
      excelDescriptions:['decision-trees.xlDesc', isBool, asBool]},
    tabletop:{autoSave:autoSave('tabletop'), panel:panel('tabletop'), area:['tabletop.mode', v => typeof v === 'string' && /^(plan|table|present):(edit|view)$/.test(v), asStr],
      step:['tabletop.step', v => typeof v === 'string' && /^[A-Za-z0-9_-]{1,40}$/.test(v), asStr]},
    general:{descriptionTab:['risk-studio.mdTab', oneOf('edit', 'preview'), asStr]}
  };
  const DISPLAY = {bowtie:['showDesc', 'showType', 'showOwner', 'showRef', 'showStatus', 'legend', 'showHosting', 'showCodes', 'showApps', 'showCats'],
    trees:['showBadges', 'showDesc', 'legend']};
  function cleanDisplay(kind, s){
    const o = {}; if (!isObj(s)) return o;
    for (const k of DISPLAY[kind]) if (has(s, k) && isBool(s[k])) o[k] = s[k];
    if (has(s, 'theme') && typeof s.theme === 'string' && /^[a-z][a-z0-9-]{0,30}$/.test(s.theme)) o.theme = s.theme;  // each page keeps only its own themes
    return o;
  }
  // The Bowtie page's lists. Checked here (shape, sizes, patterns) and again by the page with its own rules when it applies them.
  const LISTS = {owners:'bowtie-studio.owners', customApps:'bowtie-studio.apps', hosting:'bowtie-studio.hosting'};
  const PENDING_LISTS = 'bowtie-studio.pendingLists';
  const cleanLine = (v, n) => String(v).replace(/[\u0000-\u001f\u007f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n);
  const LIST_CHECK = {
    owners:v => { if (!Array.isArray(v)) return undefined; const out = [], seen = new Set();
      for (const x of v.slice(0, 500)) { if (typeof x !== 'string') continue; const o = cleanLine(x, 80), k = o.toLowerCase(); if (o && !seen.has(k)) { seen.add(k); out.push(o); } }
      return out; },
    customApps:v => { if (!Array.isArray(v)) return undefined; const out = [], ids = new Set();
      for (const a of v.slice(0, 200)) { if (!isObj(a) || typeof a.code !== 'string') continue;
        const code = a.code.replace(/[^A-Za-z0-9&/+ ._-]/g, '').trim().slice(0, 8); if (!code) continue;
        const app = {code, name:typeof a.name === 'string' ? cleanLine(a.name, 80) || code : code};
        if (typeof a.id === 'string' && /^x_[a-z0-9_-]{1,40}$/.test(a.id)) { if (ids.has(a.id)) continue; ids.add(a.id); app.id = a.id; }
        if (typeof a.c === 'string' && /^#[0-9a-fA-F]{6}$/.test(a.c)) app.c = a.c.toLowerCase();
        out.push(app); }
      return out; },
    hosting:v => { if (!isObj(v)) return undefined; const out = {};
      for (const [k, x] of Object.entries(v).slice(0, 100)) if (/^[a-z][a-z0-9_]{0,40}$/.test(k) && typeof x === 'string' && /^[a-z][a-z0-9_]{0,30}$/.test(x)) out[k] = x;
      return out; }
  };
  function cleanLists(src){
    const out = {}; if (!isObj(src)) return out;
    for (const [name, check] of Object.entries(LIST_CHECK)) if (has(src, name)) { const v = check(src[name]); if (v !== undefined) out[name] = v; }
    return out;
  }
  // Lists a settings file left for the Bowtie page: {mode:'add'|'replace', owners?, customApps?, hosting?}, or null.
  function takeLists(){
    if (reloading) return null;
    const t = get(PENDING_LISTS); if (t == null) return null; del(PENDING_LISTS);
    let v = null; try { v = JSON.parse(t); } catch(err) {}
    const l = cleanLists(v); if (!Object.keys(l).length) return null;
    l.mode = isObj(v) && v.mode === 'replace' ? 'replace' : 'add';
    return l;
  }
  // o.display, on the Bowtie and Decision trees pages: {get() → the open document's display options, apply(options)}.
  function settingsData(o){
    const out = {format:SETTINGS_FORMAT, version:SETTINGS_VERSION, appVersion:VERSION, saved:new Date().toISOString(), general:{keepInTab:tabOnly()}};
    for (const [group, fields] of Object.entries(PREFS)) {
      const g = out[group] = out[group] || {};
      for (const [name, [k, ok, [, from]]] of Object.entries(fields)) { const t = get(k); if (t == null) continue; const v = from(t); if (v !== undefined && ok(v)) g[name] = v; }
    }
    for (const kind of Object.keys(DISPLAY)) {
      let s = null;
      if (kind === cfg.page && o && o.display) s = o.display.get();
      else { try { s = JSON.parse(get(PENDING + kind)); } catch(err) {}   // loaded from a file, not yet applied on that page
        if (!s) try { const d = JSON.parse(get(key(kind))); s = d && d.settings; } catch(err) {} }
      const d = cleanDisplay(kind, s); if (Object.keys(d).length) out[kind].display = d;
    }
    const stored = {}; for (const [name, k] of Object.entries(LISTS)) { try { const v = JSON.parse(get(k)); if (v != null) stored[name] = v; } catch(err) {} }
    Object.assign(out.bowtie, cleanLists(stored));   // lists never saved in this browser are left out (the page's defaults)
    return out;
  }
  // Check a loaded settings file. Returns {msg} when it can't be used, else what to apply.
  function readSettings(v){
    if (!isObj(v) || v.format !== SETTINGS_FORMAT) return {msg:'That is not a Risk Studio settings file'};
    if (v.version !== SETTINGS_VERSION) return {msg:'That settings file is from another version of Risk Studio'};
    const prefs = [], display = {}, groups = new Set(); let keepInTab;
    for (const [group, fields] of Object.entries(PREFS)) {
      const g = v[group]; if (!isObj(g)) continue;
      for (const [name, [k, ok, [to]]] of Object.entries(fields)) if (has(g, name) && ok(g[name])) { prefs.push([k, to(g[name])]); groups.add(group); }
    }
    for (const kind of Object.keys(DISPLAY)) if (isObj(v[kind])) { const d = cleanDisplay(kind, v[kind].display); if (Object.keys(d).length) display[kind] = d; }
    if (isObj(v.general) && isBool(v.general.keepInTab)) keepInTab = v.general.keepInTab;
    const lists = cleanLists(v.bowtie);
    if (!prefs.length && !Object.keys(display).length && keepInTab === undefined && !Object.keys(lists).length) return {msg:'That settings file has no settings Risk Studio can use'};
    return {prefs, display, keepInTab, groups, lists};
  }
  function applySettings(r, o, mode){
    for (const [k, t] of r.prefs) put(k, t);
    if (Object.keys(r.lists).length) put(PENDING_LISTS, JSON.stringify(Object.assign({mode:mode === 'replace' ? 'replace' : 'add'}, r.lists)));
    for (const [kind, d] of Object.entries(r.display)) {
      if (kind === cfg.page && o && o.display) o.display.apply(d);
      else put(PENDING + kind, JSON.stringify(d));   // the other page applies it to its open document when it next opens
    }
    const finish = () => { if (cfg.toast) cfg.toast('Settings loaded'); reload(); };
    if (r.keepInTab !== undefined && r.keepInTab !== tabOnly()) chooseTabOnly(r.keepInTab, finish); else finish();
  }
  // Display options a settings file loaded on another page left for this one: the page calls this as it opens, applies
  // them to its document, and they are gone. Checked again here, since anything in storage may have been changed.
  const PENDING = 'riskstudio.display.';
  function takeDisplay(kind){
    if (reloading || !DISPLAY[kind]) return null;
    const t = get(PENDING + kind); if (t == null) return null; del(PENDING + kind);
    let v = null; try { v = JSON.parse(t); } catch(err) {}
    const d = cleanDisplay(kind, v); return Object.keys(d).length ? d : null;
  }
  function saveSettingsFile(o){
    return writeJson(JSON.stringify(settingsData(o), null, 1), 'risk-studio.settings.json', 'Risk Studio settings', 'Saved your settings to ');
  }
  function loadSettingsFile(o){
    const inp = document.createElement('input'); inp.type = 'file'; inp.accept = '.json,application/json';
    inp.onchange = () => {
      const f = inp.files && inp.files[0]; if (!f) return;
      const big = tooLarge(f, 'settings'); if (big) { if (cfg.toast) cfg.toast(big); return; }
      f.text().then(t => {
        let v = null; try { v = JSON.parse(t); } catch(err) {}
        const r = readSettings(v); if (r.msg) { if (cfg.toast) cfg.toast(r.msg); return; }
        const names = {bowtie:'Bowtie', trees:'Decision trees', tabletop:'Tabletop'};
        const pages = Object.keys(names).filter(k => r.groups.has(k)).map(k => names[k]);
        const items = [];
        if (Object.keys(r.display).length) items.push(`Display options for the ${Object.keys(r.display).map(k => k === 'bowtie' ? 'bowtie' : 'decision trees').join(' and ')}`);
        if (pages.length) items.push(`Auto-save and the view choices remembered on the ${pages.join(', ')} page${pages.length > 1 ? 's' : ''}`);
        if (r.groups.has('general')) items.push('Whether descriptions open on Edit or Preview');
        if (r.keepInTab !== undefined && r.keepInTab !== tabOnly()) items.push(`Keep work in this tab only: <b>${r.keepInTab ? 'on' : 'off'}</b> (you'll be asked to confirm)`);
        const L = r.lists, n = (c, one, many) => c + ' ' + (c === 1 ? one : many);
        const lists = [L.owners && n(L.owners.length, 'owner', 'owners'), L.customApps && n(L.customApps.length, 'custom application', 'custom applications'),
          L.hosting && `hosting choices for ${n(Object.keys(L.hosting).length, 'system', 'systems')}`].filter(Boolean);
        if (lists.length) items.push(`Bowtie lists: ${lists.join(', ')}`);
        ask('Load these settings?', `<p>From <b>${e(f.name)}</b>:</p><ul>${items.map(x => '<li>' + x + '</li>').join('')}</ul>` +
          (lists.length ? `<p><b>Add to my lists</b> keeps your owners, custom applications and hosting choices and adds the file's (for the same application or system, the file's wins). <b>Replace my lists</b> uses only the file's for each list it has; owners and applications used in the open bowtie stay.</p>` : '') +
          `<p class="hint">The page reloads to apply them. Your documents aren't changed apart from their display options. If you opened a file with File ▸ Open, open it again afterwards to keep saving to it.</p>`,
          lists.length ? [{label:'Cancel'}, {label:'Replace my lists', go:() => applySettings(r, o, 'replace')}, {label:'Add to my lists', primary:true, go:() => applySettings(r, o, 'add')}]
            : [{label:'Cancel'}, {label:'Load settings', primary:true, go:() => applySettings(r, o)}]);
      });
    };
    inp.click();
  }
  // File ▸ Settings…: one dialog on every page. o.show is the page's own display options (form fields with data-bind;
  // the Tabletop page has none) and o.onShow(el) applies a change to one of them. Saving and privacy mirror the File menu.
  function openSettings(o){
    o = o || {};
    if (!cfg.openModal) return;
    const auto = document.getElementById('fAuto'), clear = document.getElementById('bClearData');
    cfg.openModal('Settings',
      (o.show ? `<h4 class="sethead">Show</h4><div class="setgrp" id="setShow">${o.show}</div>` : '') +
      `<h4 class="sethead">Saving and privacy</h4><div class="setgrp">` +
      (auto ? `<label class="check"><input type="checkbox" id="setAuto"${auto.checked ? ' checked' : ''}${auto.disabled ? ' disabled' : ''}> Auto-save every 5 minutes to the open file</label>` +
        `<div class="hint">${auto.disabled ? 'Auto-save needs Chrome or Edge, which can write to the file directly.' : 'Saves changes to the file you opened or saved.'}</div>` : '') +
      `<label class="check"><input type="checkbox" id="setTab"${tabOnly() ? ' checked' : ''}> Keep work in this tab only</label>` +
      `<div class="hint">Other tabs, and other pages you open from disk, can't read your work. It is gone when the tab closes unless you saved it to a file.</div></div>` +
      `<h4 class="sethead">Settings file</h4><div class="setgrp"><div class="setbtns"><button id="setSaveFile">Save settings to a file…</button> <button id="setLoadFile">Load settings from a file…</button></div>` +
      `<div class="hint setfilehint">Display options, auto-save, view choices, Keep work in this tab only, and your owners, custom applications and hosting choices, for all three pages. Your documents are not included.</div></div>` +
      (clear ? `<h4 class="sethead">Data in this browser</h4><div class="setgrp"><button id="setClear">Clear data from this browser…</button></div>` : ''),
      '<button class="primary" id="setDone">Done</button>');
    const body = document.getElementById('mBody');
    const show = document.getElementById('setShow');
    if (show && o.onShow) { show.addEventListener('change', ev => { if (ev.target.dataset && ev.target.dataset.bind) o.onShow(ev.target); }); }
    const sa = document.getElementById('setAuto');
    if (sa && auto) sa.addEventListener('change', () => { auto.checked = sa.checked; auto.dispatchEvent(new Event('change', {bubbles:true})); });
    const st = document.getElementById('setTab');
    if (st) st.addEventListener('change', () => chooseTabOnly(st.checked, () => openSettings(o)));
    const sc = document.getElementById('setClear');
    if (sc && clear) sc.addEventListener('click', () => { if (cfg.closeModal) cfg.closeModal(); clear.click(); });
    const sf = document.getElementById('setSaveFile'), lf = document.getElementById('setLoadFile');
    if (sf) sf.addEventListener('click', () => saveSettingsFile(o));
    if (lf) lf.addEventListener('click', () => { if (cfg.closeModal) cfg.closeModal(); loadSettingsFile(o); });
    const done = document.getElementById('setDone');
    if (done) done.addEventListener('click', () => { if (cfg.closeModal) cfg.closeModal(); });
    if (body) body.scrollTop = 0;
  }
  // File ▸ About Risk Studio…: version, copyright, and links to the user guide (the repository's wiki), the repository and its license file.
  const fmtDate = d => { const m = /^(\d{4})-(\d\d)-(\d\d)$/.exec(d); const M = ['January','February','March','April','May','June','July','August','September','October','November','December'];
    return m ? M[+m[2] - 1] + ' ' + (+m[3]) + ', ' + m[1] : d; };
  function openAbout(){
    if (!cfg.openModal) return;
    const link = (u, t) => `<a href="${u}" target="_blank" rel="noopener noreferrer">${t}</a>`;
    cfg.openModal('About Risk Studio',
      `<p><b>Risk Studio</b> version <b id="aboutVer">${e(VERSION)}</b>, released <span id="aboutDate">${e(fmtDate(RELEASE_DATE))}</span></p>` +
      `<p>Bowtie diagrams, decision trees and tabletop exercise plans that run locally in your browser.</p>` +
      `<p id="aboutCopy">Copyright 2026 Ben Kociubinski</p>` +
      `<ul><li>${link(GUIDE_URL, 'User guide')} (the repository's wiki)</li><li>Source code: ${link(REPO_URL, 'github.com/kociubi/risk-studio')}</li><li>${link(LICENSE_URL, 'License')} (the LICENSE file in the repository)</li></ul>`,
      '<button class="primary" id="aboutDone">Close</button>');
    const d = document.getElementById('aboutDone');
    if (d) { d.addEventListener('click', () => { if (cfg.closeModal) cfg.closeModal(); }); d.focus(); }
  }
  // A browser that already holds Risk Studio work from before tab-only storage became the default: ask once per tab
  // whether to move that work into this tab, until the person decides. Ask me later keeps using the browser's storage.
  function askToMove(){
    if (!pending || !cfg.openModal || tabOnly()) return;
    try { if (localStorage.getItem(STORE_KEY) != null || sessionStorage.getItem(ASKED)) return; sessionStorage.setItem(ASKED, '1'); } catch(err) { return; }
    const box = document.getElementById('fTabOnly');
    ask('Keep your work in this tab only?',
      `<p>Risk Studio now keeps your work in <b>the browser tab you are using</b>, where other tabs, and other pages you open from disk, can't read it. This browser still holds work from before, in storage that those pages can read.</p>` +
      `<ul><li><b>Move it into this tab</b>: it stays while this tab is open, and the pages still share it here. <b>When you close the tab, it is gone</b> unless you saved it to a file, so save your documents (and scenarios, with Scenario ▾ ▸ Save scenario file…) before you close it.</li>` +
      `<li><b>Keep using the browser's storage</b>: nothing changes. You can switch any time in <b>File ▸ Settings…</b>.</li></ul>`,
      [{label:'Ask me later'}, {label:"Keep using the browser's storage", go:() => { setTabOnly(false); if (box) box.checked = false; }},
       {label:'Move it into this tab', primary:true, go:() => { if (setTabOnly(true) && cfg.toast) cfg.toast('Your work now stays in this tab only. Save to a file before you close it.'); if (box) box.checked = tabOnly(); }}]);
  }
  // With tab-only storage, closing the tab loses work. Ask first when a document has changes not saved to a file, but not
  // when moving between the Risk Studio pages in this tab.
  let internal = 0;
  // markInternal() runs just before every move to another Risk Studio page (the page switch, the scenario bar and every
  // link between the pages; also before a reload). It leaves this page's View or Edit choice in the tab for a few
  // seconds, and the next page opens in the same one (takeEdit()), keeping its own area (Diagram, Table, Plan or
  // Present). So reading in View stays in View, and editing stays in Edit, as you follow a link. A page opened any other
  // way (typed, a bookmark, a new tab, a reload) uses its own last choice.
  const markInternal = () => {
    internal = Date.now();
    if (!cfg.page || typeof cfg.editing !== 'function') return;
    try { sessionStorage.setItem(CARRY, JSON.stringify({from:cfg.page, edit:!!cfg.editing(), at:Date.now()})); } catch(err) {}
  };
  // On a page's first run: true (Edit) or false (View) when the person just came from another Risk Studio page, else null.
  // Read once; a page about to reload for its storage check leaves it for the reload. Nothing else is read from it.
  function takeEdit(page){
    if (reloading) return null;
    let c = null; try { const raw = sessionStorage.getItem(CARRY); sessionStorage.removeItem(CARRY); c = JSON.parse(raw); } catch(err) { return null; }
    if (!isObj(c) || typeof c.edit !== 'boolean' || typeof c.at !== 'number' || !own(PAGES, c.from) || c.from === page) return null;
    const age = Date.now() - c.at;
    return age >= 0 && age < 30000 ? c.edit : null;
  }
  const unsavedAnywhere = () => KINDS.some(k => get(key(k) + '.unsaved') === '1');
  // The set a scenario's bowtie belongs to: the set with the same top event (this also covers scenarios adopted from
  // standalone mode, a bowtie replaced by another set's, and scenario files), else the set it was started from.
  function setOf(bowtie){
    const top = String((bowtie && bowtie.topEvent && (bowtie.topEvent.label || bowtie.topEvent)) || '').trim().toLowerCase();
    for (const [id, s] of Object.entries(SETS)) if (top && s.top.toLowerCase() === top) return id;
    const w = active(); return w && own(SETS, w.seed) ? w.seed : '';
  }
  return {VERSION, RELEASE_DATE, REPO_URL, LICENSE_URL, GUIDE_URL, openAbout, tooLarge, MAX_OPEN, openSettings, settingsData, readSettings, saveSettingsFile, loadSettingsFile, takeDisplay, takeLists, reloading, store, tabOnly, setTabOnly, markInternal, takeEdit, HELP, setOf, sample, guard, clearData, hasLast, restoreLast, markOn, init, adoptCurrent, edited, isOn, active, key, read, save, create, switchTo, turnOn, turnOff, bundle, isBundle, importBundle, viewAll, saveFile, openFile, renderBar, chooseMode, list:() => readList().list, remove, rename, SETS, LEGACY, PAGES};
})();
