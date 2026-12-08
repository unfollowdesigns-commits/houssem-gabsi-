# The ten menu styles, saved one by one as standalone templates (Houssem, 8 Dec 2026).
# Writes ../menus/: a preview page of all ten, one folder per style (each file holds only its own code),
# the two typefaces, and a zip of the whole folder. Not indexed. Run after v5menus.py.
import os, re, shutil, zipfile
import v5menus
from v5menus import MCSS, STYLES, e
from v5 import VZ

OUT = "../menus"
SLUGS = ["%02d-%s" % (i + 1, re.sub(r"[^a-z]+", "-", n.lower()).strip("-")) for i, n in enumerate(STYLES)]
CLOSE_MS = [950, 700, 1000, 900, 950, 950, 1000, 950, 1000, 900]
LINKS = [("Work", "#work", 0), ("Services", "#services", 3), ("Process", "#process", 7),
         ("Pricing", "#pricing", 6), ("Questions", "#questions", 1), ("Contact", "#contact", 2)]
HOW = ["The menu bar grows into a large panel. Each link shows its own picture.",
       "A light panel drops from the top with a small bounce.",
       "Three layers of colour come down, one after another. The last one holds the menu.",
       "A drawer comes in from the right and pushes the page aside.",
       "A bar at the bottom of the screen grows into the full menu.",
       "A drawer grows out of the menu button, with the links in a classic serif.",
       "The page slides down on a diagonal and the links follow.",
       "A small pill at the top stretches into the whole screen.",
       "The page drops down, and the other pages sit above it as cards.",
       "The whole page moves down and shows the links underneath."]

# ── keep only the rules one style needs ──
def rules(css):
    out, i = [], 0
    while True:
        j = css.find("{", i)
        if j < 0:
            return out
        sel = css[i:j].strip()
        if sel.startswith("@"):
            depth, k = 1, j + 1
            while depth:
                depth += {"{": 1, "}": -1}.get(css[k], 0)
                k += 1
            out.append((sel, rules(css[j + 1:k - 1])))
            i = k
        else:
            k = css.find("}", j)
            out.append((sel, css[j + 1:k].strip()))
            i = k + 1

def keep(css, n):
    def walk(rs):
        res = []
        for sel, body in rs:
            if isinstance(body, list):
                inner = walk(body)
                if inner:
                    res.append("%s{%s}" % (sel, "".join(inner)))
                continue
            kept = []
            for s in sel.split(","):
                s = s.strip()
                if ".pick" in s or ".nt" in s:
                    continue
                ms = re.findall(r'\[data-m="(\d+)"\]', s)
                if ms and ms[0] != str(n):
                    continue
                s = re.sub(r'\[data-m="\d+"\]', "", s).strip()
                kept.append(s or ":root")
            if kept:
                res.append("%s{%s}" % (",".join(dict.fromkeys(kept)), body))
        return res
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for junk in ('.mp{padding-bottom:76px!important}', '[data-m="2"] .mp{padding-bottom:76px!important}',
                 '[data-m="4"] .mp,[data-m="6"] .mp{padding-bottom:84px}', '[data-m="5"] .bbar{bottom:84px}', '[data-m="5"] .bbar{bottom:76px}'):
        css = css.replace(junk, "")
    return "\n".join(walk(rules(css)))

FONTS = '''@font-face{font-family:Fraunces;font-weight:300 700;font-display:swap;src:url(../fonts/fraunces-latin.woff2) format("woff2")}
@font-face{font-family:Archivo;font-weight:400 600;font-display:swap;src:url(../fonts/archivo-latin.woff2) format("woff2")}'''

