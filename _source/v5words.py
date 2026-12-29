# -*- coding: utf-8 -*-
# All the wording of version 5 (Houssem, 27 Dec 2026: "what we do is so confusing"). Each thing is said once.
# Every build comes after the paid audit, websites included (Houssem, 29 Dec 2026).
# Prices are read from PRICING in cases.py, so they stay the same everywhere.
EYEBROW = "Loose Ends, for businesses and independent professionals"
HEAD = "I build websites and set up AI to handle your repetitive work."
INTRO = ("I'm Houssem. I set things up so enquiries get a reply, bookings get confirmed and invoices get followed up, "
         "inside the tools you already use. You approve every message before it goes out.")
PROOF = ["Fixed price, agreed in writing", "You own everything I build", "English, French and Arabic"]
FEED_NOTE = "What a setup like this handles in one morning. Sample data."

SERVICES_HEAD = "What I do."
SERVICES_INTRO = "Find the one that sounds like what you need. If you're not sure, ask for the free review and I'll tell you."
# name, what you get, project number in CASES + PRODUCTS, link to that project, price line in PRICING
SERVICES = [
 ("Websites and online shops",
  "A site designed, written and built from scratch, or a shop on Shopify or Etsy. It's set up so people find you on Google and in AI answers like ChatGPT.",
  3, "A lawyer's website in three languages", "Websites and online shops"),
 ("Booking apps and dashboards",
  "Clients book and pay on one screen. Your team sees its numbers in one place. I also build client portals, internal tools and custom connections between your software.",
  2, "A yoga studio's booking app", "Applications and integrations"),
 ("Automation",
  "The follow-ups, confirmations, first screening, weekly reports, newsletters and social posts you do by hand get prepared for you. You check them and press send.",
  0, "A website that lists new roles by itself", "Automation"),
 ("AI assistant setup",
  "Most people use a fraction of what Claude or ChatGPT can do. I connect yours to your own files and tools, teach it the tasks you repeat with custom skills, and show your team how to use it.",
  4, "A journalist's AI assistant", "AI assistant setup"),
 ("Brand and content",
  "A logo and visual identity, illustration, video and motion graphics, plus a simple way to keep posting in your own voice.",
  1, "A guesthouse's hand-drawn identity", "Brand and content"),
]
ASK = "Ask about this"
TOOLS_HEAD = "It works with the tools you already have."
TOOLS_TEXT = ("Email, calendar, Slack, spreadsheets, your CRM or industry software, Shopify, Etsy, Substack, LinkedIn and Instagram. "
              "If two of your tools can't talk to each other yet, I build the connection.")

WORK_HEAD = "What I've built for clients."
# by project number: what kind of work, for whom, title, one sentence, where it stands
WORK = {
 0: ("Website and automation", "Executive search firm, Washington D.C.", "New roles appear on the website by themselves.",
     "The firm adds a role to its recruiting system once, and nobody has to retype it for the site.", "Live"),
 2: ("Booking app", "Yoga studio", "Choose a class and pay on one screen.",
     "Clients used to book through Instagram messages.", "Live"),
 3: ("Website", "Lawyer, Tunis", "A lawyer's website in French, Arabic and English.",
     "Clients abroad can see how to start a case from where they live, and message the office in one tap.", "Built, in review before launch"),
 1: ("Brand and print", "Guesthouse, La Marsa", "An identity drawn by hand from the house's own tiles and doors.",
     "It's on everything guests hold, from the room card to the dinner menu.", "Print delivered, website in progress"),
 4: ("AI assistant setup", "Video journalist", "An AI assistant that fits the way his week runs.",
     "The tasks he repeats are done the same way every time.", "Delivered in 2026"),
 5: ("Recruiting software", "Vero", "Vero ranks CVs and shows why.",
     "Each score sits next to the lines in the CV that earned it. The recruiter decides.", "In use"),
 6: ("Market analytics", "ZonedInOut", "ZonedInOut scores stocks, funds and crypto every trading day.",
     "It shows how far a price has drifted from its average. It's a scoring tool, not financial advice.", "In use"),
 7: ("Decision dashboard", "My own desk", "A dashboard that shows me what to do next.",
     "It checks live data against rules I wrote in advance, and logs every decision.", "In daily use"),
}
OWN_HEAD = "Products I built and run myself"
FILMS_HEAD = "Video and motion"

STEPS_HEAD = "How it works, and what it costs."
STEPS_INTRO = "Every build has one fixed price, agreed in writing before I start. No hourly billing. Prices are in US dollars."
# title, text, price: a line name in PRICING, or plain words
STEPS = [
 ("Free review", "Tell me about your business. I send back one page with the first three things I'd fix. No call needed.", "Free review"),
 ("Audit", "Every project needs one, websites included. I look at how you work today and rank what to fix first. The fee counts toward the build.", "Systems audit"),
 ("Build", "We start with the first thing on that list. The starting price for each service is listed above.", "Automation"),
 ("Handover", "The code, the domain and the accounts are yours. I train your team too.", "No extra cost"),
 ("Support", "Only if you want it. Small changes and new automations as you grow. Cancel anytime.", "Ongoing support"),
]
STEPS_BTN = "Start with the free review"

WHY_HEAD = "What working with me is like."
WHY = [
 ("You talk to me.", "I do the work myself, and I explain it in words your team can repeat."),
 ("You stay in control.", "The system prepares the work. You or your team approve it before a client sees anything."),
 ("You get honest advice.", "If something isn't worth building, I'll tell you in our first conversation."),
]
SEND = "Send my request"
FAQ = [
 ("What's the difference between the free review and the audit?",
  "The review is one page with the first three things I'd fix, based on what you tell me. The audit is paid and goes deeper: I look at how you work today and rank what to fix first, so we both know what to build and why."),
 ("Do I need the audit if I only want a website?",
  "Yes. I do it before every build, so the site is planned around how your business works. The fee counts toward the price of the build."),
 ("Do I have to change the tools I use?",
  "No. I build around your existing email, calendar, spreadsheets and software. Replacing tools that already work is the most expensive way to automate."),
 ("What if the AI gets something wrong?",
  "You catch it before anyone else sees it. Nothing reaches a client until someone on your side approves it, and that step can't be switched off."),
 ("Why not hire an automation freelancer?",
  "An automation is one piece. I also build the website or app it runs in, write the content that feeds it, and can make the short video that explains it to your clients."),
 ("Where do you work?",
  "Remotely, with clients in different countries. Calls are scheduled in your time zone."),
]
# menu: name, section, project shown beside it
MENU = [("What I do", "#services", 2), ("Work", "#work", 0), ("Steps and prices", "#process", 5), ("Questions", "#questions", 1), ("Free review", "#contact", 3)]
