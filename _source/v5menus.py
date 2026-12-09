# Ten menu styles on version 5, to try one by one (Houssem, 8 Dec 2026).
# The page is version 5 as it is; only the menu changes. A small switcher at the bottom picks the style.
# Writes ../v5/menus/index.html (not indexed). Run after v5.py.
import os
import v5
from menu_core import THUMB_JS
from v5 import e, VZ, WORK, CSS, JS, hero, work, services, why, process, pricing, faq, contact, foot
from cases import HERO_BTN, CTA_NOTE

LINKS = [("Work", "#work", 0), ("Services", "#services", 3), ("Process", "#process", 7),
         ("Pricing", "#pricing", 6), ("Questions", "#questions", 1), ("Free review", "#contact", 2)]
STYLES = ["Morphing menu", "Drops from the top", "Layers of colour", "Side drawer that pushes the page",
          "Grows from the bottom bar", "Classic drawer from the button", "Diagonal", "Pill that stretches",
          "Page drop", "Push down"]

burger = '<span class="bg" aria-hidden="true"><i></i><i></i></span>'
nav = '''<header class="nav"><a class="brand" href="#top">Loose Ends</a>
<nav class="links" aria-label="Sections">%s</nav>
<div class="nr"><button class="mbtn" type="button" aria-controls="menu" aria-expanded="false">%s<span>Menu</span></button>
<a class="btn sm cta" href="#contact"><span class="l">%s</span><span class="s">Free review</span></a></div></header>''' % (
    "".join('<a href="%s">%s</a>' % (h, e(t)) for t, h, _ in LINKS[:5]), burger, e(HERO_BTN))

bbar = '''<div class="bbar" id="bbar"><button class="mbtn" type="button" aria-controls="menu" aria-expanded="false">%s<span>Menu</span></button>
<a class="btn sm" href="#contact">Free review</a></div>''' % burger

figs = "".join('<figure class="mf%s" data-k="%d"><div class="mfv">%s</div><figcaption>Fig. %02d &middot; %s</figcaption></figure>'
               % (" on" if i == 0 else "", i, VZ.get(k, ""), i + 1, e(WORK[k]["kind"])) for i, (_, _, k) in enumerate(LINKS))
links = "".join('<a href="%s" data-k="%d" style="--i:%d"><small>%02d</small><span>%s</span></a>' % (h, i, i, i + 1, e(t))
                for i, (t, h, _) in enumerate(LINKS))
def sheets(brand, links=LINKS):
    """Menu style 9: each section as a small page. The script fills each sheet with a live miniature of its section;
    the drawing is the fallback without script. Number and name sit under the sheet, like a label."""
    return "".join('<a class="pg" href="%s" data-k="%d" style="--i:%d"><span class="sheet"><span class="pgv" aria-hidden="true">%s</span></span>'
                   '<span class="sh-t"><small>%02d</small>%s</span></a>'
                   % (h, i, i, VZ.get(k, ""), i + 1, e(t)) for i, (t, h, k) in enumerate(links))
cards = sheets("Loose Ends")

menu = '''<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="scrim" data-close></div>
  <div class="lay" aria-hidden="true"><b></b><b></b></div>
  <div class="mp">
    <div class="mtop"><span class="brand">Loose Ends</span><button class="mclose" type="button" data-close>Close <i aria-hidden="true"></i></button></div>
    <div class="mbody"><nav class="ml" aria-label="Menu">%s</nav><div class="mimg" aria-hidden="true">%s</div></div>
    <div class="mpages">%s</div>
    <div class="mfoot"><a class="btn" href="#contact">%s</a><span>%s</span></div>
  </div>
</div>''' % (links, figs, cards, e(HERO_BTN), e(CTA_NOTE))

