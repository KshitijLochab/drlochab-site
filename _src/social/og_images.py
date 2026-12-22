"""Link-preview pictures (1200x630) for WhatsApp, Facebook and LinkedIn: one per page and language, saved in _src/og/.
build_site.py copies them to /assets/og/ and build_pages.og_image() points each page at its own picture (or og-image.jpg if it has none).
Run after build_site.py, then build again:
    python3 _src/social/og_images.py            # only pages that have no picture yet
    python3 _src/social/og_images.py --all      # redraw every picture (after a title or design change)
The picture is the page's own illustration, or the site's digestive-system drawing with the page's organ highlighted. No photo, no claims."""
import os, re, sys, glob, html
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, SRC); os.chdir(SRC)
import hub, seo_en
from playwright.sync_api import sync_playwright

OUT = "og"; os.makedirs(OUT, exist_ok=True)
F, W = f"file://{SRC}/fonts", f"file://{SRC}/webfonts"
FONTS = "".join(open(f"webfonts/{n}").read().replace("/assets/fonts/", f"{W}/") for n in ("fonts.css", "fonts-hi.css"))
ROOT = re.search(r":root\{.*?\}", open("lochab-gastro.html").read(), re.S).group(0)
BG = {"stomach": "#FBE9E3", "liver": "#F7E3D6", "gb": "#EAF3DB", "pancreas": "#FBF0D2", "intestine": "#FBEADF", None: "#E3F0EC"}
KIND = {"en": {"conditions": "Condition", "procedures": "Test or procedure", "answers": "Question answered", "guides": "Guide", "diet-charts": "Diet chart", "tools": "Free tool"},
        "hi": {"conditions": "बीमारी", "procedures": "जाँच या प्रोसीजर", "answers": "सवाल का जवाब", "guides": "गाइड", "diet-charts": "डाइट चार्ट", "tools": "मुफ़्त टूल"}}

def organs():
    """slug -> organ, for conditions (page data) and answers (hub lists)."""
    s = open("lochab-gastro.html").read()
    D = hub.page_data(s[s.index("const ORGANS="):s.index("const esc=")])
    m = {("conditions", seo_en.CONDS[i]["slug"]): c["o"] for i, c in enumerate(D["CONDITIONS"])}
    m.update({("answers", k): v[0] for k, v in hub.PROBLEMS.items()})
    for o, slugs in hub.QS.items():
        for k in slugs: m.setdefault(("answers", k), o)
    return m

def main():
    redo = "--all" in sys.argv; org = organs()
    body = re.search(r"<svg.*?</svg>", hub.body_map("en", {}, {k: 0 for k in hub.ORDER}), re.S).group(0)
    body = re.sub(r'<g class="lead".*?</g>', "", body, flags=re.S)
    body = re.sub(r'viewBox="[^"]*"', 'viewBox="52 72 216 336"', body, count=1)   # crop to the organs
    figcss = "".join(l for l in open("pages.css").read().splitlines(True) if "il-" in l and "@media" not in l)
    figcss += "".join(l for l in open("lochab-gastro.html").read().splitlines(True) if re.match(r"\s*\.il-", l) or l.startswith(".fig") and "il-" in l)
    logo = open("brand/logo-mark.svg").read() if os.path.exists("brand/logo-mark.svg") else ""
    jobs = []
    for f in sorted(glob.glob("site/**/index.html", recursive=True)):
        path = f[len("site/"):-len("index.html")]; lang = "hi" if path.startswith("hi/") else "en"
        en = path[3:] if lang == "hi" else path
        name = f"{OUT}/{en.strip('/').replace('/', '-') or 'home'}-{lang}.jpg"
        if os.path.exists(name) and not redo: continue
        t = open(f).read()
        h1 = html.unescape(re.sub("<[^>]+>", "", re.search(r"<h1[^>]*>(.*?)</h1>", t, re.S).group(1))).strip()
        parts = en.strip("/").split("/"); o = org.get(tuple(parts)) if len(parts) == 2 else None
        fig = re.search(r'<figure class="fig">(.*?)</figure>', t, re.S)
        jobs.append((name, lang, h1, KIND[lang].get(parts[0], ""), o, fig.group(1) if fig else None))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
        for name, lang, h1, kick, o, fig in jobs:
            size = 74 if len(h1) < 34 else 62 if len(h1) < 60 else 52 if len(h1) < 85 else 45
            if max(map(len, h1.split())) > 17: size = min(size, 50)
            css = (FONTS + ROOT + figcss + "*{box-sizing:border-box;margin:0}body{width:1200px;height:630px;overflow:hidden;background:" + BG[o] + ";color:#12302C;font-family:Figtree,Mukta,sans-serif}"
                   ".l{position:absolute;left:64px;top:60px;width:640px;height:400px;display:flex;flex-direction:column;justify-content:center;gap:20px}"
                   ".k{font-weight:700;font-size:26px;color:#0B6A5E}h1{font-family:'Young Serif','Tiro Devanagari Hindi',serif;font-weight:400;line-height:" + ("1.3" if lang == "hi" else "1.1") + f";font-size:{size}px;text-wrap:balance}}"
                   ".r{position:absolute;right:48px;top:55px;width:400px;height:520px;display:flex;align-items:center;justify-content:center}"
                   ".f>svg{aspect-ratio:auto}.r svg{width:100%;max-height:520px;height:auto}.f{background:#fff;border-radius:32px;padding:18px;height:auto;top:50%;transform:translateY(-50%);overflow:hidden}"
                   ".b{position:absolute;left:64px;bottom:52px;display:flex;gap:18px;align-items:center}.b svg{width:72px;height:72px}.b b{display:block;font:400 32px 'Young Serif','Tiro Devanagari Hindi',serif}.b span{font-size:23px;color:#3D5650}"
                   ".org{opacity:" + (".32" if o else "1") + "}" + (f'.org[data-organ="{o}"]{{opacity:1}}' if o else "") + ".bm-glowshape{display:none}")
            who, sub = (("Dr. Kshitij Lochab", "Gastroenterologist, Gurugram · drlochab.com") if lang == "en" else ("डॉ. क्षितिज लोचब", "गैस्ट्रोएंटेरोलॉजिस्ट, गुरुग्राम · drlochab.com/hi"))
            art = f'<div class="r f">{fig}</div>' if fig else f'<div class="r">{body}</div>'
            open(f"{OUT}/tmp.html", "w").write(f'<!doctype html><html lang="{lang}"><meta charset="utf-8"><style>{css}</style><body><div class="l">' + (f'<p class="k">{kick}</p>' if kick else "")
                + f'<h1>{html.escape(h1)}</h1></div>{art}<div class="b">{logo}<div><b>{who}</b><span>{sub}</span></div></div></body></html>')
            pg.goto(f"file://{SRC}/{OUT}/tmp.html"); pg.evaluate("document.fonts.ready")
            if pg.evaluate("(()=>{const l=document.querySelector('.l');return l.scrollHeight>l.clientHeight+2||l.scrollWidth>l.clientWidth+2})()"): print("TOO LONG", name, h1)
            pg.screenshot(path=name, type="jpeg", quality=78)
        b.close()
    if os.path.exists(f"{OUT}/tmp.html"): os.remove(f"{OUT}/tmp.html")
    print("made", len(jobs), "pictures")

if __name__ == "__main__":
    main()
