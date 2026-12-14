(function(L){
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
document.addEventListener("DOMContentLoaded",()=>{
const root=document.getElementById("product");if(!root)return;
const p=L.byId(new URLSearchParams(location.search).get("id"));
if(!p){root.innerHTML='<h1>Product not found</h1><p>That product is not available. <a href="shop.html">Browse all skincare and beauty products</a>.</p>';return}
document.title=p.name+" | LUMÉRA";
const set=(s,v,a="content")=>{const e=document.querySelector(s);if(e)e.setAttribute(a,v)};
const url=L.SITE.url+"/product.html?id="+p.id;
set('meta[name=description]',p.desc+" Ingredients and usage included.");set('link[rel=canonical]',url,"href");set('meta[property="og:title"]',p.name+" | LUMÉRA");set('meta[property="og:url"]',url);
const ld=document.getElementById("product-ld");ld.textContent=JSON.stringify({"@context":"https://schema.org","@type":"Product",name:p.name,description:p.desc,image:L.SITE.url+"/"+L.img(p),brand:{"@type":"Brand",name:"LUMÉRA"},category:p.cat,offers:{"@type":"Offer",url,priceCurrency:"USD",price:p.price.toFixed(2),availability:p.stock==="In stock"||p.stock==="Low stock"?"https://schema.org/InStock":"https://schema.org/OutOfStock"}});
const li=a=>a.map(x=>`<li>${esc(x)}</li>`).join("");
root.innerHTML=`<nav aria-label="Breadcrumb" class="note"><a href="index.html">Home</a> / <a href="shop.html">Shop</a> / ${esc(p.cat)}</nav>
<div class="split pdp"><div class="gallery-pdp"><img id="main-img" src="${L.img(p)}" alt="${esc(p.name)} product bottle" width="800" height="800" fetchpriority="high">
<div class="thumbs"><button type="button" aria-label="Show full product view"><img src="${L.img(p)}" alt="${esc(p.name)} full view" width="120" height="120"></button><button type="button" class="zoom" aria-label="Show close-up of label"><img src="${L.img(p)}" alt="${esc(p.name)} label close-up" width="120" height="120"></button></div></div>
<div><p class="p-cat">${esc(p.cat)}</p><h1>${esc(p.name)}</h1><p class="p-price big">${L.money(p.price)}${p.old?` <s>${L.money(p.old)}</s>`:""}</p><p>${esc(p.desc)}</p>
<p class="note">Skin types: ${p.skin.map(esc).join(", ")}. Availability (demonstration): ${esc(p.stock)}.</p>
<div class="p-actions" style="justify-content:flex-start;gap:.8rem"><label class="note" for="qty">Quantity</label><input id="qty" type="number" min="1" max="10" value="1" class="qty"><button class="btn btn-olive" id="add-btn">Add to bag</button><button class="icon-btn" data-wish="${p.id}" aria-pressed="${L.wishlist.has(p.id)}" aria-label="Save ${esc(p.name)} to wishlist"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/></svg></button></div></div></div>
<div class="grid g3 pdp-info"><section><h2>Benefits</h2><ul>${li(p.benefits)}</ul></section><section><h2>Ingredients</h2><p>${esc(p.ingredients)}</p></section><section><h2>How to use</h2><p>${esc(p.how)}</p></section></div>
<section><h2>Customer reviews</h2><p>No reviews yet. This demonstration store does not display customer reviews or ratings.</p></section>
<section><h2>You may also like</h2><div class="grid g4" id="related"></div></section>`;
document.getElementById("add-btn").addEventListener("click",()=>{const n=Math.min(10,Math.max(1,parseInt(document.getElementById("qty").value)||1));L.cart.add(p.id,n);document.getElementById("add-btn").textContent="Added to bag"});
const rel=L.products.filter(x=>x.id!==p.id&&x.cat===p.cat).concat(L.products.filter(x=>x.id!==p.id&&x.cat!==p.cat)).slice(0,4);L.render("#related",rel);L.updateCounts()});
})(window.LUMERA);
