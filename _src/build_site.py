"""Builds the deployable drlochab.com folder (English at /, Hindi at /hi/) from lochab-gastro.html."""
import json, re, shutil, os, subprocess
from PIL import Image
import hindi, local_pages, clinics

OUT = "site"
shutil.rmtree(OUT, ignore_errors=True)
os.makedirs(f"{OUT}/hi")

src = open("lochab-gastro.html").read()
# 7 Nov 2026: the Latin @font-face rules (1.9 KB) are inlined on the two home pages, so the first screen no longer waits
# for a render-blocking fonts.css request (Lighthouse mobile: ~120 ms). Inner pages keep the cached link.
_fonts_css = "".join(l for l in open("webfonts/fonts.css", encoding="utf8").read().splitlines(True) if l.startswith("@font-face"))
src = src.replace('<link rel="stylesheet" href="/assets/fonts/fonts.css">', "<style>" + _fonts_css.replace("\n", "") + "</style>", 1)
# 12 Nov 2026: Bing Webmaster Tools site verification (Dr. Lochab's account). Keep it: removing it un-verifies the site in Bing.
BING_VERIFY = "D17A3BD49A74D3887ADBA01C904D085C"
src = src.replace("<title>", f'<meta name="msvalidate.01" content="{BING_VERIFY}">\n<title>', 1)

schema = {
    "@context": "https://schema.org",
    "@type": "Physician",
    "name": "Dr. Kshitij Lochab",
    "description": "Consultant gastroenterologist and therapeutic endoscopist in Gurugram, trained in EUS and ERCP.",
    "medicalSpecialty": "Gastroenterologic",
    "url": "https://drlochab.com",
    "telephone": "+91-9667104882",
    "image": "https://drlochab.com/dr-lochab.jpg",
    "logo": "https://drlochab.com/logo-mark.png",
    "sameAs": ["https://share.google/9ZndZsg6NHVxeQfYl", "https://www.apollohospitals.com/doctors/gastroenterologist/gurugram/dr-kshitij-lochab", "https://www.practo.com/gurgaon/doctor/kshitij-lochab-gastroenterologist", "https://www.apollo247.com/doctors/dr-kshitij-lochab-4c5e52b2-7d9a-4bca-b660-e7fae7a2dea0", "https://www.justdial.com/Gurgaon/Dr-Kshitij-Lochab-In-Front-Of-Cloudnine-Hospital-Gurgaon-Sector-51/011PXX11-XX11-260716174229-V1E9_BZDET"],
    "availableLanguage": ["English", "Hindi"],
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "Arcura Clinic, M2K Corporate Park & Shopping Plaza, 14, Mayfield Garden, Sector 51",
        "addressLocality": "Gurugram",
        "addressRegion": "Haryana",
        "postalCode": "122003",
        "addressCountry": "IN",
    },
    "location": clinics.location_ld(),
}

PAGES = {
    "en": dict(
        lang="en", url="https://drlochab.com/", up="",
        title="Dr. Kshitij Lochab | Gastroenterologist in Gurgaon (Gurugram)",
        desc=("Gastroenterologist in Gurgaon: Arcura Clinic (Sector 51), Apollo Clinic (Sector 52) and Apollo Hospitals. Guides to acidity, fatty liver and jaundice."),
        og="Clear answers about your stomach, liver and digestion, with a new gut-health tip every day."),
    "hi": dict(
        lang="hi", url="https://drlochab.com/hi/", up="../",
        title="डॉ. क्षितिज लोचब | गुड़गाँव में पेट और लिवर रोग विशेषज्ञ",
        desc=("गुड़गाँव में गैस्ट्रोएंटेरोलॉजिस्ट: आर्क्योरा क्लिनिक (सेक्टर 51), अपोलो क्लिनिक (सेक्टर 52) और अपोलो हॉस्पिटल्स। एसिडिटी, फैटी लिवर और पीलिया की आसान जानकारी।"),
        og="पेट, लिवर और पाचन से जुड़े सवालों के सीधे जवाब, और हर दिन सेहत की एक नई सलाह।"),
}

