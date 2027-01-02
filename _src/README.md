# Source for drlochab.com

This folder is not published (Jekyll skips folders starting with `_`). It holds everything needed to rebuild the site and make social media images.

## Rebuild and publish the site
Requirements: Python 3 with Pillow, Node.js.

    sh _src/publish.sh

Build from a full clone (`git fetch --unshallow` first if the clone is shallow): `datePublished` comes from the first commit of each page, and a shallow clone shifts it (the build prints a warning).

This runs `build_site.py` (English home, Hindi home, and all condition, procedure and answer pages via `build_pages.py`) into `_src/site/`, then copies the result to the repository root. The live tip files (`/tips.json`, `/ibs.json`, `/hi/tips.json`, `/hi/ibs.json`) are never overwritten; the copies in `_src` only exist so the build runs.

## Where content lives
- `lochab-gastro.html`: the English home page (markup, styles, script, data for symptoms, conditions, procedures, myths, diet guides, illustrations).
- `hindi.py`: Hindi text for the home page. Every English string it lists must still exist, or the build stops, so English edits need a matching Hindi update.
- `seo_en.py` / `seo_hi.py`: extra content for condition, procedure and answer pages (same order as the home page lists). Add a new answer page by appending to `ANSWERS` in both files. The 16 pages added on 17 Oct 2026 live in `answers_more_en.py` / `answers_more_hi.py`, and 14 biliary, pancreatic, cancer and TB pages in `answers_more2_en.py` / `answers_more2_hi.py`, and 18 everyday topics in `answers_more3_en.py` / `answers_more3_hi.py`; weekly new answers are appended to `answers_more_en.py` / `answers_more_hi.py`, and an answer can carry `updated=(iso, English date, Hindi date)` for its own 'Updated' line and dateModified (all are appended to `ANSWERS`, so `seo_en.ANSWERS` is the full list) (with `COND_LINKS` adding them to condition pages); the home page groups answers into Liver, Stomach and bowel, and Tests (sets in `build_site.py`). Every new answer page also gets a diet box and 3 to 4 common questions in `answers_extra_en.py` / `answers_extra_hi.py` (keyed by slug; the build checks both languages match). Condition pages without a home-page diet guide get their diet box from `cond_diet_en.py` / `cond_diet_hi.py` (keyed by condition slug).
- `SPECIAL` in `seo_en.py` / `seo_hi.py`: longer guides for a group of patients (for example pregnancy) at `/guides/<slug>/`. Each gets a card in the home page "Guides" section and a callout on the condition and procedure pages listed in its `conds` and `procs`. Each guide lists its sections in `blocks` (cards, probs, attn, urgent, pre, diet, test, care, who) and its "On this page" labels in `toc`. Illustrations are in `guide_art.py`. `SEASONAL` in `seo_en.py` / `seo_hi.py` adds a slim banner under the header of every page linking to a timely guide; it disappears after its `until` date, both at build time and in the browser. Current guides: Navratri fasting (banner until 21 Oct 2026), pregnancy, children (Dr. Lochab sees teenagers 12+; younger children are referred to their paediatrician) and adults over 60.
- `seo_proc_en.py` / `seo_proc_hi.py`: the longer procedure-page content (how it works, before, on the day, after, risks, warning signs, other options, a Gurugram section and extra FAQs), added 17 Oct 2026. The home page keeps its short procedure summaries.
- `build_pages.py` + `pages.css`: template for those pages, with structured data, breadcrumbs and hreflang.
- `brand/`, `fonts/`, `dr-lochab.jpg`: logo, fonts (Young Serif, Figtree, and Devanagari subsets of Tiro Devanagari Hindi and Mukta for Hindi images, all OFL licensed) and portrait.

## Explore your digestive system (home page hub)
`hub.py` builds the conditions section on the home page: a body map and organ tabs, with one organ panel shown at a time (common problems, questions and tests, procedures) and a collapsed A to Z list of every topic. It replaced the long conditions list and the separate answers section on 17 Oct 2026. Condition cards come from `CONDITIONS` in the page source; answer pages that describe a condition are listed in `PROBLEMS`, other answers in `QS`, procedures in `PROCS`, all by organ. When a new answer page is added, add its slug to `PROBLEMS` or `QS` so it appears in the hub (it is always in the A to Z list only if it is in one of these). Procedures on the home page are compact tiles (a swipeable row on phones) linking to their full pages.