BASE = r'''
:root{--paper:#E9E7DE;--paper2:#DFDCD1;--ink:#1B201C;--soft:#4E554E;--rule:rgba(27,32,28,.14);--door:#2B4C6F;--ochre:#1B201C;--sand:#CFC9B8;
  --navy:radial-gradient(70% 90% at 80% 10%,#2B4C6F 0%,rgba(43,76,111,0) 70%),radial-gradient(60% 80% at 8% 100%,#22374f 0%,rgba(34,55,79,0) 70%),#1B201C;
  --ease:cubic-bezier(.16,1,.3,1);--gut:clamp(16px,4vw,40px)}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:96px}
body{background:var(--paper);color:var(--ink);font:400 16px/1.55 Archivo,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit}ul,ol{list-style:none}
h1,h2,h3{font-family:Fraunces,Georgia,serif;font-weight:300;letter-spacing:-.02em;line-height:1.06}
.wrap{width:min(1200px,100% - 2 * var(--gut));margin:0 auto}
.btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 26px;border-radius:999px;background:var(--ink);color:var(--paper);
  text-decoration:none;font-weight:500;font-size:15px;border:1px solid var(--ink);transition:transform .3s var(--ease);cursor:pointer;font-family:inherit}
.btn:hover{transform:translateY(-2px)}.btn.sm{height:42px;padding:0 18px;font-size:14px}
.nav{position:fixed;top:12px;left:50%;transform:translateX(-50%);width:min(1200px,100% - 24px);height:60px;display:flex;align-items:center;justify-content:space-between;gap:20px;
  padding:0 8px 0 22px;border-radius:999px;background:rgba(233,231,222,.94);box-shadow:0 1px 0 rgba(27,32,28,.06),0 10px 30px rgba(0,0,0,.08)}
.brand{font-family:Fraunces,serif;font-size:18px;text-decoration:none}
/* sample page */
.t-hero{margin:10px;border-radius:22px;background:var(--navy);color:var(--paper);min-height:min(88vh,820px);display:flex;align-items:center;padding:140px 0 80px}
.t-hero small,.t-sec small{font-size:12px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;opacity:.65}
.t-hero h1{font-size:clamp(2.6rem,6vw,5.4rem);max-width:12ch;margin:16px 0 22px}
.t-hero p{max-width:52ch;font-size:1.1rem;opacity:.8;margin-bottom:32px}
.t-hero .btn{background:var(--paper);color:var(--ink);border-color:var(--paper)}
.t-sec{padding:clamp(80px,10vw,140px) 0;border-bottom:1px solid var(--rule)}
.t-sec h2{font-size:clamp(2rem,4vw,3.4rem);margin:12px 0 36px}
.t-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:20px}
.t-grid div{aspect-ratio:595/476;border-radius:16px;background:var(--paper2);overflow:hidden}.t-grid svg{width:100%;height:100%;display:block}
.t-text{max-width:60ch;color:var(--soft);font-size:1.05rem}
.t-foot{padding:40px 0;font-size:14px;color:var(--soft)}
@media(max-width:700px){.t-grid{grid-template-columns:1fr}}
'''