def head(p, extra_links=""):
    up = p["up"]
    return f"""<!doctype html>
<html lang="{p['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{p['title']}</title>
<meta name="description" content="{p['desc']}">
<link rel="canonical" href="{p['url']}">
<link rel="alternate" hreflang="en" href="https://drlochab.com/">
<link rel="alternate" hreflang="hi" href="https://drlochab.com/hi/">
<link rel="alternate" hreflang="x-default" href="https://drlochab.com/">
<meta name="theme-color" content="#0B6A5E">
<link rel="icon" href="{up}logo-mark.svg" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="96x96" href="{up}favicon.png">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:url" content="{p['url']}">
<meta property="og:title" content="{p['title']}">
<meta property="og:description" content="{p['og']}">
<meta property="og:image" content="https://drlochab.com/{"assets/og/home-" + p["lang"] + ".jpg" if os.path.exists("og/home-" + p["lang"] + ".jpg") else "og-image.jpg"}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": [dict(local_pages.physician(full=True), url=p["url"], logo="https://drlochab.com/logo-mark.png")]}, ensure_ascii=False)}</script>
{extra_links}"""

def split(html):
    end = html.index("</style>") + len("</style>")
    top = re.sub(r"<title>.*?</title>\n?", "", html[:end], count=1)
    return top.strip(), html[end:]

def hindi_source(s):
    missing = [en for en, _ in hindi.PAIRS if en not in s]
    if missing:
        raise SystemExit("Hindi build stopped. These English strings changed and need new translations:\n- "
                         + "\n- ".join(m[:90] for m in missing))
    for en, hi in hindi.PAIRS:
        s = s.replace(en, hi)
    a, b = s.index("const ORGANS="), s.index("const esc=")
    s = s[:a] + hindi.DATA_JS + s[b:]
    a = s.index("const GUIDES=[")
    b = s.index("\n];", a) + len("\n];")
    s = s[:a] + hindi.GUIDES_JS + s[b:]
    a, b = s.index("/*PLAY*/"), s.index("/*/PLAY*/")
    s = s[:a] + hindi.PLAY_JS + s[b:]
    s = s.replace('--display:"Young Serif", Georgia,', '--display:"Young Serif","Tiro Devanagari Hindi", Georgia,', 1)
    s = s.replace('--body:"Figtree", system-ui,', '--body:"Figtree","Mukta", system-ui,', 1)
    s = s.replace("</style>", "*{letter-spacing:0!important}\nbody{line-height:1.7}\n</style>", 1)
    left = re.findall(r'"(Loading|Share on|Try this|Showing all|Copy |Book a)[^"]*"', s)
    if left:
        raise SystemExit(f"Hindi build stopped: untranslated interface text {left}")
    return s

import html as _html
import seo_en, seo_hi, hub

def food_js(lang):
    """Food of the day data and labels for one language (see food_day.py)."""
    import food_day
    items = food_day.EN if lang == "en" else [dict(h, ic=e["ic"], col=e["col"]) for h, e in zip(food_day.HI, food_day.EN)]
    return "const FOD=" + json.dumps(items, ensure_ascii=False) + ";\nconst FO=" + json.dumps(food_day.LABELS[lang], ensure_ascii=False) + ";"

