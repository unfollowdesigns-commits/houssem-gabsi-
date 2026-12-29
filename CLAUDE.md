# Houssem Gabsi studio site

Read this first, every session.

## What this is
A one-page static site, live on Vercel. Vercel redeploys on every push to this repo.
Vercel serves the site from the top level of this repo. The Root Directory setting in the Vercel project must stay empty.

## How it is built
`index.html` is generated. Do not edit it by hand.

- `_source/cases.py`: all the wording. Hero line, services, the cases (client work and own products), systems, working rules, process, questions.
- `_source/parts.py`: the capacity grid and the enquiry diagram wording.
- `_source/icons.py`: the small line icons.
- `_source/build.py`: layout, styles, motion, and the script that writes `index.html`.
- `_source/posts/*.json`: the blog posts. Each file is a list of posts; the build writes `/blog/` and one page per post, and adds them to the sitemap and `llms.txt`. Same wording rules as the rest of the site.
- `_source/scenes.py`: the small moving scenes in the Systems section and on the blog cards.
- `_source/flows.py`: the moving diagram and three steps shown when a Connections card is opened.
- `_source/v2.py`: version 2 of the home page (paper and ink, very big type, one project per screen), written to `/v2/` for comparison. Not indexed. Run `python3 v2.py` after `build.py`.
- `_source/v4.py`: the v3 scroll film in the main site's look, without the 3D rope (Houssem, 7 Dec 2026) (dark blue panels, pill menu, main type sizes, project drawings instead of the tunnel), written to `/v4/`. Not indexed. Run after `build.py`.
- `_source/v5.py`: version 5 of the home page, built the way agency sites are built to bring in enquiries (Houssem, 8 Dec 2026): hero with a sample of handled work, selected work, services with starting prices, how I work, process, prices, questions, and the enquiry form on the page. Written to `/v5/` through `v5menus.py`, with menu style 8 (a small pill at the top that stretches into the whole menu), chosen by Houssem on 9 Dec 2026 (style 9, page drop, before that). Since 27 Dec 2026 the project cards show real pictures where there is one (`SHOTS` in v5.py, files `media/card-*.webp`; the rest keep their drawing until Houssem sends pictures), cropped so no client name shows, and his three films sit under the work and play only when pressed. On the same day Houssem said the offer was confusing, so its wording moved to `_source/v5words.py` and each thing is said once: hero, what I do (each service with its price and a real project), work, steps with prices, what working with me is like, questions, form. Prices still come from `PRICING`. On 29 Dec 2026 the menu pill was made to step aside while reading down (it returns on the way up), each service got an "Ask about this" link that ticks it in the form, and on phones the work became rows to swipe. Projects without a picture use the drawings in `_source/v5draw.py`. Not indexed. Run after `build.py`.
- `_source/v5menus.py`: ten menu styles on version 5, to try one by one with a switcher at the bottom (Houssem, 8 Dec 2026). Written to `/v5/menus/`. Not indexed. Run after `v5.py`.
- `_source/menu_core.py`: shared menu code (CSS filter for one style, open and close script), used by `v5menus.py` and `menus_kit.py`.
- `_source/menus_kit.py`: the ten menu styles saved one by one as standalone templates in `/menus/` (one folder per style, only its own code), with a preview page of all ten and `menu-styles.zip` (Houssem, 8 Dec 2026). Not indexed. Run after `v5menus.py`.
- `_source/v3.py`: version 3 of the home page, a film in chapters driven by scroll (a thread that ties itself into a knot), written to `/v3/` for comparison. Not indexed. Run `python3 v3.py` after `build.py`. Its motion is bolder than the main page on purpose (Houssem, 7 Dec 2026).
- `_source/make_og.js`: renders the share pictures (`og.png` and `blog/<slug>/og.png`). Run it after the build, with the site served on port 8765, whenever a post or the headline changes.
- The build also writes `blog/feed.xml` (RSS) and the IndexNow key file at the top level. Do not delete the key file.

