document.addEventListener("DOMContentLoaded",()=>{
const f=document.getElementById("contact-form");if(!f)return;
const rules={name:v=>v.trim().length>=2||"Enter your name.",email:v=>/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)||"Enter a valid email address.",message:v=>v.trim().length>=10||"Write at least 10 characters."};
f.addEventListener("submit",e=>{e.preventDefault();let ok=true;
for(const k in rules){const i=f.elements[k],r=rules[k](i.value),m=document.getElementById(k+"-err");m.textContent=r===true?"":r;i.setAttribute("aria-invalid",r!==true);if(r!==true)ok=false}
const s=document.getElementById("form-status");
if(ok){s.textContent="Thank you. This is a demonstration form, so your message was not sent or stored.";f.reset()}else{s.textContent="Please fix the highlighted fields.";f.querySelector("[aria-invalid=true]").focus()}})});