def home_fallbacks(lang, s):
    """Content built into the home page so nothing is blank or stuck on 'Loading' when JavaScript is off or fails
    (link previews, some crawlers, old phones). The page scripts replace all of it with the live versions."""
    import datetime
    esc = lambda x: _html.escape(str(x), quote=True)
    hi = lang == "hi"
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30))).date().isoformat()
    blk = s[s.index("const ORGANS="):s.index("const esc=")]
    out = subprocess.run(["node", "-e", blk + ";console.log(JSON.stringify({TIERS,SYMPTOMS,PROCS}))"], capture_output=True, text=True, check=True).stdout
    D = json.loads(out)
    pslug = json.loads(re.search(r"const PSLUG=(\[.*?\]);", s).group(1))
    pfx = "/hi/" if hi else "/"
    L = dict(try_=("आज यह करके देखें" if hi else "Try this today"), causes=("आम वजहें" if hi else "Common causes"), todo=("क्या करें" if hi else "What to do"),
             myth=("भ्रम" if hi else "Myth"), fact=("सच" if hi else "Fact"), mq=("भ्रम या सच?" if hi else "Myth or fact?"), more=("और पढ़ें" if hi else "Read more"),
             ibs_more=("IBS की और सलाह" if hi else "More IBS tips"),
             fb=("थाली मीटर इस्तेमाल करने के लिए अपने ब्राउज़र में JavaScript चालू करें।" if hi else "Turn on JavaScript in your browser to use the Thali meter."))
    def latest(fn):
        # 22 Dec 2026: read the live file at the repository root (the _src copies are only a fallback and go stale)
        live = {"tips.json": "../tips.json", "ibs.json": "../ibs.json", "myths.json": "../myths.json",
                "tips-hi.json": "../hi/tips.json", "ibs-hi.json": "../hi/ibs.json", "myths-hi.json": "../hi/myths.json"}[fn]
        items = [t for t in json.load(open(live if os.path.exists(live) else fn, encoding="utf-8")) if t["date"] <= today]
        return max(items, key=lambda t: t["date"]) if items else None
    def tip_html(t):
        return (f'<span class="cat">{esc(t["cat"])}</span><h3>{esc(t["title"])}</h3><p>{esc(t["body"])}</p>'
                f'<div class="try"><b>{L["try_"]}</b>{esc(t["try"])}</div>')
    t = latest("tips-hi.json" if hi else "tips.json")
    d = datetime.date.fromisoformat(t["date"]) if t else None
    months = ["जन॰", "फ़र॰", "मार्च", "अप्रैल", "मई", "जून", "जुल॰", "अग॰", "सित॰", "अक्तू॰", "नव॰", "दिस॰"] if hi else ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    days = ["सोमवार", "मंगलवार", "बुधवार", "गुरुवार", "शुक्रवार", "शनिवार", "रविवार"] if hi else ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    cal = (f'<div class="cal" aria-hidden="true"><span class="cal-m" id="calM">{months[d.month-1] if d else ""}</span><span class="cal-d" id="calD">{d.day if d else ""}</span>'
           f'<span class="cal-w" id="calW">{days[d.weekday()] if d else ""}</span></div>')
    tip = cal + f'<div class="tip" id="tipBody">{tip_html(t) if t else ""}</div>'
    ib = latest("ibs-hi.json" if hi else "ibs.json")
    m = latest("myths-hi.json" if hi else "myths.json")
    myth = ""
    if m:
        myth = (f'<article class="mb mb-fb"><div class="mb-body"><p class="mb-eyebrow">{L["mq"]}</p><p class="mb-claim">“{esc(m["claim"])}”</p>'
                f'<p><b>{L["myth"] if m["answer"] == "myth" else L["fact"]}:</b> {esc(m["verdict"])} {esc(m["truth"])}</p>'
                + (f'<p><a href="{pfx}{m["link"]}/" style="color:var(--warm-on-ink)">{L["more"]}&nbsp;→</a></p>' if m.get("link") else "") + "</div></article>")
    sym = "".join(f'<a class="sym" data-tier="{x["t"]}" href="#symptoms">{esc(x["l"])}</a>' for x in D["SYMPTOMS"])
    x0 = D["SYMPTOMS"][0]; cls, lbl = D["TIERS"][x0["t"]]
    symres = (f'<span class="pill {cls}">{esc(lbl)}</span><h3>{esc(x0["l"])}</h3><dl><div><dt>{L["causes"]}</dt><dd>{esc(x0["c"])}</dd></div>'
              f'<div><dt>{L["todo"]}</dt><dd>{esc(x0["a"])}</dd></div></dl>')
    procs = "".join(f'<a class="ptile ptile-fb" href="{pfx}{(sl if "/" in sl else "procedures/" + sl)}/"><span class="ptile-t"><b>{esc(p["n"])}</b></span>'
                    f'<span class="ptile-w">{esc(p["w"])}</span></a>' for p, sl in zip(D["PROCS"], pslug))
    return {"<!--TIP_FB-->": tip, "<!--IBS_FB-->": tip_html(ib) if ib else "", "<!--MYTH_FB-->": myth, "<!--SYM_FB-->": sym,
            "<!--SYMRES_FB-->": symres, "<!--PROC_FB-->": procs,
            "<!--FB_FB-->": f'<noscript><p class="small">{L["fb"]}</p></noscript>'}

