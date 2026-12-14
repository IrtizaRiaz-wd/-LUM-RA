(function(L){document.addEventListener("DOMContentLoaded",()=>{
const g=document.getElementById("wish-grid");if(!g)return;const e=document.getElementById("wish-empty");
const draw=()=>{const l=L.wishlist.items().map(L.byId).filter(Boolean);L.render("#wish-grid",l);e.hidden=!!l.length};
document.addEventListener("click",ev=>{if(ev.target.closest("[data-wish]"))setTimeout(draw,0)});draw()})})(window.LUMERA);
