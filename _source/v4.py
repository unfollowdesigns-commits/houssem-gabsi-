# Version 4 of the home page: the v3 scroll film in the main site's look (colours, menu, type sizes, project drawings).
# Writes ../v4/index.html (not indexed). Run after build.py, which it reads the project drawings from.
# No AI images, no video. Type, one thread, and scroll-controlled scenes.
# Engine: every chapter (.ch) is several screens tall with a sticky scene inside. The script writes the
# chapter progress as --p, and every element with data-r="a,b" gets --q, its own progress from a to b.
import html, os, re
from cases import (HEAD_TEXT, INTRO, HERO_PROOF, CASES, PRODUCTS, WHAT, EXAMPLES, PRICING, PRICING_INTRO,
                   HOW, PROCESS_INTRO, FAQ, CLOSE_HEAD, CLOSE_TEXT, CLOSE_NOTE)
from work import WORKPAGES

e = lambda x: html.escape(x, quote=True)
WORK = CASES + PRODUCTS
FONTS = "\n".join(l for l in open("build.py").read().splitlines() if l.startswith("@font-face"))

def words(text, a, b, cls="w"):
    """Split a line into words that arrive one after another between progress a and b."""
    ws = text.split()
    n = len(ws)
    out = []
    for i, w in enumerate(ws):
        s = a + (b - a) * i / max(1, n) * .8
        out.append('<span class="%s" data-r="%.3f,%.3f">%s</span>' % (cls, s, s + (b - a) * .35, e(w)))
    return " ".join(out)

# 00 the headline, enormous, then the whole line, then a thread drops from its full stop
hw = HEAD_TEXT.rstrip(".").split()
h1 = " ".join('<span class="hw">%s</span>' % e(w) for w in hw[:-1]) + ' <span class="hw last">%s<i class="dot">.</i></span>' % e(hw[-1])
hero = '''<section class="ch c0" style="--len:190"><div class="sc">
  <p class="run"><span>Loose Ends</span><span>Ch. 00</span><span>Websites, automation and AI</span></p>
  <h1 class="hl" data-r="0,.6">%s</h1>
  <div class="hbody">
    <p class="intro">%s</p>
    <ul class="proof">%s</ul>
    <p class="cue" data-r="0,.08">Scroll</p>
  </div>
</div></section>''' % (h1, words(INTRO, .08, .42), "".join('<li data-r="%.2f,%.2f">%s</li>' % (.36 + i * .05, .5 + i * .05, e(x)) for i, x in enumerate(HERO_PROOF)))

# 01 the loose ends: the busywork floats in a tangle, scroll ties it into a list
tasks = EXAMPLES["automate"][:6] + ["Copying the same data twice", "Answering the same question again"]
tasks = EXAMPLES["automate"][:6]
scat = [(-38, -30, -14), (30, -36, 9), (-30, 26, 11), (34, 22, -8), (-6, -44, 5), (8, 40, -12)]
tl = "".join('<li style="--x:%d;--y:%d;--r:%d" data-r=".30,.78"><span>%02d</span>%s</li>' % (x, y, r, i + 1, e(t))
             for i, (t, (x, y, r)) in enumerate(zip(tasks, scat)))
c1 = '''<section class="ch c1" style="--len:380"><div class="sc">
  <div class="wipe" data-r="0,.2"></div>
  <div class="c1in">
    <p class="run"><span>Ch. 01</span><span>%s</span></p>
    <h2 class="big" data-r=".12,.3">%s</h2>
    <ol class="tangle">%s</ol>
    <p class="c1note" data-r=".78,.92">%s</p>
  </div>
</div></section>''' % (e(HOW[0][0].rstrip(".")), words(HOW[0][0], .1, .26), tl, e(HOW[0][1]))

# 02 services: three giant words pass sideways
panels = "".join('''<article class="pan"><p class="pn">%02d</p><h3 class="giant">%s</h3>
  <div class="pbody"><h4>%s</h4><p>%s</p><ul>%s</ul></div></article>''' % (
    i + 1, e(k), e(a), e(b), "".join("<li>%s</li>" % e(x) for x in EXAMPLES[m]))
    for i, (m, k, a, b) in enumerate(WHAT))
