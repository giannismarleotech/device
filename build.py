from pathlib import Path
import json, html, os
from content import projects as P, services as S
from legal import articles
root=Path(__file__).parent
pub=root/'public'
sizes=json.loads((root/'sizes.json').read_text())
alts=json.loads((root/'alt.json').read_text())
site='https://'+os.getenv('SITE_HOST','device-build.pages.dev')
fb='https://www.facebook.com/profile.php?id=100063964268485&locale=nl_BE'
maps='https://www.google.com/maps/search/?api=1&query=Kasteelstraat%2027%2C%209870%20Zulte%2C%20Belgi%C3%AB'
kbo='https://kbopub.economie.fgov.be/kbopub/zoeknummerform.html?nummer=0560690088'
quote_source='https://www.uitvaartverzorgingvandenabeele.be/index.php/goededoelen'
mail='info@devicebuild.be'
tel='09 329 53 62'
esc=html.escape
nav=[('/','Home'),('/diensten/','Diensten'),('/projecten/','Projecten'),('/over-ons/','Over ons')]
links=[('/privacy/','Privacybeleid'),('/cookies/','Cookies'),('/algemene-voorwaarden/','Algemene voorwaarden')]
urls=[]
monogram="""<rect x="3" y="3" width="144" height="154" stroke-width="3"/>
<g stroke-width="8.5">
<path d="M50 40V32H69C91 32 97 52 97 80C97 90 96 101 93 109 M86 120Q79 128 67 128H50V50"/>
<path d="M44 115H31V45H77Q82 45 85 45.4 M97 46C113 48 118 58 118 80C118 107 109 115 88 115H56"/>
</g>"""
word="""<g fill="none" stroke="currentColor" stroke-width="2.8">
<path d="M3 3H9A9 9 0 0 1 9 21H3ZM44 3H31V21H44M31 12H42M55 12H63M74 2L82.5 21L91 2M103.5 2V22M133 5A9.45 9.45 0 1 0 133 19M158 3H145V21H158M145 12H156"/>
</g>"""
def mark(extra=''):
 return f'<svg viewBox="0 0 150 160" aria-hidden="true" fill="none" stroke="currentColor" class="dd {extra}">{monogram}</svg>'
def name():
 return f'<svg viewBox="0 0 161 25" class="de-vice" aria-hidden="true">{word}</svg>'
def brand():
 return f'<a class="brand" aria-label="Device Build, home" href="/">{mark()}{name()}</a>'
(pub/'assets/logo.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 162 215" color="#23292b"><title>DE-VICE</title><g transform="translate(6 1)" fill="none" stroke="currentColor">{monogram}</g><g transform="translate(.5 188)">{word}</g></svg>')
(pub/'favicon.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 182 182"><rect width="182" height="182" fill="#23292b"/><g transform="translate(16 11)" fill="none" stroke="#fff">{monogram}</g></svg>')
icons={
 'phone':'<path d="M7.8 3H4.4a1.6 1.6 0 0 0-1.6 1.8c1 8.5 7.8 15.3 16.4 16.4a1.6 1.6 0 0 0 1.8-1.6v-3.4l-4.9-2-2.2 2c-2.6-1.1-5-3.5-6.1-6.1l2-2.2Z"/>',
 'email':'<rect x="2" y="4.5" width="20" height="15" rx="1"/><path d="m3 6 9 7 9-7"/>',
 'pin':'<path d="M19.2 10c0 5-7.2 12-7.2 12S4.8 15 4.8 10a7.2 7.2 0 1 1 14.4 0Z"/><circle cx="12" cy="10" r="2.7"/>',
 'fb':'<path stroke="none" fill="currentColor" d="M22 12a10 10 0 1 0-11.56 9.88V14.9H7.9V12h2.54V9.8c0-2.5 1.49-3.88 3.78-3.88 1.09 0 2.24.2 2.24.2v2.46h-1.25c-1.24 0-1.65.78-1.65 1.57V12h2.78l-.44 2.9h-2.34v6.98A10 10 0 0 0 22 12Z"/>',
 'share':'<circle cx="18" cy="5" r="3"/><circle cx="18" cy="19" r="3"/><circle cx="5" cy="12" r="3"/><path d="M7.6 10.6 15.4 6.4M7.6 13.4l7.8 4.2"/>',
 'close':'<path d="m4 4 16 16M20 4 4 20"/>',
 'gallery':'<path d="M2 2h8v8H2zM14 2h8v8h-8zM2 14h8v8H2zM14 14h8v8h-8z"/>',
 'expand':'<path d="M3 9V3h6m6 0h6v6m0 6v6h-6m-6 0H3v-6"/>',
 'nieuwbouw':'<path d="M1 21h22M3 21V10l7-7 7 7v11M12 21v-7H8v7m9-10 5 1v9M5 8v-4h2v2"/>',
 'renovatie':'<path d="M3 21V8L11 2l8 6v3m-12 10V11h6v3M2 21h10m3-4 5-5 2 2-5 5-3 1z"/>',
 'interieur':'<path d="M3 21V3h18v18zm0-6h18M10 15V3m4 4h7M3 10h7m6 5v6M7 6v2"/>',
 'technieken':'<path d="M8.5 17c0-4-3.5-4-3.5-9a7 7 0 1 1 14 0c0 5-3.5 5-3.5 9zm0 3h7m-5 2.5h3M9 9l3 3 3-3m-3 3v5"/>',
 'buitenaanleg':'<path d="M2 21h20M8 21V9m0 4-2-2m2 5 3-3M5 16C-1 16 2 3 8 2c5 0 9 14 3 14m6 5v-6m-1-4c3-10 10 7 3 7"/>',
}
def icon(k):
 return f'<svg class="icon" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.55" stroke-linecap="round" stroke-linejoin="round">{icons[k]}</svg>'
