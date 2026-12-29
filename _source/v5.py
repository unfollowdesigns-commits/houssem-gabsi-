# Version 5 of the home page: built the way studio and agency websites are built, to bring in enquiries.
# Order: hero, what I do (each service with its price and a real project), work, steps with their prices,
# what working with me is like, questions, and the enquiry form. All the wording is in v5words.py.
# Writes ../v5/index.html (not indexed). Run after build.py, which it reads the project drawings from.
import html, os, re
import v5words as W
from cases import HERO_BTN, HERO_LINK, CASES, PRODUCTS, PRICING, CLOSE_HEAD, CLOSE_TEXT, CLOSE_NOTE, FOOT_DESC
from work import WORKPAGES
from v5draw import DRAW

e = lambda x: html.escape(x, quote=True)
SRC = open("build.py").read()
FONTS = "\n".join(l for l in SRC.splitlines() if l.startswith("@font-face"))
EMAIL = re.search(r'^EMAIL\s*=\s*"([^"]*)"', SRC, re.M).group(1)
FORM_ACTION = re.search(r'^FORM_ACTION\s*=\s*"([^"]*)"', SRC, re.M).group(1)
WORK = CASES + PRODUCTS

# the project drawings, taken from the built home page
MAIN = open("../index.html").read()
VZ = {}
for part in MAIN.split('<article class="case" id="case-')[1:]:
    m = re.search(r'<div class="cviz"[^>]*>(<svg.*?</svg>)', part, re.S)
    if m:
        VZ[int(part.split('"')[0])] = m.group(1)
VZ.update(DRAW)

# real pictures of the work, where there is one: file, width, height, what it shows. No client names in them.
SHOTS = {0: ("card-search.webp", 720, 340, "Home page of the search firm's website"),
         2: ("card-yoga.webp", 920, 1010, "The booking app on a phone: this week's days and class filters"),
         5: ("card-vero.webp", 1280, 800, "Vero's home page, with a ranked shortlist"),
         6: ("card-zonedinout.webp", 1280, 800, "ZonedInOut's home page, with a price chart and its score")}
def view(k):
    if k not in SHOTS:
        return '<div class="pv">%s</div>' % VZ.get(k, "")
    f, w, h, alt = SHOTS[k]
    return ('<div class="pv shot%s"><img src="/media/%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async"></div>'
            % (" tall" if h > w else "", f, w, h, e(alt)))

def card(k, cls=""):
    kind, who, title, text, now = W.WORK[k]
    return ('<a class="pl rv %s" href="/work/%s/"><figure>%s<figcaption><small>%s<i>%s</i></small><b>%s</b><span>%s</span><em>%s</em></figcaption></figure></a>'
            % (cls, WORKPAGES[k]["slug"], view(k), e(kind), e(who), e(title), e(text), e(now)))

# ── menu ──
nav = '''<header class="nav"><a class="brand" href="#top">Loose Ends</a>
<nav class="links" aria-label="Sections">%s</nav>
<a class="btn sm" href="#contact">%s</a></header>''' % ("".join('<a href="%s">%s</a>' % (h, e(t)) for t, h, _ in W.MENU[:-1]), e(HERO_BTN))

# ── hero: text on the left, a sample of handled work on the right ──
FEED = [("08:12", "Enquiry answered", "Reply drafted, approved and sent", "Inbox", 1),
        ("09:30", "Booking confirmed", "Reminder set for the day before", "Calendar", 1),
        ("10:05", "Invoice followed up", "Reminder approved and sent", "Accounting", 1),
        ("11:40", "Weekly figures sent", "Dashboard shared with the team", "Slack", 1),
        ("12:15", "Proposal drafted", "In your format, ready for your OK", "Claude", 0)]
feed = ''.join('<li class="fi%s" style="--d:%d"><time>%s</time><span><b>%s</b><small>%s &middot; %s</small></span><em>%s</em></li>'
               % ("" if ok else " wait", 5 + n, t, e(a), e(b), e(c), "Done" if ok else "Needs your OK")
               for n, (t, a, b, c, ok) in enumerate(FEED))