c2 = '''<section class="ch c2" id="services" style="--len:420"><div class="sc">
  <p class="run"><span>Ch. 02</span><span>What I can do for you</span></p>
  <div class="track">%s</div>
  <div class="bar"><i></i></div>
</div></section>''' % panels

# 03 the work: each project comes out of the distance, passes you, and is gone
ORDER = [6, 5, 7, 2, 0, 1, 3, 4]
N = len(ORDER)
MAIN = open("../index.html").read()
VZ = {}
for part in MAIN.split('<article class="case" id="case-')[1:]:
    m = re.search(r'<div class="cviz"[^>]*>(<svg.*?</svg>)', part, re.S)
    if m: VZ[part.split('"')[0]] = m.group(1)
fly = "".join('<article class="pj" style="--i:%d"><div class="pt"><small>%s</small><h3>%s</h3><p>%s</p><a class="tl" href="/work/%s/">Read the case</a></div><div class="pv">%s</div></article>'
              % (n, e(WORK[k]["kind"]), e(WORK[k]["who"]), e(WORK[k]["now"]), WORKPAGES[k]["slug"], VZ.get(str(k), "")) for n, k in enumerate(ORDER))
c3 = '''<section class="ch c3" id="work" style="--len:%d;--n:%d"><div class="sc">
  <p class="run"><span>Ch. 03</span><span>Recent projects</span><span class="cnt"><b>01</b> / %02d</span></p>
  <div class="pjs">%s</div>
</div></section>''' % (N * 70 + 40, N, N, fly)

# 04 process: the thread is pulled straight, a knot for each step
knots = "".join('<li style="--k:%d" data-r="%.3f,%.3f"><i></i><span>%02d</span><h3>%s</h3><p>%s</p><small>%s</small></li>'
                % (i, .08 + i * .17, .2 + i * .17, i + 1, e(a), e(b), e(c)) for i, (a, b, c) in enumerate(HOW))
c4 = '''<section class="ch c4" id="process" style="--len:380"><div class="sc">
  <p class="run"><span>Ch. 04</span><span>How working together works</span></p>
  <p class="pin">%s</p>
  <ol class="knots">%s</ol>
</div></section>''' % (e(PROCESS_INTRO), knots)

# 05 prices: the page turns to ink
rows = "".join('<li data-r="%.3f,%.3f"><b>%s</b><span>%s</span><em>%s%s</em></li>'
               % (.18 + i * .07, .32 + i * .07, e(a), e(d), ("<small>%s </small>" % e(fr)) if fr and fr != "a month" else "", e(p) + (" a month" if fr == "a month" else ""))
               for i, (a, p, fr, d) in enumerate(PRICING))
c5 = '''<section class="ch c5" id="prices" style="--len:340"><div class="sc">
  <div class="ink" data-r="0,.16"></div>
  <div class="c5in">
    <p class="run"><span>Ch. 05</span><span>Prices</span></p>
    <ul class="pr">%s</ul>
    <p class="pnote" data-r=".8,.95">%s</p>
  </div>
</div></section>''' % (rows, e(PRICING_INTRO))

# 06 the end: the thread ties itself into a knot
c6 = '''<section class="ch c6" id="contact" style="--len:260"><div class="sc">
  <p class="run"><span>Ch. 06</span><span>Contact</span></p>
  <h2 class="end" data-r=".35,.7">%s</h2>
  <div class="cta" data-r=".6,.85"><p>%s</p><a class="btn" href="/#contact">Request a free review</a><small>%s</small></div>
</div></section>''' % (words(CLOSE_HEAD, .35, .65), e(CLOSE_TEXT), e(CLOSE_NOTE))

qa = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ)
faq = '<section class="faq" id="questions"><p class="run"><span>Questions</span></p><div class="qa">%s</div></section>' % qa

