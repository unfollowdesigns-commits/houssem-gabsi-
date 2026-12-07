# Version 2 of the home page, built beside the current one for comparison. Writes ../v2/index.html.
# Paper and ink, very big or very small type, one project per screen, real pictures only.
import html, os, re
from cases import (HEAD_TEXT, INTRO, HERO_PROOF, CASES, PRODUCTS, WHAT, EXAMPLES, PRICING, PRICING_INTRO,
                   HOW, PROCESS_INTRO, FAQ, CLOSE_HEAD, CLOSE_TEXT, CLOSE_NOTE)
from work import WORKPAGES

e = lambda x: html.escape(x, quote=True)
WORK = CASES + PRODUCTS
FONTS = "\n".join(l for l in open("build.py").read().splitlines() if l.startswith("@font-face"))

# real pictures for the pieces that have them: file, kind, width, height
PICS = {0: ("work-search.jpg", "web", 751, 340), 2: ("work-yoga.jpg", "phone", 600, 1186),
        5: ("work-vero.jpg", "web", 2400, 1500), 6: ("work-zonedinout.jpg", "web", 2400, 1500)}
# the scroll story uses the whole page where there is one, with the phone view beside it
FULL = {5: ("work-vero-full.jpg", 1800, 6600, "work-vero-m.jpg"), 6: ("work-zonedinout-full.jpg", 1800, 6600, "work-zonedinout-m.jpg")}
SHORT = {0: "Website", 2: "Booking app", 5: "Vero", 6: "ZonedInOut"}

def head(n, label, title, extra=""):
    return ('<header class="sh rv"><p class="sn"><span>%s</span>%s</p><h2>%s</h2>%s</header>' % (n, e(label), e(title), extra))

# 01 hero: giant line, the offer, then a strip of the real work
strip = "".join('<figure><img src="/media/%s" alt="" width="%d" height="%d" decoding="async"><figcaption><span>Fig. %02d</span>%s</figcaption></figure>'
                % (PICS[k][0], PICS[k][2], PICS[k][3], n + 1, e(SHORT[k])) for n, k in enumerate([6, 5, 2]))
words = HEAD_TEXT.split()
h1 = "%s<br>%s" % (" ".join(words[:4]), " ".join(words[4:]))
hero = '''<section class="hero" id="top">
  <h1 class="rv">%s</h1>
  <div class="hgrid rv">
    <p class="hin">%s</p>
    <div class="hcta"><a class="btn" href="/#contact">Request a free review</a><a class="tl" href="#prices">See prices</a>
      <ul class="hp">%s</ul></div>
  </div>
</section>''' % (e(h1).replace("&lt;br&gt;", "<br>"), e(INTRO), "".join("<li>%s</li>" % e(x) for x in HERO_PROOF))

# 02 work: one project per screen where there is a picture; the rest as a list
pj = ""
for n, k in enumerate([6, 5, 2]):
    c, w = WORK[k], WORKPAGES[k]
    f, kind, iw, ih = PICS[k]
    pj += '''<article class="pj %s rv">
  <div class="pimg"><img src="/media/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async"></div>
  <div class="pmeta"><p class="plab"><span>Fig. %02d</span>%s</p><h3>%s</h3><p class="pdid">%s</p>
    <p class="pnow">%s <a class="tl" href="/work/%s/">Read the case</a></p></div>
</article>''' % (kind, f, e(c["who"]), iw, ih, n + 1, e(c["kind"]), e(c["who"]), e(c["did"]), e(c["now"]), w["slug"])
also = "".join('<li class="rv"><a href="/work/%s/"><small>%s</small><b>%s</b><span>%s</span></a></li>'
               % (WORKPAGES[k]["slug"], e(WORK[k]["kind"]), e(WORK[k]["who"]), e(WORK[k]["now"])) for k in (0, 1, 3, 4))
