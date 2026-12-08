# Shared menu code: keep only the CSS one menu style needs, and the script that opens and closes the menu.
# Used by v5menus.py (the chosen menu on /v5/) and menus_kit.py (the ten templates).
import re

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

MENU_JS = r'''<script>(function(){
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
/* the preview page plays the menu through a message, so it also works from a folder on your computer */
if(/[?&]embed/.test(location.search))H.classList.add('embed');
addEventListener('message',function(ev){if(ev.data==='menu:toggle'){open?doClose():doOpen(false);}});
})();</script>'''



# Menu style 9: fill each sheet with a live miniature of the section it opens, and drop the page just under the sheets.
THUMB_JS = r'''<script>(function(){
var H=document.documentElement,pgs=[].slice.call(document.querySelectorAll('.pg')),row=document.querySelector('.mpages'),built=false;
if(!pgs.length||!row)return;
function build(){if(built)return;built=true;
  pgs.forEach(function(a){var t=document.querySelector(a.getAttribute('href')),v=a.querySelector('.pgv');if(!t||!v)return;
    var c=t.cloneNode(true);c.removeAttribute('id');
    [].forEach.call(c.querySelectorAll('[id]'),function(x){if(!x.closest('svg'))x.removeAttribute('id')});
    [].forEach.call(c.querySelectorAll('[name],[for]'),function(x){x.removeAttribute('name');x.removeAttribute('for')});
    [].forEach.call(c.querySelectorAll('.rv,.steps'),function(x){x.classList.add('in')});
    var w=document.createElement('div');w.className='thw';w.setAttribute('inert','');w.appendChild(c);
    v.textContent='';v.classList.add('th');v.appendChild(w);a._t=t;a._w=w;a._v=v;});}
function fit(){build();
  pgs.forEach(function(a){if(!a._w)return;var t=a._t,W=t.offsetWidth||innerWidth,tr=t.getBoundingClientRect(),h=t.querySelector('h1,h2'),x=0,y=0;
    if(h){var hr=h.getBoundingClientRect();x=Math.max(0,hr.left-tr.left-40);y=Math.max(0,hr.top-tr.top-56);}
    var V=Math.min(W-x,Math.max(760,W*.6)),k=a._v.clientWidth/V;
    a._w.style.width=W+'px';a._w.style.transform='scale('+k+') translate('+(-x)+'px,'+(-y)+'px)';});
  var r=row.getBoundingClientRect();if(r.height)H.style.setProperty('--drop',Math.round(r.bottom+36)+'px');}
document.addEventListener('click',function(ev){if(ev.target.closest&&ev.target.closest('.mbtn,[data-open],.po'))requestAnimationFrame(fit)},true);
addEventListener('message',function(ev){if(ev.data==='menu:toggle')requestAnimationFrame(fit)});
addEventListener('resize',function(){if(built)fit()});
})();</script>'''
