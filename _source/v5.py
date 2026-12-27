# Version 5 of the home page: built the way studio and agency websites are built, to bring in enquiries.
# Order: menu with a button that stays visible, hero with two buttons, the tools it works with, selected work,
# services with starting prices, why work with me, process, prices, questions, and a contact form on the page.
# Writes ../v5/index.html (not indexed). Run after build.py, which it reads the project drawings from.
import html, os, re
from cases import (HEAD_TEXT, INTRO, HERO_EYEBROW, HERO_PROOF, HERO_BTN, HERO_LINK, HERO_TOOLS, CASES, PRODUCTS,
                   EXAMPLES, RULES, HOW, PROCESS_INTRO, PRICING, PRICING_INTRO, FAQ, CLOSE_HEAD, CLOSE_TEXT, CLOSE_NOTE,
                   CTA_NOTE, FOOT_DESC)
from parts import CONNECT_HEAD, CONNECT_INTRO, CONNECT_NOTE, CONNECTS
from work import WORKPAGES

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

# real pictures of the work, where there is one: file, width, height, phone version, what it shows. No client names in them.
SHOTS = {0: ("card-search.webp", 720, 340, None, "Home page of the search firm's website"),
         2: ("card-yoga.webp", 920, 1010, None, "The booking app on a phone: this week's days and class filters"),
         5: ("card-vero.webp", 1280, 800, ("card-vero-m.webp", 780, 780), "Vero's home page, with a ranked shortlist"),
         6: ("card-zonedinout.webp", 1280, 800, ("card-zonedinout-m.webp", 780, 860), "ZonedInOut's home page, with a price chart and its score")}
def view(k):
    if k not in SHOTS:
        return '<div class="pv">%s</div>' % VZ.get(k, "")
    f, w, h, m, alt = SHOTS[k]
    src = '<source media="(max-width:560px)" srcset="/media/%s" width="%d" height="%d">' % m if m else ""
    return ('<div class="pv shot%s"><picture>%s<img src="/media/%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async"></picture></div>'
            % (" tall" if h > w else "", src, f, w, h, e(alt)))

def card(k, n, cls=""):
    w = WORK[k]
    return ('<a class="pl rv %s" href="/work/%s/"><figure>%s<figcaption><span class="fg-n">Fig. %02d</span>'
            '<span class="fg-c"><small>%s</small><b>%s</b><span>%s</span></span></figcaption></figure></a>'
            % (cls, WORKPAGES[k]["slug"], view(k), n, e(w["kind"]), e(w["who"]), e(w["now"])))

# ── menu ──
nav = '''<header class="nav"><a class="brand" href="#top">Loose Ends</a>
<nav class="links" aria-label="Sections"><a href="#work">Work</a><a href="#services">Services</a><a href="#process">Process</a><a href="#pricing">Pricing</a><a href="#questions">Questions</a></nav>
<a class="btn sm" href="#contact">%s</a></header>''' % e(HERO_BTN)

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
    <figcaption>Fig. 00 &middot; One morning, followed up. Sample data.</figcaption></figure>
</div></section>''' % (e(HERO_EYEBROW), e(HEAD_TEXT), e(INTRO), e(HERO_BTN), e(HERO_LINK),
                      "".join('<li>%s</li>' % e(x) for x in HERO_PROOF), feed)

# ── selected work ──
# Houssem's own films. They play only when someone presses play. The last two use sample data and say so.
FILMS = [("whatido", "Typography in motion", "Title film for the studio.", "Made for Loose Ends."),
         ("leak", "Motion graphic", "Where money slips away in a week.", "Sample data."),
         ("shortlist", "Product film", "Interview notes turned into a shortlist.", "Sample data.")]
def film(n, f, kind, title, note):
    return ('<figure class="pl fm rv"><div class="pv"><video playsinline preload="none" poster="/media/%s.jpg" width="1080" height="1350">'
            '<source src="/media/%s.webm" type="video/webm"><source src="/media/%s-s.mp4" type="video/mp4"></video>'
            '<button class="fplay" type="button" aria-label="Play: %s">Play</button></div><figcaption><span class="fg-n">Fig. %02d</span>'
            '<span class="fg-c"><small>%s</small><b>%s</b><span>%s</span></span></figcaption></figure>'
            % (f, f, f, e(title), n, e(kind), e(title), e(note)))
work = '''<section id="work"><div class="wrap">
  <div class="sh rv"><p class="lab">Selected work</p><h2>Each project started with one loose end.</h2></div>
  <div class="plates">%s</div>
  <div class="sh sh-sm rv"><p class="lab">My own products</p></div>
  <div class="plates own">%s</div>
  <div class="sh sh-sm rv"><p class="lab">Films</p></div>
  <div class="plates three">%s</div>
