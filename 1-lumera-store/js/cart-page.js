(function(L){
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const ship=s=>s===0||s>=60?0:5;
document.addEventListener("DOMContentLoaded",()=>{
const list=document.getElementById("cart-items");if(!list)return;
const sum=document.getElementById("summary"),wrap=document.getElementById("cart-wrap"),empty=document.getElementById("cart-empty");
const draw=()=>{const items=L.cart.items().filter(i=>L.byId(i.id));wrap.hidden=!items.length;empty.hidden=!!items.length;
list.innerHTML=items.map(i=>{const p=L.byId(i.id);return`<li class="line"><img src="${L.img(p)}" alt="${esc(p.name)}" width="96" height="96" loading="lazy"><div><h3><a href="product.html?id=${p.id}">${esc(p.name)}</a></h3><p class="note">${L.money(p.price)} each</p>
<label class="note" for="q${p.id}">Quantity</label> <input class="qty" id="q${p.id}" type="number" min="1" max="10" value="${i.qty}" data-qty="${p.id}"> <button class="btn btn-line btn-sm" data-rm="${p.id}">Remove</button></div><strong>${L.money(p.price*i.qty)}</strong></li>`}).join("");
const s=L.cart.subtotal(),sh=ship(s);sum.innerHTML=`<dt>Subtotal</dt><dd>${L.money(s)}</dd><dt>Delivery (demo)</dt><dd>${sh?L.money(sh):"Free"}</dd><dt>Total</dt><dd><strong>${L.money(s+sh)}</strong></dd>`};
list.addEventListener("change",e=>{const q=e.target.closest("[data-qty]");if(q){L.cart.setQty(q.dataset.qty,parseInt(q.value)||1);draw()}});
list.addEventListener("click",e=>{const r=e.target.closest("[data-rm]");if(r){L.cart.remove(r.dataset.rm);draw()}});
const f=document.getElementById("checkout-form"),out=document.getElementById("confirm");
const R={name:v=>v.trim().length>=2||"Enter your name.",email:v=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)||"Enter a valid email.",address:v=>v.trim().length>=5||"Enter your address.",city:v=>v.trim().length>=2||"Enter your city."};
f.addEventListener("submit",e=>{e.preventDefault();let ok=true;
for(const k in R){const i=f.elements[k],r=R[k](i.value);document.getElementById(k+"-err").textContent=r===true?"":r;i.setAttribute("aria-invalid",r!==true);if(r!==true)ok=false}
if(!ok){f.querySelector("[aria-invalid=true]").focus();return}
const ref="DEMO-"+Math.random().toString(36).slice(2,8).toUpperCase(),m=f.elements.payment.value;
L.cart.clear();draw();out.hidden=false;out.querySelector("[data-ref]").textContent=ref;out.querySelector("[data-pay]").textContent=m;f.reset();out.focus()});
draw();L.updateCounts()});
})(window.LUMERA);
