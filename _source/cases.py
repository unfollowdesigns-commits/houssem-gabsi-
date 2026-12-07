# -*- coding: utf-8 -*-
# Wording in the new voice approved by Houssem on 5 Dec 2026: speaks to "you", as Houssem ("I") and his studio Loose Ends.
# Voice rules are in CLAUDE.md.

# ── hero ──
HEAD_TEXT = "Let your tools do the busywork."

INTRO = "I'm Houssem. Through my studio, Loose Ends, I build websites and set up the automations and AI tools that answer emails, confirm bookings and chase invoices for you. I take on a few clients at a time and stay with you after launch."

HERO_EYEBROW = 'Websites, automation and AI, by Loose Ends'

HERO_PROOF = ["Fixed price, agreed in writing", "You own everything I build", "Nothing goes out without your OK"]
HERO_BTN = "Request a free review"
HERO_LINK = "See the work"
# tool names shown under the hero buttons
HERO_TOOLS = ["Gmail", "Outlook", "Google Calendar", "Slack", "Microsoft Teams", "Claude", "ChatGPT", "Notion", "Airtable",
              "Google Sheets", "Excel", "HubSpot", "Salesforce", "Pipedrive", "Shopify", "Etsy", "WooCommerce", "Stripe",
              "QuickBooks", "Xero", "Calendly", "Substack", "Mailchimp", "LinkedIn", "Instagram", "WordPress", "Webflow",
              "Google Drive", "Dropbox", "DocuSign", "Zoom", "Asana", "Zapier", "Make", "n8n"]
PANEL2_HEAD = "A week, before."
PANEL2_TEXT = "Answering, confirming, chasing, retyping. Each loose ochre thread is an hour spent moving information from one place to another."
COUNTER_TEXT = "hours a week returned to the team."
WEEK_NOTE = "Sample week."

# ── statement ──
STATEMENT = 'Most weeks are split between two kinds of work. The work only you can do, and the work that just has to get done: replying, confirming, chasing, copying things from one place to another. I build the systems that take care of the second kind, so you get more time for the first.'

STATEMENT_LINK = 'How working together works'

# ── selected work. who = title, kind = label, did = text, now = proof line ──
WORK_LABEL = 'Work'

WORK_HEAD = 'Each project started with one loose end.'

CASES = [
 dict(kind="Executive search firm, Washington D.C.", who="A website that updates itself from the recruiting system.",
  did="When the firm adds a role to its recruiting system, it appears on the website automatically, and nobody retypes it. CVs are reformatted into the firm's own template in one step, and the team can ask its AI assistant questions about its own candidates.",
  now="The website is live. Candidate scoring is in progress."),
 dict(kind="Guesthouse, La Marsa", who="A brand drawn from the house itself.",
  did="The guesthouse is a nineteenth-century house with its own tiles, doors and objects. I drew the identity by hand from them, then carried it onto everything guests hold, from the room card to the dinner menu, and onto a website in French and English.",
  now="Brand and print delivered. Website in progress."),
 dict(kind="Yoga studio", who="Booking a class on one screen, not by direct message.",
  did="Clients used to book through Instagram messages. Now they see the schedule, choose a place and pay on one screen, in French or English.",
  now="Live."),
 dict(kind="Lawyer, Tunis", who="A law practice clients can reach from anywhere.",
  did="A website in French, Arabic and English, with a page for each area of law, plain guides, and a clear way to start a case from abroad: documents sent by photo, a power of attorney signed where the client lives, and updates by phone or WhatsApp. Visitors can message the office on WhatsApp in one tap, with the first message already written.",
  now="Built. The lawyer is reviewing the content before launch."),
 dict(kind="Video journalist", who="An AI assistant set up around his week.",
  did="He had AI tools but wasn't getting much from them. I set his assistant up around the way his editorial week actually runs, so the tasks he repeats are done the same way every time, with video at the centre.",
  now="Delivered in 2026."),
]

# Own products. Shown under the four client cases, with their own small label (Houssem, 16 Nov 2026: "we did all of that").
PRODUCTS_LABEL = 'My own products'