## Myth Buster and fibre counter
- Myth Buster (home page, `#myths`, plus a teaser in the hero) reads `/myths.json` and `/hi/myths.json`. Each entry: `date` (YYYY-MM-DD, IST), `answer` (`myth` or `fact`), `claim`, `verdict`, `truth`, `do`, `doctor` (may be empty), `art` (one of milk, drop, stones, pill, shield, liver, scope, glass, eye, colon, roll, tablets) and `link` (site path without slashes, may be empty). Every entry dated today or earlier is shown in a swipeable carousel (newest first, up to 20), each with its own Myth/Fact buttons; the newest carries a "New" badge. A new myth goes live every Monday and Thursday, added a week ahead in the Sunday tips pull request. The Hindi file keeps the same `date`, `answer`, `art` and `link` as English. Like the tip files, these live files are never overwritten by `publish.sh`; the copies in `_src` (`myths.json`, `myths-hi.json`) only exist so the build runs. `_src/myths/make_myths.py` was the one-off seed.
- Thali meter (fibre, protein and fat gauges) is a tab in Gut Health Daily (`#fibre` opens it, as does the card at the top of the home page). Foods are in `FOODS` inside the `/*PLAY*/` block of `lochab-gastro.html`, each with category `c` and grams of fibre `f`, protein `p` and fat `t` per serving; targets and zones are in `METERS` (fibre at least 25 g, protein 45 g, total fat limit 60 g). Values were reviewed on 17 Oct 2026 against IFCT 2017 and USDA FoodData Central; cooked dishes include about 1 tsp oil per katori. `thali_foods.py` keeps the reviewed table with the basis for every number. The Hindi block is `PLAY_JS` in `hindi.py` and must list the same foods in the same order. Saved lists are keyed by position in `FOODS`, so add new foods at the end (category headings follow the key order of `FT.cats`, not the array order); generate both arrays with `thali_foods.js("en")` / `js("hi")`. 47 foods and drinks were added on 18 Oct 2026 (97 in all), with new groups for drinks (`k`), eggs/chicken/fish/meat (`n`) and sweets (`s`). Visitors' guesses and today's fibre list are kept only in their own browser.

## Social media images
Requirements: Python Playwright with Chromium (`python3 -m playwright install chromium`). Run `build_site.py` first, which writes `data-en.json`.
- `social/make_posts.py`: Instagram posts and carousels (1080x1350) to `_src/out/instagram/`. Edit the `POSTS` dictionary.
- `social/fatty_liver.py`: Google post image (1200x900) and A4 patient handout.
- `social/make_catalogue.py` + `social/condition_art.py`: square WhatsApp catalogue images and custom condition drawings.
- `social/week_2026_10_12.py`: example of a full week (Instagram EN and HI, Google post, WhatsApp Status) in one script.
- `social/week_2026_10_26.py`: week of 26 Oct 2026 (Myth or fact? carousel from myths.json, Karwa Chauth in Hindi, indigestion carousel, Google post, 3 WhatsApp Status, broadcast).
- `social/week_2026_11_02.py`: week of 2 Nov 2026 (Myth or fact? ultrasound carousel, pain under the right ribs carousel, Diwali "5 days, 5 diyas" in Hindi, Google post, 3 WhatsApp Status, broadcast).
- `social/week_2026_11_09.py`: week of 9 Nov 2026 (Myth or fact? chest pain after a heavy meal, loss of appetite carousel with a hunger meter, Chhath Puja nirjala fast in Hindi, Google post, 3 WhatsApp Status, broadcast).
- `social/week_2026_11_16.py`: week of 16 Nov 2026 (Myth or fact? piles carousel, undigested food in stool carousel for World Toilet Day, Dev Uthani Ekadashi in Hindi, Google post, 3 WhatsApp Status, broadcast).
- `social/week_2026_11_23.py`: week of 23 Nov 2026 (Myth or fact? biopsy carousel, nausea and vomiting carousel, Guru Nanak Jayanti langar post in Hindi, Google post, 3 WhatsApp Status, broadcast).
- `social/week_2026_11_30.py`: week of 30 Nov 2026 (WhatsApp only: 3 Status images in three different styles (labelled diagram, comic strip, whiteboard sketch in Hindi) and the broadcast; Instagram and Google come from the Buffer tasks).
- `social/week_2026_12_07.py`: week of 7 Dec 2026 (WhatsApp only: left side pain infographic, weight-loss injection split screen, Hindi wedding-buffet flat vector, broadcast).
- `social/week_2026_12_14.py`: week of 14 Dec 2026 (WhatsApp only: B12 isometric 3D path, Hindi Kharmas winter-sweets thali flat-lay, winter stomach bug photo-led with his portrait, broadcast).
- `social/week_2026_12_21.py`: week of 21 Dec 2026 (WhatsApp only: hepatitis B family in 3D clay world, winter constipation bold typographic card, Hindi Christmas/New Year party 1-1-1 rule in paper-cut collage, broadcast).
- `social/week_2026_12_28.py`: week of 28 Dec 2026 (WhatsApp only: mouth ulcers in cinematic glass 3D, burping and hiccups labelled diagram, Hindi New Year resolutions comic strip 2x2, broadcast).
- `social/week_2027_01_04.py`: week of 4 Jan 2027 (WhatsApp only: bad breath cinematic journey inside the body, Hindi cold-wave piles and fissure whiteboard, worms in children icon infographic, broadcast).
- `social/log.md`: what has already been made and posted, to avoid repeats.