hero = '''<section class="hero" id="top"><div class="wrap hg">
  <div class="ht">
  <p class="eyebrow ld" style="--d:0">%s</p>
  <h1 class="ld" style="--d:1">%s</h1>
  <p class="sub ld" style="--d:2">%s</p>
  <div class="ctas ld" style="--d:3"><a class="btn" href="#contact">%s</a><a class="btn ghost" href="#work">%s</a></div>
  <ul class="proof ld" style="--d:4">%s</ul>
  </div>
  <figure class="feed ld" style="--d:3" aria-hidden="true"><div class="fh"><span>Handled today</span><span>Sample</span></div><ol>%s</ol>
    <figcaption>%s</figcaption></figure>
</div></section>''' % (e(W.EYEBROW), e(W.HEAD), e(W.INTRO), e(HERO_BTN), e(HERO_LINK),
                      "".join('<li>%s</li>' % e(x) for x in W.PROOF), feed, e(W.FEED_NOTE))

# ── selected work ──
# Houssem's own films. They play only when someone presses play. The last two use sample data and say so.
FILMS = [("whatido", "Typography in motion", "Title film for the studio.", "Made for Loose Ends."),
         ("leak", "Motion graphic", "Where money slips away in a week.", "Sample data."),
         ("shortlist", "Product film", "Interview notes turned into a shortlist.", "Sample data.")]
def film(f, kind, title, note):
    return ('<figure class="pl fm rv"><div class="pv"><video playsinline preload="none" poster="/media/%s.jpg" width="1080" height="1350">'
            '<source src="/media/%s.webm" type="video/webm"><source src="/media/%s-s.mp4" type="video/mp4"></video>'
            '<button class="fplay" type="button" aria-label="Play: %s">Play</button></div><figcaption><small>%s</small><b>%s</b><span>%s</span></figcaption></figure>'
            % (f, f, f, e(title), e(kind), e(title), e(note)))
work = '''<section id="work"><div class="wrap">
  <div class="sh rv"><h2>%s</h2></div>
  <div class="plates" tabindex="0" role="group" aria-label="%s">%s</div><p class="swipe" aria-hidden="true">Swipe</p>
  <h3 class="sub-h rv">%s</h3>
  <div class="plates" tabindex="0" role="group" aria-label="%s">%s</div><p class="swipe" aria-hidden="true">Swipe</p>
  <h3 class="sub-h rv">%s</h3>
  <div class="plates" tabindex="0" role="group" aria-label="%s">%s</div><p class="swipe" aria-hidden="true">Swipe</p>
</div></section>''' % (e(W.WORK_HEAD), e(W.WORK_HEAD), card(0, "p1") + card(2, "p2") + "".join(card(k) for k in (3, 1, 4)),
                      e(W.OWN_HEAD), e(W.OWN_HEAD), "".join(card(k) for k in (5, 6, 7)), e(W.FILMS_HEAD), e(W.FILMS_HEAD), "".join(film(*f) for f in FILMS))

# ── what I do: each service with its price and a real project ──
P = {name: (price, frm) for name, price, frm, _ in PRICING}
def price(name):
    p, f = P.get(name, (name, ""))
    return '%s%s%s' % ('<small>from </small>' if f == "from" else "", e(p), '<small> a month</small>' if f == "a month" else "")
services = '''<section id="services"><div class="wrap">
  <div class="sh rv"><h2>%s</h2><p class="intro">%s</p></div>
  <ul class="cat">%s</ul>
  <div class="conn rv"><h3>%s</h3><p>%s</p></div>
</div></section>''' % (e(W.SERVICES_HEAD), e(W.SERVICES_INTRO),
                      "".join('<li class="ci rv"><h3>%s</h3><div class="cd"><p>%s</p><p class="cl"><a href="/work/%s/"><span>Example:</span> %s</a><a href="#contact" data-topic="%s">%s<span class="vh"> about %s</span></a></p></div><p class="cp">%s</p></li>'
                              % (e(t), e(d), WORKPAGES[k]["slug"], e(ex), e(t), e(W.ASK), e(t.lower() if not t.startswith("AI") else t), price(pn)) for t, d, k, ex, pn in W.SERVICES),
                      e(W.TOOLS_HEAD), e(W.TOOLS_TEXT))