picker = '''<div class="pick" id="pick" aria-label="Menu style"><button type="button" data-d="-1" aria-label="Previous style">&#8249;</button>
<p><small>Menu style <b id="pn">1</b> of %d</small><span id="pl">%s</span></p>
<button type="button" data-d="1" aria-label="Next style">&#8250;</button><button type="button" class="po" id="po">Open</button></div>''' % (len(STYLES), e(STYLES[0]))

MCSS = r'''
html{scrollbar-gutter:stable}
:root{--io:cubic-bezier(.76,0,.24,1);--bounce:cubic-bezier(.34,1.42,.5,1);--dw:min(460px,88vw);--ph:min(72vh,620px)}
.nav{z-index:50}
.nr{display:flex;align-items:center;gap:8px}
.mbtn{display:inline-flex;align-items:center;gap:10px;height:42px;padding:0 16px 0 14px;border-radius:3px;border:1px solid rgba(27,32,28,.18);background:transparent;color:var(--ink);font:500 14px Archivo,sans-serif;cursor:pointer;transition:background .3s}
.mbtn:hover{background:rgba(27,32,28,.06)}
.bg{display:grid;gap:4px;width:16px}.bg i{display:block;height:1.5px;background:currentColor;border-radius:2px;transition:transform .5s var(--io)}
.mo .bg i:first-child{transform:translateY(2.75px) rotate(45deg)}.mo .bg i:last-child{transform:translateY(-2.75px) rotate(-45deg)}
.cta .s{display:none}
.links{display:none}
@media(max-width:600px){.cta .l{display:none}.cta .s{display:inline}.nav .brand{font-size:16px}.mbtn{padding:0 12px}}

/* the page sits in .app, which is held still while the menu is open so it can be moved as one piece */
.app{position:relative}.site{position:relative;background:var(--paper)}
.mfix .app{position:fixed;inset:0;overflow:hidden;z-index:45;background:var(--paper)}
.app{transform-origin:50% 0;transition:transform .9s var(--io),border-radius .9s var(--io),box-shadow .9s var(--io)}
.app::after{content:"";position:absolute;inset:0;z-index:60;background:rgba(15,18,16,.4);opacity:0;pointer-events:none;transition:opacity .8s var(--io)}

/* the menu: hidden until opened */
.menu{position:fixed;inset:0;z-index:70;visibility:hidden;pointer-events:none;transition:visibility 0s linear 1.1s}
.mo .menu{visibility:visible;pointer-events:auto;transition-delay:0s}
.scrim{position:absolute;inset:0;background:rgba(15,18,16,.45);opacity:0;transition:opacity .6s var(--io);display:none}
.lay,.mpages{display:none}
.mp{position:absolute;inset:0;display:flex;flex-direction:column;padding:22px clamp(20px,4vw,56px) clamp(20px,3vw,36px);background:var(--navy);color:var(--paper);overflow:hidden}
.mtop{display:flex;justify-content:space-between;align-items:center;min-height:42px}
.mtop .brand{font-size:18px}
.mclose{display:inline-flex;align-items:center;gap:10px;height:42px;padding:0 16px;border-radius:3px;border:1px solid currentColor;background:transparent;color:inherit;font:500 14px Archivo,sans-serif;cursor:pointer;opacity:.9}
.mclose i{position:relative;width:12px;height:12px}.mclose i::before,.mclose i::after{content:"";position:absolute;left:0;right:0;top:5px;height:1.5px;background:currentColor;transform:rotate(45deg)}.mclose i::after{transform:rotate(-45deg)}
.mbody{flex:1;min-height:0;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:clamp(24px,5vw,80px);align-items:center}
.ml{display:grid}
.ml a{display:flex;align-items:baseline;gap:18px;text-decoration:none;padding:6px 0;font-family:Fraunces,serif;font-weight:300;letter-spacing:-.025em;line-height:1.02;font-size:clamp(2.2rem,min(5.4vw,8.4vh),5rem)}
.ml a small{font:500 12px Archivo,sans-serif;letter-spacing:.14em;opacity:.55;min-width:22px}
.ml a span{position:relative;transition:transform .5s var(--ease),opacity .4s}
.ml:hover a span{opacity:.45}.ml a:hover span,.ml a:focus-visible span{opacity:1;transform:translateX(10px)}
.mimg{position:relative;aspect-ratio:595/476;width:100%;max-height:62vh;justify-self:end}
.mf{position:absolute;inset:0;margin:0;display:flex;flex-direction:column;gap:12px;opacity:0;transform:scale(.97);transition:opacity .5s var(--ease),transform .7s var(--ease)}
.mf.on{opacity:1;transform:none}
.mfv{flex:1;min-height:0;border-radius:16px;background:var(--paper2);overflow:hidden;clip-path:inset(0 0 100% 0 round 16px);transition:clip-path .7s var(--io)}
.mf.on .mfv{clip-path:inset(0 0 0 0 round 16px)}
.mfv svg{width:100%;height:100%;display:block}.mfv .d{opacity:1;transform:none}
.mf figcaption{font-size:12px;letter-spacing:.04em;opacity:.65}
.mfoot{display:flex;align-items:center;gap:18px;flex-wrap:wrap;padding-top:18px;border-top:1px solid rgba(233,231,222,.16);font-size:14px}
.mfoot span{opacity:.7}
.mp .btn{background:var(--paper);color:var(--ink);border-color:var(--paper)}

/* content arrives after the shape, and leaves first */
.mtop,.ml a,.mimg,.mfoot,.pg{opacity:0;transform:translateY(26px);transition:opacity .25s,transform .3s var(--ease)}
.mo .mtop,.mo .ml a,.mo .mimg,.mo .mfoot,.mo .pg{opacity:1;transform:none;transition:opacity .6s var(--ease),transform .9s var(--ease);transition-delay:calc(var(--cd,.35s) + var(--i,0) * 55ms)}
.mo .mimg{transition-delay:calc(var(--cd,.35s) + 120ms)}.mo .mfoot{transition-delay:calc(var(--cd,.35s) + 360ms)}

/* light panels */
[data-m="2"] .mp,[data-m="4"] .mp,[data-m="6"] .mp,[data-m="8"] .mp{background:var(--paper);color:var(--ink)}
[data-m="6"] .mp{background:var(--paper2)}
[data-m="2"] .mfoot,[data-m="4"] .mfoot,[data-m="6"] .mfoot,[data-m="8"] .mfoot{border-color:var(--rule)}
[data-m="2"] .mp .btn,[data-m="4"] .mp .btn,[data-m="6"] .mp .btn,[data-m="8"] .mp .btn{background:var(--ink);color:var(--paper);border-color:var(--ink)}
[data-m="2"] .mfv,[data-m="4"] .mfv,[data-m="8"] .mfv{background:var(--paper2)}[data-m="6"] .mfv{background:var(--paper)}

/* 1. morphing menu: the menu bar itself grows into the panel */
[data-m="1"] .mp{clip-path:inset(var(--nt) var(--nr) var(--nb) var(--nl) round 30px);transition:clip-path .8s var(--io) .12s}
.mo[data-m="1"] .mp{clip-path:inset(10px round 22px);transition-delay:0s}
[data-m="1"] .mp{padding-top:32px}

/* 2. drops from the top with a little bounce */
[data-m="2"] .scrim{display:block}.mo[data-m="2"] .scrim{opacity:1}
[data-m="2"] .mp{top:-80px;bottom:auto;height:calc(min(92vh,780px) + 80px);padding-top:102px;border-radius:0 0 28px 28px;box-shadow:0 30px 80px -30px rgba(0,0,0,.4);transform:translateY(-100%);transition:transform .55s var(--io) .1s}
.mo[data-m="2"] .mp{transform:none;transition:transform 1.05s var(--bounce) 0s}
[data-m="2"]{--cd:.3s}

/* 3. layers of colour come down, the last one holds the menu */
[data-m="3"] .lay{display:block;position:absolute;inset:0}
[data-m="3"] .lay b{position:absolute;inset:0;transform:translateY(-101%);transition:transform .7s var(--io)}
[data-m="3"] .lay b:first-child{background:var(--door);transition-delay:.24s}[data-m="3"] .lay b:last-child{background:var(--sand);transition-delay:.12s}
[data-m="3"] .mp{background:var(--ink);transform:translateY(-101%);transition:transform .7s var(--io) 0s}
.mo[data-m="3"] .lay b,.mo[data-m="3"] .mp{transform:none}
.mo[data-m="3"] .lay b:first-child{transition-delay:0s}.mo[data-m="3"] .lay b:last-child{transition-delay:.1s}.mo[data-m="3"] .mp{transition-delay:.2s}
[data-m="3"]{--cd:.6s}

/* 4. a drawer from the right pushes the page aside */
[data-m="4"] .mp{left:auto;width:var(--dw);transform:translateX(100%);transition:transform .85s var(--io)}
.mo[data-m="4"] .mp{transform:none}
.mo[data-m="4"] .app{transform:translateX(calc(-1 * var(--dw)))}
.mo[data-m="4"] .app::after,.mo[data-m="7"] .app::after,.mo[data-m="9"] .app::after,.mo[data-m="10"] .app::after{opacity:1;pointer-events:auto;cursor:pointer}
[data-m="4"],[data-m="6"]{--cd:.4s}

/* narrow panels: links over a smaller picture */
[data-m="4"] .mbody,[data-m="6"] .mbody{grid-template-columns:1fr;align-content:center;gap:28px}
[data-m="4"] .ml a{font-size:clamp(2rem,min(3.4vw,6vh),3rem)}
[data-m="4"] .mimg,[data-m="6"] .mimg{justify-self:start;width:min(100%,340px);max-height:30vh}

/* 5. the bar at the bottom grows into the menu */
.bbar{display:none}
[data-m="5"] .bbar{display:flex;position:fixed;z-index:65;left:50%;bottom:18px;transform:translateX(-50%);align-items:center;gap:6px;padding:6px;border-radius:999px;background:var(--ink);color:var(--paper);box-shadow:0 14px 40px -12px rgba(0,0,0,.45)}
[data-m="5"] .bbar .mbtn{color:var(--paper);border-color:rgba(233,231,222,.25)}
[data-m="5"] .bbar .btn{background:var(--paper);color:var(--ink);border-color:var(--paper)}
[data-m="5"] .nav .mbtn{display:none}
[data-m="5"] .mp{clip-path:inset(var(--bt) var(--br) var(--bb) var(--bl) round 30px);transition:clip-path .85s var(--io) .12s;justify-content:flex-end}
.mo[data-m="5"] .mp{clip-path:inset(10px round 22px);transition-delay:0s}
[data-m="5"] .mbody{flex:0 1 auto;padding:clamp(20px,4vh,48px) 0}
[data-m="5"] .mtop{order:-1;margin-bottom:auto}
[data-m="5"] .ml a,[data-m="5"] .mimg,[data-m="5"] .mfoot{transform:translateY(-22px)}
.mo[data-m="5"] .ml a,.mo[data-m="5"] .mimg,.mo[data-m="5"] .mfoot{transform:none}

/* 6. a classic drawer that grows out of the menu button */
[data-m="6"] .scrim{display:block}.mo[data-m="6"] .scrim{opacity:1}
[data-m="6"] .mp{left:auto;width:min(620px,100vw);clip-path:circle(0px at var(--cx) var(--cy));transition:clip-path .8s var(--io) .1s}
.mo[data-m="6"] .mp{clip-path:circle(150vmax at var(--cx) var(--cy));transition:clip-path 1.1s var(--io) 0s}
[data-m="6"] .ml a{font-size:clamp(2.2rem,min(4.4vw,7vh),3.8rem);letter-spacing:-.01em;padding:4px 0}
[data-m="6"] .ml a small{font-family:Fraunces,serif;font-weight:400;font-size:15px;letter-spacing:0}

/* 7. the page moves down on a diagonal and the menu follows */
[data-m="7"] .mp{background:transparent;padding-bottom:22vh}
.mo[data-m="7"] .app{transform:translate(9vw,80vh) rotate(5deg);border-radius:22px;box-shadow:0 -30px 80px -20px rgba(0,0,0,.5)}
[data-m="7"] .app{transform-origin:0 0}
[data-m="7"] .ml a,[data-m="7"] .mimg{transform:translate(-60px,-80px) rotate(-3deg)}
.mo[data-m="7"] .ml a,.mo[data-m="7"] .mimg{transform:none}
[data-m="7"] .mimg{max-height:44vh}[data-m="7"] .ml a{font-size:clamp(2rem,min(4.6vw,6.4vh),4.2rem)}[data-m="7"] .mfoot{border:0;padding-top:8px}[data-m="7"] .mfoot span{display:none}
[data-m="7"]{--cd:.45s}

/* 8. a small pill at the top stretches into the whole menu */
[data-m="8"] .nav{width:auto;gap:14px;padding:0 6px 0 20px;height:54px}
[data-m="8"] .nav .cta{display:none}
[data-m="8"] .mp{clip-path:inset(var(--nt) var(--nr) var(--nb) var(--nl) round 999px);transition:clip-path .85s var(--io) .12s}
.mo[data-m="8"] .mp{clip-path:inset(0 round 0);transition-delay:0s}

/* 9. page drop: the page goes down, the other pages sit above it */
[data-m="9"] .mp{background:transparent}
[data-m="9"] .mbody,[data-m="9"] .mfoot{display:none}
[data-m="9"] .mpages{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);gap:14px;margin-top:22px}
.pg{display:block;text-decoration:none;color:var(--paper)}
[data-m="9"] .pg{transform:translateY(-70vh)}
.mo[data-m="9"] .pg{transform:none;transition:opacity .4s,transform 1s var(--bounce);transition-delay:calc(.25s + var(--i) * 60ms)}
.sheet{display:block;position:relative;aspect-ratio:3/4;overflow:hidden;background:var(--paper);border-radius:2px;
  box-shadow:0 1px 0 rgba(0,0,0,.25),0 22px 40px -22px rgba(0,0,0,.7);transition:transform .5s var(--ease)}
.pgv{position:absolute;inset:0;display:flex;align-items:center;padding:14px}
.pgv svg{width:100%;height:auto;display:block}.pgv .d{opacity:1;transform:none}
.pgv.th{display:block;padding:0}
.thw{position:absolute;top:0;left:0;transform-origin:0 0;pointer-events:none;color:var(--ink);font:400 16px/1.55 Archivo,system-ui,sans-serif;letter-spacing:0;text-align:left}
.thw *{transition:none!important;animation:none!important}
.thw .rv,.thw .ld,.thw .fi,.thw .pv .d{opacity:1!important;transform:none!important}
.sh-t{display:flex;align-items:baseline;gap:12px;margin-top:12px;padding-top:10px;border-top:1px solid rgba(233,231,222,.22);
  font-family:"Familjen Grotesk",Fraunces,serif;font-weight:500;letter-spacing:-.02em;font-size:clamp(1.05rem,1.4vw,1.35rem);line-height:1.1;color:var(--paper)}
.sh-t small{font:500 11px/1 Archivo,sans-serif;letter-spacing:.06em;color:rgba(233,231,222,.55);font-variant-numeric:tabular-nums}
.pg:hover .sheet,.pg:focus-visible .sheet{transform:translateY(-6px)}
.pg:focus-visible{outline:none}.pg:focus-visible .sheet{outline:2px solid var(--paper);outline-offset:4px}
.mo[data-m="9"] .app{transform:translateY(var(--drop,64vh)) scale(.84);border-radius:22px;box-shadow:0 -30px 80px -20px rgba(0,0,0,.6)}

/* 10. the whole page moves down and shows the links underneath */
[data-m="10"] .menu{z-index:40}
[data-m="10"] .mp{bottom:auto;height:var(--ph);background:var(--ink)}
[data-m="10"] .mbody{grid-template-columns:minmax(0,1.3fr) minmax(0,1fr)}
[data-m="10"] .ml a{font-size:clamp(2rem,min(4.4vw,6.6vh),4rem)}
[data-m="10"] .mfoot{display:none}
.mo[data-m="10"] .app{transform:translateY(var(--ph));border-radius:22px 22px 0 0;box-shadow:0 -20px 60px -20px rgba(0,0,0,.5)}
[data-m="10"]{--cd:.3s}
html{background:var(--paper)}.mfix[data-m="3"],.mfix[data-m="7"],.mfix[data-m="9"],.mfix[data-m="10"]{background:var(--ink)}.mfix[data-m="6"]{background:var(--paper2)}
.mfix[data-m="4"] body,.mfix[data-m="7"] body,.mfix[data-m="9"] body,.mfix[data-m="10"] body{background:var(--ink)}

/* the switcher, for trying the styles */
.pick{position:fixed;z-index:100;right:16px;bottom:16px;display:flex;align-items:center;gap:4px;padding:6px;border-radius:16px;background:#fff;color:var(--ink);box-shadow:0 12px 40px -10px rgba(0,0,0,.35);font-size:14px;max-width:calc(100vw - 32px)}
.pick button{width:38px;height:38px;border-radius:10px;border:0;background:var(--paper);font:400 22px/1 Archivo,sans-serif;cursor:pointer;color:var(--ink)}
.pick p{display:grid;padding:0 10px;min-width:0;width:230px}.pick small{font-size:11px;color:var(--soft)}.pick span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-weight:500}
.pick .po{width:auto;padding:0 14px;background:var(--ink);color:var(--paper);font-size:14px;font-weight:500}
[data-m="5"] .bbar{bottom:84px}
[data-m="4"] .mp,[data-m="6"] .mp{padding-bottom:84px}
@media(max-width:600px){.pick{left:8px;right:8px;bottom:8px;max-width:none}.pick p{flex:1;width:auto}[data-m="5"] .bbar{bottom:76px}.mp{padding-bottom:76px!important}[data-m="2"] .mp{padding-bottom:76px!important}}

@media(max-width:820px){
  .mp{padding:16px 18px 18px}
  .mbody{grid-template-columns:1fr;align-content:center}
  .mimg{display:none}
  .ml a{font-size:clamp(2.1rem,10.5vw,3rem);padding:5px 0}
  [data-m="10"] .mbody{grid-template-columns:1fr}[data-m="10"] .ml a{font-size:clamp(1.6rem,7.4vw,2.2rem);padding:2px 0}
  [data-m="10"]{--ph:min(66vh,480px)}
  [data-m="9"] .mpages{grid-auto-columns:42%;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:10px}
  [data-m="9"] .pg{scroll-snap-align:start}
  .mo[data-m="9"] .app{transform:translateY(var(--drop,58vh)) scale(.86)}
  .mo[data-m="7"] .app{transform:translate(12vw,74vh) rotate(6deg)}
  [data-m="7"] .mp{padding-bottom:28vh!important}.mo[data-m="7"] .app{transform:translate(12vw,80vh) rotate(6deg)}
}
@media(prefers-reduced-motion:reduce){.app,.mp,.lay b,.ml a,.mimg,.mfoot,.mtop,.pg,.scrim{transition-duration:.01s!important;transition-delay:0s!important}}
.nt,.nt *{transition:none!important}
'''