</div></section>''' % ("".join(card(k, i + 1, "p%d" % (i + 1)) for i, k in enumerate((0, 2, 3, 1, 4))),
                      "".join(card(k, i + 6) for i, k in enumerate((5, 6, 7))),
                      "".join(film(i + 9, *f) for i, f in enumerate(FILMS)))

# ── services, each with its starting price ──
P = {name: (price, frm) for name, price, frm, _ in PRICING}
def price(name):
    p, f = P[name]
    return '<p class="cp"><small>%s</small><b>%s</b></p>' % ("from" if f == "from" else "a month" if f == "a month" else "", e(p))
SERV = [
    ("01", "Websites and apps.", "Websites, online shops, booking apps and dashboards, designed and built from scratch.",
     EXAMPLES["build"] + ["Visibility in search and AI answers (SEO and GEO)"], "Websites and online shops"),
    ("02", "Automation.", "Follow-ups, confirmations, reports and screening, built into the tools you already use. You approve anything before it's sent.",
     EXAMPLES["automate"][:5] + ["Connections between your email, calendar, CRM and shop"], "Automation"),
    ("03", "AI assistant setup.", "Most teams use a fraction of what their AI assistant can do. I set up Claude or another assistant around your work, connected to your own data.",
     EXAMPLES["automate"][5:], "AI assistant setup"),
    ("04", "Brand and content.", "A visual identity, and a simple way to write and post regularly in your own voice.",
     [x for x in EXAMPLES["create"] if "SEO" not in x], "Brand and content"),
]
services = '''<section id="services" class="tint"><div class="wrap">
  <div class="sh rv"><p class="lab">Services</p><h2>What I can do for you.</h2></div>
  <ol class="cat">%s</ol>
  <div class="conn rv"><div><h3>%s</h3><p>%s</p></div><ul>%s</ul></div>
</div></section>''' % ("".join('<li class="ci rv"><span class="cn">%s</span><h3>%s</h3><div class="cd"><p>%s</p><ul>%s</ul></div>%s</li>'
                              % (n, e(t), e(d), "".join("<li>%s</li>" % e(x) for x in xs), price(pn))
                              for i, (n, t, d, xs, pn) in enumerate(SERV)),
                      e(CONNECT_HEAD), e(CONNECT_INTRO + " " + CONNECT_NOTE),
                      "".join("<li><b>%s</b><span>%s</span></li>" % (e(t), e(d)) for _, t, d in CONNECTS))

# ── why work with me ──
why = '''<section id="why" class="dark"><div class="wrap">
  <div class="sh rv"><p class="lab">How I work</p><h2>What you can count on.</h2></div>
  <div class="rules">%s</div>
</div></section>''' % "".join('<div class="rl rv" style="--i:%d"><h3>%s</h3><p>%s</p></div>' % (i % 3, e(a), e(b)) for i, (a, b) in enumerate(RULES))

# ── process ──
process = '''<section id="process"><div class="wrap">
  <div class="sh rv"><p class="lab">Process</p><h2>How working together works.</h2><p class="intro">%s</p></div>
  <ol class="steps rv">%s</ol>
</div></section>''' % (e(PROCESS_INTRO), "".join('<li style="--i:%d"><span class="n">%02d</span><h3>%s</h3><p>%s</p><small>%s</small></li>'
                                                % (i, i + 1, e(a), e(b), e(c)) for i, (a, b, c) in enumerate(HOW)))

# ── prices ──
pricing = '''<section id="pricing" class="tint"><div class="wrap">
  <div class="sh rv"><p class="lab">Pricing</p><h2>Clear prices, agreed in writing.</h2><p class="intro">%s</p></div>
  <ul class="pr rv">%s</ul>
  <div class="pr-cta rv"><a class="btn" href="#contact">Start with the free review</a><span>%s</span></div>
