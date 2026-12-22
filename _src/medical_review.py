"""References and the medically-reviewed line on article pages (EN + HI), 22 Oct 2026.

- REFS_LIVE = True: approved by Dr. Lochab on 22 Oct 2026; a collapsed References list sits at the end of the 14 pages in PAGE_REFS.
- REVIEW_LOG starts empty. Add a page only after Dr. Lochab has actually reviewed it, with the date he did:
      "/conditions/fatty-liver/": "2026-11-02",
  The byline then reads "Medically reviewed by Dr. Kshitij Lochab on 2 November 2026" (English and Hindi) and
  the structured data 'lastReviewed' uses that date.
- Deeper page sections were drafted on 22 Oct 2026, held, and approved on 31 Oct 2026 (cond_more_en/hi.py, deep/). The publications list stays dropped.
- REVIEW_ALL (31 Oct 2026): reviewed-by line with that date on every condition, procedure, answer, guide and diet chart page.

References are clinical guidelines checked on 22 Oct 2026 against the publisher or journal record (title, journal, year, DOI).
Page numbers are left out on purpose: the DOI link is the reliable pointer."""
import os, re, datetime, html as _html

PREVIEW = os.environ.get("PREVIEW") == "1"
REFS_LIVE = True   # approved by Dr. Lochab, 22 Oct 2026
REVIEW_LOG = {  # 21 Nov 2026: Dr. Lochab confirmed in chat that he reviewed these 15 pages today
 "/answers/loss-of-appetite/": "2026-11-21",
 "/answers/nausea-and-vomiting/": "2026-11-21",
 "/answers/undigested-food-in-stool/": "2026-11-21",
 "/answers/blood-in-stool-always-piles/": "2026-11-21",
 "/answers/diet-in-jaundice/": "2026-11-21",
 "/answers/gas-and-bloating/": "2026-11-21",
 "/answers/is-endoscopy-painful/": "2026-11-21",
 "/answers/is-fatty-liver-reversible/": "2026-11-21",
 "/answers/is-ibs-dangerous/": "2026-11-21",
 "/answers/when-is-acidity-serious/": "2026-11-21",
 "/conditions/h-pylori-gastritis-ulcer/": "2026-11-21",
 "/conditions/hepatitis-b-c/": "2026-11-21",
 "/diet-charts/acidity-gastritis/": "2026-11-21",
 # 30 Nov 2026: Dr. Lochab asked for that day's review date on the 4 pages changed in PR #36 (Search Console follow-up)
 "/answers/high-sgpt-sgot-liver-function-test/": "2026-11-30",
 "/answers/liver-abscess/": "2026-11-30",
 "/answers/typhoid-fever/": "2026-11-30",
 "/answers/worms-in-stomach/": "2026-11-30",
 # 18 Dec 2026: Dr. Lochab confirmed in chat that the newer pages were medically reviewed on 15 Dec 2026
 "/answers/glp-1-medicines-who-should-take-them/": "2026-12-15",
 "/answers/low-haemoglobin-iron-deficiency-gut/": "2026-12-15",
 "/answers/pain-in-left-side-of-abdomen/": "2026-12-15",
}          # "/conditions/slug/": "YYYY-MM-DD", English path; the Hindi twin follows automatically (overrides REVIEW_ALL)
# 31 Oct 2026: Dr. Lochab asked for the reviewed-by line with that day's date on the medical pages. Every page under these sections
# gets it; when a page is reviewed again, put its new date in REVIEW_LOG (or move REVIEW_ALL forward after a full review).
REVIEW_ALL = ("2026-10-31", ("/conditions/", "/procedures/", "/answers/", "/guides/", "/diet-charts/"))
# Pages whose content changed (dateModified and the sitemap lastmod follow): English path -> date. Pages with deeper
# sections (cond_more) count as changed on DEEP_DATE.
CHANGED = {"/answers/burping-and-hiccups/": "2026-10-31", "/diet-charts/pancreatitis/": "2026-10-31", "/gastroenterologist-in-gurgaon/": "2026-10-31",
           # 5 Nov 2026: diet box and common questions added to the 7 launch answers
           **{f"/answers/{s_}/": "2026-11-05" for s_ in ("is-fatty-liver-reversible", "is-endoscopy-painful", "diet-in-jaundice", "is-ibs-dangerous",
                                                         "blood-in-stool-always-piles", "when-is-acidity-serious", "gas-and-bloating")},
           # 5 Nov 2026: medicine names, course lengths and a cure percentage reworded
           "/conditions/h-pylori-gastritis-ulcer/": "2026-11-05", "/conditions/hepatitis-b-c/": "2026-11-05",
           # 13 Nov 2026 (from Search Console): food-by-food answers on the jaundice diet page; dalia question on the acidity chart
           "/answers/diet-in-jaundice/": "2026-11-13", "/diet-charts/acidity-gastritis/": "2026-11-13",
           # 14 Nov 2026: food-by-food answers on the typhoid page
           "/answers/typhoid-fever/": "2026-11-14",
           # 21 Nov 2026: food-by-food answers on the fatty liver page; "normal liver tests" question on the SGPT page
           "/answers/is-fatty-liver-reversible/": "2026-11-21", "/answers/high-sgpt-sgot-liver-function-test/": "2026-11-21",
           # 28 Nov 2026: "Who should be tested for H. pylori?" question
           "/conditions/h-pylori-gastritis-ulcer/": "2026-11-28",
           # 30 Nov 2026 (from Search Console): question headings and new sections on these four pages
           **{f"/answers/{s_}/": "2026-11-30" for s_ in ("liver-abscess", "high-sgpt-sgot-liver-function-test", "typhoid-fever", "worms-in-stomach")},
           # 30 Nov 2026: clearer title, a GI "when to call your doctor" section and a link to the new GLP-1 page
           "/answers/weight-loss-injections-and-gut/": "2026-11-30",
           # 5 Dec 2026: "Where can I get ... in Gurugram?" now says he performs it himself at Apollo Hospitals, Golf Course Road; booking link on four pages
           **{f"/procedures/{s_}/": "2026-12-05" for s_ in ("upper-gi-endoscopy", "colonoscopy", "endoscopic-ultrasound-eus", "ercp",
                                                            "polyp-removal-emr", "peg-feeding-tube", "dilatation-stenting")}}