MJS = r'''<script>(function(){
var H=document.documentElement,app=document.getElementById('app'),site=document.getElementById('site'),menu=document.getElementById('menu'),
  nav=document.querySelector('.nav'),bbar=document.getElementById('bbar'),btns=[].slice.call(document.querySelectorAll('.mbtn')),
  NAMES=NAMESHERE,OUT=[0,950,700,1000,900,950,950,1000,950,1000,900],open=false,sy=0,tm=0,last=null;
var q=new URLSearchParams(location.search),m=Math.min(10,Math.max(1,parseInt(q.get('m'))||1));
function px(v){return Math.round(v)+'px'}
function vars(){var r=nav.getBoundingClientRect(),W=innerWidth,Hh=innerHeight,s=menu.style;
  s.setProperty('--nt',px(r.top));s.setProperty('--nl',px(r.left));s.setProperty('--nr',px(W-r.right));s.setProperty('--nb',px(Hh-r.bottom));
  if(m===5){var b=bbar.getBoundingClientRect();s.setProperty('--bt',px(b.top));s.setProperty('--bl',px(b.left));s.setProperty('--br',px(W-b.right));s.setProperty('--bb',px(Hh-b.bottom));}
  var mb=nav.querySelector('.mbtn').getBoundingClientRect(),dw=Math.min(620,W);s.setProperty('--cx',px(mb.left+mb.width/2-(W-dw)));s.setProperty('--cy',px(mb.top+mb.height/2));}
function setM(n,keep){m=n;H.setAttribute('data-m',m);document.getElementById('pn').textContent=m;document.getElementById('pl').textContent=NAMES[m-1];
  history.replaceState(null,'','?m='+m);requestAnimationFrame(vars);}
function show(k){[].forEach.call(menu.querySelectorAll('.mf'),function(f){f.classList.toggle('on',+f.dataset.k===k)});}
function doOpen(kb){if(open)return;open=true;clearTimeout(tm);last=document.activeElement;sy=scrollY;vars();
  H.classList.add('mfix');site.style.marginTop=-sy+'px';btns.forEach(function(b){b.setAttribute('aria-expanded','true')});show(0);
  requestAnimationFrame(function(){requestAnimationFrame(function(){H.classList.add('mo');if(kb)setTimeout(function(){var a=menu.querySelector(m===9?'.pg':'.ml a');if(a)a.focus({preventScroll:true});},450);});});
  document.getElementById('po').textContent='Close';}
function doClose(toY,instant){if(!open)return;open=false;var y=toY==null?sy:toY;if(toY!=null)site.style.marginTop=-y+'px';
  if(instant)H.classList.add('nt');H.classList.remove('mo');btns.forEach(function(b){b.setAttribute('aria-expanded','false')});document.getElementById('po').textContent='Open';
  function done(){H.classList.remove('mfix');site.style.marginTop='';scrollTo({top:y,behavior:'instant'});H.classList.remove('nt');if(last&&toY==null)last.focus({preventScroll:true});}
  if(instant)done();else tm=setTimeout(done,OUT[m]);}
function target(h){var el=document.querySelector(h);if(!el)return 0;var y=0;while(el&&el!==site){y+=el.offsetTop;el=el.offsetParent;}return Math.max(0,y-(h==='#top'?0:90));}
btns.forEach(function(b){b.addEventListener('click',function(ev){open?doClose():doOpen(ev.detail===0);});});
document.getElementById('po').addEventListener('click',function(){open?doClose():doOpen(false);});
[].forEach.call(document.querySelectorAll('.pick [data-d]'),function(b){b.addEventListener('click',function(){var was=open;doClose(null,true);
  setM((m+9+(+b.dataset.d))%10+1);if(was)setTimeout(doOpen,60);});});
menu.addEventListener('click',function(ev){var c=ev.target.closest('[data-close]');if(c){doClose();return;}
  var a=ev.target.closest('a[href^="#"]');if(a){ev.preventDefault();doClose(target(a.getAttribute('href')));}});
[].forEach.call(menu.querySelectorAll('.ml a,.pg'),function(a){var k=+a.dataset.k;a.addEventListener('mouseenter',function(){show(k)});a.addEventListener('focus',function(){show(k)});});
app.addEventListener('click',function(ev){if(open){ev.preventDefault();ev.stopPropagation();doClose();}},true);
document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&open)doClose();});
addEventListener('resize',function(){if(!open)vars();});
setM(m);
})();</script>'''.replace("NAMESHERE", repr(STYLES).replace("'", '"'))

