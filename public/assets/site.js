'use strict';
const $ = (s, el=document) => el.querySelector(s);
const $$ = (s, el=document) => Array.from(el.querySelectorAll(s));
const root = document.documentElement;
const calm = matchMedia('(prefers-reduced-motion: reduce)');
root.classList.add('js');
const header = $('.mast'), toggler = $('#toggle'), mobile=matchMedia('(max-width:900px)');
function showMenu(open) {
  root.classList.toggle('nav-open',open);
  root.classList.toggle('lock',open);
  toggler.setAttribute('aria-expanded',String(open));
  toggler.setAttribute('aria-label',open?'Menu sluiten':'Menu openen');
  $('main').inert = open;
  $('footer').inert = open;
  if(open) $('#nav a').focus({preventScroll:true});
}
toggler.addEventListener('click',()=>showMenu(!root.classList.contains('nav-open')));
$('#nav').addEventListener('click',evt=>{if(evt.target.closest('a'))showMenu(false)});
mobile.addEventListener('change',()=>showMenu(false));
window.addEventListener('pageshow',()=>showMenu(false));
document.addEventListener('keydown',evt=>{
  if(evt.key==='Escape' && root.classList.contains('nav-open')){showMenu(false);toggler.focus()}
});
function scrollHead(){header.classList.toggle('scrolled',window.scrollY>60)}
scrollHead();
addEventListener('scroll',scrollHead,{passive:true});
if(!calm.matches && 'IntersectionObserver' in window){
  const observer=new IntersectionObserver(items=>items.forEach(item=>{
    if(item.isIntersecting){
      item.target.classList.remove('waiting');
      observer.unobserve(item.target);
    }
  }), {rootMargin:'35px'});
  $$('.fade').forEach(el=>{
    if(el.getBoundingClientRect().top>innerHeight) {
      el.classList.add('waiting');
      observer.observe(el);
    }
  })
}
function swipe(area,action){
  let start;
  area.addEventListener('touchstart',evt=>{
    start=evt.touches.length===1 ? evt.touches[0] : null;
  },{passive:true});
  area.addEventListener('touchend',evt=>{
    if(!start||evt.touches.length) return;
    const dx=start.clientX-evt.changedTouches[0].clientX;
    const dy=start.clientY-evt.changedTouches[0].clientY;
    if(Math.abs(dx)>48 && Math.abs(dx)>Math.abs(dy)*1.5)action(Math.sign(dx));
    start=null;
  },{passive:true});
}
if($('.hero')){
  const slides=$$('.slide'), controls=$$('.thumbs button'), caption=$('.caption'), play=$('.play');
  let current=0, moving=!calm.matches, timer, serial=0;
  function schedule(){
    clearTimeout(timer);
    play.classList.toggle('stopped',!moving);
    play.setAttribute('aria-label',moving?'Diavoorstelling pauzeren':'Diavoorstelling starten');
    if(moving&&!document.hidden) timer=setTimeout(()=>toSlide(current+1),11000);
  }
  async function toSlide(next,user=false) {
    if(user) moving=false;
    const number=++serial;
    const i=(next+slides.length)%slides.length;
    const img=$('img',slides[i]);
    if(img.dataset.src) {
      img.loading='eager';
      if(img.dataset.srcset)img.srcset=img.dataset.srcset;
      img.src=img.dataset.src;
      delete img.dataset.src;
    }
    try{await img.decode()} catch{}
    if(number!==serial)return;
    if(!img.naturalWidth){schedule();return}
    current=i;
    const item=controls[i].dataset;
    controls.forEach((c,j)=>{
      c.setAttribute('aria-pressed',String(i===j));
      slides[j].classList.toggle('active',i===j);
    });
    caption.href=item.link;
    $('strong',caption).textContent=item.name;
    $('span',caption).textContent=item.loc;
    $('.number').textContent=String(i+1).padStart(2,'0');
    $('.track i').style.transform='scaleX('+((i+1)/slides.length)+')';
    schedule();
  }
  controls.forEach((btn,i)=>btn.addEventListener('click',()=>toSlide(i,true)));
  swipe($('.hero'),dir=>toSlide(current+dir,true));
  document.addEventListener('visibilitychange',schedule);
  play.addEventListener('click',()=>{moving=!moving;schedule()});
  calm.addEventListener('change',()=>{if(calm.matches){moving=false;schedule()}});
  schedule();
}
$$('.comparepane input').forEach(el=>{
  const update=()=>el.parentNode.style.setProperty('--reveal',el.value+'%');
  el.addEventListener('input',update);update();
});
if($('.filters')){
  function filter(key){
    const choices=$$('.filters button');
    if(!choices.some(el=>el.dataset.filter===key)) key='all';
    choices.forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.filter===key)));
    $$('.project').forEach(el=>{
      el.hidden=!(key==='all'||el.dataset.types.split(' ').includes(key));
    });
  }
  $$('.filters button').forEach(btn=>btn.addEventListener('click',()=>{
    const key=btn.dataset.filter;
    filter(key);
    history.replaceState(null,'',location.pathname+(key==='all'?'':'#'+key));
  }));
  filter(location.hash.slice(1));
  addEventListener('hashchange',()=>filter(location.hash.slice(1)));
}
const viewer=$('#viewer');
if(viewer){
  const photos=$$('.gallery-photo'), image=$('#full');
  let index=0,trigger;
  function openPhoto(num){
    index=(num+photos.length)%photos.length;
    const link=photos[index];
    image.alt=$('img',link).alt;
    image.src=link.href;
    $('.phototext').textContent=image.alt;
    $('.count').textContent=(index+1)+' / '+photos.length;
    if(!viewer.open){viewer.showModal();root.classList.add('lock')}
  }
  photos.forEach((a,i)=>a.addEventListener('click',evt=>{
    if(evt.metaKey||evt.ctrlKey||!viewer.showModal)return;
    evt.preventDefault();trigger=a;openPhoto(i);
  }));
  $('#prev').addEventListener('click',()=>openPhoto(index-1));
  $('#next').addEventListener('click',()=>openPhoto(index+1));
  $('#leave').addEventListener('click',()=>viewer.close());
  viewer.addEventListener('keydown',evt=>{
    if(evt.key==='ArrowLeft')openPhoto(index-1);
    if(evt.key==='ArrowRight')openPhoto(index+1);
  });
  swipe(image,dir=>openPhoto(index+dir));
  viewer.addEventListener('close',()=>{root.classList.remove('lock');trigger?.focus({preventScroll:true})});
  viewer.addEventListener('click',evt=>{if(evt.target.matches('.viewerframe'))viewer.close()});
}
const form=$('#request');
if(form){
  const types=form.elements.dienst;
  types.value=new URLSearchParams(location.search).get('dienst')||'';
  if(types.selectedIndex<0)types.selectedIndex=0;
  const fallback=$('#fallback'),message=$('textarea',fallback);
  form.addEventListener('submit',evt=>{
    evt.preventDefault();
    const data=new FormData(form),type=types.selectedOptions[0].textContent;
    message.value='Dag Cederik,\n\nIk wil graag een project in '+data.get('plaats')+' bespreken.\nType werken: '+type+'\n\n'+data.get('bericht')+'\n\nMet vriendelijke groeten,\n'+data.get('naam');
    fallback.hidden=false;
    location.href=form.action+'?subject='+encodeURIComponent('Project in '+data.get('plaats'))+'&body='+encodeURIComponent(message.value);
  });
  $('#copy').addEventListener('click',async evt=>{
    try{await navigator.clipboard.writeText(message.value);evt.target.textContent='Bericht gekopieerd'}
    catch{message.focus();message.select();evt.target.textContent='Kopieer de geselecteerde tekst'}
  });
  form.addEventListener('input',()=>{fallback.hidden=true;$('#copy').textContent='Kopieer bericht'});
}

const share=$('.share');
if(share && (navigator.share || navigator.clipboard?.writeText)){
  share.hidden=false;
  share.addEventListener('click',async()=>{
    const url=location.origin+location.pathname;
    if(navigator.share){
      try{await navigator.share({title:document.title,url});return}
      catch(e){if(e.name==='AbortError')return}
    }
    try{
      await navigator.clipboard.writeText(url);
      $('span',share).textContent='Link gekopieerd';
      setTimeout(()=>$('span',share).textContent='Deel dit project',2600);
    }catch{window.prompt('Kopieer de projectlink',url)}
  });
}
