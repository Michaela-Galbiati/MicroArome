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