JS = r'''<script>(function(){
/* Menu: open, close, and go to a section. The page is held still while the menu is open, so it can move as one piece. */
var H=document.documentElement,site=document.getElementById('site'),app=document.getElementById('app'),menu=document.getElementById('menu'),
  nav=document.querySelector('.nav'),bbar=document.getElementById('bbar'),btns=[].slice.call(document.querySelectorAll('.mbtn')),OUT=CLOSEMS,open=false,sy=0,tm=0,last=null;
function px(v){return Math.round(v)+'px'}
function vars(){var r=nav.getBoundingClientRect(),W=innerWidth,Hh=innerHeight,s=menu.style;
  s.setProperty('--nt',px(r.top));s.setProperty('--nl',px(r.left));s.setProperty('--nr',px(W-r.right));s.setProperty('--nb',px(Hh-r.bottom));
  if(bbar){var b=bbar.getBoundingClientRect();s.setProperty('--bt',px(b.top));s.setProperty('--bl',px(b.left));s.setProperty('--br',px(W-b.right));s.setProperty('--bb',px(Hh-b.bottom));}
  var mb=(nav.querySelector('.mbtn')||btns[0]).getBoundingClientRect(),dw=Math.min(620,W);s.setProperty('--cx',px(mb.left+mb.width/2-(W-dw)));s.setProperty('--cy',px(mb.top+mb.height/2));}
function show(k){[].forEach.call(menu.querySelectorAll('.mf'),function(f){f.classList.toggle('on',+f.dataset.k===k)});}
function doOpen(kb){if(open)return;open=true;clearTimeout(tm);last=document.activeElement;sy=scrollY;vars();
  H.classList.add('mfix');site.style.marginTop=-sy+'px';btns.forEach(function(b){b.setAttribute('aria-expanded','true')});show(0);
  requestAnimationFrame(function(){requestAnimationFrame(function(){H.classList.add('mo');if(kb)setTimeout(function(){var a=menu.querySelector('.pg,.ml a');if(a&&a.offsetParent)a.focus({preventScroll:true});},450);});});}
function doClose(toY){if(!open)return;open=false;var y=toY==null?sy:toY;if(toY!=null)site.style.marginTop=-y+'px';
  H.classList.remove('mo');btns.forEach(function(b){b.setAttribute('aria-expanded','false')});
  tm=setTimeout(function(){H.classList.remove('mfix');site.style.marginTop='';scrollTo({top:y,behavior:'instant'});if(last&&toY==null)last.focus({preventScroll:true});},OUT);}
function target(h){var el=document.querySelector(h);if(!el)return 0;var y=0;while(el&&el!==site){y+=el.offsetTop;el=el.offsetParent;}return Math.max(0,y-90);}
btns.forEach(function(b){b.addEventListener('click',function(ev){open?doClose():doOpen(ev.detail===0);});});
[].forEach.call(document.querySelectorAll('[data-open]'),function(b){b.addEventListener('click',function(ev){doOpen(ev.detail===0);});});
menu.addEventListener('click',function(ev){if(ev.target.closest('[data-close]')){doClose();return;}
  var a=ev.target.closest('a[href^="#"]');if(a){ev.preventDefault();doClose(target(a.getAttribute('href')));}});
[].forEach.call(menu.querySelectorAll('.ml a,.pg'),function(a){var k=+a.dataset.k;a.addEventListener('mouseenter',function(){show(k)});a.addEventListener('focus',function(){show(k)});});
app.addEventListener('click',function(ev){if(open){ev.preventDefault();ev.stopPropagation();doClose();}},true);
document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&open)doClose();});
addEventListener('resize',function(){if(!open)vars();});vars();
})();</script>'''

burger = '<span class="bg" aria-hidden="true"><i></i><i></i></span>'
figs = "".join('<figure class="mf%s" data-k="%d"><div class="mfv">%s</div><figcaption>Fig. %02d &middot; %s</figcaption></figure>'
               % (" on" if i == 0 else "", i, VZ.get(k, ""), i + 1, e(t)) for i, (t, _, k) in enumerate(LINKS))
links = "".join('<a href="%s" data-k="%d" style="--i:%d"><small>%02d</small><span>%s</span></a>' % (h, i, i, i + 1, e(t))
                for i, (t, h, _) in enumerate(LINKS))
cards = "".join('<a class="pg" href="%s" data-k="%d" style="--i:%d"><div class="pgv">%s</div><p><small>%02d</small>%s</p></a>'
                % (h, i, i, VZ.get(k, ""), i + 1, e(t)) for i, (t, h, k) in enumerate(LINKS))
SAMPLE = "Sample text. Replace it with your own."

