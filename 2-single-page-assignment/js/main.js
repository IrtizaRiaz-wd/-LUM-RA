document.addEventListener("DOMContentLoaded",()=>{
const nav=document.getElementById("nav");
document.querySelectorAll(".nav-link").forEach(a=>a.addEventListener("click",()=>{if(nav.classList.contains("show"))bootstrap.Collapse.getOrCreateInstance(nav).hide()}));
const links=[...document.querySelectorAll(".nav-link")];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>{const on=a.getAttribute("href")==="#"+e.target.id;a.classList.toggle("active",on);on?a.setAttribute("aria-current","true"):a.removeAttribute("aria-current")})}),{rootMargin:"-45% 0px -50% 0px"});
document.querySelectorAll("main section[id]").forEach(s=>io.observe(s));
const f=document.getElementById("contact-form"),s=document.getElementById("form-status");
const rules={name:v=>v.trim().length>=2||"Enter your name.",email:v=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)||"Enter a valid email address.",message:v=>v.trim().length>=10||"Write at least 10 characters."};
f.addEventListener("submit",e=>{e.preventDefault();let ok=true;
for(const k in rules){const i=f.elements[k],r=rules[k](i.value);document.getElementById(k+"-err").textContent=r===true?"":r;i.setAttribute("aria-invalid",r!==true);if(r!==true)ok=false}
if(ok){s.textContent="Thank you. This is a demonstration form, so your message was not sent.";f.reset()}else{s.textContent="Please fix the highlighted fields.";f.querySelector("[aria-invalid=true]").focus()}});
document.getElementById("year").textContent=new Date().getFullYear()});
