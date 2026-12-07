# -*- coding: utf-8 -*-
import html, random
from cases import (HEAD_TEXT, INTRO, HERO_EYEBROW, HERO_PROOF, HERO_BTN, HERO_LINK, PANEL2_HEAD, PANEL2_TEXT, COUNTER_TEXT, WEEK_NOTE, STATEMENT, STATEMENT_LINK,
    WORK_LABEL, WORK_HEAD, CASES, SERVICES_LABEL, SERVICES_HEAD, WHAT, EXAMPLES, SYSTEMS_LABEL, SYSTEMS_HEAD, SYSTEMS, SYSTEMS_NOTE, SYSTEMS_NOTE_LINK,
    CAPACITY_LABEL, CAPACITY_HEAD, CAPACITY_INTRO, ENQUIRY_LABEL, ENQUIRY_HEAD, ENQUIRY_INTRO, COMMIT_LABEL, COMMIT_HEAD, RULES,
    PROCESS_LABEL, PROCESS_HEAD, PROCESS_INTRO, HOW, FAQ_LABEL, FAQ_HEAD, FAQ, CLOSE_HEAD, CLOSE_TEXT, CLOSE_BTN, CLOSE_NOTE,
    FOOT_DESC, PAGE_TITLE, PAGE_DESC, HERO_TOOLS, PRICING_LABEL, PRICING_HEAD, PRICING_INTRO, PRICING, STUDIO_LABEL, STUDIO_HEAD, STUDIO_INTRO, STUDIO_STEPS, TOOLS_LABEL, TOOLS_HEAD, TOOLS_INTRO, TOOLS_STATUS, TOOLS_LINK_TEXT, TOOLS, CTA_NOTE, CTA_CONNECT, PRODUCTS, PRODUCTS_LABEL, ANY_NOTE)
WORK = CASES + PRODUCTS   # four client cases, then the studio's own products
import re, json
from urllib.parse import quote
from parts import AGENTS, FLOW_TRIGGER, FLOW_STEPS, FLOW_END, NUMBERS, DAY_HOURS, CONNECT_INTRO, CONNECTS, CONNECT_NOTE, CONNECT_LABEL, CONNECT_HEAD
from icons import svg
from pages import PAGES
DISC_LINKS = {"Websites and online shops":"websites-and-online-shops","Automation":"ai-automation","Claude and AI setup":"claude-consulting","SEO and GEO":"seo-geo"}
e = html.escape
random.seed(7)

# ── the week: 5 days x 11 hours. some blocks are manual work, they empty out.
DAYS = ["Mon","Tue","Wed","Thu","Fri"]
cells=[]
ROWS = 22
for h in range(ROWS):
    for d in range(5):
        r = random.random()
        if r < .36:   k, delay = "m", 1700 + (h*5+d)*13   # manual — clears
        elif r < .50: k, delay = "w", 0                    # real work — stays
        else:         k, delay = "e", 0                    # empty
        cells.append('<i class="%s" style="--k:%d"></i>' % (k, h*5+d))
MANUAL = sum(1 for c in cells if 'class="m"' in c)
HOURS = round(MANUAL*.5)
WEEK = ('<div class="week" id="week" aria-hidden="true">%s</div>' % "".join(cells))
DAYLBL = "".join('<span>%s</span>' % d for d in DAYS)
HOURS_COL = "".join('<span>%s</span>' % h for h in ["08","10","12","14","16","18","20"])

MARKS = {
 "build": '<svg class="pm" viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="36" width="36" height="5" rx="1.5" fill="var(--door)"/><rect x="6" y="27" width="27" height="5" rx="1.5" fill="var(--door)"/><rect x="6" y="18" width="18" height="5" rx="1.5" fill="var(--door)"/><rect x="6" y="9" width="9" height="5" rx="1.5" fill="var(--ochre)"/></svg>',
 "automate": '<svg class="pm auto" viewBox="0 0 48 48" aria-hidden="true"><g class="ring"><path d="M37.9 16A16 16 0 1 0 40 24" fill="none" stroke="var(--door)" stroke-width="1.6" stroke-linecap="round"/><circle cx="40" cy="24" r="2.6" fill="var(--ochre)"/></g><circle class="core" cx="24" cy="24" r="2.4" fill="var(--door)"/></svg>',
 "create": '<svg class="pm" viewBox="0 0 48 48" aria-hidden="true"><rect x="6" y="8" width="14" height="14" rx="1.5" fill="var(--door)"/><circle class="draw" cx="31" cy="29" r="11" fill="none" stroke="var(--door)" stroke-width="1.6"/><rect x="6" y="36" width="14" height="5" rx="1.5" fill="var(--ochre)"/></svg>',
}
def mark(name, cls="pm"): return MARKS[name]
_drng = random.Random(11)
def divider():
    cells=[]
    for i in range(14):
        r=_drng.random()
        k = "o" if r<.14 else ("b" if r<.34 else "e")
        cells.append('<i class="%s" style="--n:%d"></i>' % (k, i))
    return '<div class="wrap"><div class="dv" aria-hidden="true">%s</div></div>' % "".join(cells)
HEROMARK = '<div class="mark" aria-hidden="true">' + "".join('<i class="%s"></i>' % k for k in ["b","e","o","e","b","e","o","e","b","b","e","e"]) + '</div>'

def gap(t): return t.startswith("[")
def P(t, cls=""):
    c = (cls + " gap").strip() if gap(t) else cls
    return '<p%s>%s</p>' % ((' class="%s"' % c) if c else "", e(t))

AG_IC = ["moon_mail","invoice","cv_read","calendar_tick","pen","speech","bars","folder_in"]
agents = "\n".join(
 '<li style="--i:%d">%s<b>%s</b><span>%s</span></li>' % (i, svg(AG_IC[i]), e(a), e(b))
 for i,(a,b) in enumerate(AGENTS))

from flows import FLOWS
from scenes import conn_scene
CN_PRICE = ["AI assistant setup", "Applications and integrations", "Automation", "Automation", "Automation", "Automation", "Brand and content", "Automation", "Automation", "Automation"]
def conn_detail(i, b):
    steps = FLOWS[i][4] if i < len(FLOWS) else []
    return ('<div class="cnviz" hidden>%s</div><div class="sdet" hidden><p class="sd-txt">%s</p><p class="sd-lab">How it works</p><ol class="sd-steps">%s</ol>'
            '<div class="sd-row"><p class="sd-price"><span>%s</span><b>%s</b></p>'
            '<p class="sd-cta"><a class="btn" href="%s">Request a free review</a><a class="tl" href="/mcp-integrations/">How connections work</a></p></div></div>'
            % (conn_scene(i), e(b), "".join("<li>%s</li>" % e(x) for x in steps),
               CN_PRICE[i], "from " + dict((n, v) for n, v, u, d in PRICING)[CN_PRICE[i]], "MAILTOHERE"))
connects = "\n".join(
 '<li class="cn" style="--i:%d" tabindex="0" role="button" aria-haspopup="dialog" aria-label="%s. Show how it works">%s<b>%s</b><span>%s</span><span class="smore" aria-hidden="true">+</span>%s</li>'
 % (i, e(a), svg(ic), e(a), e(b), conn_detail(i, b))
 for i,(ic,a,b) in enumerate(CONNECTS))

flow = ('<div class="flow">'
  '<div class="fnode t">%s<p>%s</p></div>'
  '<div class="fline"><i></i></div>'
  '<div class="fmid">%s</div>'
  '<div class="fline"><i style="--d:1.1s"></i></div>'
  '<div class="fnode o">%s<p>%s</p></div>'
  '</div>') % (svg("form"), e(FLOW_TRIGGER),
    "".join('<div class="fstep" style="--i:%d"><span></span>%s</div>' % (i, e(x))
            for i,x in enumerate(FLOW_STEPS)),
    svg("eye"), e(FLOW_END))

nums = "\n".join(
 '<div%s><b>%s</b><span>%s</span><i>%s</i></div>' % (' class="fill"' if n.startswith("[") else "",
   e(n), e(l), e(w)) for n,l,w in NUMBERS)

what = "\n".join('<div>%s<span class="pl">%s</span><h3>%s</h3><p>%s</p></div>' % (mark(m), e(k), e(a), e(b)) for m,k,a,b in WHAT)
systems = "\n".join('<article class="sys"><div><h3>%s</h3><p class="prob">%s</p></div><div><p>%s</p><p class="st">%s</p></div></article>' % (e(a),e(b),e(c),e(d)) for a,b,c,d in SYSTEMS)
rules = "\n".join('<div><h3>%s</h3><p>%s</p></div>' % (e(a), e(b)) for a,b in RULES)
faq = "\n".join('<div><h3>%s</h3><p>%s</p></div>' % (e(a), e(b)) for a,b in FAQ)
SITE = "https://houssem-gabsi.vercel.app/"
EMAIL = ""
FORM_ACTION = ""   # optional: an https form endpoint that receives the enquiry form (for example a Formspree address). Takes priority over EMAIL.   # contact address shown on the site. Left empty for now at Houssem's request. Set it and the review buttons become email links again.
HEAD = HEAD_TEXT
HEAD_ACCENT = 1   # how many closing words of the headline take the accent colour
TITLE = PAGE_TITLE
OG_TITLE = HEAD_TEXT
DESC = PAGE_DESC
OG_DESC = PAGE_DESC
OG_ALT = HEAD_TEXT
ABOUT = FOOT_DESC
LANGS = ["English","French","Arabic"]
PLACE = None   # no location shown, at Houssem's request
LD = json.dumps({"@context":"https://schema.org","@graph":[
 {"@type":"WebSite","@id":SITE+"#website","url":SITE,"name":"Loose Ends","description":ABOUT,
  "inLanguage":"en","publisher":{"@id":SITE+"#studio"}},
 {"@type":"WebPage","@id":SITE+"#webpage","url":SITE,"name":TITLE,"description":DESC,"inLanguage":"en",
  "isPartOf":{"@id":SITE+"#website"},"about":{"@id":SITE+"#studio"},
  "primaryImageOfPage":{"@type":"ImageObject","url":SITE+"og.png","width":1200,"height":630}},
 {"@type":"ProfessionalService","@id":SITE+"#studio","name":"Loose Ends",
  "description":ABOUT,
  "founder":{"@id":SITE+"#person"},
  "url":SITE,
  "image":SITE+"og.png",
  **({"email":EMAIL} if EMAIL else {}),
  "areaServed":["United States","Europe"],
  "availableLanguage":LANGS,
  "knowsAbout":["website design and build","booking systems","dashboards","process automation","invoice and quote follow-up","candidate scoring for recruiting firms","integrations with email, Slack and recruiting systems","newsletter automation","Shopify and Etsy shops","Substack newsletters","setting up Claude and other AI assistants for teams","search engine optimisation","generative engine optimisation","content systems","social media content","video editing","motion graphics","answer engine optimisation","branding"],
  "priceRange":"$1,500 to $9,000 and up",
  "hasOfferCatalog":{"@type":"OfferCatalog","name":"Services and starting prices","itemListElement":[
    {"@type":"Offer","name":n,"description":d,"priceCurrency":"USD",
     "priceSpecification":{"@type":"PriceSpecification","priceCurrency":"USD",
       **({"price":0} if v == "Free" else ({"minPrice":int(v.strip("$").replace(",","")),"unitText":"MONTH"} if u == "a month" else {"minPrice":int(v.strip("$").replace(",",""))}))},
     "itemOffered":{"@type":"Service","name":n,"provider":{"@id":SITE+"#studio"}}} for n,v,u,d in PRICING]}},
 *[{"@type":"SoftwareApplication","@id":SITE+"#tool-%d" % k,"name":n,"description":t,"url":u,"applicationCategory":"BusinessApplication",
    "operatingSystem":"Web","isAccessibleForFree":True,"creator":{"@id":SITE+"#studio"},"publisher":{"@id":SITE+"#studio"}} for k,(n,t,u) in enumerate(TOOLS)],
 {"@type":"Person","@id":SITE+"#person","name":"Houssem Gabsi","url":SITE,**({"email":EMAIL} if EMAIL else {}),
  "worksFor":{"@id":SITE+"#studio"},"knowsLanguage":LANGS},
 {"@type":"ItemList","@id":SITE+"#work","name":"Selected work","itemListElement":[
    {"@type":"ListItem","position":i+1,"item":{"@type":"CreativeWork","@id":SITE+"#case-%d" % i,"url":SITE+"#case-%d" % i,
      "name":c["who"],"description":c["did"],"creator":{"@id":SITE+"#person"},
      **({"sameAs":c["link"],"image":SITE+"media/"+c["img"]} if c.get("link") else {})}} for i,c in enumerate(WORK)]},
 {"@type":"FAQPage","@id":SITE+"#faq","isPartOf":{"@id":SITE+"#webpage"},"mainEntity":[
    {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
]}, ensure_ascii=False, indent=1)

# plain-text summary for AI assistants, written from the same lists as the page
def _llms():
    L = ["# Loose Ends", "", "> " + ABOUT, "",
         "Works with firms in the US and Europe, in English, French and Arabic." + ((" Contact: " + EMAIL) if EMAIL else ""), "",
         "Site: " + SITE, "", "## Services", ""]
    L += ["- %s: %s" % (t, d) for _,_,t,d in WHAT]
    L += ["", "## Cases", "", "Client work. Clients are not named."]
    for c in CASES[:4]:
        L += ["", "### " + c["who"], "", c["kind"], "", c["did"], "", "Status: " + c["now"]]
    L += ["", "## " + PRODUCTS_LABEL]
    for c in PRODUCTS:
        L += ["", "### " + c["who"], "", c["did"], "", "Status: " + c["now"]]
    L += ["", "## " + STUDIO_LABEL, "", STUDIO_INTRO, ""] + ["- %s: %s" % (a, b) for a, b in STUDIO_STEPS]
    L += ["", "## " + TOOLS_LABEL, "", TOOLS_INTRO, ""]
    L += ["- [%s](%s): %s Status: %s" % (n, u, t, TOOLS_STATUS) for n, t, u in TOOLS]
    L += ["", "## Systems", ""]
    L += ["- %s: %s Status: %s" % (a, c, d) for a,b,c,d in SYSTEMS]
    L += ["", "## Pricing", "", PRICING_INTRO, ""]
    L += ["- %s: %s%s. %s" % (n, v, (" " + u if u == "a month" else "") if v != "Free" else "", d) if u != "from" else "- %s: from %s. %s" % (n, v, d) for n, v, u, d in PRICING]
    L += ["", "## How an engagement starts", ""]
    L += ["%d. %s %s" % (i+1, a, b) for i,(a,b,_) in enumerate(HOW[:3])]
    L += ["", "## Contact", "",
          ("Email: " + EMAIL) if EMAIL else "Request a free review from the contact section of the site: " + SITE + "#contact", ""]
    L += ["## Pages", "", "- [Home](%s): the whole studio on one page." % SITE,
          "- [The home page as Markdown](%sindex.md)" % SITE]
    L += ["- [%s](%s%s/): %s" % (pg["title"], SITE, pg["slug"], pg["desc"]) for pg in PAGES]
    L += ["- [Stock, sales and production tracker](%stools/stock-sales-production-tracker/): a free tracker for product businesses." % SITE, ""]
    return "\n".join(L)
LLMS = _llms()

# the whole home page as clean Markdown, in page order, from the same lists
def _md():
    L = ["# " + HEAD, "", INTRO, "", STATEMENT, "", "## " + WORK_HEAD]
    for c in CASES:
        L += ["", "### " + c["who"], "", c["kind"], "", c["did"], "", c["now"]]
    L += ["", "## " + PRODUCTS_LABEL]
    for c in PRODUCTS:
        L += ["", "### " + c["who"], "", c["kind"], "", c["did"], "", c["now"]]
    L += ["", "## " + SERVICES_HEAD]
    for m,k,t,dsc in WHAT:
        L += ["", "### %s: %s" % (k, t), "", dsc, ""] + ["- " + x for x in EXAMPLES[m]]
    L += ["", "## " + CONNECT_HEAD, "", CONNECT_INTRO, ""]
    L += ["- **%s.** %s" % (a, b) for _,a,b in CONNECTS]
    L += ["", CONNECT_NOTE, "", "## " + SYSTEMS_HEAD]
    for a,b,c,dd in SYSTEMS:
        L += ["", "### " + a, "", c, "", dd]
    L += ["", "## " + STUDIO_HEAD, "", STUDIO_INTRO, ""] + ["- **%s.** %s" % (a, b) for a, b in STUDIO_STEPS]
    L += ["", "## " + TOOLS_HEAD, "", TOOLS_INTRO, ""]
    L += ["- **[%s](%s)** %s %s" % (n, u, t, TOOLS_STATUS) for n, t, u in TOOLS]
    L += ["", "## " + COMMIT_HEAD, ""]
    L += ["- **%s** %s" % (a, b) for a,b in RULES]
    L += ["", "## " + PROCESS_HEAD, "", PROCESS_INTRO, ""]
    L += ["%d. **%s** %s (%s)" % (i+1, a, b, t) for i,(a,b,t) in enumerate(HOW)]
    L += ["", "## " + PRICING_HEAD, "", PRICING_INTRO, ""]
    L += ["- **%s:** %s%s. %s" % (n, ("from " if u == "from" else ""), v + (" a month" if u == "a month" else ""), d) for n, v, u, d in PRICING]
    L += ["", "## " + FAQ_HEAD]
    for q,a in FAQ: L += ["", "### " + q, "", a]
    L += ["", "## " + CLOSE_HEAD, "", CLOSE_TEXT, "", CLOSE_NOTE, "",
          ("Email: " + EMAIL) if EMAIL else "Request it from the contact section of the site: " + SITE + "#contact",
          "", "## More pages", ""]
    L += ["- [%s](%s%s/)" % (pg["title"], SITE, pg["slug"]) for pg in PAGES]
    L += ["- [Stock, sales and production tracker](%stools/stock-sales-production-tracker/)" % SITE,
          "- [Short guide for AI assistants](%sllms.txt)" % SITE, ""]
    return "\n".join(L)
PAGE_MD = _md()
how  = "\n".join('<li><h3>%s</h3><p>%s</p><span class="tag">%s</span></li>' % (e(a), e(b), e(t)) for a,b,t in HOW)

HTML = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TITLEHERE</title>
<meta name="description" content="DESCHERE">
<meta name="author" content="Houssem Gabsi">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="theme-color" content="#E9E7DE">
<link rel="canonical" href="SITEHERE">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="text/plain" href="/llms.txt" title="Plain-text summary of this site">
<link rel="alternate" type="text/markdown" href="/index.md">
<link rel="alternate" type="application/rss+xml" href="/blog/feed.xml" title="Loose Ends blog">
<meta property="og:site_name" content="Loose Ends">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="SITEHERE">
<meta property="og:image" content="SITEHEREog.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="OGALTHERE">
<meta property="og:type" content="website">
<meta property="og:title" content="OGTITLEHERE">
<meta property="og:description" content="OGDESCHERE">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="OGTITLEHERE">
<meta name="twitter:description" content="OGDESCHERE">
<meta name="twitter:image" content="SITEHEREog.png">
<script type="application/ld+json">
LDHERE
</script>
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face{font-family:Archivo;font-style:normal;font-weight:400 600;font-display:swap;src:url(/fonts/archivo-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:Archivo;font-style:normal;font-weight:400 600;font-display:swap;src:url(/fonts/archivo-latin-ext.woff2) format("woff2");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:Fraunces;font-style:normal;font-weight:300 700;font-display:swap;src:url(/fonts/fraunces-latin.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:Fraunces;font-style:normal;font-weight:300 700;font-display:swap;src:url(/fonts/fraunces-latin-ext.woff2) format("woff2");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF}
:root{
  --wall:#E9E7DE;       /* lime-washed wall */
  --wall-2:#DFDCD1;
  --ink:#1B201C;        /* warm near-black, green cast */
  --ink-soft:#4E554E;
  --door:#2B4C6F;       /* deep Tunisian door blue */
  --ochre:#1B201C;
  --sand:#CFC9B8;
  --pad:clamp(22px,5vw,78px);
  --ease:cubic-bezier(.22,1,.36,1);
}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%}
body{background:var(--wall);color:var(--ink);
  font-family:Archivo,system-ui,sans-serif;font-size:clamp(16px,1.02vw,17.5px);
  line-height:1.6;-webkit-font-smoothing:antialiased;position:relative}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:9;opacity:.5;
  background-image:url(/grain.png);background-size:96px 96px}
::selection{background:var(--door);color:var(--wall)}
a{color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:0 var(--pad)}

h1,h2,h3,h4{font-family:Fraunces,Georgia,serif;font-weight:400;
  font-variation-settings:"opsz" 110,"SOFT" 28,"WONK" 1;letter-spacing:-.018em;line-height:1.06}

/* ── hero: the week ── */
.hero{padding:clamp(48px,8vh,88px) 0 clamp(36px,5vh,60px)}
.htop{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);
  gap:clamp(24px,5vw,72px);align-items:end}
@media(max-width:860px){.htop{grid-template-columns:1fr;align-items:start;gap:20px}}
.hero h1{font-size:clamp(2.1rem,4.4vw,3.6rem);max-width:15ch;text-wrap:balance;
  font-variation-settings:"opsz" 144,"SOFT" 36,"WONK" 1}
.hero .sub{max-width:44ch;font-size:clamp(17px,1.25vw,19.5px);
  color:var(--ink-soft);line-height:1.58}

.weekwrap{margin-top:clamp(34px,5vh,58px)}
.wk-head{display:flex;justify-content:space-between;align-items:baseline;gap:20px;
  padding-bottom:12px;border-bottom:1px solid var(--sand)}
.wk-head p{font-size:14.5px;color:var(--ink-soft);max-width:40ch}
.wk-head b{font-family:Fraunces,serif;font-weight:400;font-size:clamp(1rem,1.3vw,1.2rem);
  font-variation-settings:"opsz" 40,"SOFT" 20,"WONK" 0}
.days{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(3px,.34vw,5px);
  margin:12px 0 6px}
.days span{font-size:12.5px;color:var(--ink-soft)}
.week{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(2px,.26vw,4px)}
.week i{display:block;height:clamp(8px,.78vw,11px);border-radius:1.5px}
.week i.e{background:transparent;box-shadow:inset 0 0 0 1px rgba(27,32,28,.09)}
.week i.w{background:var(--door)}
.week i.m{background:var(--ochre)}
.week.play i.m{animation:clear .55s var(--ease) var(--d) forwards}
@keyframes clear{to{background:transparent;box-shadow:inset 0 0 0 1px rgba(27,32,28,.09)}}
.key{display:flex;gap:26px;margin-top:20px;font-size:13px;color:var(--ink-soft);flex-wrap:wrap}
.key i{display:inline-block;width:11px;height:11px;border-radius:2px;margin-right:7px;
  vertical-align:-1px}
.key .k1 i{background:var(--door)} .key .k2 i{background:var(--ochre)}


/* ── icons ── */
.ic{width:22px;height:22px;color:var(--door);flex:none}

/* ── the team you don't pay for ── */
.team{margin-top:clamp(32px,4.6vh,50px);list-style:none;display:grid;
  grid-template-columns:repeat(auto-fit,minmax(224px,1fr));gap:1px;background:var(--sand);
  border:1px solid var(--sand)}
.team li{background:var(--wall);padding:clamp(18px,2.2vw,24px);display:grid;gap:9px;
  align-content:start;position:relative;overflow:hidden}
.team li::after{content:"";position:absolute;inset:auto 0 0 0;height:2px;background:var(--door);
  transform:scaleX(0);transform-origin:0 50%;
  animation:sweep 5.6s var(--ease) calc(var(--i) * .34s) infinite}
@keyframes sweep{0%{transform:scaleX(0)}10%{transform:scaleX(1)}38%{transform:scaleX(1)}
  48%{transform:scaleX(0);transform-origin:100% 50%}100%{transform:scaleX(0);transform-origin:100% 50%}}
.team b{font-family:Fraunces,serif;font-weight:400;font-size:clamp(1rem,1.25vw,1.13rem);
  font-variation-settings:"opsz" 30,"SOFT" 22,"WONK" 0;letter-spacing:-.015em;line-height:1.25}
.team span{font-size:14px;color:var(--ink-soft)}
.teamnote{margin-top:22px;font-size:15px;color:var(--ink-soft);max-width:60ch}

/* ── a workflow, drawn ── */
.flow{margin-top:clamp(32px,4.6vh,50px);display:grid;
  grid-template-columns:minmax(0,1fr) 54px minmax(0,1.5fr) 54px minmax(0,1fr);
  gap:clamp(10px,1.6vw,22px);align-items:center}
.fnode{border:1px solid var(--ink);padding:clamp(16px,2vw,22px);display:grid;gap:10px;
  align-content:start;background:var(--wall)}
.fnode p{font-size:15px;line-height:1.4}
.fnode.o{background:var(--ink);color:var(--wall);border-color:var(--ink)}
.fnode.o .ic{color:var(--wall)}
.fline{position:relative;height:1px;background:var(--sand)}
.fline i{position:absolute;top:-2.5px;left:0;width:6px;height:6px;border-radius:50%;
  background:var(--ochre);animation:run 2.4s var(--ease) var(--d,0s) infinite}
@keyframes run{0%{left:0;opacity:0}12%{opacity:1}88%{opacity:1}100%{left:100%;opacity:0}}
.fmid{display:grid;gap:7px}
.fstep{display:flex;align-items:center;gap:11px;font-size:14.5px;color:var(--ink-soft);
  border:1px solid var(--sand);padding:9px 13px;background:var(--wall)}
.fstep span{width:7px;height:7px;border-radius:50%;background:var(--sand);flex:none;
  animation:lit 5.6s var(--ease) calc(.5s + var(--i) * .3s) infinite}
@keyframes lit{0%,100%{background:var(--sand)}8%,30%{background:var(--door)}}
@media(max-width:900px){.flow{grid-template-columns:1fr;gap:14px}
  .fline{height:26px;width:1px;justify-self:start;margin-left:22px}
  .fline i{top:0;left:-2.5px;animation:rund 2.4s var(--ease) var(--d,0s) infinite}
  @keyframes rund{0%{top:0;opacity:0}12%{opacity:1}88%{opacity:1}100%{top:100%;opacity:0}}}

/* ── numbers ── */
.nums{margin-top:clamp(30px,4.4vh,48px);display:grid;
  grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:clamp(20px,2.6vw,40px)}
.nums div{border-top:2px solid var(--ink);padding-top:15px}
.nums b{display:block;font-family:Fraunces,serif;font-weight:400;
  font-size:clamp(2.2rem,4.6vw,3.5rem);line-height:.95;letter-spacing:-.03em;
  font-variation-settings:"opsz" 120,"SOFT" 30,"WONK" 1}
.nums .fill b{color:var(--ochre)}
.nums span{display:block;margin-top:9px;font-size:15px}
.nums i{display:block;margin-top:3px;font-style:normal;font-size:13.5px;color:var(--ink-soft)}


/* ── page chrome ── */
.bar{position:fixed;top:0;left:0;right:0;z-index:40;display:flex;justify-content:space-between;
  align-items:center;gap:18px;padding:13px var(--pad);
  background:rgba(233,231,222,.86);backdrop-filter:blur(12px);
  border-bottom:1px solid transparent;transform:translateY(-102%);
  transition:transform .42s var(--ease),border-color .42s}
.bar.on{transform:none;border-bottom-color:var(--sand)}
.bar b{font-family:Fraunces,serif;font-weight:400;font-size:15px;
  font-variation-settings:"opsz" 24,"SOFT" 20,"WONK" 0}
.bar a{font-size:14px;color:var(--ink-soft);text-decoration:none;
  border-bottom:1px solid var(--sand);padding-bottom:1px;transition:color .25s,border-color .25s}
@media(hover:hover) and (pointer:fine){.bar a:hover{color:var(--ochre);border-color:var(--ochre)}}

/* ── the mark ── */
.mark{width:34px;height:34px;color:var(--ochre);margin-bottom:clamp(26px,3.4vh,38px);display:block}
.mark circle,.mark path{transform-origin:50% 50%}
.mark .r1{animation:spin 26s linear infinite}
.mark .r2{animation:spin 18s linear infinite reverse}
@keyframes spin{to{transform:rotate(360deg)}}

/* ── hero type entrance: one orchestrated moment ── */
.hero h1 span{display:inline-block;opacity:0;transform:translateY(.42em);
  animation:rise .78s var(--ease) forwards;animation-delay:calc(var(--w) * .052s)}
@keyframes rise{to{opacity:1;transform:none}}
.hero .sub{opacity:0;animation:rise .8s var(--ease) .62s forwards}

/* ── the counter ── */
.count{margin-top:clamp(22px,3vh,30px);display:flex;align-items:baseline;gap:12px;
  opacity:0;animation:rise .8s var(--ease) 1.4s forwards}
.count b{font-family:Fraunces,serif;font-weight:400;font-size:clamp(2.4rem,5vw,3.9rem);
  line-height:.9;letter-spacing:-.035em;color:var(--ochre);
  font-variation-settings:"opsz" 120,"SOFT" 30,"WONK" 1;font-variant-numeric:tabular-nums}
.count span{font-size:15.5px;color:var(--ink-soft);max-width:26ch;line-height:1.35}

/* ── hour gutter on the week ── */
.grid{display:grid;grid-template-columns:30px 1fr;gap:clamp(8px,1.1vw,14px)}
.hrs{display:grid;align-content:space-between;padding-top:2px}
.hrs span{font-size:11px;color:var(--ink-soft);line-height:1}
.gcol{min-width:0}


.qa{display:grid;gap:clamp(26px,3.4vw,44px);grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));
  margin-top:clamp(30px,4vw,46px)}
.qa h3{font-size:clamp(1.08rem,1.35vw,1.26rem);margin-bottom:9px;
  font-variation-settings:"opsz" 34,"SOFT" 24,"WONK" 0}
.qa p{color:var(--ink-soft);font-size:15.5px;max-width:46ch}


/* ── v3.1: studio marks, systems, rules ── */
.dv{display:flex;gap:4px;padding:2px 0}
.dv i{display:block;width:13px;height:5px;border-radius:1.5px;box-shadow:inset 0 0 0 1px rgba(27,32,28,.13)}
.dv i.b{background:var(--door);box-shadow:none}
.dv i.o{background:var(--ochre);box-shadow:none}
.mark{display:grid;grid-template-columns:repeat(3,13px);gap:3px;width:max-content;
  margin-bottom:clamp(22px,3vh,34px)}
.mark i{display:block;height:5px;border-radius:1.5px;box-shadow:inset 0 0 0 1px rgba(27,32,28,.16)}
.mark i.b{background:var(--door);box-shadow:none}
.mark i.o{background:var(--ochre);box-shadow:none;animation:pulse 5.2s var(--ease) infinite}
.mark i.o:nth-of-type(7){animation-delay:2.6s}
@keyframes pulse{0%,38%{background:var(--ochre)}50%,88%{background:transparent;box-shadow:inset 0 0 0 1px rgba(27,32,28,.16)}100%{background:var(--ochre)}}
.pm{display:block;width:46px;height:46px;margin-bottom:16px}
.pl{display:block;font-size:14px;color:var(--ochre);margin-bottom:6px}
.sysl{margin-top:clamp(30px,4.4vh,48px);display:grid}
.sys{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr);gap:clamp(16px,3.4vw,50px);
  padding:clamp(22px,3vh,30px) 0;border-top:1px solid var(--sand)}
.sys h3{font-size:clamp(1.14rem,1.6vw,1.42rem);max-width:22ch;font-variation-settings:"opsz" 40,"SOFT" 24,"WONK" 1}
.sys .prob{margin-top:8px;color:var(--ink-soft);font-size:15px;max-width:38ch}
.sys p{max-width:56ch}
.sys .st{margin-top:10px;font-size:14px;color:var(--door)}
.sysnote{margin-top:22px;font-size:15px;color:var(--ink-soft);max-width:62ch}
.rules{margin-top:clamp(30px,4.4vh,48px);display:grid;gap:clamp(24px,3vw,42px);
  grid-template-columns:repeat(auto-fit,minmax(min(100%,270px),1fr))}
.rules div{border-top:2px solid var(--ink);padding-top:14px}
.rules h3{font-size:clamp(1.06rem,1.35vw,1.22rem);font-variation-settings:"opsz" 34,"SOFT" 24,"WONK" 0}
.rules p{margin-top:8px;color:var(--ink-soft);font-size:15px;max-width:44ch}
.wk-note{margin-top:10px;font-size:13px;color:var(--ink-soft)}
.close .lead{margin-top:14px;color:rgba(233,231,222,.72);max-width:46ch}
@media(max-width:820px){.sys{grid-template-columns:1fr;gap:10px}}
@media(prefers-reduced-motion:reduce){.mark i.o{animation:none}}


/* ── v3.2 motion ── */
.wks{display:inline-block;color:var(--ochre);transition:opacity .35s var(--ease),transform .35s var(--ease)}
.wks.sw{opacity:0;transform:translateY(.3em)}
.week i{transition:transform .25s var(--ease)}
@media(hover:hover) and (pointer:fine){.week i.w:hover{transform:scaleY(1.7)}}
.case,.sys{position:relative}
.case::before,.sys::before{content:"";position:absolute;top:-1px;left:0;height:2px;width:100%;background:var(--ochre);
  transform:scaleX(0);transform-origin:left;transition:transform 1.1s var(--ease)}
.sys .st::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--door);
  margin-right:9px;vertical-align:1px;animation:beat 2.4s ease-in-out infinite}