# 22 Dec 2026: one time for each test across its page (ERCP 30 to 90 minutes, upper GI endoscopy 10 to 15 minutes)
CHANGED.update({p_: "2026-12-22" for p_ in ("/procedures/ercp/", "/procedures/upper-gi-endoscopy/", "/guides/endoscopy-preparation/", "/gastroenterologist-in-gurgaon/")})
DEEP_DATE = "2026-10-31"

# key: (authors, title, journal, year, doi)
REFS = {
 "gerd": ("Katz PO, Dunbar KB, Schnoll-Sussman FH, et al.", "ACG Clinical Guideline for the Diagnosis and Management of Gastroesophageal Reflux Disease", "American Journal of Gastroenterology", 2022, "10.14309/ajg.0000000000001538"),
 "hp_acg": ("Chey WD, Howden CW, Moss SF, et al.", "ACG Clinical Guideline: Treatment of Helicobacter pylori Infection", "American Journal of Gastroenterology", 2024, "10.14309/ajg.0000000000002968"),
 "hp_maastricht": ("Malfertheiner P, Megraud F, Rokkas T, et al.", "Management of Helicobacter pylori infection: the Maastricht VI/Florence consensus report", "Gut", 2022, "https://gut.bmj.com/content/71/9/1724"),
 "masld_easl": ("European Association for the Study of the Liver (EASL), European Association for the Study of Diabetes (EASD), European Association for the Study of Obesity (EASO).", "EASL–EASD–EASO Clinical Practice Guidelines on the management of metabolic dysfunction-associated steatotic liver disease (MASLD)", "Journal of Hepatology", 2024, "10.1016/j.jhep.2024.04.031"),
 "nafld_aasld": ("Rinella ME, Neuschwander-Tetri BA, Siddiqui MS, et al.", "AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver disease", "Hepatology", 2023, "10.1097/HEP.0000000000000323"),
 "lft": ("Kwo PY, Cohen SM, Lim JK.", "ACG Clinical Guideline: Evaluation of Abnormal Liver Chemistries", "American Journal of Gastroenterology", 2017, "10.1038/ajg.2016.517"),
 "ibs_acg": ("Lacy BE, Pimentel M, Brenner DM, et al.", "ACG Clinical Guideline: Management of Irritable Bowel Syndrome", "American Journal of Gastroenterology", 2021, "10.14309/ajg.0000000000001036"),
 "ibs_india": ("Ghoshal UC, Sachdeva S, Pratap N, et al.", "Indian consensus statements on irritable bowel syndrome in adults: a guideline by the Indian Neurogastroenterology and Motility Association and jointly supported by the Indian Society of Gastroenterology", "Indian Journal of Gastroenterology", 2023, "10.1007/s12664-022-01333-5"),
 "uc": ("Rubin DT, Ananthakrishnan AN, Siegel CA, et al.", "ACG Clinical Guideline Update: Ulcerative Colitis in Adults", "American Journal of Gastroenterology", 2025, "10.14309/ajg.0000000000003463"),
 "cd": ("Lichtenstein GR, Loftus EV Jr, Isaacs KL, et al.", "ACG Clinical Guideline: Management of Crohn's Disease in Adults", "American Journal of Gastroenterology", 2025, "10.14309/ajg.0000000000003465"),
 "cic": ("Chang L, Chey WD, Imdad A, et al.", "American Gastroenterological Association–American College of Gastroenterology Clinical Practice Guideline: Pharmacological Management of Chronic Idiopathic Constipation", "Gastroenterology", 2023, "10.1053/j.gastro.2023.03.214"),
 "ap": ("Tenner S, Vege SS, Sheth SG, et al.", "American College of Gastroenterology Guidelines: Management of Acute Pancreatitis", "American Journal of Gastroenterology", 2024, "10.14309/ajg.0000000000002645"),
 "cysts": ("Elta GH, Enestvedt BK, Sauer BG, Lennon AM.", "ACG Clinical Guideline: Diagnosis and Management of Pancreatic Cysts", "American Journal of Gastroenterology", 2018, "10.1038/ajg.2018.14"),
 "prep": ("Jacobson BC, Anderson JC, Burke CA, et al.", "Optimizing Bowel Preparation Quality for Colonoscopy: Consensus Recommendations by the US Multi-Society Task Force on Colorectal Cancer", "American Journal of Gastroenterology", 2025, "10.14309/ajg.0000000000003287"),
 "eus_ae": ("ASGE Standards of Practice Committee; Forbes N, Coelho-Prabhu N, Al-Haddad MA, et al.", "Adverse events associated with EUS and EUS-guided procedures", "Gastrointestinal Endoscopy", 2022, "10.1016/j.gie.2021.09.009"),
 "cbd": ("ASGE Standards of Practice Committee; Buxbaum JL, Abbas Fehmi SM, Sultan S, et al.", "ASGE guideline on the role of endoscopy in the evaluation and management of choledocholithiasis", "Gastrointestinal Endoscopy", 2019, "10.1016/j.gie.2018.10.001"),
 "ercp_ae": ("Dumonceau JM, Kapral C, Aabakken L, et al.", "ERCP-related adverse events: European Society of Gastrointestinal Endoscopy (ESGE) Guideline", "Endoscopy", 2020, "10.1055/a-1075-4080"),
}