To change the site: edit the files in `_source`, then run

    cd _source && python3 build.py

It writes `../index.html` and `../llms.txt`. Open the page in a browser, check it, then commit and push.

`llms.txt` is a plain-text summary for AI assistants. It is generated from the same lists as the page. Do not edit it by hand.

## What the studio offers
Keep all of these on the page. Houssem has had to repeat them.
- Websites, online shops (Shopify, Etsy), booking applications, dashboards, internal tools.
- Automation inside the tools a business already has: follow-up, bookings, screening, reports, newsletters, social media scheduling.
- Connections between tools: email, calendar, Slack, spreadsheets, CRMs and industry software, Shopify, Etsy, Substack. Do not name Loxo or BrightHire anywhere (Houssem, 5 Dec 2026).
- Setting up Claude and other AI assistants for a team, connected to its own data, including custom Claude skills for the tasks a team repeats. Most people use a fraction of what the assistant can do. That gap is the studio's main offer.
- SEO and GEO (visibility in AI answers).
- Brand identity, illustration, content, video editing, motion graphics.
- Own products: Vero and ZonedInOut.

## Rules
- Plain, professional language. No jargon, no buzzwords, no em dashes.
- Nothing invented: no numbers, quotes or results that were not given by Houssem. Fictional or illustrative data is always labelled, briefly, as "sample" data. Do not write "fictional firm" or "not a client's figures".
- Clients are not named. Cases are titled by the work, with the client type underneath.
- Audience: any business, from an independent professional to an established firm. The page must not read as if it serves one industry. Recruiting is one example among several. Not "founders", not "struggling".
- No background or CV content on the page. It shows what the studio builds.
- Do not advertise speed of delivery.
- Prices: the starting prices in `PRICING` (cases.py) were lowered with Houssem's OK on 29 Dec 2026 (audit $300, automation $900, AI assistant setup $1,200, websites $1,500, applications $3,000, brand $900, support $200 a month). Before that they were set on 17 Nov 2026 at the average market price. The same prices are written in `posts/posts6.json` and in `priceRange` in `build.py`, so change them together. Change them only when he asks.
- The questions section and the hidden structured data are generated from the same list in `cases.py`, so they always match.
- The page title and search description are set at the end of `cases.py`. The site address is set near the structured data in `build.py`.
- The wording in `cases.py` and `parts.py` was rewritten in the new voice on 5 Dec 2026 with Houssem's approval.
- The hero (eyebrow, headline, intro, proof line) was rewritten on Houssem's request on 5 Dec 2026 to bring in clients. The hero is one screen, with no scroll story.

### Voice rules (new voice, approved by Houssem on 5 Dec 2026)
- Speak to the reader as "you". Houssem speaks as "I"; the studio is called Loose Ends.
- Write like a person talking to a client: short, warm, concrete. No slogans, no clever heading formulas, no "X, not Y" rhythms.
- Headings say plainly what the section is about. They may end with a full stop.
- Say each idea once. The approval rule ("nothing goes out without your OK") appears where it matters, not in every section.
- Be honest about who the studio serves: businesses and independent professionals of any size, not only "firms".
- No counts that make the studio look small. Use the loose end idea in three places only: process step 1, the work heading and the closing heading.
- Motion stays calm: content fades in once, the hero background drifts slowly, nothing loops or performs.

### Other rules
- Keep `tools/`, `downloads/`, `fonts/` and `media/` as they are unless asked.
- The page's two typefaces are served from `fonts/` (Fraunces and Archivo). The page loads nothing from other sites.
- Commit and push to the working branch after every step, without asking (Houssem, 16 Nov 2026). The branch only produces a Vercel preview.
- Nothing goes onto `main`, which is the live site, without Houssem's OK.

## Before pushing
Run the build, open the page, and check: the Before / After switch, the accordions, the menu marker, a phone-width view, and that there are no script errors.
