(function(L){const K="lumera_wishlist";
const read=()=>{try{return JSON.parse(localStorage.getItem(K))||[]}catch(e){return[]}};
const save=w=>{try{localStorage.setItem(K,JSON.stringify(w))}catch(e){}L.updateCounts()};
L.wishlist={items:read,has:id=>read().includes(+id),count:()=>read().length,
toggle(id){const w=read(),i=w.indexOf(+id);i>-1?w.splice(i,1):w.push(+id);save(w);return i===-1}};
})(window.LUMERA);