def photo(n,sz="(max-width: 760px) 94vw, 46vw",early=False,small=False,css="",defer=False):
 w,h=sizes[str(n)]
 base=f"/beeld/{n}"
 src=base+("-s" if small and w>780 else "")+".webp"
 multi=f' srcset="{base}-s.webp 740w, {base}.webp {w}w" sizes="{sz}"' if w>780 and not small else ''
 if defer:multi=multi.replace('srcset=','data-srcset=')
 key='data-src' if defer else 'src'
 return f'<img class="{css}" {key}="{src}"{multi} width="{w}" height="{h}" alt="{esc(alts[str(n)])}" '+('fetchpriority="high"' if early else 'loading="lazy" decoding="async"')+'>'
def entry(p):
 return '/projecten/'+p['id']+'/'
def tag(x):
 return f'<p class="eyebrow">{x}</p>'
def button(href,text,cl=''):
 return f'<a class="btn {cl}" href="{href}">{text}</a>'
def menu(url):
 return ''.join(f'<a href="{u}"'+(' aria-current="page"' if url==u or (u!="/" and url.startswith(u)) else '')+f'>{label}</a>' for u,label in nav)
def header(url):
 return f"""<a class="skip" href="#inhoud">Naar inhoud</a>
 <header class="mast"><div class="frame bar">{brand()}
 <nav aria-label="Hoofdnavigatie" id="nav">{menu(url)}<a class="menumob" href="/contact/"{' aria-current="page"' if url=='/contact/' else ''}>Contact</a><a class="menumob phone" href="tel:+3293295362">{icon('phone')}{tel}</a></nav>
 <div class="actions"><a class="contactbtn" href="/contact/">{icon('phone')}Contact</a>
 <button aria-controls="nav" aria-expanded="false" aria-label="Menu openen" id="toggle"><i></i><i></i></button></div></div></header>"""
def footer(url):
 ct='' if url=='/contact/' else f"""<section class="talk"><div class="frame">
 <h2>Bouwplannen?</h2>{button('/contact/', 'Bespreek je project','warm')}</div></section>"""
 return ct+f"""<footer><div class="frame">
 <div class="foot">
 <div>{brand()}<p>Device Build BV<br>Algemene bouwwerken in Zulte</p><a class="vat" href="{kbo}">BE 0560.690.088</a></div>
 <div><h3>Ontdek</h3>{menu(url)}<a href="/contact/">Contact</a></div>
 <div><h3>Diensten</h3>{''.join(f'<a href="/diensten/{s[0]}/">{s[1]}</a>' for s in S)}</div>
 <div class="info"><h3>Contact</h3><a href="tel:+3293295362">{icon('phone')}{tel}</a><a href="mailto:{mail}">{icon('email')}{mail}</a>
 <a href="{esc(maps)}">{icon('pin')}<span>Kasteelstraat 27<br>9870 Olsene (Zulte)</span></a>
 <a href="{esc(fb)}">{icon('fb')}Facebook</a></div>
 </div><div class="base"><span>© 2026 Device Build BV</span><div>{''.join(f'<a href="{u}">{t}</a>' for u,t in links)}</div>
 <a class="made" href="https://marleo.tech/" target="_blank" rel="noopener">Gemaakt door <img src="/assets/marleo.svg?v=2" width="106" height="22" alt="Marleo Tech"></a></div></div></footer>"""
