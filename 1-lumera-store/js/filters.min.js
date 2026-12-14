(function(L){
document.addEventListener("DOMContentLoaded",()=>{
const f=document.getElementById("filters"),grid=document.getElementById("grid");if(!f||!grid)return;
const scope=grid.dataset.scope,q=n=>f.elements[n];
const concerns={dryness:{skin:"Dry"},"oil-balance":{skin:"Oily"},"daily-protection":{cat:"Sunscreens"}};
const apply=()=>{const t=q("q").value.trim().toLowerCase(),cat=q("cat").value,skin=q("skin").value,max=+q("price").value,sort=q("sort").value;
let l=L.products.filter(p=>(scope==="skincare"?p.cat!=="Makeup":scope==="makeup"?p.cat==="Makeup"||p.cat==="Lip care":true)
&&(!t||(p.name+" "+p.cat+" "+p.desc).toLowerCase().includes(t))&&(!cat||p.cat===cat)&&(!skin||p.skin.includes(skin))&&(!max||p.price<=max));
const S={"price-asc":(a,b)=>a.price-b.price,"price-desc":(a,b)=>b.price-a.price,popular:(a,b)=>b.pop-a.pop,newest:(a,b)=>(b.isNew-a.isNew)||b.id-a.id};
if(S[sort])l.sort(S[sort]);L.render("#grid",l);
document.getElementById("count").textContent=l.length+(l.length===1?" product":" products");
document.getElementById("empty").hidden=l.length>0};
f.addEventListener("input",apply);f.addEventListener("submit",e=>e.preventDefault());
f.addEventListener("reset",()=>setTimeout(apply));
const h=location.hash.slice(1),c=concerns[h];
if(c){if(c.skin)q("skin").value=c.skin;if(c.cat)q("cat").value=c.cat}
else if(h){const m=[...q("cat").options].find(o=>o.value.toLowerCase().replace(/ /g,"-")===h||o.value.toLowerCase()===h+"s"||o.value.toLowerCase().startsWith(h));if(m)q("cat").value=m.value}
apply()});
})(window.LUMERA);