@keyframes beat{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.35;transform:scale(.7)}}
.sys{transition:padding-left .4s var(--ease)}
@media(hover:hover) and (pointer:fine){.sys:hover{padding-left:14px}.sys:hover::before{transform:scaleX(1)}}
.rules div,.how li{border-top-color:transparent;position:relative}
.rules div::after,.how li::after{content:"";position:absolute;top:-2px;left:0;width:100%;height:2px;background:var(--ink);
  transform-origin:left;transition:transform .9s var(--ease);transition-delay:calc(var(--i,0) * .22s)}
.how li::before{transition:color .5s var(--ease);transition-delay:calc(var(--i,0) * .22s + .5s)}
.pm rect,.pm circle,.pm path{transform-box:fill-box;transform-origin:left center}
.pm.auto .ring{transform-origin:center;animation:spin 9s linear infinite}
.pm.auto .core{transform-origin:center;animation:beat 2.4s ease-in-out infinite}
.pm .draw{stroke-dasharray:70;stroke-dashoffset:0;transition:stroke-dashoffset 1.3s var(--ease) .25s}
.close a.mail{background:linear-gradient(currentColor,currentColor) 0 100%/0 2px no-repeat;border-bottom-color:transparent;
  transition:background-size 1.2s var(--ease) .3s,color .3s var(--ease)}

html.js h2 .w{display:inline-block;opacity:0;transform:translateY(.45em);
  transition:opacity .7s var(--ease),transform .7s var(--ease);transition-delay:calc(var(--w) * .055s)}
html.js h2.in .w{opacity:1;transform:none}
html.js .rv{opacity:0;transform:translateY(16px);transition:opacity .8s var(--ease),transform .8s var(--ease);
  transition-delay:calc(var(--i,0) * .09s)}
html.js .rv.in{opacity:1;transform:none}
html.js .dv i{transform:scaleX(0);transform-origin:left;transition:transform .5s var(--ease);transition-delay:calc(var(--n) * .045s)}
html.js .dv.in i{transform:none}
html.js .arc > div{opacity:0;transform:translateX(14px);transition:opacity .7s var(--ease),transform .7s var(--ease)}
html.js .arc > div:nth-child(1){transition-delay:.25s}
html.js .arc > div:nth-child(2){transition-delay:.5s}
html.js .arc > div:nth-child(3){transition-delay:.75s}
html.js .case.in .arc > div{opacity:1;transform:none}
html.js .case.in::before,html.js .sys.in::before{transform:scaleX(1)}
html.js .case.in::before{transition-delay:.1s}
html.js .sys.in::before{transform:scaleX(.12)}
html.js .rules div::after,html.js .how li::after{transform:scaleX(0)}
html.js .rules div.in::after,html.js .how li.in::after{transform:scaleX(1)}
html.js .how li.in::before{color:var(--ochre)}
html.js .offer > div .pm rect{transform:scaleX(0);transition:transform .7s var(--ease)}
html.js .offer > div .pm rect:nth-of-type(1){transition-delay:.15s}
html.js .offer > div .pm rect:nth-of-type(2){transition-delay:.3s}
html.js .offer > div .pm rect:nth-of-type(3){transition-delay:.45s}
html.js .offer > div .pm rect:nth-of-type(4){transition-delay:.6s}
html.js .offer > div.in .pm rect{transform:none}
html.js .offer > div .pm .draw{stroke-dashoffset:70}
html.js .offer > div.in .pm .draw{stroke-dashoffset:0}
html.js .close.in a.mail{background-size:100% 2px}
@media(prefers-reduced-motion:reduce){
  html.js h2 .w,html.js .rv,html.js .dv i,html.js .arc > div,html.js .offer > div .pm rect{opacity:1!important;transform:none!important;transition:none!important}
  html.js .rules div::after,html.js .how li::after,html.js .case::before{transform:scaleX(1)!important;transition:none!important}
  .pm.auto .ring,.pm.auto .core,.sys .st::before{animation:none}
  html.js .offer > div .pm .draw{stroke-dashoffset:0!important}
  .close a.mail{background-size:100% 2px}}

/* ── sections ── */
section{padding:clamp(54px,8vh,100px) 0}
.rule{height:1px;background:var(--sand)}
h2{font-size:clamp(1.65rem,3.3vw,2.6rem);max-width:17ch}
.intro-l{margin-top:16px;max-width:52ch;color:var(--ink-soft)}

.offer{margin-top:clamp(34px,5vh,54px);display:grid;
  grid-template-columns:repeat(auto-fit,minmax(248px,1fr));gap:clamp(26px,3.2vw,46px)}
.offer h3{font-size:clamp(1.14rem,1.55vw,1.36rem);max-width:19ch;
  font-variation-settings:"opsz" 40,"SOFT" 24,"WONK" 1}
.offer p{margin-top:9px;color:var(--ink-soft);font-size:15.5px}

/* ── cases: asymmetric, three beats ── */
.cases{margin-top:clamp(34px,5vh,54px);display:grid;gap:clamp(34px,5vh,58px)}
.case{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,2.1fr);
  gap:clamp(18px,3.4vw,50px);padding-top:clamp(26px,3.6vh,38px);border-top:1px solid var(--sand)}
.chd{align-self:start}
.case h3{font-size:clamp(1.3rem,2.1vw,1.85rem);max-width:17ch;
  font-variation-settings:"opsz" 60,"SOFT" 30,"WONK" 1}
.case .meta{margin-top:9px;font-size:14px;color:var(--ink-soft)}
.arc{display:grid;gap:18px}
.arc > div{display:grid;grid-template-columns:118px 1fr;gap:clamp(12px,1.6vw,26px);align-items:start}
.arc span{font-size:14px;color:var(--ink-soft);padding-top:3px}
.arc p{max-width:58ch}
.arc > div:nth-child(2) p{color:var(--ink)}
.arc > div:nth-child(1) p,.arc > div:nth-child(3) p{color:var(--ink-soft)}
.gap{color:var(--ochre)}
@media(max-width:820px){.case{grid-template-columns:1fr;gap:16px}
  .arc > div{grid-template-columns:1fr;gap:3px}}

/* ── how: a real sequence, so numbers earn their place ── */
.how{margin-top:clamp(34px,5vh,54px);list-style:none;counter-reset:s;
  display:grid;grid-template-columns:repeat(auto-fit,minmax(168px,1fr));gap:clamp(20px,2.4vw,34px)}
.how li{counter-increment:s;padding-top:16px;border-top:2px solid var(--ink)}
.how li::before{content:counter(s);font-family:Fraunces,serif;font-size:13px;
  color:var(--ink-soft);display:block;margin-bottom:10px;
  font-variation-settings:"opsz" 20,"SOFT" 0,"WONK" 0}
.how h3{font-size:clamp(1.04rem,1.35vw,1.2rem);
  font-variation-settings:"opsz" 30,"SOFT" 22,"WONK" 0}
.how p{margin-top:7px;font-size:14.5px;color:var(--ink-soft)}

/* ── close ── */
.close{background:var(--ink);color:var(--wall);margin-top:clamp(50px,7vh,90px)}
.close h2{color:var(--wall);max-width:15ch}
.close a.mail{display:inline-block;margin-top:clamp(22px,3vh,32px);
  font-family:Fraunces,serif;font-size:clamp(1.3rem,3.6vw,2.6rem);text-decoration:none;
  border-bottom:2px solid rgba(233,231,222,.3);padding-bottom:4px;
  font-variation-settings:"opsz" 80,"SOFT" 30,"WONK" 1;
  transition:border-color .3s var(--ease),color .3s var(--ease);word-break:break-word}
@media(hover:hover) and (pointer:fine){.close a.mail:hover{color:var(--ochre);border-color:var(--ochre)}}
.sig{margin-top:clamp(28px,4vh,44px);display:flex;gap:30px;flex-wrap:wrap;
  font-size:14px;color:rgba(233,231,222,.62)}

@media(prefers-reduced-motion:reduce){
  .week i.m{animation:none;background:transparent;box-shadow:inset 0 0 0 1px rgba(27,32,28,.09)}}

/* ══════════ v3.3: a site, not a document ══════════ */
:root{
 --spring:linear(0,.009,.035 2.1%,.141 4.4%,.723 12.9%,.938 16.7%,1.017,1.077,1.121,1.149 24.3%,1.159,1.163,1.161,1.154 29.9%,1.129 32.8%,1.051 39.6%,1.017 43.1%,.991,.977 51%,.974 53.8%,.975 57.1%,.997 69.8%,1.003 76.9%,1.004 83.8%,1);
 --soft:linear(0,.006,.025 2.8%,.101 6.1%,.539 18.9%,.721 25.3%,.849 31.5%,.937 38.1%,.968 41.8%,.991 45.7%,1.006 50.1%,1.015 55%,1.017 63.9%,1.001 85.9%,1);
}
html{scroll-behavior:smooth}
main{padding-top:58px}
section[id]{scroll-margin-top:64px}

/* nav */
.nav{position:fixed;top:0;left:0;right:0;z-index:50;display:flex;align-items:center;justify-content:space-between;gap:20px;
  padding:11px var(--pad);background:rgba(233,231,222,.82);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
  border-bottom:1px solid transparent;transition:border-color .4s}
.nav.sc{border-bottom-color:var(--sand)}
.brand{font-family:Fraunces,serif;font-size:16px;text-decoration:none;font-variation-settings:"opsz" 24,"SOFT" 20,"WONK" 0}
.nav nav{position:relative;display:flex;gap:clamp(14px,2.2vw,30px)}
.nav nav a{font-size:14px;color:var(--ink-soft);text-decoration:none;padding:8px 0;transition:color .3s}
.nav nav a.on{color:var(--ink)}
@media(hover:hover){.nav nav a:hover{color:var(--ink)}}
.ind{position:absolute;bottom:2px;left:0;height:2px;width:20px;background:var(--ochre);border-radius:2px;opacity:0;
  transition:transform .8s var(--spring),width .8s var(--spring),opacity .3s}
@media(max-width:820px){.nav nav{display:none}}

/* buttons */
.btn{display:inline-flex;align-items:center;background:var(--ink);color:var(--wall);text-decoration:none;font-size:15px;
  padding:13px 22px;border-radius:999px;transition:transform .7s var(--spring),background-color .3s,color .3s,scale .25s var(--ease)}
.btn:active{scale:.95}
.btn.sm{padding:9px 16px;font-size:14px}
.btn.inv{background:var(--wall);color:var(--ink)}
.cta-note{margin-top:14px;font-size:13.5px;color:var(--ink-soft);opacity:0;animation:rise .8s var(--ease) 1s forwards}
.ctarow{margin-top:clamp(34px,5vh,54px);padding-top:clamp(22px,3vh,30px);border-top:1px solid var(--sand);display:flex;align-items:center;gap:14px 22px;flex-wrap:wrap}
.ctarow p{font-family:Fraunces,serif;font-size:clamp(1.12rem,1.55vw,1.4rem);letter-spacing:-.018em;line-height:1.2;max-width:34ch;margin-right:auto}
.ctarow span{font-size:13.5px;color:var(--ink-soft);flex-basis:100%}
.band.dark .ctarow{border-top-color:rgba(233,231,222,.16)} .band.dark .ctarow span{color:rgba(233,231,222,.55)}
.ex{list-style:none;margin-top:16px;padding-top:14px;border-top:1px solid var(--sand);display:grid;gap:6px;font-size:14.5px}
.ex li{padding-left:16px;position:relative} .ex li::before{content:"";position:absolute;left:0;top:.72em;width:7px;height:2px;background:var(--ochre)}
.next{list-style:none;counter-reset:n;margin-top:clamp(28px,4vh,40px);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2.4vw,34px);max-width:860px}
.next li{counter-increment:n;border-top:1px solid rgba(233,231,222,.2);padding-top:14px;display:grid;gap:5px;align-content:start}
.next li::before{content:counter(n);font-family:Fraunces,serif;font-size:13px;color:var(--ochre)}
.next b{font-family:Fraunces,serif;font-weight:400;font-size:clamp(1.02rem,1.3vw,1.16rem);line-height:1.25}
.next span{font-size:14.5px;color:rgba(233,231,222,.7)}
@media(max-width:700px){.next{grid-template-columns:1fr}}
.demo{margin-top:20px;max-width:300px} .demo video{display:block;width:100%;height:auto;border-radius:6px;border:1px solid var(--sand);background:var(--wall-2)}
.demo figcaption{margin-top:8px;font-size:13.5px;color:var(--ink-soft)}
.day{margin-top:clamp(28px,4vh,44px)}
.dayhd{display:flex;justify-content:space-between;align-items:baseline;gap:8px 20px;flex-wrap:wrap}
.dayhd b{font-family:Fraunces,serif;font-weight:400;font-size:clamp(1.7rem,3vw,2.5rem);letter-spacing:-.02em;font-variant-numeric:tabular-nums;line-height:1}
.dayhd span{font-size:15px;color:var(--ink-soft)} .dayhd i{font-style:normal;color:var(--ink);font-variant-numeric:tabular-nums}
.dayline{position:relative;height:28px;margin-top:14px;border-top:1px solid var(--sand);border-bottom:1px solid var(--sand)}
.dayline .office{position:absolute;top:0;bottom:0;left:37.5%;width:37.5%;background:rgba(27,32,28,.07)}
.dayline .ev{position:absolute;top:50%;width:8px;height:8px;margin:-4px 0 0 -4px;border-radius:50%;background:var(--ochre);transform:scale(0);transition:transform .5s var(--spring)}
.dayline .ev.on{transform:scale(1)}
.dayline .now{position:absolute;top:-5px;bottom:-5px;left:0;width:2px;margin-left:-1px;background:var(--door)}
.dayax{display:flex;justify-content:space-between;margin-top:6px;font-size:12.5px;color:var(--ink-soft);font-variant-numeric:tabular-nums}
.day + .team{margin-top:clamp(18px,2.6vh,26px)}
.team.live li::after{animation:none;transition:transform .5s var(--ease)}
.team.live li.hit::after{transform:scaleX(1)}
.team.live li .ic{transition:color .3s,transform .5s var(--spring)} .team.live li.hit .ic{color:var(--ochre);transform:scale(1.18)}
.btn.big{font-size:clamp(1rem,1.4vw,1.2rem);padding:18px 32px;background:var(--ochre);color:var(--ink)}
@media(hover:hover){.btn:hover{background:var(--door);color:var(--wall)}.btn.big:hover{background:var(--wall);color:var(--ink)}}
.btn:focus-visible,.acch:focus-visible,.sw button:focus-visible,.windex a:focus-visible,.tl:focus-visible{outline:2px solid var(--ochre);outline-offset:3px}
.cta{display:flex;align-items:center;gap:22px;margin-top:26px;flex-wrap:wrap;opacity:0;animation:rise .8s var(--ease) .85s forwards}
.tl{font-size:15px;text-decoration:none;border-bottom:1px solid var(--ink);padding-bottom:2px;transition:border-color .3s,color .3s}
@media(hover:hover){.tl:hover{color:var(--ochre);border-color:var(--ochre)}}

/* hero week: a control you operate */
.hero h1,.hero .mark{will-change:transform}
.wk-head{align-items:center}
.wk-head .count{margin:0;opacity:1;animation:none;align-items:baseline}
.wk-head .count b{font-size:clamp(2rem,3.4vw,2.9rem)}
.sw{position:relative;display:inline-grid;grid-template-columns:1fr 1fr;background:var(--wall-2);border-radius:999px;padding:3px}
.sw button{position:relative;z-index:1;border:0;background:none;font:inherit;font-size:14px;padding:7px 20px;color:var(--ink-soft);
  cursor:pointer;border-radius:999px;transition:color .3s}
.sw button[aria-pressed=true]{color:var(--wall)}
.sw .thumb{position:absolute;top:3px;bottom:3px;left:3px;width:calc(50% - 3px);background:var(--ink);border-radius:999px;
  transition:transform .75s var(--spring)}
.sw[data-s=after] .thumb{transform:translateX(100%)}
.week i{transition:transform .55s var(--spring)}
.week i.m{transition:background-color .45s var(--ease) calc(var(--k) * 7ms),box-shadow .45s var(--ease) calc(var(--k) * 7ms),transform .55s var(--spring)}
.week.after i.m{background:transparent;box-shadow:inset 0 0 0 1px rgba(27,32,28,.09)}

/* service cards: tilt toward the pointer */
.offer{gap:clamp(14px,1.6vw,22px)}
.card{height:100%;padding:clamp(22px,2.4vw,32px);border-radius:6px;
  background:radial-gradient(280px circle at var(--mx,50%) var(--my,0%),rgba(255,255,255,.6),transparent 70%),var(--wall-2);
  transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg));
  transition:transform .9s var(--spring),box-shadow .5s var(--ease)}
@media(hover:hover){.card:hover{box-shadow:0 22px 44px -26px rgba(27,32,28,.4)}}

/* bands */
.band.dark{background:var(--ink);color:var(--wall)}
.band.dark h2{color:var(--wall)}
.band.tint{background:var(--wall-2)}
.worklay{display:grid;grid-template-columns:minmax(0,.78fr) minmax(0,2fr);gap:clamp(24px,5vw,84px);margin-top:clamp(34px,5vh,54px)}
.windex{position:sticky;top:96px;align-self:start;list-style:none;display:grid;gap:2px}
.windex a{display:block;padding:13px 0 13px 16px;border-left:2px solid rgba(233,231,222,.16);color:rgba(233,231,222,.48);
  text-decoration:none;font-family:Fraunces,serif;font-size:clamp(1rem,1.2vw,1.1rem);line-height:1.25;letter-spacing:-.012em;
  transition:color .4s,border-color .4s,padding-left .7s var(--spring)}
.windex small{display:block;font-family:Archivo,sans-serif;font-size:12.5px;letter-spacing:0;margin-top:4px;opacity:.75}
.windex li.on a{color:var(--wall);border-color:var(--ochre);padding-left:26px}
@media(hover:hover){.windex a:hover{color:var(--wall)}}
.band.dark .cases{margin-top:0}
.band.dark .case{grid-template-columns:1fr;gap:20px;border-top-color:rgba(233,231,222,.16);scroll-margin-top:96px}
.band.dark .case h3{max-width:24ch}
.shot{display:block;max-width:640px;text-decoration:none;color:var(--wall)}
.shot img{display:block;width:100%;height:auto;border-radius:6px;border:1px solid rgba(233,231,222,.16);transition:border-color .3s}
.shot span{display:inline-block;margin-top:12px;font-size:15px;border-bottom:1px solid rgba(233,231,222,.5);padding-bottom:2px;transition:border-color .3s,color .3s}
@media(hover:hover){.shot:hover img{border-color:var(--ochre)}.shot:hover span{color:var(--ochre);border-color:var(--ochre)}}
.shot:focus-visible{outline:2px solid var(--ochre);outline-offset:3px}
.band.dark .case .meta,.band.dark .arc span{color:rgba(233,231,222,.55)}
.band.dark .arc > div:nth-child(2) p{color:var(--wall)}
.band.dark .arc > div:nth-child(1) p,.band.dark .arc > div:nth-child(3) p{color:rgba(233,231,222,.7)}
@media(max-width:900px){.worklay{grid-template-columns:1fr}.windex{display:none}}

/* accordions: systems and questions */
.accl{margin-top:clamp(30px,4.4vh,48px)}
.acc{border-top:1px solid var(--sand)} .acc:last-child{border-bottom:1px solid var(--sand)}
.acch{width:100%;display:grid;align-items:baseline;gap:6px clamp(16px,3vw,44px);text-align:left;background:none;border:0;
  font:inherit;color:inherit;cursor:pointer;padding:clamp(18px,2.5vh,26px) 0;transition:padding-left .7s var(--spring)}
@media(hover:hover){.acch:hover{padding-left:12px}}
.sysr h3{font:inherit;font-variation-settings:inherit;letter-spacing:inherit}
.sysr .acch{grid-template-columns:minmax(0,1fr) minmax(0,1.3fr) 16px}
.sysn,.q .acch span{font-family:Fraunces,serif;font-size:clamp(1.12rem,1.55vw,1.4rem);letter-spacing:-.018em;line-height:1.18;
  font-variation-settings:"opsz" 40,"SOFT" 24,"WONK" 1}
.q .acch{grid-template-columns:1fr 16px}
.prob{color:var(--ink-soft);font-size:15px}
.pm2{position:relative;width:16px;height:16px;align-self:center}
.pm2::before,.pm2::after{content:"";position:absolute;left:0;top:7px;width:16px;height:2px;background:var(--ochre);
  transition:transform .8s var(--spring)}
.pm2::after{transform:rotate(90deg)}
.acc.open .pm2::after{transform:rotate(0deg)} .acc.open .pm2::before{transform:rotate(180deg)}
.accb{display:grid;grid-template-rows:0fr;transition:grid-template-rows .6s var(--ease)}
.acc.open .accb{grid-template-rows:1fr}
.acci{overflow:hidden;min-height:0}
.acci > div{padding:0 0 clamp(20px,2.8vh,30px);max-width:64ch;opacity:0;transform:translateY(-10px);
  transition:opacity .45s var(--ease),transform .8s var(--spring)}
.acc.open .acci > div{opacity:1;transform:none;transition-delay:.12s}
.acci .st{margin-top:12px;font-size:14px;color:var(--door)}
.acci .st::before{content:"";display:inline-block;width:6px;height:6px;border-radius:50%;background:var(--door);margin-right:9px;
  vertical-align:1px;animation:beat 2.4s ease-in-out infinite}
.qa{display:block;max-width:860px;margin-top:0}
@media(max-width:820px){.sysr .acch{grid-template-columns:1fr 16px}.sysr .prob{grid-column:1;grid-row:2}}

/* capacity grid: light follows the pointer */
.team li{background:radial-gradient(220px circle at var(--mx,50%) var(--my,50%),rgba(43,76,111,.14),transparent 70%),var(--wall)}
html.js .team li.rv.done{transition:opacity .8s var(--ease),transform .7s var(--spring)}
@media(hover:hover){html.js .team li.rv.in:hover{transform:translateY(-5px)}}

/* flow and process: driven by scroll */
html.js .fline i{animation:none;opacity:0}
html.js .fstep{opacity:.4;transform:translateX(-8px);transition:opacity .5s var(--ease),transform .8s var(--spring)}
html.js .fstep span{animation:none;transition:background-color .4s}
html.js .fstep.on{opacity:1;transform:none} html.js .fstep.on span{background:var(--door)}
html.js .fnode.o{transition:background-color .5s,color .5s,transform .9s var(--spring)}
html.js .fnode.o:not(.on){background:transparent;color:var(--ink)}
html.js .fnode.o:not(.on) .ic{color:var(--ink)}
html.js .fnode.o.on{transform:scale(1.04)}
.track{height:2px;background:var(--sand);margin-top:clamp(34px,5vh,54px);position:relative}
.band.tint .track,.band.tint .acc{border-color:var(--sand)}
.track i{position:absolute;inset:0;background:var(--ochre);transform-origin:left;transform:scaleX(1)}
html.js .track i{transform:scaleX(0)}
.how{margin-top:0;grid-template-columns:repeat(5,minmax(0,1fr))}
.how li{border-top:0;padding-top:20px}
.how li::after{display:none}
html.js .how li{opacity:.34;transform:translateY(10px);transition:opacity .6s var(--ease),transform .9s var(--spring)}
html.js .how li.on{opacity:1;transform:none}
html.js .how li.on::before{color:var(--ochre)}
@media(max-width:820px){.how{grid-template-columns:1fr 1fr}}

/* reveals get a spring */
html.js h2 .w{transition:opacity .7s var(--ease),transform 1s var(--soft)}
html.js .rv{transition:opacity .8s var(--ease),transform 1.1s var(--soft)}
html.js .rv.done{transition-delay:0s}

/* close */
.close .btn.big{margin-top:clamp(24px,3.4vh,36px)}
.close a.mail{display:block;width:max-content;max-width:100%;margin-top:22px;font-family:Archivo,sans-serif;font-size:15px;
  color:rgba(233,231,222,.7);padding-bottom:3px}

@media(prefers-reduced-motion:reduce){
 html{scroll-behavior:auto}
 .cta{opacity:1;animation:none}
 .card,.btn,.sw .thumb,.week i,.week i.m,.windex a,.acch,.pm2::before,.pm2::after,.accb,.acci > div{transition:none!important}
 html.js .fstep,html.js .how li{opacity:1!important;transform:none!important;transition:none!important}
 html.js .track i{transform:scaleX(1)!important}
 html.js .fnode.o{background:var(--ink)!important;color:var(--wall)!important;transform:none!important}
 html.js .fnode.o .ic{color:var(--wall)!important}
}

/* ── hero: full-height, type-led ── */
.hero{min-height:calc(100svh - 58px);display:flex;align-items:center;padding:clamp(40px,7vh,84px) 0 clamp(30px,5vh,56px)}
.hero .wrap{width:100%}
.eyebrow{display:flex;align-items:center;gap:14px;flex-wrap:wrap;font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft);
  margin-bottom:clamp(22px,4vh,44px);opacity:0;animation:rise .8s var(--ease) .1s forwards}
.eyebrow .mark{margin:0 4px 0 0}
.eyebrow span + span::before{content:"";display:inline-block;width:22px;height:1px;background:var(--sand);vertical-align:middle;margin-right:14px}
.hero h1{font-size:clamp(2.7rem,8.3vw,8.4rem);max-width:none;line-height:.96;letter-spacing:-.038em;text-wrap:balance}
.hero h1 .hl{color:var(--ochre)}
.hbot{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:clamp(22px,5vw,80px);align-items:end;margin-top:clamp(28px,5vh,56px)}
.hero .sub{max-width:50ch;font-size:clamp(17px,1.4vw,21px)}
.hact .cta{margin-top:0}
.btn.big2{font-size:clamp(15px,1.2vw,17px);padding:16px 28px}
.disc{list-style:none;display:flex;flex-wrap:wrap;gap:8px 0;margin-top:clamp(30px,6vh,64px);padding-top:18px;border-top:1px solid var(--sand);
  font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-soft);opacity:0;animation:rise .8s var(--ease) 1.1s forwards}
.disc li + li::before{content:"";display:inline-block;width:4px;height:4px;border-radius:50%;background:var(--ochre);margin:0 16px;vertical-align:middle}
#week .weekwrap{margin-top:clamp(26px,4vh,40px)}
@media(max-width:560px){.eyebrow span + span{flex-basis:100%}.eyebrow span + span::before{display:none}}
@media(max-width:860px){.disc{display:grid;grid-template-columns:1fr 1fr;gap:10px 18px}.disc li + li::before{display:none}.hbot{grid-template-columns:1fr;align-items:start}.hero{min-height:0;padding-top:clamp(36px,6vh,56px)}}
@media(prefers-reduced-motion:reduce){.eyebrow,.disc{opacity:1;animation:none}}

/* ── editorial scale: numbered sections, larger headings, services as an index ── */
main{counter-reset:sec}
section:not(.close) > .wrap > h2{font-size:clamp(2rem,4.7vw,4.1rem);max-width:17ch;line-height:1;letter-spacing:-.032em}
section:not(.close) > .wrap > h2::before{counter-increment:sec;content:counter(sec,decimal-leading-zero);display:block;
  font-family:Archivo,sans-serif;font-size:13px;font-weight:500;letter-spacing:.14em;line-height:1;color:var(--ochre);margin-bottom:clamp(16px,2.4vh,24px)}
.intro-l{font-size:clamp(16.5px,1.25vw,19px);margin-top:clamp(16px,2.4vh,24px)}
section{padding:clamp(64px,11vh,140px) 0}
.offer{grid-template-columns:1fr;gap:0;border-bottom:1px solid var(--sand)}
.offer > div{border-top:1px solid var(--sand)}
.card{background:none;border-radius:0;transform:none;padding:clamp(28px,5vh,52px) 0;height:auto;display:grid;
  grid-template-columns:minmax(0,.42fr) minmax(0,1.15fr) minmax(0,1.35fr);grid-template-areas:"m t d" "l t e";grid-template-rows:auto 1fr;
  column-gap:clamp(20px,4vw,64px);align-items:start;transition:none}
.card .pm{grid-area:m;margin-bottom:10px}
.card .pl{grid-area:l;font-size:13px;letter-spacing:.14em;text-transform:uppercase;margin:0}
.offer .card h3{grid-area:t;font-size:clamp(1.7rem,3.3vw,2.9rem);max-width:14ch;line-height:1.02;letter-spacing:-.028em;transition:color .4s var(--ease)}
.offer .card p{grid-area:d;margin-top:4px;font-size:clamp(16px,1.2vw,18px);max-width:46ch}
.card .ex{grid-area:e;grid-template-columns:1fr 1fr;gap:8px 24px;margin-top:20px}
@media(hover:hover){.card:hover{box-shadow:none}.offer .card:hover h3{color:var(--door)}}
@media(max-width:860px){.card{grid-template-columns:1fr;grid-template-areas:"m" "l" "t" "d" "e";grid-template-rows:auto;row-gap:10px}.card .ex{grid-template-columns:1fr}}
/* ── statement: one large centred paragraph that lights up word by word ── */
.stmt{padding:clamp(90px,18vh,220px) 0}
.stp{font-family:Fraunces,Georgia,serif;font-weight:300;font-size:clamp(1.6rem,3.6vw,3.3rem);line-height:1.2;letter-spacing:-.022em;
  text-align:center;max-width:22em;margin:0 auto;text-wrap:balance;font-variation-settings:"opsz" 110,"SOFT" 30,"WONK" 0}
html.js .stp span{color:rgba(27,32,28,.2);transition:color .3s ease}
html.js .stp span.lit{color:var(--ink)}
@supports (animation-timeline:view()){
  .stmt{view-timeline-name:--stmt;view-timeline-axis:block}
  html.js .stp span{transition:none;animation:lit linear both;animation-timeline:--stmt;
    animation-range:cover calc(24% + var(--i) * .95%) cover calc(29% + var(--i) * .95%)}
  @keyframes lit{from{color:rgba(27,32,28,.2)}to{color:var(--ink)}}
  html.js .track i{animation:grow linear both;animation-timeline:view();animation-range:entry 100% cover 62%}
  @keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
}

/* ── services: an expanding row. The open card is wide and dark; the others show mark and title ── */
.offer{display:flex;gap:12px;border-bottom:0}
.offer > div{flex:1 1 0;min-width:0;border-top:0}
html.js .offer > div.rv{transition:flex-grow .4s ease,opacity .6s ease,transform .6s ease}
html.js .offer > div.act{flex-grow:3.1}
.card{display:flex;flex-direction:column;height:100%;min-height:clamp(400px,54vh,500px);padding:clamp(22px,2.4vw,34px);border-radius:16px;
  background:var(--wall-2);overflow:hidden;transition:background-color .3s ease,color .3s ease}
.card .pm{margin:0}
.card .pl{margin-top:auto;padding-top:24px}
.offer .card h3{font-size:clamp(1.15rem,1.5vw,1.42rem);max-width:none;line-height:1.1;letter-spacing:-.018em;margin-top:8px}
.offer .card p{font-size:clamp(15.5px,1.15vw,17px);max-width:52ch;margin-top:14px}
.card .ex{grid-template-columns:1fr 1fr;gap:8px 24px;margin-top:18px}
html.js .card{cursor:pointer}
html.js .offer > div:not(.act) .card p,html.js .offer > div:not(.act) .card .ex{display:none}
html.js .offer > div.act .card{background:var(--ink);color:var(--wall);cursor:default}
html.js .offer > div.act .card .pm{--door:var(--wall)}
html.js .offer > div.act .card h3{font-size:clamp(1.7rem,2.8vw,2.5rem);max-width:16ch;color:var(--wall)}
html.js .offer > div.act .card p{color:rgba(233,231,222,.78);animation:fadein .4s ease .12s both}
html.js .offer > div.act .card .ex{border-top-color:rgba(233,231,222,.18);animation:fadein .4s ease .2s both}
@keyframes fadein{from{opacity:0}to{opacity:1}}
.card:focus-visible{outline:2px solid var(--ochre);outline-offset:3px}
@media(hover:hover){.offer .card:hover h3{color:inherit}}
@media(max-width:860px){.offer{flex-direction:column}.offer > div,html.js .offer > div.act{flex:none}
  .card{min-height:0;display:block}.card .pl{padding-top:14px}.card .ex{grid-template-columns:1fr}}

/* ── process: one row per stage, the numeral growing from 1 to 5 ── */
.how{display:block;margin-top:0}
.how li{display:grid;grid-template-columns:minmax(0,.55fr) minmax(0,1fr) minmax(0,1.5fr);column-gap:clamp(16px,4vw,64px);align-items:baseline;
  padding:clamp(16px,2.8vh,28px) 0;border-top:1px solid var(--sand)}
.how li::before{font-family:Fraunces,Georgia,serif;font-weight:300;line-height:.9;letter-spacing:-.04em;color:var(--ink);
  font-size:calc(2rem + var(--n,0) * .95rem);font-variation-settings:"opsz" 144,"SOFT" 30,"WONK" 0;transition:color .3s ease;transition-delay:0s}
.how li:nth-child(2){--n:1}.how li:nth-child(3){--n:2}.how li:nth-child(4){--n:3}.how li:nth-child(5){--n:4}
.how h3{font-size:clamp(1.3rem,2.1vw,1.85rem);letter-spacing:-.02em;line-height:1.1}
.how p{margin-top:0;font-size:clamp(15.5px,1.15vw,17px);max-width:46ch}
html.js .how li{transition:opacity .4s ease,transform .4s ease}
@media(max-width:700px){.how li{grid-template-columns:minmax(52px,.34fr) minmax(0,1fr)}.how h3,.how p{grid-column:2}.how p{margin-top:6px}
  .how li::before{font-size:calc(1.7rem + var(--n,0) * .55rem);grid-row:1 / span 2}}