CSS = FONTS + r'''
:root{--paper:#ECEAE3;--ink:#141714;--soft:#5A5F59;--rule:rgba(20,23,20,.18);--field:#D7F23A;--g:clamp(16px,3.2vw,48px)}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font:400 16px/1.5 Archivo,system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
a{color:inherit}h1,h2,h3,h4{margin:0;font-family:Fraunces,Georgia,serif;font-weight:300;letter-spacing:-.04em}
p,ul,ol{margin:0;padding:0;list-style:none}
.btn{display:inline-flex;align-items:center;height:54px;padding:0 30px;background:var(--ink);color:var(--paper);text-decoration:none;font-weight:500;font-size:15px}
.top{position:fixed;top:0;left:0;right:0;z-index:20;display:flex;justify-content:space-between;align-items:center;padding:16px var(--g);font-size:13px;mix-blend-mode:difference;color:#ECEAE3}
.top b{font-family:Fraunces,serif;font-weight:400;font-size:19px;letter-spacing:-.01em}
.top a{text-decoration:none;font-weight:500}.top nav{display:flex;gap:24px}
.run{position:absolute;left:var(--g);right:var(--g);top:64px;display:flex;gap:28px;font-size:10.5px;font-weight:500;letter-spacing:.18em;text-transform:uppercase;z-index:3}
.run .cnt{margin-left:auto}
#rope{position:fixed;inset:0;width:100%;height:100%;z-index:1;pointer-events:none}
.sc > *{z-index:2}.sc > .wipe,.sc > .ink{z-index:0}
/* the engine */
.ch{position:relative;height:calc(var(--len) * 1vh)}
.sc{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden}
[data-r]{--q:0}
.w{display:inline-block;opacity:var(--q);transform:translate3d(0,calc((1 - var(--q)) * .45em),0)}

/* 00 */
.c0 .hl{position:absolute;left:var(--g);right:var(--g);top:17vh;font-size:clamp(3.2rem,11.4vw,14rem);line-height:.86;letter-spacing:-.06em;
  transform-origin:0 0;transform:translate3d(0,calc(var(--q) * -6vh),0) scale(calc(1 - var(--q) * .3))}
.c0 .hw{animation:rise 1.4s cubic-bezier(.22,.61,.36,1) both}
.c0 .hw:nth-child(2){animation-delay:.08s}.c0 .hw:nth-child(3){animation-delay:.16s}.c0 .hw:nth-child(4){animation-delay:.24s}.c0 .hw:nth-child(5){animation-delay:.32s}.c0 .hw:nth-child(6){animation-delay:.4s}
@keyframes rise{from{opacity:0;transform:translate3d(0,.35em,0)}to{opacity:1;transform:none}}
.c0 .hw{display:inline-block}
.c0 .dot{font-style:normal;display:inline-block}
.hbody{position:absolute;right:var(--g);bottom:9vh;width:min(520px,42vw)}
.intro{font-size:clamp(17px,1.5vw,21px);line-height:1.45}
.proof{display:flex;flex-wrap:wrap;gap:6px 22px;margin-top:22px}
.proof li{font-size:10.5px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--soft);opacity:var(--q)}
.cue{position:fixed;right:var(--g);bottom:24px;font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;opacity:calc(1 - var(--q))}

/* 01: a flat field grows out of the thread end, the tangle is tied into a list */
.c1 .wipe{position:absolute;inset:0;background:var(--field);clip-path:circle(calc(var(--q) * 150%) at 70% 0%)}
.c1in{position:absolute;inset:0;opacity:clamp(0,calc(var(--p) * 8 - .6),1)}
.c1 .big{position:absolute;left:var(--g);top:16vh;font-size:clamp(3rem,9.4vw,11rem);line-height:.9;max-width:9ch}
.tangle{position:absolute;right:var(--g);top:20vh;width:min(620px,48vw);counter-reset:t}
.tangle li{display:flex;gap:18px;align-items:baseline;padding:14px 0;border-top:1px solid rgba(20,23,20,calc(var(--q) * .35));font-size:clamp(17px,1.9vw,28px);font-family:Fraunces,serif;font-weight:300;letter-spacing:-.02em;white-space:nowrap;
  transform:translate3d(calc(var(--x) * 1vw * (1 - var(--q))),calc(var(--y) * 1vh * (1 - var(--q))),0) rotate(calc(var(--r) * 1deg * (1 - var(--q))));opacity:calc(.25 + var(--p) * 3)}
.tangle li span{font:500 10.5px Archivo,sans-serif;letter-spacing:.16em}
.c1note{position:absolute;left:var(--g);bottom:9vh;max-width:30ch;font-size:clamp(17px,1.5vw,21px);opacity:var(--q)}

/* 02: the track slides sideways while you scroll down */
.c2 .sc{background:var(--paper)}
.track{position:absolute;top:0;bottom:0;left:0;display:flex;width:300vw;transform:translate3d(calc(var(--p) * -200vw),0,0)}
.pan{position:relative;width:100vw;height:100%;padding:0 var(--g)}
.pn{position:absolute;left:var(--g);top:16vh;font:500 10.5px Archivo,sans-serif;letter-spacing:.18em}
.giant{position:absolute;left:calc(var(--g) - .06em);top:18vh;font-size:clamp(4rem,17vw,20rem);line-height:.8;letter-spacing:-.07em;white-space:nowrap}
.pbody{position:absolute;right:var(--g);bottom:10vh;width:min(520px,80vw)}
.pbody h4{font-size:clamp(1.8rem,3vw,3rem);line-height:1}
.pbody p{margin-top:14px;font-size:16px;max-width:44ch}
.pbody ul{margin-top:20px;border-bottom:1px solid var(--rule)}
.pbody li{padding:9px 0;border-top:1px solid var(--rule);font-size:14px}
.bar{position:absolute;left:var(--g);right:var(--g);bottom:4vh;height:1px;background:var(--rule)}
.bar i{display:block;height:100%;background:var(--ink);transform-origin:0 0;transform:scaleX(var(--p))}

/* 03: a tunnel of projects */
.c3 .sc{perspective:900px}
.tunnel{position:absolute;inset:0;transform-style:preserve-3d}
.fl{--d:calc(var(--p) * var(--n) * .999 - var(--i));position:absolute;left:50%;top:50%;width:min(1100px,88vw);text-decoration:none;text-align:center;
  transform:translate3d(-50%,-50%,0) translateZ(calc((clamp(-.2, var(--d), 1.2) - .45) * 1100px));
  opacity:clamp(0,min(calc(var(--d) * 4.5), calc((1 - var(--d)) * 4)),1);pointer-events:none}
.fl.on{pointer-events:auto}
.fl .fn{display:block;font:500 11px Archivo,sans-serif;letter-spacing:.18em}
.fl small{display:block;margin-top:14px;font-size:13px;color:var(--soft)}
.fl b{display:block;margin-top:18px;font-family:Fraunces,serif;font-weight:300;font-size:clamp(2.2rem,5.6vw,6rem);line-height:.96;letter-spacing:-.045em}
.fl em{display:block;margin-top:20px;font-style:normal;font-size:14px;color:var(--soft)}
.fl.on b{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:.14em;text-decoration-color:transparent;transition:text-decoration-color .3s}
.fl.on:hover b{text-decoration-color:currentColor}

/* 04: the thread pulled straight, one knot per step */
.pin{position:absolute;left:var(--g);top:16vh;max-width:24ch;font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.8rem,3.6vw,3.6rem);line-height:1.02;letter-spacing:-.035em}
.line{position:absolute;left:0;right:0;top:56vh;width:100%;height:40px}
.knots{position:absolute;left:var(--g);right:var(--g);top:calc(56vh + 20px);display:grid;grid-template-columns:repeat(5,1fr);gap:var(--g)}
.knots li{position:relative;padding-top:34px;opacity:var(--q);transform:translate3d(0,calc((1 - var(--q)) * 30px),0)}
.knots i{position:absolute;left:0;top:-7px;width:14px;height:14px;border-radius:50%;background:var(--ink);transform:scale(var(--q))}
.knots span{font:500 10.5px Archivo,sans-serif;letter-spacing:.18em}
.knots h3{margin-top:10px;font-size:clamp(1.3rem,1.9vw,2rem);line-height:1}
.knots p{margin-top:10px;font-size:14px}
.knots small{display:block;margin-top:10px;font-size:10.5px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--soft)}

/* 05: the page turns to ink, the prices rise */
.c5 .ink{position:absolute;inset:0;background:var(--ink);transform-origin:50% 100%;transform:scaleY(var(--q))}
.c5in{position:absolute;inset:0;color:var(--paper)}
.pr{position:absolute;left:var(--g);right:var(--g);top:15vh;border-bottom:1px solid rgba(236,234,227,.22)}
.pr li{display:grid;grid-template-columns:4fr 6fr 3fr;gap:var(--g);align-items:baseline;padding:clamp(10px,1.7vh,18px) 0;border-top:1px solid rgba(236,234,227,.22);opacity:var(--q);transform:translate3d(0,calc((1 - var(--q)) * 40px),0)}
.pr b{font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.2rem,2vw,2rem);letter-spacing:-.03em;line-height:1.05}
.pr span{font-size:13.5px;color:rgba(236,234,227,.66)}
.pr em{font-style:normal;text-align:right;font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.4rem,2.4vw,2.4rem);letter-spacing:-.03em}
.pr em small{font:500 10.5px Archivo,sans-serif;letter-spacing:.16em;text-transform:uppercase;color:rgba(236,234,227,.6)}
.pnote{position:absolute;left:var(--g);bottom:5vh;font-size:13px;color:rgba(236,234,227,.66);opacity:var(--q)}

/* 06: the knot */
.end{position:absolute;left:var(--g);right:var(--g);top:54vh;text-align:center;font-size:clamp(2.6rem,7vw,8rem);line-height:.92;letter-spacing:-.05em}
.cta{position:absolute;left:0;right:0;bottom:7vh;display:flex;flex-direction:column;align-items:center;gap:16px;text-align:center;opacity:var(--q)}
.cta p{max-width:46ch;font-size:16px}.cta small{font-size:12px;color:var(--soft)}

.faq{padding:clamp(80px,14vh,160px) var(--g) 120px;position:relative}
.faq .run{position:static;margin-bottom:40px;padding-top:12px;border-top:1px solid var(--ink)}
.qa{max-width:880px;margin-left:auto;border-bottom:1px solid var(--rule)}
.qa details{border-top:1px solid var(--rule)}
.qa summary{cursor:pointer;list-style:none;padding:22px 0;font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.2rem,1.8vw,1.7rem);letter-spacing:-.02em}
.qa summary::-webkit-details-marker{display:none}.qa details p{padding:0 0 24px;max-width:60ch}
footer{display:flex;justify-content:space-between;padding:28px var(--g);border-top:1px solid var(--rule);font-size:12px;color:var(--soft)}

/* phones */
@media(max-width:820px){
  .top nav{display:none}
  .c0 .hl{top:16vh;font-size:17vw}.run span:nth-child(3){display:none}.giant{font-size:21vw}.hbody{width:auto;right:var(--g)}
  .c1 .big{top:13vh}.tangle{left:var(--g);right:var(--g);top:auto;bottom:12vh;width:auto}.tangle li{white-space:normal;font-size:18px;padding:9px 0}.c1note{display:none}
  .giant{top:20vh}.pbody{left:var(--g);right:var(--g);width:auto;bottom:8vh}.pbody ul{display:none}
  .knots{grid-template-columns:1fr;top:30vh;gap:14px}.knots li{padding:0 0 0 30px}.knots i{top:4px}.knots p{display:none}
  .pr li{grid-template-columns:1fr auto}.pr span{display:none}
}
@media(prefers-reduced-motion:reduce){.c0 .hw{animation:none}}
/* ── v4: the main site's look ── */
/* services: each panel holds still while you read it, then slides; sized to the scene, not the window, so nothing is cut */
.track{width:300%;transform:translate3d(calc(var(--t,0) * -66.6667%),0,0)}
.pan{width:33.3333%;flex:none}
/* the loose list: a gentle scatter that stays on screen and readable, then lines up */
.tangle li{transform:translate3d(calc(var(--x) * .3vw * (1 - var(--q))),0,0) rotate(calc(var(--r) * .35deg * (1 - var(--q))))}
/* projects: one fades out before the next fades in, so two never overlap */
/* step 1, calmer and quicker: a short soft rise, small travel */
.c0 .hw{animation:rise .9s cubic-bezier(.16,1,.3,1) both}
.c0 .hw:nth-child(2){animation-delay:.05s}.c0 .hw:nth-child(3){animation-delay:.1s}.c0 .hw:nth-child(4){animation-delay:.15s}.c0 .hw:nth-child(5){animation-delay:.2s}.c0 .hw:nth-child(6){animation-delay:.25s}
@keyframes rise{from{opacity:0;transform:translate3d(0,.22em,0)}to{opacity:1;transform:none}}
.w{transform:translate3d(0,calc((1 - var(--q)) * .2em),0)}
.proof li{transform:translate3d(0,calc((1 - var(--q)) * 6px),0)}
:root{--paper:#E9E7DE;--ink:#1B201C;--soft:#4E554E;--rule:rgba(27,32,28,.16);--wall:#E9E7DE;--door:#2B4C6F;--ochre:#1B201C;--sand:#CFC9B8;--inset:clamp(8px,1.1vw,16px);--rp:clamp(14px,1.4vw,21px);
  --navy:radial-gradient(70% 90% at 78% 18%,#2B4C6F 0%,rgba(43,76,111,0) 70%),radial-gradient(60% 80% at 10% 100%,#22374f 0%,rgba(34,55,79,0) 70%),#1B201C;
  --g:max(16px,(100vw - 1200px) / 2);--h1:clamp(2.5rem,5.6vw,5.1rem);--h2:clamp(2.1rem,4.2vw,3.6rem);--lede:clamp(1.02rem,1.2vw,1.12rem)}
body{background:var(--paper);font-size:16px;line-height:1.55}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:9;opacity:.5;background-image:url(/grain.png);background-size:96px 96px}
h1,h2,h3,h4{letter-spacing:-.02em;font-weight:300}
.top{mix-blend-mode:normal;color:var(--ink);top:calc(var(--inset) + 16px);left:50%;right:auto;transform:translateX(-50%);width:min(1200px,100% - 32px);height:62px;padding:0 8px 0 26px;
  background:rgba(233,231,222,.95);border-radius:999px;box-shadow:0 1px 0 rgba(27,32,28,.06),0 10px 30px rgba(0,0,0,.08)}
.top b{font-size:17px}.top nav a{font-size:14px;font-weight:400;color:var(--soft)}
.top .fr{height:44px;display:inline-flex;align-items:center;padding:0 20px;border-radius:999px;background:var(--ink);color:var(--paper);font-size:14px}
.run{top:clamp(110px,15vh,140px);font-size:11px;letter-spacing:.14em}
.btn{border-radius:999px;height:52px;padding:0 28px;background:var(--paper);color:var(--ink)}
/* dark scenes sit in a rounded panel like the main site's */
.c0 .sc::before,.c6 .sc::before{content:"";position:absolute;inset:var(--inset);border-radius:var(--rp);background:var(--navy);z-index:0}
.c0 .sc,.c6 .sc{color:var(--wall)}
.c0 .hl{top:auto;bottom:47vh;font-size:var(--h1);line-height:1.04;letter-spacing:-.02em;max-width:13ch;transform:translate3d(0,calc(var(--q) * -5vh),0) scale(calc(1 - var(--q) * .12));transform-origin:0 100%}
.hbody{left:auto;right:var(--g);bottom:10vh;top:auto;width:min(500px,40vw)}
.intro{font-size:var(--lede);line-height:1.55;color:rgba(233,231,222,.82)}
.proof li{color:rgba(233,231,222,.6)}
.cue{color:var(--soft)}
.c1 .wipe{background:var(--navy);clip-path:circle(calc(var(--q) * 150%) at 70% 0%)}
.c1in{color:var(--wall)}.c1 .big{font-size:var(--h2);line-height:1.04;max-width:11ch;top:22vh}
.tangle{top:26vh}.tangle li{font-size:clamp(17px,1.6vw,24px);border-top-color:rgba(233,231,222,calc(var(--q) * .28))}
.c1note{font-size:var(--lede);color:rgba(233,231,222,.78)}
.giant{top:22vh;font-size:var(--h1);letter-spacing:-.02em;line-height:1.04;left:var(--g)}
.pn{top:calc(22vh - 34px)}
.pan{padding:0}.pbody{right:var(--g)}.pbody h4{font-size:clamp(1.5rem,2.4vw,2.3rem);line-height:1.1}
.bar{left:var(--g);right:var(--g)}
/* work: one project at a time, its text beside its drawing */
.pjs{position:absolute;left:var(--g);right:var(--g);top:0;bottom:0}
.pj{--d:calc(var(--p) * var(--n) * .999 - var(--i));position:absolute;inset:0;display:grid;grid-template-columns:5fr 6fr;gap:clamp(32px,6vw,90px);align-items:center;padding-top:8vh;
  opacity:clamp(0,min(calc((var(--d) + .06) * 16.7), calc((.94 - var(--d)) * 16.7)),1);pointer-events:none}
.pj.on{pointer-events:auto}
.pt{transform:translate3d(0,calc(clamp(-1,var(--d),1) * -40px),0)}
.pt small{display:block;font-size:13px;color:var(--soft)}
.pt h3{margin-top:12px;font-size:clamp(1.5rem,2.4vw,2.3rem);line-height:1.1;max-width:18ch}
.pt p{margin-top:16px;font-size:15px;color:var(--soft);max-width:44ch}
.pt .tl{display:inline-block;margin-top:22px;font-size:14px;font-weight:500;border-bottom:1px solid currentColor;text-decoration:none}
.pv{background:var(--wall-2,#DFDCD1);border-radius:16px;aspect-ratio:595/476;overflow:hidden;transform:translate3d(0,calc(clamp(-1,var(--d),1) * -90px),0) scale(calc(1 - min(1,abs(var(--d) - .5)) * .08))}
.pv svg{width:100%;height:100%;display:block}
.pv .d{opacity:clamp(0,calc((var(--d) + .25) * 6 - var(--j,0) * .35),1);transition:none}
.pin{font-size:var(--h2);line-height:1.04;letter-spacing:-.02em;max-width:22ch;top:22vh}
.knots{gap:clamp(20px,2.6vw,40px);top:calc(56vh - 10px)}
.knots li{padding-top:30px;border-top:1px solid var(--rule)}
.knots i{width:9px;height:9px;top:-5px}
.knots h3{font-size:clamp(1.2rem,1.5vw,1.5rem);line-height:1.15;max-width:none}
.knots p{font-size:14px;line-height:1.5;color:var(--soft);max-width:30ch}
.c5 .ink{inset:var(--inset);border-radius:var(--rp);background:var(--navy)}
.c5in{color:var(--wall)}.pr{top:22vh}
.pr b{font-size:clamp(1.15rem,1.6vw,1.6rem)}.pr em{font-size:clamp(1.3rem,2vw,2rem)}
.end{font-size:var(--h2);line-height:1.04;letter-spacing:-.02em;top:46vh}
.c6 .btn{background:var(--paper);color:var(--ink)}.cta small{color:rgba(233,231,222,.6)}
.faq .run{top:auto}
.qa summary{font-size:clamp(1.15rem,1.5vw,1.45rem)}
@media(max-width:820px){
  .top{width:calc(100% - 16px);padding-left:20px}
  .c0 .hl{font-size:var(--h1);bottom:56vh}.hbody{left:var(--g);right:calc(var(--g) + 18px);width:auto;bottom:auto;top:47vh}.giant{font-size:var(--h1)}
  .pin{top:calc(17vh + 12px);font-size:1.65rem;max-width:none;right:calc(var(--g) + 10px)}.knots{top:auto;bottom:7vh;gap:12px}
  .knots li{padding:0 0 0 24px;border-top:0}.knots i{top:6px}.knots h3{font-size:1.15rem;margin-top:2px}.knots small{margin-top:4px}
  .tangle li{transform:translate3d(calc((var(--x) + 20) * .05vw * (1 - var(--q))),0,0) rotate(calc(var(--r) * .25deg * (1 - var(--q))))}
  .c1 .big{top:calc(13vh + 40px)}.tangle{top:calc(13vh + 140px);bottom:auto}.tangle li{font-size:16px;padding:7px 0}
  .pbody{bottom:16vh}
  .pj{grid-template-columns:1fr;align-content:center;gap:24px;padding-top:12vh}.pt p{display:none}
  .pr li{grid-template-columns:1fr auto}
}
'''