# English path -> reference keys (the Hindi twin gets the same list)
PAGE_REFS = {
 "/conditions/acidity-reflux-gerd/": ["gerd"],
 "/conditions/h-pylori-gastritis-ulcer/": ["hp_acg", "hp_maastricht"],
 "/conditions/fatty-liver/": ["masld_easl", "nafld_aasld"],
 "/answers/is-fatty-liver-reversible/": ["masld_easl", "nafld_aasld"],
 "/answers/high-sgpt-sgot-liver-function-test/": ["lft"],
 "/conditions/ibs-irritable-bowel-syndrome/": ["ibs_acg", "ibs_india"],
 "/conditions/ulcerative-colitis-crohns-disease/": ["uc", "cd"],
 "/conditions/constipation/": ["cic"],
 "/conditions/pancreatitis/": ["ap"],
 "/conditions/pancreatic-cysts/": ["cysts"],
 "/procedures/colonoscopy/": ["prep"],
 "/guides/colonoscopy-preparation/": ["prep"],
 "/procedures/endoscopic-ultrasound-eus/": ["eus_ae"],
 "/procedures/ercp/": ["cbd", "ercp_ae"],
}

T = {"en": dict(h="References", note="Clinical guidelines this page follows. They are written for doctors.",
                rev="Medically reviewed by Dr. Kshitij Lochab on {d}", by="By Dr. Kshitij Lochab, Consultant Gastroenterologist"),
     "hi": dict(h="संदर्भ", note="वे चिकित्सा दिशानिर्देश जिनके आधार पर यह पेज लिखा गया है। ये डॉक्टरों के लिए अंग्रेज़ी में लिखे गए हैं।",
                rev="डॉ. क्षितिज लोचब द्वारा {d} को मेडिकल समीक्षा", by="लेखक: डॉ. क्षितिज लोचब, कंसल्टेंट गैस्ट्रोएंटेरोलॉजिस्ट")}