def page(url,title,desc,body,pic=3605,kind=""):
 if '<div class="frame banner">' in body:
  split=body.index('<div class="frame banner">')
  end=body.index('</div></div>',split)+12
  body='<div class="frame opening">'+body[:end]+'</div>'+body[end:]
 target=pub/(url.strip('/')+'/index.html' if url!='/' else 'index.html')
 if url=='/404.html':target=pub/'404.html'
 else: urls.append(site+url)
 target.parent.mkdir(exist_ok=True,parents=True)
 company={"@context":"https://schema.org","@type":"GeneralContractor","name":"Device Build","legalName":"Device Build BV","alternateName":"De-Vice","url":site+"/","logo":site+"/assets/logo.svg","image":site+"/beeld/3605.webp","telephone":"+3293295362","email":mail,"address":{"@type":"PostalAddress","streetAddress":"Kasteelstraat 27","postalCode":"9870","addressLocality":"Zulte","addressCountry":"BE"},"vatID":"BE0560690088","foundingDate":"2014-08-20","sameAs":[fb]}
 intro=f"""<div class="intro" aria-hidden="true"><div class="slate">
 <div class="front"><div>{mark()}{name()}</div></div>
 <div class="reverse">{photo(3651,"(max-width:760px) 90vw, 55vw",True)}</div>
 </div></div>""" if url=='/' else ''
 og=(f'<meta property="og:image" content="{site}/assets/de-vice.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:alt" content="Device Build, bouwbedrijf in Zulte. Onder het gebinte van Aula Amaru.">' if url=='/' else f'<meta property="og:image" content="{site}/beeld/{pic}.webp"><meta property="og:image:alt" content="{esc(alts[str(pic)])}">')
 title=esc(title+' | Device Build')
 target.write_text(f"""<!doctype html>
<html lang="nl-BE"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title><meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#23292b"><meta name="robots" content="noindex,follow">
<link rel="canonical" href="{site+url}"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:type" content="website"><meta property="og:locale" content="nl_BE"><meta property="og:site_name" content="Device Build"><meta property="og:url" content="{site+url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{esc(desc)}">{og}<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/manrope.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/style.css?v=4">
<script type="application/ld+json">{json.dumps(company,ensure_ascii=False)}</script>
<script>if(location.pathname==="/" && !matchMedia("(prefers-reduced-motion: reduce)").matches && (performance.getEntriesByType("navigation")[0]?.type==="reload" || !document.referrer.startsWith(location.origin+"/")) && !location.hash)document.documentElement.className="welcome"</script>
<script src="/assets/site.js?v=2" defer></script></head><body class="{kind}">{intro}{header(url)}<main id="inhoud">{body}</main>{footer(url)}<script data-feest="2026">(()=>{{
const [brand,bg,accent,copy]=["Device Build","132332","9fcaed","Samen bouwen aan een mooi 2027."];
const day=new Date().toLocaleDateString('sv-SE',{{timeZone:'Europe/Brussels'}});
if(day<'2026-12-24'||day>'2027-01-02'||window.top!==window||document.querySelector('#feest26,.pdm-noel')||!/^\\/(?:index\\.html?|nl|en|fr|de|es)?\\/?$/i.test(location.pathname))return;
const lang=document.documentElement.lang.slice(0,2).toLowerCase(),ny=day>='2027',key='feest26v2'+ny;let [x,y,z,close]=({{en:['Merry Christmas!','Happy New Year!',brand==='Marleo Tech'?copy:'Wishing you a bright and joyful 2027.','Close'],fr:['Joyeux Noël !','Bonne année !','Tous nos vœux de bonheur pour 2027.','Fermer'],de:['Frohe Weihnachten!','Frohes neues Jahr!','Alles Gute für 2027.','Schließen'],es:['¡Feliz Navidad!','¡Feliz año nuevo!','Nuestros mejores deseos para 2027.','Cerrar']}})[lang]||['Fijne feestdagen!','Gelukkig nieuwjaar!',copy,'Sluiten'];
if(day>'2026-12-26'&&!ny)x=({{en:'Happy holidays!',fr:'Joyeuses fêtes !',de:'Frohe Festtage!',es:'¡Felices fiestas!'}})[lang]||x;
const host=document.createElement('div');host.id='feest26';host.style.cssText='all:initial!important;position:fixed!important;inset:0!important;pointer-events:none!important;z-index:2147482000!important';
const root=host.attachShadow({{mode:'open'}});
root.innerHTML=`<style>
*{{box-sizing:border-box}}section{{pointer-events:auto;position:absolute;left:50%;bottom:max(24px,env(safe-area-inset-bottom));transform:translateX(-50%);width:min(434px,94vw);padding:19px 36px 20px 103px;border-radius:20px;overflow:hidden;color:#fff;background:radial-gradient(ellipse at 2% 5%,#${{accent}}45,transparent 58%),#${{bg}};box-shadow:0 12px 45px #0004,inset 0 0 0 1px #${{accent}}80;font:14px/1.35 system-ui;animation:open .6s ease-out}}strong{{font:600 clamp(21px,5.6vw,27px)/1.2 Georgia,serif;letter-spacing:-.6px;display:block;margin:4px 0}}small{{color:color-mix(in srgb,#${{accent}} 60%,white);font:700 10px/1.2 system-ui;letter-spacing:1.55px;text-transform:uppercase}}button{{position:absolute;top:0;right:0;width:38px;height:40px;border:none;background:none;pointer-events:auto;color:white;font:22px Arial;cursor:pointer}}button:hover{{color:#${{accent}}}}svg{{position:absolute;top:0;left:0;width:98px}}g{{animation:shine 3s ease-in-out infinite alternate}}i{{position:absolute;top:-12px;width:5px;height:5px;background:white;border-radius:50%;box-shadow:0 0 6px #${{accent}};animation:fall 8s linear both}}
@keyframes open{{from{{opacity:0;transform:translate(-50%,25px)}}}}@keyframes fall{{to{{transform:translate(24px,110vh);opacity:0}}}}@keyframes shine{{from{{opacity:.55}}}}
@media(max-width:450px){{section{{bottom:calc(68px + env(safe-area-inset-bottom));padding:15px 31px 16px 76px;font-size:13px}}svg{{width:74px}}small{{letter-spacing:1px;font-size:9px}}}}
@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}i{{display:none}}}}@media print{{section,i{{display:none}}}}</style>
<section aria-label="${{brand}}"><svg aria-hidden="true" viewBox="0 0 100 130"><defs><radialGradient id="glass" cx=".28" cy=".2" r=".8"><stop stop-color="#fff"/><stop offset=".23" stop-color="#${{accent}}"/><stop offset="1" stop-color="#${{bg}}"/></radialGradient><path id="star" d="M0 -9 Q1 -1 7 0 Q1 1 0 9 Q-1 1 -7 0 Q-1 -1 0 -9" fill="#ffe4a3"/></defs><path d="M39 0V43M77 0V20" stroke="#f8d48e"/><path stroke="#f8d48e" stroke-width="7" d="M34 43h10M74 19h6"/><circle cx="77" cy="33" r="12" fill="url(#glass)" stroke="#ffedbf"/><circle cx="39" cy="72" r="27" fill="url(#glass)" stroke="#ffe0a2"/><path stroke="#fff4cc" stroke-width="1.5" fill="none" d="M39 72v-17m-5 5 5 4 5-4"/>${{[60,120,180,240,300].map(a=>'<path transform="rotate('+a+' 39 72)" fill="none" stroke="#fff4cc" stroke-width="1.5" d="M39 72v-17m-5 5 5 4 5-4"/>').join('')}}<g><use href="#star" x="16" y="28"/><use href="#star" x="83" y="83"/><use href="#star" x="60" y="109"/></g></svg><small>${{brand}}</small><strong>${{ny?y:x}}</strong>${{z}}<button aria-label="${{close}}">&times;</button></section>`;
function hide(){{host.remove();try{{sessionStorage.setItem(key,'1')}}catch{{}}}}
root.querySelector('button').onclick=hide;
if(!document.querySelector('[class*="snowflake"],[id*="snow"],[class*="snowfall"]'))for(let j=0;j<28;j++){{const f=document.createElement('i');f.style.cssText='left:'+Math.random()*98+'%;opacity:'+(.35+Math.random()*.55)+';animation-delay:'+Math.random()*-8+'s;scale:'+(.45+Math.random());root.append(f)}}
const card=root.querySelector('section'),button=root.querySelector('button');const extra=document.createElement('style');extra.textContent='aside{{position:absolute;inset:0 0 auto;height:29px;overflow:hidden;background:radial-gradient(ellipse 52px 17px at 50% -6px,transparent 90%,#b58d57 94%,transparent 100%) 0 0/100px 20px repeat-x}}b{{position:absolute;width:6px;height:9px;top:10px;border-radius:50%;background:#ffefb6;box-shadow:0 0 5px #ffcb68,0 0 13px #ffbb55;animation:shine 1.8s infinite alternate}}b:nth-child(odd){{top:4px;background:#'+accent+';box-shadow:0 0 8px #'+accent+';animation-delay:-1s}}i{{animation-iteration-count:infinite}}section.mini{{width:auto;max-width:90vw;padding:9px 37px 9px 36px;cursor:pointer;font-size:0;white-space:nowrap}}section.mini strong{{font:600 16px Georgia;margin:0}}section.mini small{{display:none}}section.mini svg{{width:32px}}section.mini button{{height:36px}}@media(prefers-reduced-motion:reduce){{b{{animation:none}}}}@media print{{aside{{display:none}}}}';root.append(extra);const garland=document.createElement('aside');garland.setAttribute('aria-hidden','true');for(let j=0;j<90;j++){{const lamp=document.createElement('b');lamp.style.left=22+j*50+'px';garland.append(lamp)}}root.append(garland);let timer;function compact(){{card.classList.add('mini')}}function expand(){{card.classList.remove('mini');clearTimeout(timer);timer=setTimeout(compact,14000)}}card.onclick=expand;button.onclick=e=>{{e.stopPropagation();host.remove();clearTimeout(timer)}};function show(){{if(document.getElementById('feest26')||Date.now()>=Date.parse('2027-01-02T23:00:00Z'))return;if([...document.querySelectorAll('dialog[open],[aria-modal=true]')].some(e=>e.getClientRects().length&&getComputedStyle(e).visibility!=='hidden')){{setTimeout(show,1000);return}}document.body.append(host);expand();setTimeout(()=>host.remove(),Date.parse('2027-01-02T23:00:00Z')-Date.now())}}show();
}})()</script></body></html>""")
def card(p):
 labels=' '.join(S[i][0] for i in p['types'])
 subtitle=p['place'] or S[p['types'][0]][1]
 return f"""<a class="project" href="{entry(p)}" data-types="{labels}"><div class="crop">{photo(p['cover'])}<span>{icon('gallery')}Bekijk project</span></div><div><h3>{p['name']}</h3><span>{subtitle}</span></div></a>"""