/* ── navigation: a rounded bar floating over the page ── */
.nav{top:10px;left:10px;right:10px;max-width:1300px;margin:0 auto;border-radius:999px;border:1px solid transparent;padding:7px 8px 7px 24px}
.nav.sc{border-color:var(--sand)}
main{padding-top:70px}
section[id]{scroll-margin-top:78px}
.pin .hero{top:66px;height:calc(100svh - 66px)}
@media(max-width:860px){.nav{top:6px;left:6px;right:6px;padding-left:18px}}

/* ── smoothness: cheaper painting and quicker reveals ── */
.nav{background:rgba(233,231,222,.95);backdrop-filter:none;-webkit-backdrop-filter:none}
.hero h1,.hero .mark{will-change:auto}
.week.pinning i.m{transition:none}
html.js h2 .w{transition:opacity .4s ease,transform .45s ease;transition-delay:calc(var(--w,0) * 24ms)}
html.js .rv{transition:opacity .4s ease,transform .45s ease;transition-delay:calc(var(--i,0) * 40ms)}
html.js .rv.done{transition-delay:0s}
html.js .offer > div.rv{transition:flex-grow .3s ease,opacity .4s ease,transform .45s ease}

/* ── calmer motion: the pinned hero is the one showpiece ── */
@media(max-width:860px){.pin{height:auto}}
@media(min-width:861px) and (max-height:640px){.pin{height:auto}}
.btn{transition:background-color .25s ease,color .25s ease,transform .2s ease}
.ind{transition:transform .35s ease,width .35s ease,opacity .25s ease}
.week i{transition:none}
.week i.m{transition:background-color .35s ease calc(var(--k) * 7ms),box-shadow .35s ease calc(var(--k) * 7ms)}
.week i.m.c{transition-delay:0s}
@media(hover:hover) and (pointer:fine){.week i.w:hover{transform:none}}
.team li::after{animation:none}
html.js .team li.rv.done{transition:opacity .4s ease,transform .3s ease}
@media(hover:hover){html.js .team li.rv.in:hover{transform:none}}
.team.live li::after{transition:transform .35s ease}
.team.live li .ic{transition:color .3s ease} .team.live li.hit .ic{transform:none}
.dayline .ev{transition:transform .3s ease}
.windex a{transition:color .3s ease,border-color .3s ease,padding-left .3s ease}
@media(prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
  .hero h1 span,.hero .sub,.cta,.cta-note,.eyebrow,.disc,html.js .rv,html.js h2 .w{opacity:1!important;transform:none!important}
  html.js .stp span{color:var(--ink)!important}
  html.js .track i{transform:scaleX(1)!important}
  .pin{height:auto!important}.pin .hero{position:static!important;height:auto!important}.pinspace{display:none!important}}
.acci > div:has(.demo){max-width:none;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,300px);column-gap:clamp(24px,6vw,96px);align-items:start}
.acci > div:has(.demo) > p{grid-column:1;max-width:60ch}
.acci > div:has(.demo) > .demo{grid-column:2;grid-row:1 / span 3;margin-top:0;justify-self:end}
@media(max-width:860px){.acci > div:has(.demo){display:block}.acci > div:has(.demo) > .demo{margin-top:20px}}
/* ── footer ── */
.ft{padding:clamp(40px,7vh,80px) 0 clamp(28px,5vh,48px);font-size:15px}
.ftg{display:grid;grid-template-columns:minmax(0,1.5fr) repeat(3,minmax(0,1fr));gap:clamp(24px,4vw,56px)}
.ft .brand{font-size:19px;color:var(--ink)}
.fta p{margin-top:12px;color:var(--ink-soft);max-width:38ch}
.ft nav,.ftc{display:grid;gap:9px;align-content:start}
.ft b{font-weight:500;font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft);margin-bottom:4px}
.ft nav a,.ftc a,.askai a{color:var(--ink);text-decoration:none;justify-self:start;min-width:0;border-bottom:1px solid transparent;transition:color .25s ease,border-color .25s ease}
.ftc span{color:var(--ink-soft)}
@media(hover:hover){.ft nav a:hover,.ftc a:hover,.askai a:hover{color:var(--ochre);border-color:var(--ochre)}}
.askai{display:flex;flex-wrap:wrap;align-items:baseline;gap:10px 26px;margin-top:clamp(28px,5vh,48px);padding-top:20px;border-top:1px solid var(--sand)}
.askai b{margin:0 8px 0 0}
@media(max-width:860px){.ftg{grid-template-columns:1fr 1fr}.fta{grid-column:1 / -1}}

/* ── step 2: pinned hero. The week grid sits beside the headline and clears as the visitor scrolls ── */
.pin{height:300svh}
.pin .hero{position:sticky;top:66px;min-height:0;height:calc(100svh - 66px);padding:clamp(18px,3.4vh,44px) 0 clamp(14px,2.6vh,30px);display:flex;align-items:center}
.hgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.06fr);column-gap:clamp(28px,5vw,84px);align-items:center}
.hero h1{font-size:clamp(2.3rem,4.8vw,4.9rem);line-height:.98;letter-spacing:-.034em}
.hcopy .eyebrow{margin-bottom:clamp(16px,3vh,32px)}
@media(min-width:861px){.hcopy .eyebrow{font-size:12px;letter-spacing:.12em;gap:10px;flex-wrap:nowrap;white-space:nowrap}.hcopy .eyebrow span + span::before{width:14px;margin-right:10px}}
.hcopy .sub{margin-top:clamp(16px,3vh,30px);max-width:46ch;font-size:clamp(16px,1.25vw,19px)}
.hcopy .hact{margin-top:clamp(18px,3vh,30px)}
.hero .weekwrap{margin-top:0}
.hgrid .disc{grid-column:1 / -1;margin-top:clamp(16px,3.6vh,40px)}
.pinspace{display:none}
.week i.m.c{background:transparent;box-shadow:inset 0 0 0 1px rgba(27,32,28,.09);transition-delay:0s}
.pinhint{color:var(--ochre)}
@media(max-width:860px){
  .pin{height:auto} .pin .hero{position:static;height:auto;display:block;padding-top:clamp(30px,5vh,48px)}
  .hgrid{display:block}
  .hero .weekwrap{position:sticky;top:max(66px,calc(50svh - 205px));margin-top:30px;padding:10px 0 6px;background:var(--wall);z-index:2}
  .pinspace{display:block;height:130svh}
  .hgrid .disc{margin-top:0}}
@media(min-width:861px) and (max-height:640px){.pin{height:auto}.pin .hero{position:static;height:auto}.pinhint{display:none}}
@media(prefers-reduced-motion:reduce){.pin{height:auto}.pin .hero{position:static;height:auto}.hero .weekwrap{position:static}.pinspace{display:none}.pinhint{display:none}}

/* ── step 1: framed panels. Dark bands sit on the page with a margin and rounded corners ── */
.band.dark,.close{margin:10px;border-radius:22px;overflow:clip}
.close{margin-top:10px}
@media(max-width:860px){.band.dark,.close{margin:6px;border-radius:16px}.close{margin-top:6px}}
.disc a{color:inherit;text-decoration:none;transition:color .3s} @media(hover:hover){.disc a:hover{color:var(--ochre)}}
.foot{display:flex;flex-wrap:wrap;gap:10px 28px;margin-top:clamp(28px,4vh,44px);padding-top:20px;border-top:1px solid rgba(233,231,222,.16)}
.foot a{color:rgba(233,231,222,.8);text-decoration:none;font-size:15px;border-bottom:1px solid transparent;transition:color .3s,border-color .3s}
@media(hover:hover){.foot a:hover{color:var(--ochre);border-color:var(--ochre)}}

/* ══ v2 spec, steps 1 and 2: tokens and type scale. Later steps add below this line. ══ */
:root{
  --wrap:1200px;
  --gut:clamp(16px,4vw,56px);
  --inset:clamp(8px,1.2vw,16px);
  --r-panel:clamp(14px,1.4vw,21px);
  --r-card:16px;
  --sec:clamp(88px,12.2vw,180px);
  --sec-cta:clamp(100px,14.3vw,210px);
  --ease:cubic-bezier(.2,.7,.1,1);
  --ease-io:cubic-bezier(.65,0,.15,1);
  --h2gap:clamp(40px,5vw,72px);
  --t-h1:clamp(2.5rem,5.6vw,5.1rem);
  --t-h2:clamp(2.1rem,4.2vw,3.6rem);
  --t-h3l:clamp(1.5rem,2.4vw,2.3rem);
  --t-h3s:clamp(1.25rem,1.7vw,1.75rem);
  --t-stmt:clamp(1.75rem,3.3vw,2.85rem);
  --t-lede:clamp(1.02rem,1.2vw,1.12rem);
  --t-small:14.7px;
}
.wrap{width:min(var(--wrap),100% - 2 * var(--gut));max-width:none;margin:0 auto;padding:0}
body{font-size:16px;line-height:1.55}
section,.lp section{padding:var(--sec) 0}
.close{padding:var(--sec-cta) 0}
h1,h2,h3{font-weight:300;line-height:1.04;letter-spacing:-.02em}
.hero h1,.lph1{font-size:var(--t-h1);line-height:1.04;letter-spacing:-.02em;font-weight:300}
section:not(.close) > .wrap > h2,.close h2{font-size:var(--t-h2);line-height:1.04;letter-spacing:-.02em;font-weight:300}
section:not(.close) > .wrap > h2::before{font-family:Archivo,sans-serif;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.14em;
  color:var(--ink-soft);margin-bottom:18px;line-height:1}
.case h3,.band.dark .case h3{font-size:var(--t-h3l);line-height:1.12;letter-spacing:-.02em;font-weight:300}
.how h3,.rules h3,.lpfaq h3,.offer .card h3{font-size:var(--t-h3s);line-height:1.12;letter-spacing:-.02em;font-weight:300}
.stp{font-weight:300;font-size:var(--t-stmt);line-height:1.22;max-width:1094px;letter-spacing:-.02em}
.intro-l,.lp section p.intro-l{font-size:var(--t-lede);line-height:1.55;color:var(--ink-soft)}
.wk-note,.teamnote,.sysnote,.cta-note,.case .meta,.arc span,.team span,.how p,.ctarow span,.windex small{font-size:var(--t-small);line-height:1.55}
.offer,.team,.accl,.worklay,.rules,.flow,.track,.day{margin-top:var(--h2gap)}
.intro-l + .offer,.intro-l + .team,.intro-l + .accl,.intro-l + .rules,.intro-l + .flow,.intro-l + .track,.intro-l + .day{margin-top:var(--h2gap)}
.day + .team{margin-top:clamp(18px,2.6vh,26px)}
.track + .how{margin-top:0}
/* the old side-by-side hero is unpinned until step 6 rebuilds it as a framed, pinned stage */
.pin{height:auto}.pin .hero{position:static;height:auto;display:block;padding:var(--sec) 0 clamp(40px,6vw,80px)}
.hgrid{display:block}.hero .weekwrap{position:static;margin-top:clamp(40px,5vw,72px);padding:0;background:none}
.pinspace,.pinhint{display:none}
.hgrid .disc{margin-top:clamp(28px,4vw,48px)}

/* ══ v2 step 5: framed panels and section rhythm ══ */
body{overflow-x:clip}
main{padding-top:0}
.lp main{padding-top:calc(var(--inset) + 16px + 62px + 24px)}
section.panel{background:var(--ink);color:var(--wall);margin:0 var(--inset);border-radius:var(--r-panel)}
section.panel > .wrap > h2{color:var(--wall)}
section.panel > .wrap > h2::before{color:rgba(233,231,222,.55)}
section.panel .intro-l{color:rgba(233,231,222,.7)}
.band.tint{background:var(--wall-2)}
.paper{background:#F3F1EA}
.close{background:var(--ink);margin:0;border-radius:0}
.ft{background:var(--ink);color:var(--wall);padding-top:0}
.ft .brand,.ft nav a,.ftc a,.askai a{color:var(--wall)}
.fta p,.ft b,.ftc span{color:rgba(233,231,222,.6)}
.askai{border-top-color:rgba(233,231,222,.16)}
/* selected work sits on the cream page until step 8 rebuilds it as alternating rows */
.worklay{display:block}.windex{display:none}
.shot{color:var(--ink)}.shot img{border-color:var(--sand)}.shot span{border-bottom-color:rgba(27,32,28,.5)}

/* ══ v4 wording: a small label above each heading, replacing the section numbers ══ */
section:not(.close) > .wrap > h2::before{content:none}
.lab{font-family:Archivo,sans-serif;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.14em;line-height:1;color:var(--ink-soft);margin:0 0 18px}
section.panel .lab{color:rgba(233,231,222,.55)}
section:not(.close) > .wrap > h2{max-width:22ch;text-wrap:balance}
.stl{text-align:center;margin-top:clamp(28px,4vw,48px)}
.pill{display:inline-flex;align-items:center;height:38px;padding:0 18px;border-radius:999px;border:1px solid rgba(27,32,28,.22);font-size:14px;font-weight:500;color:var(--ink);text-decoration:none;
  transition:background-color .2s var(--ease),color .2s var(--ease)}
@media(hover:hover){.pill:hover{background:var(--ink);color:var(--wall)}}
.chd .meta{margin:0 0 12px;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.14em;line-height:1.4}
.arc > div{grid-template-columns:1fr}
.arc .proof p{color:var(--ink-soft);font-size:var(--t-small)}
.how li{grid-template-columns:minmax(0,.55fr) minmax(0,1fr) minmax(0,1.5fr) 104px}
.how .tag{font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.14em;color:var(--ink-soft);text-align:right}
@media(max-width:700px){.how li{grid-template-columns:minmax(52px,.34fr) minmax(0,1fr)}.how .tag{grid-column:2;text-align:left;margin-top:8px}}
.anynote{margin-top:clamp(28px,3.4vw,44px);max-width:62ch;font-family:Fraunces,Georgia,serif;font-weight:300;font-size:var(--t-h3s);line-height:1.25;letter-spacing:-.015em;color:var(--wall)}
.sublab{margin:clamp(56px,7vw,96px) 0 22px}
.cnote{margin-top:16px;font-size:var(--t-small);color:rgba(233,231,222,.6)}
.hp1 h1{max-width:1080px}

/* ══ v2 step 3: navigation, a floating bar ══ */
.nav{top:calc(var(--inset) + 16px);left:50%;right:auto;transform:translateX(-50%);width:min(var(--wrap),100% - 2 * var(--gut));max-width:none;height:62px;margin:0;
  padding:0 12px 0 26px;border-radius:30px;background:rgba(233,231,222,.72);backdrop-filter:blur(16px) saturate(1.3);-webkit-backdrop-filter:blur(16px) saturate(1.3);
  border:1px solid rgba(27,32,28,.10)}
.nav.sc{border-color:rgba(27,32,28,.10)}
.nav nav a{font-size:14px}
section[id]{scroll-margin-top:calc(var(--inset) + 16px + 62px + 12px)}
@media(max-width:860px){.nav{top:calc(var(--inset) + 10px);left:50%;right:auto;padding-left:20px}}

/* ══ v2 step 4: buttons ══ */
.btn,.btn.big,.btn.big2,.btn.inv{height:50px;padding:0 26px;border-radius:999px;font-family:Archivo,sans-serif;font-size:15.7px;font-weight:500;
  background:var(--ochre);color:var(--ink);transition:background-color .2s var(--ease),color .2s var(--ease),transform .2s var(--ease)}
.btn.sm{height:38px;padding:0 18px;font-size:14px}
@media(hover:hover){.btn:hover{transform:translateY(-1px)}}
.tl{border-bottom:1px solid currentColor;padding-bottom:2px;transition:color .2s var(--ease)}

/* ══ v2 step 6: pinned hero ══ */
.hero-track{height:420vh;position:relative}
.hero-stage{position:sticky;top:0;height:100vh}
.hero-card{position:absolute;inset:var(--inset);border-radius:var(--r-panel);background:var(--ink);color:var(--wall);overflow:hidden}
.hweek{position:absolute;left:50%;top:55%;transform:translate(-50%,-50%);width:min(980px,100% - 2 * var(--gut));opacity:.25}
.hweek .grid{margin:0}
.hweek .week{gap:clamp(3px,.75vh,7px) clamp(3px,.5vw,7px)}
.hweek .week i{height:clamp(6px,1.35vh,13px);border-radius:2px;transition:none}
.hweek .week i.e{background:transparent;box-shadow:inset 0 0 0 1px rgba(233,231,222,.11)}
.hweek .week i.w{background:#3F6C9B}
.hweek .week i.m{background:var(--ochre);box-shadow:none;transition:background-color .35s var(--ease),box-shadow .35s var(--ease)}
.hweek .week i.m.c{background:transparent;box-shadow:inset 0 0 0 1px rgba(233,231,222,.11)}
.hweek .days span,.hweek .hrs span{color:rgba(233,231,222,.5);font-size:12px}
.hcount{position:absolute;top:calc(16px + 62px + 26px);right:var(--gut);display:flex;align-items:baseline;gap:10px;margin:0;opacity:0;
  color:rgba(233,231,222,.75);font-size:var(--t-small)}
.hcount b{font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.8rem,3vw,2.6rem);line-height:1;color:var(--ochre);font-variant-numeric:tabular-nums}
.hp{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 var(--gut);opacity:0;will-change:opacity,transform}
.hp1{align-items:center;text-align:center;opacity:1}
.hp1 h1{color:var(--wall);font-size:var(--t-h1);font-weight:300;line-height:1.04;letter-spacing:-.02em;max-width:min(1080px,16ch);text-wrap:balance;
  font-variation-settings:"opsz" 144,"SOFT" 36,"WONK" 1}
.hp1 h1 .hl{color:var(--ochre)}
.hp1 .sub{margin-top:clamp(18px,2.4vw,30px);max-width:60ch;color:rgba(233,231,222,.78);font-size:var(--t-lede);line-height:1.55;opacity:1;animation:none}
.hbtns{display:flex;gap:22px;align-items:center;justify-content:center;flex-wrap:wrap;margin-top:clamp(22px,3vw,36px)}
.hero-card .tl{color:var(--wall)}
.hp2{inset:auto;left:52%;bottom:18%;width:min(430px,42%);display:block;padding:26px 28px;background:rgba(27,32,28,.9);border:1px solid rgba(233,231,222,.12);border-radius:var(--r-card)}
.hp-h{font-family:Fraunces,serif;font-weight:300;font-size:var(--t-h3l);line-height:1.12;letter-spacing:-.02em}
.hp-t{margin-top:10px;color:rgba(233,231,222,.75)}
.hp4{align-items:center;text-align:center}
.hfinal{display:flex;flex-direction:column;align-items:center;gap:8px;margin:0;max-width:900px}
.hfinal b{font-family:Fraunces,serif;font-weight:300;font-size:clamp(4.5rem,13vw,11rem);line-height:.9;letter-spacing:-.04em;color:var(--ochre);font-variant-numeric:tabular-nums}
.hfinal span{font-size:var(--t-lede);color:rgba(233,231,222,.8)}
.hp4 .sw{margin-top:28px;background:rgba(233,231,222,.1)}
.hp4 .sw button{color:rgba(233,231,222,.7)} .hp4 .sw button[aria-pressed=true]{color:var(--ink)} .hp4 .sw .thumb{background:var(--wall)}
.hnote{position:absolute;left:var(--gut);bottom:22px;margin:0;font-size:12px;color:rgba(233,231,222,.45)}
.hscroll{position:absolute;left:50%;bottom:22px;transform:translateX(-50%);font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:rgba(233,231,222,.6);
  transition:opacity .3s var(--ease)}
@media(max-width:860px){.hero-track{height:320vh}.hweek{top:56%}
  .hp2{left:var(--gut);right:var(--gut);width:auto;bottom:11%;padding:20px 22px}
  .hnote{left:0;right:0;text-align:center;bottom:14px}.hscroll{bottom:38px}
  .hcount{top:calc(10px + 62px + 20px)}}
@media(prefers-reduced-motion:reduce){
  .hero-track{height:auto!important}.hero-stage{position:static!important;height:auto!important}
  .hero-card{position:relative!important;inset:auto!important;margin:var(--inset);padding:calc(62px + 70px) 0 56px;display:flex;flex-direction:column}
  .hp{position:static!important;opacity:1!important;transform:none!important}
  .hp1{order:1}.hweek{order:2;position:static!important;transform:none!important;margin:48px auto 40px;opacity:1!important}.hp4{order:3}.hnote{order:4;position:static!important;text-align:center;margin-top:28px}
  .hp2,.hcount,.hscroll{display:none!important}}

/* ══ v2 step 9: services, an expanding row inside the dark panel ══ */
.offer{display:flex;gap:12px;height:clamp(380px,35vw,510px);margin-top:var(--h2gap);border:0}
.offer > .svc{flex:1 1 0;min-width:0;border-top:0}
html.js .offer > .svc.rv,.offer > .svc{transition:flex-grow .45s var(--ease-io),opacity .4s ease,transform .45s ease}
html.js .offer > .svc.act,.offer > .svc.act{flex-grow:2.62}
.offer .svc .card,html.js .offer > .svc.act .card{position:relative;display:block;height:100%;min-height:0;padding:0;border-radius:var(--r-card);
  background:rgba(233,231,222,.06);border:1px solid rgba(233,231,222,.12);color:var(--wall);overflow:hidden;cursor:pointer}
html.js .offer > .svc.act .card{background:rgba(233,231,222,.1);cursor:default}
.c-min{position:absolute;inset:0;padding:clamp(18px,2vw,28px);display:flex;flex-direction:column;justify-content:space-between;transition:opacity .25s var(--ease)}
.c-min .idx{font-size:11px;font-weight:500;letter-spacing:.14em;color:rgba(233,231,222,.55)}
.c-min .c-t{font-family:Fraunces,serif;font-weight:300;font-size:var(--t-h3s);line-height:1.12;letter-spacing:-.02em}
.c-max{position:absolute;left:0;top:0;bottom:0;width:calc((min(var(--wrap),100vw - 2 * var(--gut) - 2 * var(--inset)) - 24px) * .567);
  padding:clamp(22px,2.6vw,36px);display:flex;flex-direction:column;opacity:0;visibility:hidden;transition:opacity .2s var(--ease),visibility 0s .2s}
.svc.act .c-min{opacity:0}
.svc.act .c-max{opacity:1;visibility:visible;transition:opacity .35s var(--ease) .2s,visibility 0s}
.c-max .pm{margin:0;--door:var(--wall);flex:none}
.c-max .pl{margin-top:auto;padding-top:20px}
html.js .offer > .svc .card .c-max h3,.offer .svc .c-max h3{font-size:2.2rem;line-height:1.08;color:var(--wall);max-width:16ch;margin-top:8px}
html.js .offer > .svc .card .c-max p,.offer .svc .c-max p{display:block;margin-top:12px;max-width:54ch;font-size:16px;color:rgba(233,231,222,.78);animation:none}
html.js .offer > .svc .card .c-max .ex,.offer .svc .c-max .ex{display:grid;grid-template-columns:1fr 1fr;gap:7px 24px;margin-top:16px;padding-top:14px;
  border-top:1px solid rgba(233,231,222,.18);font-size:var(--t-small);animation:none}
html.js .offer > .svc .card .c-max .c-links,.offer .svc .c-max .c-links{display:flex;flex-wrap:wrap;gap:8px 20px;margin-top:16px;font-size:var(--t-small)}
.c-links a{color:var(--wall);text-decoration:none;border-bottom:1px solid rgba(233,231,222,.4);transition:color .2s var(--ease),border-color .2s var(--ease)}
@media(hover:hover){.c-links a:hover{color:var(--ochre);border-color:var(--ochre)}}
@media(max-width:860px){.offer{flex-direction:column;height:auto}.offer > .svc,html.js .offer > .svc.act{flex:none}
  .offer .svc .card,html.js .offer > .svc.act .card{height:auto;cursor:default}.c-min{display:none}
  .c-max{position:static;width:auto;opacity:1;visibility:visible}
  html.js .offer > .svc .card .c-max .ex,.offer .svc .c-max .ex{grid-template-columns:1fr}}

/* ══ v2 step 7: statement, words lit by scroll position ══ */
html.js .stp span{animation:none!important;color:rgba(27,32,28,.26);transition:color .4s var(--ease)}
html.js .stp span.lit{color:var(--ink)}

/* ══ v2 step 8: selected work as alternating rows with drawn panels ══ */
.cases{display:block}
.case,.band.dark .case{display:grid;grid-template-columns:minmax(0,.87fr) minmax(0,1fr);gap:clamp(32px,6vw,88px);align-items:center;border-top:0;padding:0;position:relative}
.case::before{display:none!important}
.case + .case{margin-top:clamp(72px,11vw,160px)}
.case:nth-of-type(even) .ctext{order:2}
.ctext .meta{margin:0 0 14px;font-size:11px;font-weight:500;text-transform:uppercase;letter-spacing:.14em;line-height:1.4;color:var(--ink-soft)}
.ctext h3{max-width:17ch}
.ctext .did{margin-top:clamp(18px,2vw,26px);max-width:50ch;color:var(--ink)}
.ctext .proof{margin-top:16px;padding-top:14px;border-top:1px solid var(--sand);font-size:var(--t-small);color:var(--ink-soft);max-width:50ch}
.ctext .clink{margin-top:16px;font-size:var(--t-small)}
.cviz{aspect-ratio:595 / 476;border-radius:var(--r-card);background:linear-gradient(160deg,#E6E3D9,var(--wall-2) 60%);overflow:hidden;
  box-shadow:inset 0 0 0 1px rgba(27,32,28,.06),inset 0 1px 0 rgba(255,255,255,.55),0 44px 70px -48px rgba(27,32,28,.42)}
.cviz svg{display:block;width:100%;height:112%;margin-top:-6%;will-change:transform}
html.js .cviz .d{opacity:0;transform:translateY(12px);transform-box:fill-box}
html.js .case.in .cviz .d{opacity:1;transform:none;transition:opacity .6s var(--ease),transform .7s var(--ease);transition-delay:calc(var(--j,0) * 55ms + .3s)}
html.js .cviz .draw{stroke-dasharray:1;stroke-dashoffset:1}
html.js .case.in .cviz .draw{stroke-dashoffset:0;transition:stroke-dashoffset 1.4s var(--ease-io) .45s}
.anynote{margin-top:clamp(28px,3.4vw,44px);max-width:62ch;font-family:Fraunces,Georgia,serif;font-weight:300;font-size:var(--t-h3s);line-height:1.25;letter-spacing:-.015em;color:var(--wall)}
.sublab{margin:clamp(72px,11vw,160px) 0 clamp(32px,4vw,56px);padding-top:22px;border-top:1px solid var(--sand)}
@media(max-width:820px){.case,.band.dark .case{grid-template-columns:1fr;gap:28px}.case:nth-of-type(even) .ctext{order:0}}

/* ══ v2 step 10: process, growing numbers ══ */
.track{display:none}
.how li{grid-template-columns:180px minmax(0,1.15fr) minmax(0,1.3fr) 104px;column-gap:clamp(16px,3vw,48px);align-items:center;min-height:156px;padding:18px 0;border-top:1px solid var(--sand)}
.how li:last-child{border-bottom:1px solid var(--sand)}
.how li::before{font-size:2.6rem;line-height:1;color:var(--ink)}
.how li:nth-child(2)::before{font-size:3.4rem}.how li:nth-child(3)::before{font-size:4.4rem}.how li:nth-child(4)::before{font-size:5.4rem}.how li:nth-child(5)::before{font-size:6.4rem}
.how h3{font-size:1.75rem;color:var(--ink)}
.how p{font-size:var(--t-small);max-width:44ch}
html.js .how li{opacity:1;transform:none;transition:none}
html.js .how li::before,html.js .how h3,html.js .how p,html.js .how .tag{transition:color .4s var(--ease)}
html.js .how li:not(.on)::before,html.js .how li:not(.on) h3,html.js .how li:not(.on) p,html.js .how li:not(.on) .tag{color:rgba(27,32,28,.45)}
html.js .how li.on::before{color:var(--ink)}
@media(max-width:700px){.how li{grid-template-columns:64px minmax(0,1fr);min-height:0;padding:22px 0;align-items:start}
  .how li::before{grid-row:1 / span 3;font-size:2rem}.how li:nth-child(2)::before{font-size:2.3rem}.how li:nth-child(3)::before{font-size:2.6rem}.how li:nth-child(4)::before{font-size:2.9rem}.how li:nth-child(5)::before{font-size:3.2rem}
  .how h3{font-size:1.4rem}}

/* ══ v2 step 11: questions in two columns ══ */
.qgrid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,600px);gap:clamp(32px,6vw,88px);align-items:start}
.qhead{position:sticky;top:120px}
.qhead h2{font-size:var(--t-h2);line-height:1.04;letter-spacing:-.02em;font-weight:300;max-width:12ch;text-wrap:balance}
.qgrid .accl{margin-top:0}
.q .acch{min-height:72px;padding:16px 0;align-items:center}
.q .acch span{font-family:Archivo,sans-serif;font-size:17.3px;font-weight:500;letter-spacing:0;line-height:1.35}
.accb{transition:grid-template-rows .45s var(--ease-io)}
.acch{transition:none}
@media(max-width:900px){.qgrid{grid-template-columns:1fr;gap:var(--h2gap)}.qhead{position:static}.qhead h2{max-width:22ch}}

/* ══ v2 step 12: footer with the studio name set very large behind it ══ */
.ft{position:relative;overflow:hidden;padding-bottom:clamp(110px,19vw,330px)}
.ft .wrap{position:relative;z-index:1}
.ftbig{position:absolute;left:0;right:0;bottom:-.2em;text-align:center;white-space:nowrap;font-family:Fraunces,Georgia,serif;font-weight:300;
  font-size:clamp(4.6rem,19.5vw,24rem);line-height:1;letter-spacing:-.035em;color:#292E2A;pointer-events:none;user-select:none;font-variation-settings:"opsz" 144,"SOFT" 30,"WONK" 0}

/* ══ v2 step 13: two reveals only. Blocks rise 28px; headings rise line by line ══ */
html.js .rv,html.js .team li.rv,html.js .team li.rv.done{opacity:0;transform:translateY(28px);transition:opacity .7s var(--ease),transform .7s var(--ease);transition-delay:calc(var(--i,0) * 90ms + 80ms)}
html.js .rv.in,html.js .team li.rv.in{opacity:1;transform:none}
html.js .rv.done,html.js .team li.rv.done{transition-delay:0s}
html.js .offer > .svc.rv{transition:flex-grow .45s var(--ease-io),opacity .7s var(--ease),transform .7s var(--ease)}
html.js h2 .w{display:inline-block;opacity:1;transform:none;transition:none}
html.js h2 .ln{display:block;overflow:hidden;padding:.08em 0 .16em;margin:-.08em 0 -.16em}
html.js h2 .li{display:block;transform:translateY(112%);transition:transform .8s var(--ease);transition-delay:calc(var(--l,0) * 110ms + 230ms)}
html.js h2.in .li{transform:none}
html.js .fstep{transition:opacity .5s var(--ease),transform .5s var(--ease)}
.st::before,.pm.auto .core,.mark i.o{animation:none!important}

/* depth: a soft light inside the dark panels, so they do not read as flat blocks */
.hero-card,section.panel,.close{background-image:radial-gradient(90% 70% at 78% -10%,rgba(43,76,111,.42),transparent 62%),radial-gradient(70% 60% at 0% 110%,rgba(233,231,222,.05),transparent 60%)}
.close{background-image:radial-gradient(90% 60% at 78% -10%,rgba(43,76,111,.42),transparent 62%)}
.ft{background-image:none}
.offer .svc .card,html.js .offer > .svc.act .card{box-shadow:inset 0 1px 0 rgba(233,231,222,.1),0 30px 50px -36px rgba(0,0,0,.6)}
.team li,.rules div{position:relative}

@media(prefers-reduced-motion:reduce){
  html.js .rv,html.js .team li.rv,html.js h2 .li,html.js .cviz .d{opacity:1!important;transform:none!important;transition:none!important}
  html.js .cviz .draw{stroke-dashoffset:0!important;transition:none!important}
  html.js .stp span{color:var(--ink)!important}
  html.js .how li::before,html.js .how h3{color:var(--ink)!important}html.js .how p,html.js .how .tag{color:var(--ink-soft)!important}
  .cviz svg{transform:none!important}}
/* ── systems: a grid of small scenes that act out the work ── */
.sgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:var(--h2gap)}
.stile{display:flex;flex-direction:column;padding:12px 12px 20px;border-radius:var(--r-card);background:var(--wall-2);
  box-shadow:inset 0 0 0 1px rgba(27,32,28,.06),0 24px 40px -34px rgba(27,32,28,.45);outline:none}