# ── the steps, each with its price ──
process = '''<section id="process" class="tint"><div class="wrap">
  <div class="sh rv"><h2>%s</h2><p class="intro">%s</p></div>
  <ol class="steps rv">%s</ol>
  <div class="pr-cta rv"><a class="btn" href="#contact">%s</a></div>
</div></section>''' % (e(W.STEPS_HEAD), e(W.STEPS_INTRO),
                      "".join('<li style="--i:%d"><h3>%d. %s</h3><p class="sp">%s</p><p>%s</p></li>' % (i, i + 1, e(t), price(pn), e(d))
                              for i, (t, d, pn) in enumerate(W.STEPS)), e(W.STEPS_BTN))

# ── what working with me is like ──
why = '''<section id="why"><div class="wrap">
  <div class="sh rv"><h2>%s</h2></div>
  <div class="rules">%s</div>
</div></section>''' % (e(W.WHY_HEAD), "".join('<div class="rl rv" style="--i:%d"><h3>%s</h3><p>%s</p></div>' % (i, e(a), e(b)) for i, (a, b) in enumerate(W.WHY)))

# ── questions ──
faq = '''<section id="questions"><div class="wrap qa-w">
  <div class="sh rv"><h2>Questions people ask first.</h2></div>
  <div class="qa rv">%s</div>
</div></section>''' % "".join('<details><summary>%s<i aria-hidden="true"></i></summary><p>%s</p></details>' % (e(q), e(a)) for q, a in W.FAQ)

# ── contact, with the form on the page ──
TOPICS = [s[0] for s in W.SERVICES] + ["Not sure yet"]
contact = '''<section id="contact" class="dark"><div class="wrap ct">
  <div class="ct-l rv"><h2>%s</h2><p class="lead">%s</p>%s</div>
  <form class="ct-f rv" id="cf" novalidate>
    <div class="row"><label>Name<input name="name" autocomplete="name" required></label><label>Work email<input name="email" type="email" autocomplete="email" required></label></div>
    <label><span>Business <i>optional</i></span><input name="firm" autocomplete="organization"></label>
    <fieldset><legend>Interested in</legend><div class="chips">%s</div></fieldset>
    <label><span>What takes up most of your week? <i>optional</i></span><textarea name="brief" rows="4"></textarea></label>
    <div class="ft-row"><button class="btn" type="submit">%s</button><p class="msg" id="cfm" role="status">%s</p></div>
  </form>
</div></section>''' % (e(CLOSE_HEAD), e(CLOSE_TEXT),
                      ('<p class="mail">Or write to <a href="mailto:%s">%s</a></p>' % (e(EMAIL), e(EMAIL))) if EMAIL else "",
                      "".join('<label><input type="checkbox" name="topic" value="%s"><span>%s</span></label>' % (e(t), e(t)) for t in TOPICS),
                      e(W.SEND), e(CLOSE_NOTE))

foot = '''<footer class="foot"><div class="wrap"><div class="fg">
  <div><a class="brand" href="#top">Loose Ends</a><p>%s</p></div>
  <nav aria-label="Pages">%s<a href="/blog/">Blog</a></nav>
  <div><a class="btn sm light" href="#contact">%s</a></div>
</div></div></footer>''' % (e(FOOT_DESC), "".join('<a href="%s">%s</a>' % (h, e(t)) for t, h, _ in W.MENU[:-1]), e(HERO_BTN))