def work(plist,cl=''):
 return f'<div class="works {cl}">'+''.join(map(card,plist))+'</div>'
def quote():
 return f"""<figure class="voice"><div class="frame"><div class="seal">{mark()}</div><blockquote>Dank aan Cederik Declercq van Device Build voor de totale ombouw tot uitvaartcentrum.</blockquote><figcaption><a href="{quote_source}" target="_blank" rel="noopener">Van den Abeele Uitvaart</a><span>Aula Akala, Nazareth</span></figcaption></div></figure>"""
def compare(before,after):
 return f"""<div class="compare"><div class="comparepane">{photo(after,"(max-width: 760px) 100vw, 65vw")}{photo(before,"(max-width: 760px) 100vw, 65vw",css="before")}
 <span class="lever"><span></span></span><span class="then">Voor</span><span class="now">Na</span>
 <input aria-label="Schuif om de werf en het resultaat te vergelijken" type="range" min="0" max="100" value="44"></div></div>"""
def showcase():
 feat=[P[i] for i in (3,0,1,2)]
 slides=''.join(f'<div class="slide{" active" if i==0 else ""}">{photo(p["cover"],"(max-width:760px) 90vw, 55vw",not i,defer=bool(i))}</div>' for i,p in enumerate(feat))
 controls=''.join(f'<button aria-label="Toon {p["name"]}" aria-pressed="{"false" if i else "true"}" data-link="{entry(p)}" data-name="{p["name"]}" data-loc="{p["place"] or "Nieuwbouw"}">{photo(p["cover"],small=True)}</button>' for i,p in enumerate(feat))
 return f"""<div class="showcase">
 <div class="plates">
 <a class="plates-main" href="{entry(feat[0])}" aria-label="Bekijk Aula Amaru"><div class="slides" aria-hidden="true">{slides}</div><span class="look">Bekijk project</span></a>
 <div class="thumbs" role="group" aria-label="Andere projecten">{controls}</div></div>
 <div class="legend">
 <a href="{entry(feat[0])}" class="caption"><strong>Aula Amaru</strong><span>Astene</span></a>
 <div class="progress"><span class="number">01</span><span class="track"><i></i></span><span>04</span><button aria-label="Diavoorstelling pauzeren" class="play"><i></i></button></div>
 </div></div>"""