MONTHS_HI = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]

def _en_path(path):
    return path[3:] if path.startswith("/hi/") else path

def refs_html(lang, path):
    keys = PAGE_REFS.get(_en_path(path))
    if not keys or not (REFS_LIVE or PREVIEW):
        return ""
    e = lambda x: _html.escape(x, quote=True)
    link = lambda d: (f'<a href="{d}" target="_blank" rel="noopener">{d.split("//")[1].split("/")[0]}</a>' if d.startswith("http")
                      else f'<a href="https://doi.org/{d}" target="_blank" rel="noopener">doi:{d}</a>')
    items = "".join(f'<li>{e(a)} {e(t)}. <i>{e(j)}</i> {y}. {link(d)}</li>' for a, t, j, y, d in (REFS[k] for k in keys))
    return (f'<details class="refs" lang="en"><summary lang="{lang}">{T[lang]["h"]} ({len(keys)})</summary>'
            f'<p class="small" lang="{lang}">{T[lang]["note"]}</p><ol>{items}</ol></details>')

def review_date(path):
    p = _en_path(path)
    d = REVIEW_LOG.get(p)
    if not d and REVIEW_ALL and p.startswith(REVIEW_ALL[1]):
        # 7 Nov 2026: a page added after the full review must not claim it. It gets the line once its own date is in REVIEW_LOG.
        pub = published(p)
        if (pub and pub <= REVIEW_ALL[0]) or (not pub and _launch_page(p)):
            d = REVIEW_ALL[0]
    return datetime.date.fromisoformat(d) if d else None

_PUB = None
def published(path):
    """Date a page was first published: the first commit that added it (git), cached for the build."""
    global _PUB
    if _PUB is None:
        import subprocess
        _PUB = {}
        try:
            # 5 Dec 2026: a shallow clone hides the first commits, so datePublished drifts to the clone's oldest commit.
            sh = subprocess.run(["git", "rev-parse", "--is-shallow-repository"], cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                capture_output=True, text=True, timeout=30).stdout.strip()
            if sh == "true":
                print("WARNING: shallow git clone; datePublished will be wrong. Run 'git fetch --unshallow' and build again.")
            out = subprocess.run(["git", "log", "--diff-filter=A", "--reverse", "--format=@%as", "--name-only", "--", "*index.html"],
                                 cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))), capture_output=True, text=True, timeout=60).stdout
            day = None
            for line in out.splitlines():
                if line.startswith("@"): day = line[1:]
                elif line.endswith("index.html") and not line.startswith("_src/"):
                    _PUB.setdefault("/" + line[:-len("index.html")], day)
        except Exception:
            pass
    return _PUB.get(path)

