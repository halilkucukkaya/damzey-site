{const d=document.querySelectorAll('.secim button');
d.forEach(b=>b.addEventListener('click',()=>{d.forEach(x=>x.setAttribute('aria-pressed',x===b));
document.querySelectorAll('[data-k]').forEach(i=>{i.removeAttribute('srcset');i.src='/img/'+i.dataset.k+'-'+b.dataset.t+'.webp'})}))}
/* giriş görseli: üzerine gelinen (dokunmatikte dokunulan) karakter büyür ve hareket eder */
{const s=document.querySelector('.hero .sahne');let z;
const ac=n=>{clearTimeout(z);s.querySelectorAll('.kar').forEach(k=>k.classList.toggle('acik',k.classList.contains(n)))};
s.querySelectorAll('[data-kar]').forEach(r=>{
r.addEventListener('pointerenter',e=>{if(e.pointerType!=='touch')ac(r.dataset.kar)});
r.addEventListener('pointerleave',e=>{if(e.pointerType!=='touch')ac()});
r.addEventListener('click',()=>{if(matchMedia('(hover:none)').matches){ac(r.dataset.kar);z=setTimeout(ac,2600)}})})}
/* bölüm kartı: video sitede açılır; YouTube'a ancak tıklanınca bağlanılır */
document.querySelector('.bolumler').addEventListener('click',e=>{const a=e.target.closest('[data-video]');
if(!a||e.ctrlKey||e.metaKey||e.shiftKey||!window.HTMLDialogElement)return;e.preventDefault();
const d=document.createElement('dialog');d.className='oynat';d.setAttribute('aria-label',a.querySelector('b').textContent);
const k=document.createElement('button'),f=document.createElement('iframe');
k.type='button';k.textContent='×';k.setAttribute('aria-label',document.documentElement.lang==='tr'?'Kapat':'Close');
f.allow='autoplay; encrypted-media; fullscreen; picture-in-picture';f.referrerPolicy='strict-origin-when-cross-origin';
f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(a.dataset.video)+'?autoplay=1&playsinline=1&rel=0';d.append(k,f);
d.addEventListener('click',x=>{if(x.target===d||x.target.closest('button'))d.close()});
d.addEventListener('close',()=>d.remove());document.body.append(d);d.showModal()});