def hero():
 return f"""<section class="hero" aria-label="Uitgelichte projecten">
 <div class="frame stage">
 <div class="statement">
 <div class="linework" aria-hidden="true">{mark()}</div>
 <h1>Nieuwbouw<br><em>&amp; renovatie</em></h1>
 <p>Van ruwbouw tot interieur. Device Build bouwt en verbouwt woningen en bedrijfsruimtes in en rond Zulte.</p>
 <div class="ctas">{button('/projecten/',icon('gallery')+'Onze projecten','light')}<a class="under" href="/diensten/">Onze diensten</a></div>
 </div>{showcase()}</div></section>"""
def services_panel():
 tiles=''.join(f'<a href="/diensten/{id}/" class="craft">{photo(n,"(max-width:700px) 50vw, 30vw")}<div>{icon(id)}<h3>{title}</h3></div></a>' for id,title,desc,n,*_ in S)
 return f'<section class="frame section fade"><div class="crafts"><div><h2>Onze<br> diensten</h2></div>{tiles}</div></section>'
def home():
 return hero()+services_panel()+f"""
 <section class="sand"><div class="frame section dual feature fade"><div>{tag('Astene, Deinze')}<h2>Van graanschuur<br> tot aula</h2><p class="lead">In Aula Amaru bleven de oude bakstenen en het houten gebinte in het zicht. Schuif over de foto om de ruimte tijdens en na de werken te bekijken.</p><a class="under" href="{entry(P[3])}">Bekijk de verbouwing</a></div>
 {compare(3653,3651)}</div></section>
 <section class="frame section fade"><div class="section-top"><h2>Meer projecten</h2>{button('/projecten/',icon('gallery')+'Alle projecten')}</div>
 {work([P[1],P[2],P[0]],'selected')}</section>
 <section class="ink"><div class="frame section dual story fade"><div class="crop">{photo(3637)}</div><div>{tag('Sinds 2014')}<h2>De-Vice uit Olsene</h2><p class="lead">Van een woning in rode baksteen tot een vroegere dancing die een nieuwe bestemming krijgt. Vanuit Olsene werkt Cederik Declercq voor gezinnen en ondernemers in de streek rond Zulte en Deinze.</p>{button('/over-ons/','Over Device Build','light')}</div></div></section>
 {quote()}"""
