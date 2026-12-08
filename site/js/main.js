const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
/* header shrink */
const hd=$('.hd');const onS=()=>{hd.classList.toggle('sm',scrollY>90);$('.top').classList.toggle('on',scrollY>500)};addEventListener('scroll',onS,{passive:true});onS();
$('.top').addEventListener('click',()=>scrollTo({top:0,behavior:'smooth'}));
/* mobile menu */
const menu=$('.menu'),ov=document.createElement('div');ov.className='ov';document.body.append(ov);
const tm=o=>{menu.classList.toggle('open',o);ov.classList.toggle('on',o);document.body.style.overflow=o?'hidden':''};
$('.burger').addEventListener('click',()=>tm(true));ov.addEventListener('click',()=>tm(false));$('.mc button')?.addEventListener('click',()=>tm(false));
$$('.menu li.has>a').forEach(a=>a.addEventListener('click',e=>{if(innerWidth<=900){e.preventDefault();a.parentElement.classList.toggle('open')}}));
/* hero slider */
(()=>{const im=$$('.hero .bg img');if(!im.length)return;const dw=$('.dots');let i=0,t;
im.forEach((_,k)=>{const b=document.createElement('button');b.setAttribute('aria-label','slide '+(k+1));b.onclick=()=>{go(k);rs()};dw.append(b)});
const ds=$$('button',dw);const go=k=>{im[i].classList.remove('on');ds[i].classList.remove('on');i=k;im[i].classList.add('on');ds[i].classList.add('on')};
const rs=()=>{clearInterval(t);t=setInterval(()=>go((i+1)%im.length),5500)};im[0].classList.add('on');ds[0].classList.add('on');rs()})();
/* auto-moving sliders: right -> left, seamless loop, pause on hover/touch */
$$('.slider.auto').forEach(sl=>{[...sl.children].forEach(c=>sl.appendChild(c.cloneNode(true)));$$('.rz,.rv',sl).forEach(x=>x.classList.remove('rz','rv'));let pos=0,hold=0,t;const half=()=>sl.scrollWidth/2;
const stop=()=>{hold=1;clearTimeout(t)},go=d=>{clearTimeout(t);t=setTimeout(()=>hold=0,d||1200)};
['mouseenter','touchstart','pointerdown'].forEach(e=>sl.addEventListener(e,stop));['mouseleave','touchend','pointerup'].forEach(e=>sl.addEventListener(e,()=>go(1500)));
$$('[data-slider="#'+sl.id+'"] button').forEach(b=>b.addEventListener('click',()=>{stop();go(2500)}));
const step=()=>{if(hold)pos=sl.scrollLeft;else{pos+=.6;if(pos>=half())pos-=half();sl.scrollLeft=pos}requestAnimationFrame(step)};requestAnimationFrame(step)});
/* reveal on scroll with stagger */
$$('.rv,.rl,.rr,.rz').forEach(e=>{const sib=[...e.parentElement.children].filter(x=>/\b(rv|rl|rr|rz)\b/.test(x.className));e.style.setProperty('--d',Math.min(sib.indexOf(e),5)*110+'ms')});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});$$('.rv,.rl,.rr,.rz').forEach(e=>io.observe(e));
/* counters */
const co=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;co.unobserve(e.target);const el=e.target,n=+el.dataset.n,sx=el.dataset.s||'';let t0=null;const f=t=>{t0??=t;const p=Math.min((t-t0)/1800,1);el.textContent=Math.floor(n*(1-Math.pow(1-p,3)))+sx;if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}),{threshold:.4});$$('[data-n]').forEach(e=>co.observe(e));
/* tabs */
$$('.tabs').forEach(t=>$$('button',t).forEach(b=>b.addEventListener('click',()=>{$$('button',t).forEach(x=>x.classList.remove('on'));b.classList.add('on');const p=t.parentElement;$$('.pane',p).forEach(x=>x.classList.toggle('on',x.id===b.dataset.t))})));
/* sliders */
$$('[data-slider]').forEach(w=>{const s=$(w.dataset.slider);$$('button[data-d]',w).forEach(b=>b.addEventListener('click',()=>s.scrollBy({left:b.dataset.d*320,behavior:'smooth'})))});
/* gallery filter */
$$('.fl button').forEach(b=>b.addEventListener('click',()=>{$$('.fl button').forEach(x=>x.classList.remove('on'));b.classList.add('on');$$('.mg figure').forEach(f=>f.style.display=b.dataset.f==='all'||f.dataset.c===b.dataset.f?'':'none')}));
/* lightbox */
const lb=document.createElement('div');lb.className='lb';lb.innerHTML='<button class="x" aria-label="close"><i class="fa-solid fa-xmark"></i></button><button class="pv" aria-label="prev"><i class="fa-solid fa-chevron-left"></i></button><button class="nx" aria-label="next"><i class="fa-solid fa-chevron-right"></i></button><div></div>';document.body.append(lb);
let set=[],ix=0;const show=()=>{$('div',lb).innerHTML='<img src="'+set[ix]+'" alt="">';$$('.pv,.nx',lb).forEach(b=>b.style.display=set.length>1?'':'none')};
const cl=()=>{lb.classList.remove('on');$('div',lb).innerHTML=''};
lb.addEventListener('click',e=>{if(e.target===lb||e.target.closest('.x'))cl();else if(e.target.closest('.pv')){ix=(ix-1+set.length)%set.length;show()}else if(e.target.closest('.nx')){ix=(ix+1)%set.length;show()}});
addEventListener('keydown',e=>{if(!lb.classList.contains('on'))return;if(e.key==='Escape')cl();if(e.key==='ArrowLeft')$('.pv',lb).click();if(e.key==='ArrowRight')$('.nx',lb).click()});
$$('[data-lb]').forEach(f=>f.addEventListener('click',()=>{const g=$$('[data-lb]').filter(x=>x.offsetParent!==null);set=g.map(x=>x.dataset.lb);ix=g.indexOf(f);show();lb.classList.add('on')}));
$$('.vc[data-v]').forEach(v=>v.addEventListener('click',()=>{set=[];$('div',lb).innerHTML='<video src="'+v.dataset.v+'" controls autoplay playsinline></video>';$$('.pv,.nx',lb).forEach(b=>b.style.display='none');lb.classList.add('on')}));
/* TV player */
const pl=$('#pv');$$('.vi').forEach(v=>v.addEventListener('click',()=>{$$('.vi').forEach(x=>x.classList.remove('on'));v.classList.add('on');pl.src=v.dataset.v;pl.poster=v.dataset.p;pl.play().catch(()=>{})}));
/* journey */
(()=>{const bs=$$('.jt button'),cs=$$('.jc');if(!bs.length)return;let i=0,t;const go=k=>{i=k;bs.forEach((b,x)=>b.classList.toggle('on',x===k));cs.forEach((c,x)=>c.classList.toggle('on',x===k))};bs.forEach((b,k)=>b.onclick=()=>{go(k);clearInterval(t)});go(0);t=setInterval(()=>go((i+1)%bs.length),6000)})();
/* map */
(()=>{const m=$('.mapbox');if(!m)return;const tip=$('.tip',m),T=$('#mi-t'),P=$('#mi-p'),svg=$('svg',m);const base=$('.mapinfo').dataset;
const info=n=>n==='Jharkhand'?'Our home state. BAS is headquartered at Barkagaon, Hazaribagh, and is preparing candidates for 50–60 assembly seats across Jharkhand.':n==='Delhi'?'The nation’s capital — where the voice of the poor, workers and farmers must be heard loudest.':'Bhartiya Azad Sena is growing here. Become a member and help build the organisation in '+n+'.';
const set=(n)=>{T.textContent=n;P.textContent=info(n)};
$$('[data-name]',svg).forEach(p=>{const n=p.dataset.name;
p.addEventListener('mouseenter',()=>{tip.textContent=n;tip.classList.add('on');set(n)});
p.addEventListener('mousemove',e=>{const r=m.getBoundingClientRect();tip.style.left=(e.clientX-r.left)+'px';tip.style.top=(e.clientY-r.top)+'px'});
p.addEventListener('mouseleave',()=>tip.classList.remove('on'));
p.addEventListener('click',e=>{$$('.act',svg).forEach(x=>x.classList.remove('act'));p.classList.add('act');set(n);const r=m.getBoundingClientRect();tip.textContent=n;tip.style.left=(e.clientX-r.left)+'px';tip.style.top=(e.clientY-r.top)+'px';tip.classList.add('on');setTimeout(()=>tip.classList.remove('on'),1600)})});
const j=$('.home',svg);if(j){const b=j.getBBox(),vb=svg.viewBox.baseVal,pin=$('.pin',m);pin.style.left=((b.x+b.width/2)/vb.width*100)+'%';pin.style.top=((b.y+b.height/2)/vb.height*100)+'%'}
set('Jharkhand')})();
/* forms -> WhatsApp */
$$('form[data-wa]').forEach(f=>f.addEventListener('submit',e=>{e.preventDefault();const d=[...new FormData(f).entries()].filter(x=>x[1]).map(x=>x[0]+': '+x[1]).join('\n');const w=window.open('https://wa.me/919304849114?text='+encodeURIComponent(f.dataset.wa+'\n'+d),'_blank');f.innerHTML='<h3 style="text-align:center;color:#138808"><i class="fa-solid fa-circle-check"></i> Thank you! Please send the pre-filled WhatsApp message — we will contact you shortly.</h3>'}));