</div></section>''' % (e(PRICING_INTRO), "".join('<li><h3>%s</h3><p>%s</p><b>%s%s%s</b></li>'
                                               % (e(n), e(d), '<small>from </small>' if f == "from" else "", e(p), '<small> a month</small>' if f == "a month" else "")
                                               for n, p, f, d in PRICING), e(CTA_NOTE))

# ── questions ──
faq = '''<section id="questions"><div class="wrap qa-w">
  <div class="sh rv"><p class="lab">Questions</p><h2>Questions people ask first.</h2></div>
  <div class="qa rv">%s</div>
</div></section>''' % "".join('<details><summary>%s<i aria-hidden="true"></i></summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ)

# ── contact, with the form on the page ──
TOPICS = ["Websites and online shops", "Automation", "AI assistant setup", "Connections", "Brand and content", "Not sure yet"]
contact = '''<section id="contact" class="dark"><div class="wrap ct">
  <div class="ct-l rv"><p class="lab">Free review</p><h2>%s</h2><p class="lead">%s</p>
    <ul class="ct-p">%s</ul>%s</div>
  <form class="ct-f rv" id="cf" novalidate>
    <div class="row"><label>Name<input name="name" autocomplete="name" required></label><label>Work email<input name="email" type="email" autocomplete="email" required></label></div>
    <label>Business<input name="firm" autocomplete="organization"></label>
    <fieldset><legend>Interested in</legend><div class="chips">%s</div></fieldset>
    <label>What takes up most of your week?<textarea name="brief" rows="4"></textarea></label>
    <div class="ft-row"><button class="btn" type="submit">Send</button><p class="msg" id="cfm" role="status">%s</p></div>
  </form>
</div></section>''' % (e(CLOSE_HEAD), e(CLOSE_TEXT), "".join('<li>%s</li>' % e(x) for x in HERO_PROOF),
                      ('<p class="mail">Or write to <a href="mailto:%s">%s</a></p>' % (e(EMAIL), e(EMAIL))) if EMAIL else "",
                      "".join('<label><input type="checkbox" name="topic" value="%s"><span>%s</span></label>' % (e(t), e(t)) for t in TOPICS),
                      e(CLOSE_NOTE))

foot = '''<footer class="foot"><div class="wrap"><div class="fg">
  <div><a class="brand" href="#top">Loose Ends</a><p>%s</p></div>
  <nav aria-label="Pages"><a href="#work">Work</a><a href="#services">Services</a><a href="#process">Process</a><a href="#pricing">Pricing</a><a href="/blog/">Blog</a></nav>
  <div><a class="btn sm light" href="#contact">%s</a></div>