PRODUCTS = [
 dict(kind="Recruiting software", who="Vero: candidate ranking that shows its reasoning.",
  did="Vero reads a pile of CVs against a job, ranks the candidates and shows exactly why, next to the lines from each CV that earned the score. It drafts the outreach too. The recruiter always makes the decision.",
  now="In use."),
 dict(kind="Market analytics", who="ZonedInOut: a daily risk score for stocks, funds and crypto.",
  did="Every trading day it scores how far a price has drifted from its average and gives an entry zone and a stop level. Past calls are published and graded. It's a scoring tool, not financial advice.",
  now="In use."),
 dict(kind="Decision dashboard", who="A desk that turns a plan into the next step.",
  did="I built my own decision desk. It pulls live data from several sources, checks it against rules written in advance, and shows one next step. Every decision, alert and result goes into a log, and a weekly scorecard compares what was planned with what was actually done. The same structure works for sales, stock or bookings.",
  now="In daily use. Shown without any figures."),
]

# ── services: (mark, label, title, text) ──
SERVICES_LABEL = 'Services'

SERVICES_HEAD = 'What I can do for you.'

WHAT = [
 ("build", "Build", "Websites and apps.",
  "Websites, online shops, booking apps and dashboards, designed and built from scratch."),
 ("automate", "Automate", "Automations and AI.",
  "Follow-ups, confirmations, reports and an AI assistant that knows your business. You approve anything before it's sent."),
 ("create", "Create", "Brand and content.",
  "A visual identity, and a simple way to write and post regularly in your own voice."),
]

# short points listed on each service card. Not part of the v4 wording; kept from the earlier version.
EXAMPLES = {
 "build": ["Company and marketing websites", "Online shops on Shopify and Etsy", "Booking applications", "Dashboards and reporting", "Internal tools and client portals", "Web applications built to order"],
 "automate": ["Enquiry and invoice follow-up", "Booking confirmations", "Screening of applications and enquiries", "Weekly reports and newsletters", "Social media scheduling", "Claude and other AI assistants set up for the team", "Custom Claude skills for the tasks the team repeats", "Connectors (MCP) and custom API integrations"],
 "create": ["Brand identity and illustration", "Video editing and motion graphics", "Articles, blog posts and Substack newsletters", "LinkedIn and Instagram content", "Visibility in search and AI answers (SEO and GEO)"],
}

# ── systems: (title, "", text, status) ──
SYSTEMS_LABEL = 'Systems'

SYSTEMS_HEAD = 'Things I can take off your plate.'

SYSTEMS = [
 ("Answering new enquiries", "", "It reads your inbox, spots enquiries and quotes that went quiet, and drafts a reply. You check it, then it sends.", "Works with email, quotes and invoices."),
 ("Screening candidates", "", "Each candidate is checked against the job's own criteria, with the reason written next to the score. You make the call.", "Works with your recruiting system."),
 ("Writing and posting", "", "One idea becomes an article and a week of posts, with every figure checked against a source.", "Works with your blog, Substack, LinkedIn and Instagram."),
 ("Turning notes into reports", "", "Rough interview notes become a finished report in your format. Gaps are flagged, never guessed.", "Works with your notes and report template."),
 ("Doing a task the same way every time", "", "Your weekly report or client proposal, written down once as a Claude skill, so anyone on your team gets the same result.", "Works with Claude skills and your templates."),
 ("Answering questions from your own data", "", "Ask your AI assistant which invoices are overdue, and it checks your real files instead of guessing.", "Works with Claude connectors (MCP) and your tools."),
 ("Bookings and reminders", "", "Clients book on one screen. Confirmations and reminders go out by themselves, and your calendar stays right.", "Works with your calendar, booking page and payments."),
 ("Chasing unpaid invoices", "", "When an invoice is late, a polite reminder is drafted for you to approve, then a firmer one later.", "Works with your accounting tool and email."),
 ("Onboarding new clients", "", "One form, one signature, every document in the right folder, and a message to you when it's all in.", "Works with forms, e-signature and shared drives."),
 ("Your weekly numbers", "", "Your figures in one dashboard, with a short summary sent to whoever needs it.", "Works with spreadsheets, databases and Slack."),
 ("Shop stock", "", "A sale on Etsy updates Shopify straight away, so the last one is never sold twice.", "Works with Shopify, Etsy and spreadsheets."),
 ("Newsletters", "", "The week's posts and updates gathered into a draft in your voice, ready to read and send.", "Works with Substack and your email platform."),
 ("Social media posts", "", "One approved post, resized for each platform and scheduled on a calendar you can see.", "Works with LinkedIn, Instagram and your content calendar."),
 ("Meeting follow-up", "", "After a call, the summary and next steps go into your CRM, and each person gets their reminder.", "Works with your calendar, call recordings and CRM."),
 ("Filing documents", "", "Contracts and attachments are renamed and filed in the right folder, automatically.", "Works with email, shared drives and your database."),
 ("Being found on Google and ChatGPT", "", "Your pages are written and set up so search engines and AI assistants can find you and understand what you do.", "Works with your website."),
]