See `BRAND.md` for colours, type, voice and rules.


## Festival guides and banners
- The Diwali guide lives in `diwali_guide.py` (EN, HI and its banner text) and is inserted first in `SPECIAL`. `seo_en.SEASONAL` is a list of banners with `slug`, optional `start` and `until`; `seo_hi.SEASONAL` holds the Hindi text in the same order. Each banner shows only between its start and until (checked at build time and in the browser), so several festivals can be queued ahead.

- Winter and wedding season guide: `winter_guide.py` (EN, HI), inserted after Diwali in `SPECIAL`; its `SEASONS` list also holds the banner calendar to Oct 2027. `seasonal_calendar.md` lists every season, the dates and the guides still to write (Ramzan by 10 Jan 2027, Holi by 20 Feb 2027). Banners can link to an answer page with `kind="answers"`.

## Technical (19 Oct 2026 audit)
- Fonts are self-hosted (no Google requests): `webfonts/` (woff2 + `fonts.css` Latin, `fonts-hi.css` Devanagari, OFL licence), copied to /assets/fonts/ by `build_site.py`. Devanagari uses font-display: optional so Hindi pages never jump. The older `fonts/` folder is only for the social-image scripts.
- `site.webmanifest` and icons (192, 512, maskable) are generated by `build_site.py`; `404.html` by `not_found.py`.
- Print styles in `pages.css` give clean diet charts and guides on paper (header, booking panel, diary and share links hidden).
- WhatsApp green is #167A3E (passes 4.5:1 contrast with white text). Check new colours with axe-core in light and dark mode.

## Diet charts and food diary (19 Oct 2026)
- Pages: /diet-charts/ (index with the food diary) and 12 chart pages, EN + HI, built by `diet_charts.py` from `build_pages.build()`.
- Rules (language-independent): `diet_rules.py` — food tags (group, flags, meal fit) for every food in `thali_foods.F`, 14 diary plans with targets (protein per kg, fibre, fat limit, vegetables, fruit, water, fried/sugary/salty limits, small meals, bedtime snack) and good/limit/avoid rules, comorbidity rules (diabetes, BP/heart, kidney, pregnancy, lactose, over 65), and the chart pages. `check()` stops the build if a food has no tags or a rule names an unknown food.
- Text: `diet_text_en.py` / `diet_text_hi.py` (same keys, list lengths and veg/egg/non-veg codes; checked at build). Chart options start with V, E or N (W = Western).
- Food diary privacy is the same as the gut tracker: localStorage only (`dd-set`, `dd-day-YYYY-MM-DD`, cleared after 30 days), CSP with connect-src 'none'. Never add analytics or fetch calls.
- New foods go at the end of `thali_foods.F` with tags in `diet_rules.TAGS`; the Thali meter arrays are regenerated with `thali_foods.js()`.
- Linked from the home page (hook card, nav, Thali tab), every page header and footer, and the diet section of matching condition pages.

## Booking and sharing (19 Oct 2026)
- Home: a trust strip on phones (photo, credentials, live open/closed status from Arcura hours in India time) and reason/time chips that pre-fill the WhatsApp booking message, ending "(Found you on drlochab.com)".
- Inner pages: `page_extras()` in `build_pages.py` adds WhatsApp share links (under the byline and at the end of the article) and makes the booking buttons pre-fill a message naming the page the visitor was reading.
- Search snippets: `fit_title()` / `fit_desc()` in `build_pages.head()` shorten titles (about 60 characters) and descriptions (about 158) for every generated page.