CSS = FONTS + r'''
:root{--wall:#E9E7DE;--paper:#E9E7DE;--paper2:#DFDCD1;--ink:#1B201C;--soft:#4E554E;--rule:rgba(27,32,28,.14);--door:#2B4C6F;--ochre:#1B201C;--sand:#CFC9B8;
  --navy:radial-gradient(70% 90% at 80% 10%,#2B4C6F 0%,rgba(43,76,111,0) 70%),radial-gradient(60% 80% at 8% 100%,#22374f 0%,rgba(34,55,79,0) 70%),#1B201C;
  --wrap:1200px;--gut:clamp(16px,4vw,40px);--sec:clamp(64px,7.6vw,108px);--r:16px;--ease:cubic-bezier(.16,1,.3,1);
  --h1:clamp(2.5rem,5.6vw,5.1rem);--h2:clamp(2rem,3.8vw,3.3rem);--h3:clamp(1.2rem,1.6vw,1.5rem);--lede:clamp(1.02rem,1.2vw,1.14rem)}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:96px}
body{background:var(--paper);color:var(--ink);font:400 16px/1.55 Archivo,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:90;opacity:.45;background:url(/grain.png);background-size:96px 96px}
a{color:inherit}ul,ol{list-style:none}
h1,h2,h3{font-family:Fraunces,Georgia,serif;font-weight:300;letter-spacing:-.02em;line-height:1.06}
.wrap{width:min(var(--wrap),100% - 2 * var(--gut));margin:0 auto}
section{padding:var(--sec) 0}
.lab{font-size:12px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--soft)}
.sh{margin-bottom:clamp(28px,3.6vw,48px);max-width:760px}.sh h2{font-size:var(--h2)}
.sh .intro{margin-top:18px;font-size:var(--lede);color:var(--soft);max-width:56ch}
.sub-h{font-size:clamp(1.5rem,2.4vw,2.2rem);margin:clamp(56px,6vw,84px) 0 clamp(20px,2.4vw,32px)}
.btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 26px;border-radius:999px;background:var(--ink);color:var(--paper);
  text-decoration:none;font-weight:500;font-size:15px;border:1px solid var(--ink);transition:transform .3s var(--ease),background .3s,color .3s;cursor:pointer;font-family:inherit}
.btn:hover{transform:translateY(-2px)}
.btn.sm{height:42px;padding:0 18px;font-size:14px}
.btn.ghost{background:transparent;color:inherit;border-color:currentColor}
.btn.light,.hero .btn:not(.ghost),.dark .btn{background:var(--paper);color:var(--ink);border-color:var(--paper)}

/* menu: stays on screen, the button is always one tap away */
.nav{position:fixed;z-index:50;top:12px;left:50%;transform:translateX(-50%);width:min(var(--wrap),100% - 24px);height:60px;display:flex;align-items:center;justify-content:space-between;gap:20px;
  padding:0 8px 0 22px;border-radius:999px;background:rgba(233,231,222,.94);box-shadow:0 1px 0 rgba(27,32,28,.06),0 10px 30px rgba(0,0,0,.08)}
/* it steps aside while you read down, and comes back as soon as you scroll up */
.nav{transition:transform .45s var(--ease)}.nav.away:not(:has(:focus-visible)){transform:translate(-50%,-90px)}
.brand{white-space:nowrap;font-family:Fraunces,serif;font-size:18px;text-decoration:none}
.links{display:flex;gap:26px}.links a{font-size:14px;color:var(--soft);text-decoration:none}.links a:hover{color:var(--ink)}

/* hero */
.hero{margin:10px;border-radius:22px;background:var(--navy);color:var(--paper);padding:clamp(120px,15vh,160px) 0 clamp(56px,8vh,90px);min-height:min(94vh,880px);display:flex;align-items:center}
.eyebrow{font-size:14px;color:rgba(233,231,222,.7)}
.hg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,440px);gap:clamp(40px,6vw,96px);align-items:center}
.feed{margin:0;background:var(--paper);color:var(--ink);border-radius:4px;padding:22px 24px 16px;box-shadow:0 40px 70px -40px rgba(0,0,0,.75)}
.fh{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:12px;border-bottom:1px solid var(--ink);font-size:14px;font-weight:500}
.fh span:last-child{color:var(--soft);font-weight:400;font-size:13px}
.fi{display:grid;grid-template-columns:48px minmax(0,1fr) auto;gap:12px;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--rule);
  opacity:0;transform:translateY(8px);animation:ld .7s var(--ease) forwards;animation-delay:calc(var(--d) * .12s + .1s)}
.fi time{font-size:12.5px;color:var(--soft);font-variant-numeric:tabular-nums}
.fi span{min-width:0;display:grid;gap:2px}.fi b{font-weight:500;font-size:14.5px}
.fi small{font-size:12.5px;color:var(--soft)}
.fi em{font-style:normal;font-size:12px;color:var(--soft)}
.fi.wait em{color:var(--ink);font-weight:500;border:1px solid var(--ink);border-radius:3px;padding:3px 8px}
.feed figcaption{padding-top:12px;font-size:11.5px;letter-spacing:.02em;color:var(--soft)}
.hero h1{font-size:clamp(2.3rem,4.3vw,3.9rem);max-width:17ch;margin-top:18px;text-wrap:balance}
.sub{margin-top:24px;max-width:58ch;font-size:var(--lede);color:rgba(233,231,222,.8)}
.ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:34px}
.proof{display:flex;flex-wrap:wrap;gap:10px 0;margin-top:36px;padding-top:24px;border-top:1px solid rgba(233,231,222,.16);font-size:14px;color:rgba(233,231,222,.78)}
.proof li{padding-right:20px}.proof li + li{padding-left:20px;border-left:1px solid rgba(233,231,222,.25)}
.ld{opacity:0;transform:translateY(14px);animation:ld .8s var(--ease) forwards;animation-delay:calc(var(--d) * .08s + .1s)}
@keyframes ld{to{opacity:1;transform:none}}

/* work */

.pl{display:block;text-decoration:none;color:inherit}
.pl figure{margin:0}
.pv{background:var(--paper2);border:1px solid var(--rule);border-radius:2px;aspect-ratio:595/476;overflow:hidden}
.pv svg{width:100%;height:100%;display:block}.mfv img{display:block;width:100%;height:100%;object-fit:cover;object-position:0 0}
.pv.shot{aspect-ratio:auto}.pv.shot img{display:block;width:100%;height:auto}
.pv.tall{padding:14% 10% 0;aspect-ratio:1}.pv.tall img{border-radius:14px 14px 0 0;box-shadow:0 0 0 1px var(--rule)}
.fm{margin:0}.fm .pv{position:relative;aspect-ratio:4/5}.fm video{display:block;width:100%;height:100%;object-fit:cover;background:var(--ink)}
.fplay{position:absolute;right:14px;bottom:14px;height:44px;padding:0 20px;border:0;border-radius:999px;background:var(--paper);color:var(--ink);font:500 14px Archivo,sans-serif;box-shadow:0 0 0 1px var(--rule);cursor:pointer}
.fplay:hover{background:#fff}.fplay:focus-visible{outline:2px solid var(--door);outline-offset:3px}.fplay[hidden]{display:none}
.pl figcaption{display:grid;gap:8px;padding-top:16px}
.pl figcaption small{display:flex;flex-wrap:wrap;gap:0 10px;font-size:13px;color:var(--ink);font-weight:500}
.pl figcaption small i{font-style:normal;font-weight:400;color:var(--soft)}
.pl figcaption b{justify-self:start;font-family:Fraunces,serif;font-weight:300;font-size:var(--h3);line-height:1.18;letter-spacing:-.01em;max-width:26ch}
.pl figcaption span{font-size:14.5px;color:var(--soft);max-width:46ch}
.pl figcaption em{font-style:normal;font-size:13px;color:var(--soft);padding-top:8px;border-top:1px solid var(--rule)}
.pl b{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .5s var(--ease)}
.pl:hover b,.pl:focus-visible b{background-size:100% 1px}
.plates{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2.4vw,32px);row-gap:clamp(48px,5vw,72px);align-items:start}
.pl{grid-column:span 4}.pl:not(.p1):not(.p2):not(.fm) .pv{aspect-ratio:16/10;padding:0}
.p1{grid-column:span 8}.p1 figcaption b{font-size:clamp(1.5rem,2.4vw,2.2rem)}
.pv .d{opacity:0;transform:translateY(6px);transition:opacity .6s var(--ease),transform .6s var(--ease);transition-delay:calc(var(--j,0) * 70ms + 150ms)}
.in .pv .d{opacity:1;transform:none}

/* services */
.tint{background:var(--paper2)}
.cat{border-top:1px solid var(--ink)}
.ci{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,6fr) minmax(0,2.2fr);gap:clamp(16px,2.4vw,32px);align-items:baseline;padding:clamp(24px,2.6vw,34px) 0 clamp(14px,1.6vw,22px);border-bottom:1px solid var(--rule)}
.ci h3{font-size:clamp(1.5rem,2.4vw,2.2rem)}
.cd p{font-size:16px;max-width:56ch}
.cl{display:flex;flex-wrap:wrap;gap:0 28px;margin-top:4px;max-width:none!important}
.cd a{display:inline-block;padding:11px 0;font-size:14.5px;font-weight:500;text-underline-offset:4px;text-decoration-thickness:1px}.cd a span{font-weight:400;color:var(--soft)}
.cd a:hover{color:var(--door)}
.cp,.sp{font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.5rem,2.2vw,2rem);line-height:1.1;font-variant-numeric:tabular-nums}
.cp{text-align:right}.cp small,.sp small{font-family:Archivo,sans-serif;font-weight:400;font-size:13px;color:var(--soft)}
.conn{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,6fr) minmax(0,2.2fr);gap:clamp(16px,2.4vw,32px);padding-top:clamp(24px,2.6vw,34px)}
.conn h3{font-size:var(--h3)}.conn p{color:var(--soft);max-width:64ch}

/* why */
.dark{background:var(--navy);color:var(--paper);margin:10px;border-radius:22px}
.dark .lab{color:rgba(233,231,222,.6)}
.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:0 clamp(24px,4vw,56px)}
.rl{padding:24px 0 0;border-top:1px solid var(--ink)}
.rl h3{font-size:var(--h3)}.rl p{margin-top:10px;color:var(--soft)}

/* process */
.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(16px,2vw,28px);counter-reset:s}
.steps li{position:relative;padding-top:26px}
.steps li::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:var(--ink);transform:scaleX(0);transform-origin:0 0;transition:transform .9s var(--ease);transition-delay:calc(var(--i) * 140ms)}
.steps li::after{content:"";position:absolute;left:0;top:-4px;width:9px;height:9px;border-radius:50%;background:var(--ink);transform:scale(0);transition:transform .5s var(--ease);transition-delay:calc(var(--i) * 140ms + 200ms)}
.steps.in li::before{transform:scaleX(1)}.steps.in li::after{transform:scale(1)}
.steps h3{font-family:Archivo,sans-serif;font-weight:500;font-size:15px;letter-spacing:0;line-height:1.3}
.steps p{margin-top:12px;font-size:14.5px;color:var(--soft)}.steps .sp{margin-top:6px;font-size:clamp(1.4rem,1.9vw,1.75rem);color:var(--ink);white-space:nowrap}

/* prices */
.pr-cta{display:flex;align-items:center;gap:20px;flex-wrap:wrap;margin-top:36px}

/* questions */
.qa-w{display:grid;grid-template-columns:4fr 7fr;gap:clamp(32px,5vw,80px)}
.qa-w .sh{margin-bottom:0}
.qa{border-top:1px solid var(--rule)}
.qa details{border-bottom:1px solid var(--rule)}
.qa summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;padding:22px 0;font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.1rem,1.4vw,1.3rem)}
.qa summary::-webkit-details-marker{display:none}
.qa summary i{position:relative;width:14px;height:14px;flex:none;margin-top:6px}
.qa summary i::before,.qa summary i::after{content:"";position:absolute;left:0;right:0;top:6px;height:1.5px;background:currentColor;transition:transform .3s var(--ease)}
.qa summary i::after{transform:rotate(90deg)}.qa details[open] summary i::after{transform:none}
.qa details p{padding:0 0 24px;max-width:62ch;color:var(--soft)}

/* contact */
.ct{display:grid;grid-template-columns:5fr 6fr;gap:clamp(32px,6vw,96px);align-items:start}
.ct h2{font-size:var(--h2)}
.lead{margin-top:20px;font-size:var(--lede);color:rgba(233,231,222,.8);max-width:46ch}
.mail{margin-top:28px;font-size:14px;color:rgba(233,231,222,.8)}
.ct-f{background:var(--paper);color:var(--ink);border-radius:var(--r);padding:clamp(22px,3vw,36px);display:grid;gap:16px}
.ct-f label{display:grid;gap:6px;font-size:13px;font-weight:500}
.ct-f input:not([type=checkbox]),.ct-f textarea{font:inherit;font-weight:400;font-size:16px;padding:12px 14px;border:1px solid rgba(27,32,28,.22);border-radius:10px;background:#F3F2EC;color:var(--ink)}
.ct-f input:focus,.ct-f textarea:focus{outline:2px solid var(--door);outline-offset:1px}
.ct-f label i{font-style:normal;font-weight:400;color:var(--soft)}
.ct-f [aria-invalid=true]{border-color:#9A2F1F!important}.er{color:#9A2F1F;font-weight:400}
.row{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
fieldset{border:0}legend{font-size:13px;font-weight:500;margin-bottom:8px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips label{display:block}.chips input{position:absolute;opacity:0}
.chips span{display:inline-flex;align-items:center;min-height:44px;padding:0 15px;border:1px solid rgba(27,32,28,.22);border-radius:999px;font-weight:400;font-size:13.5px;cursor:pointer}
.chips input:checked + span{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.chips input:focus-visible + span{outline:2px solid var(--door)}
.ct-f .btn{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.ft-row{display:flex;align-items:center;gap:16px;flex-wrap:wrap}.msg{font-size:13.5px;color:var(--soft)}

.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}
.swipe{display:none}.plates:focus-visible,a:focus-visible,.btn:focus-visible,summary:focus-visible{outline:2px solid var(--door);outline-offset:4px}
.dark a:focus-visible,.hero a:focus-visible{outline-color:var(--paper)}

/* footer */
.foot{padding:56px 0 40px}
.fg{display:grid;grid-template-columns:5fr 4fr 3fr;gap:32px;align-items:start}
.fg p{margin-top:12px;font-size:14px;color:var(--soft);max-width:44ch}
.fg nav{display:grid;grid-template-columns:1fr 1fr;font-size:15px;margin-top:-10px}.fg nav a{padding:10px 0;text-decoration:none;color:var(--soft)}
.fg > div:last-child{justify-self:end}.foot .btn.light{background:var(--ink);color:var(--paper);border-color:var(--ink)}

/* calm reveal: each block rises once as it comes into view */
.rv{opacity:0;transform:translateY(18px);transition:opacity .7s var(--ease),transform .7s var(--ease);transition-delay:calc(var(--i,0) * 80ms)}
.rv.in{opacity:1;transform:none}
.steps.rv{opacity:1;transform:none}

@media(max-width:1020px){.links{display:none}.ci{grid-template-columns:minmax(0,1fr) auto}.cd{grid-column:1 / -1;grid-row:2}}
@media(max-width:820px){
  .conn,.rules,.qa-w,.ct,.fg{grid-template-columns:1fr}
  .rules{row-gap:32px}
  /* the work is a row you swipe through, so the page stays short */
  .plates{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 calc(-1 * var(--gut));padding:0 var(--gut);scroll-padding:0 var(--gut);scrollbar-width:none}
  .plates::-webkit-scrollbar{display:none}.plates .pl{flex:0 0 min(82%,420px);scroll-snap-align:start;opacity:1;transform:none}.plates .pv .d{opacity:1;transform:none}
  .plates .pl:not(.fm) .pv{aspect-ratio:16/10}.pv.shot:not(.tall) img{height:100%;object-fit:cover;object-position:34% 0}.pv.tall{padding:8% 14% 0!important}
  .p1 figcaption b{font-size:var(--h3)}.swipe{display:flex;gap:8px;margin-top:18px;font-size:13px;color:var(--soft)}.swipe::after{content:"\2192"}
  .proof{display:grid;gap:6px;margin-top:28px;padding-top:20px}.proof li,.proof li + li{padding:0;border-left:0}
  .ctas{gap:8px;margin-top:28px}.ctas .btn{padding:0 19px;font-size:15px}.ct-f .btn{width:100%}
  .steps{grid-template-columns:1fr;gap:22px}.steps li{padding:0 0 0 26px}.steps li::before{left:4px;right:auto;top:6px;bottom:-22px;width:1px;height:auto;transform:scaleY(0)}
  .steps.in li::before{transform:scaleY(1)}.steps li::after{top:2px;left:0}.steps li:last-child::before{display:none}
  .row{grid-template-columns:1fr}.fg > div:last-child{justify-self:start}
  .hero{min-height:0}.hg{grid-template-columns:1fr}.fi:nth-child(n+4){display:none}.feed{padding:18px 18px 12px}.fi{grid-template-columns:42px minmax(0,1fr) auto}.nav{padding-left:18px}.nav .btn.sm{padding:0 14px}
}
@media(prefers-reduced-motion:reduce){.nav{transition:none}.rv,.ld,.fi,.pv .d{opacity:1!important;transform:none!important;animation:none!important;transition:none!important}}
'''