def _launch_page(path):
    """Pages that were on the site before the repository history starts (launch, 5–15 Oct 2026)."""
    import seo_en
    parts = [x for x in _en_path(path).split("/") if x]
    if len(parts) != 2: return len(parts) == 0
    k, slug = parts
    return ((k == "conditions" and slug in {c["slug"] for c in seo_en.CONDS}) or (k == "procedures" and slug in {p["slug"] for p in seo_en.PROCS})
            or (k == "answers" and slug in {a["slug"] for a in seo_en.ANSWERS[:7]})
            or (k == "guides" and slug in {"navratri-fasting-guide", "pregnancy-digestive-health", "children-digestive-health", "digestive-health-after-60"}))

def apply(path, text):
    """Called by build_pages.write(): adds References before the share box and the reviewed-by line to the byline."""
    lang = "hi" if path.startswith("/hi/") else "en"
    r = refs_html(lang, path)
    if r and "</article>" in text:
        anchor = '<section class="share-end">' if '<section class="share-end">' in text else "</article>"
        text = text.replace(anchor, r + anchor, 1)
    p = _en_path(path); parts = [x for x in p.split("/") if x]
    import cond_more_en
    changed = CHANGED.get(p) or (DEEP_DATE if len(parts) == 2 and parts[0] in ("conditions", "answers") and parts[1] in cond_more_en.MORE else None)
    if changed:
        text = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{changed}T09:00:00+05:30"', text)
    if '"datePublished"' not in text:
        m = re.search(r'"dateModified": "(\d{4}-\d{2}-\d{2})', text)
        if m:
            mod, git = m.group(1), published(path)
            # The repo starts on 17 Oct 2026; pages written before that (the launch set) keep their own earlier date.
            if git is None: pub = mod
            elif git == "2026-10-17" and _launch_page(path): pub = mod if mod < "2026-10-17" else "2026-10-10"   # launch-set pages: their own early date, else the 10 Oct launch date
            else: pub = git
            if mod < pub:   # a default 'updated' date older than the page itself
                text = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{pub}T09:00:00+05:30"', text)
            text = text.replace('"dateModified": "', f'"datePublished": "{pub}T09:00:00+05:30", "dateModified": "')
    d = review_date(path)
    if d and 'class="byline"' in text:
        ds = d.strftime("%-d %B %Y") if lang == "en" else f"{d.day} {MONTHS_HI[d.month - 1]} {d.year}"
        fmt = lambda x: x.strftime("%-d %B %Y") if lang == "en" else f"{x.day} {MONTHS_HI[x.month - 1]} {x.year}"
        # 13 Nov 2026: a page changed after its review date says so ("... reviewed on 31 October 2026 · Updated 13 November 2026"),
        # so the review line never appears to cover text added later. Giving the page a new date in REVIEW_LOG removes the suffix.
        later = ""
        if changed and datetime.date.fromisoformat(changed) > d:
            later = f' · {"Updated" if lang == "en" else "अपडेट"} {fmt(datetime.date.fromisoformat(changed))}'
        text = re.sub(r'<p class="byline">.*?</p>', f'<p class="byline">{T[lang]["by"]} · {T[lang]["rev"].format(d=ds)}{later}</p>', text, count=1, flags=re.S)
        text = re.sub(r'"lastReviewed": "[^"]*"', f'"lastReviewed": "{d.isoformat()}"', text)
    elif not d and REVIEW_ALL and _en_path(path).startswith(REVIEW_ALL[1]):
        # Not reviewed yet (a page newer than REVIEW_ALL): no review claim in the structured data either.
        text = re.sub(r'"lastReviewed": "[^"]*", ', "", text)
        text = re.sub(r'"reviewedBy": \{[^{}]*(\{[^{}]*\}[^{}]*)*\}, ', "", text)
        import build_pages
        text = text.replace(build_pages.AI_NOTE[lang], build_pages.AI_NOTE_PENDING[lang])
    return text