</div></div></footer>''' % (e(FOOT_DESC), e(HERO_BTN))

CSS = FONTS + r'''
:root{--wall:#E9E7DE;--paper:#E9E7DE;--paper2:#DFDCD1;--ink:#1B201C;--soft:#4E554E;--rule:rgba(27,32,28,.14);--door:#2B4C6F;--ochre:#1B201C;--sand:#CFC9B8;
  --navy:radial-gradient(70% 90% at 80% 10%,#2B4C6F 0%,rgba(43,76,111,0) 70%),radial-gradient(60% 80% at 8% 100%,#22374f 0%,rgba(34,55,79,0) 70%),#1B201C;
  --wrap:1200px;--gut:clamp(16px,4vw,40px);--sec:clamp(80px,10vw,140px);--r:16px;--ease:cubic-bezier(.16,1,.3,1);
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
.sh{margin-bottom:clamp(36px,5vw,64px);max-width:760px}.sh h2{font-size:var(--h2);margin-top:14px}
.sh .intro{margin-top:18px;font-size:var(--lede);color:var(--soft);max-width:56ch}
.sh-sm{margin:clamp(56px,7vw,96px) 0 24px}
.btn{display:inline-flex;align-items:center;justify-content:center;height:52px;padding:0 26px;border-radius:999px;background:var(--ink);color:var(--paper);
  text-decoration:none;font-weight:500;font-size:15px;border:1px solid var(--ink);transition:transform .3s var(--ease),background .3s,color .3s;cursor:pointer;font-family:inherit}
.btn:hover{transform:translateY(-2px)}
.btn.sm{height:42px;padding:0 18px;font-size:14px}
.btn.ghost{background:transparent;color:inherit;border-color:currentColor}
.btn.light,.hero .btn:not(.ghost),.dark .btn{background:var(--paper);color:var(--ink);border-color:var(--paper)}

/* menu: stays on screen, the button is always one tap away */
.nav{position:fixed;z-index:50;top:12px;left:50%;transform:translateX(-50%);width:min(var(--wrap),100% - 24px);height:60px;display:flex;align-items:center;justify-content:space-between;gap:20px;
  padding:0 8px 0 22px;border-radius:999px;background:rgba(233,231,222,.94);box-shadow:0 1px 0 rgba(27,32,28,.06),0 10px 30px rgba(0,0,0,.08)}
.brand{white-space:nowrap;font-family:Fraunces,serif;font-size:18px;text-decoration:none}
.links{display:flex;gap:26px}.links a{font-size:14px;color:var(--soft);text-decoration:none}.links a:hover{color:var(--ink)}

/* hero */
.hero{margin:10px;border-radius:22px;background:var(--navy);color:var(--paper);padding:clamp(120px,15vh,160px) 0 clamp(56px,8vh,90px);min-height:min(94vh,880px);display:flex;align-items:center}
.eyebrow{font-size:14px;color:rgba(233,231,222,.7)}
.hg{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,440px);gap:clamp(40px,6vw,96px);align-items:center}
.feed{margin:0;background:var(--paper);color:var(--ink);border-radius:4px;padding:22px 24px 16px;box-shadow:0 40px 70px -40px rgba(0,0,0,.75)}
.fh{display:flex;justify-content:space-between;align-items:baseline;padding-bottom:12px;border-bottom:1px solid var(--ink);font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase}
.fh span:last-child{color:var(--soft)}
.fi{display:grid;grid-template-columns:48px minmax(0,1fr) auto;gap:12px;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--rule);
  opacity:0;transform:translateY(8px);animation:ld .7s var(--ease) forwards;animation-delay:calc(var(--d) * .12s + .1s)}
.fi time{font-size:12.5px;color:var(--soft);font-variant-numeric:tabular-nums}
.fi span{min-width:0;display:grid;gap:2px}.fi b{font-weight:500;font-size:14.5px}
.fi small{font-size:12.5px;color:var(--soft)}
.fi em{font-style:normal;font-size:12px;color:var(--soft)}
.fi.wait em{color:var(--ink);font-weight:500;border:1px solid var(--ink);border-radius:3px;padding:3px 8px}
.feed figcaption{padding-top:12px;font-size:11.5px;letter-spacing:.02em;color:var(--soft)}
.hero h1{font-size:clamp(2.5rem,5vw,4.6rem);max-width:13ch;margin-top:18px;text-wrap:balance}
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
.pv svg{width:100%;height:100%;display:block}
.pv.shot{aspect-ratio:auto}.pv.shot img{display:block;width:100%;height:auto}
.pv.tall{padding:14% 10% 0;aspect-ratio:1}.pv.tall img{border-radius:14px 14px 0 0;box-shadow:0 0 0 1px var(--rule)}
.fm{margin:0}.fm .pv{position:relative;aspect-ratio:4/5}.fm video{display:block;width:100%;height:100%;object-fit:cover;background:var(--ink)}
.fplay{position:absolute;right:14px;bottom:14px;height:44px;padding:0 20px;border:0;border-radius:999px;background:var(--paper);color:var(--ink);font:500 14px Archivo,sans-serif;box-shadow:0 0 0 1px var(--rule);cursor:pointer}
.fplay:hover{background:#fff}.fplay:focus-visible{outline:2px solid var(--door);outline-offset:3px}.fplay[hidden]{display:none}
.pl figcaption{display:grid;grid-template-columns:64px minmax(0,1fr);gap:16px;padding-top:14px;margin-top:14px;border-top:1px solid var(--ink)}
.fg-n{font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--soft);padding-top:3px}
.fg-c{display:grid;gap:4px}.fg-c small{font-size:12.5px;color:var(--soft)}
.fg-c b{font-family:Fraunces,serif;font-weight:300;font-size:var(--h3);line-height:1.15;letter-spacing:-.01em;max-width:30ch}
.fg-c span{font-size:13.5px;color:var(--soft)}
.pl b{background:linear-gradient(currentColor,currentColor) 0 100%/0 1px no-repeat;transition:background-size .5s var(--ease)}
.pl:hover b,.pl:focus-visible b{background-size:100% 1px}
.plates{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(16px,2.4vw,32px);row-gap:clamp(48px,6vw,96px);align-items:start}
.p1{grid-column:1 / 9}.own .pl{grid-column:span 6}.own .pl:last-child{grid-column:1 / 6}.p1 .fg-c b{font-size:clamp(1.5rem,2.4vw,2.2rem)}
.p2{grid-column:9 / 13;align-self:end}
.p3{grid-column:1 / 6}
.p4{grid-column:7 / 13;margin-top:clamp(40px,8vw,120px)}
.p5{grid-column:4 / 11}
.three .pl{grid-column:span 4}.three .fg-c b{font-size:1.15rem}
.pv .d{opacity:0;transform:translateY(6px);transition:opacity .6s var(--ease),transform .6s var(--ease);transition-delay:calc(var(--j,0) * 70ms + 150ms)}
.in .pv .d{opacity:1;transform:none}

