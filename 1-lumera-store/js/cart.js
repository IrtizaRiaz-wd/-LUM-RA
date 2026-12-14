(function(L){const K="lumera_cart";
const read=()=>{try{return JSON.parse(localStorage.getItem(K))||[]}catch(e){return[]}};
const save=c=>{try{localStorage.setItem(K,JSON.stringify(c))}catch(e){}L.updateCounts()};
L.cart={items:read,
add(id,q=1){const c=read(),i=c.find(x=>x.id===+id);i?i.qty+=q:c.push({id:+id,qty:q});save(c)},
remove(id){save(read().filter(x=>x.id!==+id))},
setQty(id,q){q<1?this.remove(id):save(read().map(x=>x.id===+id?{...x,qty:Math.min(q,10)}:x))},
count(){return read().reduce((n,x)=>n+x.qty,0)},
subtotal(){return read().reduce((s,x)=>s+(L.byId(x.id)?.price||0)*x.qty,0)},
clear(){save([])}};
})(window.LUMERA);