page('/','Algemene bouwwerken in Zulte','Nieuwbouw, renovatie, interieur, technieken en buitenaanleg in en rond Zulte. Ontdek de werven en afgewerkte projecten van Device Build.',home(),kind='home')
def top(mini,title,intro='',back=None):
 start=tag(mini) if not back else tag(f'<a href="{back}">{mini}</a>')
 return f'<div class="frame top">{start}<div class="section-top"><h1>{title}</h1>'+ (f'<p class="lead">{intro}</p>' if intro else '')+'</div></div>'
def covers(n):
 return f'<div class="frame banner"><div class="crop">{photo(n,"(max-width:900px) 90vw, 56vw",True)}</div></div>'
filters='<button aria-pressed="true" data-filter="all">Alle projecten</button>'+''.join(f'<button aria-pressed="false" data-filter="{s[0]}">{s[1]}</button>' for s in S)
page('/projecten/','Projecten en werfbeelden','Bekijk de projecten van Device Build, van nieuwbouwwoningen en bedrijfsgebouwen tot de verbouwing van Aula Akala en Orangerie Lalysse.',
 top('Portfolio','Onze projecten','Van de eerste graafwerken tot de laatste lichtpunten. Open een project en volg de verschillende stappen op de werf.')+f'<section class="frame section compact"><div class="filters" role="group" aria-label="Filter op werk">{filters}</div>'+work(P)+'</section>'+quote(),3651)