/* services */
.tint{background:var(--paper2)}
.cat{border-top:1px solid var(--ink)}
.ci{display:grid;grid-template-columns:56px minmax(0,4fr) minmax(0,6fr) minmax(0,2.2fr);gap:clamp(16px,2.4vw,32px);align-items:baseline;padding:clamp(28px,3vw,40px) 0;border-bottom:1px solid var(--rule)}
.cn{font-size:11px;font-weight:500;letter-spacing:.14em;color:var(--soft)}
.ci h3{font-size:clamp(1.5rem,2.4vw,2.2rem)}
.cd p{font-size:15px;color:var(--ink);max-width:52ch}
.cd ul{margin-top:12px;font-size:13.5px;color:var(--soft);line-height:1.7}
.cd li{display:inline}.cd li + li::before{content:"  \00B7  ";white-space:pre}
.cp{text-align:right;display:grid;gap:2px}.cp small{font-size:12px;color:var(--soft)}
.cp b{font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.5rem,2.2vw,2rem);font-variant-numeric:tabular-nums}
.conn{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:clamp(24px,4vw,64px);margin-top:clamp(56px,7vw,96px);padding-top:28px;border-top:1px solid var(--ink)}
.conn h3{font-size:var(--h3)}.conn p{margin-top:12px;font-size:14.5px;color:var(--soft)}
.conn ul{display:grid;grid-template-columns:1fr 1fr;gap:0 28px}
.conn li{padding:12px 0;border-bottom:1px solid var(--rule);font-size:14px}.conn li:nth-child(-n+2){padding-top:0}
.conn li b{display:block;font-weight:500}.conn li span{display:block;margin-top:2px;font-size:13.5px;color:var(--soft)}

/* why */
.dark{background:var(--navy);color:var(--paper);margin:10px;border-radius:22px}
.dark .lab{color:rgba(233,231,222,.6)}
.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:0 clamp(24px,4vw,56px)}
.rl{padding:28px 0;border-top:1px solid rgba(233,231,222,.16)}
.rl h3{font-size:var(--h3)}.rl p{margin-top:10px;font-size:14.5px;color:rgba(233,231,222,.72)}