doc = '''<!doctype html><html lang="en" data-m="1"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Loose Ends | Menu styles</title><meta name="robots" content="noindex,nofollow">
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%s%s</style></head><body>
<div class="app" id="app">
%s
<div class="site" id="site"><main>%s%s%s%s%s%s%s%s</main>
%s</div>
</div>
%s
%s
%s
%s
%s
</body></html>''' % (CSS, MCSS, nav, hero, work, services, why, process, pricing, faq, contact, foot, bbar, menu, picker, JS, MJS + THUMB_JS)

os.makedirs("../v5/menus", exist_ok=True)
open("../v5/menus/index.html", "w").write(doc)
print("menus ok", len(doc))

# ── /v5/ with the chosen menu (Houssem chose style 9, page drop, on 8 Dec 2026) ──
from menu_core import keep, MENU_JS
CHOSEN = 9
# The chosen page gets a flat menu bar across the top, with a rule under it, in place of the floating pill.
NAV_FLAT = '''
/* the menu as a typed line, like a studio archive (direction A, 9 Dec 2026) */
.nav{top:0;left:0;right:0;transform:none;width:auto;height:36px;border-radius:0;padding:0 14px;gap:24px;background:var(--paper);box-shadow:none;
  font:400 13px/1 "Courier New",Courier,monospace}
.nav .brand{font:inherit;font-weight:700;letter-spacing:0}
.nav .links{gap:0;margin-right:auto;margin-left:clamp(24px,12vw,220px)}
.nav .links a{font:inherit;color:var(--ink)}.nav .links a + a::before{content:", ";color:var(--ink)}
.nav .links a:hover{text-decoration:underline;text-underline-offset:3px}
.nav .nr{gap:20px}
.nav .mbtn{height:28px;padding:0;border:0;border-radius:0;background:none;font:inherit;gap:8px}.nav .mbtn:hover{background:none;text-decoration:underline;text-underline-offset:3px}
.nav .btn.sm.cta{height:28px;padding:0;border:0;border-radius:0;background:none;color:var(--ink);font:inherit;text-decoration:underline;text-underline-offset:3px}
.nav .btn.sm.cta .l{display:none}.nav .btn.sm.cta .s{display:inline}
'''
CLOSE_MS = [950, 700, 1000, 900, 950, 950, 1000, 950, 1000, 900]
menu_one = '''<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="mp">
    <div class="mtop"><span class="brand">Loose Ends</span><button class="mclose" type="button" data-close>Close <i aria-hidden="true"></i></button></div>
    <nav class="mpages" aria-label="Menu">%s</nav>
  </div>
</div>''' % cards
one = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Loose Ends | Version 5</title><meta name="robots" content="noindex,nofollow">
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%s
%s</style></head><body>
<div class="app" id="app">
%s
<div class="site" id="site"><main>%s%s%s%s%s%s%s%s</main>
%s</div>
</div>
%s
%s
%s
</body></html>''' % (CSS, keep(MCSS, CHOSEN) + NAV_FLAT, nav, hero, work, services, why, process, pricing, faq, contact, foot, menu_one, JS,
                     MENU_JS.replace("CLOSEMS", str(CLOSE_MS[CHOSEN - 1])) + THUMB_JS)
open("../v5/index.html", "w").write(one)
print("v5 ok (menu %d)" % CHOSEN, len(one))