# the scroll story: the picture stays on screen, each project slides up over the last, the text changes beside it
ORDER = [6, 5, 2]
st_text = "".join('<div class="st-t%s" data-k="%d"><p class="plab"><span>Fig. %02d</span>%s</p><h3>%s</h3><p class="pdid">%s</p>'
                  '<p class="pnow">%s <a class="tl" href="/work/%s/">Read the case</a></p></div>'
                  % (" on" if n == 0 else "", n, n + 1, e(WORK[k]["kind"]), e(WORK[k]["who"]), e(WORK[k]["did"]), e(WORK[k]["now"]), WORKPAGES[k]["slug"])
                  for n, k in enumerate(ORDER))
def st_fig(n, k):
    if k in FULL:
        f, iw, ih, m = FULL[k]
        return ('<figure class="st-i web tall" data-k="%d"><img src="/media/%s" alt="" width="%d" height="%d" decoding="async">'
                '<img class="ph" src="/media/%s" alt="" width="780" height="1560" decoding="async"></figure>' % (n, f, iw, ih, m))
    return ('<figure class="st-i %s" data-k="%d"><img src="/media/%s" alt="" width="%d" height="%d" decoding="async"></figure>'
            % (PICS[k][1], n, PICS[k][0], PICS[k][2], PICS[k][3]))
st_img = "".join(st_fig(n, k) for n, k in enumerate(ORDER))
story = '''<div class="story" style="--n:%d"><div class="stage">
  <div class="st-text">%s<p class="st-count"><b>01</b> / %02d</p></div>
  <div class="st-view">%s</div>
</div></div>''' % (len(ORDER), st_text, len(ORDER), st_img)
# work as a typographic index: no screenshots, the words carry it
idx = "".join('<li class="rv"><a href="/work/%s/"><span class="wn">%02d</span><small>%s</small><b>%s</b><p>%s<em>%s</em></p></a></li>'
              % (WORKPAGES[k]["slug"], n + 1, e(WORK[k]["kind"]), e(WORK[k]["who"]), e(WORK[k]["did"]), e(WORK[k]["now"]))
              for n, k in enumerate([6, 5, 7, 2, 0, 1, 3, 4]))
work = '<section id="work">%s<ol class="widx">%s</ol></section>' % (head("02", "Work", "Recent projects."), idx)

# 03 design and video
FILMS = [("whatido", "Typography in motion", "Title film for the studio."),
         ("leak", "Motion graphic", "Where money slips away in a week. Sample data."),
         ("shortlist", "Product film", "Interview notes turned into a shortlist. Sample data.")]
films = "".join('<figure class="film f%d rv"><div class="fbox"><video muted playsinline preload="none" poster="/media/%s.jpg" width="540" height="676">'
                '<source src="/media/%s.webm" type="video/webm"><source src="/media/%s-s.mp4" type="video/mp4"></video></div>'
                '<figcaption><span>Fig. %02d</span><b>%s.</b> %s <button class="fplay" type="button">Play</button></figcaption></figure>'
                % (n + 1, f, f, f, n + 7, t, d) for n, (f, t, d) in enumerate(FILMS))
craft = '<section id="craft">%s<div class="films">%s</div></section>' % (head("03", "Design and video", "Brand, illustration, motion and editing."), films)

# 04 services and prices, set as lists
svc = "".join('<li class="rv"><span class="big">%s</span><div><h3>%s</h3><p>%s</p></div><p class="ex">%s</p></li>'
              % (e(k), e(a), e(b), " / ".join(e(x) for x in EXAMPLES[m])) for m, k, a, b in WHAT)
prices = "".join('<li class="rv"><b>%s</b><span>%s</span><em>%s<strong>%s</strong></em></li>'
                 % (e(a), e(d), ("<small>%s</small>" % e(fr)) if fr and fr != "a month" else "", e(p) + (" a month" if fr == "a month" else ""))
                 for a, p, fr, d in PRICING)
