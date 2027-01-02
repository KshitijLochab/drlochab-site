"""Generates condition, procedure and answer pages (English and Hindi) into site/.
Run after build_site.py has written site/index.html and site/hi/index.html."""
import prep_guides, sys
import json, os, html, subprocess, re
from urllib.parse import quote
import seo_en, seo_hi, guide_art, seo_proc_en, seo_proc_hi, answers_extra_en, answers_extra_hi, cond_diet_en, cond_diet_hi

# diet box + FAQs for answer pages: same slugs and item counts in both languages
for _k, _v in answers_extra_en.EXTRA.items():
    _h = answers_extra_hi.EXTRA[_k]
    assert len(_v["faqs"]) == len(_h["faqs"]) and all(len(_v["diet"][c]) == len(_h["diet"][c]) for c in ("more", "less", "know")), _k
    assert ("labels" in _v["diet"]) == ("labels" in _h["diet"]), _k
    # optional food-by-food answers ("Can I eat poha in jaundice?"): same number, same verdicts in both languages
    assert ("foods" in _v) == ("foods" in _h), _k
    if "foods" in _v:
        assert [x[1] for x in _v["foods"]["items"]] == [x[1] for x in _h["foods"]["items"]], _k
for _k, _v in cond_diet_en.DIET.items():
    assert all(len(_v[c]) == len(cond_diet_hi.DIET[_k][c]) for c in ("more", "less", "know")), _k
assert set(cond_diet_en.DIET) == set(cond_diet_hi.DIET) <= {c["slug"] for c in seo_en.CONDS}
assert set(answers_extra_en.EXTRA) == set(answers_extra_hi.EXTRA) <= {a["slug"] for a in seo_en.ANSWERS}

SITE = "https://drlochab.com"
UPDATED = ("2026-10-10", "10 October 2026", "10 अक्टूबर 2026")
PROC_UPDATED = ("2026-10-17", "17 October 2026", "17 अक्टूबर 2026")
PHONE, WA = "+91 96671 04882", "https://wa.me/919667104882"
# WhatsApp Channel for the daily tip. Paste the channel's invite link here (https://whatsapp.com/channel/...); left empty, every channel link stays hidden.
ANSWER_IL = {"capsule-endoscopy": "capsule"}  # answer pages that show a home-page procedure drawing
# answer pages that are really diet questions -> their full diet chart (linked both ways)
ANSWER_DIET = {"diet-in-jaundice": "jaundice-hepatitis", "is-fatty-liver-reversible": "fatty-liver"}
# 30 Nov 2026: companion answer pages that cover two sides of one topic. Each shows a link to the other under its
# short answer and lists it first in "Read next". slug -> (other slug, English label, Hindi label)
ANSWER_SEE = {
 "weight-loss-injections-and-gut": ("glp-1-medicines-who-should-take-them", "Who should take these medicines, and who should not", "ये दवाएँ किसे लेनी चाहिए, और किसे नहीं"),
 "glp-1-medicines-who-should-take-them": ("weight-loss-injections-and-gut", "Stomach side effects and how to manage them", "पेट के साइड इफ़ेक्ट और उनसे कैसे निपटें"),
 # 12 Dec 2026: iron and B12 pages point to each other; blood in stool points to the iron page (playbook v5 directive)
 "blood-in-stool-always-piles": ("low-haemoglobin-iron-deficiency-gut", "Low haemoglobin too? When the gut is the cause", "हीमोग्लोबिन भी कम है? जब वजह पेट या आँत में हो"),
 "low-haemoglobin-iron-deficiency-gut": ("vitamin-b12-deficiency-gut-causes", "Low vitamin B12: the other common deficiency", "विटामिन B12 की कमी: दूसरी आम कमी"),
 "vitamin-b12-deficiency-gut-causes": ("low-haemoglobin-iron-deficiency-gut", "Low iron too? When the gut is the cause", "आयरन भी कम है? जब वजह पेट या आँत में हो"),
 # 26 Dec 2026: mouth ulcers point to the B12 page (a common cause of ulcers that keep coming back)
 "mouth-ulcers-stomach-problem": ("vitamin-b12-deficiency-gut-causes", "Low vitamin B12: a common cause of repeated ulcers", "विटामिन B12 की कमी: बार-बार छालों की एक आम वजह"),
 # 19 Dec 2026: hepatitis B report page and its neighbours
 "hbsag-positive-hepatitis-b-what-next": ("liver-cancer-screening", "Who needs a liver cancer check every six months", "किसे हर छह महीने लिवर कैंसर की जाँच चाहिए"),
 "hepatitis-a-and-e": ("hbsag-positive-hepatitis-b-what-next", "Hepatitis B report positive? What the family should do", "हेपेटाइटिस B रिपोर्ट पॉज़िटिव? परिवार क्या करे"),
}
WA_CHANNEL = ""
# 12 Nov 2026: privacy-friendly visit counter (GoatCounter), asked for by Dr. Lochab so he can tell "nobody visits" from
# "people visit but do not book". Put the site code here (for https://drlochab.goatcounter.com the code is "drlochab");
# while it is empty nothing is counted and nothing is added to any page.
# What it sends: one small image request per page view (path, page title, referring site, screen size) and one per tap on a
# Call / WhatsApp button (the data-ev names). No cookies, no personal data, no outside script: the few lines below are the
# whole thing. It honours "Do Not Track" and is never added to the private tool pages (tracker, stool check, diet charts and
# food diary), whose Content-Security-Policy would block it anyway; tests/check_site.py enforces that.
GOATCOUNTER = "drlochab"   # switched on 12 Nov 2026 (his dashboard: https://drlochab.goatcounter.com)
COUNTER_NOTE = {"en": "This site counts page visits without cookies or personal data.",
                "hi": "यह साइट बिना कुकी और बिना निजी जानकारी के सिर्फ़ पेज विज़िट गिनती है।"}

def counter_js():
    if not GOATCOUNTER:
        return ""
    return ('<script data-counter>(function(){var G="https://' + GOATCOUNTER + '.goatcounter.com/count";'
            'if(location.hostname!=="drlochab.com"||navigator.doNotTrack==="1"||/bot|crawl|spider|lighthouse|headless|preview/i.test(navigator.userAgent))return;'
            'function c(p,t,ev){new Image().src=G+"?p="+encodeURIComponent(p)+"&t="+encodeURIComponent(t)+(ev?"&e=true":"&r="+encodeURIComponent(document.referrer)+"&q="+encodeURIComponent(location.search.slice(1)))'
            '+"&s="+screen.width+","+screen.height+","+(window.devicePixelRatio||1)+"&rnd="+Math.random().toString(36).slice(2)}'
            'c(location.pathname,document.title);'
            'document.addEventListener("click",function(x){var a=x.target.closest&&x.target.closest("[data-ev]");if(a)c("tap-"+a.getAttribute("data-ev"),location.pathname,1)},true)})();</script>')

def add_counter(html_text, lang):
    """Called by build_site.py for every finished page. Pages with a Content-Security-Policy (the private tools) are left alone."""
    if not GOATCOUNTER or "Content-Security-Policy" in html_text or "</body>" not in html_text or "data-counter" in html_text:
        return html_text
    html_text = html_text.replace('<p class="ai-note">', f'<p class="ai-note">{COUNTER_NOTE[lang]} ', 1)
    return html_text.replace("</body>", counter_js() + "</body>", 1)
FOOT_LINKS = {"en": ("About Dr. Lochab", "Gastroenterologist in Gurgaon", "Gut health tracker"), "hi": ("डॉ. लोचब के बारे में", "गुड़गाँव में गैस्ट्रोएंटेरोलॉजिस्ट", "पेट की सेहत का ट्रैकर")}
SOCIAL = {"en": ("Instagram @drlochab", "LinkedIn", "Profile on Arcura Clinic", "Profile on Apollo Hospitals", "Practo", "Apollo 24|7"),
          "hi": ("Instagram @drlochab", "LinkedIn", "आर्क्योरा क्लिनिक पर प्रोफ़ाइल", "अपोलो हॉस्पिटल्स पर प्रोफ़ाइल", "Practo", "अपोलो 24|7")}
APOLLO_PROFILE = "https://www.apollohospitals.com/doctors/gastroenterologist/gurugram/dr-kshitij-lochab"
# 15 Dec 2026 (his request): his Practo profile (Arcura, Sector 51: clinic visit and video consult) and his Apollo 24|7 profile
# (Apollo Clinic, Sector 52: clinic visit and online consult). Tracking parameters removed from both links.
PRACTO = "https://www.practo.com/gurgaon/doctor/kshitij-lochab-gastroenterologist"
APOLLO247 = "https://www.apollo247.com/doctors/dr-kshitij-lochab-4c5e52b2-7d9a-4bca-b660-e7fae7a2dea0"