def trk_card(lang):
    """The gut tracker card at the top of the home page, rendered in HTML so the hero does not jump when the script runs."""
    import food_day
    FO = food_day.LABELS[lang]
    esc = lambda x: _html.escape(x, quote=True)
    bars = "".join(f'<rect class="trk-bar" style="animation-delay:{i*.08:g}s" x="{x-3}" y="{39-h}" width="6" height="{h}" rx="3" fill="{"#F3C66B" if i == 4 else "#fff"}"/>'
                   for i, (x, h) in enumerate([[8,22],[16,12],[24,26],[32,16],[40,30]]))
    art = ('<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="5" y="40" width="38" height="2.5" rx="1.2" fill="rgba(255,255,255,.6)"/>' + bars
           + '<path d="M6 30 L16 22 L24 27 L32 15 L42 10" fill="none" stroke="#F3C66B" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/></svg>')
    return (f'<a class="trk" id="trkCard" href="tools/gut-tracker/"><span class="trk-art">{art}</span><span class="trk-k"><span class="trk-new">{esc(FO["trNew"])}</span>{esc(FO["trK"])}</span>'
            f'<span class="trk-q">{esc(FO["trQ"])}<small>{esc(FO["trSub"])}</small></span><span class="trk-go">{esc(FO["trGo"])}</span></a>')

def diet_tab(lang):
    """The 'Diet charts' tab in Gut Health Daily: one card per chart page, plus the food diary. Relative links work from / and /hi/."""
    import diet_rules, diet_text_en, diet_text_hi
    T = diet_text_en if lang == "en" else diet_text_hi
    esc = lambda x: _html.escape(x, quote=True)
    intro = ("Indian diet charts for 12 gut and liver conditions, with veg and non-veg options. The food diary shows what your day is missing."
             if lang == "en" else "पेट और लिवर की 12 बीमारियों के लिए भारतीय डाइट चार्ट, शाकाहारी और नॉन-वेज विकल्पों के साथ। फ़ूड डायरी बताती है कि आज के खाने में क्या कम है।")
    allc = "All diet charts" if lang == "en" else "सभी डाइट चार्ट"
    note = ("These are general charts. Your own diet may need changes based on your reports, other conditions and medicines."
            if lang == "en" else "ये सामान्य चार्ट हैं। आपकी रिपोर्ट, दूसरी बीमारियों और दवाइयों के हिसाब से आपकी डाइट में बदलाव की ज़रूरत हो सकती है।")
    cards = "".join(f'<a href="diet-charts/{slug}/"><b>{esc(T.PAGES[slug]["name"])}</b><span>{esc(T.PAGES[slug]["blurb"])}</span></a>'
                    for slug, _, _ in diet_rules.PAGES)
    return (f'<div class="dtab-top"><p>{esc(intro)}</p><div class="btns"><a class="btn btn-solid btn-sm" href="diet-charts/#diary">{T.UI["diary_btn"]}</a>'
            f'<a class="btn btn-ghost btn-sm" href="diet-charts/">{allc}</a></div></div><div class="dtab">{cards}</div>'
            f'<p class="small" style="margin-top:16px">{esc(note)}</p>')