services = '''<section id="services">%s<ul class="svc">%s</ul>
  <div id="prices" class="prices"><p class="sn small">Prices</p><ul>%s</ul><p class="pnote">%s</p></div>
</section>''' % (head("03", "Services", "What I can do for you."), svc, prices, e(PRICING_INTRO))

# 05 process
steps = "".join('<li class="rv"><span>%d</span><h3>%s</h3><p>%s</p><small>%s</small></li>' % (i + 1, e(a), e(b), e(c)) for i, (a, b, c) in enumerate(HOW))
process = '<section id="process">%s<ol class="steps">%s</ol></section>' % (head("04", "Process", "How working together works.", '<p class="sin">%s</p>' % e(PROCESS_INTRO)), steps)

# 06 questions
qa = "".join('<details class="rv"><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ)
questions = '<section id="questions">%s<div class="qa">%s</div></section>' % (head("05", "Questions", "Questions people ask first."), qa)

# 06 contact
close = '''<section id="contact"><p class="sn"><span>06</span>Contact</p>
  <h2 class="ch rv">%s</h2>
  <div class="cgrid rv"><p>%s</p><div><a class="btn inv" href="/#contact">Request a free review</a><small>%s</small></div></div>
</section>''' % (e(CLOSE_HEAD), e(CLOSE_TEXT), e(CLOSE_NOTE))

CSS = FONTS + r'''
:root{--paper:#ECEAE3;--paper-2:#E1DED5;--ink:#141714;--soft:#5A5F59;--rule:rgba(20,23,20,.18);--g:clamp(16px,3.2vw,48px);--ease:cubic-bezier(.22,.61,.36,1)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font:400 16px/1.55 Archivo,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
img,video{display:block;max-width:100%;height:auto}
a{color:inherit}
h1,h2,h3{font-family:Fraunces,Georgia,serif;font-weight:300;margin:0;letter-spacing:-.03em;font-variation-settings:"opsz" 144,"SOFT" 0,"WONK" 0}
p,ul,ol,figure{margin:0}ul,ol{padding:0;list-style:none}
.tl{text-decoration:underline;text-underline-offset:4px;text-decoration-thickness:1px}
.btn{display:inline-flex;align-items:center;height:52px;padding:0 28px;background:var(--ink);color:var(--paper);text-decoration:none;font-weight:500;font-size:15px;border-radius:0;transition:opacity .3s}
.btn:hover{opacity:.85}.btn.inv{background:var(--paper);color:var(--ink)}
/* top bar */
.top{position:sticky;top:0;z-index:5;display:grid;grid-template-columns:1fr auto 1fr;align-items:center;padding:14px var(--g);background:var(--paper);border-bottom:1px solid var(--rule);font-size:13px}
.top b{font-family:Fraunces,serif;font-weight:400;font-size:18px;letter-spacing:-.01em}
.top nav{display:flex;gap:26px}.top nav a{text-decoration:none}.top nav a:hover{text-decoration:underline;text-underline-offset:4px}
.top .r{justify-self:end;font-weight:500}
section{padding:clamp(80px,14vh,180px) var(--g) 0}
/* section heads: tiny number and label on a rule, then a big title */
.sh{margin-bottom:clamp(48px,9vh,120px)}
.sn{display:flex;gap:18px;padding-top:12px;border-top:1px solid var(--ink);font-size:11px;font-weight:500;letter-spacing:.16em;text-transform:uppercase}
.sn span{min-width:3em}.sn.small{border-top-color:var(--rule);color:var(--soft)}
.sh h2,.ch{margin-top:clamp(20px,4vh,40px);font-size:clamp(2.8rem,8.4vw,9rem);line-height:.92;letter-spacing:-.045em;max-width:12ch}
.sin{margin-top:28px;max-width:44ch;font-size:18px;color:var(--soft)}
/* hero */
.hero{padding-top:clamp(40px,8vh,96px)}
.hero h1{font-size:clamp(3.4rem,12.6vw,14.5rem);line-height:.86;letter-spacing:-.055em}
.hgrid{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);margin-top:clamp(36px,7vh,80px);align-items:end}
.hin{grid-column:1 / span 5;font-size:clamp(17px,1.35vw,20px);line-height:1.5}
.hcta{grid-column:8 / span 5;display:flex;flex-wrap:wrap;gap:14px 26px;align-items:center}
.hp{flex-basis:100%;display:flex;flex-wrap:wrap;gap:6px 22px;margin-top:10px;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--soft)}
.strip{display:flex;gap:clamp(12px,1.6vw,24px);align-items:flex-end;margin:clamp(56px,10vh,120px) calc(-1 * var(--g)) 0 0;overflow-x:auto;scrollbar-width:none;padding-right:var(--g)}
.strip::-webkit-scrollbar{display:none}
.strip figure{flex:none}.strip img{height:clamp(200px,26vw,380px);width:auto;max-width:none;border:1px solid var(--rule)}
figcaption{margin-top:10px;font-size:12px;color:var(--soft)}
figcaption span{display:inline-block;margin-right:12px;font-size:10.5px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--ink)}
/* work: one project per screen */
.pj{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);padding:clamp(24px,5vh,56px) 0 clamp(80px,16vh,200px)}
.pj .pimg{grid-column:1 / -1;border:1px solid var(--rule);overflow:hidden;background:var(--paper-2)}
.pj.web .pimg img{width:100%}
.pj.phone .pimg{grid-column:5 / span 4;border:0;background:none}
.pj.phone .pimg img{border:1px solid var(--rule)}
.pj.phone .pmeta{grid-column:9 / span 4;align-self:end}
.pmeta{grid-column:1 / span 12;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:12px var(--g)}
.pj.phone .pmeta{display:block}
.plab{grid-column:1 / span 3;font-size:12px;color:var(--soft)}
.plab span{display:block;margin-bottom:6px;font-size:10.5px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--ink)}
.pmeta h3{grid-column:4 / span 5;font-size:clamp(1.8rem,3.4vw,3.4rem);line-height:1;letter-spacing:-.035em}
.pdid{grid-column:9 / span 4;font-size:15.5px}
.pnow{grid-column:9 / span 4;font-size:13px;color:var(--soft)}
.pnow .tl{color:var(--ink);margin-left:8px}
.pj.phone h3,.pj.phone .pdid,.pj.phone .pnow,.pj.phone .plab{margin-top:18px}
.widx{border-bottom:1px solid var(--rule)}
.widx a{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:12px var(--g);padding:clamp(28px,5vh,52px) 0;border-top:1px solid var(--rule);text-decoration:none;align-items:baseline}
.widx .wn{grid-column:1 / span 1;font-size:11px;font-weight:500;letter-spacing:.16em;color:var(--soft)}
.widx small{grid-column:2 / span 2;font-size:12px;color:var(--soft)}
.widx b{grid-column:4 / span 9;font-family:Fraunces,serif;font-weight:300;font-size:clamp(2rem,4.6vw,4.8rem);line-height:.98;letter-spacing:-.04em;max-width:18ch}
.widx p{grid-column:4 / span 5;font-size:15px;max-width:52ch}
.widx em{display:block;margin-top:10px;font-style:normal;font-size:13px;color:var(--soft)}
.widx a:hover b{text-decoration:underline;text-underline-offset:8px;text-decoration-thickness:1px}
@media(max-width:820px){.widx a{display:block}.widx small,.widx b,.widx p{display:block;margin-top:10px}}
.also ul{border-bottom:1px solid var(--rule)}
.also li a{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);padding:28px 0;border-top:1px solid var(--rule);text-decoration:none;align-items:baseline}
.also small{grid-column:1 / span 3;font-size:12px;color:var(--soft)}
.also b{grid-column:4 / span 5;font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.5rem,2.6vw,2.4rem);line-height:1.05;letter-spacing:-.03em}
.also span{grid-column:9 / span 4;font-size:13px;color:var(--soft)}
.also a:hover b{text-decoration:underline;text-underline-offset:6px;text-decoration-thickness:1px}
/* design and video */
.films{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);align-items:start}
.film.f1{grid-column:1 / span 7;grid-row:1 / span 2}.film.f2{grid-column:9 / span 4;margin-top:clamp(40px,10vw,160px)}.film.f3{grid-column:9 / span 4}
.fbox{aspect-ratio:4 / 5;overflow:hidden;border:1px solid var(--rule);background:var(--paper-2)}
.fbox video{width:100%;height:100%;object-fit:cover;cursor:pointer}
.film figcaption b{font-weight:500;color:var(--ink)}
.fplay{margin-left:6px;padding:0;border:0;background:none;font:inherit;font-size:10.5px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;text-decoration:underline;text-underline-offset:3px;cursor:pointer;color:var(--ink)}
.film.playing .fplay{visibility:hidden}
/* services and prices */
.svc{border-bottom:1px solid var(--rule)}
.svc li{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);padding:clamp(28px,5vh,56px) 0;border-top:1px solid var(--rule);align-items:baseline}
.svc .big{grid-column:1 / span 5;font-family:Fraunces,serif;font-weight:300;font-size:clamp(3rem,8vw,8.4rem);line-height:.88;letter-spacing:-.05em}
.svc div{grid-column:6 / span 3}.svc h3{font-size:22px;letter-spacing:-.02em}.svc div p{margin-top:8px;color:var(--soft);font-size:15px}
.svc .ex{grid-column:9 / span 4;font-size:13px;line-height:1.7;color:var(--soft)}
.prices{margin-top:clamp(80px,14vh,160px)}
.prices ul{margin-top:24px;border-bottom:1px solid var(--rule)}
.prices li{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);padding:18px 0;border-top:1px solid var(--rule);align-items:baseline}
.prices b{grid-column:1 / span 4;font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.3rem,2vw,1.8rem);letter-spacing:-.02em}
.prices span{grid-column:5 / span 5;font-size:14px;color:var(--soft)}
.prices em{grid-column:10 / span 3;justify-self:end;font-style:normal;text-align:right}
.prices em small{font-size:12px;color:var(--soft);margin-right:8px}
.prices strong{font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.6rem,2.6vw,2.4rem);letter-spacing:-.03em}
.pnote{margin-top:16px;font-size:13px;color:var(--soft);max-width:60ch}
/* process */
.steps{border-bottom:1px solid var(--rule)}
.steps li{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);padding:26px 0;border-top:1px solid var(--rule);align-items:baseline}
.steps span{grid-column:1 / span 2;font-family:Fraunces,serif;font-weight:300;font-size:clamp(2.4rem,4.6vw,4.4rem);line-height:.9}
.steps h3{grid-column:3 / span 4;font-size:clamp(1.4rem,2.2vw,2rem);letter-spacing:-.025em}
.steps p{grid-column:7 / span 4;font-size:15px;color:var(--soft)}
.steps small{grid-column:11 / span 2;justify-self:end;font-size:10.5px;font-weight:500;letter-spacing:.16em;text-transform:uppercase}
/* questions */
.qa{border-bottom:1px solid var(--rule);max-width:980px;margin-left:auto}
.qa details{border-top:1px solid var(--rule)}
.qa summary{list-style:none;cursor:pointer;padding:22px 40px 22px 0;position:relative;font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.25rem,1.9vw,1.7rem);letter-spacing:-.02em}
.qa summary::-webkit-details-marker{display:none}
.qa summary::after{content:"+";position:absolute;right:0;top:20px;font-family:Archivo,sans-serif;font-size:22px;font-weight:300}
.qa details[open] summary::after{content:"\2212"}
.qa details p{padding:0 0 24px;max-width:62ch;color:var(--soft)}
/* contact */
#contact{margin-top:clamp(100px,18vh,220px);padding-bottom:clamp(80px,14vh,160px);background:var(--ink);color:var(--paper)}
#contact .sn{border-top-color:var(--paper)}
.ch{max-width:13ch}
.cgrid{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);margin-top:clamp(40px,8vh,80px);align-items:end}
.cgrid p{grid-column:1 / span 5;font-size:18px;color:rgba(236,234,227,.75)}
.cgrid div{grid-column:8 / span 5;display:flex;flex-direction:column;gap:14px;align-items:flex-start}
.cgrid small{font-size:13px;color:rgba(236,234,227,.6)}
footer{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;padding:22px var(--g);background:var(--ink);color:rgba(236,234,227,.6);font-size:12px;border-top:1px solid rgba(236,234,227,.18)}
footer a{color:inherit}

/* scroll story (wide screens only) */
.story{display:none}
@media(min-width:821px) and (prefers-reduced-motion:no-preference){
  html.js .story{display:block;height:calc(var(--n) * 190vh);margin-top:-40px}
  html.js .pjs{display:none}
  .stage{position:sticky;top:57px;height:calc(100vh - 57px);display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:var(--g);align-items:center}
  .st-text{grid-column:1 / span 4;position:relative;align-self:stretch}
  .st-t{position:absolute;left:0;right:0;top:50%;transform:translateY(-40%);opacity:0;transition:opacity .7s var(--ease),transform .9s var(--ease);pointer-events:none}
  .st-t.on{opacity:1;transform:translateY(-50%);pointer-events:auto}
  .st-t h3{margin-top:18px;font-size:clamp(2rem,3.4vw,3.6rem);line-height:.98;letter-spacing:-.04em}
  .st-t .pdid{margin-top:22px;font-size:15.5px;max-width:42ch}
  .st-t .pnow{margin-top:16px;font-size:13px;color:var(--soft)}
  .st-t .pnow .tl{color:var(--ink);margin-left:8px}
  .st-count{position:absolute;left:0;bottom:clamp(24px,5vh,48px);font-size:11px;font-weight:500;letter-spacing:.16em;color:var(--soft)}
  .st-count b{color:var(--ink);font-weight:500}
  .st-view{grid-column:5 / span 8;position:relative;height:min(74vh,640px);overflow:hidden;background:var(--paper-2);border:1px solid var(--rule)}
  .st-i{position:absolute;inset:0;margin:0;overflow:hidden;background:var(--paper-2);transform:translate3d(0,100%,0);will-change:transform;box-shadow:0 -1px 0 var(--rule)}
  .st-i[data-k="0"]{transform:none}
  .st-i img{width:100%;height:100%;object-fit:cover;object-position:0 0;transform-origin:0 0;will-change:transform}
  .st-i.tall img{height:auto;object-fit:fill}
  .st-i .ph{position:absolute;right:4%;bottom:-6%;width:min(21%,190px);height:auto!important;border:1px solid var(--ink);box-shadow:none;transform:none}
  .st-i.phone img{width:auto;height:118%;margin:6% auto 0;object-fit:contain;border:1px solid var(--rule)}
}

/* motion: one slow fade, once */
html.js .rv{opacity:0;transition:opacity 1.2s var(--ease)}html.js .rv.in{opacity:1}
@media (prefers-reduced-motion:reduce){html.js .rv{opacity:1;transition:none}}
/* phones */
@media(max-width:820px){
  .top{grid-template-columns:1fr auto}.top nav{display:none}
  .hgrid,.pmeta,.pj,.svc li,.prices li,.steps li,.also li a,.cgrid,.films{display:block}
  .hcta{margin-top:28px}.strip{display:none}
  .pj .pimg,.pj.phone .pimg{width:100%}.pj.phone .pimg img{width:64%}
  .pmeta > *,.pj.phone .pmeta > *{margin-top:14px}
  .svc .big{display:block;margin-bottom:12px}.svc .ex,.steps p,.steps small,.prices span,.prices em,.also span{display:block;margin-top:8px;text-align:left}
  .prices em{justify-self:start}.film + .film{margin-top:36px}.film.f2,.film.f3{width:72%;margin-left:auto}
  .also b{display:block;margin-top:6px}.cgrid div{margin-top:28px}.qa{margin-left:0}}
'''

JS = r'''<script>(function(){
document.documentElement.classList.add('js');
var rv=[].slice.call(document.querySelectorAll('.rv'));
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}})},{threshold:.12});rv.forEach(function(r){io.observe(r)});}
else rv.forEach(function(r){r.classList.add('in')});
var fs=[].slice.call(document.querySelectorAll('.film'));
function play(f){var v=f.querySelector('video');try{v.currentTime=0}catch(x){}var p=v.play();f.classList.add('playing');if(p&&p.catch)p.catch(function(){f.classList.remove('playing')});}
fs.forEach(function(f){var v=f.querySelector('video');f.querySelector('.fplay').addEventListener('click',function(){play(f)});
  v.addEventListener('click',function(){if(v.paused)play(f);else{v.pause();f.classList.remove('playing')}});v.addEventListener('ended',function(){f.classList.remove('playing')});});
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){var fo=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting&&en.intersectionRatio>.6){fo.unobserve(en.target);play(en.target)}})},{threshold:[.6]});fs.forEach(function(f){fo.observe(f)});}
})();
(function(){var st=document.querySelector('.story');if(!st)return;
  var imgs=[].slice.call(st.querySelectorAll('.st-i')),txt=[].slice.call(st.querySelectorAll('.st-t')),cnt=st.querySelector('.st-count b'),N=imgs.length,on=-1,ease=function(t){return t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2};
  function f(){var r=st.getBoundingClientRect(),vh=innerHeight;
    if(getComputedStyle(st).display==='none'||r.bottom<-vh||r.top>vh*2){requestAnimationFrame(f);return;}
    var p=Math.min(1,Math.max(0,-r.top/(r.height-vh))),seg=p*N,i=Math.min(N-1,Math.floor(seg)),l=seg-i;
    imgs.forEach(function(im,k){var g=im.firstChild,ph=im.querySelector('.ph'),c;
      if(k<=i)c=0;else if(k===i+1)c=1-ease(Math.min(1,Math.max(0,(l-.55)/.45)));else c=1;
      if(k===0)c=0;im.style.transform='translate3d(0,'+(c*100).toFixed(2)+'%,0)';
      var z=k===i?l:(k<i?1:0);
      if(ph){var pz=ease(Math.min(1,Math.max(0,(z-.1)/.55))),over=Math.max(0,g.offsetHeight-im.offsetHeight);
        g.style.transform='translate3d(0,'+(-pz*over).toFixed(1)+'px,0)';ph.style.transform='translate3d(0,'+(-z*14).toFixed(2)+'%,0)';}
      else g.style.transform='scale('+(1.1-z*.04).toFixed(4)+') translate3d(0,'+(-z*4).toFixed(2)+'%,0)';});
    var a=l>.78&&i<N-1?i+1:i;
    if(a!==on){on=a;txt.forEach(function(t,k){t.classList.toggle('on',k===a)});cnt.textContent=('0'+(a+1)).slice(-2);}
    requestAnimationFrame(f);}
  requestAnimationFrame(f);})();
</script>'''

doc = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Loose Ends | Version 2</title><meta name="robots" content="noindex,nofollow">
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%s</style></head><body>
<div class="top"><b>Loose Ends</b><nav><a href="#work">Work</a><a href="#services">Services</a><a href="#process">Process</a><a href="#questions">Questions</a></nav><a class="r tl" href="/#contact">Free review</a></div>
<main>
%s
%s
%s
%s
%s
%s
</main>
<footer><span>Loose Ends. Websites, automation and AI.</span><a href="/">Current version of the site</a></footer>
%s
</body></html>''' % (CSS, hero, work, services, process, questions, close, JS)

os.makedirs("../v2", exist_ok=True)
open("../v2/index.html", "w").write(doc)
print("v2 ok", len(doc))