def social_html(lang):
    a, b, c, d, p, q = SOCIAL[lang]
    return (f'<p class="foot-social"><a href="https://www.instagram.com/drlochab/" target="_blank" rel="noopener">{a}</a> · '
            f'<a href="https://www.linkedin.com/in/drlochab/" target="_blank" rel="noopener">{b}</a> · '
            f'<a href="{APOLLO_PROFILE}" target="_blank" rel="noopener">{d}</a> · '
            f'<a href="https://arcuracare.com/dr-kshitij-lochab/" target="_blank" rel="noopener">{c}</a> · '
            f'<a href="{PRACTO}" target="_blank" rel="noopener">{p}</a> · '
            f'<a href="{APOLLO247}" target="_blank" rel="noopener">{q}</a></p>')
# 5 Dec 2026: the playbook's "Apollo profile" rule now says Corrected, so the four main procedure pages link his Apollo Hospitals profile for booking.
APOLLO_BOOK_PROCS = ("upper-gi-endoscopy", "colonoscopy", "endoscopic-ultrasound-eus", "ercp")
APOLLO_BOOK = {"en": ("He performs this test himself at Apollo Hospitals, Golf Course Road. Arcura Clinic and Apollo Clinic are for consultations only.", "Book at Apollo Hospitals"),
               "hi": ("यह जाँच वे ख़ुद अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड में करते हैं। आर्क्योरा क्लिनिक और अपोलो क्लिनिक में सिर्फ़ परामर्श होता है।", "अपोलो हॉस्पिटल्स में अपॉइंटमेंट")}
def apollo_book(lang, slug):
    if slug not in APOLLO_BOOK_PROCS: return ""
    txt, lbl = APOLLO_BOOK[lang]
    return (f'<p>{e(txt)}</p><p><a class="btn btn-ghost btn-sm" href="{APOLLO_PROFILE}" target="_blank" rel="noopener" data-ev="apollo-book">{e(lbl)} →</a></p>')
CHANNEL_TXT = {"en": ("Get a daily gut-health tip on WhatsApp", "Join the channel"), "hi": ("पेट की सेहत की रोज़ की सलाह WhatsApp पर पाएँ", "चैनल से जुड़ें")}

TRACK_CONDS = {"ibs-irritable-bowel-syndrome", "constipation", "acidity-reflux-gerd", "ulcerative-colitis-crohns-disease", "h-pylori-gastritis-ulcer"}
TRACK_TXT = {"en": ("Keep a symptom diary", "Log your bowel habits, symptoms and possible food triggers for 2 to 4 weeks, privately on your phone, and bring the summary to your visit.", "Open the gut health tracker"),
             "hi": ("लक्षणों की डायरी रखें", "2 से 4 हफ़्ते तक अपनी मल की आदत, लक्षण और संभावित खाने के ट्रिगर अपने फ़ोन पर निजी रूप से लिखें, और सारांश डॉक्टर के पास लाएँ।", "पेट की सेहत का ट्रैकर खोलें")}

STOOL_CONDS = {"ibs-irritable-bowel-syndrome", "constipation", "ulcerative-colitis-crohns-disease"}   # also link the stool check (5 Nov 2026)
STOOL_TXT = {"en": "Check your stool shape and colour", "hi": "मल का आकार और रंग जाँचें"}

def tracker_note(lang, slug=""):
    h, p_, b = TRACK_TXT[lang]
    stool = f' <a class="btn btn-ghost btn-sm" href="{url(lang, "tools", "stool-check")}">{STOOL_TXT[lang]} →</a>' if slug in STOOL_CONDS else ""
    return f'<section class="note"><p><b>{h}.</b> {p_}</p><p><a class="btn btn-ghost btn-sm" href="{url(lang, "tools", "gut-tracker")}">{b} →</a>{stool}</p></section>'

def aka(lang, slug):
    """'Also searched as' Hinglish line on Hindi pages (hinglish.py)."""
    import hinglish
    if lang != "hi" or slug not in hinglish.AKA:
        return ""
    return f'<p class="aka">{hinglish.LABEL} <span lang="hi-Latn">{e(" · ".join(hinglish.AKA[slug]))}</span></p>'

def channel_html(lang, cls="chan"):
    """A small 'join the WhatsApp channel' block, or nothing while WA_CHANNEL is empty."""
    if not WA_CHANNEL:
        return ""
    a, b = CHANNEL_TXT[lang]
    return f'<p class="{cls}"><span>{a}</span> <a class="btn btn-wa btn-sm" href="{WA_CHANNEL}" target="_blank" rel="noopener">{b} <span aria-hidden="true">→</span></a></p>'

L = {
 "en": dict(home="Home", conds="Conditions", procs="Procedures", answers="Answers", tools="Tools", book_this="Book a visit about this", quick="Quick actions", tips="Daily tips", book="Book a visit", dietnav="Diet charts",
   by="By Dr. Kshitij Lochab, Consultant Gastroenterologist", upd="Updated", symptoms="Common symptoms", causes="Causes and risk factors",
   tests="How it is diagnosed", treat="Treatment", proc_help="Procedures that may help", diet="What to eat", more="Eat more", less="Cut down",
   know="Good to know", when="When to see a gastroenterologist", faq="Common questions", related="Related conditions", read="Read next",
   uses="What it is used for", expect="What to expect", risks="Risks", treats="Conditions it is used for", short="Short answer",
   cta_h="Book a consultation", cta_p="Appointments and video consultations", cta_call="Call or WhatsApp", cta_wa="Message on WhatsApp",
   clinic="Arcura Clinic, M2K Corporate Park, 14, Mayfield Garden, Sector 51, Gurugram", also="Also at Apollo Hospitals, Golf Course Road (Tue, Thu, Sat 4–6 pm)",
   disc="This page is for general health education and does not replace a consultation. In an emergency, call 112 or go to the nearest emergency department.",
   reg="Haryana Medical Council Reg. No. HN-23524", lang_link="हिंदी", lang_aria="यह पेज हिंदी में पढ़ें", city="in Gurgaon (Gurugram)", hours=__import__("clinics").ARCURA["en"]["short"],
   all_guides="More guides", guides="Guides",
   special="Special guides:", special_p="read the guide for your situation, with diet advice and the warning signs to watch for.",
   about="How it works", prep="Before the procedure", day="On the day", glance="At a glance", after="After the procedure",
   alarm="Get medical help straight away if you have", alts="Other tests and options", where="{n} in Gurgaon (Gurugram)",
   where_p="Dr. Kshitij Lochab, Consultant Gastroenterologist and Therapeutic Endoscopist (DrNB Gastroenterology, Medanta; Advanced Fellowship in EUS and ERCP), sees patients in Gurugram (Gurgaon) at Apollo Hospitals, Golf Course Road (Tuesday, Thursday and Saturday, 4 to 6 pm), Apollo Clinic, Sector 52 (Monday, Wednesday and Friday, 6 to 8 pm) and Arcura Clinic, Sector 51 (Tuesday, Thursday and Saturday, 6:30 to 8 pm). Urgent daytime consultations are at Apollo Hospitals only. Book a consultation by call or WhatsApp on +91 96671 04882. Video consultations are available to go through your reports before a visit."),
 "hi": dict(home="होम", conds="बीमारियाँ", procs="जाँच और इलाज", answers="सवाल-जवाब", tools="टूल्स", book_this="इसके लिए अपॉइंटमेंट लें", quick="तुरंत करें", tips="रोज़ की सलाह", book="अपॉइंटमेंट", dietnav="डाइट चार्ट",
   by="लेखक: डॉ. क्षितिज लोचब, कंसल्टेंट गैस्ट्रोएंटेरोलॉजिस्ट", upd="अपडेट", symptoms="आम लक्षण", causes="वजहें और ख़तरे",
   tests="जाँच कैसे होती है", treat="इलाज", proc_help="इलाज में मदद करने वाले प्रोसीजर", diet="क्या खाएँ", more="ज़्यादा खाएँ", less="कम करें",
   know="जानने लायक", when="गैस्ट्रोएंटेरोलॉजिस्ट को कब दिखाएँ", faq="आम सवाल", related="जुड़ी हुई बीमारियाँ", read="यह भी पढ़ें",
   uses="यह किसके लिए किया जाता है", expect="क्या उम्मीद करें", risks="जोखिम", treats="किन बीमारियों में किया जाता है", short="छोटा जवाब",
   cta_h="अपॉइंटमेंट लें", cta_p="अपॉइंटमेंट और वीडियो कंसल्टेशन", cta_call="कॉल या WhatsApp करें", cta_wa="WhatsApp पर मैसेज करें",
   clinic="आर्क्योरा क्लिनिक, M2K कॉर्पोरेट पार्क, 14, मेफ़ील्ड गार्डन, सेक्टर 51, गुरुग्राम", also="अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड में भी",
   disc="यह पेज सामान्य स्वास्थ्य जानकारी के लिए है और डॉक्टर की सलाह की जगह नहीं ले सकता। इमरजेंसी में 112 पर कॉल करें या सबसे पास की इमरजेंसी में जाएँ।",
   reg="हरियाणा मेडिकल काउंसिल रजि. नं. HN-23524", lang_link="English", lang_aria="Read this page in English", city="गुरुग्राम (गुड़गाँव)", hours=__import__("clinics").ARCURA["hi"]["short"],
   all_guides="और गाइड", guides="गाइड",
   special="ख़ास गाइड:", special_p="अपनी स्थिति के लिए गाइड पढ़ें, जिसमें खाने की सलाह और ख़तरे के संकेत दिए गए हैं।",
   about="यह कैसे होता है", prep="प्रोसीजर से पहले", day="प्रोसीजर वाले दिन", glance="एक नज़र में", after="प्रोसीजर के बाद",
   alarm="इनमें से कुछ भी हो तो तुरंत डॉक्टर को दिखाएँ", alts="दूसरी जाँचें और विकल्प", where="गुरुग्राम (गुड़गाँव) में {n}",
   where_p="डॉ. क्षितिज लोचब, कंसल्टेंट गैस्ट्रोएंटेरोलॉजिस्ट और थेराप्यूटिक एंडोस्कोपिस्ट (DrNB गैस्ट्रोएंटेरोलॉजी, मेदांता; EUS और ERCP में एडवांस्ड फ़ेलोशिप), गुरुग्राम (गुड़गाँव) में अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड (मंगलवार, गुरुवार और शनिवार, शाम 4 से 6 बजे), अपोलो क्लिनिक, सेक्टर 52 (सोमवार, बुधवार और शुक्रवार, शाम 6 से रात 8 बजे) और आर्क्योरा क्लिनिक, सेक्टर 51 (मंगलवार, गुरुवार और शनिवार, शाम 6:30 से रात 8 बजे) में मरीज़ देखते हैं। दिन में अर्जेंट परामर्श सिर्फ़ अपोलो हॉस्पिटल्स में होता है। अपॉइंटमेंट के लिए +91 96671 04882 पर कॉल या WhatsApp करें। मिलने से पहले रिपोर्ट दिखाने के लिए वीडियो कंसल्टेशन भी उपलब्ध है।"),
}