def link_lists(lang):
    """Static, crawlable links from the home page to every condition, procedure and answer page."""
    pre = "/" if lang == "en" else "/hi/"
    S = seo_en if lang == "en" else seo_hi
    esc = lambda x: _html.escape(x, quote=True)
    cond = "".join(f'<a href="{pre}conditions/{b["slug"]}/">{esc(x["seo"])}</a>' for b, x in zip(seo_en.CONDS, S.CONDS))
    proc = "".join(f'<a href="{pre}procedures/{b["slug"]}/">{esc(x["seo"])}</a>' for b, x in zip(seo_en.PROCS, S.PROCS))
    LIVER = {"is-fatty-liver-reversible","diet-in-jaundice","alcoholic-hepatitis","aclf-acute-on-chronic-liver-failure","high-sgpt-sgot-liver-function-test",
             "ascites-fluid-in-abdomen","hepatic-encephalopathy","liver-abscess","liver-cancer-screening","when-is-liver-transplant-needed","fatty-liver-grade-on-ultrasound"}
    TESTS = {"is-endoscopy-painful","fibroscan-test","capsule-endoscopy","stool-tests"}
    grp = lambda slug: "l" if slug in LIVER else "t" if slug in TESTS else "g"
    heads = {"l": "Liver", "g": "Stomach and bowel", "t": "Tests and procedures"} if lang == "en" else {"l": "लिवर", "g": "पेट और आँतें", "t": "जाँच और प्रोसीजर"}
    ans = ""
    for k in ("l", "g", "t"):
        items = "".join(f'<a href="{pre}answers/{b["slug"]}/">{esc(x["q"])}<span aria-hidden="true">→</span></a>' for b, x in zip(seo_en.ANSWERS, S.ANSWERS) if grp(b["slug"]) == k)
        if items: ans += f'<h3 class="ans-h">{heads[k]}</h3><div class="answers">{items}</div>'
    h_c = "Detailed guides to each condition" if lang == "en" else "हर बीमारी की पूरी जानकारी"
    h_p = "Detailed guides to each procedure" if lang == "en" else "हर प्रोसीजर की पूरी जानकारी"
    import guide_art
    feats = ""
    import build_pages as _bp
    shown, off = _bp.guide_order()
    for g, x in [(seo_en.SPECIAL[i], S.SPECIAL[i]) for i in shown + off]:   # in-season guides first, past festivals last
        art = guide_art.ART[g["slug"]]("").replace('role="img" aria-label=""', 'aria-hidden="true" focusable="false"')
        feats += (f'<a class="feature" href="{pre}guides/{g["slug"]}/"><div class="feature-art">{art}</div><div>'
                  f'<h3>{esc(x["name"])}</h3><p>{esc(x["blurb"])}</p><span class="btn btn-solid">{esc(x["feature_btn"])} <span aria-hidden="true">→</span></span></div></a>')
    x0 = S.SPECIAL[0]
    guides = (f'<section id="guides" class="alt">\n    <div class="wrap">\n      <div class="sec-head">\n        <p class="eyebrow">{esc(x0["feature_kick"])}</p>\n'
              f'        <h2>{esc(x0["section_h"])}</h2>\n      </div>\n      <div class="features">{feats}</div>\n    </div>\n  </section>')
    import build_pages
    season = build_pages.season_bar(lang)
    return {"<!--SEASONAL-->": season, "<!--GUIDES_SECTION-->": guides, "<!--COND_LINKS-->": f'<div class="guides"><h3>{h_c}</h3><div>{cond}</div></div>',
            "<!--PROC_LINKS-->": f'<div class="guides"><h3>{h_p}</h3><div>{proc}</div></div>',
            "<!--ANSWER_LINKS-->": ans,
            "/*FOOD*/": food_js(lang),
            "<!--WA_CHANNEL-->": build_pages.channel_html(lang),
            "<!--HOURS-->": ('<dl class="hours">' + "".join(f"<dt>{d}</dt><dd>{h}</dd>" for d, h in clinics.ARCURA[lang]["dl"]) + '</dl>')
                            + f'<p><a style="color:var(--warm-on-ink)" href="{pre}gastroenterologist-in-gurgaon/">{local_pages.EN["more_local"] if lang == "en" else local_pages.HI["more_local"]} →</a></p>',
            "<!--ABOUT_LINK-->": f'<a class="about-more" href="{pre}about-dr-kshitij-lochab/">{local_pages.EN["more_about"] if lang == "en" else local_pages.HI["more_about"]} →</a>',
            "<!--FOOT_LINKS-->": f'<p class="foot-links"><a href="{pre}about-dr-kshitij-lochab/">{build_pages.FOOT_LINKS[lang][0]}</a> · <a href="{pre}gastroenterologist-in-gurgaon/">{build_pages.FOOT_LINKS[lang][1]}</a> · <a href="{pre}your-first-visit/">{build_pages.INFO_LINKS[lang][0]}</a> · <a href="{pre}for-doctors/">{build_pages.INFO_LINKS[lang][1]}</a> · <a href="{pre}tools/gut-tracker/">{build_pages.FOOT_LINKS[lang][2]}</a> · <a href="{pre}diet-charts/">{build_pages.L[lang]['dietnav']}</a></p>' + build_pages.social_html(lang),
            "<!--TRACKER-->": ('<a class="ibs-track" href="tools/gut-tracker/">' + ("Track your symptoms privately →" if lang == "en" else "अपने लक्षण निजी रूप से ट्रैक करें →") + '</a>'),
            "<!--TRK_CARD-->": trk_card(lang),
            "<!--AI_NOTE-->": f'<p class="ai-note">{build_pages.AI_NOTE[lang]}</p>',
            "/*OPEN_JS*/": clinics.open_js(lang),
            "/*TIMES*/": json.dumps([clinics.APOLLO_HOSP[lang]["chip"], clinics.APOLLO_CLINIC[lang]["chip"]] + clinics.ARCURA[lang]["chips"] + (["Video consultation"] if lang == "en" else ["वीडियो कंसल्टेशन"]), ensure_ascii=False),
            "<!--CLINIC2-->": clinics.home_block(lang), "<!--CLINIC3-->": clinics.home_block3(lang),
            "<!--PREP_LINKS-->": __import__("prep_guides").home_links(lang),
            "<!--DIET_TAB-->": diet_tab(lang),
            "<!--DIET_FAB-->": "",   # 18 Dec 2026: the phone bar is Call · WhatsApp · Clinics
            "<!--HUB-->": hub.hub_html(lang, hub.page_data(src[src.index("const ORGANS="):src.index("const esc=")] if lang == "en" else hindi.DATA_JS))}