SYSTEMS_NOTE = 'I also made a free %s for product businesses.'

SYSTEMS_NOTE_LINK = "stock, sales and production tracker"

# ── the studio: few clients at a time, with them from start to finish (Houssem, 2 Dec 2026) ──
STUDIO_LABEL = 'Working together'

STUDIO_HEAD = 'A small studio that stays with you.'

STUDIO_INTRO = 'Loose Ends is me, Houssem, working directly with you. I keep the number of clients small on purpose, so you always talk to the person doing the work, from the first review to long after launch.'

STUDIO_STEPS = [
 ("Before", "A free review of where your week goes, and an honest opinion on what's worth building."),
 ("During", "I design and build everything myself, and check in with you at each step."),
 ("After", "I train your team, hand everything over, and stay around for as long as you want."),
]

# ── tools: published on the Apify Store. Wording supplied by Houssem, 2 Dec 2026. No usage numbers on the page. ──
TOOLS_LABEL = 'Free tools'

TOOLS_HEAD = 'Reports you can send under your own name.'

TOOLS_INTRO = 'Tools I built and published on the Apify Store. Agencies and AI assistants run them to turn raw data into a finished, white-label report.'

TOOLS_STATUS = 'Live and free during launch.'

TOOLS_LINK_TEXT = "Open on Apify"
TOOLS = [
 ("Website Audit Report",
  "Search, speed, accessibility, mobile and AI search readiness for any page, with scores, screenshots and a plain-English fix list.",
  "https://apify.com/devfou/website-audit-report"),
 ("Google Ads Competitor Report",
  "Every ad a competitor runs on Google Search, YouTube, Display and Shopping, with a screenshot of each and the date it last ran.",
  "https://apify.com/devfou/google-ads-report"),
 ("App Store Reviews Report",
  "App Store reviews turned into a report: the top complaints with quotes, ratings by version and month, and what users love.",
  "https://apify.com/devfou/app-review-report"),
 ("Clean Website Screenshots",
  "Full-page captures on desktop and phone, with cookie banners and chat bubbles removed.",
  "https://apify.com/devfou/clean-website-screenshots"),
]

# ── capacity ──
CAPACITY_LABEL = "Capacity"
CAPACITY_HEAD = "A small team that answers like a large one."
CAPACITY_INTRO = "None of these are people. Each is a routine that now runs by itself, with someone approving the result."

# ── enquiry diagram ──
ENQUIRY_LABEL = "In practice"
ENQUIRY_HEAD = "One enquiry, handled before anyone opens it."
ENQUIRY_INTRO = "From the form to a reply ready for approval, with no manual step."

# ── commitments ──
COMMIT_LABEL = 'How I work'

COMMIT_HEAD = 'What you can count on.'

RULES = [
 ("One fixed price.", "Agreed in writing before I start. If the scope grows, we agree the new price before any extra work begins."),
 ("You own everything.", "The code, the domain and the accounts are yours. I hand them over whenever you ask, at no extra cost."),
 ("Nothing goes out without your OK.", "Every system drafts and prepares. You or your team approve before anything reaches a client."),
 ("Honest advice.", "If something isn't worth building, I'll tell you in our first conversation."),
 ("You work with me.", "I do the work myself, which is why I keep the number of clients small."),
 ("Plain explanations.", "I explain what I built and why, in words your team can repeat without me."),
]

# ── process: (title, text, label) ──
PROCESS_LABEL = 'Process'

PROCESS_HEAD = 'How working together works.'

PROCESS_INTRO = 'The first step is free, and the audit is yours to keep, whether we build anything or not.'