def page(n):
    name = STYLES[n - 1]
    nav = ('<header class="nav"><a class="brand" href="#top">[Your studio]</a><div class="nr">'
           '<button class="mbtn" type="button" aria-controls="menu" aria-expanded="false">%s<span>Menu</span></button>'
           '<a class="btn sm cta" href="#contact"><span class="l">Get in touch</span><span class="s">Contact</span></a></div></header>' % burger)
    bbar = ('<div class="bbar" id="bbar"><button class="mbtn" type="button" aria-controls="menu" aria-expanded="false">%s<span>Menu</span></button>'
            '<a class="btn sm" href="#contact">Contact</a></div>' % burger) if n == 5 else ""
    body = n != 9
    menu = '''<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menu">
  %s%s<div class="mp">
    <div class="mtop"><span class="brand">[Your studio]</span><button class="mclose" type="button" data-close>Close <i aria-hidden="true"></i></button></div>
    %s
    %s
  </div>
</div>''' % ('<div class="scrim" data-close></div>' if n in (2, 6) else "",
             '<div class="lay" aria-hidden="true"><b></b><b></b></div>' if n == 3 else "",
             ('<div class="mbody"><nav class="ml" aria-label="Menu">%s</nav><div class="mimg" aria-hidden="true">%s</div></div>' % (links, figs)) if body else
             '<nav class="mpages" aria-label="Menu">%s</nav>' % cards,
             '<div class="mfoot"><a class="btn" href="#contact">Get in touch</a><span>Sample text.</span></div>' if body and n != 10 else "")
    secs = "".join('<section class="t-sec" id="%s"><div class="wrap"><small>%02d</small><h2>%s</h2>%s</div></section>'
                   % (h[1:], i + 1, e(t), ('<div class="t-grid">%s</div>' % "".join("<div>%s</div>" % VZ.get(k, "") for k in (0, 1, 2, 3))) if i == 0
                      else '<p class="t-text">%s</p>' % SAMPLE) for i, (t, h, _) in enumerate(LINKS))
    css = keep(MCSS, n).replace("html{scrollbar-gutter:stable}", "html{scrollbar-gutter:stable;background:var(--paper)}")
    return '''<!doctype html>
<!-- Menu style %d of 10: %s. %s
     One file: the sample page, the menu, and only the code this menu needs. Change the links in <div class="menu">. -->
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%02d. %s | Menu styles</title><meta name="robots" content="noindex,nofollow">
<style>
%s
%s
/* ── the menu ── */
%s
</style></head><body>
<div class="app" id="app">
%s
<div class="site" id="site"><main>
<section class="t-hero" id="top"><div class="wrap"><small>Menu style %02d of 10</small><h1>%s.</h1><p>%s</p><button class="btn" type="button" data-open>Open the menu</button></div></section>
%s</main><footer class="t-foot"><div class="wrap"><a href="../">All ten menu styles</a></div></footer></div>
</div>
%s
%s
%s
</body></html>''' % (n, name, HOW[n - 1], n, e(name), FONTS, BASE, css, nav, n, e(name), e(HOW[n - 1]), secs, bbar, menu,
                     JS.replace("CLOSEMS", str(CLOSE_MS[n - 1])))

# ── the preview page: all ten, each running live in a small window ──
cards_ix = "".join('''<article class="ix"><div class="fr"><iframe src="%s/" title="%s" loading="lazy" tabindex="-1"></iframe><button type="button" class="play" data-i="%d">Play</button></div>
<div class="ixm"><small>%02d</small><h2>%s</h2><p>%s</p><a href="%s/">Open full page</a></div></article>''' % (s, e(n), i, i + 1, e(n), e(HOW[i]), s)
                   for i, (s, n) in enumerate(zip(SLUGS, STYLES)))
index = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Menu styles | Ten templates</title><meta name="robots" content="noindex,nofollow">
<style>%s
%s
.top{padding:clamp(56px,8vw,110px) 0 clamp(36px,5vw,64px)}
.top small{font-size:12px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--soft)}
.top h1{font-size:clamp(2.6rem,6vw,5.4rem);margin:14px 0 20px}
.top p{max-width:56ch;color:var(--soft);font-size:1.08rem}
.top .btn{margin-top:28px}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(36px,4vw,56px) clamp(20px,3vw,36px);padding-bottom:120px}
.fr{position:relative;aspect-ratio:16/10;border-radius:16px;overflow:hidden;background:var(--ink);box-shadow:0 30px 60px -40px rgba(0,0,0,.5)}
.fr iframe{position:absolute;left:0;top:0;width:1440px;height:900px;border:0;transform-origin:0 0;pointer-events:none}
.play{position:absolute;right:12px;bottom:12px;height:38px;padding:0 16px;border-radius:999px;border:0;background:var(--paper);color:var(--ink);font:500 13px Archivo,sans-serif;cursor:pointer}
.ixm{display:grid;grid-template-columns:auto 1fr;column-gap:16px;margin-top:16px}
.ixm small{font-size:12px;font-weight:500;letter-spacing:.14em;color:var(--soft);padding-top:8px}
.ixm h2{font-size:clamp(1.4rem,2vw,1.8rem)}.ixm p,.ixm a{grid-column:2}.ixm p{margin-top:6px;color:var(--soft);font-size:14.5px}
.ixm a{margin-top:10px;font-size:14px;font-weight:500;justify-self:start}
@media(max-width:760px){.grid{grid-template-columns:1fr}}
</style></head><body><div class="wrap">
<header class="top"><small>Templates</small><h1>Ten menu styles.</h1>
<p>Each style is saved by itself, as one file with only the code it needs. Press Play to watch one open and close, or open the full page to try it.</p>
<a class="btn" href="menu-styles.zip" download>Download all ten</a></header>
<div class="grid">%s</div></div>
<script>(function(){
var frs=[].slice.call(document.querySelectorAll('.fr'));
function fit(){frs.forEach(function(f){var i=f.querySelector('iframe');i.style.transform='scale('+(f.clientWidth/1440)+')';});}
addEventListener('resize',fit);fit();
frs.forEach(function(f){var i=f.querySelector('iframe');i.addEventListener('load',function(){try{var st=i.contentDocument.createElement('style');st.textContent='html{scrollbar-width:none;scrollbar-gutter:auto!important}::-webkit-scrollbar{display:none}';i.contentDocument.head.appendChild(st);}catch(e){}});});
[].forEach.call(document.querySelectorAll('.play'),function(b){b.addEventListener('click',function(){
  var d=b.previousElementSibling.contentWindow.document;
  var t=d.querySelector('#bbar .mbtn')||d.querySelector('.nav .mbtn');function hit(){t.dispatchEvent(new d.defaultView.MouseEvent('click',{bubbles:true,detail:1}));}b.disabled=true;hit();
  setTimeout(hit,2600);setTimeout(function(){b.disabled=false;},3800);});});
})();</script>
</body></html>''' % (FONTS.replace("../fonts/", "fonts/"), BASE, cards_ix)

if os.path.isdir(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT + "/fonts")
for f in ("fraunces-latin.woff2", "archivo-latin.woff2"):
    shutil.copy("../fonts/" + f, OUT + "/fonts/" + f)
for n, slug in enumerate(SLUGS, 1):
    os.makedirs("%s/%s" % (OUT, slug))
    open("%s/%s/index.html" % (OUT, slug), "w").write(page(n))
open(OUT + "/index.html", "w").write(index)
open(OUT + "/README.txt", "w").write(
    "Ten menu styles\n\nEach folder holds one menu style as a single file: index.html.\n"
    "Open it in a browser to try it. The two typefaces are in fonts/ (Fraunces and Archivo, both free to use).\n"
    "To use a style on another site, copy the menu markup, the styles under 'the menu' and the script at the end.\n\n"
    + "\n".join("%s  %s" % (s, h) for s, h in zip(SLUGS, HOW)) + "\n")
with zipfile.ZipFile(OUT + "/menu-styles.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(OUT):
        for f in files:
            if f != "menu-styles.zip":
                p = os.path.join(root, f)
                z.write(p, os.path.join("menu-styles", os.path.relpath(p, OUT)))
print("kit ok", SLUGS)