/* process */
.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(16px,2vw,28px);counter-reset:s}
.steps li{position:relative;padding-top:26px}
.steps li::before{content:"";position:absolute;left:0;right:0;top:0;height:1px;background:var(--ink);transform:scaleX(0);transform-origin:0 0;transition:transform .9s var(--ease);transition-delay:calc(var(--i) * 140ms)}
.steps li::after{content:"";position:absolute;left:0;top:-4px;width:9px;height:9px;border-radius:50%;background:var(--ink);transform:scale(0);transition:transform .5s var(--ease);transition-delay:calc(var(--i) * 140ms + 200ms)}
.steps.in li::before{transform:scaleX(1)}.steps.in li::after{transform:scale(1)}
.steps .n{font-size:12px;letter-spacing:.14em;color:var(--soft)}
.steps h3{font-size:var(--h3);margin-top:10px}
.steps p{margin-top:10px;font-size:14.5px;color:var(--soft)}
.steps small{display:block;margin-top:12px;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--soft)}

/* prices */
.pr{border-top:1px solid var(--rule)}
.pr li{display:grid;grid-template-columns:4fr 6fr 3fr;gap:clamp(16px,3vw,40px);align-items:baseline;padding:22px 0;border-bottom:1px solid var(--rule)}
.pr h3{font-size:clamp(1.1rem,1.4vw,1.3rem)}.pr p{font-size:14.5px;color:var(--soft)}
.pr b{font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.4rem,2vw,1.9rem);text-align:right}
.pr b small{font-family:Archivo,sans-serif;font-size:13px;color:var(--soft)}
.pr-cta{display:flex;align-items:center;gap:20px;flex-wrap:wrap;margin-top:36px}.pr-cta span{font-size:14px;color:var(--soft)}