e = lambda s: html.escape(s, quote=True)

def load():
    subprocess.run(["node", "extract.js", "en"], check=True, capture_output=True)
    subprocess.run(["node", "extract.js", "hi"], check=True, capture_output=True)
    return {k: json.load(open(f"data-{k}.json")) for k in ("en", "hi")}

def pre(lang): return "/" if lang == "en" else "/hi/"
def url(lang, kind, slug): return f"{pre(lang)}{kind}/{slug}/"

TITLE_MAX, DESC_MAX = {"en": 60, "hi": 66}, 158

def fit_title(lang, title):
    """Shorter search title: drop '(Gurugram)' and shorten the name suffix until it fits (Google cuts titles near 60 characters)."""
    if len(title) <= TITLE_MAX[lang]:
        return title
    if lang == "en":
        steps = [(" (Gurugram)", ""), (" | Dr. Kshitij Lochab, Gurgaon", " | Dr. Lochab, Gurgaon"), (" | Dr. Kshitij Lochab", " | Dr. Lochab"), (" | Dr. Lochab, Gurgaon", " | Dr. Lochab"), (" | Dr. Lochab", "")]
    else:
        steps = [(" (गुड़गाँव)", ""), ("गुड़गाँव (गुरुग्राम) में", "गुड़गाँव में"), (" | डॉ. क्षितिज लोचब, गुड़गाँव", " | डॉ. लोचब, गुड़गाँव"), (" | डॉ. क्षितिज लोचब", " | डॉ. लोचब"), (" | डॉ. लोचब, गुड़गाँव", " | डॉ. लोचब"), (" | डॉ. लोचब", "")]
    for a_, b_ in steps:
        title = title.replace(a_, b_)
        if len(title) <= TITLE_MAX[lang]:
            break
    return title

_DOC_SUFFIX = re.compile(r"(?<=[.।])\s+(?:Dr\. Kshitij Lochab|डॉ\. क्षितिज लोचब)[^.।]*[.।]$")  # a closing sign-off sentence only, never a sentence that starts with the name
_SENT_END = re.compile(r"(?<!\bDr)(?<!डॉ)[.?।](?=\s)")

def fit_desc(desc):
    """Description that fits a search snippet (27 Oct 2026: no more cut-offs ending in '…' or a stray 'Dr.').
    1. Shorten or drop the closing 'Dr. Kshitij Lochab, Gurugram.' line.  2. End at a full sentence.
    3. Otherwise end at the last whole list item, joined with 'and'/'और', with a full stop."""
    if len(desc) <= DESC_MAX:
        return desc
    m = _DOC_SUFFIX.search(desc)
    if m:
        body, hi = desc[:m.start()].rstrip(), "डॉ." in m.group(0)
        for suf in ((" डॉ. लोचब, गुरुग्राम।", " डॉ. लोचब।") if hi else (" Dr. Lochab, Gurugram.", " Dr. Lochab.")):
            if len(body) + len(suf) <= DESC_MAX:
                return body + suf
        if len(body) <= DESC_MAX:
            return body
        desc = body
    hi = bool(re.search("[\u0900-\u097F]", desc))
    cut = desc[:DESC_MAX]
    ends = [x.end() for x in _SENT_END.finditer(cut + " ") if x.end() >= 100]
    if ends:
        return cut[:ends[-1]]
    k = cut.rfind(", ")
    head_, tail = (cut[:k], "") if k > 90 else (cut[:DESC_MAX - 1].rsplit(" ", 1)[0], "…")
    head_ = re.sub(r"\s+(?:and|or|the|a|an|of|to|in|for|with|how|why|what|when|और|या|की|के|का|में)$", "", head_.rstrip(",;: "))
    if not tail:
        conj = " और " if hi else " and "
        j = head_.rfind(", ")
        if j > head_.find(":") and conj.strip() not in head_[j:]:
            head_ = head_[:j] + conj + head_[j + 2:]
        tail = "।" if hi else "."
    return head_ + tail

def og_image(lang, path_en):
    """The page's own link-preview picture (made by social/og_images.py), or the shared one if it has none yet."""
    name = (path_en.strip("/").replace("/", "-") or "home") + f"-{lang}.jpg"
    return f"{SITE}/assets/og/{name}" if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "og", name)) else f"{SITE}/og-image.jpg"