html.js .stile.rv.in{transition:opacity .7s var(--ease),transform .5s var(--ease)}
@media(hover:hover){html.js .stile.rv.in:hover{transform:translateY(-4px)}}
.stile:focus-visible{box-shadow:0 0 0 2px var(--ochre)}
.sviz{border-radius:10px;background:#EFEDE5;box-shadow:inset 0 0 0 1px rgba(27,32,28,.05);overflow:hidden}
.sviz svg{display:block;width:100%;height:auto}
.sviz text{font-family:Archivo,sans-serif;letter-spacing:.01em}
.stile h3{margin:18px 6px 0;font-size:clamp(1.12rem,1.35vw,1.3rem);line-height:1.2;letter-spacing:-.012em;font-weight:400}
.swith{margin:10px 6px 0;font-size:13px;line-height:1.45;color:var(--ink-soft)}
.swith::before{content:"Works with ";color:var(--ochre);font-weight:500}
html.js .sviz .a{transition:opacity .45s var(--ease),transform .6s var(--ease),stroke-dashoffset .8s var(--ease-io)}
html.js .sviz .a.f,html.js .sviz .a.u,html.js .sviz .a.p{opacity:0}
html.js .sviz .a.u{transform:translateY(8px)}
html.js .sviz .a.p{transform:scale(.4);transform-box:fill-box;transform-origin:center}
html.js .sviz .a.g{transform:scaleX(0);transform-box:fill-box;transform-origin:0 50%}
html.js .sviz .a.gy{transform:scaleY(0);transform-box:fill-box;transform-origin:50% 100%}
html.js .sviz .a.d{stroke-dasharray:1;stroke-dashoffset:1}
html.js .sviz .a.on{opacity:1;transform:none;stroke-dashoffset:0}
html.js .sviz .a.x.on{opacity:0}
@media(max-width:1000px){.sgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){.sgrid{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){html.js .sviz .a{transition:none!important}}
/* ── hero, opening screen: headline on the left, handled work arriving on the right ── */
.hp1{flex-direction:row;align-items:center;justify-content:center;text-align:left;gap:clamp(32px,5vw,80px);padding:calc(62px + 40px) var(--gut) 56px}
.htxt{flex:1 1 0;min-width:0;max-width:640px}
.hp1 h1{max-width:13ch;text-wrap:balance;font-size:clamp(2.4rem,min(5.2vw,8.6vh),4.9rem)}
.hp1 .sub{max-width:48ch;margin-left:0}
.hp1 .hbtns{justify-content:flex-start}
.hfeed{flex:0 1 440px;min-width:0;border-radius:18px;background:rgba(233,231,222,.06);border:1px solid rgba(233,231,222,.12);
  box-shadow:0 40px 80px -50px rgba(0,0,0,.8),inset 0 1px 0 rgba(233,231,222,.08);padding:16px 16px 14px;background-color:rgba(27,32,28,.55)}
.hf-hd,.hf-ft{display:flex;align-items:center;justify-content:space-between;font-size:12px;color:rgba(233,231,222,.6);padding:2px 4px}
.hf-live{display:inline-flex;align-items:center;gap:8px;color:var(--wall);font-weight:500;letter-spacing:.02em}
.hf-live i{width:7px;height:7px;border-radius:50%;background:#6FBF8B;box-shadow:0 0 0 4px rgba(111,191,139,.16)}
.hf-s{font-size:11px;letter-spacing:.12em;text-transform:uppercase}
.hf-list{list-style:none;margin:12px 0;padding:0;display:grid;gap:8px}
.hf-i{display:grid;grid-template-columns:8px minmax(0,1fr) auto 78px;column-gap:12px;align-items:center;
  padding:12px 14px;border-radius:12px;background:rgba(233,231,222,.07);border:1px solid rgba(233,231,222,.08);
  transition:opacity .6s var(--ease),transform .7s var(--ease),background-color .5s var(--ease)}
.hf-i.new{opacity:0;transform:translateY(-14px) scale(.98)}
.hf-ic{width:8px;height:8px;border-radius:50%;background:var(--ochre);transition:background-color .4s var(--ease)}
.hf-i.ok .hf-ic{background:#6FBF8B}
.hf-t{min-width:0;display:grid;gap:2px}
.hf-t b{font-weight:500;font-size:14px;color:var(--wall);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hf-t small{font-size:12.5px;color:rgba(233,231,222,.6);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.hf-tag{font-size:11px;color:rgba(233,231,222,.55);border:1px solid rgba(233,231,222,.16);border-radius:999px;padding:3px 9px}
.hf-st{justify-self:end;white-space:nowrap;font-size:11px;font-weight:500;color:var(--ochre);transition:color .4s var(--ease)}
.hf-i.ok .hf-st{color:#8FD3A6}
.hf-i.ok .hf-st::before{content:"✓ "}
.hf-ft{border-top:1px solid rgba(233,231,222,.1);padding-top:12px}
.hf-ft b{font-family:Fraunces,serif;font-weight:300;font-size:1.9rem;line-height:1;color:var(--ochre);font-variant-numeric:tabular-nums}
.hnote{opacity:0}
@media(max-width:1000px){.hfeed{flex-basis:380px}}
@media(max-width:860px){
  .hp1{flex-direction:column;align-items:stretch;justify-content:center;gap:22px;padding:calc(10px + 62px + 26px) var(--gut) 60px}
  .hf-i{grid-template-columns:8px minmax(0,1fr) auto}
  .hp1 h1{font-size:clamp(2.2rem,9.4vw,3rem)}
  .hp1 .sub{font-size:15px}
  .hfeed{flex:none;padding:12px 12px 10px}
  .hf-list{margin:10px 0}.hf-i{padding:10px 12px}.hf-tag{display:none}.hf-ft b{font-size:1.5rem}}
@media(max-width:860px) and (max-height:760px){.hp1 .sub{display:none}}
@media(prefers-reduced-motion:reduce){.hp1{padding-top:0}.hnote{opacity:1}}
/* ── hero, round two: tools strip, drafting bar, recency, entrance ── */
.htools{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:clamp(26px,3.4vw,40px);max-width:560px}
.htools > span{font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:rgba(233,231,222,.5);margin-right:6px}
.htools i{font-style:normal;font-size:12.5px;color:rgba(233,231,222,.78);padding:5px 11px;border-radius:999px;border:1px solid rgba(233,231,222,.14);background:rgba(233,231,222,.04)}
.hf-i{position:relative;overflow:hidden}
.hf-tm{grid-column:4;justify-self:end;font-style:normal;font-size:11px;color:rgba(233,231,222,.4);margin-top:-2px}
.hf-st{grid-row:1}
.hf-i{grid-template-rows:auto auto;row-gap:2px}
.hf-ic{grid-row:1 / span 2}.hf-t{grid-row:1 / span 2}.hf-tag{grid-row:1 / span 2}
.hf-bar{position:absolute;left:0;bottom:0;height:2px;width:100%;background:var(--ochre);transform-origin:0 50%;transform:scaleX(0);opacity:.9}
.hf-i:not(.ok) .hf-bar{animation:hfbar 1.1s var(--ease-io) forwards}
.hf-i.ok .hf-bar{opacity:0;transform:scaleX(1);transition:opacity .5s var(--ease)}
@keyframes hfbar{to{transform:scaleX(1)}}
.hf-i:first-child{background:rgba(233,231,222,.11);border-color:rgba(233,231,222,.16)}
html.js:not(.hready) .htxt > *,html.js:not(.hready) .hfeed{opacity:0;transform:translateY(22px)}
.htxt > *,.hfeed{transition:opacity .9s var(--ease),transform 1s var(--ease)}
.htxt > :nth-child(2){transition-delay:.12s}.htxt > :nth-child(3){transition-delay:.22s}.htxt > :nth-child(4){transition-delay:.32s}.hfeed{transition-delay:.3s}
.hfeed::before{content:"";position:absolute;inset:-30% -20%;z-index:-1;pointer-events:none;
  background:radial-gradient(40% 40% at 60% 40%,rgba(43,76,111,.55),transparent 70%),radial-gradient(30% 30% at 30% 70%,rgba(233,231,222,.07),transparent 70%)}
.hfeed{position:relative;isolation:isolate}
@media(max-width:860px){.htools{display:none}.hf-tm{display:none}}
@media(min-width:861px) and (max-height:780px){.htools{display:none}}
@media(prefers-reduced-motion:reduce){html.js .htxt > *,html.js .hfeed{opacity:1!important;transform:none!important}.hf-bar{display:none}}
/* ── pricing ── */
.prices{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-top:var(--h2gap)}
.price{display:flex;flex-direction:column;padding:22px 22px 24px;border-radius:var(--r-card);background:var(--wall-2);
  box-shadow:inset 0 0 0 1px rgba(27,32,28,.06),0 24px 40px -34px rgba(27,32,28,.45)}
.price h3{font-family:Archivo,sans-serif;font-size:12px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft);line-height:1.3}
.price .pr{display:flex;align-items:baseline;gap:8px;margin-top:18px}
.price .pr b{font-family:Fraunces,serif;font-weight:300;font-size:clamp(2.1rem,3vw,2.7rem);line-height:1;letter-spacing:-.02em;color:var(--ink)}
.price .pr small{font-size:13px;color:var(--ink-soft)}
.price .pr small:first-child{order:-1}
.price > p:last-child{margin-top:16px;font-size:14.5px;line-height:1.5;color:var(--ink-soft)}
.price.free{background:var(--ink);color:var(--wall)}
.price.free h3,.price.free > p:last-child{color:rgba(233,231,222,.7)}
.price.free .pr b{color:var(--ochre)}
@media(max-width:1000px){.prices{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.prices{grid-template-columns:1fr}}
/* ── hero tools: one moving line ── */
.htools{display:flex;align-items:center;gap:14px;flex-wrap:nowrap;max-width:600px;overflow:hidden}
.htools > span{flex:none}
.hmq{flex:1;min-width:0;overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 88%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 88%,transparent)}
.htrack{display:flex;gap:8px;width:max-content;animation:hmq 60s linear infinite}
.htrack i{flex:none}
@media(hover:hover){.htools:hover .htrack{animation-play-state:paused}}
@keyframes hmq{to{transform:translateX(-50%)}}
@media(min-width:861px) and (max-height:780px){.htools{display:flex}}
@media(max-width:860px){.htools{display:none}}
@media(max-width:860px) and (max-height:760px){.htools{display:none}}
@media(prefers-reduced-motion:reduce){.htrack{animation:none}.hmq{-webkit-mask-image:none;mask-image:none}.htrack{flex-wrap:wrap;width:auto}}
/* ── system cards open into a larger view ── */
.stile{cursor:pointer;position:relative}
.smore{position:absolute;right:22px;bottom:20px;width:28px;height:28px;border-radius:50%;display:grid;place-items:center;font-size:18px;line-height:1;
  color:var(--ink);border:1px solid rgba(27,32,28,.18);transition:background-color .25s var(--ease),color .25s var(--ease),transform .4s var(--ease)}
.stile h3,.swith{padding-right:34px}
@media(hover:hover){.stile:hover .smore{background:var(--ink);color:var(--wall);transform:rotate(90deg)}}
.stile.sx-src{visibility:hidden}
html.sxlock,html.sxlock body{overflow:hidden}
.sx{position:fixed;inset:0;z-index:200;display:grid;place-items:center;padding:clamp(12px,3vw,32px)}
.sx[hidden]{display:none}
.sx-bg{position:absolute;inset:0;background:rgba(20,24,21,.42);-webkit-backdrop-filter:blur(14px) saturate(1.1);backdrop-filter:blur(14px) saturate(1.1);opacity:0;transition:opacity .45s var(--ease)}
.sx.open .sx-bg{opacity:1}
.sx-card{position:relative;width:min(780px,100%);max-height:calc(100vh - 2 * clamp(12px,3vw,32px));overflow:auto;overscroll-behavior:contain;border-radius:22px;
  background:var(--wall-2);transform-origin:0 0;box-shadow:0 70px 140px -50px rgba(0,0,0,.55),inset 0 0 0 1px rgba(27,32,28,.06);padding:14px 14px 28px}
.sx-body > *{opacity:0;transform:translateY(10px);transition:opacity .35s var(--ease),transform .5s var(--ease)}
.sx.in .sx-body > *{opacity:1;transform:none}
.sx.in .sx-body > :nth-child(2){transition-delay:.06s}.sx.in .sx-body > :nth-child(3){transition-delay:.12s}
.sx-viz .sviz{border-radius:14px}
.sx-x{position:absolute;top:22px;right:22px;z-index:2;width:38px;height:38px;border-radius:50%;border:0;background:rgba(27,32,28,.78);color:var(--wall);
  font-size:22px;line-height:1;cursor:pointer;transition:background-color .2s var(--ease),transform .3s var(--ease)}
.sx-x:hover{background:var(--ink);transform:rotate(90deg)}
.sx-x:focus-visible{outline:2px solid var(--ochre);outline-offset:3px}
.sx-body h3{margin:24px 12px 0;font-size:clamp(1.6rem,3vw,2.3rem);line-height:1.1;letter-spacing:-.02em;font-weight:300}
.sd-txt{margin:14px 12px 0;font-size:clamp(16px,1.3vw,18px);line-height:1.55;max-width:58ch}
.sd-lab{margin:22px 12px 0;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft)}
.sd-chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 12px 0}
.sd-chips i{font-style:normal;font-size:13.5px;padding:6px 12px;border-radius:999px;background:var(--wall);border:1px solid rgba(27,32,28,.1)}
.sd-row{display:flex;flex-wrap:wrap;align-items:flex-end;justify-content:space-between;gap:18px;margin:26px 12px 0;padding-top:20px;border-top:1px solid var(--sand)}
.sd-price{display:grid;gap:4px}.sd-price span{font-size:12px;color:var(--ink-soft)}
.sd-price b{font-family:Fraunces,serif;font-weight:300;font-size:2rem;line-height:1}
.sd-cta{display:flex;flex-wrap:wrap;align-items:center;gap:18px}
/* ── hero: more depth and an approval moment ── */
.hero-card::after{content:"";position:absolute;width:70vmax;height:70vmax;left:45%;top:-30%;pointer-events:none;border-radius:50%;
  background:radial-gradient(closest-side,rgba(43,76,111,.28),transparent);animation:hdrift 26s ease-in-out infinite alternate}
@keyframes hdrift{to{transform:translate(-18vmax,22vmax) scale(1.15)}}
.hp{z-index:1}
.htoast{position:absolute;left:-46px;top:-26px;z-index:3;display:grid;grid-template-columns:auto auto;align-items:center;column-gap:16px;row-gap:2px;
  padding:12px 14px 12px 16px;border-radius:14px;background:#F2F0E9;color:var(--ink);box-shadow:0 28px 50px -24px rgba(0,0,0,.65);
  opacity:0;transform:translateY(12px) scale(.96);transition:opacity .45s var(--ease),transform .6s var(--ease);pointer-events:none}
.htoast.show{opacity:1;transform:none}
.ht-k{grid-column:1;font-size:10.5px;font-weight:500;letter-spacing:.12em;text-transform:uppercase;color:var(--ochre)}
.htoast b{grid-column:1;font-weight:500;font-size:13.5px;white-space:nowrap}
.ht-b{grid-column:2;grid-row:1 / span 2;font-size:12.5px;font-weight:500;padding:7px 13px;border-radius:999px;background:var(--ink);color:var(--wall);transition:background-color .35s var(--ease)}
.htoast.ok .ht-b{background:#3E8E5E}
.htoast.ok .ht-b::before{content:"✓ "}
@media(max-width:1100px){.htoast{left:auto;right:-8px;top:-30px}}
@media(max-width:860px){.htoast{display:none}}
@media(prefers-reduced-motion:reduce){.hero-card::after{animation:none}.htoast{display:none}.sx-body > *{opacity:1;transform:none}}
/* ── connections open too ── */
.team li.cn{position:relative;cursor:pointer;padding-right:44px}
.team li.cn .smore{right:16px;bottom:16px;width:26px;height:26px;font-size:16px}
@media(hover:hover){.team li.cn:hover .smore{background:var(--ink);color:var(--wall);transform:rotate(90deg)}.team li.cn:hover b{color:var(--door)}}
.team li.cn:focus-visible{outline:2px solid var(--ochre);outline-offset:2px}
.team li.cn.sx-src{visibility:hidden}
.sd-steps{list-style:none;counter-reset:st;display:grid;gap:10px;margin:12px 12px 0;padding:0}
.sd-steps li{counter-increment:st;display:grid;grid-template-columns:28px 1fr;gap:10px;font-size:15.5px;line-height:1.5}
.sd-steps li::before{content:counter(st);width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:var(--ink);color:var(--wall);font-size:12px;font-weight:500}
/* ── hero headline: lines rise into place on load ── */
html.js:not(.hready) .hp1 h1{clip-path:inset(0 0 100% 0);transform:translateY(30px)}
.hp1 h1{transition:clip-path 1.1s cubic-bezier(.2,.8,.2,1),transform 1.1s cubic-bezier(.2,.8,.2,1),opacity .9s var(--ease)}
@media(prefers-reduced-motion:reduce){html.js .hp1 h1{clip-path:none!important;transform:none!important}}
/* ── enquiry form dialog ── */
.fx{position:fixed;inset:0;z-index:210;display:grid;place-items:center;padding:clamp(12px,3vw,32px)}
.fx[hidden]{display:none}
.fx-bg{position:absolute;inset:0;background:rgba(20,24,21,.45);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);opacity:0;transition:opacity .35s var(--ease)}
.fx-card{position:relative;width:min(680px,100%);max-height:calc(100vh - 2 * clamp(12px,3vw,32px));overflow:auto;overscroll-behavior:contain;border-radius:22px;
  background:#F3F1EA;color:var(--ink);padding:clamp(24px,4vw,44px);box-shadow:0 70px 140px -50px rgba(0,0,0,.55);
  opacity:0;transform:translateY(24px) scale(.97);transition:opacity .4s var(--ease),transform .55s cubic-bezier(.2,.9,.2,1)}
.fx.open .fx-bg{opacity:1}.fx.open .fx-card{opacity:1;transform:none}
.fx-card h2{font-size:clamp(1.9rem,3.6vw,2.6rem);line-height:1.06;letter-spacing:-.02em;font-weight:300;max-width:20ch}
.fx-card h2::before{content:none!important}
.fx-sub{margin-top:12px;color:var(--ink-soft);font-size:15.5px;max-width:52ch}
.fx-card label{display:grid;gap:7px;margin-top:18px;font-size:14px;font-weight:500}
.fx-card label small{font-weight:400;color:var(--ink-soft)}
.fx-row{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.fx-card input:not([type=checkbox]),.fx-card textarea,.fx-card select{font:inherit;font-weight:400;font-size:16px;width:100%;padding:12px 14px;border-radius:12px;
  border:1px solid rgba(27,32,28,.16);background:#fff;color:var(--ink);transition:border-color .2s var(--ease),box-shadow .2s var(--ease)}
.fx-card input:focus,.fx-card textarea:focus,.fx-card select:focus{outline:none;border-color:var(--ink);box-shadow:0 0 0 3px rgba(43,76,111,.15)}
.fx-card fieldset{border:0;margin:18px 0 0;padding:0}.fx-card legend{font-size:14px;font-weight:500;margin-bottom:9px}
.fx-chips{display:flex;flex-wrap:wrap;gap:8px}
.fx-chips label{margin:0;display:inline-block;cursor:pointer}
.fx-chips input{position:absolute;opacity:0;pointer-events:none}
.fx-chips span{display:inline-block;padding:9px 14px;border-radius:999px;border:1px solid rgba(27,32,28,.18);background:#fff;font-weight:400;font-size:14px;transition:background-color .2s var(--ease),color .2s var(--ease)}
.fx-chips input:checked + span{background:var(--ink);color:var(--wall);border-color:var(--ink)}
.fx-chips input:focus-visible + span{outline:2px solid var(--ochre);outline-offset:2px}
.fx-foot{display:flex;align-items:center;justify-content:space-between;gap:16px;margin-top:26px;padding-top:20px;border-top:1px solid var(--sand)}
.fx-msg{font-size:14px;color:var(--door);margin:0}
@media(max-width:560px){.fx-row{grid-template-columns:1fr;gap:0}}
@media(prefers-reduced-motion:reduce){.fx-card,.fx-bg{transition:none}}
/* ── case pages ── */
.wk-hero{padding:calc(var(--inset) + 16px + 62px + clamp(48px,8vh,96px)) 0 clamp(36px,6vh,64px)}
.wk-hero .crumb{margin-bottom:clamp(22px,3vh,32px)}
.wk-h1{font-size:clamp(2.5rem,5.6vw,5.1rem);line-height:1.02;letter-spacing:-.025em;font-weight:300;max-width:16ch;text-wrap:balance}
.wk-lead{margin-top:clamp(22px,3vh,32px);max-width:58ch;font-size:clamp(17px,1.4vw,20px);line-height:1.55;color:var(--ink-soft)}
.wk-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.wk-chips span{font-size:14px;padding:7px 14px;border-radius:999px;border:1px solid rgba(27,32,28,.16);background:#F7F5EF}
.wk-viz{margin:0 var(--inset);border-radius:var(--r-panel);overflow:hidden;background:linear-gradient(160deg,#E6E3D9,var(--wall-2) 60%)}
.wk-viz .cviz{max-width:1100px;margin:0 auto;aspect-ratio:16 / 7.2;box-shadow:none;background:none;border-radius:0}
.wk-viz .cviz svg{height:100%;width:auto;margin:0 auto}
.wk-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-bottom:1px solid var(--sand)}
.wk-stats div{padding:clamp(28px,4vw,48px) clamp(16px,2.4vw,32px) clamp(28px,4vw,44px) 0}
.wk-stats div + div{border-left:1px solid var(--sand);padding-left:clamp(16px,2.4vw,32px)}
.wk-stats b{display:block;font-family:Fraunces,serif;font-weight:300;font-size:clamp(2.2rem,4.4vw,4rem);line-height:1;letter-spacing:-.025em}
.wk-stats span{display:block;margin-top:14px;font-size:14.5px;color:var(--ink-soft);max-width:30ch}
.wk-body{display:grid;grid-template-columns:minmax(0,.38fr) minmax(0,1fr);gap:clamp(32px,7vw,110px);padding:clamp(56px,9vh,110px) 0}
.wk-side{position:sticky;top:110px;align-self:start}
.wk-side dl{margin:0}
.wk-side dt{font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft);padding-top:16px}
.wk-side dd{margin:6px 0 0;padding-bottom:16px;border-bottom:1px solid var(--sand);font-size:15.5px}
.wk-side .btn{margin-top:26px}
.wk-sec + .wk-sec{margin-top:clamp(56px,9vh,104px)}
.wk-sec h2{font-size:var(--t-h2);line-height:1.04;letter-spacing:-.02em;font-weight:300;max-width:20ch}
.wk-sec h2::before{content:none!important}
.wk-sec p:not(.lab){margin-top:18px;max-width:62ch;font-size:clamp(16.5px,1.2vw,18px);line-height:1.6;color:var(--ink-soft)}
.wk-steps{list-style:none;margin:clamp(24px,4vh,36px) 0 0;padding:0;border-top:1px solid var(--sand)}
.wk-steps li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:0 20px;padding:22px 0;border-bottom:1px solid var(--sand)}
.wk-steps li > span{font-size:12px;font-weight:500;letter-spacing:.1em;color:var(--ink-soft);padding-top:6px}
.wk-steps h3{font-size:var(--t-h3s);font-weight:300;letter-spacing:-.015em;line-height:1.15}
.wk-steps li p{grid-column:2;margin-top:8px!important}
.wk-pull{margin-top:clamp(28px,4vh,40px);padding-left:20px;border-left:2px solid var(--ochre);font-size:clamp(17px,1.4vw,20px);color:var(--ink)!important}
.wk-more .bgrid{margin-top:var(--h2gap)}
.wk-more .bcard .cviz{aspect-ratio:595 / 476;margin-bottom:16px;box-shadow:none}
@media(max-width:860px){.wk-body{grid-template-columns:1fr}.wk-side{position:static}.wk-stats{grid-template-columns:1fr}.wk-stats div + div{border-left:0;border-top:1px solid var(--sand);padding-left:0}
  .wk-viz .cviz{aspect-ratio:595 / 476}.wk-viz .cviz svg{width:100%;height:auto}}
/* ── hero strands ── */
.rope{position:absolute;inset:0;width:100%;height:100%;display:block;pointer-events:none;transition:opacity .2s linear}
.rshade{position:absolute;inset:0;pointer-events:none;background:radial-gradient(55% 60% at 24% 50%,rgba(27,32,28,.82),rgba(27,32,28,0) 75%)}
.hero-card::after{display:none}
.hweek{z-index:1}
@media(max-width:860px){.rshade{background:linear-gradient(0deg,rgba(27,32,28,.88) 0%,rgba(27,32,28,.55) 55%,rgba(27,32,28,.25) 100%)}}
@media(prefers-reduced-motion:reduce){.rope{opacity:.7}}
/* ── navigation with menus ── */
.nav nav{gap:2px;align-items:center}
.nav .mt{font:inherit;font-size:14px;color:var(--ink-soft);background:none;border:0;padding:8px 12px;border-radius:999px;cursor:pointer;display:inline-flex;align-items:center;gap:7px;transition:background-color .2s var(--ease),color .2s var(--ease)}
.nav .mt i{width:6px;height:6px;border-right:1.5px solid currentColor;border-bottom:1.5px solid currentColor;transform:translateY(-2px) rotate(45deg);transition:transform .3s var(--ease)}
.nav .mt[aria-expanded=true]{background:rgba(27,32,28,.08);color:var(--ink)}
.nav .mt[aria-expanded=true] i{transform:translateY(1px) rotate(-135deg)}
.nav .mt.on{color:var(--ink)}
.nav.mopen{background:rgba(247,245,239,.97)}
.burger{display:none;width:42px;height:42px;border-radius:50%;border:1px solid rgba(27,32,28,.16);background:none;cursor:pointer;position:relative;margin-left:8px}
.burger span{position:absolute;left:13px;right:13px;height:1.5px;background:var(--ink);transition:transform .3s var(--ease)}
.burger span:first-child{top:17px}.burger span:last-child{top:23px}
.burger[aria-expanded=true] span:first-child{transform:translateY(3px) rotate(45deg)}.burger[aria-expanded=true] span:last-child{transform:translateY(-3px) rotate(-45deg)}
.mm{position:fixed;z-index:49;top:calc(var(--inset) + 16px + 62px + 8px);left:50%;width:min(var(--wrap),100% - 2 * var(--gut));max-height:calc(100vh - var(--inset) - 16px - 62px - 24px);overflow:auto;overscroll-behavior:contain;
  border-radius:24px;background:#F7F5EF;color:var(--ink);padding:clamp(18px,2.4vw,32px);box-shadow:0 50px 100px -40px rgba(0,0,0,.45),inset 0 0 0 1px rgba(27,32,28,.08);
  opacity:0;transform:translate(-50%,-8px);transition:opacity .25s var(--ease),transform .4s var(--ease)}
.mm[hidden]{display:none}.mm.open{opacity:1;transform:translate(-50%,0)}
.mp{display:none}.mp.on{display:grid;animation:mpin .35s var(--ease)}
@keyframes mpin{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.mm a{color:inherit;text-decoration:none}
.mm h3{font-weight:300;letter-spacing:-.015em;line-height:1.15}
.mlab{font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft);margin:18px 0 8px;display:flex;justify-content:space-between}
.mlab a{border-bottom:1px solid currentColor;letter-spacing:.14em}
.mlist{list-style:none;margin:0;padding:0;display:grid;gap:2px}
.mlist a{display:block;padding:7px 0;font-size:14.5px;transition:color .2s var(--ease)}
.mlist a:hover{color:var(--door)}
.mp-svc{grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.mcard{padding:22px;border-radius:16px;background:var(--wall-2)}
.mcard h3{font-size:1.6rem}.mcard p{margin:8px 0 16px;font-size:14px;color:var(--ink-soft)}
.mp-work{grid-template-columns:minmax(0,.8fr) minmax(0,1.4fr);gap:32px}
.mwl{list-style:none;margin:0;padding:0}
.mwl a{display:grid;gap:2px;padding:10px 0;border-bottom:1px solid var(--sand)}
.mwl b{font-weight:400;font-family:Fraunces,serif;font-size:1.12rem;letter-spacing:-.01em}.mwl span{font-size:13px;color:var(--ink-soft)}
.mwl a:hover b{color:var(--door)}
.mwc{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.mwork{position:relative;display:block}
.mwork .cviz{aspect-ratio:595 / 400;border-radius:14px;box-shadow:none}
html.js .mm .cviz .d,html.js .wk-viz .cviz .d,html.js .wk-more .cviz .d{opacity:1;transform:none}html.js .mm .cviz .draw,html.js .wk-viz .cviz .draw,html.js .wk-more .cviz .draw{stroke-dashoffset:0}
.mstat{position:absolute;left:14px;bottom:44px;display:grid;padding:10px 12px;border-radius:10px;background:rgba(27,32,28,.82);color:var(--wall)}
.mstat b{font-family:Fraunces,serif;font-weight:300;font-size:1.6rem;line-height:1}.mstat small{font-size:10.5px;letter-spacing:.08em;text-transform:uppercase;opacity:.8;max-width:24ch}
.mkind{display:block;margin-top:10px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--ink-soft)}
.mp-ap{grid-template-columns:1fr}
.msteps{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.mstep{position:relative;display:block;padding:20px 20px 56px;border-radius:16px;background:var(--wall-2);transition:background-color .25s var(--ease)}
.mstep:hover{background:#D6D2C5}
.mstep small{font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft)}
.mstep h3{font-size:1.45rem;margin-top:8px}.mstep p{margin-top:6px;font-size:13.5px;color:var(--ink-soft)}
.mstep i,.mfeat i{position:absolute;right:16px;bottom:16px;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:#fff;font-style:normal;font-size:14px}
.mfoot{display:flex;justify-content:flex-end;gap:28px;margin-top:18px;padding-top:16px;border-top:1px solid var(--sand);font-size:14.5px;font-weight:500}
.mp-res{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:32px}
.mres{list-style:none;margin:0;padding:0}
.mres a{display:grid;gap:3px;padding:12px 0}.mres b{font-weight:500;font-size:16px}.mres span{font-size:13.5px;color:var(--ink-soft)}
.mres a:hover b{color:var(--door)}
.mfeat{position:relative;display:block}.mfeat .sviz{border-radius:14px;margin-bottom:12px}
.mfeat small{font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ochre)}
.mfeat h3{font-size:1.3rem;margin-top:6px;padding-right:44px}.mfeat p{font-size:13.5px;color:var(--ink-soft);margin-top:4px;padding-right:44px}
.mp-mob{grid-template-columns:1fr;gap:0}
.mp-mob a:not(.btn){display:block;padding:14px 2px;border-bottom:1px solid var(--sand);font-family:Fraunces,serif;font-size:1.5rem;font-weight:300}
.mp-mob .btn{margin-top:20px;justify-self:start}
@media(max-width:860px){.burger{display:inline-block}.nav > .btn.sm{display:none}.mm{top:calc(var(--inset) + 10px + 62px + 8px)}}
@media(prefers-reduced-motion:reduce){.mm,.mp.on{transition:none;animation:none}}
/* ── overlap ── */
.ov{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(32px,6vw,96px);align-items:center;margin-top:var(--h2gap)}
.ov-viz{position:relative;aspect-ratio:1 / .95}
.ov-viz canvas{position:absolute;inset:0;width:100%;height:100%}
.ov-l{position:absolute;font-size:11px;font-weight:500;letter-spacing:.16em;text-transform:uppercase;color:var(--ink-soft);transition:color .4s var(--ease)}
.ov-l.on{color:var(--ink)}
.l0{left:16%;top:16%}.l1{right:16%;top:16%}.l2{left:50%;bottom:6%;transform:translateX(-50%)}
.ov-pill{position:absolute;left:50%;top:47%;transform:translate(-50%,-50%);padding:9px 16px;border-radius:999px;background:var(--ink);color:#E8B07A;font-size:14px;font-weight:500;white-space:nowrap}
.ov-list{list-style:none;margin:0;padding:0;border-top:1px solid var(--sand)}
.ov-list li{padding:clamp(22px,3.4vh,34px) 0;border-bottom:1px solid var(--sand);opacity:.35;transition:opacity .5s var(--ease)}
.ov-list li.on,.ov-list li.ov-end{opacity:1}
.ov-list h3{font-size:clamp(1.5rem,2.4vw,2.2rem);font-weight:300;letter-spacing:-.02em;line-height:1.1}
.ov-list p{margin-top:10px;font-size:clamp(15.5px,1.15vw,17px);color:var(--ink-soft);max-width:52ch}
.ov-list .ov-end{border-bottom:0}.ov-list .ov-end p{color:var(--ink)}
@media(max-width:860px){.ov{grid-template-columns:1fr}.ov-list li{opacity:1}}
/* ── commitments: a dark numbered grid ── */
#commitments .rules{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid rgba(233,231,222,.14);counter-reset:cm;margin-top:var(--h2gap)}
#commitments .rules div{counter-increment:cm;padding:clamp(28px,4vw,44px) clamp(18px,2.6vw,36px) clamp(30px,4vw,48px) 0;border-bottom:1px solid rgba(233,231,222,.14);border-top:0}
#commitments .rules div:not(:nth-child(3n+1)){padding-left:clamp(18px,2.6vw,36px);border-left:1px solid rgba(233,231,222,.14)}
#commitments .rules div::before{content:counter(cm,decimal-leading-zero);display:block;margin-bottom:18px;font-size:12px;font-weight:500;letter-spacing:.12em;color:rgba(233,231,222,.55)}
#commitments .rules div::after{display:none}
#commitments .rules h3{color:var(--wall);font-size:clamp(1.4rem,2.1vw,1.9rem)}
#commitments .rules p{color:rgba(233,231,222,.66);margin-top:12px;font-size:15.5px}
@media(max-width:860px){#commitments .rules{grid-template-columns:1fr}#commitments .rules div:not(:nth-child(3n+1)){padding-left:0;border-left:0}}
/* the week story is told by the threads themselves: loose and ochre before, tied and calm after */
.hweek{display:none!important}
/* ── hero: shorter scroll, no counters ── */
.hero-track{height:250vh}
@media(max-width:860px){.hero-track{height:220vh}}
.hcount,.hf-ft{display:none!important}
.hafter b{font-size:clamp(2.8rem,6.4vw,5.4rem);line-height:1.04;letter-spacing:-.02em;color:var(--wall)}
.hafter span{margin-top:14px;max-width:44ch}
@media(prefers-reduced-motion:reduce){.hero-track{height:auto!important}}
/* smoothness: the floating bar is solid instead of blurred, and the moving layers get their own compositor layer */
.nav{-webkit-backdrop-filter:none!important;backdrop-filter:none!important;background:rgba(236,234,226,.94)}
.rope{will-change:contents;transform:translateZ(0)}
.hp{will-change:opacity,transform}
/* ── tools, inside the systems section, in the same card style ── */
.tools{margin-top:clamp(72px,10vw,140px);padding-top:clamp(40px,5vw,64px);border-top:1px solid var(--sand)}
.tools .th2{font-size:var(--t-h2);line-height:1.04;letter-spacing:-.02em;font-weight:300;max-width:22ch;text-wrap:balance}
.tgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:var(--h2gap)}
.tcard{display:flex;flex-direction:column;padding:24px 24px 22px;border-radius:var(--r-card);background:var(--wall-2);
  box-shadow:inset 0 0 0 1px rgba(27,32,28,.06),0 24px 40px -34px rgba(27,32,28,.45);transition:transform .4s var(--ease)}
@media(hover:hover){.tcard:hover{transform:translateY(-4px)}}
.tst{display:flex;align-items:center;gap:8px;font-size:12.5px;color:var(--ink-soft)}
.tst i{width:7px;height:7px;border-radius:50%;background:#3E8E5E;box-shadow:0 0 0 4px rgba(62,142,94,.14)}
.tcard h3{margin-top:16px;font-size:clamp(1.25rem,1.7vw,1.6rem);line-height:1.15;letter-spacing:-.015em;font-weight:400}
.ttx{margin-top:10px;font-size:15px;line-height:1.55;color:var(--ink-soft);max-width:52ch}
.tcard .tl{margin-top:auto;padding-top:18px;align-self:flex-start;font-size:14.5px;font-weight:500;color:var(--ink);text-decoration:none}
.tcard .tl span{display:inline-block;transition:transform .3s var(--ease)}
@media(hover:hover){.tcard:hover .tl span{transform:translate(2px,-2px)}}
@media(max-width:700px){.tgrid{grid-template-columns:1fr}}
/* ══ mesh backgrounds and calmer, cleaner cards ══ */
.mesh{position:absolute;inset:0;width:100%;height:100%;display:block;z-index:0;pointer-events:none}
section[data-mesh]{position:relative;overflow:hidden;isolation:isolate}
section[data-mesh] > .wrap{position:relative;z-index:1}
.hero-card{isolation:isolate}
.hero-card > :not(.mesh){position:absolute;z-index:1}
.hero-card > .hp{z-index:2}
.hero-card,section.panel,.close{background-image:none}
.hfeed::before{display:none}
/* cards: one quiet surface, a hairline edge, no lift, no glow */
.stile,.tcard,.price,.bcard,.mstep,.mcard,.cviz,.ov-viz{box-shadow:none!important}
.stile,.tcard,.price:not(.free),.bcard,.mstep,.mcard{background:#E3E0D6;border:1px solid rgba(27,32,28,.09);border-radius:14px;
  transition:border-color .25s var(--ease),background-color .25s var(--ease)!important;transform:none!important}
@media(hover:hover){.stile:hover,.tcard:hover,.price:hover,.bcard:hover,.mstep:hover{border-color:rgba(27,32,28,.28);background:#E6E3DA}
  html.js .stile.rv.in:hover,.tcard:hover,.bcard:hover{transform:none!important}
  .stile:hover .smore{transform:none;background:var(--ink);color:var(--wall)}}
.price.free{border-radius:14px}
.sviz{background:#EDEBE3;border-radius:9px;box-shadow:none}
.stile{padding:10px 10px 20px}
.stile h3,.tcard h3{font-weight:400;letter-spacing:-.01em}
.swith,.tst{font-size:13px}
.smore{border-color:rgba(27,32,28,.14)}
.cviz{background:#E3E0D6;border:1px solid rgba(27,32,28,.08)}
/* hero tools: a still, short list instead of a running ticker */
.htrack{animation:none!important;flex-wrap:wrap;width:auto}
.htrack i:nth-child(n+8){display:none}
.hmq{-webkit-mask-image:none;mask-image:none}
.hfeed{background-color:rgba(20,26,24,.55);border-color:rgba(233,231,222,.1)}
@media(prefers-reduced-motion:reduce){.mesh{opacity:1}}
/* ── the studio block ── */
.studio{background:#F3F1EA}
.studio h2{max-width:20ch}
.ststeps{list-style:none;margin:var(--h2gap) 0 0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--sand)}
.ststeps li{padding:26px 28px 6px 0}
.ststeps li + li{padding-left:28px;border-left:1px solid var(--sand)}
.ststeps b{display:block;font-family:Fraunces,serif;font-weight:300;font-size:clamp(1.5rem,2.2vw,2rem);letter-spacing:-.015em}
.ststeps p{margin-top:10px;font-size:15.5px;line-height:1.55;color:var(--ink-soft);max-width:36ch}

/* ══ phones: shorter, calmer, swipeable ══ */
@media(max-width:760px){
  :root{--sec:clamp(64px,16vw,88px);--h2gap:28px}
  section:not(.close) > .wrap > h2,.tools .th2,.close h2{font-size:clamp(1.85rem,8.4vw,2.3rem);line-height:1.08}
  .intro-l{font-size:16px}
  /* hero: one screen, no pinned scroll story */
  .hero-track{height:auto!important}
  .hero-stage{position:relative!important;top:auto;height:auto!important}
  .hero-card{position:relative!important;inset:auto!important;margin:var(--inset);min-height:0;padding:calc(10px + 62px + 30px) 0 34px}
  .hero-card > .hp1{position:relative!important;inset:auto!important;opacity:1!important;transform:none!important;pointer-events:auto!important;padding:0 var(--gut)}
  .hp2,.hp4,.hnote,.hscroll,.hcount,.htoast{display:none!important}
  .hp1 h1{font-size:clamp(2.2rem,10vw,2.8rem)}
  .hp1 .sub{font-size:15.5px}
  .hfeed{margin-top:8px}
  /* statement: smaller, fully readable */
  .stmt{padding:64px 0}
  .stp{font-size:1.45rem;line-height:1.3}
  .stp span{color:var(--ink)!important}
  /* overlap: a smaller picture */
  .ov-viz{display:none}
  .ov{margin-top:var(--h2gap)}
  .ov-list li{padding:18px 0}
  /* long lists become a row you swipe through */
  .sgrid,#connections .team,.prices,.tgrid,#crew{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:12px;
    margin-left:calc(-1 * var(--gut));margin-right:calc(-1 * var(--gut));padding:2px var(--gut) 14px;scroll-padding:0 var(--gut);scrollbar-width:none;-webkit-overflow-scrolling:touch}
  .sgrid::-webkit-scrollbar,#connections .team::-webkit-scrollbar,.prices::-webkit-scrollbar,.tgrid::-webkit-scrollbar,#crew::-webkit-scrollbar{display:none}
  .sgrid > *,#connections .team > li,.prices > *,.tgrid > *{flex:0 0 84%;scroll-snap-align:start;min-width:0}
  #crew > li{flex:0 0 62%;scroll-snap-align:start}
  .sgrid > *,#connections .team > li,.prices > *,.tgrid > *,#crew > li{opacity:1!important;transform:none!important}
  .swipe{display:flex!important}
  /* work: smaller pictures, tighter rows */
  .case + .case{margin-top:56px}
  .case .cviz{aspect-ratio:16 / 10}
  .case .cviz svg{height:100%;width:auto;margin:0 auto}
  .sublab{margin:56px 0 20px}
  /* services: compact cards */
  .offer .svc .c-max{padding:22px}
  html.js .offer > .svc .card .c-max h3,.offer .svc .c-max h3{font-size:1.6rem}
  /* process, studio, commitments */
  .how li{padding:16px 0}
  .ststeps{grid-template-columns:1fr}
  .ststeps li,.ststeps li + li{padding:18px 0 4px;border-left:0}
  .ststeps li + li{border-top:1px solid var(--sand)}
  #commitments .rules div{padding:22px 0}
  .tools{margin-top:56px;padding-top:32px}
  /* readable small text and tappable links */
  .swith,.tst,.c-min .idx,.mlab,.lab{font-size:12px}
  .acch{min-height:40px}
  .tl{display:inline-block;padding:6px 0 2px}
}
.swipe{display:none;align-items:center;gap:8px;margin-top:6px;font-size:12px;color:var(--ink-soft);letter-spacing:.04em}
.swipe::after{content:"\\2192"}
section.panel .swipe{color:rgba(233,231,222,.6)}
/* ── no dash bullets anywhere: plain lists separated by hairlines ── */
.ex li::before,.lp .pts li::before,.bshort li::before{content:none!important;display:none!important}
.ex li,.lp .pts li,.bshort li{padding-left:0!important}
.ex{gap:0!important}
.ex li{padding:9px 0!important;border-top:1px solid rgba(233,231,222,.12)}
.lp .pts{gap:0!important}.lp .pts li{padding:12px 0!important;border-top:1px solid var(--sand)}
.bshort ul{gap:0!important}.bshort li{padding:10px 0!important;border-top:1px solid rgba(27,32,28,.1)}
.bshort li:first-child,.lp .pts li:first-child{border-top:0}
/* ── quieter type: small capitals only on section labels ── */
.how .tag,.c-min .idx{display:none!important}
.htools > span{display:none}
.ctext .meta,.chd .meta,.pl,.card .pl,.price h3,.mlab,.sd-lab,.bcard small,.mfeat small,.mstep small,.mkind,.hf-s,.tst,.mstat small,.wk-side dt,.crumb,.ov-l{
  text-transform:none!important;letter-spacing:0!important;font-size:13.5px!important;font-weight:500}
.bcard small,.mfeat small{color:var(--ochre)}
.hf-s{font-size:12px!important;opacity:.7}
#connections .team li > svg,#connections .team li .ic{display:none!important}
#connections .team li{padding-top:18px}
/* ══ hero, conversion version: one screen, no scroll story, one clear offer ══ */
.hero-track{height:auto!important}
.hero-stage{position:relative!important;top:auto;height:auto!important}
.hero-card{position:relative!important;inset:auto!important;margin:var(--inset);height:calc(100vh - 2 * var(--inset));min-height:660px;max-height:980px}
.hp2,.hp4,.hnote,.hscroll,.hcount,.hweek{display:none!important}
.hero-card > .hp1{opacity:1!important;transform:none!important;pointer-events:auto!important}
.heyebrow{font-size:13.5px;font-weight:500;color:rgba(233,231,222,.62);margin-bottom:22px;letter-spacing:.01em}
.hp1 h1{max-width:12ch;font-size:clamp(2.6rem,min(5.6vw,9vh),5.4rem)}
.hp1 .sub{max-width:50ch}
.hproof{margin-top:clamp(26px,3.4vw,40px);max-width:52ch;font-size:13.5px;line-height:1.55;color:rgba(233,231,222,.62);
  padding-top:18px;border-top:1px solid rgba(233,231,222,.14)}
.hproof a{color:var(--wall);text-decoration:none;border-bottom:1px solid rgba(233,231,222,.4);margin-left:4px;white-space:nowrap}
@media(max-width:860px){.hero-card{height:auto;min-height:0;max-height:none}.heyebrow{margin-bottom:14px;font-size:12.5px}}
@media(max-width:860px) and (max-height:760px){.hproof{display:none}}
/* ── calm motion: content fades in once, quickly; nothing performs ── */
html.js h2 .li{transform:none!important;transition:none!important}
html.js .stp span{color:var(--ink)!important;animation:none!important;transition:none!important}
html.js .rv,html.js .team li.rv{transform:translateY(12px);transition:opacity .5s var(--ease),transform .6s var(--ease)!important;transition-delay:calc(var(--i,0) * 40ms)!important}
html.js .rv.in,html.js .team li.rv.in{transform:none}
.hf-i{transition:opacity .5s var(--ease),transform .6s var(--ease)}
/* hero reassurance: three promises and a link to the work */
.hproof{list-style:none;display:flex;flex-wrap:wrap;gap:10px 22px;margin:clamp(26px,3.2vw,38px) 0 0;padding:18px 0 0;border-top:1px solid rgba(233,231,222,.14);max-width:none}
.hproof li{display:flex;align-items:center;gap:9px;font-size:14px;color:rgba(233,231,222,.85)}
.hproof li::before{content:"";width:16px;height:16px;flex:none;border-radius:50%;background:rgba(111,191,139,.18) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4.5 8.3l2.2 2.2 4.8-5' fill='none' stroke='%238FD3A6' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/16px no-repeat}
.hwork{display:inline-block;margin-top:16px;font-size:14px;color:var(--wall);text-decoration:none;border-bottom:1px solid rgba(233,231,222,.35);padding-bottom:2px}
.hwork:hover{border-color:var(--wall)}
@media(max-width:860px) and (max-height:760px){.hproof,.hwork{display:none}}
/* ══ real work: the screenshot itself, cropped on purpose, with a museum label ══ */
.cviz.shot{position:relative;display:block;margin:0;overflow:visible;background:none!important;border:0!important;aspect-ratio:auto;border-radius:0}
.cviz.shot .dev{position:relative;overflow:hidden;background:var(--wall-2);border:1px solid rgba(27,32,28,.14);will-change:transform}
.cviz.shot img{display:block;width:100%;height:auto}
.cviz.shot.web .dev{aspect-ratio:4 / 3}
.cviz.shot.web img{width:150%;max-width:none;margin:9% 0 0 9%}
.cviz.shot.phone .dev{aspect-ratio:4 / 3;background:var(--wall-2)}
.cviz.shot.phone img{position:absolute;left:12%;top:10%;width:38%;border:1px solid rgba(27,32,28,.14)}
.flab{display:block;margin-top:12px;font-size:13px;line-height:1.45;color:var(--ink-soft);max-width:46ch}
.flab span{display:inline-block;min-width:5.5em;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink)}
html.js .case .cviz.shot .dev{opacity:0;transition:opacity 1.4s var(--ease)}
html.js .case.in .cviz.shot .dev{opacity:1}
.mwork .cviz.shot .flab,.wk-more .cviz.shot .flab{display:none}
.mwork .cviz.shot .dev,.wk-more .cviz.shot .dev{aspect-ratio:595 / 400}
.wk-viz .cviz.shot{max-width:none;aspect-ratio:auto}
.wk-viz .cviz.shot .dev{aspect-ratio:16 / 7;border:0}
.wk-viz .cviz.shot.web img{width:84%;margin:5% 0 0 8%;border:1px solid rgba(27,32,28,.14)}
.wk-viz .cviz.shot.phone img{left:8%;width:22%}
.wk-viz .cviz.shot .flab{padding:0 0 14px 8%}
@media(max-width:760px){.cviz.shot.web img{width:170%}.cviz.shot.phone img{width:46%}.wk-viz .cviz.shot .dev{aspect-ratio:4 / 3}.wk-viz .cviz.shot.phone img{width:44%}}
@media (prefers-reduced-motion:reduce){html.js .case .cviz.shot .dev{opacity:1!important}}

/* ══ design and video: paper, one large piece, two small, labels ══ */
#craft{background:var(--wall)}
.films{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(20px,2.4vw,36px);margin-top:var(--h2gap,48px);align-items:start}
.film{margin:0}
.film.f1{grid-column:1 / span 7;grid-row:1 / span 2}
.film.f2{grid-column:9 / span 4;margin-top:clamp(40px,8vw,120px)}
.film.f3{grid-column:9 / span 4}
.fbox{position:relative;aspect-ratio:4 / 5;overflow:hidden;background:var(--wall-2);border:1px solid rgba(27,32,28,.14)}
.fbox video{display:block;width:100%;height:100%;object-fit:cover;cursor:pointer}
.fplay{margin-left:6px;padding:0;border:0;background:none;font:inherit;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.film.playing .fplay{visibility:hidden}
.film .flab b{font-weight:500;color:var(--ink)}
@media(max-width:760px){.films{display:block}.film + .film{margin-top:36px}.film.f2,.film.f3{width:72%;margin-left:auto}.film.f2{margin-top:36px}}

/* paper and ink: the old orange accent is ink on paper, paper on the dark panels */
:root{--on-acc:#E9E7DE}
.hero-card,section.panel,.close,.band.dark,.sx .dark{--ochre:#E9E7DE;--on-acc:#1B201C}
.btn,.btn.big,.btn.big2,.btn.inv{color:var(--on-acc)}
.btn:hover{opacity:.86}

/* ══ try it: one automation, run in front of the visitor ══ */
#try{padding-top:clamp(64px,10vh,120px)}
.trygrid{display:grid;grid-template-columns:minmax(0,.36fr) minmax(0,1fr);gap:clamp(24px,5vw,80px);margin-top:var(--h2gap,48px);align-items:start}
.trytabs{display:flex;flex-direction:column;border-top:1px solid var(--ink)}
.tt{display:flex;gap:18px;align-items:baseline;padding:20px 0;border:0;border-bottom:1px solid var(--sand);background:none;text-align:left;cursor:pointer;
  font-family:Fraunces,Georgia,serif;font-weight:300;font-size:clamp(1.3rem,2vw,1.8rem);letter-spacing:-.02em;color:rgba(27,32,28,.38);transition:color .4s var(--ease)}
.tt span{font-family:Archivo,sans-serif;font-size:11px;font-weight:500;letter-spacing:.14em;color:inherit}
.tt:hover,.tt.on{color:var(--ink)}
.trybox{border:1px solid var(--ink);background:#F4F2EC;padding:clamp(20px,3vw,40px);min-height:540px}
.tb-head{display:flex;justify-content:space-between;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft);padding-bottom:14px;border-bottom:1px solid var(--sand)}
.tb-msg{padding:22px 0}
.tb-from{display:block;font-size:13px;color:var(--ink-soft)}
.tb-text{margin-top:8px;font-family:Fraunces,Georgia,serif;font-weight:300;font-size:clamp(1.3rem,2.1vw,1.85rem);line-height:1.22;letter-spacing:-.015em;max-width:30ch}
.tb-steps,.tb-done{list-style:none;margin:0;padding:0}
.tb-steps li,.tb-done li{display:flex;gap:14px;align-items:baseline;padding:10px 0;border-top:1px solid var(--sand);font-size:15px;opacity:0;transform:translateY(6px);transition:opacity .6s var(--ease),transform .6s var(--ease)}
.tb-steps li.in,.tb-done li.in{opacity:1;transform:none}
.tb-steps li::before{content:attr(data-n);font-size:11px;font-weight:500;letter-spacing:.14em;color:var(--ink-soft);min-width:2.4em}
.tb-done li::before{content:"Done";font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;min-width:4.4em}
.tb-draft{margin-top:22px;padding:20px;background:var(--wall);border:1px solid var(--sand);opacity:0;transform:translateY(8px);transition:opacity .7s var(--ease),transform .7s var(--ease);pointer-events:none}
.tb-draft.in{opacity:1;transform:none;pointer-events:auto}
.tb-draft small{font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft)}
.tb-draft p{margin-top:10px;font-size:16.5px;line-height:1.55;max-width:56ch}
.tb-act{display:flex;gap:18px;align-items:center;margin-top:18px}
.tb-no{border:0;background:none;padding:0;font:inherit;font-size:14px;text-decoration:underline;text-underline-offset:3px;cursor:pointer;color:var(--ink)}
.tb-draft.sent .tb-act{display:none}
.tb-done{margin-top:18px}
@media(max-width:860px){.trygrid{grid-template-columns:1fr}.trytabs{flex-direction:row;overflow-x:auto;gap:18px;scrollbar-width:none}
  .tt{flex:none;font-size:1.15rem;padding:14px 0;border-bottom:2px solid transparent}.tt.on{border-bottom-color:var(--ink)}.trybox{min-height:620px}}
@media (prefers-reduced-motion:reduce){.tb-steps li,.tb-done li,.tb-draft{transition:none}}

/* ══ services: each card carries a real piece ══ */
.c-img{position:absolute;left:clamp(18px,2vw,28px);right:clamp(18px,2vw,28px);top:clamp(96px,11vw,150px);bottom:clamp(18px,2vw,28px);margin:0;transition:opacity .35s var(--ease)}
.c-img img{display:block;width:100%;height:calc(100% - 26px);object-fit:cover;object-position:50% 20%;border:1px solid rgba(233,231,222,.18)}
.c-img small{display:block;margin-top:9px;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:rgba(233,231,222,.55);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.svc.act .c-img{left:auto;top:clamp(22px,2.6vw,36px);bottom:clamp(22px,2.6vw,36px);right:clamp(22px,2.6vw,36px);width:36%}
.c-max{width:calc((min(var(--wrap),100vw - 2 * var(--gut) - 2 * var(--inset)) - 24px) * .567 * .62)}
html.js .offer > .svc .card .c-max .ex,.offer .svc .c-max .ex{grid-template-columns:1fr}
@media(min-width:861px){.offer{height:clamp(560px,46vw,640px)}}
.offer > .svc:first-child .c-img img{object-position:14% 40%}
@media(max-width:860px){.c-img,.svc.act .c-img{position:static;width:auto;margin:20px 20px 0}.c-img img{height:auto;aspect-ratio:16 / 10}
  .c-max{width:auto}}

</style></head><body>
NAVBARHERE

<main id="top">
<div class="hero-track" id="pin">
<div class="hero-stage">
<div class="hero-card" id="hcard" data-mesh=".22">
  <div class="hweek" id="hweek">
    <div class="grid">
      <div class="hrs">HOURSCOL</div>
      <div class="gcol">
        <div class="days">DAYSHERE</div>
        WEEKHERE
      </div>
    </div>
  </div>
  <p class="hcount" id="hcount"><b id="hrs">0</b><span>COUNTERTXT</span></p>
  <div class="hp hp1" id="hp1">
    <div class="htxt">
    <p class="heyebrow">HEROEYEBROW</p>
    <h1>HEADLINE</h1>
    <p class="sub">INTROHERE</p>
    <div class="hbtns"><a class="btn" href="MAILTOHERE">HEROBTN</a><a class="tl" href="#pricing">See pricing</a></div>
    <ul class="hproof">HEROPROOF</ul><a class="hwork" href="#work">See recent projects <span aria-hidden="true">&rarr;</span></a>
    </div>
    <div class="hfeed" id="hfeed" aria-hidden="true">
      <div class="htoast" id="htoast"><span class="ht-k">Needs approval</span><b id="htt">Reply to a new enquiry</b><span class="ht-b" id="htb">Approve</span></div>
      <div class="hf-hd"><span class="hf-live"><i></i>Handled today</span><span class="hf-s">Sample</span></div>
      <ol class="hf-list" id="hflist"></ol>
      <div class="hf-ft"><span>Hours returned this week</span><b id="hfh">0</b></div>
    </div>
  </div>
  <div class="hp hp2" id="hp2">
    <p class="hp-h">P2HEAD</p>
    <p class="hp-t">P2TEXT</p>
  </div>
  <div class="hp hp4" id="hp4">
    <p class="hfinal hafter"><b>A week, after.</b><span>The same work, running on its own. A person still approves what goes out.</span></p>
    <div class="sw" id="sw" data-s="before" role="group" aria-label="Show the week before or after"><button type="button" data-s="before" aria-pressed="true">Before</button><button type="button" data-s="after" aria-pressed="false">After</button><i class="thumb"></i></div>
  </div>
  <p class="hnote" id="hnote">WEEKNOTE</p>
  <span class="hscroll" id="hscroll" aria-hidden="true">Scroll</span>
</div>
</div>
</div>

<section id="try"><div class="wrap">
  <p class="lab">Try it</p>
  <h2>See an automation work.</h2>
  <p class="intro-l">Pick a message and watch what happens. Nothing is sent until you approve it.</p>
  <div class="trygrid">
    <div class="trytabs" role="group" aria-label="Choose a message"><button type="button" class="tt on" data-i="0" aria-pressed="true"><span>01</span>An enquiry</button><button type="button" class="tt" data-i="1" aria-pressed="false"><span>02</span>A late invoice</button><button type="button" class="tt" data-i="2" aria-pressed="false"><span>03</span>A new booking</button></div>
    <div class="trybox" aria-live="polite">
      <div class="tb-head"><span>Incoming</span><span>Sample data</span></div>
      <div class="tb-msg"><small class="tb-from"></small><p class="tb-text"></p></div>
      <ol class="tb-steps"></ol>
      <div class="tb-draft"><small>Draft, waiting for your OK</small><p></p><div class="tb-act"><button type="button" class="btn tb-ok">Approve and send</button><button type="button" class="tb-no">Change it</button></div></div>
      <ol class="tb-done"></ol>
    </div>
  </div>
</div></section>

<section class="stmt" id="statement"><div class="wrap"><p class="stp">STMTHERE</p><p class="stl"><a class="pill" href="#process">STMTLINK</a></p></div></section>

<section class="studio" id="studio"><div class="wrap">
  <p class="lab">STUDIOLABEL</p>
  <h2>STUDIOHEAD</h2>
  <p class="intro-l">STUDIOINTRO</p>
  <ol class="ststeps">STUDIOSTEPS</ol>
</div></section>



<section id="work"><div class="wrap">
  <p class="lab">WORKLABEL</p>
  <h2>WORKHEAD</h2>
  <div class="worklay">
    <ol class="windex">WINDEXHERE</ol>
    <div class="cases">CASESHERE</div>
  </div>
</div></section>

<section id="craft"><div class="wrap">
  <p class="lab">Design and video</p>
  <h2>Brand, illustration, motion and editing.</h2>
  <p class="intro-l">Made in the studio, for clients and for my own products.</p>
  <div class="films"><figure class="film f1 rv"><div class="fbox"><video muted playsinline preload="none" poster="/media/whatido.jpg" width="540" height="676"><source src="/media/whatido.webm" type="video/webm"><source src="/media/whatido-s.mp4" type="video/mp4"></video></div><figcaption class="flab"><span>Fig. 05</span><b>Typography in motion.</b> Title film for the studio. <button class="fplay" type="button">Play</button></figcaption></figure><figure class="film f2 rv"><div class="fbox"><video muted playsinline preload="none" poster="/media/leak.jpg" width="540" height="676"><source src="/media/leak.webm" type="video/webm"><source src="/media/leak-s.mp4" type="video/mp4"></video></div><figcaption class="flab"><span>Fig. 06</span><b>Motion graphic.</b> Where money slips away in a week. Sample data. <button class="fplay" type="button">Play</button></figcaption></figure><figure class="film f3 rv"><div class="fbox"><video muted playsinline preload="none" poster="/media/shortlist.jpg" width="540" height="676"><source src="/media/shortlist.webm" type="video/webm"><source src="/media/shortlist-s.mp4" type="video/mp4"></video></div><figcaption class="flab"><span>Fig. 07</span><b>Product film.</b> Interview notes turned into a shortlist. Sample data. <button class="fplay" type="button">Play</button></figcaption></figure></div>
</div></section>

<section class="panel" id="services" data-mesh=".18" data-mesh-soft><div class="wrap">
  <p class="lab">SERVLABEL</p>
  <h2>SERVHEAD</h2>
  <div class="offer">WHATHERE</div>
  <p class="anynote">ANYNOTE</p>
</div></section>

<section class="band tint" id="connections"><div class="wrap">
  <p class="lab">CONNLABEL</p>
  <h2>CONNHEAD</h2>
  <p class="intro-l">CONNINTRO</p>
  <ul class="team">CONNECTSHERE</ul><p class="swipe" aria-hidden="true">Swipe</p>
  <p class="teamnote">CONNNOTE <a class="tl" href="/mcp-integrations/">How MCP integrations work</a></p>
</div></section>

<section id="systems"><div class="wrap">
  <p class="lab">SYSLABEL</p>
  <h2>SYSHEAD</h2>
  <div class="sgrid">SYSHERE</div><p class="swipe" aria-hidden="true">Swipe</p>
  <p class="sysnote">SYSNOTE</p>
  <div class="tools" id="tools">
    <p class="lab">TOOLSLABEL</p>
    <h2 class="th2">TOOLSHEAD</h2>
    <p class="intro-l">TOOLSINTRO</p>
    <div class="tgrid">TOOLSHERE</div><p class="swipe" aria-hidden="true">Swipe</p>
  </div>
</div></section>






DIVHERE

<section class="panel" id="commitments" data-mesh=".12" data-mesh-soft><div class="wrap">
  <p class="lab">COMLABEL</p>
  <h2>COMHEAD</h2>
  <div class="rules">RULESHERE</div>
</div></section>

DIVHERE

<section class="paper" id="process"><div class="wrap">
  <p class="lab">PROLABEL</p>
  <h2>PROHEAD</h2>
  <p class="intro-l">PROINTRO</p>
  <div class="track" aria-hidden="true"><i id="trk"></i></div>
  <ol class="how">HOWHERE</ol>
</div></section>

<section id="pricing"><div class="wrap">
  <p class="lab">PRILABEL</p>
  <h2>PRIHEAD</h2>
  <p class="intro-l">PRIINTRO</p>
  <div class="prices">PRICESHERE</div><p class="swipe" aria-hidden="true">Swipe</p>
</div></section>

DIVHERE

<section id="questions"><div class="wrap qgrid">
  <div class="qhead"><p class="lab">FAQLABEL</p>
  <h2>FAQHEAD</h2></div>
  <div class="accl qa">FAQHERE</div>
</div></section>

<section class="close" id="contact" data-mesh=".3"><div class="wrap">
  <h2>CLOSEHEAD</h2>
  <p class="lead">CLOSETEXT</p>
  <a class="btn big mag" href="MAILTOHERE">CLOSEBTN</a>
  <p class="cnote">CLOSENOTE</p>
  MAILLINE
</div></section>
</main>
<div class="fx" id="fx" hidden>
  <div class="fx-bg" data-fclose></div>
  <form class="fx-card" id="fxf" role="dialog" aria-modal="true" aria-labelledby="fx-t" novalidate>
    <button type="button" class="sx-x" data-fclose aria-label="Close">&times;</button>
    <p class="lab">Free review</p>
    <h2 id="fx-t">Tell me about your business.</h2>
    <p class="fx-sub">I'll send back a free one-page review with the first three things I'd fix. You'll hear from me personally.</p>
    <div class="fx-row"><label>Name<input name="name" autocomplete="name" required></label><label>Work email<input name="email" type="email" autocomplete="email" required></label></div>
    <label>Business<input name="firm" autocomplete="organization"></label>
    <fieldset><legend>Interested in</legend><div class="fx-chips">
      <label><input type="checkbox" name="topic" value="Websites and online shops"><span>Websites and online shops</span></label>
      <label><input type="checkbox" name="topic" value="Automation"><span>Automation</span></label>
      <label><input type="checkbox" name="topic" value="AI assistant setup"><span>AI assistant and skills</span></label>
      <label><input type="checkbox" name="topic" value="Connections"><span>Connections</span></label>
      <label><input type="checkbox" name="topic" value="Brand and content"><span>Brand and content</span></label>
      <label><input type="checkbox" name="topic" value="Not sure yet"><span>Not sure yet</span></label>
    </div></fieldset>
    <label>What takes up most of your week?<textarea name="brief" rows="4"></textarea></label>
    <label>How did you find Loose Ends? <small>Optional</small><select name="source"><option value="">Select one</option><option>Search</option><option>An AI assistant</option><option>LinkedIn</option><option>A referral</option><option>Other</option></select></label>
    <div class="fx-foot"><p class="fx-msg" id="fxm" role="status"></p><button type="submit" class="btn">Send</button></div>
  </form>
</div>
<div class="sx" id="sx" hidden>
  <div class="sx-bg" data-close></div>
  <div class="sx-card" role="dialog" aria-modal="true" aria-labelledby="sx-t">
    <button type="button" class="sx-x" data-close aria-label="Close">&times;</button>
    <div class="sx-body"><div class="sx-viz"></div><h3 id="sx-t"></h3><div class="sx-det"></div></div>
  </div>
</div>
FOOTERHERE
<script>
(function(){
  var d=document, root=d.documentElement, RM=matchMedia('(prefers-reduced-motion: reduce)').matches,
      FINE=matchMedia('(hover:hover) and (pointer:fine)').matches;
  root.classList.add('js');
  function $(q,c){return (c||d).querySelector(q);} function $$(q,c){return [].slice.call((c||d).querySelectorAll(q));}
  function clamp(v){return v<0?0:v>1?1:v;}

  /* headings and reveals */
  /* each h2 is split into the lines it actually wraps to; every line rises from behind its own edge */
  function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;');}
  function splitH(h){var t=h.getAttribute('data-t')||h.textContent.trim();h.setAttribute('data-t',t);h.setAttribute('aria-label',t);
    h.innerHTML=t.split(/\\s+/).map(function(w){return '<span class="w">'+esc(w)+'</span>';}).join(' ');
    var lines=[],top=null;$$('.w',h).forEach(function(w){if(top===null||Math.abs(w.offsetTop-top)>6){lines.push([]);top=w.offsetTop;}lines[lines.length-1].push(w.textContent);});
    h.innerHTML=lines.map(function(l,i){return '<span class="ln"><span class="li" style="--l:'+i+'">'+esc(l.join(' '))+'</span></span>';}).join(' ');}
  var h2s=$$('h2'), splitW=innerWidth, splitT=0;
  function splitAll(){h2s.forEach(splitH);}
  splitAll();
  if(d.fonts&&d.fonts.ready)d.fonts.ready.then(splitAll);
  addEventListener('resize',function(){if(innerWidth===splitW)return;splitW=innerWidth;clearTimeout(splitT);splitT=setTimeout(splitAll,180);});
  ['.intro-l','.stile','.tcard','.ststeps li','.offer > div','.team > li','.teamnote','.flow','.acc','.sysnote','.ctext > *','.cviz','.stl','.close .lead','.close .btn','.close .cnote','.rules div','.ftg > *']
   .forEach(function(sel){$$(sel).forEach(function(n){n.classList.add('rv');n.style.setProperty('--i', Math.min(6,[].indexOf.call(n.parentNode.children,n)));});});
  var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){var t=x.target;t.classList.add('in');io.unobserve(t);
      setTimeout(function(){t.classList.add('done');},1700);}});},{threshold:.15,rootMargin:'0px 0px -6% 0px'});
  $$('h2,.rv,.dv,.case,.close').forEach(function(n){io.observe(n);});

  /* pinned hero: one scroll progress p (0 to 1) drives four text panels, the week clearing and the counter */
  var busy=40, lastY=-1, lastH=0;
  var hrs=$('#hrs'), target=HOURSVAL, wk=$('#week'), sw=$('#sw'), pin=$('#pin'), man=$$('i.m',wk), maxK=Math.max(1,man.length-1),
      hw=$('#hweek'), hp1=$('#hp1'), hp2=$('#hp2'), hp4=$('#hp4'), hcount=$('#hcount'), hscr=$('#hscroll'), sp=0, lastCleared=-1, lastSw='';
  function panel(el,o,y){el.style.opacity=o.toFixed(3);el.style.transform='translateY('+y.toFixed(1)+'px)';el.style.pointerEvents=o>.6?'auto':'none';}
  var rcv=null, ropeP=0, THN=0;
  /* mesh drift: a slow WebGL gradient in the studio's colours (ink, door blue, ochre, wall), behind the dark panels.
     Drawn at half resolution, only while on screen, and still under reduced motion. The hero's version warms up
     in "a week, before" and cools to blue in "a week, after". */
  var MESH=[];
  (function(){var FS='precision mediump float;uniform vec2 r;uniform float t,o,k;'+
      'float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}'+
      'float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}'+
      'float b(vec2 q,vec2 c,float s){vec2 d=q-c;return exp(-dot(d,d)*s);}'+
      'void main(){vec2 uv=gl_FragCoord.xy/r;float ar=r.x/r.y;vec2 q=vec2(uv.x*ar,uv.y);float T=t*.035;'+
      'vec2 w=vec2(n(q*1.4+vec2(T,0.)),n(q*1.4+vec2(0.,-T)+7.));q+=(w-.5)*.55;'+
      'vec3 ink=vec3(.106,.125,.110),blu=vec3(.169,.298,.435),och=vec3(.42,.43,.41),wal=vec3(.914,.906,.871);'+
      'vec3 c=ink*.82;'+
      'c=mix(c,blu,b(q,vec2(ar*(.78+.10*sin(T*1.3)),.82+.10*cos(T)),2.2)*.85*k);'+
      'c=mix(c,blu*.75,b(q,vec2(ar*(.22+.12*cos(T*.9)),.15+.10*sin(T*1.2)),2.6)*.6*k);'+
      'c=mix(c,och,b(q,vec2(ar*(.35+.15*sin(T*.8+1.)),.35+.12*cos(T*1.4)),3.2)*o*k);'+
      'c=mix(c,wal,b(q,vec2(ar*(.62+.08*cos(T*1.1)),.62+.08*sin(T*.7)),9.)*.07*k);'+
      'c*=.82+.18*smoothstep(1.25,.2,length(uv-.5));'+
      'c+=(h(gl_FragCoord.xy+fract(t)*91.)-.5)*.035;gl_FragColor=vec4(c,1.);}',
      VS='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
    $$('[data-mesh]').forEach(function(host){var cv=d.createElement('canvas');cv.className='mesh';cv.setAttribute('aria-hidden','true');host.insertBefore(cv,host.firstChild);
      var gl=null;try{gl=cv.getContext('webgl',{antialias:false,alpha:false,depth:false,powerPreference:'low-power'});}catch(e){}if(!gl){cv.remove();return;}if(host.id==='hcard')window.HM=null;
      function sh(ty,src){var s=gl.createShader(ty);gl.shaderSource(s,src);gl.compileShader(s);return s;}
      var pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
      var bf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,bf);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
      var la=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(la);gl.vertexAttribPointer(la,2,gl.FLOAT,false,0,0);
      var ur=gl.getUniformLocation(pr,'r'),ut=gl.getUniformLocation(pr,'t'),uo=gl.getUniformLocation(pr,'o'),uk=gl.getUniformLocation(pr,'k'),
        m={el:cv,host:host,on:false,o:+(host.getAttribute('data-mesh')||.35),k:host.hasAttribute('data-mesh-soft')?.7:1,seed:Math.random()*80};
      m.size=function(){var s=.5*Math.min(2,window.devicePixelRatio||1);cv.width=Math.max(2,Math.round(cv.clientWidth*s));cv.height=Math.max(2,Math.round(cv.clientHeight*s));gl.viewport(0,0,cv.width,cv.height);};
      m.draw=function(now){gl.uniform2f(ur,cv.width,cv.height);gl.uniform1f(ut,now/1000+m.seed);gl.uniform1f(uo,m.o);gl.uniform1f(uk,m.k);gl.drawArrays(gl.TRIANGLES,0,3);};
      m.size();MESH.push(m);if(host.id==='hcard')window.HM=m;
      new IntersectionObserver(function(es){m.on=es[0].isIntersecting;if(m.on)window.meshGo();},{threshold:0}).observe(host);});
    var run=false,lastM=0;
    function meshTick(now){var any=false;if(!d.hidden){for(var i=0;i<MESH.length;i++)if(MESH[i].on){any=true;if(now-lastM>30||RM)MESH[i].draw(RM?0:now);}if(now-lastM>30)lastM=now;}
      if(any&&!RM)requestAnimationFrame(meshTick);else run=false;}
    window.meshGo=function(){if(RM){MESH.forEach(function(m){m.draw(0);});return;}if(!run){run=true;requestAnimationFrame(meshTick);}};
    addEventListener('resize',function(){MESH.forEach(function(m){m.size();m.draw(RM?0:performance.now());});});
    d.addEventListener('visibilitychange',function(){if(!d.hidden)window.meshGo();});
    window.meshGo();})();

  /* overlap: three fields of points that meet in the middle; the one being read is darker */
  (function(){var cv=$('#ovc');if(!cv||!cv.getContext)return;var cx=cv.getContext('2d'),W=0,H=0,DPR=Math.min(2,window.devicePixelRatio||1),pts=[],act=0,vis=false,t0=0,
    items=$$('.ov-list li:not(.ov-end)'),lab=$$('.ov-l'),rnd=Math.random;
    function size(){W=cv.clientWidth;H=cv.clientHeight;cv.width=Math.round(W*DPR);cv.height=Math.round(H*DPR);cx.setTransform(DPR,0,0,DPR,0,0);build();}
    function build(){pts=[];var R=Math.min(W,H)*.29,C=[[W*.36,H*.38],[W*.64,H*.38],[W*.5,H*.66]],n=innerWidth<860?380:620;
      for(var c=0;c<3;c++)for(var i=0;i<n;i++){var a=rnd()*Math.PI*2,r=R*Math.sqrt(rnd());pts.push({c:c,x:C[c][0]+Math.cos(a)*r,y:C[c][1]+Math.sin(a)*r,
        sx:rnd()*W,sy:rnd()*H,ph:rnd()*6.3,s:rnd()<.12?2.2:1.4});}}
    function draw(now){var a=Math.min(1,(now-t0)/1600),e=1-Math.pow(1-a,3);cx.clearRect(0,0,W,H);
      var g=cx.createRadialGradient(W*.5,H*.47,0,W*.5,H*.47,Math.min(W,H)*.2);g.addColorStop(0,'rgba(196,128,62,.45)');g.addColorStop(1,'rgba(196,128,62,0)');cx.fillStyle=g;cx.fillRect(0,0,W,H);
      for(var k=0;k<3;k++){cx.fillStyle=k===act?'rgba(27,32,28,.82)':'rgba(27,32,28,.2)';cx.beginPath();
        for(var i=0;i<pts.length;i++){var p=pts[i];if(p.c!==k)continue;var x=p.sx+(p.x-p.sx)*e+Math.sin(now*.0007+p.ph)*1.3,y=p.sy+(p.y-p.sy)*e+Math.cos(now*.0006+p.ph)*1.3;cx.rect(x,y,p.s,p.s);}
        cx.fill();}}
    function tick(now){if(!vis)return;if(!t0)t0=now;draw(now);requestAnimationFrame(tick);}
    function pick(){var vh=innerHeight,best=0,bd=1e9;items.forEach(function(li,i){var r=li.getBoundingClientRect(),dd=Math.abs(r.top+r.height/2-vh*.5);if(dd<bd){bd=dd;best=i;}});
      if(best!==act){act=best;items.forEach(function(li,i){li.classList.toggle('on',i===act);});lab.forEach(function(l,i){l.classList.toggle('on',i===act);});if(RM)draw(1e9);}}
    size();addEventListener('resize',size);lab[0]&&lab[0].classList.add('on');
    addEventListener('scroll',pick,{passive:true});
    if(RM){t0=-1e9;draw(1e9);return;}
    new IntersectionObserver(function(es){var v=es[0].isIntersecting;if(v&&!vis){vis=true;requestAnimationFrame(tick);}vis=v;},{threshold:.15}).observe(cv);})();

  /* hero feed: handled work arrives one item at a time, each one approved before it is sent */
  var FEED=[["Enquiry answered","Reply drafted, approved and sent","Inbox"],["Invoice followed up","Reminder approved and sent","Accounting"],
    ["Booking confirmed","Reminder set for the day before","Calendar"],["Weekly figures sent","Dashboard shared with the team","Slack"],
    ["Candidates ranked","Shortlist ready for the recruiter","Recruiting"],["Posts scheduled","LinkedIn and Instagram, Thursday","Content"],
    ["Contract filed","Saved to the client folder","Drive"],["Order synced","Stock updated on every channel","Shop"],
    ["Meeting notes sent","Actions assigned to their owners","CRM"],["Proposal drafted","Claude skill, in the firm format","Claude"],["Newsletter drafted","Ready for review","Substack"]];
  var hnote=$('#hnote'), hfl=$('#hflist'), hfh=$('#hfh'), hfi=0, hft=0, hfOn=false, hfHours=0, HFMAX=innerWidth<860?(innerHeight<760?2:3):(innerHeight<780?4:5);
  function hfItem(f,fresh){var li=d.createElement('li');li.className='hf-i'+(fresh?' new':'');
    li.innerHTML='<span class="hf-ic"></span><span class="hf-t"><b>'+f[0]+'</b><small>'+f[1]+'</small></span><span class="hf-tag">'+f[2]+'</span><span class="hf-st">Drafting</span><em class="hf-tm"></em><i class="hf-bar"></i>';
    return li;}
  function hfPush(){var f=FEED[hfi++%FEED.length], li=hfItem(f,true);hfl.insertBefore(li,hfl.firstChild);
    requestAnimationFrame(function(){requestAnimationFrame(function(){li.classList.remove('new');});});
    setTimeout(function(){li.classList.add('ok');var st=li.querySelector('.hf-st');if(st)st.textContent='Approved';},1100);
    while(hfl.children.length>HFMAX)hfl.removeChild(hfl.lastChild);
    hfTimes();
    if(hfHours<target){hfHours=Math.min(target,hfHours+2);hfh.textContent=hfHours;}}
  var HFT=['now','2 min','6 min','14 min','31 min'];
  function hfTimes(){[].forEach.call(hfl.children,function(li,i){var t=li.querySelector('.hf-tm');if(t)t.textContent=HFT[i]||'';});}
  function hfeedOn(on){if(RM||on===hfOn)return;hfOn=on;clearInterval(hft);if(on){hft=setInterval(function(){if(!d.hidden)hfPush();},2200);}}
  FEED.slice(0,HFMAX).reverse().forEach(function(f){var li=hfItem(f,false);li.classList.add('ok');li.querySelector('.hf-st').textContent='Approved';hfl.insertBefore(li,hfl.firstChild);});
  hfi=HFMAX;hfTimes();hfHours=Math.round(target*.4);hfh.textContent=RM?target:hfHours;

  function heroPaint(p){
    ropeP=p;if(window.HM)HM.o=.22+.5*clamp((p-.18)/.14)*(1-clamp((p-.5)/.3));
    var o1=1-clamp((p-.14)/.10); panel(hp1,o1,-26*(1-o1));
    var i2=clamp((p-.26)/.08), x2=1-clamp((p-.44)/.12); panel(hp2,Math.min(i2,x2),26*(1-i2)-26*(1-x2));
    var o4=clamp((p-.88)/.10); panel(hp4,o4,26*(1-o4));
    var gw=clamp((p-.12)/.12);hw.style.opacity=(gw-.7*o4).toFixed(3);hnote.style.opacity=gw.toFixed(3);hfeedOn(p<.16);
    hcount.style.opacity=(clamp((p-.2)/.08)*(1-o4)).toFixed(3);
    hscr.style.opacity=p>.05?0:1;
    var cleared=0; for(var i=0;i<man.length;i++){var on=p>.44+.40*(i/maxK); if(on)cleared++; if(on!==man[i]._c){man[i]._c=on;man[i].classList.toggle('c',on);}}
    var tn=THN||1,tc=0;for(var q=0;q<tn;q++)if(p>.44+.40*q/Math.max(1,tn-1))tc++;if(tc!==lastCleared){lastCleared=tc;hrs.textContent=Math.round(target*tc/tn);}
    var s=p<.64?'before':'after'; if(s!==lastSw){lastSw=s;sw.setAttribute('data-s',s);
      $$('button',sw).forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-s')===s));});}}
  function herostep(vh){var tot=pin.offsetHeight-vh; if(tot<60)return;
    var p=clamp((scrollY-pin.offsetTop)/tot);
    sp+=(p-sp)*.1; if(Math.abs(p-sp)<.0004)sp=p; else busy=30;
    heroPaint(sp);}
  sw.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
    if(RM){var a=b.getAttribute('data-s')==='after';man.forEach(function(c){c.classList.toggle('c',a);});sw.setAttribute('data-s',a?'after':'before');
      $$('button',sw).forEach(function(x){x.setAttribute('aria-pressed',String(x===b));});hrs.textContent=a?target:0;return;}
    scrollTo({top:b.getAttribute('data-s')==='after'?pin.offsetTop+pin.offsetHeight-innerHeight:pin.offsetTop,behavior:'smooth'});});
  if(RM){man.forEach(function(c){c.classList.add('c');});hrs.textContent=target;sw.setAttribute('data-s','after');
    $$('button',sw).forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-s')==='after'));});}
  else heroPaint(0);
  requestAnimationFrame(function(){requestAnimationFrame(function(){root.classList.add('hready');});});
  if(!RM)hfeedOn(true);

  /* services: one card is open and wide, the other two show only an index and a title */
  var offs=$$('.offer > .svc');
  function pick(el){offs.forEach(function(o){var on=o===el;o.classList.toggle('act',on);var c=$('.card',o);if(c)c.setAttribute('aria-expanded',String(on));});}
  offs.forEach(function(o){o.addEventListener('mouseenter',function(){if(FINE)pick(o);});o.addEventListener('click',function(){pick(o);});
    o.addEventListener('focusin',function(){pick(o);});});

  /* the statement lights up word by word; browsers with scroll-driven CSS do this without script */
  var SDA=!!(window.CSS&&CSS.supports&&CSS.supports('animation-timeline: view()')), stm=$('.stp'), stw=$$('.stp span'), litN=-1, vz=$$('.cviz svg');

  /* capacity: one illustrative day, each process acting at its own hours */
  var day=$('#day');
  if(day){var crew=$$('#crew li'),SCH=DAYHOURS,dl=$('.dayline',day),clk=$('#clk'),dn=$('#dn'),dout=$('#do'),dnow=$('#dnow'),evs=[],dvis=false,dt0=0,di=0,dc=0,dco=0,DUR=18000,dlast=0;
    SCH.forEach(function(hs,i){hs.forEach(function(h){var x=d.createElement('i');x.className='ev';x.style.left=(h/24*100)+'%';dl.appendChild(x);evs.push({h:h,i:i,x:x});});});
    evs.sort(function(a,b){return a.h-b.h;});
    function two(n){return (n<10?'0':'')+n;}
    function fire(v,quiet){v.x.classList.add('on');dc++;if(v.h<9||v.h>=18)dco++;dn.textContent=dc+(dc===1?' task':' tasks');dout.textContent=dco;
      if(!quiet&&crew[v.i]){var t=crew[v.i];t.classList.add('hit');setTimeout(function(){t.classList.remove('hit');},1100);}}
    if(RM){evs.forEach(function(v){fire(v,true);});clk.textContent='24:00';dnow.style.left='100%';}
    else{new IntersectionObserver(function(es){dvis=es[0].isIntersecting;},{threshold:.2}).observe(day);
      (function tick(now){var step=dlast?now-dlast:0;dlast=now;
        if(dvis&&!d.hidden){dt0+=Math.min(step,100);
          if(dt0>DUR+2600){dt0=0;di=0;dc=0;dco=0;dn.textContent='0 tasks';dout.textContent=0;evs.forEach(function(v){v.x.classList.remove('on');});}
          var h=Math.min(24,dt0/DUR*24);clk.textContent=h>=24?'24:00':two(Math.floor(h))+':'+two(Math.floor((h%1)*6)*10);dnow.style.left=(h/24*100)+'%';
          while(di<evs.length&&evs[di].h<=h){fire(evs[di++]);}}
        requestAnimationFrame(tick);})(0);}}

  /* systems: each scene plays its loop while it is on screen */
  var tl=$$('.stile').map(function(t,i){return {el:t,on:false,t0:0,off:(i%3)*260,
      parts:$$('.a',t).map(function(n){return {n:n,t:+n.getAttribute('data-t'),s:false};})};}), tlRun=false, LOOP=1e12, HOLD=1e12;
  function tlSet(x,v){x.parts.forEach(function(p){var s=typeof v==='number'?(v>=p.t&&v<HOLD):v;if(s!==p.s){p.s=s;p.n.classList.toggle('on',s);}});}
  function tlTick(now){var any=false;if(!d.hidden)tl.forEach(function(x){if(!x.on)return;any=true;var v=now-x.t0;if(v<0)return;tlSet(x,v%LOOP);});
    if(any)requestAnimationFrame(tlTick);else tlRun=false;}
  if(RM){tl.forEach(function(x){tlSet(x,true);});}
  else{var tio=new IntersectionObserver(function(es){es.forEach(function(en){var x=tl.filter(function(y){return y.el===en.target;})[0];
        if(en.isIntersecting&&!x.on){x.on=true;x.t0=performance.now()+x.off;}else if(!en.isIntersecting&&x.on){x.on=false;tlSet(x,false);}});
        if(!tlRun&&tl.some(function(x){return x.on;})){tlRun=true;requestAnimationFrame(tlTick);}},{threshold:.35});
    tl.forEach(function(x){tio.observe(x.el);});}

  /* systems: a card opens into a larger view, growing out of its place on the page */
  var sx=$('#sx'), sxc=$('.sx-card',sx), sxb=$('.sx-body',sx), sxv=$('.sx-viz',sx), sxt=$('#sx-t'), sxd=$('.sx-det',sx), sxFrom=null, sxScene=null, sxBusy=false;
  function sxRect(){return sxc.getBoundingClientRect();}
  function sxOpen(tile){if(sxBusy||!sx.hidden)return;sxBusy=true;sxFrom=tile;
    sxv.innerHTML='';var v=($('.cnviz .sviz',tile)||$('.sviz',tile)).cloneNode(true);sxv.appendChild(v);if(RM&&v.querySelector('svg').pauseAnimations)v.querySelector('svg').pauseAnimations();
    sxt.textContent=($('h3',tile)||$('b',tile)).textContent;sxd.innerHTML=$('.sdet',tile).innerHTML;
    sx.hidden=false;root.classList.add('sxlock');
    var r1=tile.getBoundingClientRect(), r2=sxRect();
    if(RM){$$('.a',v).forEach(function(n){n.classList.add('on');});}
    if(!RM){$$('.a',v).forEach(function(n){n.classList.remove('on');});
      sxScene={el:v,on:true,t0:performance.now()+350,off:0,parts:$$('.a',v).map(function(n){return {n:n,t:+n.getAttribute('data-t'),s:false};})};
      tl.push(sxScene);if(!tlRun){tlRun=true;requestAnimationFrame(tlTick);}}
    tile.classList.add('sx-src');
    requestAnimationFrame(function(){sx.classList.add('open');});
    if(RM||!sxc.animate){sx.classList.add('in');sxBusy=false;$('.sx-x',sx).focus();return;}
    var a=sxc.animate([{transform:'translate('+(r1.left-r2.left)+'px,'+(r1.top-r2.top)+'px) scale('+(r1.width/r2.width)+','+(r1.height/r2.height)+')',borderRadius:'16px'},
      {transform:'none',borderRadius:'22px'}],{duration:620,easing:'cubic-bezier(.2,.9,.2,1)'});
    a.onfinish=function(){sx.classList.add('in');sxBusy=false;$('.sx-x',sx).focus({preventScroll:true});};}
  function sxClose(){if(sxBusy||sx.hidden)return;sxBusy=true;sx.classList.remove('in');sx.classList.remove('open');
    var tile=sxFrom, done=function(){sx.hidden=true;root.classList.remove('sxlock');tile.classList.remove('sx-src');sxBusy=false;
      if(sxScene){tl.splice(tl.indexOf(sxScene),1);sxScene=null;}tile.focus({preventScroll:true});};
    if(RM||!sxc.animate){done();return;}
    var r1=tile.getBoundingClientRect(), r2=sxRect();
    var a=sxc.animate([{transform:'none',borderRadius:'22px',opacity:1},
      {transform:'translate('+(r1.left-r2.left)+'px,'+(r1.top-r2.top)+'px) scale('+(r1.width/r2.width)+','+(r1.height/r2.height)+')',borderRadius:'16px',opacity:.6}],
      {duration:420,easing:'cubic-bezier(.4,0,.2,1)'});a.onfinish=done;}
  $$('.stile,.cn').forEach(function(t){t.addEventListener('click',function(ev){if(ev.target.closest('a'))return;sxOpen(t);});
    t.addEventListener('keydown',function(ev){if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();sxOpen(t);}});});
  $$('[data-close]',sx).forEach(function(b){b.addEventListener('click',sxClose);});
  addEventListener('keydown',function(ev){if(ev.key==='Escape')sxClose();});

  /* hero: every few seconds a draft waits for approval, then is approved */
  var hto=$('#htoast'), htt=$('#htt'), htb=$('#htb'), HTX=['Reply to a new enquiry','Reminder for an unpaid invoice','Shortlist for the recruiter','Weekly figures for the team','A LinkedIn post for Thursday'], hti=0;
  function htCycle(){if(RM||!hfOn||d.hidden)return;htt.textContent=HTX[hti++%HTX.length];hto.classList.remove('ok');htb.textContent='Approve';hto.classList.add('show');
    setTimeout(function(){hto.classList.add('ok');htb.textContent='Approved';},1500);setTimeout(function(){hto.classList.remove('show');},3400);}
  if(!RM){setTimeout(htCycle,2600);setInterval(htCycle,7000);}

  /* accordions */
  $$('.acch').forEach(function(b){b.addEventListener('click',function(){var a=b.closest('.acc'),o=a.classList.toggle('open');b.setAttribute('aria-expanded',String(o));});});

  /* one smoothed scroll loop drives everything that follows the page */
  var sy=scrollY, nav=$('#nav'), h1=$('.hero h1'), mk=$('.hero .mark'),
      flow=$('.flow'), fl=$$('.fline i'), fs=$$('.fstep'), fo=$('.fnode.o'), trk=$('#trk'), howl=$('.how'), how=$$('.how li'),
      links=$$('.nav .mt'), ind=$('#ind'), secs=links.map(function(a){var h=a.getAttribute('data-sec');return h?$(h):null;}),
      wi=$$('.windex li'), cs=$$('.case'), pf=0, pt=0, act=-2, wact=-2;
  function frame(){
    /* do nothing while the page is still: the work below only matters when the scroll position changes */
    if(scrollY!==lastY||innerHeight!==lastH){lastY=scrollY;lastH=innerHeight;busy=70;}
    if(busy<=0){requestAnimationFrame(frame);return;} busy--;
    var vh=innerHeight;
    nav.classList.toggle('sc',scrollY>12);
    if(!RM)herostep(vh);
    var a=-1;secs.forEach(function(s,i){if(s&&s.getBoundingClientRect().top<vh*.42)a=i;});
    if(a!==act){act=a;links.forEach(function(l,i){l.classList.toggle('on',i===a);});
      if(a<0){ind.style.opacity=0;}else{ind.style.opacity=1;ind.style.width=links[a].offsetWidth+'px';ind.style.transform='translateX('+links[a].offsetLeft+'px)';}}
    var w=0;cs.forEach(function(c,i){if(c.getBoundingClientRect().top<vh*.5)w=i;});
    if(w!==wact){wact=w;wi.forEach(function(l,i){l.classList.toggle('on',i===w);});}
    if(flow){var r=flow.getBoundingClientRect(), t=clamp((vh*.82-r.top)/(vh*.5)); pf+=(t-pf)*(RM?1:.09);
    var a1=clamp(pf/.24), a2=clamp((pf-.74)/.24);
    fl[0].style.left=(a1*100)+'%';fl[0].style.opacity=(a1>.02&&a1<.98)?1:0;
    fl[1].style.left=(a2*100)+'%';fl[1].style.opacity=(a2>.02&&a2<.98)?1:0;
    fs.forEach(function(s,i){s.classList.toggle('on',pf>.26+i*.12);});
    fo.classList.toggle('on',pf>.97);}
    var r2=howl.getBoundingClientRect(), t2=clamp((vh*.86-r2.top)/(vh*.46)); pt+=(t2-pt)*(RM?1:.09);
    if(!SDA)trk.style.transform='scaleX('+pt.toFixed(4)+')';
    if(!RM&&stm){var pr=clamp((vh*.72-stm.getBoundingClientRect().top)/(vh*.5)),n=0;
      for(var k=0;k<stw.length;k++)if(pr>k/stw.length)n++;
      if(n!==litN){litN=n;stw.forEach(function(w,i){w.classList.toggle('lit',i<n);});}}
    how.forEach(function(l){var hr=l.getBoundingClientRect();l.classList.toggle('on',RM||hr.top+hr.height/2<vh*.6);});
    if(!RM)vz.forEach(function(s){var vr=s.parentNode.getBoundingClientRect();if(vr.bottom<-80||vr.top>vh+80)return;
      s.style.transform='translate3d(0,'+(((vr.top+vr.height/2)-vh/2)*-.045).toFixed(1)+'px,0)';});
    requestAnimationFrame(frame);}
  requestAnimationFrame(frame);
})();
</script>
<script>(function(){var d=document,fx=d.getElementById('fx');if(!fx)return;var f=d.getElementById('fxf'),m=d.getElementById('fxm'),last=null,
  TO="FORMEMAIL",ACT="FORMACTION",RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function open(brief,from){last=from;fx.hidden=false;d.documentElement.classList.add('sxlock');m.textContent='';
    if(brief)f.brief.value=brief;requestAnimationFrame(function(){fx.classList.add('open');});setTimeout(function(){f.name.focus();},RM?0:300);}
  function close(){fx.classList.remove('open');setTimeout(function(){fx.hidden=true;d.documentElement.classList.remove('sxlock');if(last)last.focus();},RM?0:300);}
  d.addEventListener('click',function(e){var a=e.target.closest('a[href="#contact"],a[href="/#contact"],[data-brief]');if(!a||a.closest('.fx'))return;
    e.preventDefault();open(a.getAttribute('data-brief')||'',a);});
  [].forEach.call(fx.querySelectorAll('[data-fclose]'),function(b){b.addEventListener('click',close);});
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!fx.hidden)close();});
  f.addEventListener('submit',function(e){e.preventDefault();
    if(!f.name.value.trim()||!/.+@.+[.].+/.test(f.email.value)){m.textContent='Please add a name and a work email.';return;}
    var t=[].map.call(f.querySelectorAll('[name=topic]:checked'),function(x){return x.value;}).join(', ');
    var body='Name: '+f.name.value+'\\nEmail: '+f.email.value+'\\nFirm: '+f.firm.value+'\\nInterested in: '+t+'\\nSource: '+f.source.value+'\\n\\n'+f.brief.value;
    if(ACT.indexOf('http')===0){fetch(ACT,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){
        m.textContent=r.ok?'Thank you. I will reply personally.':'Something went wrong. Please try again.';if(r.ok)f.reset();}).catch(function(){m.textContent='Something went wrong. Please try again.';});}
    else if(TO.indexOf('@')>0){location.href='mailto:'+TO+'?subject='+encodeURIComponent('Free review request')+'&body='+encodeURIComponent(body);m.textContent='Your email app opens with the message ready to send.';}
    else{m.textContent='The enquiry address is being set up. Please check back shortly.';}});
})();</script>
</body></html>"""

# services: each card has a closed face (index and title) and an open face (mark, title, text, points, page links)
SVC_LINKS = {"build": ["websites-and-online-shops"], "automate": ["ai-automation", "claude-consulting", "mcp-integrations"], "create": ["seo-geo"]}
_pg = {pg["slug"]: pg for pg in PAGES}
SVC_IMG = {"build": ("work-search.jpg", "Website"), "automate": ("shortlist.jpg", "AI tool, sample data"), "create": ("whatido.jpg", "Type and motion")}
what = "\n".join(
 '<div class="svc%s"><div class="card" tabindex="0" role="button" aria-expanded="%s">'
 '<div class="c-img"><img src="/media/%s" alt="" loading="lazy" decoding="async"><small>%s</small></div>'
 '<div class="c-min" aria-hidden="true"><span class="idx">%02d</span><span class="c-t">%s</span></div>'
 '<div class="c-max">%s<span class="pl">%s</span><h3>%s</h3><p>%s</p><ul class="ex">%s</ul><p class="c-links">%s</p></div>'
 '</div></div>'
 % (" act" if i == 0 else "", "true" if i == 0 else "false", SVC_IMG[m][0], e(SVC_IMG[m][1]), i + 1, e(a), mark(m), e(k), e(a), e(b),
    "".join("<li>%s</li>" % e(x) for x in EXAMPLES[m]),
    "".join('<a href="/%s/">%s</a>' % (s, e(_pg[s]["nav"])) for s in SVC_LINKS[m]))
 for i, (m, k, a, b) in enumerate(WHAT))
if EMAIL:
    MAILTO = "mailto:" + EMAIL + "?subject=" + quote("Free review request") + "&amp;body=" + quote("Business:\nWebsite:\nWhat takes the most time each week:\n")
    MAILLINE = '<a class="mail" href="mailto:%s">%s</a>' % (EMAIL, EMAIL)
else:
    MAILTO = "#contact"
    MAILLINE = '<p class="lead">Contact details will be added here shortly.</p>'

# footer: description, section links, service pages, contact, languages, the free tracker, and the "Ask AI" row
ASK_Q = ("Tell me about Loose Ends (houssem-gabsi.vercel.app), a studio run by Houssem Gabsi that builds websites, automation and "
         "content systems for established firms, and how it could help my business.")
ASK = [("ChatGPT", "https://chatgpt.com/?q="), ("Claude", "https://claude.ai/new?q="), ("Perplexity", "https://www.perplexity.ai/search?q=")]
def footer_html(home):
    sec = "".join('<a href="%s#%s">%s</a>' % (home, i, n) for i, n in
                  [("services","Services"),("work","Work"),("systems","Systems"),("process","Process"),("pricing","Pricing"),("questions","Questions")]) + '<a href="/blog/">Blog</a>'
    pgs = "".join('<a href="/%s/">%s</a>' % (pg["slug"], e(pg["nav"])) for pg in PAGES)
    contact = ('<a href="mailto:%s">%s</a>' % (EMAIL, EMAIL)) if EMAIL else '<a href="%s#contact">Request a free review</a>' % home
    ask = "".join('<a href="%s%s" target="_blank" rel="noopener">%s</a>' % (u, quote(ASK_Q), n) for n, u in ASK)
    return ('<footer class="ft"><div class="wrap"><div class="ftg">'
            '<div class="fta"><a class="brand" href="%s#top">Loose Ends</a><p>%s</p></div>'
            '<nav aria-label="Sections"><b>Sections</b>%s</nav>'
            '<nav aria-label="Services"><b>Services</b>%s</nav>'
            '<div class="ftc"><b>Contact</b>%s<span>English, français, العربية</span>'
            '<a href="/tools/stock-sales-production-tracker/">Free stock, sales and production tracker</a></div>'
            '</div><div class="askai"><b>Ask AI about this studio</b>%s</div></div><div class="ftbig" aria-hidden="true">Loose Ends</div></footer>') % (home or "", e(ABOUT), sec, pgs, contact, ask)
DEMOS = {}   # demo films removed from the Systems section at Houssem's request
def demo(name):
    if name not in DEMOS: return ""
    f, t, cap = DEMOS[name]
    return ('<figure class="demo"><video controls playsinline preload="none" poster="/media/%s.jpg" width="540" height="676">'
            '<source src="/media/%s.webm" type="video/webm"><source src="/media/%s-s.mp4" type="video/mp4"></video>'
            '</figure>') % (f, f, f)
# ── drawn panels for the work: bars and cells in door blue and ochre, one composition per piece. No photos. ──
def _r(j, x, y, w, h, fill="door", rx=3, extra=""):
    return '<rect class="d" style="--j:%d" x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"%s/>' % (
        j, x, y, w, h, rx, ("var(--%s)" % fill) if fill != "none" else "none", extra)
_OUT = ' stroke="rgba(27,32,28,.2)" stroke-width="1.2"'
def viz_roles():      # open roles entered once, appearing in a second place
    o = []
    for i, w in enumerate([180, 150, 168, 124, 172]):
        y = 104 + i * 58
        o.append(_r(i, 70, y, 180, 24))
        o.append('<line class="d" style="--j:%d" x1="262" y1="%g" x2="333" y2="%g" stroke="var(--ochre)" stroke-width="1.6" stroke-dasharray="3 5"/>' % (i + 3, y + 12, y + 12))
        o.append(_r(i + 5, 345, y, w, 24, "door" if i != 1 else "ochre"))
    return "".join(o)
def viz_tiles():      # a tile pattern, quarter circles meeting at the corners
    o, s, x0, y0 = [], 80, 57.5, 78
    for r in range(4):
        for c in range(6):
            x, y = x0 + c * s, y0 + r * s
            k = (r % 2) * 2 + (c % 2)
            dpath = {0: "M%g,%g L%g,%g A%g,%g 0 0 0 %g,%g Z" % (x + s, y + s, x, y + s, s, s, x + s, y),
                     1: "M%g,%g L%g,%g A%g,%g 0 0 0 %g,%g Z" % (x, y + s, x, y, s, s, x + s, y + s),
                     2: "M%g,%g L%g,%g A%g,%g 0 0 0 %g,%g Z" % (x + s, y, x + s, y + s, s, s, x, y),
                     3: "M%g,%g L%g,%g A%g,%g 0 0 0 %g,%g Z" % (x, y, x + s, y, s, s, x, y + s)}[k]
            col = "ochre" if (r, c) in [(1, 2), (1, 3), (2, 2), (2, 3)] else "door"
            o.append('<rect x="%g" y="%g" width="%g" height="%g" fill="none"%s/>' % (x, y, s, s, _OUT))
            o.append('<path class="d" style="--j:%d" d="%s" fill="var(--%s)"/>' % (r + c, dpath, col))
    return "".join(o)
def viz_booking():    # one phone screen: a schedule, one class chosen, one button
    o = ['<rect x="187" y="40" width="221" height="396" rx="28" fill="var(--wall)"%s/>' % _OUT, _r(0, 211, 72, 96, 12), _r(1, 211, 92, 58, 7, "sand")]
    for i in range(4):
        y = 124 + i * 58
        sel = i == 1
        o.append('<rect class="d" style="--j:%d" x="207" y="%g" width="181" height="46" rx="8" fill="%s"%s/>' % (i + 2, y, "var(--door)" if sel else "none", "" if sel else _OUT))
        o.append(_r(i + 3, 219, y + 13, 44, 8, "wall" if sel else "door"))
        o.append(_r(i + 3, 219, y + 27, 74, 6, "sand"))
        o.append('<circle class="d" style="--j:%d" cx="366" cy="%g" r="7" fill="%s"%s/>' % (i + 4, y + 23, "var(--ochre)" if sel else "none", "" if sel else _OUT))
    o.append(_r(8, 207, 372, 181, 38, "ochre", 19))
    return "".join(o)
def viz_week():       # the same working week, repeated
    o = ['<line x1="62" y1="388" x2="533" y2="388" stroke="rgba(27,32,28,.2)" stroke-width="1.2"/>']
    for d in range(7):
        x = 70 + d * 66
        if d > 4:
            o.append('<rect x="%g" y="92" width="46" height="282" rx="3" fill="none"%s/>' % (x, _OUT)); continue
        o += [_r(d, x, 92, 46, 64), _r(d + 1, x, 164, 46, 34, "ochre"), _r(d + 2, x, 206, 46, 96), _r(d + 3, x, 310, 46, 64, "none", 3, _OUT)]
    return "".join(o)
def viz_rank():       # candidates ranked, each score with its reasoning beside it
    o = []
    for i, w in enumerate([330, 286, 250, 196, 150, 96]):
        y = 86 + i * 54
        o.append(_r(i, 70, y, w, 20, "door" if i else "ochre"))
        o.append(_r(i + 1, 70, y + 27, w * .62, 5, "sand"))
        o.append('<circle class="d" style="--j:%d" cx="505" cy="%g" r="13" fill="%s"%s/>' % (i + 2, y + 13, "var(--ochre)" if i == 0 else "none", "" if i == 0 else _OUT))
    return "".join(o)
def viz_zone():       # a price line, the entry zone and the stop level
    pts = [(70, 300), (112, 284), (150, 310), (196, 252), (238, 268), (282, 206), (324, 228), (368, 170), (412, 196), (458, 138), (525, 156)]
    return ('<line x1="70" y1="92" x2="70" y2="388" stroke="rgba(27,32,28,.2)" stroke-width="1.2"/><line x1="70" y1="388" x2="525" y2="388" stroke="rgba(27,32,28,.2)" stroke-width="1.2"/>'
            + _r(0, 70, 236, 455, 62, "ochre", 0, ' fill-opacity=".22"')
            + '<line class="d" style="--j:2" x1="70" y1="338" x2="525" y2="338" stroke="var(--ochre)" stroke-width="1.6" stroke-dasharray="4 6"/>'
            + '<polyline class="draw" pathLength="1" points="%s" fill="none" stroke="var(--door)" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>' % " ".join("%d,%d" % p for p in pts)
            + '<circle class="d" style="--j:12" cx="525" cy="156" r="7" fill="var(--door)"/>')
def viz_law():        # one site in three languages, a page per area of law, one tap to write
    o = ['<rect x="90" y="70" width="415" height="336" rx="12" fill="var(--wall)" stroke="rgba(27,32,28,.2)" stroke-width="1.2"/>']
    for k, (x, on) in enumerate([(116, True), (170, False), (224, False)]):
        o.append(_r(k, x, 92, 44, 22, "door" if on else "none", 11, "" if on else ' stroke="rgba(27,32,28,.25)" stroke-width="1.2"'))
    o.append(_r(3, 116, 138, 180, 14, "door"))
    for i in range(5):
        y = 176 + i * 38
        o.append(_r(4 + i, 116, y, 260 - (i % 3) * 40, 24, "none", 6, ' stroke="rgba(27,32,28,.22)" stroke-width="1.2"'))
        o.append(_r(4 + i, 128, y + 9, 90 - (i % 2) * 24, 6, "sand", 3))
    o.append(_r(10, 395, 176, 86, 86, "ochre", 10))
    o.append(_r(11, 395, 352, 86, 30, "door", 15))
    return "".join(o)
VIZ = [viz_roles, viz_tiles, viz_booking, viz_law, viz_week, viz_rank, viz_zone]
SHOTS = {0: ("work-search.jpg", "web", 751, 340, "Website. Executive search firm, Washington D.C."),
         2: ("work-yoga.jpg", "phone", 600, 1186, "Booking app in French and English. Yoga studio."),
         5: ("work-vero.jpg", "web", 1200, 750, "Vero. Recruiting software, own product."),
         6: ("work-zonedinout.jpg", "web", 1200, 750, "ZonedInOut. Market analytics, own product.")}
def viz(i):
    k = i % len(VIZ)
    if k in SHOTS:
        f, kind, w, h, cap = SHOTS[k]
        return ('<figure class="cviz shot %s"><div class="dev"><img src="/media/%s" width="%d" height="%d" alt="%s" loading="lazy" decoding="async"></div>'
                '<figcaption class="flab"><span>Fig. %02d</span>%s</figcaption></figure>' % (kind, f, w, h, e(cap), sorted(SHOTS).index(k) + 1, e(cap)))
    return '<div class="cviz" aria-hidden="true"><svg viewBox="0 0 595 476">%s</svg></div>' % VIZ[k]()
from work import WORKPAGES
def visit(c, i=0):
    return '<p class="clink"><a class="tl" href="/work/%s/">Read the case</a></p>' % WORKPAGES[i]["slug"]
cases = "\n".join(
 ('<p class="lab sublab">%s</p>\n' % e(PRODUCTS_LABEL) if i == len(CASES) else "") +
 """<article class="case" id="case-%d">
  <div class="ctext"><p class="meta">%s</p><h3>%s</h3><p class="did">%s</p><p class="proof">%s</p>%s</div>
  %s
 </article>""" % (i, e(c["kind"]), e(c["who"]), e(c["did"]), e(c["now"]), visit(c, i), viz(i))
 for i,c in enumerate(WORK))

# ── navigation: a bar with four menus that open into a large panel, on every page ──
import glob as _glob
def nav_html(home):
    H = home or ""
    pg = {x["slug"]: x for x in PAGES}
    svc = ""
    for m, k, t, d in WHAT:
        first = SVC_LINKS[m][0]
        items = "".join('<li><a href="/%s/">%s</a></li>' % (SVC_LINKS[m][j % len(SVC_LINKS[m])], e(x)) for j, x in enumerate(EXAMPLES[m][:5]))
        svc += ('<div class="mcol"><div class="mcard"><h3>%s</h3><p>%s</p><a class="btn sm" href="/%s/">Explore %s</a></div>'
                '<p class="mlab">Includes</p><ul class="mlist">%s</ul></div>') % (e(t), e(d), first, e(k.lower()), items)
    wl = "".join('<li><a href="/work/%s/"><b>%s</b><span>%s</span></a></li>' % (w["slug"], e(c["who"]), e(c["kind"])) for c, w in list(zip(WORK, WORKPAGES)))
    wc = "".join(('<a class="mwork" href="/work/%s/">%s<span class="mstat"><b>%s</b><small>%s</small></span><small class="mkind">%s</small></a>')
                 % (WORKPAGES[i]["slug"], viz(i), e(WORKPAGES[i]["stats"][0][0]), e(WORKPAGES[i]["stats"][0][1]), e(WORK[i]["kind"])) for i in (0, 2))
    ap = [("Start here", "Free review", "A one-page review of where the firm loses time. No call required.", H + "#contact"),
          ("Prove it", "Systems audit", "The first fixes ranked by what they return, credited toward the build.", H + "#process"),
          ("Build it", "One fixed price", "Each build at one price, agreed in writing before work begins.", H + "#pricing"),
          ("Keep it running", "Ongoing support", "Changes and new routines as the firm grows. Optional.", H + "#pricing")]
    apc = "".join('<a class="mstep" href="%s"><small>%s</small><h3>%s</h3><p>%s</p><i aria-hidden="true">&rarr;</i></a>' % (u, e(a), e(b), e(c)) for a, b, c, u in ap)
    posts = []
    for f in sorted(_glob.glob("posts/*.json")): posts += json.load(open(f))
    feat = posts[-1] if posts else None
    guides = "".join('<li><a href="/%s/">%s</a></li>' % (x["slug"], e(x["nav"])) for x in PAGES)
    featc = ('<a class="mfeat" href="/blog/%s/">%s<small>New</small><h3>%s</h3><p>%s</p><i aria-hidden="true">&rarr;</i></a>'
             % (feat["slug"], scene(4), e(feat["h1"]), e(feat["desc"]))) if feat else ""
    mob = "".join('<a href="%s">%s</a>' % (u, n) for u, n in [(H + "#services", "Services"), (H + "#work", "Work"), (H + "#systems", "Systems"),
                  (H + "#process", "Process"), (H + "#pricing", "Pricing"), (H + "#questions", "Questions"), ("/blog/", "Blog")])
    return ('<header class="nav" id="nav">\n  <a class="brand" href="%s#top">Loose Ends</a>\n'
            '  <nav aria-label="Main"><button type="button" class="mt" data-m="m1" data-sec="#services" aria-expanded="false">Services<i></i></button>'
            '<button type="button" class="mt" data-m="m2" data-sec="#work" aria-expanded="false">Work<i></i></button>'
            '<button type="button" class="mt" data-m="m3" data-sec="#process" aria-expanded="false">Approach<i></i></button>'
            '<button type="button" class="mt" data-m="m4" data-sec="#questions" aria-expanded="false">Resources<i></i></button><i class="ind" id="ind"></i></nav>\n'
            '  <a class="btn sm" href="%s#contact">Free review</a>\n'
            '  <button type="button" class="burger" data-m="mob" aria-label="Menu" aria-expanded="false"><span></span><span></span></button>\n</header>\n'
            '<div class="mm" id="mm" hidden>'
            '<div class="mp mp-svc" id="m1">%s</div>'
            '<div class="mp mp-work" id="m2"><div><p class="mlab">Selected work</p><ul class="mwl">%s</ul></div><div><p class="mlab">Cases <a href="%s#work">All work</a></p><div class="mwc">%s</div></div></div>'
            '<div class="mp mp-ap" id="m3"><div class="msteps">%s</div><p class="mfoot"><a href="%s#process">How an engagement works &rarr;</a><a href="%s#pricing">Pricing &rarr;</a></p></div>'
            '<div class="mp mp-res" id="m4"><div><ul class="mres"><li><a href="/blog/"><b>Blog</b><span>Notes on AI assistants, connections, automation and AI visibility</span></a></li>'
            '<li><a href="/tools/stock-sales-production-tracker/"><b>Free tracker</b><span>Stock, sales and production, for product businesses</span></a></li>'
            '<li><a href="%s#questions"><b>Questions</b><span>What firms ask before they start</span></a></li></ul>'
            '<p class="mlab">Guides</p><ul class="mlist">%s</ul></div>%s</div>'
            '<div class="mp mp-mob" id="mob">%s<a class="btn" href="%s#contact">Request a free review</a></div>'
            '</div>%s') % (H, H, svc, wl, H, wc, apc, H, H, H, guides, featc, mob, H, NAV_JS)
NAV_JS = """<script>(function(){var d=document,nav=d.getElementById('nav'),mm=d.getElementById('mm');if(!nav||!mm)return;
var ts=[].slice.call(nav.querySelectorAll('[data-m]')),cur=null,tm=0,fine=matchMedia('(hover:hover) and (pointer:fine)').matches&&innerWidth>860;
function sync(){ts.forEach(function(t){t.setAttribute('aria-expanded',String(t.getAttribute('data-m')===cur));});}
function show(id){clearTimeout(tm);if(cur===id)return;cur=id;mm.hidden=false;nav.classList.add('mopen');
  [].forEach.call(mm.querySelectorAll('.mp'),function(p){p.classList.toggle('on',p.id===id);});sync();requestAnimationFrame(function(){mm.classList.add('open');});}
function hide(){if(!cur)return;cur=null;sync();mm.classList.remove('open');nav.classList.remove('mopen');tm=setTimeout(function(){if(!cur)mm.hidden=true;},320);}
ts.forEach(function(t){var id=t.getAttribute('data-m');t.addEventListener('click',function(){if(cur===id)hide();else show(id);});
  if(fine&&t.classList.contains('mt'))t.addEventListener('mouseenter',function(){show(id);});});
if(fine){nav.addEventListener('mouseleave',function(e){if(!mm.contains(e.relatedTarget)){clearTimeout(tm);tm=setTimeout(hide,200);}});
  mm.addEventListener('mouseleave',function(e){if(!nav.contains(e.relatedTarget)){clearTimeout(tm);tm=setTimeout(hide,200);}});
  mm.addEventListener('mouseenter',function(){clearTimeout(tm);});}
d.addEventListener('keydown',function(e){if(e.key==='Escape')hide();});
d.addEventListener('click',function(e){if(cur&&!nav.contains(e.target)&&!mm.contains(e.target))hide();});
mm.addEventListener('click',function(e){if(e.target.closest('a'))hide();});
addEventListener('scroll',function(){if(cur&&!fine)return;if(cur&&fine&&scrollY>0&&!mm.matches(':hover'))hide();},{passive:true});})();</script>"""
windex = "\n".join('<li><a href="#case-%d">%s<small>%s</small></a></li>' % (i, e(c["who"]), e(c["kind"])) for i,c in enumerate(WORK))
from scenes import scene
import re as _re2
SYS_POST = ["automate-enquiry-follow-up", "ai-candidate-screening-with-reasoning", "content-system-one-idea-a-week-of-posts",
            "interview-notes-to-client-report", "claude-skills-for-business", "claude-setup-for-teams", "booking-confirmation-reminder-automation",
            "automate-invoice-reminders", "ai-client-onboarding-automation", "automate-weekly-reporting", "shopify-etsy-inventory-sync",
            "substack-newsletter-automation", "content-system-one-idea-a-week-of-posts", "meeting-notes-to-crm-actions",
            "ai-document-filing-automation", "generative-engine-optimization-geo"]
SYS_PRICE = ["Automation", "Automation", "Brand and content", "Automation", "AI assistant setup", "AI assistant setup", "Automation", "Automation", "Automation",
             "Automation", "Automation", "Brand and content", "Brand and content", "Automation", "Applications and integrations", "Websites and online shops"]
_PR = {n: (v, u) for n, v, u, d in PRICING}
def _tools(dd):
    t = dd.replace("Works with ", "").rstrip(".")
    return [x.strip()[:1].upper() + x.strip()[1:] for x in _re2.split(r",| and ", t) if x.strip()]
def sys_detail(i, a, c, dd):
    v, u = _PR[SYS_PRICE[i]]
    price = ("from %s" % v) if u == "from" else v
    return ('<div class="sdet" hidden><p class="sd-txt">%s</p>'
            '<p class="sd-lab">Works with</p><p class="sd-chips">%s</p>'
            '<div class="sd-row"><p class="sd-price"><span>%s</span><b>%s</b></p>'
            '<p class="sd-cta"><a class="btn" href="%s">Request a free review</a><a class="tl" href="/blog/%s/">Read the guide</a></p></div></div>'
            % (e(c), "".join("<i>%s</i>" % e(x) for x in _tools(dd)), e(SYS_PRICE[i]), e(price), MAILTO, SYS_POST[i]))
systems = "\n".join(
 '<article class="stile" tabindex="0" role="button" aria-haspopup="dialog" aria-label="%s. Show details">%s<h3>%s</h3><p class="swith">%s</p><span class="smore" aria-hidden="true">+</span>%s</article>'
 % (e(a), scene(15 if i == 4 else (i if i < 4 else i - 1)), e(a), e(dd.replace("Works with ", "").rstrip(".")), sys_detail(i, a, c, dd))
 for i,(a,b,c,dd) in enumerate(SYSTEMS))
faq = "\n".join(
 '<div class="acc q%s"><h3><button type="button" class="acch" aria-expanded="%s"><span>%s</span><i class="pm2"></i></button></h3>'
 '<div class="accb"><div class="acci"><div><p>%s</p></div></div></div></div>'
 % (" open" if i==0 else "", "true" if i==0 else "false", e(q), e(a)) for i,(q,a) in enumerate(FAQ))

_hw = HEAD.split()
HEAD_HTML = " ".join('<span%s style="--w:%d">%s</span>' % (' class="hl"' if i >= len(_hw)-HEAD_ACCENT else "", i, e(w)) for i,w in enumerate(_hw))
HTML = (HTML.replace("HEADLINE", HEAD_HTML).replace("INTROHERE", e(INTRO)).replace("HEROEYEBROW", e(HERO_EYEBROW)).replace("HEROPROOF", "".join("<li>%s</li>" % e(x) for x in HERO_PROOF)).replace("FOOTLINKS", "".join('<a href="/%s/">%s</a>' % (pg["slug"], e(pg["nav"])) for pg in PAGES)).replace("WEEKHERE", WEEK)
            .replace("COUNTERTXT", e(COUNTER_TEXT)).replace("HEROBTN", e(HERO_BTN)).replace("HEROLINK", e(HERO_LINK)).replace("HEROTOOLS", '<span class="htrack">%s</span>' % ("".join("<i>%s</i>" % e(t) for t in HERO_TOOLS) * 2)).replace("PRILABEL", e(PRICING_LABEL)).replace("PRIHEAD", e(PRICING_HEAD)).replace("PRIINTRO", e(PRICING_INTRO)).replace("PRICESHERE", "".join('<div class="price%s"><h3>%s</h3><p class="pr">%s<b>%s</b>%s</p><p>%s</p></div>' % (" free" if v == "Free" else "", e(n), ('<small>%s</small>' % e(u)) if u == "from" else "", e(v), ('<small>%s</small>' % e(u)) if u and u != "from" else "", e(d)) for n, v, u, d in PRICING)).replace("P2HEAD", e(PANEL2_HEAD)).replace("P2TEXT", e(PANEL2_TEXT))
            .replace("WEEKNOTE", e(WEEK_NOTE)).replace("STMTLINK", e(STATEMENT_LINK)).replace("WORKLABEL", e(WORK_LABEL)).replace("WORKHEAD", e(WORK_HEAD))
            .replace("SERVLABEL", e(SERVICES_LABEL)).replace("SERVHEAD", e(SERVICES_HEAD)).replace("SYSLABEL", e(SYSTEMS_LABEL)).replace("SYSHEAD", e(SYSTEMS_HEAD))
            .replace("SYSNOTE", e(SYSTEMS_NOTE) % ('<a class="tl" href="/tools/stock-sales-production-tracker/">%s</a>' % e(SYSTEMS_NOTE_LINK)))
            .replace("CAPLABEL", e(CAPACITY_LABEL)).replace("CAPHEAD", e(CAPACITY_HEAD)).replace("CAPINTRO", e(CAPACITY_INTRO))
            .replace("ENQLABEL", e(ENQUIRY_LABEL)).replace("ENQHEAD", e(ENQUIRY_HEAD)).replace("ENQINTRO", e(ENQUIRY_INTRO))
            .replace("COMLABEL", e(COMMIT_LABEL)).replace("COMHEAD", e(COMMIT_HEAD)).replace("PROLABEL", e(PROCESS_LABEL)).replace("PROHEAD", e(PROCESS_HEAD)).replace("PROINTRO", e(PROCESS_INTRO))
            .replace("FAQLABEL", e(FAQ_LABEL)).replace("FAQHEAD", e(FAQ_HEAD)).replace("CLOSEHEAD", e(CLOSE_HEAD)).replace("CLOSETEXT", e(CLOSE_TEXT)).replace("CLOSEBTN", e(CLOSE_BTN)).replace("CLOSENOTE", e(CLOSE_NOTE))
            .replace("DAYSHERE", DAYLBL).replace("HOURSCOL", HOURS_COL).replace("WHATHERE", what)
            .replace("CASESHERE", cases).replace("WINDEXHERE", windex).replace("HOWHERE", how)
            .replace("AGENTSHERE", agents).replace("CONNECTSHERE", connects).replace("MAILTOHERE", MAILTO).replace("MAILLINE", MAILLINE).replace("FOOTERHERE", footer_html("")).replace("NAVBARHERE", nav_html("")).replace("STMTHERE", " ".join('<span style="--i:%d">%s</span>' % (i, e(w)) for i, w in enumerate(STATEMENT.split()))).replace("CTANOTE", e(CTA_NOTE)).replace("CTACONNECT", e(CTA_CONNECT)).replace("DAYHOURS", json.dumps(DAY_HOURS)).replace("CONNINTRO", e(CONNECT_INTRO)).replace("CONNLABEL", e(CONNECT_LABEL)).replace("ANYNOTE", e(ANY_NOTE)).replace("CONNHEAD", e(CONNECT_HEAD)).replace("CONNNOTE", e(CONNECT_NOTE)).replace("FLOWHERE", flow).replace("RULESHERE", rules).replace("SYSHERE", systems).replace("STUDIOLABEL", e(STUDIO_LABEL)).replace("STUDIOHEAD", e(STUDIO_HEAD)).replace("STUDIOINTRO", e(STUDIO_INTRO))
            .replace("STUDIOSTEPS", "".join('<li><b>%s</b><p>%s</p></li>' % (e(a), e(b)) for a, b in STUDIO_STEPS)).replace("TOOLSLABEL", e(TOOLS_LABEL)).replace("TOOLSHEAD", e(TOOLS_HEAD)).replace("TOOLSINTRO", e(TOOLS_INTRO))
            .replace("TOOLSHERE", "".join('<article class="tcard"><p class="tst"><i></i>%s</p><h3>%s</h3><p class="ttx">%s</p><a class="tl" href="%s" target="_blank" rel="noopener">%s<span aria-hidden="true"> &#8599;</span></a></article>' % (e(TOOLS_STATUS), e(n), e(t), e(u), e(TOOLS_LINK_TEXT)) for n, t, u in TOOLS)).replace("FAQHERE", faq).replace("ENSOHERE", HEROMARK).replace("LDHERE", LD).replace("OGTITLEHERE", e(OG_TITLE)).replace("OGDESCHERE", e(OG_DESC)).replace("OGALTHERE", e(OG_ALT)).replace("TITLEHERE", e(TITLE)).replace("DESCHERE", e(DESC)).replace("SITEHERE", SITE).replace("HOURSVAL", str(HOURS)))
HTML = HTML.replace("DIVHERE", "").replace("FORMEMAIL", EMAIL).replace("FORMACTION", FORM_ACTION)   # the animated cell dividers are removed in the v2 structure
TRY_JS = '<script>(function(){\n  var D=[{"k": "An enquiry", "from": "Sara M., by email", "msg": "Hello, do you have a room for two from 14 to 16 March? Is breakfast included?", "steps": ["Message read", "Calendar checked: a double room is free from 14 to 16 March", "Reply drafted in your tone"], "draft": "Hello Sara, yes, a double room is free from 14 to 16 March, and breakfast is included. Shall I hold it for you until tomorrow evening?", "done": ["Reply sent", "Room held in your calendar until tomorrow, 20:00"]}, {"k": "A late invoice", "from": "Accounting tool", "msg": "Invoice 0412 is 14 days overdue. The first reminder had no answer.", "steps": ["Unpaid invoice found", "History checked: one reminder sent, no reply", "Second reminder drafted, polite and short"], "draft": "Hello, a quick reminder that invoice 0412 is now two weeks overdue. You can pay it in one click with the link below. Thank you.", "done": ["Reminder sent with the payment link", "Next check set for Friday"]}, {"k": "A new booking", "from": "Booking page", "msg": "New booking: Tuesday at 18:30, one place in the evening class.", "steps": ["Booking received", "Place confirmed in the schedule", "Confirmation drafted"], "draft": "Your place is booked for Tuesday at 18:30. You will get a reminder the day before. See you there.", "done": ["Confirmation sent", "Reminder set for Monday at 18:30"]}], box=document.querySelector(\'.trybox\'); if(!box)return;\n  var tabs=[].slice.call(document.querySelectorAll(\'.tt\')), T=[], cur=0, started=false;\n  function q(c){return box.querySelector(c)}\n  function clear(){T.forEach(clearTimeout);T=[];}\n  function later(f,ms){T.push(setTimeout(f,ms));}\n  function li(txt,n){var l=document.createElement(\'li\');l.textContent=txt;if(n)l.setAttribute(\'data-n\',n);return l;}\n  function run(i){clear();cur=i;var d=D[i];\n    tabs.forEach(function(t,k){t.classList.toggle(\'on\',k===i);t.setAttribute(\'aria-pressed\',k===i?\'true\':\'false\');});\n    q(\'.tb-from\').textContent=d.from;q(\'.tb-text\').textContent=d.msg;\n    var st=q(\'.tb-steps\'),dn=q(\'.tb-done\'),dr=q(\'.tb-draft\');st.innerHTML=\'\';dn.innerHTML=\'\';dr.classList.remove(\'in\',\'sent\');dr.querySelector(\'small\').textContent=\'Draft, waiting for your OK\';\n    q(\'.tb-draft p\').textContent=d.draft;\n    d.steps.forEach(function(x,k){var l=li(x,\'0\'+(k+1));st.appendChild(l);later(function(){l.classList.add(\'in\')},700+k*900);});\n    later(function(){dr.classList.add(\'in\');},700+d.steps.length*900+200);}\n  tabs.forEach(function(t,k){t.addEventListener(\'click\',function(){run(k)});});\n  q(\'.tb-ok\').addEventListener(\'click\',function(){var d=D[cur],dr=q(\'.tb-draft\'),dn=q(\'.tb-done\');dr.classList.add(\'sent\');dr.querySelector(\'small\').textContent=\'Approved by you\';dn.innerHTML=\'\';\n    d.done.forEach(function(x,k){var l=li(x);dn.appendChild(l);later(function(){l.classList.add(\'in\')},150+k*500);});});\n  q(\'.tb-no\').addEventListener(\'click\',function(){var p=q(\'.tb-draft p\');p.setAttribute(\'contenteditable\',\'true\');p.focus();});\n  q(\'.tb-from\').textContent=D[0].from;q(\'.tb-text\').textContent=D[0].msg;\n  if(\'IntersectionObserver\' in window){var io=new IntersectionObserver(function(es){if(es[0].isIntersecting&&!started){started=true;io.disconnect();run(0);}},{threshold:.35});io.observe(box);}\n  else run(0);\n})();</script>\n'
FILMS_JS = "\n<script>(function(){\n  var fs=[].slice.call(document.querySelectorAll('.film'));\n  function play(f){var v=f.querySelector('video');try{v.currentTime=0}catch(e){}var p=v.play();f.classList.add('playing');\n    if(p&&p.catch)p.catch(function(){f.classList.remove('playing')});}\n  fs.forEach(function(f){var v=f.querySelector('video');\n    f.querySelector('.fplay').addEventListener('click',function(){play(f)});\n    v.addEventListener('click',function(){if(v.paused)play(f);else{v.pause();f.classList.remove('playing')}});\n    v.addEventListener('ended',function(){f.classList.remove('playing')});});\n  if(!('IntersectionObserver' in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;\n  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting&&en.intersectionRatio>.6){io.unobserve(en.target);play(en.target)}})},{threshold:[.6]});\n  fs.forEach(function(f){io.observe(f)});\n})();</script>\n</body></html>"
HTML = HTML[:HTML.rindex("</body></html>")] + TRY_JS + FILMS_JS.strip() + "\n"
open("../index.html","w").write(HTML)
open("../llms.txt","w").write(LLMS)
open("../index.md","w").write(PAGE_MD)

# ── search pages: one per service, sharing the home page's styles ──
import os, datetime
STYLE = HTML[HTML.index("<style>")+7:HTML.index("</style>")]
LP_CSS = """
.lphero{padding:clamp(48px,9vh,110px) 0 clamp(28px,5vh,56px)}
.crumb{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft);margin-bottom:clamp(20px,3.4vh,36px)}
.crumb a{color:inherit;text-decoration:none} .crumb i{font-style:normal;margin:0 10px;color:var(--sand)}
.lph1{font-size:clamp(2.2rem,5.6vw,5rem);line-height:.98;letter-spacing:-.034em;max-width:18ch;text-wrap:balance;
  font-variation-settings:"opsz" 144,"SOFT" 36,"WONK" 1}
.lplead{margin-top:clamp(22px,4vh,40px);max-width:58ch;font-size:clamp(18px,1.5vw,22px);line-height:1.5;color:var(--ink)}
.lphero .cta{opacity:1;animation:none;margin-top:clamp(24px,4vh,36px)} .lphero .cta-note{opacity:1;animation:none}
.lpshort{max-width:900px;grid-template-columns:1fr 1fr;gap:10px 32px;margin-top:clamp(28px,5vh,48px);font-size:16px}
.lp section{padding:clamp(44px,7vh,88px) 0}
.lp section p{max-width:64ch;margin-top:16px;font-size:clamp(16.5px,1.2vw,18.5px)}
.lp section p + p{margin-top:14px}
.lp .pts{list-style:none;max-width:70ch;margin-top:20px;display:grid;gap:12px;font-size:clamp(16px,1.15vw,18px)}
.lp .pts li{padding-left:22px;position:relative}
.lp .pts li::before{content:"";position:absolute;left:0;top:.72em;width:10px;height:2px;background:var(--ochre)}
.lpfaq{margin-top:clamp(24px,4vh,40px);display:grid;gap:0;max-width:860px;border-bottom:1px solid var(--sand)}
.lpfaq > div{border-top:1px solid var(--sand);padding:clamp(20px,3vh,28px) 0}
.lpfaq h3{font-size:clamp(1.14rem,1.6vw,1.42rem);letter-spacing:-.018em;line-height:1.2}
.lp .lpfaq p{margin-top:10px;color:var(--ink-soft)}
.rel{display:flex;flex-wrap:wrap;gap:12px 28px;margin-top:24px}
@media(max-width:700px){.lpshort{grid-template-columns:1fr}}
"""
def lp_block(x):
    if isinstance(x, (list, tuple)):
        return '<ul class="pts">%s</ul>' % "".join("<li>%s</li>" % e(i) for i in x)
    return "<p>%s</p>" % e(x)
BYSLUG = {pg["slug"]: pg for pg in PAGES}
NAVLINKS = "".join('<a href="/%s/">%s</a>' % (pg["slug"], e(pg["nav"])) for pg in PAGES)
for pg in PAGES:
    url = SITE + pg["slug"] + "/"
    ptitle = pg["title"] + " | Loose Ends"
    ld = json.dumps({"@context":"https://schema.org","@graph":[
      {"@type":"WebPage","@id":url+"#webpage","url":url,"name":ptitle,"description":pg["desc"],"inLanguage":"en",
       "isPartOf":{"@id":SITE+"#website"},"about":{"@id":url+"#service"},"breadcrumb":{"@id":url+"#breadcrumb"}},
      {"@type":"BreadcrumbList","@id":url+"#breadcrumb","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Loose Ends","item":SITE},
        {"@type":"ListItem","position":2,"name":pg["nav"],"item":url}]},
      {"@type":"Service","@id":url+"#service","name":pg["title"],"description":pg["desc"],"serviceType":pg["nav"],
       "provider":{"@type":"ProfessionalService","@id":SITE+"#studio","name":"Loose Ends","url":SITE},
       "areaServed":["United States","Europe"]},
      {"@type":"FAQPage","@id":url+"#faq","isPartOf":{"@id":url+"#webpage"},"mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in pg["faq"]]},
    ]}, ensure_ascii=False, indent=1)
    body = "".join('<section><div class="wrap"><h2>%s</h2>%s</div></section>\n' % (e(h), "".join(lp_block(x) for x in blocks)) for h, blocks in pg["sections"])
    faqh = "".join("<div><h3>%s</h3><p>%s</p></div>" % (e(q), e(a)) for q,a in pg["faq"])
    rel = "".join('<a class="tl" href="/%s/">%s</a>' % (r, e(BYSLUG[r]["nav"])) for r in pg["related"])
    doc = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="author" content="Houssem Gabsi">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="theme-color" content="#E9E7DE">
<link rel="canonical" href="%(url)s">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:site_name" content="Loose Ends">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="%(url)s">
<meta property="og:type" content="website">
<meta property="og:title" content="%(ogtitle)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:image" content="%(site)sog.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">
%(ld)s
</script>
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%(style)s%(lpcss)s</style></head><body class="lp">
%(navbar)s
<main>
<div class="lphero"><div class="wrap">
  <p class="crumb"><a href="/">Loose Ends</a><i>/</i>%(nav)s</p>
  <h1 class="lph1">%(h1)s</h1>
  <p class="lplead">%(lead)s</p>
  <div class="cta"><a class="btn big2" href="%(mailto)s">Request a free review</a><a class="tl" href="/#work">See the work</a></div>
  <p class="cta-note">%(ctanote)s</p>
  <ul class="ex lpshort">%(short)s</ul>
</div></div>
%(body)s<section><div class="wrap"><h2>Questions</h2><div class="lpfaq">%(faq)s</div></div></section>
<section><div class="wrap"><h2>Related services</h2><div class="rel">%(rel)s</div></div></section>
<section class="close" id="contact"><div class="wrap">
  <h2>%(closehead)s</h2>
  <p class="lead">%(closetext)s</p>
  <a class="btn big" href="%(mailto)s">%(closebtn)s</a>
  <p class="cnote">%(closenote)s</p>
  %(mailline)s
</div></section>
</main>
%(footer)s
<div class="fx" id="fx" hidden>
  <div class="fx-bg" data-fclose></div>
  <form class="fx-card" id="fxf" role="dialog" aria-modal="true" aria-labelledby="fx-t" novalidate>
    <button type="button" class="sx-x" data-fclose aria-label="Close">&times;</button>
    <p class="lab">Free review</p>
    <h2 id="fx-t">Tell me about your business.</h2>
    <p class="fx-sub">I'll send back a free one-page review with the first three things I'd fix. You'll hear from me personally.</p>
    <div class="fx-row"><label>Name<input name="name" autocomplete="name" required></label><label>Work email<input name="email" type="email" autocomplete="email" required></label></div>
    <label>Business<input name="firm" autocomplete="organization"></label>
    <fieldset><legend>Interested in</legend><div class="fx-chips">
      <label><input type="checkbox" name="topic" value="Websites and online shops"><span>Websites and online shops</span></label>
      <label><input type="checkbox" name="topic" value="Automation"><span>Automation</span></label>
      <label><input type="checkbox" name="topic" value="AI assistant setup"><span>AI assistant and skills</span></label>
      <label><input type="checkbox" name="topic" value="Connections"><span>Connections</span></label>
      <label><input type="checkbox" name="topic" value="Brand and content"><span>Brand and content</span></label>
      <label><input type="checkbox" name="topic" value="Not sure yet"><span>Not sure yet</span></label>
    </div></fieldset>
    <label>What takes up most of your week?<textarea name="brief" rows="4"></textarea></label>
    <label>How did you find Loose Ends? <small>Optional</small><select name="source"><option value="">Select one</option><option>Search</option><option>An AI assistant</option><option>LinkedIn</option><option>A referral</option><option>Other</option></select></label>
    <div class="fx-foot"><p class="fx-msg" id="fxm" role="status"></p><button type="submit" class="btn">Send</button></div>
  </form>
</div>
<script>(function(){var d=document,fx=d.getElementById('fx');if(!fx)return;var f=d.getElementById('fxf'),m=d.getElementById('fxm'),last=null,
  TO="FORMEMAIL",ACT="FORMACTION",RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function open(brief,from){last=from;fx.hidden=false;d.documentElement.classList.add('sxlock');m.textContent='';
    if(brief)f.brief.value=brief;requestAnimationFrame(function(){fx.classList.add('open');});setTimeout(function(){f.name.focus();},RM?0:300);}
  function close(){fx.classList.remove('open');setTimeout(function(){fx.hidden=true;d.documentElement.classList.remove('sxlock');if(last)last.focus();},RM?0:300);}
  d.addEventListener('click',function(e){var a=e.target.closest('a[href="#contact"],a[href="/#contact"],[data-brief]');if(!a||a.closest('.fx'))return;
    e.preventDefault();open(a.getAttribute('data-brief')||'',a);});
  [].forEach.call(fx.querySelectorAll('[data-fclose]'),function(b){b.addEventListener('click',close);});
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!fx.hidden)close();});
  f.addEventListener('submit',function(e){e.preventDefault();
    if(!f.name.value.trim()||!/.+@.+[.].+/.test(f.email.value)){m.textContent='Please add a name and a work email.';return;}
    var t=[].map.call(f.querySelectorAll('[name=topic]:checked'),function(x){return x.value;}).join(', ');
    var body='Name: '+f.name.value+'\\nEmail: '+f.email.value+'\\nFirm: '+f.firm.value+'\\nInterested in: '+t+'\\nSource: '+f.source.value+'\\n\\n'+f.brief.value;
    if(ACT.indexOf('http')===0){fetch(ACT,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){
        m.textContent=r.ok?'Thank you. I will reply personally.':'Something went wrong. Please try again.';if(r.ok)f.reset();}).catch(function(){m.textContent='Something went wrong. Please try again.';});}
    else if(TO.indexOf('@')>0){location.href='mailto:'+TO+'?subject='+encodeURIComponent('Free review request')+'&body='+encodeURIComponent(body);m.textContent='Your email app opens with the message ready to send.';}
    else{m.textContent='The enquiry address is being set up. Please check back shortly.';}});
})();</script>
</body></html>""" % dict(title=e(ptitle), desc=e(pg["desc"]), url=url, ogtitle=e(pg["title"]), site=SITE, ld=ld, style=STYLE, lpcss=LP_CSS,
        navlinks=NAVLINKS, navbar=nav_html("/").replace("%", "%%") if False else nav_html("/"), mailto=MAILTO, nav=e(pg["nav"]), h1=e(pg["h1"]), lead=e(pg["lead"]), ctanote=e(CTA_NOTE),
        short="".join("<li>%s</li>" % e(x) for x in pg["short"]), body=body, faq=faqh, rel=rel, mailline=MAILLINE, footer=footer_html("/"), closehead=e(CLOSE_HEAD), closetext=e(CLOSE_TEXT), closebtn=e(CLOSE_BTN), closenote=e(CLOSE_NOTE))
    os.makedirs("../" + pg["slug"], exist_ok=True)
    open("../%s/index.html" % pg["slug"], "w").write(doc.replace("FORMEMAIL", EMAIL).replace("FORMACTION", FORM_ACTION))

# ── blog: posts live as JSON files in _source/posts/, one list per file. Same rules as the rest of the wording. ──
import glob, re as _re
POSTS = []
for _f in sorted(glob.glob("posts/*.json")):
    POSTS += json.load(open(_f))
BLOG_DATE = "2026-11-17"
CAT_SCENE = {"AI assistants": 4, "Connections": 0, "Automation": 6, "Building": 5, "Search and AI visibility": 14}
CAT_ORDER = ["AI assistants", "Connections", "Automation", "Building", "Search and AI visibility"]
def _words(po):
    t = [po["lead"]] + [x if isinstance(x, str) else " ".join(x) for sec in po["sections"] for x in sec["body"]]
    return len(" ".join(t).split())
for po in POSTS:
    po["mins"] = max(3, round(_words(po) / 220))
BLOG_CSS = """
.bmeta{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:clamp(18px,3vh,28px);font-size:13.5px;color:var(--ink-soft)}
.bmeta b{font-weight:500;color:var(--ochre)}
.bshort{max-width:760px;margin-top:clamp(28px,5vh,44px);padding:22px 26px;border-radius:var(--r-card);background:var(--wall-2);box-shadow:inset 0 0 0 1px rgba(27,32,28,.06)}
.bshort > b{display:block;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-soft);margin-bottom:10px}
.bshort ul{list-style:none;display:grid;gap:8px;margin:0;padding:0}
.bshort li{padding-left:22px;position:relative;font-size:16.5px;line-height:1.5}
.bshort li::before{content:"";position:absolute;left:0;top:.7em;width:10px;height:2px;background:var(--ochre)}
.bpost section{padding:clamp(26px,4vh,44px) 0}
.bpost section h2{font-size:clamp(1.6rem,2.6vw,2.3rem);max-width:30ch;line-height:1.1}
.bpost section h2::before{content:none!important}
.bcats{display:flex;flex-wrap:wrap;gap:8px;margin-top:clamp(24px,4vh,36px)}
.bcats button{font:inherit;font-size:13.5px;padding:8px 14px;border-radius:999px;border:1px solid rgba(27,32,28,.18);background:none;color:var(--ink);cursor:pointer;transition:background-color .2s var(--ease),color .2s var(--ease)}
.bcats button[aria-pressed=true]{background:var(--ink);color:var(--wall);border-color:var(--ink)}
.bgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:clamp(28px,4vh,44px)}
.bcard{display:flex;flex-direction:column;padding:12px 12px 22px;border-radius:var(--r-card);background:var(--wall-2);text-decoration:none;color:var(--ink);
  box-shadow:inset 0 0 0 1px rgba(27,32,28,.06),0 24px 40px -34px rgba(27,32,28,.45);transition:transform .4s var(--ease)}
@media(hover:hover){.bcard:hover{transform:translateY(-4px)}.bcard:hover h3{color:var(--door)}}
.bcard .sviz{margin-bottom:16px}
.bcard small{display:block;margin:0 6px;font-size:11px;font-weight:500;letter-spacing:.14em;text-transform:uppercase;color:var(--ochre)}
.bcard h3{margin:10px 6px 0;font-size:clamp(1.15rem,1.4vw,1.35rem);line-height:1.2;letter-spacing:-.012em;font-weight:400;transition:color .2s var(--ease)}
.bcard p{margin:10px 6px 0;font-size:14.5px;line-height:1.5;color:var(--ink-soft)}
.bcard span{margin:14px 6px 0;font-size:12.5px;color:var(--ink-soft)}
.bcard[hidden]{display:none}
@media(max-width:1000px){.bgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){.bgrid{grid-template-columns:1fr}}
"""
def blog_card(po, i):
    return ('<a class="bcard" href="/blog/%s/" data-cat="%s">%s<small>%s</small><h3>%s</h3><p>%s</p><span>%d min read</span></a>'
            % (po["slug"], e(po["category"]), scene(CAT_SCENE.get(po["category"], i)), e(po["category"]), e(po["h1"]), e(po["desc"]), po["mins"]))
def page_head(title, desc, url, ogtype, ld, og=None):
    return """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<meta name="author" content="Houssem Gabsi">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">
<meta name="theme-color" content="#E9E7DE">
<link rel="canonical" href="%s">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="alternate" type="text/plain" href="/llms.txt" title="Plain-text summary of this site">
<meta property="og:site_name" content="Loose Ends">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="%s">
<meta property="og:type" content="%s">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:image" content="%s">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="%s">
<link rel="alternate" type="application/rss+xml" href="/blog/feed.xml" title="Loose Ends blog">
<script type="application/ld+json">
%s
</script>
<link rel="preload" href="/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<style>%s%s%s</style></head><body class="lp">
NAVBARHERE
""".replace("NAVBARHERE", "%s") % (e(title), e(desc), url, url, ogtype, e(title), e(desc), og or SITE + "og.png", og or SITE + "og.png", ld, STYLE, LP_CSS, BLOG_CSS, nav_html("/").replace("%", "%%"))
CLOSE_BLOCK = """<section class="close" id="contact"><div class="wrap">
  <h2>%s</h2>
  <p class="lead">%s</p>
  <a class="btn big" href="%s">%s</a>
  <p class="cnote">%s</p>
  %s
</div></section>""" % (e(CLOSE_HEAD), e(CLOSE_TEXT), MAILTO, e(CLOSE_BTN), e(CLOSE_NOTE), MAILLINE)
BYPOST = {po["slug"]: po for po in POSTS}
for i, po in enumerate(POSTS):
    url = SITE + "blog/" + po["slug"] + "/"
    rel = [q for q in POSTS if q["category"] == po["category"] and q is not po][:3]
    rel += [q for q in POSTS if q is not po and q not in rel][:3 - len(rel)]
    ld = json.dumps({"@context":"https://schema.org","@graph":[
      {"@type":"BlogPosting","@id":url+"#post","headline":po["title"],"name":po["h1"],"description":po["desc"],"url":url,
       "mainEntityOfPage":url,"inLanguage":"en","datePublished":BLOG_DATE,"dateModified":BLOG_DATE,"articleSection":po["category"],
       "keywords":", ".join(po.get("keywords", [])),"wordCount":_words(po),"image":url+"og.png" if os.path.exists("../blog/%s/og.png" % po["slug"]) else SITE+"og.png",
       "author":{"@type":"Person","@id":SITE+"#person","name":"Houssem Gabsi","url":SITE},
       "publisher":{"@type":"ProfessionalService","@id":SITE+"#studio","name":"Loose Ends","url":SITE},
       "isPartOf":{"@type":"Blog","@id":SITE+"blog/#blog","name":"Loose Ends blog","url":SITE+"blog/"}},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Loose Ends","item":SITE},
        {"@type":"ListItem","position":2,"name":"Blog","item":SITE+"blog/"},
        {"@type":"ListItem","position":3,"name":po["h1"],"item":url}]},
      {"@type":"FAQPage","@id":url+"#faq","mainEntity":[
        {"@type":"Question","name":f["q"],"acceptedAnswer":{"@type":"Answer","text":f["a"]}} for f in po["faq"]]},
    ]}, ensure_ascii=False, indent=1)
    body = "".join('<section><div class="wrap"><h2>%s</h2>%s</div></section>\n' % (e(sec["h2"]), "".join(lp_block(x) for x in sec["body"])) for sec in po["sections"])
    faqh = "".join("<div><h3>%s</h3><p>%s</p></div>" % (e(f["q"]), e(f["a"])) for f in po["faq"])
    doc = page_head(po["title"] + (" | Loose Ends" if len(po["title"]) <= 52 else ""), po["desc"], url, "article", ld,
                    url + "og.png" if os.path.exists("../blog/%s/og.png" % po["slug"]) else None) + """<main class="bpost">
<article>
<div class="lphero"><div class="wrap">
  <p class="crumb"><a href="/">Loose Ends</a><i>/</i><a href="/blog/">Blog</a><i>/</i>%s</p>
  <h1 class="lph1">%s</h1>
  <p class="bmeta"><b>%s</b><span>By Houssem Gabsi</span><span>%d min read</span><time datetime="%s">17 November 2026</time></p>
  <p class="lplead">%s</p>
  <div class="bshort"><b>In short</b><ul>%s</ul></div>
</div></div>
%s<section><div class="wrap"><h2>Questions</h2><div class="lpfaq">%s</div></div></section>
</article>
<section><div class="wrap"><h2>Keep reading</h2><div class="bgrid">%s</div></div></section>
%s
</main>
%s
<div class="fx" id="fx" hidden>
  <div class="fx-bg" data-fclose></div>
  <form class="fx-card" id="fxf" role="dialog" aria-modal="true" aria-labelledby="fx-t" novalidate>
    <button type="button" class="sx-x" data-fclose aria-label="Close">&times;</button>
    <p class="lab">Free review</p>
    <h2 id="fx-t">Tell me about your business.</h2>
    <p class="fx-sub">I'll send back a free one-page review with the first three things I'd fix. You'll hear from me personally.</p>
    <div class="fx-row"><label>Name<input name="name" autocomplete="name" required></label><label>Work email<input name="email" type="email" autocomplete="email" required></label></div>
    <label>Business<input name="firm" autocomplete="organization"></label>
    <fieldset><legend>Interested in</legend><div class="fx-chips">
      <label><input type="checkbox" name="topic" value="Websites and online shops"><span>Websites and online shops</span></label>
      <label><input type="checkbox" name="topic" value="Automation"><span>Automation</span></label>
      <label><input type="checkbox" name="topic" value="AI assistant setup"><span>AI assistant and skills</span></label>
      <label><input type="checkbox" name="topic" value="Connections"><span>Connections</span></label>
      <label><input type="checkbox" name="topic" value="Brand and content"><span>Brand and content</span></label>
      <label><input type="checkbox" name="topic" value="Not sure yet"><span>Not sure yet</span></label>
    </div></fieldset>
    <label>What takes up most of your week?<textarea name="brief" rows="4"></textarea></label>
    <label>How did you find Loose Ends? <small>Optional</small><select name="source"><option value="">Select one</option><option>Search</option><option>An AI assistant</option><option>LinkedIn</option><option>A referral</option><option>Other</option></select></label>
    <div class="fx-foot"><p class="fx-msg" id="fxm" role="status"></p><button type="submit" class="btn">Send</button></div>
  </form>
</div>
<script>(function(){var d=document,fx=d.getElementById('fx');if(!fx)return;var f=d.getElementById('fxf'),m=d.getElementById('fxm'),last=null,
  TO="FORMEMAIL",ACT="FORMACTION",RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function open(brief,from){last=from;fx.hidden=false;d.documentElement.classList.add('sxlock');m.textContent='';
    if(brief)f.brief.value=brief;requestAnimationFrame(function(){fx.classList.add('open');});setTimeout(function(){f.name.focus();},RM?0:300);}
  function close(){fx.classList.remove('open');setTimeout(function(){fx.hidden=true;d.documentElement.classList.remove('sxlock');if(last)last.focus();},RM?0:300);}
  d.addEventListener('click',function(e){var a=e.target.closest('a[href="#contact"],a[href="/#contact"],[data-brief]');if(!a||a.closest('.fx'))return;
    e.preventDefault();open(a.getAttribute('data-brief')||'',a);});
  [].forEach.call(fx.querySelectorAll('[data-fclose]'),function(b){b.addEventListener('click',close);});
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!fx.hidden)close();});
  f.addEventListener('submit',function(e){e.preventDefault();
    if(!f.name.value.trim()||!/.+@.+[.].+/.test(f.email.value)){m.textContent='Please add a name and a work email.';return;}
    var t=[].map.call(f.querySelectorAll('[name=topic]:checked'),function(x){return x.value;}).join(', ');
    var body='Name: '+f.name.value+'\\nEmail: '+f.email.value+'\\nFirm: '+f.firm.value+'\\nInterested in: '+t+'\\nSource: '+f.source.value+'\\n\\n'+f.brief.value;
    if(ACT.indexOf('http')===0){fetch(ACT,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){
        m.textContent=r.ok?'Thank you. I will reply personally.':'Something went wrong. Please try again.';if(r.ok)f.reset();}).catch(function(){m.textContent='Something went wrong. Please try again.';});}
    else if(TO.indexOf('@')>0){location.href='mailto:'+TO+'?subject='+encodeURIComponent('Free review request')+'&body='+encodeURIComponent(body);m.textContent='Your email app opens with the message ready to send.';}
    else{m.textContent='The enquiry address is being set up. Please check back shortly.';}});
})();</script>
</body></html>""" % (e(po["category"]), e(po["h1"]), e(po["category"]), po["mins"], BLOG_DATE, e(po["lead"]),
        "".join("<li>%s</li>" % e(x) for x in po["short"]), body, faqh, "".join(blog_card(q, j) for j, q in enumerate(rel)), CLOSE_BLOCK, footer_html("/"))
    os.makedirs("../blog/" + po["slug"], exist_ok=True)
    open("../blog/%s/index.html" % po["slug"], "w").write(doc.replace("FORMEMAIL", EMAIL).replace("FORMACTION", FORM_ACTION))
if POSTS:
    url = SITE + "blog/"
    cats = [c for c in CAT_ORDER if any(po["category"] == c for po in POSTS)]
    ld = json.dumps({"@context":"https://schema.org","@graph":[
      {"@type":"Blog","@id":url+"#blog","url":url,"name":"Loose Ends blog","inLanguage":"en",
       "description":"Notes from Loose Ends on setting up AI assistants, connecting tools, automating repeated work, building websites and applications, and visibility in search and AI answers.",
       "publisher":{"@id":SITE+"#studio"},
       "blogPost":[{"@type":"BlogPosting","headline":po["title"],"url":url+po["slug"]+"/","datePublished":BLOG_DATE} for po in POSTS]},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Loose Ends","item":SITE},{"@type":"ListItem","position":2,"name":"Blog","item":url}]}]}, ensure_ascii=False, indent=1)
    doc = page_head("Blog: AI assistants, automation and AI visibility",
        "How firms set up AI assistants, connect their tools with MCP and APIs, automate repeated work, and get found in search and AI answers.", url, "website", ld) + """<main>
<div class="lphero"><div class="wrap">
  <p class="crumb"><a href="/">Loose Ends</a><i>/</i>Blog</p>
  <h1 class="lph1">Notes on the work a firm repeats, and how it is rebuilt.</h1>
  <p class="lplead">How Loose Ends sets up AI assistants, connects a firm's tools, automates the answering, confirming, chasing and retyping, and makes a firm easy to find in search and AI answers.</p>
  <div class="bcats" role="group" aria-label="Filter by topic"><button type="button" aria-pressed="true" data-cat="">All</button>%s</div>
  <div class="bgrid" id="bgrid">%s</div>
</div></div>
%s
</main>
%s
<script>(function(){var b=document.querySelectorAll('.bcats button'),c=document.querySelectorAll('.bcard');
[].forEach.call(b,function(x){x.addEventListener('click',function(){var k=x.getAttribute('data-cat');
[].forEach.call(b,function(y){y.setAttribute('aria-pressed',String(y===x));});
[].forEach.call(c,function(z){z.hidden=!!k&&z.getAttribute('data-cat')!==k;});});});})();</script>
<div class="fx" id="fx" hidden>
  <div class="fx-bg" data-fclose></div>
  <form class="fx-card" id="fxf" role="dialog" aria-modal="true" aria-labelledby="fx-t" novalidate>
    <button type="button" class="sx-x" data-fclose aria-label="Close">&times;</button>
    <p class="lab">Free review</p>
    <h2 id="fx-t">Tell me about your business.</h2>
    <p class="fx-sub">I'll send back a free one-page review with the first three things I'd fix. You'll hear from me personally.</p>
    <div class="fx-row"><label>Name<input name="name" autocomplete="name" required></label><label>Work email<input name="email" type="email" autocomplete="email" required></label></div>
    <label>Business<input name="firm" autocomplete="organization"></label>
    <fieldset><legend>Interested in</legend><div class="fx-chips">
      <label><input type="checkbox" name="topic" value="Websites and online shops"><span>Websites and online shops</span></label>
      <label><input type="checkbox" name="topic" value="Automation"><span>Automation</span></label>
      <label><input type="checkbox" name="topic" value="AI assistant setup"><span>AI assistant and skills</span></label>
      <label><input type="checkbox" name="topic" value="Connections"><span>Connections</span></label>
      <label><input type="checkbox" name="topic" value="Brand and content"><span>Brand and content</span></label>
      <label><input type="checkbox" name="topic" value="Not sure yet"><span>Not sure yet</span></label>
    </div></fieldset>
    <label>What takes up most of your week?<textarea name="brief" rows="4"></textarea></label>
    <label>How did you find Loose Ends? <small>Optional</small><select name="source"><option value="">Select one</option><option>Search</option><option>An AI assistant</option><option>LinkedIn</option><option>A referral</option><option>Other</option></select></label>
    <div class="fx-foot"><p class="fx-msg" id="fxm" role="status"></p><button type="submit" class="btn">Send</button></div>
  </form>
</div>
<script>(function(){var d=document,fx=d.getElementById('fx');if(!fx)return;var f=d.getElementById('fxf'),m=d.getElementById('fxm'),last=null,
  TO="FORMEMAIL",ACT="FORMACTION",RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
  function open(brief,from){last=from;fx.hidden=false;d.documentElement.classList.add('sxlock');m.textContent='';
    if(brief)f.brief.value=brief;requestAnimationFrame(function(){fx.classList.add('open');});setTimeout(function(){f.name.focus();},RM?0:300);}
  function close(){fx.classList.remove('open');setTimeout(function(){fx.hidden=true;d.documentElement.classList.remove('sxlock');if(last)last.focus();},RM?0:300);}
  d.addEventListener('click',function(e){var a=e.target.closest('a[href="#contact"],a[href="/#contact"],[data-brief]');if(!a||a.closest('.fx'))return;
    e.preventDefault();open(a.getAttribute('data-brief')||'',a);});
  [].forEach.call(fx.querySelectorAll('[data-fclose]'),function(b){b.addEventListener('click',close);});
  d.addEventListener('keydown',function(e){if(e.key==='Escape'&&!fx.hidden)close();});
  f.addEventListener('submit',function(e){e.preventDefault();
    if(!f.name.value.trim()||!/.+@.+[.].+/.test(f.email.value)){m.textContent='Please add a name and a work email.';return;}
    var t=[].map.call(f.querySelectorAll('[name=topic]:checked'),function(x){return x.value;}).join(', ');
    var body='Name: '+f.name.value+'\\nEmail: '+f.email.value+'\\nFirm: '+f.firm.value+'\\nInterested in: '+t+'\\nSource: '+f.source.value+'\\n\\n'+f.brief.value;
    if(ACT.indexOf('http')===0){fetch(ACT,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){
        m.textContent=r.ok?'Thank you. I will reply personally.':'Something went wrong. Please try again.';if(r.ok)f.reset();}).catch(function(){m.textContent='Something went wrong. Please try again.';});}
    else if(TO.indexOf('@')>0){location.href='mailto:'+TO+'?subject='+encodeURIComponent('Free review request')+'&body='+encodeURIComponent(body);m.textContent='Your email app opens with the message ready to send.';}
    else{m.textContent='The enquiry address is being set up. Please check back shortly.';}});
})();</script>
</body></html>""" % ("".join('<button type="button" aria-pressed="false" data-cat="%s">%s</button>' % (e(c), e(c)) for c in cats),
        "".join(blog_card(po, i) for i, po in enumerate(POSTS)), CLOSE_BLOCK, footer_html("/"))
    os.makedirs("../blog", exist_ok=True)
    open("../blog/index.html", "w").write(doc.replace("FORMEMAIL", EMAIL).replace("FORMACTION", FORM_ACTION))
    _ll = open("../llms.txt").read()
    _ll += "\n## Blog\n\n" + "\n".join("- [%s](%sblog/%s/): %s" % (po["title"], SITE, po["slug"], po["desc"]) for po in POSTS) + "\n"
    open("../llms.txt", "w").write(_ll)
    _md = open("../index.md").read()
    _md += "\n## Blog\n\n" + "\n".join("- [%s](%sblog/%s/)" % (po["title"], SITE, po["slug"]) for po in POSTS) + "\n"
    open("../index.md", "w").write(_md)
if POSTS:
    from email.utils import format_datetime
    import datetime as _dt
    _when = format_datetime(_dt.datetime(2026, 11, 17, 9, 0, tzinfo=_dt.timezone.utc))
    _items = "".join(
        "<item><title>%s</title><link>%sblog/%s/</link><guid>%sblog/%s/</guid><pubDate>%s</pubDate><category>%s</category><description>%s</description></item>"
        % (e(po["title"]), SITE, po["slug"], SITE, po["slug"], _when, e(po["category"]), e(po["desc"])) for po in POSTS)
    open("../blog/feed.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Loose Ends blog</title>'
        '<link>%sblog/</link><description>Notes from Loose Ends on AI assistants, connections, automation and visibility in search and AI answers.</description>'
        '<language>en</language>%s</channel></rss>\n' % (SITE, _items))
# IndexNow: the key file lets Bing and other engines accept a list of changed pages from this site
INDEXNOW_KEY = "6f1c2b9e4a7d4e0b8c3f5a2d9e1b7c40"
open("../%s.txt" % INDEXNOW_KEY, "w").write(INDEXNOW_KEY)
print("posts", len(POSTS))
WK_LIST = list(zip(WORK, WORKPAGES))
_fi = HTML.index('<div class="fx" id="fx" hidden>'); FORM = HTML[_fi:HTML.index('</form>\n</div>', _fi) + len('</form>\n</div>')]
_ji = HTML.index('<script>(function(){var d=document,fx='); JS = HTML[_ji:HTML.index('</script>', _ji) + len('</script>')]
for i, (c, w) in enumerate(WK_LIST):
    url = SITE + "work/" + w["slug"] + "/"
    title = c["who"].rstrip(".")
    desc = (c["did"][:150].rsplit(" ", 1)[0] + "...") if len(c["did"]) > 155 else c["did"]
    ld = json.dumps({"@context":"https://schema.org","@graph":[
      {"@type":"CreativeWork","@id":url+"#work","name":title,"headline":title,"description":c["did"],"url":url,"inLanguage":"en",
       "about":w["industry"],"keywords":", ".join([w["industry"]] + w["tools"]),"creator":{"@id":SITE+"#studio"},
       "publisher":{"@type":"ProfessionalService","@id":SITE+"#studio","name":"Loose Ends","url":SITE},"image":SITE+"og.png"},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Loose Ends","item":SITE},
        {"@type":"ListItem","position":2,"name":"Work","item":SITE+"#work"},
        {"@type":"ListItem","position":3,"name":title,"item":url}]}]}, ensure_ascii=False, indent=1)
    steps = "".join('<li><span>%02d</span><h3>%s</h3><p>%s</p></li>' % (k + 1, e(a), e(b)) for k, (a, b) in enumerate(w["ap"][1]))
    more = "".join(['<a class="bcard" href="/work/%s/">%s<small>%s</small><h3>%s</h3><p>%s</p><span>Read the case</span></a>'
                   % (w2["slug"], viz(j), e(c2["kind"]), e(c2["who"]), e(c2["now"])) for j, (c2, w2) in enumerate(WK_LIST) if j != i][:3])
    doc = page_head(title + " | Loose Ends work", desc, url, "article", ld) + """<main>
<article>
<div class="wk-hero"><div class="wrap">
  <p class="crumb"><a href="/#work">Work</a><i>/</i>%s</p>
  <h1 class="wk-h1">%s</h1>
  <p class="wk-lead">%s</p>
  <div class="wk-chips"><span>%s</span><span>%s</span></div>
</div></div>
<div class="wk-viz">%s</div>
<div class="wrap"><div class="wk-stats">%s</div>
<div class="wk-body">
  <aside class="wk-side"><dl><dt>Client</dt><dd>%s</dd><dt>Industry</dt><dd>%s</dd><dt>Practices</dt><dd>%s</dd><dt>Works with</dt><dd>%s</dd><dt>Status</dt><dd>%s</dd></dl>
    <a class="btn" href="/#contact" data-brief="A case like: %s">Discuss a similar case</a></aside>
  <div>
    <section class="wk-sec"><p class="lab">The challenge</p><h2>%s</h2>%s</section>
    <section class="wk-sec"><p class="lab">The approach</p><h2>%s</h2><ol class="wk-steps">%s</ol></section>
    <section class="wk-sec"><p class="lab">The impact</p><h2>%s</h2>%s<p class="wk-pull">%s</p><div class="wk-chips">%s</div></section>
  </div>
</div></div>
</article>
<section class="wk-more"><div class="wrap"><p class="lab">More work</p><h2>Each started with one thing done by hand.</h2><div class="bgrid">%s</div></div></section>
%s
</main>
%s""" % (e(w["industry"]), e(title + "."), e(c["did"]), e(w["industry"]), e(w["practices"].split(",")[0].capitalize()), viz(i),
        "".join("<div><b>%s</b><span>%s</span></div>" % (e(a), e(b)) for a, b in w["stats"]),
        e(w["client"]), e(w["industry"]), e(w["practices"].capitalize()), e(", ".join(w["tools"])), e(c["now"]), e(title),
        e(w["ch"][0]), "".join("<p>%s</p>" % e(x) for x in w["ch"][1]), e(w["ap"][0]), steps,
        e(w["im"][0]), "".join("<p>%s</p>" % e(x) for x in w["im"][1]), e(w["pull"]), "".join("<span>%s</span>" % e(t) for t in w["tools"]),
        more, CLOSE_BLOCK, footer_html("/")) + FORM + JS + "\n</body></html>"
    os.makedirs("../work/" + w["slug"], exist_ok=True)
    open("../work/%s/index.html" % w["slug"], "w").write(doc.replace("FORMEMAIL", EMAIL).replace("FORMACTION", FORM_ACTION))
print("case pages", len(WK_LIST))

TODAY = "2026-11-16"   # update when the pages change
SM = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      '  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (SITE, TODAY)]
SM += ['  <url><loc>%s%s/</loc><lastmod>%s</lastmod></url>' % (SITE, pg["slug"], TODAY) for pg in PAGES]
SM += ['  <url><loc>%sblog/</loc><lastmod>%s</lastmod></url>' % (SITE, BLOG_DATE)] if POSTS else []
SM += ['  <url><loc>%sblog/%s/</loc><lastmod>%s</lastmod></url>' % (SITE, po['slug'], BLOG_DATE) for po in POSTS]
SM += ['  <url><loc>%swork/%s/</loc><lastmod>%s</lastmod></url>' % (SITE, w['slug'], BLOG_DATE) for w in WORKPAGES]
SM += ['  <url><loc>%stools/stock-sales-production-tracker/</loc><lastmod>2026-10-26</lastmod></url>' % SITE, '</urlset>', '']
open("../sitemap.xml","w").write("\n".join(SM))
print("pages", len(PAGES))
print("ok", len(HTML))
