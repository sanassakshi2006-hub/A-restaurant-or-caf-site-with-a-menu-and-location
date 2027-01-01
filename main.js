const b=document.getElementById('nav-btn'),n=document.getElementById('nav');
b.onclick=()=>b.setAttribute('aria-expanded',n.classList.toggle('open'));
const q=document.getElementById('q');
if(q)q.oninput=()=>{document.querySelectorAll('[data-n]').forEach(li=>li.hidden=!li.textContent.toLowerCase().includes(q.value.trim().toLowerCase()));
document.querySelectorAll('main section').forEach(s=>s.hidden=!s.querySelector('li:not([hidden])'))};
document.querySelectorAll('form.mail').forEach(f=>f.onsubmit=ev=>{ev.preventDefault();
const body=[...new FormData(f)].map(([k,v])=>k+': '+v).join('\n');
location.href='mailto:hello@example.com?subject='+encodeURIComponent(f.dataset.subject)+'&body='+encodeURIComponent(body);
f.querySelector('[role=status]').textContent='Your email app should open. Press send there to finish.'});