for key, p in PAGES.items():
    s = src if key == "en" else hindi_source(src)
    for ph, block in link_lists(key).items():
        s = s.replace(ph, block)
    for ph, block in home_fallbacks(key, s).items():
        assert ph in s, ph
        s = s.replace(ph, block)
    assert "<!--HUB-->" not in s
    top, body = split(s)
    fonts = ('<link rel="stylesheet" href="/assets/fonts/fonts-hi.css">\n'
             if key == "hi" else "")
    path = f"{OUT}/index.html" if key == "en" else f"{OUT}/hi/index.html"
    open(path, "w").write(head(p, fonts) + top + "\n</head>\n<body>" + body + "\n</body>\n</html>\n")

for f in ["tips.json", "ibs.json", "myths.json", "dr-lochab.jpg"]:
    shutil.copy(f, OUT)
shutil.copy("tips-hi.json", f"{OUT}/hi/tips.json")
shutil.copy("ibs-hi.json", f"{OUT}/hi/ibs.json")
shutil.copy("myths-hi.json", f"{OUT}/hi/myths.json")
shutil.copy("brand/logo-mark.png", f"{OUT}/logo-mark.png")
shutil.copy("brand/logo-mark.svg", f"{OUT}/logo-mark.svg")
mark = Image.open("brand/logo-mark.png").convert("RGBA")
mark.resize((96, 96), Image.LANCZOS).save(f"{OUT}/favicon.png", optimize=True)
apple = Image.new("RGBA", (180, 180), "#F3F7F6")
apple.paste(mark.resize((180, 180), Image.LANCZOS), (0, 0), mark.resize((180, 180), Image.LANCZOS))
apple.convert("RGB").save(f"{OUT}/apple-touch-icon.png")