JS = r'''<script>(function(){
var chs=[].slice.call(document.querySelectorAll('.ch')),rs=[].slice.call(document.querySelectorAll('[data-r]')).map(function(el){var r=el.getAttribute('data-r').split(',');return{el:el,a:+r[0],b:+r[1],ch:el.closest('.ch'),v:-1}});
var fl=[].slice.call(document.querySelectorAll('.pj')),cnt=document.querySelector('.c3 .cnt b'),lastF=-1;
function tick(){var vh=innerHeight;
  chs.forEach(function(c){var r=c.getBoundingClientRect(),t=Math.min(1,Math.max(0,-r.top/(r.height-vh))),p=c._s==null||Math.abs(t-c._s)>.5?t:c._s+(t-c._s)*.16;if(Math.abs(t-p)<.0004)p=t;c._s=p;c._p=p;if(c.classList.contains('c2')){var sn=p*2,si=Math.min(1,Math.floor(sn)),sf=sn-si,se=Math.min(1,Math.max(0,(sf-.3)/.4));se=se*se*(3-2*se);c.style.setProperty('--t',((si+se)/2).toFixed(4));}
    if(r.bottom<-vh||r.top>vh*2)return;
    if(Math.abs((c._v||-1)-p)>.0005){c.style.setProperty('--p',p.toFixed(4));c._v=p;}});
  rs.forEach(function(o){var p=o.ch?o.ch._p:0,q=Math.min(1,Math.max(0,(p-o.a)/(o.b-o.a)));q=q<.5?2*q*q:1-Math.pow(-2*q+2,2)/2;
    if(Math.abs(o.v-q)>.0005){o.el.style.setProperty('--q',q.toFixed(4));o.v=q;}});
  var c3=document.querySelector('.c3');if(c3){var f=Math.min(fl.length-1,Math.max(0,Math.floor(c3._p*fl.length*.999)));
    if(f!==lastF){lastF=f;fl.forEach(function(a,i){a.classList.toggle('on',i===f)});cnt.textContent=('0'+(f+1)).slice(-2);}}
  requestAnimationFrame(tick);}
requestAnimationFrame(tick);})();</script>'''

doc = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Loose Ends | Version 4</title><meta name="robots" content="noindex,nofollow">
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%s</style></head><body>
<div class="top"><b>Loose Ends</b><nav><a href="#services">Services</a><a href="#work">Work</a><a href="#process">Process</a><a href="#prices">Prices</a></nav><a class="fr" href="/#contact">Free review</a></div>
<main>%s%s%s%s%s%s%s%s</main>
<footer><span>Loose Ends. Websites, automation and AI.</span><a href="/">Current version of the site</a></footer>
%s
</body></html>''' % (CSS, hero, c1, c2, c3, c4, c5, c6, faq, JS)

os.makedirs("../v4", exist_ok=True)
open("../v4/index.html", "w").write(doc)
print("v4 ok", len(doc))