def lightbox():
 return f"""<dialog aria-label="Fotogalerij" id="viewer"><div class="viewerframe"><button id="leave" aria-label="Sluiten">{icon('close')}</button><img id="full" alt=""><p class="phototext"></p><div><button id="prev">Vorige</button><div class="count" aria-live="polite"></div><button id="next">Volgende</button></div></div></dialog>"""
def group(name,ids):
 pics=''.join(f'<a href="/beeld/{n}.webp" class="crop gallery-photo" aria-label="Vergroot foto. {esc(alts[str(n)])}">'+photo(n,'(max-width: 700px) 50vw, 32vw')+f'<span>{icon("expand")}</span></a>' for n in ids)
 return f'<section class="album"><h2>{name}</h2><div class="gallery">{pics}</div></section>'
for i,p in enumerate(P):
 compare_block=''
 if p.get('compare'):
  compare_block=f'<section class="sand"><div class="frame section dual feature fade"><div>{tag("Werf en resultaat")}<h2>Voor <em>en na.</em></h2><p>Schuif over het beeld om de twee fases te vergelijken.</p></div>{compare(*p["compare"])}</div></section>'
 details=''.join(f'<a href="/diensten/{S[j][0]}/">{icon(S[j][0])}{S[j][1]}</a>' for j in p["types"])
 body=top('Alle projecten',p["name"],p["lead"],'/projecten/')+covers(p["cover"])+f"""
 <section class="frame section dual bodyblock"><div>{tag(p['place'] or 'Project in beeld')}<h2>{p['title']}</h2><button class="share" type="button" hidden>{icon("share")}<span aria-live="polite">Deel dit project</span></button></div><div><p class="lead">{p['text']}</p><div class="scope">{details}</div></div></section>
 {compare_block}
 <div class="frame albums">{''.join(group(n,ids) for n,ids in p['groups'])}</div>{lightbox()}"""+(quote() if not i else '')+f"""
 <div class="more"><div class="frame section"><div class="section-top"><h2>Meer projecten</h2>{button('/projecten/','Alle projecten')}</div>{work([P[(i+j)%len(P)] for j in [1,2]])}</div></div>"""
 page(entry(p),p['name']+(' in '+p['place'] if p['place'] else ''),p['lead'],body,p['cover'])
page('/diensten/','Onze diensten','Wat doet Device Build? Ontdek de mogelijkheden voor nieuwbouw, renovatie, interieur, technieken en buitenaanleg.',
 top('Van ruwbouw tot afwerking','Onze diensten','Een volledige verbouwing of één onderdeel van de werf? Ontdek welk werk je aan ons kunt toevertrouwen.')+
 '<div class="frame service-tiles section compact">'+''.join(f'<a href="/diensten/{id}/" class="tile"><div class="crop">{photo(n)}</div><div><h2>{icon(id)}{title}</h2><p>{desc}</p></div></a>' for id,title,desc,n,*_ in S)+'</div>',3544)
for i,(id,title,desc,n,lead,items) in enumerate(S):
 parts=''.join(f'<div><h3>{name}</h3><p>{para}</p></div>' for name,para in items)
 url='/diensten/'+id+'/'
 body=top('Alle diensten',title,desc,'/diensten/')+covers(n)+f"""<section class="frame section dual detail"><div>{tag('In de praktijk')}<h2>{title} bij <em>De‑Vice.</em></h2><p class="lead">{lead}</p>{button('/contact/?dienst='+id,'Bespreek je plannen')}</div>
 <div class="steps">{parts}</div></section><section class="sand"><div class="frame section"><div class="section-top"><h2>Op de <em>werf.</em></h2>{button('/projecten/','Alle projecten')}</div>{work([p for p in P if i in p['types']][:2])}</div></section>"""
 page(url,title+' in Zulte',desc+' '+lead,body,n)