def head(lang, title, desc, path_en, path_hi, ld):
    title, desc = fit_title(lang, title), fit_desc(desc)
    canon = SITE + (path_en if lang == "en" else path_hi)
    fonts = "family=Young+Serif&family=Figtree:wght@400;500;600;700" + ("&family=Tiro+Devanagari+Hindi&family=Mukta:wght@400;500;600;700" if lang == "hi" else "")
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}{path_en}">
<link rel="alternate" hreflang="hi" href="{SITE}{path_hi}">
<link rel="alternate" hreflang="x-default" href="{SITE}{path_en}">
<meta name="theme-color" content="#0B6A5E">
<link rel="icon" href="/logo-mark.svg" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{og_image(lang, path_en)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/assets/fonts/figtree-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/young-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts/fonts.css">{'<link rel="stylesheet" href="/assets/fonts/fonts-hi.css">' if lang == "hi" else ""}
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/assets/pages.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="lang-{lang}">"""

def header(lang, other_path):
    t = L[lang]; p = pre(lang)
    return f"""
<header class="top"><div class="wrap">
  <a class="brand" href="{p}"><img src="/logo-mark.svg" alt="" width="40" height="40"><span><span class="brand-name">Dr. Kshitij Lochab</span><span class="brand-sub">{'Gastroenterology · Liver · Endoscopy' if lang=='en' else 'पेट · लिवर · एंडोस्कोपी'}</span></span></a>
  <nav aria-label="Main"><a href="{p}#conditions">{t['conds']}</a><a href="{p}#procedures">{t['procs']}</a><a class="nav-diet" href="{p}diet-charts/">{t['dietnav']}</a><a href="{p}#daily">{t['tips']}</a><a class="btn btn-solid btn-sm" href="{p}#visit">{t['book']}</a></nav>
  <a class="lang" href="{other_path}" lang="{'hi' if lang=='en' else 'en'}" aria-label="{t['lang_aria']}">{t['lang_link']}</a>
</div></header>""" + season_bar(lang, other_path)

def season_bar(lang, here=""):
    """Slim banner(s) under the header linking to a timely guide. seo_en.SEASONAL is a list of dicts with slug, until and an optional start;
    seo_hi.SEASONAL holds the Hindi text in the same order. Each banner shows only between start and until, checked at build time and in the browser."""
    import datetime
    cfgs = getattr(seo_en, "SEASONAL", None) or []
    if isinstance(cfgs, dict):
        cfgs = [cfgs]
    his = seo_hi.SEASONAL if isinstance(seo_hi.SEASONAL, list) else [seo_hi.SEASONAL]
    now = datetime.datetime.now(datetime.timezone.utc)
    out = ""
    for cfg, hx in zip(cfgs, his):
        if cfg["slug"] in here or now >= datetime.datetime.fromisoformat(cfg["until"]):
            continue
        start = cfg.get("start")
        hidden = " hidden" if start and now < datetime.datetime.fromisoformat(start) else ""
        x = cfg if lang == "en" else hx
        out += (f'<aside class="season"{hidden} aria-label="{"Festival guide" if lang == "en" else "त्योहार गाइड"}" data-from="{start or ""}" data-until="{cfg["until"]}"><div class="wrap"><span class="season-dot" aria-hidden="true"></span>'
                f'<p>{e(x["text"])}</p><a class="season-btn" href="{url(lang, cfg.get("kind", "guides"), cfg["slug"])}" aria-label="{e(x["btn"])}"><span class="sb-t">{e(x["btn"])} </span><span aria-hidden="true">→</span></a></div></aside>')
    if not out:
        return ""
    return out + ('<script data-season>(function(){var n=new Date();document.querySelectorAll("aside.season").forEach(function(s){'
                  'var f=s.dataset.from,u=s.dataset.until;if(n>=new Date(u)||(f&&n<new Date(f)))s.remove();else s.hidden=false;});})();</script>')

def crumbs(lang, mid_label, mid_anchor, name):
    p = pre(lang); t = L[lang]
    return f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{p}">{t["home"]}</a><span>›</span><a href="{p}#{mid_anchor}">{mid_label}</a><span>›</span><span aria-current="page">{e(name)}</span></nav>'

def byline(lang, upd=None):
    t = L[lang]; u = upd or UPDATED
    return f'<p class="byline">{t["by"]} · {t["upd"]} {u[1] if lang=="en" else u[2]}</p>'

def ul(items): return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def faq_html(lang, faqs):
    return f'<section><h2>{L[lang]["faq"]}</h2><div class="faqs">' + "".join(
        f'<div class="faq"><h3>{e(q)}</h3><p>{e(a)}</p></div>' for q, a in faqs) + "</div></section>"

def links(items):
    return '<div class="links">' + "".join(f'<a href="{h}">{e(n)} <span aria-hidden="true">→</span></a>' for h, n in items) + "</div>"

def aside(lang):
    t = L[lang]
    return f"""<aside class="cta"><h2>{t['cta_h']}</h2><p class="lbl">{t['cta_p']}</p><a class="num" href="tel:+919667104882" data-ev="call-box" aria-label="{t['cta_call']}: {PHONE}"><span class="num-ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/></svg></span>{PHONE}</a><p class="small">{t['cta_call']}</p>
<a class="btn btn-solid" href="{WA}" target="_blank" rel="noopener" data-ev="wa-box">{t['cta_wa']}</a>
{__import__("clinics").aside_html(lang, e)}
<p class="small"><a href="{pre(lang)}about-dr-kshitij-lochab/">{FOOT_LINKS[lang][0]} →</a></p></aside>"""

PLATE_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">'
             '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><path d="M2 3v6M4 3v18M6 3v6M2 9h4M20 3c-1.5 1-2 3-2 6h2v12"/></svg>')

WA_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1 1 21 12z"/></svg>')

PHONE_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1'
             'A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/></svg>')
# 12 Nov 2026: short labels for the phone buttons (Call next to WhatsApp everywhere, at Dr. Lochab's request)
PIN_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
           '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>')
TAP = {"en": dict(call="Call", call_aria="Call the clinic", wa="WhatsApp", book="Book", book_aria="Book a visit on WhatsApp", clinics="Clinics", clinics_aria="Clinics: timings and directions",
                  where="Gastroenterologist · Gurugram: Sector 51, Sector 52, Golf Course Road", strip="Book a consultation"),
       "hi": dict(call="कॉल करें", call_aria="क्लिनिक को कॉल करें", wa="WhatsApp", book="अपॉइंटमेंट", book_aria="WhatsApp पर अपॉइंटमेंट लें", clinics="क्लिनिक", clinics_aria="क्लिनिक का समय और रास्ता",
                  where="गैस्ट्रोएंटेरोलॉजिस्ट · गुरुग्राम: सेक्टर 51, सेक्टर 52, गोल्फ़ कोर्स रोड", strip="अपॉइंटमेंट लें")}

def diet_fab(lang, href):
    """Phone-only floating link to the diet charts, bottom left (Call and Book sit bottom right)."""
    return f'<a class="fab fab-diet" href="{href}">{PLATE_SVG}<span>{L[lang]["dietnav"]}</span></a>'

def doc_strip(lang):
    """12 Nov 2026: on phones and tablets the booking box sits at the very end of the page, so a compact card under the opening
    paragraph says who wrote the page, where he sees patients and when the clinic is next open, with Call and WhatsApp buttons.
    Hidden on wide screens (the booking box is beside the article there) and in print."""
    import clinics
    T = TAP[lang]; name = "Dr. Kshitij Lochab" if lang == "en" else "डॉ. क्षितिज लोचब"
    js = ("<script>" + clinics.open_js(lang) + "(function(){var el=document.getElementById('dsOpen');if(!el)return;"
          "var now=new Date(Date.now()+(330+new Date().getTimezoneOffset())*6e4),d=now.getDay(),h=now.getHours()+now.getMinutes()/60;"
          "var on=function(day){return SESS.filter(function(s){return s.d.indexOf(day)>-1}).sort(function(x,y){return x.a-y.a})};"
          "var cur=on(d).find(function(s){return h>=s.a&&h<s.b});"
          "if(cur){el.textContent=OPENTXT.open(OPENTXT.t[cur.b])+' · '+cur.p;el.className+=' is-open';return}"
          "var later=on(d).find(function(s){return h<s.a});if(later){el.textContent=OPENTXT.today(OPENTXT.t[later.a])+' · '+later.p;return}"
          "for(var k=1;k<8;k++){var n=(d+k)%7,f=on(n)[0];if(f){el.textContent=OPENTXT.next(k===1?OPENTXT.tom:OPENTXT.days[n],OPENTXT.t[f.a])+' · '+f.p;break}}})();"
          # the floating Call and Book buttons stay out of the way while this card's own buttons are on screen
          "(function(){var c=document.querySelector('.ds-cta');if(!c||!('IntersectionObserver' in window))return;"
          "new IntersectionObserver(function(es){var f=document.querySelector('.fabs');if(f)f.classList.toggle('at-top',es[0].isIntersecting)}).observe(c)})();</script>")
    return (f'<div class="doc-strip" role="group" aria-label="{T["strip"]}"><img src="/dr-lochab-thumb.jpg" width="48" height="48" alt="" loading="lazy">'
            f'<div class="ds-t"><b>{name}</b><span>{e(T["where"])}</span><span class="ds-open" id="dsOpen">{e(L[lang]["hours"])}</span></div>'
            f'<div class="ds-cta"><a class="btn btn-ghost btn-sm" href="tel:+919667104882" data-ev="call-strip">{PHONE_SVG}{T["call"]}</a>'
            f'<a class="btn btn-solid btn-sm" href="{WA}" target="_blank" rel="noopener" data-ev="wa-strip">{WA_ICON}{T["wa"]}</a></div></div>' + js)

STRIP_PATHS = ("/conditions/", "/procedures/", "/answers/", "/guides/", "/diet-charts/", "/gastroenterologist-in-gurgaon/", "/about-dr-kshitij-lochab/")

def add_doc_strip(path, text):
    """Places the card after the opening paragraph (or the short answer box) of condition, procedure, answer, guide and diet chart pages."""
    lang = "hi" if path.startswith("/hi/") else "en"
    if not path[len(pre(lang)) - 1:].startswith(STRIP_PATHS) or 'class="doc-strip"' in text or "<article" not in text:
        return text
    i = text.find('<p class="lead">')
    if i >= 0:
        j = text.index("</p>", i) + 4
    else:
        i = text.find('<div class="short"')
        if i < 0: return text
        j = text.index("</div>", i) + 6
    return text[:j] + doc_strip(lang) + text[j:]

# 22 Dec 2026: medical pages without a review date carry AI_NOTE_PENDING instead (swapped in medical_review.apply)
AI_NOTE_PENDING = {'en': 'Prepared with AI assistance.', 'hi': 'AI की सहायता से तैयार।'}
AI_NOTE = {'en': 'Prepared with AI assistance and reviewed by Dr. Kshitij Lochab.', 'hi': 'AI की सहायता से तैयार और डॉ. क्षितिज लोचब द्वारा समीक्षित।'}

from info_pages import LINKS as INFO_LINKS
def footer(lang, diet=True):
    t = L[lang]
    fl = f'<p class="foot-links"><a href="{pre(lang)}about-dr-kshitij-lochab/">{FOOT_LINKS[lang][0]}</a> · <a href="{pre(lang)}gastroenterologist-in-gurgaon/">{FOOT_LINKS[lang][1]}</a> · <a href="{pre(lang)}your-first-visit/">{INFO_LINKS[lang][0]}</a> · <a href="{pre(lang)}for-doctors/">{INFO_LINKS[lang][1]}</a> · <a href="{pre(lang)}tools/gut-tracker/">{FOOT_LINKS[lang][2]}</a> · <a href="{pre(lang)}diet-charts/">{L[lang]['dietnav']}</a></p>'
    return f"""<footer><div class="wrap">{channel_html(lang, "chan chan-foot")}{fl}{social_html(lang)}<p>{t['disc']}</p><p>Dr. Kshitij Lochab · {t['reg']} · {PHONE}</p><p>© 2026 Dr. Kshitij Lochab</p><p class="ai-note">{AI_NOTE[lang]}</p></div></footer>
<nav class="fabs" aria-label="{t['quick']}"><a class="fab fab-call" href="tel:+919667104882" aria-label="{TAP[lang]['call_aria']}" data-ev="call-float">{PHONE_SVG}<span>{TAP[lang]['call']}</span></a><a class="fab fab-wa" href="{WA}" target="_blank" rel="noopener" aria-label="{TAP[lang]['book_aria']}" data-ev="wa-float">{WA_ICON}<span>{TAP[lang]['wa']}</span></a><a class="fab fab-clinics" href="{pre(lang)}#visit" aria-label="{TAP[lang]['clinics_aria']}" data-ev="clinics-float">{PIN_SVG}<span>{TAP[lang]['clinics']}</span></a></nav>
</body></html>"""

def physician(lang):
    return {"@type": "Physician", "@id": "https://drlochab.com/#physician", "name": "Dr. Kshitij Lochab", "url": SITE + pre(lang), "medicalSpecialty": "Gastroenterologic",
            "sameAs": ["https://share.google/9ZndZsg6NHVxeQfYl", "https://www.instagram.com/drlochab/", "https://www.linkedin.com/in/drlochab/", APOLLO_PROFILE, "https://arcuracare.com/dr-kshitij-lochab/", PRACTO, APOLLO247, "https://www.justdial.com/Gurgaon/Dr-Kshitij-Lochab-In-Front-Of-Cloudnine-Hospital-Gurgaon-Sector-51/011PXX11-XX11-260716174229-V1E9_BZDET"],
            "telephone": "+91-9667104882", "address": {"@type": "PostalAddress", "streetAddress": "Arcura Clinic, M2K Corporate Park, 14, Mayfield Garden, Sector 51",
            "addressLocality": "Gurugram", "addressRegion": "Haryana", "postalCode": "122003", "addressCountry": "IN"}}

ABOUT_SLUG = "about-dr-kshitij-lochab"

def person(lang):
    """12 Nov 2026: the author and reviewer of every medical page is a Person (with credentials), who works at the practice (Physician)."""
    return {"@type": "Person", "@id": "https://drlochab.com/#person", "name": "Dr. Kshitij Lochab", "honorificPrefix": "Dr.",
            "jobTitle": "Consultant Gastroenterologist and Therapeutic Endoscopist", "url": f"{SITE}{pre(lang)}{ABOUT_SLUG}/",
            "image": f"{SITE}/dr-lochab.jpg", "knowsLanguage": ["en", "hi"],
            "sameAs": ["https://www.instagram.com/drlochab/", "https://www.linkedin.com/in/drlochab/", APOLLO_PROFILE, "https://arcuracare.com/dr-kshitij-lochab/", PRACTO, APOLLO247, "https://www.justdial.com/Gurgaon/Dr-Kshitij-Lochab-In-Front-Of-Cloudnine-Hospital-Gurgaon-Sector-51/011PXX11-XX11-260716174229-V1E9_BZDET"],
            "affiliation": [{"@type": "Hospital", "name": "Apollo Hospitals, Golf Course Road, Gurugram", "url": APOLLO_PROFILE}],
            "alumniOf": [{"@type": "Hospital", "name": "Medanta – The Medicity, Gurugram"}],
            "worksFor": {"@type": "Physician", "@id": "https://drlochab.com/#physician", "name": "Dr. Kshitij Lochab"}}

def ld_page(lang, path, name, desc, about_type, about_name, faqs, mid_label, mid_anchor, upd=None):
    p = pre(lang); u = upd or UPDATED
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "MedicalWebPage", "name": name, "description": desc, "url": SITE + path, "inLanguage": lang,
         "lastReviewed": u[0], "dateModified": u[0] + "T09:00:00+05:30", "author": person(lang), "reviewedBy": person(lang),
         "about": {"@type": about_type, "name": about_name}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": L[lang]["home"], "item": SITE + p},
            {"@type": "ListItem", "position": 2, "name": mid_label, "item": f"{SITE}{p}#{mid_anchor}"},
            {"@type": "ListItem", "position": 3, "name": name, "item": SITE + path}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]}

SHARE_TXT = {"en": ("Share on WhatsApp", "Know someone who needs this? Send it to them on WhatsApp.", "From Dr. Kshitij Lochab, gastroenterologist:",
                    "Hello Dr. Lochab, I would like to book a consultation. I was reading your page: {t}\nPreferred clinic (Arcura / Apollo Clinic / Apollo Hospitals): ", "(Found you on drlochab.com)"),
             "hi": ("WhatsApp पर भेजें", "किसी अपने के काम आ सकता है? उन्हें WhatsApp पर भेजें।", "डॉ. क्षितिज लोचब, गैस्ट्रोएंटेरोलॉजिस्ट की ओर से:",
                    "नमस्ते डॉ. लोचब, मुझे अपॉइंटमेंट लेना है। मैंने आपकी वेबसाइट पर यह पेज पढ़ा: {t}\nक्लिनिक (आर्क्योरा / अपोलो क्लिनिक / अपोलो हॉस्पिटल्स): ", "(drlochab.com से)")}

def page_extras(path, text):
    """Every article page gets WhatsApp share links (under the byline and at the end) and booking links whose message names the page."""
    import re
    lang = "hi" if path.startswith("/hi/") else "en"
    m = re.search(r"<h1>(.*?)</h1>", text, re.S)
    if not m or "<article" not in text:
        return text
    text = add_doc_strip(path, text)
    t = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
    btn, end, lead, book, src = SHARE_TXT[lang]
    share = "https://wa.me/?text=" + quote(f"{t}\n{lead} {SITE}{path}")
    wa_book = WA + "?text=" + quote(book.format(t=t) + "\n" + src)
    text = text.replace(f'href="{WA}"', f'href="{e(wa_book)}"')
    top = f'<p class="share-top"><a class="share-link" href="{e(share)}" target="_blank" rel="noopener">{btn}</a></p>'
    bottom = f'<section class="share-end"><p>{end}</p><a class="btn btn-sm btn-wa share-btn" href="{e(share)}" target="_blank" rel="noopener">{btn}</a></section>'
    if 'class="byline"' in text:
        i = text.index('class="byline"'); j = text.index("</p>", i) + 4
        text = text[:j] + top + text[j:]
    if ABOUT_SLUG not in path:
        bottom = author_box(lang) + bottom
    return text.replace("</article>", bottom + "</article>", 1)

AUTHOR = {
 "en": dict(h="About the author", role="Consultant Gastroenterologist and Therapeutic Endoscopist, Gurugram",
            cred=["DrNB Gastroenterology, Medanta – The Medicity (All-India Gold Medal)", "Advanced Fellowship in EUS and ERCP",
                  "Associate Consultant, Apollo Hospitals, Golf Course Road", "Haryana Medical Council Reg. No. HN\u201123524"],
            p="Dr. Lochab sees adults and teenagers (12 and above) at Arcura Clinic, Sector 51, Apollo Clinic, Sector 52, and Apollo Hospitals, Golf Course Road, Gurugram, in English and Hindi. Pages are prepared with AI assistance. A page he has medically reviewed shows the review date under its title.",
            more="More about Dr. Lochab", alt="Dr. Kshitij Lochab"),
 "hi": dict(h="लेखक के बारे में", role="कंसल्टेंट गैस्ट्रोएंटेरोलॉजिस्ट और थेराप्यूटिक एंडोस्कोपिस्ट, गुरुग्राम",
            cred=["DrNB गैस्ट्रोएंटेरोलॉजी, मेदांता – द मेडिसिटी (ऑल-इंडिया गोल्ड मेडल)", "EUS और ERCP में एडवांस्ड फ़ेलोशिप",
                  "एसोसिएट कंसल्टेंट, अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड", "हरियाणा मेडिकल काउंसिल रजि. नं. HN\u201123524"],
            p="डॉ. लोचब आर्क्योरा क्लिनिक, सेक्टर 51, अपोलो क्लिनिक, सेक्टर 52, और अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड, गुरुग्राम में वयस्कों और 12 साल से बड़े बच्चों को हिंदी और अंग्रेज़ी में देखते हैं। पेज AI की सहायता से तैयार होते हैं। जिस पेज की उन्होंने मेडिकल समीक्षा की है, उस पर शीर्षक के नीचे समीक्षा की तारीख़ लिखी होती है।",
            more="डॉ. लोचब के बारे में और जानें", alt="डॉ. क्षितिज लोचब"),
}

def author_box(lang):
    """12 Nov 2026: a visible author bio at the end of every article page (who wrote it, credentials, registration, link to About)."""
    A = AUTHOR[lang]
    return (f'<section class="author-box" aria-labelledby="author-h"><img src="/dr-lochab-thumb.jpg" width="72" height="72" alt="{e(A["alt"])}" loading="lazy">'
            f'<div><h2 id="author-h">{A["h"]}</h2><p class="author-name"><a href="{pre(lang)}{ABOUT_SLUG}/">{"Dr. Kshitij Lochab" if lang == "en" else "डॉ. क्षितिज लोचब"}</a></p>'
            f'<p class="author-role">{e(A["role"])}</p><ul class="author-cred">' + "".join(f"<li>{e(c)}</li>" for c in A["cred"]) + "</ul>"
            f'<p>{e(A["p"])}</p><p><a href="{pre(lang)}{ABOUT_SLUG}/">{A["more"]} →</a></p></div></section>')

def write(path, text):
    text = page_extras(path, text)
    import medical_review
    text = medical_review.apply(path, text)
    full = "site" + path + "index.html"
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(text)

def answer_links(lang, S, ans):
    """Links to one answer slug or a list of them, in the page language."""
    slugs = [a["slug"] for a in seo_en.ANSWERS]
    out = []
    for slug in ([ans] if isinstance(ans, str) else (ans or [])):
        k = slugs.index(slug)
        out.append((url(lang, "answers", slug), S.ANSWERS[k]["q"]))
    return out

# 15 Nov 2026: festival guides lead only around their festival. A guide is "in season" from 3 weeks before its banner starts
# until the banner ends (seo_en.SEASONAL). In season: first on the home page and in the condition-page callouts. Out of season:
# festival guides move to the end of the home page list and drop out of the callouts; their pages stay live for next year.
FESTIVAL_GUIDES = {"diwali-food-guide", "navratri-fasting-guide", "ramzan-fasting-guide"}

def guide_order(now=None):
    """Indices into seo_en.SPECIAL: guides in season first, then the year-round guides, then festival guides out of season."""
    import datetime
    now = now or datetime.datetime.now(datetime.timezone.utc)
    cfgs = getattr(seo_en, "SEASONAL", None) or []
    cfgs = [cfgs] if isinstance(cfgs, dict) else cfgs
    def live(slug):
        for c in cfgs:
            if c["slug"] != slug or c.get("kind", "guides") != "guides":
                continue
            start = datetime.datetime.fromisoformat(c["start"]) - datetime.timedelta(days=21) if c.get("start") else None
            if (start is None or now >= start) and now < datetime.datetime.fromisoformat(c["until"]):
                return True
        return False
    slugs = [g["slug"] for g in seo_en.SPECIAL]
    first = [i for i, s_ in enumerate(slugs) if live(s_)]
    year = [i for i, s_ in enumerate(slugs) if i not in first and s_ not in FESTIVAL_GUIDES]
    off = [i for i, s_ in enumerate(slugs) if i not in first and s_ in FESTIVAL_GUIDES]
    return first + year, off

def guide_notes(lang, kind, idx):
    """One callout box linking a condition or procedure page to the special guides that list it."""
    S = seo_en if lang == "en" else seo_hi
    shown, _ = guide_order()
    hits = [(seo_en.SPECIAL[i], S.SPECIAL[i]) for i in shown if idx in seo_en.SPECIAL[i][kind]]
    if not hits:
        return ""
    if len(hits) == 1:
        g, x = hits[0]
        text = f'<p><b>{e(x["note_q"])}</b> {e(x["note_p"])}</p>'
    else:
        text = f'<p><b>{L[lang]["special"]}</b> {L[lang]["special_p"]}</p>'
    return f'<section class="note">{text}' + links([(url(lang, "guides", g["slug"]), x["name"]) for g, x in hits]) + "</section>"

import qheads

def build():
    D = load()
    import qheads
    qheads.check([c["slug"] for c in seo_en.CONDS], [p["slug"] for p in seo_en.PROCS])
    pages = []
    for lang, S in (("en", seo_en), ("hi", seo_hi)):
        d, t = D[lang], L[lang]
        # ---- conditions
        for i, c in enumerate(d["CONDITIONS"]):
            base = seo_en.CONDS[i]; x = S.CONDS[i]
            path, path_en, path_hi = url(lang, "conditions", base["slug"]), url("en", "conditions", base["slug"]), url("hi", "conditions", base["slug"])
            title = f"{x['seo']} {t['city']} | Dr. Kshitij Lochab" if lang == "en" else f"{x['seo']}, {t['city']} | डॉ. क्षितिज लोचब"
            lead = c["s"] if lang == "hi" or c["s"][1:2].isupper() else c["s"][0].lower() + c["s"][1:]
            desc = (f'{c["n"]}: {lead} Symptoms, causes, tests and treatment. Dr. Kshitij Lochab, Gurugram.' if lang == "en"
                    else f'{c["n"]}: {lead} लक्षण, कारण, जाँच और इलाज। डॉ. क्षितिज लोचब, गुरुग्राम।')
            import medical_review
            jump, detailed = medical_review.deep_parts(lang, base["slug"], c["n"], e)
            Q = lambda k: e(qheads.q(lang, k, "cond", base["slug"]))   # 12 Nov 2026: headings are the questions they answer
            summary = [f'<section><h2>{Q("symptoms")}</h2>{ul(c["g"])}</section>',
                       f'<section><h2>{Q("causes")}</h2>{ul(x["causes"])}</section>',
                       f'<section><h2>{Q("tests")}</h2><p>{e(x["tests"])}</p></section>',
                       f'<section><h2>{Q("treat")}</h2><p>{e(c["h"])}</p></section>']
            body = [f'<p class="lead">{e(c["w"])}</p>']
            # 31 Oct 2026: the original short sections are a labelled summary; the deeper sections follow lower down as a "Detailed guide"
            body += ([medical_review.summary_open(lang)] + summary + ["</div>", jump]) if detailed else summary
            if base["procs"]:
                body.append(f'<section><h2>{Q("proc_help")}</h2>' + links([(url(lang, "procedures", seo_en.PROCS[j]["slug"]), d["PROCS"][j]["n"]) for j in base["procs"]]) + "</section>")
            if base["guide"] is not None:
                g = d["GUIDES"][base["guide"]]
                body.append(f'<section><h2>{Q("diet")}</h2><div class="guide">'
                            f'<div class="gcol more"><h3>{t["more"]}</h3>{ul(g["more"])}</div>'
                            f'<div class="gcol less"><h3>{t["less"]}</h3>{ul(g["less"])}</div>'
                            f'<div class="gcol know"><h3>{t["know"]}</h3>{ul(g["know"])}</div></div></section>')
            elif base["slug"] in cond_diet_en.DIET:
                g = (cond_diet_en if lang == "en" else cond_diet_hi).DIET[base["slug"]]
                body.append(f'<section><h2>{Q("diet")}</h2><div class="guide">'
                            f'<div class="gcol more"><h3>{t["more"]}</h3>{ul(g["more"])}</div>'
                            f'<div class="gcol less"><h3>{t["less"]}</h3>{ul(g["less"])}</div>'
                            f'<div class="gcol know"><h3>{t["know"]}</h3>{ul(g["know"])}</div></div></section>')
            import diet_rules, diet_text_en, diet_text_hi
            dc = [s_ for s_, _, c_ in diet_rules.PAGES if c_ == base["slug"]]
            if dc:
                body.append(f'<p class="dc-link"><a class="btn btn-ghost btn-sm" href="{url(lang, "diet-charts", dc[0])}">{(diet_text_en if lang == "en" else diet_text_hi).UI["cond_link"]} →</a></p>')
            body.append(f'<section class="see"><h2>{Q("when")}</h2><p>{e(c["e"])}</p><a class="btn btn-sm see-book" href="{WA}" target="_blank" rel="noopener" data-ev="wa-see">{WA_ICON}{t["book_this"]}</a></section>')
            if base["slug"] in TRACK_CONDS:
                body.append(tracker_note(lang, base["slug"]))
            body.append(guide_notes(lang, "conds", i))
            if detailed: body.append(detailed)
            body.append(faq_html(lang, x["faqs"]))
            reads = answer_links(lang, S, base["answer"])
            rel = [(url(lang, "conditions", seo_en.CONDS[j]["slug"]), d["CONDITIONS"][j]["n"]) for j, cc in enumerate(d["CONDITIONS"]) if cc["o"] == c["o"] and j != i]
            if reads: body.append(f'<section><h2>{t["read"]}</h2>{links(reads)}</section>')
            if rel: body.append(f'<section><h2>{t["related"]}</h2>{links(rel)}</section>')
            ld = ld_page(lang, path, c["n"], desc, "MedicalCondition", c["n"], x["faqs"], t["conds"], "conditions")
            page = (head(lang, title, desc, path_en, path_hi, ld) + header(lang, path_hi if lang == "en" else path_en)
                    + f'<main class="wrap grid"><article>{crumbs(lang, t["conds"], "conditions", c["n"])}'
                    + f'<p class="eyebrow">{e(d["ORGANS"][c["o"]])}</p><h1>{e(c["n"])}</h1>{aka(lang, base["slug"])}{byline(lang)}' + "".join(body)
                    + f"</article>{aside(lang)}</main>" + footer(lang))
            write(path, page); pages.append((path_en, path_hi))
        # ---- procedures
        for i, pr in enumerate(d["PROCS"][:len(seo_en.PROCS)]):  # extra home tiles (capsule) link to answer pages
            base = seo_en.PROCS[i]; x = S.PROCS[i]
            path, path_en, path_hi = url(lang, "procedures", base["slug"]), url("en", "procedures", base["slug"]), url("hi", "procedures", base["slug"])
            title = f"{x['seo']} {t['city']} | Dr. Kshitij Lochab" if lang == "en" else f"{x['seo']}, {t['city']} | डॉ. क्षितिज लोचब"
            M = (seo_proc_en if lang == "en" else seo_proc_hi).MORE.get(base["slug"], {})
            desc = M.get("desc") or (f'{x["seo"]} in Gurugram: uses, what to expect, risks and recovery. Dr. Kshitij Lochab.' if lang == "en"
                                     else f'{x["seo"]}, गुरुग्राम: कब किया जाता है, क्या उम्मीद करें, जोखिम और रिकवरी। डॉ. क्षितिज लोचब।')
            faqs = x["faqs"] + M.get("faqs", [])
            table = '<dl class="expect">' + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in pr["d"]) + "</dl>"
            sec = lambda h, inner: f"<section><h2>{h}</h2>{inner}</section>"
            body = [f'<figure class="fig">{d["IL"][pr["il"]]}</figure>', f'<p class="lead">{e(pr["w"])}</p>']
            Q = lambda k: e(qheads.q(lang, k, "proc", base["slug"]))
            if M.get("intro"): body.append(sec(Q("about"), "".join(f"<p>{e(p_)}</p>" for p_ in M["intro"])))
            body.append(sec(Q("uses"), ul(x["uses"])))
            if M.get("prep"): body.append(sec(Q("prep"), ul(M["prep"])))
            body.append(prep_guides.proc_note(lang, __import__(__name__), base["slug"]))
            if M.get("day"): body.append(sec(Q("day"), f"<p>{e(M['day'])}</p><h3>{t['glance']}</h3>{table}"))
            else: body.append(sec(Q("expect"), table))
            if M.get("after"): body.append(sec(Q("after"), ul(M["after"])))
            body.append(sec(Q("risks"), f"<p>{e(M.get('risks') or x['risks'])}</p>"))
            if M.get("alarm"): body.append(f'<section class="alarm"><h2>{Q("alarm")}</h2>{ul(M["alarm"])}<p class="small">{e(t["disc"])}</p></section>')
            if M.get("alts"): body.append(sec(Q("alts"), f"<p>{e(M['alts'])}</p>"))
            body.append(sec(Q("treats"), links([(url(lang, "conditions", seo_en.CONDS[j]["slug"]), d["CONDITIONS"][j]["n"]) for j in base["conds"]])))
            body.append(guide_notes(lang, "procs", i))
            if M: body.append(sec(Q("where"), f"<p>{e(t['where_p'])}</p>" + apollo_book(lang, base["slug"])))
            body.append(faq_html(lang, faqs))
            if base["answer"]:
                body.append(f'<section><h2>{t["read"]}</h2>' + links(answer_links(lang, S, base["answer"])) + "</section>")
            upd = PROC_UPDATED if M else None
            ld = ld_page(lang, path, pr["n"], desc, "MedicalProcedure", pr["n"], faqs, t["procs"], "procedures", upd)
            page = (head(lang, title, desc, path_en, path_hi, ld) + header(lang, path_hi if lang == "en" else path_en)
                    + f'<main class="wrap grid"><article>{crumbs(lang, t["procs"], "procedures", pr["n"])}'
                    + f'<p class="eyebrow">{e(pr["a"])}</p><h1>{e(pr["n"])}</h1>{aka(lang, base["slug"])}{byline(lang, upd)}' + "".join(body)
                    + f"</article>{aside(lang)}</main>" + footer(lang))
            write(path, page); pages.append((path_en, path_hi))
        # ---- answers
        for i, a in enumerate(S.ANSWERS):
            base = seo_en.ANSWERS[i]
            path, path_en, path_hi = url(lang, "answers", base["slug"]), url("en", "answers", base["slug"]), url("hi", "answers", base["slug"])
            title = f"{a.get('seo', a['q'])} | Dr. Kshitij Lochab, Gurgaon" if lang == "en" else f"{a.get('seo', a['q'])} | डॉ. क्षितिज लोचब, गुड़गाँव"
            secs = []
            for h, parts in a["sections"]:
                items = [p_[2:] for p_ in parts if p_.startswith("- ")]
                paras = [p_ for p_ in parts if not p_.startswith("- ")]
                secs.append(f"<section><h2>{e(h)}</h2>" + "".join(f"<p>{e(p_)}</p>" for p_ in paras) + (ul(items) if items else "") + "</section>")
            import medical_review
            jump, detailed = medical_review.deep_parts(lang, base["slug"], a.get("seo", a["q"]).split(":")[0], e)
            if jump: secs.insert(0, jump)
            X = (answers_extra_en if lang == "en" else answers_extra_hi).EXTRA.get(base["slug"])
            xfaqs = []
            if X:
                dt = X["diet"]; lb = dt.get("labels") or (t["more"], t["less"], t["know"])
                secs.append(f'<section><h2>{e(dt["h"])}</h2><div class="guide">'
                            f'<div class="gcol more"><h3>{e(lb[0])}</h3>{ul(dt["more"])}</div>'
                            f'<div class="gcol less"><h3>{e(lb[1])}</h3>{ul(dt["less"])}</div>'
                            f'<div class="gcol know"><h3>{e(lb[2])}</h3>{ul(dt["know"])}</div></div></section>')
                xfaqs = X["faqs"]
                if X.get("foods"):
                    # 13 Nov 2026: one-line answers to the "can I eat X" searches seen in Search Console (see search_insights.md).
                    # Each is a question heading with a verdict chip, and is also in the FAQ structured data.
                    F = X["foods"]
                    secs.append(f'<section id="foods"><h2>{e(F["h"])}</h2><p>{e(F["note"])}</p><div class="foodq">' + "".join(
                        f'<div class="fq fq-{v}"><h3>{e(q_)}</h3><p><span class="fq-v">{e(F["verdicts"][v])}</span> {e(a_)}</p></div>' for q_, v, a_ in F["items"]) + "</div></section>")
                    xfaqs = xfaqs + [[q_, F["verdicts"][v] + " " + a_] for q_, v, a_ in F["items"]]
                if detailed: secs.append(detailed); detailed = ""
                secs.append(faq_html(lang, X["faqs"]))
            if detailed: secs.append(detailed)
            rel = []
            see = ""
            if base["slug"] in ANSWER_SEE:
                o_slug, o_en, o_hi = ANSWER_SEE[base["slug"]]
                o_q = next(x["q"] for b_, x in zip(seo_en.ANSWERS, S.ANSWERS) if b_["slug"] == o_slug)
                see = (f'<p class="dc-link"><a class="btn btn-ghost btn-sm" href="{url(lang, "answers", o_slug)}">'
                       f'{e(o_en if lang == "en" else o_hi)} <span aria-hidden="true">→</span></a></p>')
                rel.append((url(lang, "answers", o_slug), o_q))
            if base.get("cond") is not None:
                rel.append((url(lang, "conditions", seo_en.CONDS[base["cond"]]["slug"]), d["CONDITIONS"][base["cond"]]["n"]))
            if base.get("proc") is not None:
                rel.append((url(lang, "procedures", seo_en.PROCS[base["proc"]]["slug"]), d["PROCS"][base["proc"]]["n"]))
            # the next three answers in turn, so every answer page is linked from three others
            n = len(S.ANSWERS)
            others = [(url(lang, "answers", seo_en.ANSWERS[(i + k) % n]["slug"]), S.ANSWERS[(i + k) % n]["q"]) for k in range(1, min(4, n))]
            if base["slug"] in ANSWER_DIET:
                import diet_text_en, diet_text_hi
                secs.append(f'<p class="dc-link"><a class="btn btn-ghost btn-sm" href="{url(lang, "diet-charts", ANSWER_DIET[base["slug"]])}">{(diet_text_en if lang == "en" else diet_text_hi).UI["cond_link"]} →</a></p>')
            fig = f'<figure class="fig">{d["IL"][ANSWER_IL[base["slug"]]]}</figure>' if base["slug"] in ANSWER_IL else ""
            body = (fig + f'<div class="short" id="summary"><p class="lbl">{t["short"]}</p><p>{e(a["short"])}</p></div>' + see + "".join(secs)
                    + f'<section><h2>{t["read"]}</h2>{links(rel + others)}</section>')
            ld = ld_page(lang, path, a["q"], a["desc"], "MedicalProcedure" if base.get("cond") is None and base.get("proc") is not None else "MedicalCondition",
                         rel[0][1] if rel else a["q"], [[a["q"], a["short"]]] + xfaqs, t["answers"], "conditions", base.get("updated"))
            page = (head(lang, title, a["desc"], path_en, path_hi, ld) + header(lang, path_hi if lang == "en" else path_en)
                    + f'<main class="wrap grid"><article>{crumbs(lang, t["answers"], "conditions", a["q"])}'
                    + f'<p class="eyebrow">{t["answers"]}</p><h1>{e(a["q"])}</h1>{aka(lang, base["slug"])}{byline(lang, base.get("updated"))}' + body
                    + f"</article>{aside(lang)}</main>" + footer(lang))
            write(path, page); pages.append((path_en, path_hi))
        # ---- special guides
        for i, x in enumerate(S.SPECIAL):
            base = seo_en.SPECIAL[i]
            path, path_en, path_hi = url(lang, "guides", base["slug"]), url("en", "guides", base["slug"]), url("hi", "guides", base["slug"])
            hp = lambda items: "".join(f'<div class="faq"><h3>{e(h)}</h3><p>{e(p_)}</p></div>' for h, p_ in items)
            def block(bid, kind):
                if kind == "cards":
                    return (f'<section id="{bid}"><h2>{e(x["tri_h"])}</h2><div class="tri">'
                            + "".join(f'<div class="tri-card"><p class="lbl">{e(w)}</p><h3>{e(h)}</h3>{ul(items)}</div>' for w, h, items in x["tri"]) + "</div></section>")
                if kind == "probs":
                    return (f'<section id="{bid}"><h2>{e(x["prob_h"])}</h2><div class="probs">'
                            + "".join(f'<div class="prob"><h3>{e(h)}</h3><p>{e(p_)}</p><p class="lbl">{e(x["help_lbl"])}</p>{ul(items)}<p class="prob-see">{e(see)}</p></div>'
                                      for h, p_, items, see in x["probs"]) + "</div></section>")
                if kind == "attn":
                    return f'<section id="{bid}"><h2>{e(x["liver_h"])}</h2><p>{e(x["liver_p"])}</p><div class="faqs">{hp(x["liver"])}</div></section>'
                if kind == "urgent":
                    return f'<section id="{bid}" class="urgent"><h2>{e(x["urgent_h"])}</h2>{ul(x["urgent"])}<p>{e(x["urgent_p"])}</p></section>'
                if kind == "pre":
                    return f'<section id="{bid}"><h2>{e(x["pre_h"])}</h2><p>{e(x["pre_p"])}</p><div class="faqs">{hp(x["pre"])}</div></section>'
                if kind == "diet":
                    day = '<dl class="expect day">' + "".join(f"<dt>{e(k)}</dt><dd>{e(v)}</dd>" for k, v in x["day"]) + "</dl>"
                    return (f'<section id="{bid}"><h2>{e(x["diet_h"])}</h2><p>{e(x["diet_p"])}</p><div class="guide">'
                            f'<div class="gcol more"><h3>{t["more"]}</h3>{ul(x["more"])}</div>'
                            f'<div class="gcol less"><h3>{t["less"]}</h3>{ul(x["less"])}</div>'
                            f'<div class="gcol know"><h3>{t["know"]}</h3>{ul(x["know"])}</div></div>'
                            f'<h3 class="day-h">{e(x["day_h"])}</h3>{day}</section>')
                if kind == "test":
                    return f'<section id="{bid}"><h2>{e(x["test_h"])}</h2>' + "".join(f"<p>{e(p_)}</p>" for p_ in x["test"]) + "</section>"
                if kind == "care":
                    return f'<section id="{bid}"><h2>{e(x["care_h"])}</h2><p>{e(x["care"])}</p></section>'
                if kind == "who":
                    return f'<section id="{bid}" class="note"><h2>{e(x["care_h"])}</h2><p>{e(x["care"])}</p></section>'
                raise SystemExit(f"unknown guide block {kind}")
            listed = [(bid, kind) for bid, kind in base["blocks"] if kind not in ("care", "who")]
            assert len(listed) == len(x["toc"]), (base["slug"], lang, "toc labels must match the listed blocks")
            toc = (f'<nav class="toc" aria-label="{e(x["toc_lbl"])}"><p class="lbl">{e(x["toc_lbl"])}</p>'
                   + "".join(f'<a href="#{bid}">{e(l_)}</a>' for (bid, _), l_ in zip(listed, x["toc"])) + "</nav>")
            body = [f'<figure class="fig">{guide_art.ART[base["slug"]](e(x["alt"]))}</figure>', f'<p class="lead">{e(x["lead"])}</p>',
                    f'<div class="short"><p class="lbl">{e(x["short_lbl"])}</p><p>{e(x["short"])}</p></div>', toc]
            body += [block(bid, kind) for bid, kind in base["blocks"]]
            body.append(faq_html(lang, x["faqs"]))
            reads = (answer_links(lang, S, base["answers"])
                     + [(url(lang, "conditions", seo_en.CONDS[j]["slug"]), d["CONDITIONS"][j]["n"]) for j in base["conds"]]
                     + [(url(lang, "procedures", seo_en.PROCS[j]["slug"]), d["PROCS"][j]["n"]) for j in base["procs"]])
            body.append(f'<section><h2>{t["read"]}</h2>{links(reads)}</section>')
            ld = ld_page(lang, path, x["h1"], x["desc"], "MedicalCondition", x["name"], x["faqs"], t["guides"], "guides", base.get("updated"))
            page = (head(lang, x["title"], x["desc"], path_en, path_hi, ld) + header(lang, path_hi if lang == "en" else path_en)
                    + f'<main class="wrap grid"><article>{crumbs(lang, t["guides"], "guides", x["name"])}'
                    + f'<p class="eyebrow">{e(x["eyebrow"])}</p><h1>{e(x["h1"])}</h1>{byline(lang, base.get("updated"))}' + "".join(body)
                    + f"</article>{aside(lang)}</main>" + footer(lang))
            write(path, page); pages.append((path_en, path_hi))
    # ---- tools
    import stool_check, sys
    for lang in ("en", "hi"):
        path, path_en, path_hi, page = stool_check.render(lang, sys.modules[__name__])
        write(path, page); pages.append((path_en, path_hi))
        import gut_tracker
        path, path_en, path_hi, page = gut_tracker.render(lang, sys.modules[__name__])
        write(path, page); pages.append((path_en, path_hi))
        for kind in ("colonoscopy", "endoscopy"):
            path, path_en, path_hi, page = prep_guides.render(lang, sys.modules[__name__], kind, D[lang])
            write(path, page); pages.append((path_en, path_hi))
        import local_pages
        cl = [(url(lang, "conditions", seo_en.CONDS[j]["slug"]), D[lang]["CONDITIONS"][j]["n"]) for j in range(len(seo_en.CONDS))]
        pl = [(url(lang, "procedures", seo_en.PROCS[j]["slug"]), D[lang]["PROCS"][j]["n"]) for j in range(len(seo_en.PROCS))]
        for kind in ("local", "about"):
            path, path_en, path_hi, page = local_pages.render(lang, sys.modules[__name__], kind, cl, pl)
            write(path, page); pages.append((path_en, path_hi))
        import info_pages   # 18 Dec 2026: "Your first visit" and "For doctors"
        for key in ("visit", "doctors"):
            path, path_en, path_hi, page = info_pages.render(lang, sys.modules[__name__], key)
            write(path, page); pages.append((path_en, path_hi))
    # ---- diet charts and food diary
    import diet_charts
    for path, path_en, path_hi, page in diet_charts.render_all(sys.modules[__name__]):
        write(path, page); pages.append((path_en, path_hi))
    os.makedirs("site/assets", exist_ok=True)
    il_css = open("insta/illus.css").read()
    open("site/assets/pages.css", "w").write(open("pages.css").read() + il_css)
    return sorted(set(pages))

if __name__ == "__main__":
    print(len(build()), "page pairs")