JS = r'''<script>(function(){
[].forEach.call(document.querySelectorAll('.fm'),function(t){var v=t.querySelector('video'),b=t.querySelector('.fplay');
  b.addEventListener('click',function(){[].forEach.call(document.querySelectorAll('.fm video'),function(o){if(o!==v)o.pause()});
    v.controls=true;b.hidden=true;v.play().catch(function(){});v.focus()});
  v.addEventListener('ended',function(){v.controls=false;b.hidden=false;v.load()});});
var els=[].slice.call(document.querySelectorAll('.rv'));
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.12});
  els.forEach(function(el){io.observe(el)});}else{els.forEach(function(el){el.classList.add('in')});}
/* "Ask about this" goes to the form with that service ticked */
[].forEach.call(document.querySelectorAll('[data-topic]'),function(a){a.addEventListener('click',function(){
  [].forEach.call(document.querySelectorAll('[name=topic]'),function(x){x.checked=x.value===a.dataset.topic});});});
var f=document.getElementById('cf'),m=document.getElementById('cfm'),ACT="FORMACTION",TO="FORMEMAIL";
f.addEventListener('submit',function(ev){ev.preventDefault();
  var bad=[[f.elements.name,f.elements.name.value.trim(),'Please add your name.'],[f.email,/.+@.+[.].+/.test(f.email.value),'Please add an email address I can reply to.']].filter(function(x){x[0].setAttribute('aria-invalid',x[1]?'false':'true');return !x[1]});
  [].forEach.call(f.querySelectorAll('.er'),function(x){x.remove()});
  if(bad.length){bad.forEach(function(x){var s=document.createElement('span');s.className='er';s.textContent=x[2];x[0].parentNode.appendChild(s)});bad[0][0].focus();return;}
  var t=[].map.call(f.querySelectorAll('[name=topic]:checked'),function(x){return x.value}).join(', ');
  var body='Name: '+f.elements.name.value+'\nEmail: '+f.email.value+'\nBusiness: '+f.firm.value+'\nInterested in: '+t+'\n\n'+f.brief.value;
  if(ACT.indexOf('http')===0){fetch(ACT,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){
      m.textContent=r.ok?'Thank you. I will reply personally.':'Something went wrong. Please try again.';if(r.ok)f.reset();}).catch(function(){m.textContent='Something went wrong. Please try again.';});}
  else if(TO.indexOf('@')>0){location.href='mailto:'+TO+'?subject='+encodeURIComponent('Free review request')+'&body='+encodeURIComponent(body);m.textContent='Your email app opens with the message ready to send.';}
  else{m.textContent='The enquiry address is being set up. Please check back shortly.';}});
})();</script>'''.replace("FORMACTION", FORM_ACTION).replace("FORMEMAIL", EMAIL)

# the menu pill steps aside while the page is read, and returns on the way up (only on /v5/, not on the menu comparison page)
NAV_JS = r'''<script>(function(){var n=document.querySelector('.nav'),y=scrollY,H=document.documentElement;
addEventListener('scroll',function(){var t=scrollY,d=t-y;if(H.classList.contains('mfix')){y=t;return;}if(Math.abs(d)<6)return;y=t;
  if(t<120||d<0||d>600)n.classList.remove('away');else n.classList.add('away');},{passive:true});})();</script>'''

doc = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Loose Ends | Version 5</title><meta name="robots" content="noindex,nofollow">
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%s</style></head><body>
%s
<main>%s%s%s%s%s%s%s</main>
%s
%s
</body></html>''' % (CSS, nav, hero, services, work, process, why, faq, contact, foot, JS)

if __name__ == "__main__":
    import v5menus  # writes /v5/ with the chosen menu, and /v5/menus/ with all ten
