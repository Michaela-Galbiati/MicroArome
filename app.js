"use strict";
const ids = ["ambientes","alimentos","fragrancias"];
const key = "microarome-concept-session";
const lenses = ["all","scope","evidence","impact"];
function readState() {
  try {
    const saved = JSON.parse(sessionStorage.getItem(key) || "{}");
    return { selected: new Set(Array.isArray(saved.selected) ? saved.selected.filter(id => ids.includes(id)) : ids), lens: lenses.includes(saved.lens) ? saved.lens : "all" };
  } catch { return {selected: new Set(ids), lens: "all"}; }
}
let state = readState();
function save() {
  try { sessionStorage.setItem(key,JSON.stringify({selected:[...state.selected],lens:state.lens})); } catch { /* local state remains usable */ }
}
const view = document.querySelector("[data-view]")?.dataset.view;
const checks = [...document.querySelectorAll("[data-select]")];
const cards = [...document.querySelectorAll(".context-card[data-id]")];
const category = document.querySelector("#category");
const lens = document.querySelector("#lens");
const result = document.querySelector("#result");
const empty = document.querySelector("#empty");
function render() {
  let count=0;
  for (const input of checks) {input.checked=state.selected.has(input.dataset.select);input.closest("label").hidden=false;}
  for (const card of cards) {
    const show = view === "compare" ? state.selected.has(card.dataset.id) : view === "catalog" && category ? category.value === "all" || card.dataset.category === category.value : true;
    card.hidden=!show;
    if (show) count++;
  }
  if (result) result.textContent=count===0?"Nenhum contexto disponível.":count===1?"1 contexto disponível.":`${count} contextos disponíveis.`;
  if (empty) empty.hidden=count!==0;
  if (lens) {lens.value=state.lens;document.querySelectorAll("[data-lens]").forEach(item=>{item.hidden=state.lens!=="all"&&item.dataset.lens!==state.lens;});}
}
checks.forEach(input => input.addEventListener("change", () => {
  if (input.checked) state.selected.add(input.dataset.select); else state.selected.delete(input.dataset.select);
  save(); render();
}));
if (category) {category.addEventListener("change",render);document.querySelector(".controls").hidden=false;}
if (lens) {
  lens.addEventListener("change",()=>{state.lens=lens.value;save();render();});
  document.querySelector("#reset").addEventListener("click",()=>{state={selected:new Set(ids),lens:"all"};save();render();});
  document.querySelector(".compare-panel").hidden=false;
}
window.addEventListener("pageshow",()=>{state=readState();render();});
render();

;window.__mgMenuOptions={"bg": "#16274d", "fg": "#eef5ff", "accent": "#84b7f8", "title": "MicroArome"};
;(()=>{
  if(window.__mgMenuInstalled)return;window.__mgMenuInstalled=true;
  const opts=window.__mgMenuOptions||{}, mobile=matchMedia('(max-width:800px)');
  let original=null,trigger=null,layer=null,scrollBefore='',open=false;
  const label='Menu', cleanName=n=>(n.innerText||n.textContent||'').trim().replace(/\s+/g,' ');
  const init=()=>{
    const nav=document.querySelector('header nav[aria-label], .sidebar nav[aria-label]');
    if(!nav||!nav.querySelector('a[href]')){if(open)close(false);return}
    if(nav===original&&trigger?.isConnected)return;
    if(open)close(false);
    trigger?.remove();original=nav;
    nav.setAttribute('data-mg-menu-source','');document.documentElement.setAttribute('data-mg-menu-ready','');
    const sidebar=!!nav.closest('.sidebar');document.documentElement.classList.toggle('mg-sidebar-menu',sidebar);
    trigger=document.createElement('button');trigger.className='mg-menu-open';trigger.type='button';trigger.setAttribute('aria-expanded','false');trigger.setAttribute('aria-controls','mg-menu-layer');trigger.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg><span>Menu</span>';
    if(sidebar){const old=document.querySelector('header .mobile-toggle');if(old)old.after(trigger);else document.querySelector('header')?.append(trigger)}
    else nav.before(trigger);
    trigger.addEventListener('click',show);
  };
  function ensure(){
    if(layer)return;
    layer=document.createElement('dialog');layer.className='mg-menu-layer';layer.id='mg-menu-layer';layer.setAttribute('aria-labelledby','mg-menu-title');
    layer.style.setProperty('--mg-nav-bg',opts.bg||'#fefcf9');layer.style.setProperty('--mg-nav-fg',opts.fg||'#18253b');layer.style.setProperty('--mg-nav-accent',opts.accent||'#6ea4ec');
    layer.innerHTML='<div class="mg-menu-head"><strong class="mg-menu-title" id="mg-menu-title"></strong><button type="button" class="mg-menu-close" aria-label="Fechar menu">×</button></div><div class="mg-menu-links"></div>';
    layer.querySelector('.mg-menu-title').textContent=opts.title||label;
    layer.querySelector('.mg-menu-close').addEventListener('click',()=>close(true));
    layer.addEventListener('cancel',e=>{e.preventDefault();close(true)});
    layer.addEventListener('click',e=>{if(e.target===layer){const r=layer.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)close(true)}});
    layer.addEventListener('keydown',e=>{if(e.key!=='Tab')return;const all=[...layer.querySelectorAll('button,a[href]')];if(!all.length)return;if(e.shiftKey&&document.activeElement===all[0]){e.preventDefault();all.at(-1).focus()}else if(!e.shiftKey&&document.activeElement===all.at(-1)){e.preventDefault();all[0].focus()}});
    document.body.append(layer);
  }
  function show(){if(open||!mobile.matches||!original?.isConnected)return;
    ensure();const list=layer.querySelector('.mg-menu-links');list.replaceChildren();
    const entries=[...original.querySelectorAll('a[href]')];
    if(original.closest('.sidebar'))entries.push(...original.closest('.sidebar').querySelectorAll('.side-bottom button'));
    for(const item of entries){const kind=item.matches('a')?'a':'button';const link=document.createElement(kind);if(kind==='a')link.href=item.href;else link.type='button';
      link.textContent=cleanName(item)||item.getAttribute('aria-label')||'Opção';if(item.getAttribute('aria-current'))link.setAttribute('aria-current',item.getAttribute('aria-current'));
      link.addEventListener('click',e=>{if(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;e.preventDefault();close(false);item.click()});list.append(link)}
    if(typeof layer.showModal!=='function')return;
    open=true;scrollBefore=document.documentElement.style.overflow;document.documentElement.classList.add('mg-menu-scroll');trigger.setAttribute('aria-expanded','true');layer.showModal();layer.querySelector('.mg-menu-close').focus();
  }
  function close(restore=true){if(!open)return;open=false;layer?.close();document.documentElement.classList.remove('mg-menu-scroll');document.documentElement.style.overflow=scrollBefore;trigger?.setAttribute('aria-expanded','false');if(restore&&trigger?.isConnected&&mobile.matches)trigger.focus({preventScroll:true})}
  mobile.addEventListener('change',()=>close(false));window.addEventListener('hashchange',()=>close(false));window.addEventListener('popstate',()=>close(false));
  const run=()=>{init();new MutationObserver(init).observe(document.body,{childList:true,subtree:true})};if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',run,{once:true});else run();
})()

