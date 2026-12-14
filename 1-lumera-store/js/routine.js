(function(L){
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const link=id=>{const p=L.byId(id);return`<li><a href="product.html?id=${p.id}">${esc(p.name)}</a> <span class="note">${esc(p.cat)}</span></li>`};
document.addEventListener("DOMContentLoaded",()=>{
const q=document.getElementById("finder");if(q){q.addEventListener("submit",e=>{e.preventDefault();
const v=n=>q.elements[n].value;if(!["a","b","c","d"].every(n=>v(n))){document.getElementById("finder-out").textContent="Please answer all four questions.";return}
const t={Dry:0,Oily:0,Combination:0,Normal:0,Sensitive:0};["a","b","c"].forEach(n=>t[v(n)]++);if(v("d")==="Sensitive")t.Sensitive+=2;else t.Normal++;
const r=Object.entries(t).sort((x,y)=>y[1]-x[1])[0][0];
document.getElementById("finder-out").innerHTML=`<h3>Suggested starting point: ${r} skin</h3><p>This is a general suggestion, not a diagnosis. <a href="shop.html#${r==="Dry"||r==="Sensitive"||r==="Normal"||r==="Oily"||r==="Combination"?"":""}">Browse the shop</a> and filter by ${r} skin, then try the routine builder below.</p>`;
const s=document.getElementById("rb-skin");if(s)s.value=r})}
const b=document.getElementById("builder");if(b)b.addEventListener("submit",e=>{e.preventDefault();
const when=b.elements.when.value,skin=b.elements.skin.value,c=[...b.querySelectorAll("[name=concern]:checked")].map(x=>x.value),oily=skin==="Oily"||skin==="Combination";
const ids=[oily?2:1];if(skin!=="Dry"&&skin!=="Sensitive")ids.push(8);
ids.push(c.includes("brightness")&&when==="morning"?3:4);ids.push(oily?6:5);
if(when==="morning")ids.push(7);else if(c.includes("hydration"))ids.push(9);
document.getElementById("builder-out").innerHTML=`<h3>Your suggested ${when} routine</h3><ol>${[...new Set(ids)].map(link).join("")}</ol><p class="note">General suggestions only, not medical advice or a guaranteed result. Patch test new products.</p>`})});
})(window.LUMERA);