/* questions */
.qa-w{display:grid;grid-template-columns:4fr 7fr;gap:clamp(32px,5vw,80px)}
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
.ct h2{font-size:var(--h2);margin-top:14px}
.lead{margin-top:20px;font-size:var(--lede);color:rgba(233,231,222,.8);max-width:46ch}
.ct-p{margin-top:28px;font-size:14px;color:rgba(233,231,222,.8);border-top:1px solid rgba(233,231,222,.2)}.ct-p li{padding:10px 0;border-bottom:1px solid rgba(233,231,222,.2)}
.mail{margin-top:28px;font-size:14px;color:rgba(233,231,222,.8)}
.ct-f{background:var(--paper);color:var(--ink);border-radius:var(--r);padding:clamp(22px,3vw,36px);display:grid;gap:16px}
.ct-f label{display:grid;gap:6px;font-size:13px;font-weight:500}
.ct-f input:not([type=checkbox]),.ct-f textarea{font:inherit;font-weight:400;font-size:15px;padding:12px 14px;border:1px solid rgba(27,32,28,.22);border-radius:10px;background:#F3F2EC;color:var(--ink)}
.ct-f input:focus,.ct-f textarea:focus{outline:2px solid var(--door);outline-offset:1px}
.row{display:grid;grid-template-columns:1fr 1fr;gap:14px}
fieldset{border:0}legend{font-size:13px;font-weight:500;margin-bottom:8px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips label{display:block}.chips input{position:absolute;opacity:0}
.chips span{display:inline-block;padding:8px 13px;border:1px solid rgba(27,32,28,.22);border-radius:999px;font-weight:400;font-size:13.5px;cursor:pointer}
.chips input:checked + span{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.chips input:focus-visible + span{outline:2px solid var(--door)}
.ct-f .btn{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.ft-row{display:flex;align-items:center;gap:16px;flex-wrap:wrap}.msg{font-size:13.5px;color:var(--soft)}

/* footer */
.foot{padding:56px 0 40px}
.fg{display:grid;grid-template-columns:5fr 4fr 3fr;gap:32px;align-items:start}
.fg p{margin-top:12px;font-size:14px;color:var(--soft);max-width:44ch}
.fg nav{display:grid;gap:8px;font-size:14px}.fg nav a{text-decoration:none;color:var(--soft)}
.fg > div:last-child{justify-self:end}.foot .btn.light{background:var(--ink);color:var(--paper);border-color:var(--ink)}

/* calm reveal: each block rises once as it comes into view */
.rv{opacity:0;transform:translateY(18px);transition:opacity .7s var(--ease),transform .7s var(--ease);transition-delay:calc(var(--i,0) * 80ms)}
.rv.in{opacity:1;transform:none}
.steps.rv{opacity:1;transform:none}

@media(max-width:1020px){.links{display:none}.ci{grid-template-columns:44px minmax(0,1fr) auto}.cd{grid-column:2 / -1;grid-row:2}}
@media(max-width:820px){
  .conn ul,.conn,.rules,.qa-w,.ct,.fg{grid-template-columns:1fr}
  .plates .pl{grid-column:1 / -1!important;margin-top:0!important}.three{row-gap:48px}
  .proof{display:grid}.proof li,.proof li + li{padding:8px 0;border-left:0;border-bottom:1px solid rgba(233,231,222,.16)}
  .conn li:nth-child(2){padding-top:12px}
  .steps{grid-template-columns:1fr;gap:22px}.steps li{padding:0 0 0 26px}.steps li::before{left:4px;right:auto;top:6px;bottom:-22px;width:1px;height:auto;transform:scaleY(0)}
  .steps.in li::before{transform:scaleY(1)}.steps li::after{top:2px;left:0}.steps li:last-child::before{display:none}
  .pr li{grid-template-columns:1fr auto}.pr p{grid-column:1 / -1;grid-row:2}
  .row{grid-template-columns:1fr}.fg > div:last-child{justify-self:start}
  .hero{min-height:0}.hg{grid-template-columns:1fr}.fi:nth-child(n+4){display:none}.feed{padding:18px 18px 12px}.fi{grid-template-columns:42px minmax(0,1fr) auto}.nav{padding-left:18px}.nav .btn.sm{padding:0 14px}
}
@media(max-width:560px){.ci{grid-template-columns:1fr auto}.cn{display:none}.cd{grid-column:1 / -1}}
@media(prefers-reduced-motion:reduce){.rv,.ld,.fi,.pv .d{opacity:1!important;transform:none!important;animation:none!important;transition:none!important}}
'''

JS = r'''<script>(function(){
[].forEach.call(document.querySelectorAll('.fm'),function(t){var v=t.querySelector('video'),b=t.querySelector('.fplay');
  b.addEventListener('click',function(){[].forEach.call(document.querySelectorAll('.fm video'),function(o){if(o!==v)o.pause()});
    v.controls=true;b.hidden=true;v.play().catch(function(){});v.focus()});
  v.addEventListener('ended',function(){v.controls=false;b.hidden=false;v.load()});});
var els=[].slice.call(document.querySelectorAll('.rv'));
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{rootMargin:'0px 0px -8% 0px',threshold:.12});
  els.forEach(function(el){io.observe(el)});}else{els.forEach(function(el){el.classList.add('in')});}
var f=document.getElementById('cf'),m=document.getElementById('cfm'),ACT="FORMACTION",TO="FORMEMAIL";
f.addEventListener('submit',function(ev){ev.preventDefault();
  if(!f.name.value.trim()||!/.+@.+[.].+/.test(f.email.value)){m.textContent='Please add your name and a work email.';return;}
  var t=[].map.call(f.querySelectorAll('[name=topic]:checked'),function(x){return x.value}).join(', ');
  var body='Name: '+f.name.value+'\nEmail: '+f.email.value+'\nBusiness: '+f.firm.value+'\nInterested in: '+t+'\n\n'+f.brief.value;
  if(ACT.indexOf('http')===0){fetch(ACT,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){
      m.textContent=r.ok?'Thank you. I will reply personally.':'Something went wrong. Please try again.';if(r.ok)f.reset();}).catch(function(){m.textContent='Something went wrong. Please try again.';});}
  else if(TO.indexOf('@')>0){location.href='mailto:'+TO+'?subject='+encodeURIComponent('Free review request')+'&body='+encodeURIComponent(body);m.textContent='Your email app opens with the message ready to send.';}
  else{m.textContent='The enquiry address is being set up. Please check back shortly.';}});
})();</script>'''.replace("FORMACTION", FORM_ACTION).replace("FORMEMAIL", EMAIL)

doc = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Loose Ends | Version 5</title><meta name="robots" content="noindex,nofollow">
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%s</style></head><body>
%s
<main>%s%s%s%s%s%s%s%s</main>
%s
%s
</body></html>''' % (CSS, nav, hero, work, services, why, process, pricing, faq, contact, foot, JS)

if __name__ == "__main__":
    import v5menus  # writes /v5/ with the chosen menu, and /v5/menus/ with all ten