## Daily features
- Food of the day: `food_day.py` (EN, HI, labels), injected at `/*FOOD*/` by `build_site.py`; one food per IST day, same order in both languages.
- Stool check tool: `stool_check.py`, built at /tools/stool-check/ by `build_pages.build()`.
- WhatsApp Channel: set `WA_CHANNEL` in `build_pages.py` to the channel invite link; the join block then appears under today's tip and in every page footer.
- Gut Health Tracker: `gut_tracker.py`, built at /tools/gut-tracker/. Privacy rules are in the module docstring: localStorage only, CSP with connect-src 'none', optional AES-GCM PIN encryption. Never add analytics, fetch calls or third-party scripts to this page.

## Local SEO (18 Oct 2026)
- `local_pages.py`: Gurgaon landing page and About page (EN + HI), plus the shared Physician structured data (hours, address, sameAs) used on the home page. Update hours and sameAs there.
- `hinglish.py`: Roman-script Hindi search phrases shown on Hindi pages; add entries for new pages.
- Titles use 'Gurgaon (Gurugram)' (`city` and `where` in `build_pages.L`).

### 21 Oct 2026: one diet section
- The "Diet guides" tab in Gut Health Daily is now a "Diet charts" tab: cards for the 12 chart pages (from `diet_rules.PAGES` and `diet_text_*.PAGES`), the food diary button and "All diet charts". Built by `build_site.diet_tab()` into `<!--DIET_TAB-->`.
- The `const GUIDES` data stays in `lochab-gastro.html`: `extract.js` uses it for the diet sections on condition pages. Only the picker UI was removed.
- Phones (≤760px): a floating "Diet charts" pill bottom left (`build_pages.diet_fab()`, class `fab fab-diet`), on the home page and all inner pages except the diet chart pages themselves (`footer(lang, diet=False)`).
- Tablets: the header keeps the "Diet charts" link (`.nav-diet`) when the other text links hide. Inner-page header nav now hides at 760px, same as the home page.

### 22 Oct 2026: audit fixes
- Home page no longer jumps while loading (layout shift 0.17 → 0.04 on phones): the gut tracker card is rendered in HTML by `build_site.trk_card()` (`<!--TRK_CARD-->`), and the card and hook tiles sit above the heading in the source instead of being moved there with CSS `order`. JS only swaps the wording for returning tracker users.
- Seasonal banner is one compact row on phones (button shows only the arrow, with an aria-label).
- Gut Health Daily tabs fit on a 360px phone without sideways scrolling.
- Diet chart pages have a "Print or save as PDF" button (`print_btn`).
- Tracker and stool check breadcrumbs say "Tools" and link to Gut Health Daily, not "Answers".
- Condition pages: the diet box heading is "What to eat" ("क्या खाएँ"), since full diet charts are separate.
- Breadcrumb links are at least 24px tall (tap targets).
- Favicon: SVG first, 96px PNG fallback (was a 58 KB 512px PNG).
- The build joins " →" with a non-breaking space so arrows never wrap alone onto a new line.