HOW = [
 ("Find the loose end.", "A free one-page review of where your time goes. No call needed.", "Free"),
 ("Measure it.", "A paid audit ranks the first fixes by how much time they'll save. The fee counts toward the build.", "Credited"),
 ("Build one thing.", "We start with the fix that saves the most time, at a price agreed in writing.", "Fixed price"),
 ("Hand it over.", "I train your team and every routine gets a named owner. Code, domain and accounts are yours.", "Handover"),
 ("Stay in touch.", "Monthly support, if you want it.", "Optional"),
]

# ── pricing. Set by Houssem on 17 Nov 2026 at the average market price for this work (US dollars, starting prices). ──
PRICING_LABEL = "Pricing"
PRICING_HEAD = 'Clear prices, agreed in writing.'

PRICING_INTRO = 'Starting prices in US dollars. After the audit you get one fixed price, confirmed in writing. No hourly billing.'

PRICING = [
 ("Free review", "Free", "", "A one-page look at where your time goes. No call needed."),
 ("Systems audit", "$1,500", "", "Your first fixes, ranked by how much they'll save. The fee counts toward the build."),
 ("Automation", "$3,000", "from", "Follow-ups, bookings, reports or screening, built into the tools you already use."),
 ("AI assistant setup", "$4,500", "from", "Claude connected to your data, with skills for your repeated tasks and a session to show your team."),
 ("Websites and online shops", "$5,000", "from", "Designed, written and built from scratch, Shopify and Etsy included, and set up to be found in search and AI answers."),
 ("Applications and integrations", "$9,000", "from", "Booking apps, dashboards, client portals and custom API or MCP connections."),
 ("Brand and content", "$3,500", "from", "Identity, illustration, video and a simple system for writing and posting."),
 ("Ongoing support", "$600", "a month", "Small changes, a watchful eye and new automations as you grow. Cancel anytime."),
]

# ── questions. The hidden structured data is generated from this same list. ──
FAQ_LABEL = "Questions"
FAQ_HEAD = 'Questions people ask first.'

FAQ = [
 ("What can Loose Ends build for me?",
  "Usually three things: the follow-up nobody has time for, the booking or intake process your clients go through, and the reports someone puts together by hand every week. Most of the work is connecting the tools you already have, not replacing them."),
 ("What if a system gets something wrong?",
  "Nothing reaches a client without someone approving it, so a wrong draft is caught and fixed before it goes out. That step can't be switched off."),
 ("Who owns what you build?",
  "You do. The code, the domain and the accounts are handed over whenever you ask, at no extra cost."),
 ("Will it work with the tools I already use?",
  "Yes. Everything is built around your existing email, calendar, spreadsheets and software. Replacing tools that already work is the most expensive way to automate."),
 ("How much does it cost?",
  "It starts with a paid audit at a fixed price, which counts toward the build. After that, every build has one fixed price agreed in writing. No hourly billing."),
 ("How is this different from hiring an automation freelancer?",
  "An automation is one piece. I also build the website or app it runs in, write the content that feeds it, and can make the short video that explains it to your clients."),
 ("Where do you work?",
  "Remotely, with clients in different countries, in English, French or Arabic. Calls are scheduled in your time zone."),
]

# ── closing ──
CLOSE_HEAD = "Let's find the loose ends in your week."

CLOSE_TEXT = "Tell me a little about your business. I'll send back a free one-page review with the first three things I'd fix."

CLOSE_BTN = "Request a free review"
CLOSE_NOTE = "You'll hear back from me personally."

# ── footer, page title and description ──
FOOT_DESC = "Loose Ends is Houssem Gabsi's studio. I build websites, automations and AI setups for businesses, in English, French and Arabic."

PAGE_TITLE = 'Loose Ends | Websites, automation and AI for your business'

PAGE_DESC = 'Websites, automations and AI setups that answer, confirm and chase for your business, with you approving everything. A small studio by Houssem Gabsi.'

# ── wording outside the v4 text. The connections section was not covered and is unchanged. ──
CTA_NOTE = 'Free. One page. No call needed.'

CTA_CONNECT = "Not sure what could be connected? The free review answers that."

# shown under the three service cards
ANY_NOTE = 'Not on the list? If a task happens on a screen and keeps coming back, it can probably be automated. Ask me.'