# small round-crop source for the phone trust strip (shown at 56 px)
ph = Image.open("dr-lochab.jpg").convert("RGB")
side = ph.width
ph.crop((0, int(ph.height * 0.04), side, int(ph.height * 0.04) + side)).resize((112, 112), Image.LANCZOS).save(f"{OUT}/dr-lochab-thumb.jpg", quality=82)
# tighter face crop for the phone portrait card (shown at 96px, so 2x = 192px)
fw = int(ph.width * 0.62); fx = (ph.width - fw) // 2 + int(ph.width * 0.04)
ph.crop((fx, int(ph.height * 0.06), fx + fw, int(ph.height * 0.06) + fw)).resize((192, 192), Image.LANCZOS).save(f"{OUT}/dr-lochab-face.jpg", quality=82)

# web app manifest and icons ("Add to home screen")
for size in (192, 512):
    icon = Image.new("RGBA", (size, size), "#F3F7F6")
    m = mark.resize((size, size), Image.LANCZOS); icon.paste(m, (0, 0), m); icon.convert("RGB").save(f"{OUT}/icon-{size}.png")
    mk = Image.new("RGBA", (size, size), "#0B6A5E")          # maskable: mark inside the 80% safe zone
    inner = int(size * 0.62); mm = mark.resize((inner, inner), Image.LANCZOS)
    pad = Image.new("RGBA", (inner, inner), "#F3F7F6"); pad.paste(mm, (0, 0), mm)
    mk.paste(pad, ((size - inner) // 2, (size - inner) // 2)); mk.convert("RGB").save(f"{OUT}/icon-maskable-{size}.png")
json.dump({"name": "Dr. Kshitij Lochab, Gastroenterologist", "short_name": "Dr. Lochab", "start_url": "/", "scope": "/", "display": "standalone",
           "background_color": "#F3F7F6", "theme_color": "#0B6A5E", "lang": "en",
           "description": "Gut and liver health guides, diet charts, a private gut tracker and appointments with Dr. Kshitij Lochab in Gurugram.",
           "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
                     {"src": "/icon-maskable-192.png", "sizes": "192x192", "type": "image/png", "purpose": "maskable"},
                     {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}],
           "shortcuts": [{"name": "Diet charts", "url": "/diet-charts/"}, {"name": "Gut health tracker", "url": "/tools/gut-tracker/"}, {"name": "हिंदी", "url": "/hi/"}]},
          open(f"{OUT}/site.webmanifest", "w"), ensure_ascii=False, indent=1)

# self-hosted fonts
shutil.copytree("webfonts", f"{OUT}/assets/fonts", dirs_exist_ok=True)

og = Image.new("RGB", (1200, 630), "#F3F7F6")
lock = Image.open("brand/logo-horizontal.png").convert("RGBA")
lw = 640
lock = lock.resize((lw, int(lock.height * lw / lock.width)), Image.LANCZOS)
og.paste(lock, (60, (630 - lock.height) // 2 - 20), lock)
photo = Image.open("dr-lochab.jpg").convert("RGB")
og.paste(photo.resize((504, 630), Image.LANCZOS), (1200 - 504, 0))
og.save(f"{OUT}/og-image.jpg", quality=85)
if os.path.isdir("og"):   # 22 Dec 2026: one link-preview picture per page (social/og_images.py)
    shutil.copytree("og", f"{OUT}/assets/og", dirs_exist_ok=True, ignore=shutil.ignore_patterns("*.html"))

open(f"{OUT}/CNAME", "w").write("drlochab.com\n")
# 12 Nov 2026: AI search and answer crawlers are named explicitly (all allowed, as is everything else), so the site
# can be read and cited by ChatGPT, Perplexity, Claude, Gemini, Copilot and Bing. Dr. Lochab chose to allow training crawlers too.
AI_BOTS = ["OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "Perplexity-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
           "Google-Extended", "Bingbot", "Applebot", "Applebot-Extended", "DuckAssistBot", "CCBot", "meta-externalagent", "MistralAI-User"]
open(f"{OUT}/robots.txt", "w").write("".join(f"User-agent: {b}\n" for b in AI_BOTS) + "Allow: /\n\nUser-agent: *\nAllow: /\n\n"
                                     "Sitemap: https://drlochab.com/sitemap.xml\n")
# IndexNow (Bing, Yandex, Seznam, Naver): the key file proves the site owns the key; .github/workflows/indexnow.yml
# sends the pages changed by each push to main. Changing the key: change it here and in the workflow.
INDEXNOW_KEY = "7194d169ca9e77cd28fe30f7bc9e57b3"
open(f"{OUT}/{INDEXNOW_KEY}.txt", "w").write(INDEXNOW_KEY + "\n")
import build_pages
pairs = [("/", "/hi/")] + build_pages.build()
import not_found
open(f"{OUT}/404.html", "w").write(not_found.render(build_pages))
import datetime as _dt
def _lastmod(u):
    """Sitemap lastmod: the page's own dateModified (structured data); today for the home pages, which change daily."""
    if u in ("/", "/hi/"):
        return _dt.datetime.now(_dt.timezone(_dt.timedelta(hours=5, minutes=30))).date().isoformat()
    try:
        m = re.search(r'"dateModified": "(\d{4}-\d{2}-\d{2})', open(f"{OUT}{u}index.html", encoding="utf8").read())
        return m.group(1) if m else None
    except OSError:
        return None
urls = "".join(
    f'  <url><loc>https://drlochab.com{u}</loc>' + (f'<lastmod>{_lastmod(u)}</lastmod>' if _lastmod(u) else "") + f'<changefreq>{"daily" if en == "/" else "monthly"}</changefreq>'
    f'<xhtml:link rel="alternate" hreflang="en" href="https://drlochab.com{en}"/>'
    f'<xhtml:link rel="alternate" hreflang="hi" href="https://drlochab.com{hi}"/></url>\n'
    for en, hi in pairs for u in (en, hi))
open(f"{OUT}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + "</urlset>\n")
# 12 Nov 2026: /llms.txt, a plain-text map of the site for AI assistants (title, link and one-line summary of every English page,
# with the Hindi twin noted), written from the built pages so it never goes out of date.
import llms_txt
open(f"{OUT}/llms.txt", "w", encoding="utf-8").write(llms_txt.render(OUT, pairs))
# Keep "→" on the same line as the word before it, everywhere.
import datetime as _dt
_y = (_dt.datetime.now(_dt.timezone.utc) + _dt.timedelta(hours=5, minutes=30)).year   # India time
COPY_YEARS = "2026" if _y <= 2026 else f"2026–{_y}"
for d, _, fs in os.walk(OUT):
    for f in fs:
        if f.endswith(".html"):
            fp = os.path.join(d, f); h = open(fp, encoding="utf-8").read()
            h2 = h.replace(" →", "\u00a0→").replace("← ", "←\u00a0")
            # Devanagari fonts load after the page has rendered (font-display: optional keeps the page from jumping)
            h2 = h2.replace('<link rel="stylesheet" href="/assets/fonts/fonts-hi.css">',
                            '<link rel="stylesheet" href="/assets/fonts/fonts-hi.css" media="print" onload="this.media=\'all\'"><noscript><link rel="stylesheet" href="/assets/fonts/fonts-hi.css"></noscript>')
            # the diet-guide data is only needed by extract.js (already run), not by visitors
            if f == "index.html" and os.path.relpath(d, OUT) in (".", "hi") and "const GUIDES=[" in h2:
                i = h2.index("const GUIDES=["); j = h2.index("];", i) + 3
                h2 = h2[:i] + h2[j:]
            # 26 Dec 2026: the copyright line follows the build year (first published 2026)
            if COPY_YEARS != "2026":
                h2 = h2.replace("© 2026 ", f"© {COPY_YEARS} ")
            if f != "404.html":
                h2 = build_pages.add_counter(h2, "hi" if os.path.relpath(d, OUT).split(os.sep)[0] == "hi" else "en")   # nothing unless GOATCOUNTER is set
            if h2 != h: open(fp, "w", encoding="utf-8").write(h2)
print("pages:", len(pairs) * 2)
print("built:", sorted(os.listdir(OUT)), sorted(os.listdir(f"{OUT}/hi")))