DEEP_T = {
 "en": dict(sum_lbl="Summary", sum_note="the essentials in 2 minutes", jump_q="Want to know more?",
            jump_p="The detailed guide below covers:", jump_btn="Read the detailed guide", kick="Detailed guide",
            h="{n}: the detailed guide", meta="{k} sections · about {m} min read",
            intro="For readers who want more than the summary: tests, treatment step by step, complications and follow-up.",
            back="Back to the summary"),
 "hi": dict(sum_lbl="सार", sum_note="2 मिनट में ज़रूरी बातें", jump_q="और जानना चाहते हैं?",
            jump_p="नीचे विस्तार से दी गई जानकारी में:", jump_btn="विस्तार से पढ़ें", kick="विस्तार से जानकारी",
            h="{n}: विस्तार से", meta="{k} भाग · पढ़ने में लगभग {m} मिनट",
            intro="जो सार से ज़्यादा जानना चाहते हैं, उनके लिए: जाँचें, क़दम-दर-क़दम इलाज, जटिलताएँ और फ़ॉलो-अप।",
            back="सार पर वापस जाएँ"),
}

def deep_parts(lang, slug, name, e):
    """Deeper sections (cond_more_en/hi.py) for a condition or answer page.
    Returns (jump, detailed): a 'Want to know more?' box with a link per section for under the summary, and the
    'Detailed guide' block (its own H2, sections as H3) that goes lower on the page. ('', '') if the page has none."""
    import cond_more_en, cond_more_hi
    M = (cond_more_en if lang == "en" else cond_more_hi).MORE.get(slug)
    if not M:
        return "", ""
    T = DEEP_T[lang]
    words = sum(len(" ".join([h] + items).split()) for h, items in M)
    mins = max(2, round(words / (200 if lang == "en" else 160)))
    out = ""
    for n, (h, items) in enumerate(M, 1):
        body, ul = "", []
        for it in items + [""]:
            if it.startswith("- "):
                ul.append(f"<li>{e(it[2:])}</li>"); continue
            if ul: body += "<ul>" + "".join(ul) + "</ul>"; ul = []
            if it: body += f"<p>{e(it)}</p>"
        out += f'<section id="detail-{n}"><h3><span class="det-n" aria-hidden="true">{n}</span>{e(h)}</h3>{body}</section>'
    chips = "".join(f'<a href="#detail-{n}">{e(h)}</a>' for n, (h, _) in enumerate(M, 1))
    jump = (f'<nav class="det-jump" aria-label="{e(T["kick"])}"><p class="det-q"><b>{e(T["jump_q"])}</b> {e(T["jump_p"])}</p>'
            f'<div class="det-chips">{chips}</div>'
            f'<a class="btn btn-solid btn-sm" href="#detailed">{e(T["jump_btn"])} ↓</a>'
            f'<span class="det-meta">{e(T["meta"].format(k=len(M), m=mins))}</span></nav>')
    detailed = (f'<section class="detailed" id="detailed" aria-labelledby="detailed-h"><div class="det-head"><p class="lbl">{e(T["kick"])}</p>'
                f'<h2 id="detailed-h">{e(T["h"].format(n=name))}</h2><p class="det-intro">{e(T["intro"])} '
                f'<span class="det-meta">{e(T["meta"].format(k=len(M), m=mins))}</span></p></div>{out}'
                f'<p class="det-back"><a href="#summary">↑ {e(T["back"])}</a></p></section>')
    return jump, detailed

def summary_open(lang):
    T = DEEP_T[lang]
    return f'<div class="summary" id="summary"><p class="lbl">{T["sum_lbl"]} <span class="sum-note">· {T["sum_note"]}</span></p>'

def check():
    import cond_more_en as _ce, cond_more_hi as _ch
    assert set(_ce.MORE) == set(_ch.MORE), set(_ce.MORE) ^ set(_ch.MORE)
    for _k in _ce.MORE:
        assert [len(i) for _, i in _ce.MORE[_k]] == [len(i) for _, i in _ch.MORE[_k]], _k
        assert [i.startswith("- ") for _, s in _ce.MORE[_k] for i in s] == [i.startswith("- ") for _, s in _ch.MORE[_k] for i in s], _k
    for p, ks in PAGE_REFS.items():
        assert all(k in REFS for k in ks), p
    for p, d in REVIEW_LOG.items():
        datetime.date.fromisoformat(d); assert not p.startswith("/hi/"), p
check()
