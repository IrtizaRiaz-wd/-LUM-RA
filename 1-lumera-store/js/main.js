(function(L){
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
L.updateCounts=()=>{document.querySelectorAll("[data-cart-count]").forEach(e=>{const n=L.cart.count();e.textContent=n;e.hidden=!n});
document.querySelectorAll("[data-wish-count]").forEach(e=>{const n=L.wishlist.count();e.textContent=n;e.hidden=!n})};
L.card=p=>`<article class="p-card"><a class="p-img" href="product.html?id=${p.id}"><img src="${L.img(p)}" alt="${esc(p.name)} by LUMÉRA" width="480" height="480" loading="lazy">${p.old?'<span class="tag">Sale</span>':p.isNew?'<span class="tag">New</span>':""}</a>
<div class="p-body"><p class="p-cat">${esc(p.cat)}</p><h3 class="p-name"><a href="product.html?id=${p.id}">${esc(p.name)}</a></h3>
<p class="p-price">${L.money(p.price)}${p.old?` <s>${L.money(p.old)}</s>`:""}</p>
<div class="p-actions"><button class="btn btn-sm btn-olive" data-add="${p.id}">Add to bag</button>
<button class="icon-btn" data-wish="${p.id}" aria-pressed="${L.wishlist.has(p.id)}" aria-label="Save ${esc(p.name)} to wishlist"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/></svg></button></div></div></article>`;
L.render=(sel,list)=>{const e=document.querySelector(sel);if(e)e.innerHTML=list.map(L.card).join("")};
document.addEventListener("click",e=>{
const a=e.target.closest("[data-add]");if(a){L.cart.add(a.dataset.add);const t=a.textContent;a.textContent="Added";setTimeout(()=>a.textContent=t,1200)}
const w=e.target.closest("[data-wish]");if(w){w.setAttribute("aria-pressed",L.wishlist.toggle(w.dataset.wish))}
const m=e.target.closest("[data-menu]");if(m){const o=document.body.classList.toggle("nav-open");m.setAttribute("aria-expanded",o)}});
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&document.body.classList.contains("nav-open")){document.body.classList.remove("nav-open");document.querySelector("[data-menu]")?.setAttribute("aria-expanded","false")}});
document.addEventListener("DOMContentLoaded",()=>{
const P=L.products;L.render("#bestsellers",[...P].sort((a,b)=>b.pop-a.pop).slice(0,4));L.render("#new-arrivals",P.filter(p=>p.isNew).slice(0,4));
document.querySelectorAll("[data-newsletter]").forEach(f=>f.addEventListener("submit",e=>{e.preventDefault();const i=f.querySelector("input[type=email]");const o=f.querySelector("[data-msg]");
if(!i.checkValidity()){o.textContent="Enter a valid email address.";return}o.textContent="Thanks. This is a demonstration form, so no email was sent.";f.reset()}));
L.updateCounts()});
})(window.LUMERA);