### 22 Oct 2026 (evening): bookings, preparation guides, liver test tool, speed, phone length, titles
- Symptom results on the home page end with "Book a visit about this" (WhatsApp, symptom named in the message); urgent symptoms show "Call 112" instead. Condition pages have the same button in "When to see a gastroenterologist" (`book_this`), with the page name in the message.
- Preparation guides (`prep_guides.py`): /guides/colonoscopy-preparation/ and /guides/endoscopy-preparation/ (EN + HI) with a planner (date and time of test → dated, timed plan, calendar reminders as .ics made in the browser, WhatsApp). Linked from the home procedures section (`<!--PREP_LINKS-->`) and from the matching procedure pages (`proc_note`).
- Liver test tool: built, then dropped at Dr. Lochab's request (medico-legal concerns). Not on the site and not in the repo.
- Hindi home: Devanagari font stylesheet loads without blocking, the unused GUIDES data is stripped from both home pages after extract.js has used it. (Tried `content-visibility:auto` on sections: it broke #visit / #faq jumps, so it was removed. Don't re-add it without fixing anchor jumps.)
- Links like drlochab.com/#visit re-jump once tips have loaded above (they used to land ~1,500px low).
- Phones: the large portrait becomes a small card (`dr-lochab-face.jpg`), section padding is tighter, qualifications are a compact two-column list. Home page 19.1 → 17.3 screens.
- Answer pages can carry `seo="..."` for a shorter search title; 10 added (EN + HI).
- Home header CSS is scoped to `.top nav` (floating buttons now sit in `<nav class="fabs">`). Keep `:not(.btn)` on colour rules so "Book a visit" stays white.

### 22 Oct 2026: automated checks
- `_src/tests/` holds the checks (data, static, browser). `publish.sh` refuses to publish if the static or data checks fail; GitHub Actions (`.github/workflows/site-checks.yml`) runs all three on every pull request and push. See `RELEASE.md` for releases, staging and rollback.
- Home page has built-in fallback content (`build_site.home_fallbacks`): today's tip, IBS tip, a myth, the symptom list and first answer, and the procedure tiles are in the HTML, so nothing is blank without JavaScript. Scripts replace them with the live versions.
- Stool check page now has the same Content-Security-Policy as the tracker (it can't send data anywhere).

### 22 Oct 2026 (late): references live; deeper pages and research list dropped
- `medical_review.py`: references (17 verified guidelines, `PAGE_REFS`), the "Medically reviewed by … on [date]" byline (`REVIEW_LOG`, filled only with dates Dr. Lochab actually reviewed), and `DEEP_LIVE` for approved deeper sections. `REFS_LIVE = False`, `REVIEW_LOG = {}`, `DEEP_LIVE = set()` until he approves.
- `cond_more_en.py` / `cond_more_hi.py`: batch 1 deeper sections (acidity/GERD, fatty liver), ~1,200 words per page with them.
- `research.py`: publications and presentations for the About page; `RESEARCH_LIVE = False` until titles and authors are confirmed.
- `PREVIEW=1 python3 build_site.py` shows all held content locally. **Never publish a PREVIEW build** (publish.sh builds without it).

- 22 Oct 2026, 21:30: Dr. Lochab approved the references (now live, collapsed at the end of 14 pages) and dropped the deeper sections and the publications list; those files were removed. The reviewed-by line stays off until he gives real review dates (`REVIEW_LOG`).

### 23 Oct 2026: second clinic
- `clinics.py` holds both clinics' sessions, the Arcura hours text (`ARCURA`: Mon–Sat 10 am–5 pm, Sun 9 am–1 pm from 30 Oct 2026) and the Apollo Clinic, Sector 52 details (OPD from 11 Nov 2026, moved from 6 Nov; timings to be added; booking by WhatsApp/phone or at the clinic). Change timings there only: it feeds the home 'open now' line, the visit section, booking chips, the 'Book a consultation' box, the Gurgaon and About pages and structured data. Apollo Clinic address: Netaji Subhash Marg, Indira Colony 1, Sector 52, Gurugram 122003.

### 23 Oct 2026: About page and AI note
- About page 'Training and qualifications' rewritten as cards with factual context for AFMC, Medical College Baroda, Lady Hardinge, Medanta (Padma Shri Dr Randhir Sud) and the EUS/ERCP fellowship; gold medal kept as part of the DrNB line. No rankings or superlatives (NMC guidelines on ethical advertising, 6 Oct 2026).
- Every page footer carries a small line: 'Prepared with AI assistance and reviewed by Dr. Kshitij Lochab.' (`build_pages.AI_NOTE`, NMC clause 7.2). Keep it in the muted text colour: lighter than that fails contrast.

## 27 Oct 2026: search descriptions
- `build_pages.fit_desc` no longer cuts descriptions off mid-sentence (120 pages ended in "…" or a stray "Dr."). It shortens the closing "Dr. Kshitij Lochab, Gurugram." line first, then ends at a full sentence (ignoring "Dr."), then at the last whole list item with "and"/"और".
- Condition pages: "<name>: <one-line summary> Symptoms, causes, tests and treatment. Dr. Kshitij Lochab, Gurugram." (EN + HI) instead of cut-off page text. Procedures without their own description get a complete fallback sentence.

### 31 Oct 2026: reviewed-by line, deeper sections, sitemap dates
- At Dr. Lochab's request, every condition, procedure, answer, guide and diet chart page carries "Medically reviewed by Dr. Kshitij Lochab on 31 October 2026" (`medical_review.REVIEW_ALL`; per-page dates go in `REVIEW_LOG`). Structured data `lastReviewed` follows.
- Deeper sections are live (`cond_more_en/hi.py` merges `deep/part*_en|hi.py`): all 14 condition pages (after "Treatment") and the answer pages for high SGPT/SGOT, typhoid and diet in jaundice (aimed at Hindi searches from Search Console). `medical_review.check()` stops the build if EN and HI differ in slugs, section counts or bullet positions.
- `dateModified` moves to the change date for pages in `medical_review.CHANGED` and pages with deeper sections; the sitemap now carries `<lastmod>` from each page's dateModified (today for the home pages).

### 7 Nov 2026: new pages and the reviewed-by line; home fonts inlined
- `medical_review.review_date()`: the 31 Oct `REVIEW_ALL` date now applies only to pages published on or before that date. Newer pages carry no "Medically reviewed" line and no `lastReviewed`/`reviewedBy` in structured data until Dr. Lochab reviews them and their date is added to `REVIEW_LOG`.
- `build_site.py` inlines the Latin `@font-face` rules from `webfonts/fonts.css` into both home pages (no render-blocking stylesheet on the first visit). Inner pages still link `fonts.css`.

### 12 Nov 2026: AI search readiness
- `robots.txt` (written by `build_site.py`, `AI_BOTS`) names the AI search, answer and training crawlers and allows them all (Dr. Lochab's choice), plus everyone else.
- `/llms.txt` (`llms_txt.py`): key facts about Dr. Lochab and every English page with its summary, rebuilt from the pages on each build.
- IndexNow: key file `/<INDEXNOW_KEY>.txt` from `build_site.py`; `.github/workflows/indexnow.yml` sends changed pages to Bing and other IndexNow engines after each push to main (run it by hand to send every page).
- Condition and procedure section headings are the questions they answer (`qheads.py`, EN + HI), e.g. "What causes fatty liver?" / "फैटी लिवर की वजहें क्या हैं?". New conditions or procedures need an entry there or the build stops.
- Every article page ends with an "About the author" box (`build_pages.author_box`, not on the About page). Medical pages' `author`/`reviewedBy` are now a `Person` (`build_pages.person`) who works for the practice (`Physician`); the About page's ProfilePage is about that Person.
- Not done, by choice: prices (Dr. Lochab: no prices for now).

### 12 Nov 2026: site audit, booking path, speed
Audit of all 219 pages (script errors, failed requests, overflow at 320/360/1280 px, dead anchors, images, axe-core in light and dark mode, Lighthouse, every home-page widget): the only bugs were `/#fibre` landing under the header, a slow Hindi home page, stale Apollo wording and a 404 page with no contact buttons. The bigger gaps were visibility (the site did not yet rank for his own name) and the number of steps to contact him on a phone.
- **Call next to WhatsApp everywhere on phones** (his choice). Floating buttons: Diet charts (left), round Call button and "Book" on WhatsApp (right). `.fabs` is now one fixed flex row (CSS in `lochab-gastro.html` and `pages.css`); labels in `build_pages.TAP`.
- **Home page first screen** (his choice): the doctor card (`.idstrip`) now has Call and WhatsApp buttons and a "Clinic timings and directions" link, then the heading; the tracker card and tool cards moved below the credentials. The floating Call/Book pair hides while those buttons are on screen (`.fabs.at-top`).
- **Doctor card on article pages** (`build_pages.doc_strip`, phones and tablets only): under the opening paragraph or short answer of every condition, procedure, answer, guide and diet chart page and the About and Gurgaon pages: photo, name, clinic, live "open now / next clinic" line (from `clinics.py`), Call and WhatsApp.
- **Apollo Clinic** now reads "By appointment: call or WhatsApp for timings" (his choice; change in `clinics.py` when timings are fixed).
- **Speed**: home sections below the hero use `content-visibility:auto` (not `#visit`: see the CSS comment). A script in the head sets `.cv-off` on `<html>` before any jump to an anchor, which fixes the anchor problem noted on 22 Oct. That script is `<script data-cv>` because `extract.js` reads the first plain `<script>`. Lighthouse phone: English about 97, Hindi about 83 (was about 76).
- **Visit counter** (he asked for one): on since 12 Nov 2026 evening (`build_pages.GOATCOUNTER = "drlochab"`, dashboard https://drlochab.goatcounter.com). He sent GoatCounter's standard script tag; the site uses its own few inline lines instead, which call the same `/count` address, so no outside script runs. Every public page sends one cookie-free image request per view and per tap on a `data-ev` button. Never on the private tool pages (`check_site.py` enforces it). No outside script is loaded.
- `tests/browser_check.js` gained three journeys: Call/WhatsApp present near the top and floating, floating buttons fit at 360 px, `/#fibre` lands correctly.

### 13 Nov 2026: changes from Search Console data
- `search_insights.md` (new): what people actually search, from his Search Console export for 14 Oct to 10 Nov. **Read it before choosing the weekly answer page or rewording titles**, and add a dated section for each new export.
- Answer pages can carry an optional `foods` block in `answers_extra_en.py` / `answers_extra_hi.py`: `foods=dict(h=heading, note=one caveat line, verdicts=dict(yes=..., some=..., no=...), items=[[question, "yes"|"some"|"no", one-line answer], ...])`. It renders as a grid of question cards after the diet box (`#foods`) and each item joins the FAQ structured data. Both languages must have the same number of items with the same verdicts (the build checks). First use: the jaundice diet page (14 foods).
- Bylines: a page changed after its review date now reads "... reviewed on 31 October 2026 · Updated 13 November 2026" (`medical_review.apply`). Add the page to `REVIEW_LOG` when he has reviewed the new text; the suffix then goes.

### 15 Nov 2026: guides follow the season
- `build_pages.guide_order()`: a guide whose banner in `SEASONAL` starts within 3 weeks or is running comes first on the home page and in condition-page callouts. Festival guides (`FESTIVAL_GUIDES`: Diwali, Navratri) out of season move to the end of the home list and leave the callouts; their pages stay live and come back to the top on their own when next year's banner is due (the order changes at each weekly rebuild).

### 17 Nov 2026: new OPD timings (three places, evenings only)
- `clinics.py` now holds all three OPDs: Apollo Hospitals, Golf Course Road (Tue, Thu, Sat 4–6 pm; urgent daytime consultations there only), Apollo Clinic, Sector 52 (Mon, Wed, Fri 6–8 pm) and Arcura Clinic, Sector 51 (Tue, Thu, Sat 6:30–8 pm). No Sunday OPD. `SESSIONS` allows half hours (18.5 = 6:30 pm).
- They feed the home 'open now' line and the doctor card on every article page (both now name the place), the home visit section (a third card for Apollo Hospitals with the urgent-daytime note), booking chips, the 'Book a consultation' box, the Gurgaon and About page FAQs (`clinics.schedule_sentence`), llms.txt and structured data (Arcura hours on the Physician; Apollo Clinic and Apollo Hospitals as `location` with their own hours).
- Announcement images: `social/opd_timings_v3.py` (the version to use; v2 and `opd_timings_nov2026.py` were earlier drafts) (Instagram EN + HI, story/Status EN + HI, Google Business image; captions and messages).

### 21 Nov 2026: Apollo Hospitals directions
- `clinics.APOLLO_HOSP` now has an address (Golf Course Road, Sector 28, Chakkarpur, Gurugram 122002, from apollohospitals.com), a map link and a 'Directions to Apollo Hospitals' button on the home visit section (EN + HI) and the Gurgaon page, which also lists Apollo Hospitals' hours. The map is a Google Maps search link; replace `APOLLO_HOSP["map"]` with the exact place link if Dr. Lochab sends one. Structured data carries the address, PIN and hasMap.

### 21 Nov 2026: booking section on phones, Hindi home speed
- Phones (≤760px): the visit section reads heading, phone number, then the three clinics as compact cards (Arcura, Apollo Clinic, Apollo Hospitals, each with hours and a Directions button), then the optional reason and time chips as one swipe row each, then "Message on WhatsApp". Done in CSS with `display:contents` and `order` (Arcura's block is wrapped in `.clinic1`); the Arcura-profile link is hidden on phones (still on the Gurgaon and About pages). Section height on a 390px phone: 2,525 → about 1,750 px (English), 1,590 px (Hindi). Desktop is unchanged.
- Home pages no longer force a layout while loading: the header height (`--hdr`) comes from a ResizeObserver, and the Myth Buster carousel measures its cards only when it comes within 800px of the screen (`mbBuild`). Lighthouse phone, Hindi home: about 83 → 86 (TBT about 470 → 380 ms); English about 95. The rest of the Hindi cost is shaping Devanagari text in Mukta/Tiro (tested: swapping font order or removing letter-spacing makes no difference; only dropping the web fonts does).

### 26 Nov 2026: Apollo Hospitals doctor profile
- His profile https://www.apollohospitals.com/doctors/gastroenterologist/gurugram/dr-kshitij-lochab is linked from the home page Apollo Hospitals card, every page footer, the About page ("Find me online", first) and the Gurgaon page buttons (EN + HI), and is in structured data (sameAs on the Physician and Person, Person `affiliation` Apollo Hospitals) and llms.txt. Constants: `local_pages.APOLLO_PROFILE`, `build_pages.APOLLO_PROFILE`, `clinics.APOLLO_HOSP["profile"]`.

### 12 Dec 2026: procedure "Read next" lists
- `seo_en.PROCS[...]["answer"]` may be a list of answer slugs: the endoscopy, colonoscopy, EUS and ERCP pages now list 4 related answers each. `build_pages.ANSWER_SEE` also links blood in stool → low haemoglobin, and the iron and B12 pages to each other.
### 15 Dec 2026: Practo and Apollo 24|7 profiles
- At his request: Practo (https://www.practo.com/gurgaon/doctor/kshitij-lochab-gastroenterologist, Arcura Clinic: clinic visit and video consult) and Apollo 24|7 (https://www.apollo247.com/doctors/dr-kshitij-lochab-4c5e52b2-7d9a-4bca-b660-e7fae7a2dea0, Apollo Clinic, Sector 52: clinic visit and online consult) are linked from every page footer, "Find me online" on the About page, the Gurgaon page buttons (EN + HI), sameAs on the Physician and Person structured data, and llms.txt. Constants: `build_pages.PRACTO` / `APOLLO247`, `local_pages.PRACTO` / `APOLLO247`. Tracking parameters are stripped from both links. Apollo Hospitals' own Practo listing for him can be added the same way once it is live.

### 18 Dec 2026: fixes from the 6 Dec review, search titles, two new pages
- Phones: one slim bottom bar on every page, Call · WhatsApp · Clinics (`build_pages.footer`, home `#fabs`; CSS in `pages.css` and `lochab-gastro.html`). The floating "Diet charts" pill is gone (it covered the hero and article text); diet charts stay in the header, footer and home cards. The bar still hides while the top or doc-strip Call/WhatsApp buttons are on screen.
- Home desktop hero: "Associate Consultant, Apollo Hospitals" credential and a "Consults at" line with the live next-clinic text (`#openNow2`, filled by the same script as `#openNow`). Home descriptions name all three clinics.
- One clinic order everywhere: Arcura Clinic, Apollo Clinic, Apollo Hospitals (`clinics.schedule`). Gurgaon page kicker names all three places and its duplicate Apollo line is gone; About card lists all three sessions (desktop); author box names all three places.
- WhatsApp booking messages end with a "Preferred clinic (Arcura / Apollo Clinic / Apollo Hospitals):" line.
- New pages `info_pages.py`: /your-first-visit/ and /for-doctors/ (EN + HI), linked from every footer, the Gurgaon page and llms.txt.
- Search titles rewritten for pages with impressions but no clicks (jaundice diet, burping and hiccups, pancreatitis and gallstone diet charts).
- Reviewed 15 Dec 2026 (his confirmation): GLP-1, low haemoglobin and left side pain answer pages (`medical_review.REVIEW_LOG`).
- Google Business Profile (Arcura): website button now https://drlochab.com/gastroenterologist-in-gurgaon/?utm_source=google&utm_medium=organic&utm_campaign=gbp-arcura (GoatCounter shows it as campaign gbp-arcura); appointment link is the Practo profile (15 Dec).

### 22 Dec 2026: home page order, preview pictures, Ramzan guide
- Home page order is now: hero, urgent signs, About, symptoms, conditions, procedures, booking, Gut Health Daily, myths, guides, FAQ. The heading starts "Gastroenterologist in Gurgaon". On phones long lists, the IBS tip and food of the day are folded (`.fold`, `.fold-btn` in `lochab-gastro.html`; one tap opens them), and the second portrait card is hidden. Phone length: English 18.4 → 15.9 screens, Hindi 16.6 → 14.3.
- Link-preview pictures: `social/og_images.py` makes one per page and language in `_src/og/` (copied to /assets/og/). **After adding a page: build, run `python3 _src/social/og_images.py`, then publish.** A page without one uses the shared og-image.jpg. Use `--all` after changing titles.
- The tip, IBS tip and myth built into the home page HTML come from the live files at the repository root, not the old `_src` copies.
- Review wording: a medical page without a review date says only "Prepared with AI assistance." in the footer (`build_pages.AI_NOTE_PENDING`, swapped in `medical_review.apply`). Adding its date to `REVIEW_LOG` brings back the reviewed wording.
- One time per test on every page: upper GI endoscopy 10 to 15 minutes, ERCP 30 to 90 minutes (to be confirmed by Dr. Lochab).
- `ramzan_guide.py`: guide with its sources in the docstring; banner 26 Jan to 12 Mar 2027.