page('/over-ons/','Over ons','Maak kennis met Device Build uit Olsene, bij Zulte. Sinds 2014 actief in bouw en verbouwing.',top('Sinds 2014 in Zulte','Over De-Vice','Device Build is het bouwbedrijf van Cederik Declercq uit Olsene. We werken voor particulieren en ondernemingen in de streek rond Zulte en Deinze.')+covers(3637)+f"""
 <section class="frame section dual detail"><div>{tag('Onze werkwijze')}<h2>Hoe we <em>werken.</em></h2><p class="lead">De juiste plek voor een lichtpunt bepaal je vaak al voor er een plafond hangt. Daarom bekijken we de ruwbouw, technieken en inrichting samen.</p>{button('/diensten/','Onze diensten')}</div>
 <div class="steps"><div><h3>Je plannen</h3><p>Vertel ons over je gebouw, de ligging en wat je wilt veranderen. Een schets, een bestaand plan of enkele foto’s helpen bij dat eerste gesprek.</p></div><div><h3>De voorbereiding</h3><p>We bespreken welke werken je aan ons wilt toevertrouwen, wat er op de werf nodig is en hoe de verschillende stappen op elkaar aansluiten.</p></div><div><h3>De uitvoering</h3><p>Van de eerste doorvoeren voor leidingen tot het plaatsen van de verlichting werken we de afgesproken onderdelen af. Bij de oplevering lopen we die samen na.</p></div></div></section>
 <section class="sand"><div class="frame section dual feature"><div>{tag('Uitgelicht')}<h2>Een nieuwe <em>bestemming.</em></h2><p class="lead">In Nazareth werd de voormalige dancing Bel-Air omgebouwd tot Aula Akala. De foto’s tonen de oorspronkelijke dansvloer, de nieuwe indeling en het resultaat.</p><a class="under" href="{entry(P[0])}">Ontdek Aula Akala</a></div><div class="crop">{photo(3604)}</div></div></section>{quote()}""",3637)
contactlinks=f"""<div class="reach"><a href="tel:+3293295362">{icon('phone')}{tel}</a><a href="mailto:{mail}">{icon('email')}{mail}</a><a href="{esc(maps)}">{icon('pin')}<span>Kasteelstraat 27, 9870 Olsene (Zulte)<small>Open in Google Maps</small></span></a><a href="{esc(fb)}">{icon('fb')}De-Vice op Facebook</a></div>"""
page('/contact/','Contact','Bespreek je bouwplannen met Device Build in Zulte. Bel 09 329 53 62 of mail naar info@devicebuild.be.',top('Contact','Vertel ons over je project')+f"""
 <div class="frame section compact dual contact"><div><p class="lead">Heb je al een plan of enkele foto’s van de huidige situatie? Voeg ze gerust toe aan je e-mail. Vermeld ook de gemeente waar je wilt bouwen of verbouwen.</p>{contactlinks}</div>
 <form id="request" action="mailto:{mail}" enctype="text/plain" method="post">
 <h2>Stel je e-mail op</h2><label>Je naam<input name="naam" autocomplete="name" maxlength="100" required></label>
 <label>In welke gemeente ligt de werf?<input name="plaats" autocomplete="address-level2" maxlength="120" required></label>
 <label>Type werken<select name="dienst"><option value="">Nog te bespreken</option>{''.join(f'<option value="{s[0]}">{s[1]}</option>' for s in S)}</select></label>
 <label>Je plannen<textarea name="bericht" rows="3" maxlength="1000" required></textarea></label>
 <p>Je verstuurt het bericht zelf vanuit je mailapp. De website bewaart je gegevens niet.</p>
 <button class="btn">Open mijn mailapp</button><div id="fallback" hidden><p>Geen mailapp geopend? Kopieer je bericht en mail het naar {mail}.</p><button class="under" type="button" id="copy">Kopieer bericht</button><textarea readonly aria-label="E-mailtekst" rows="5"></textarea></div></form></div>""",3528)
for (url,label),sections in zip(links,articles,strict=True):
 page(url,label,label+' van Device Build BV in Zulte.',top('Device Build BV',label)+'<article class="frame article">'+''.join(f'<h2>{h}</h2><p>{body}</p>' for h,body in sections)+'</article>')
page('/404.html','Pagina niet gevonden','De gevraagde pagina bestaat niet.',top('404','Pagina niet <em>gevonden.</em>')+'<div class="frame section compact">'+button('/','Naar de startpagina')+'</div>')
(pub/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>')
(pub/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+site+'/sitemap.xml\n')
print(f"{len(urls)} pagina’s plus foutpagina")

