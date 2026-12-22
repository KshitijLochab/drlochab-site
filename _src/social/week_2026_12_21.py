"""WhatsApp content for the week of 21 to 27 Dec 2026 (Christmas Fri 25 Dec; party week to New Year; Kharmas, no weddings; winter).
Instagram and Google posts are made by their own tasks (Buffer), so this script makes only WhatsApp:
3 Status images (1080x1920), each in a visual style not used on WhatsApp in the last 4 weeks, and the broadcast text (EN + HI).
 1 Mon 21 Dec  HBsAg positive? Test the whole family (new answer page)   3D clay world: clay family of five on a clay rug, shields and a test tube
 2 Wed 23 Dec  Winter: less thirst, more constipation                      bold typographic card: one huge line, a half-empty glass as the only drawing
 3 Thu 24 Dec  क्रिसमस-न्यू ईयर पार्टी: 1-1-1 नियम (HI)                        paper-cut collage: layered paper plate, cake slice, glass of water, paper star
Last 4 weeks on WhatsApp: labelled diagram, comic strip, whiteboard (30 Nov); infographic, split screen, flat vector (7 Dec);
isometric 3D, thali flat-lay, photo-led (14 Dec).
Original drawings only. No doses, no brand names. Every image: logo, name and drlochab.com.
Run: python3 _src/social/week_2026_12_21.py  -> _src/out/week-2026-12-21/"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
from week_2026_10_12 import CSS, foot, SRC
from playwright.sync_api import sync_playwright

OUT = os.path.join(SRC, "out", "week-2026-12-21"); os.makedirs(OUT, exist_ok=True)
HBV = "drlochab.com/answers/hbsag-positive-hepatitis-b-what-next"
HBV_HI = "drlochab.com/hi/answers/hbsag-positive-hepatitis-b-what-next"
CONST = "drlochab.com/conditions/constipation"
PARTY_HI = "drlochab.com/hi/answers/how-much-alcohol-is-safe-for-liver"
MK = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'

EXTRA_CSS = """
.step{display:grid;grid-template-columns:76px 1fr;gap:22px;align-items:center}
.num{width:76px;height:76px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:"YS";font-size:42px}
"""

# ---------------- 1. 3D clay world: hepatitis B in the family ----------------
def clay_defs():
    """Soft clay shading: a radial gradient per colour and a soft contact shadow."""
    cols = {"coral": ("#FFB9A8", "#F07D66", "#C9573F"), "sky": ("#BFE3FF", "#6DB4EA", "#3F84BE"),
            "butter": ("#FFF0B8", "#F5CF5B", "#C99D24"), "mint": ("#C9F2DE", "#6FCDA4", "#3E9C73"),
            "lilac": ("#E6D8FF", "#A98BE6", "#7A5CC0"), "skin": ("#FFE2C6", "#F2B98B", "#C98A5C"),
            "skin2": ("#F6CFA6", "#D9985F", "#A86A38"), "teal": ("#8FE0D2", "#1F9C8A", "#0B6A5E"),
            "rug": ("#FFE7CF", "#F7C99E", "#E0A574"), "glass": ("#FFFFFF", "#E9F6FF", "#B9D9EE")}
    g = "".join(f'<radialGradient id="c-{k}" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="{a}"/>'
                f'<stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></radialGradient>' for k, (a, b, c) in cols.items())
    return (f'<defs>{g}<filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="16" stdDeviation="14" '
            f'flood-color="#5A3424" flood-opacity=".28"/></filter><filter id="blur"><feGaussianBlur stdDeviation="10"/></filter></defs>')

def clay_person(x, y, s, body, skin="skin", hair="#3B2A24", tick=True, kid=False):
    """A rounded clay figure standing at (x, y) = feet centre, scale s; a small shield-with-tick badge on the chest."""
    hgt = 210 if not kid else 150
    head_r = 54 if not kid else 46
    out = [f'<g transform="translate({x} {y}) scale({s})">',
           f'<ellipse cx="0" cy="6" rx="74" ry="16" fill="#5A3424" opacity=".22" filter="url(#blur)"/>',
           f'<path d="M-62 0 C-66 {-hgt*0.55} -46 {-hgt} 0 {-hgt} C46 {-hgt} 66 {-hgt*0.55} 62 0 Z" fill="url(#c-{body})" filter="url(#soft)"/>',
           f'<ellipse cx="-22" cy="{-hgt*0.78}" rx="16" ry="30" fill="#fff" opacity=".35" transform="rotate(18 -22 {-hgt*0.78})"/>',
           f'<circle cx="0" cy="{-hgt-head_r+12}" r="{head_r}" fill="url(#c-{skin})" filter="url(#soft)"/>',
           f'<path d="M{-head_r} {-hgt-head_r+6} C{-head_r} {-hgt-head_r*2.1} {head_r} {-hgt-head_r*2.1} {head_r} {-hgt-head_r+6} '
           f'C{head_r*0.6} {-hgt-head_r*1.4} {-head_r*0.6} {-hgt-head_r*1.4} {-head_r} {-hgt-head_r+6} Z" fill="{hair}"/>',
           f'<circle cx="-18" cy="{-hgt-head_r+14}" r="6" fill="#2B1C17"/><circle cx="18" cy="{-hgt-head_r+14}" r="6" fill="#2B1C17"/>',
           f'<path d="M-16 {-hgt-head_r+34} q16 14 32 0" stroke="#2B1C17" stroke-width="5" {MK}/>',
           f'<ellipse cx="-16" cy="{-hgt-head_r-12}" rx="14" ry="8" fill="#fff" opacity=".45"/>']
    if tick:
        cy = -hgt * 0.5
        out.append(f'<path d="M0 {cy-36} L30 {cy-24} C30 {cy+6} 18 {cy+26} 0 {cy+36} C-18 {cy+26} -30 {cy+6} -30 {cy-24} Z" fill="url(#c-teal)" stroke="#fff" stroke-width="5"/>'
                   f'<path d="M-12 {cy} l9 10 l17 -20" stroke="#fff" stroke-width="7" {MK}/>')
    out.append('</g>')
    return "".join(out)

def clay_family(w=1000):
    """Clay family of five on a round clay rug, a test tube and a vaccine shield beside them (viewBox 0 0 1000 820)."""
    tube = ('<g transform="translate(870 380) rotate(14)" filter="url(#soft)">'
            '<rect x="-34" y="-150" width="68" height="250" rx="34" fill="url(#c-glass)" stroke="#9CC2DA" stroke-width="5"/>'
            '<path d="M-28 10 h56 v56 a28 28 0 0 1 -56 0 Z" fill="url(#c-coral)"/>'
            '<rect x="-46" y="-178" width="92" height="46" rx="16" fill="url(#c-lilac)"/>'
            '<ellipse cx="-12" cy="-80" rx="8" ry="40" fill="#fff" opacity=".6"/></g>')
    return f"""<svg viewBox="0 130 1000 700" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">{clay_defs()}
<ellipse cx="480" cy="690" rx="440" ry="110" fill="url(#c-rug)" filter="url(#soft)"/>
<ellipse cx="480" cy="676" rx="380" ry="84" fill="none" stroke="#E9A97A" stroke-width="10" stroke-dasharray="4 26" stroke-linecap="round"/>
{clay_person(170, 690, 1.0, "lilac", hair="#E8E2DA")}
{clay_person(345, 700, 1.12, "sky", skin="skin2")}
{clay_person(520, 700, 1.08, "coral", hair="#2E1F1A")}
{clay_person(680, 712, 0.95, "butter", kid=True)}
{clay_person(800, 720, 0.82, "mint", skin="skin2", kid=True)}
{tube}
</svg>"""

def st_hbv():
    steps = [("#F07D66", "1", "Test everyone", "Partner, children, parents, siblings: HBsAg + anti-HBs"),
             ("#1F9C8A", "2", "Not protected?", "Full hepatitis B vaccine course"),
             ("#7A5CC0", "3", "Live normally", "Same plate, same glass, hugs: all safe")]
    ll = "".join(f'<div class="step"><div class="num" style="background:{c};color:#fff">{n}</div>'
                 f'<div><b style="font-size:42px;display:block">{t}</b><span style="font-size:31px;color:#6B4A3C">{s}</span></div></div>' for c, n, t, s in steps)
    return f"""<div class="s" style="width:1080px;height:1920px;padding:110px 72px;background:radial-gradient(110% 70% at 50% 40%,#FFF3E6 0%,#F9DCC4 70%,#F2C9A8 100%);color:#3A2219">
 <div class="kick" style="font-size:30px;color:#C9573F">Hepatitis B report positive?</div>
 <h1 style="font-size:104px;line-height:1.0;margin-top:16px">One report.<br><span style="color:#0B6A5E">Test the<br>whole family.</span></h1>
 <div style="position:absolute;left:40px;top:540px">{clay_family(1000)}</div>
 <div style="position:absolute;left:72px;right:72px;top:1270px;display:grid;gap:30px">{ll}</div>
 <div style="position:absolute;left:72px;right:72px;top:1640px;font-size:28px;line-height:1.35;color:#6B4A3C">Next tests, and who needs medicine:<br><b style="color:#0B6A5E;font-size:26px">{HBV}</b></div>
 {foot(pad=72)}</div>"""

# ---------------- 2. bold typographic card: winter constipation ----------------
def glass_svg(w=330):
    """A tall water glass, mostly empty, with a snowflake on it (viewBox 0 0 300 440)."""
    flake = "".join(f'<path d="M150 250 l0 -46 M150 220 l-14 -12 M150 220 l14 -12" transform="rotate({a} 150 250)" stroke="#FFFFFF" stroke-width="8" {MK}/>' for a in range(0, 360, 60))
    return f"""<svg viewBox="0 0 300 440" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<path d="M40 20 L260 20 L230 420 L70 420 Z" fill="#1C2A6B" stroke="#BFE3FF" stroke-width="12" stroke-linejoin="round"/>
<path d="M62 330 L238 330 L230 420 L70 420 Z" fill="#6DB4EA"/>
<path d="M62 330 q44 -16 88 0 t88 0" stroke="#BFE3FF" stroke-width="8" {MK}/>
{flake}
<path d="M78 50 L96 300" stroke="#FFFFFF" stroke-width="10" opacity=".35" {MK}/>
</svg>"""

def st_const():
    tips = [("Warm water", "a glass on waking, then through the day"), ("Winter fibre", "guava, orange, sarson saag, methi, bajra roti"),
            ("Move", "a 10-minute walk after meals")]
    tt = "".join(f'<div style="display:flex;gap:18px;align-items:baseline"><span style="color:#F5B83D;font-size:44px;font-family:YS">→</span>'
                 f'<div style="font-size:36px"><b>{a}:</b> <span style="color:#C9D6FF">{b}</span></div></div>' for a, b in tips)
    return f"""<div class="s" style="width:1080px;height:1920px;padding:120px 72px;background:#121D52;color:#FFFFFF">
 <div class="kick" style="font-size:30px;color:#F5B83D">Sardi aur kabz</div>
 <h1 style="font-size:150px;line-height:.95;margin-top:30px;letter-spacing:-.02em">Winter.<br><span style="color:#6DB4EA">Less thirst.</span><br><span style="color:#F5B83D">More<br><span style="font-size:128px">constipation.</span></span></h1>
 <div style="position:absolute;right:110px;top:790px">{glass_svg(200)}</div>
 <div style="position:absolute;left:72px;right:72px;top:860px;display:flex;gap:40px;align-items:center"><div style="font-size:40px;line-height:1.3;color:#C9D6FF">Less water in,<br><b style="color:#fff">harder stool out.</b></div></div>
 <div style="position:absolute;left:72px;right:72px;top:1150px;display:grid;gap:30px">{tt}</div>
 <div style="position:absolute;left:72px;right:72px;top:1490px;background:#F8E4E1;color:#7A2219;border-radius:24px;padding:24px 30px;font-size:29px;line-height:1.35">
  <b>See a doctor</b> for blood in the stool, weight loss, or new constipation after 45. Severe pain with vomiting and no wind passing: call 112.</div>
 <div style="position:absolute;left:72px;top:1700px;font-size:28px;color:#C9D6FF">More: <b style="color:#fff">{CONST}</b></div>
 {foot(pad=72, light=True)}</div>"""

# ---------------- 3. paper-cut collage: Christmas and New Year party, 1-1-1 rule (Hindi) ----------------
def paper_defs():
    return ('<defs><filter id="pp" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" result="n"/>'
            '<feColorMatrix in="n" type="saturate" values="0" result="g"/><feComponentTransfer in="g" result="g2"><feFuncA type="linear" slope=".08"/></feComponentTransfer>'
            '<feComposite in="g2" in2="SourceGraphic" operator="in" result="tex"/><feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="tex"/></feMerge></filter>'
            '<filter id="ps" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="6" dy="10" stdDeviation="6" flood-color="#5B2A12" flood-opacity=".32"/></filter></defs>')

def cut(d, fill, extra=""):
    """A paper cut-out: textured fill and a soft shadow underneath."""
    return f'<g filter="url(#ps)"><path d="{d}" fill="{fill}" filter="url(#pp)" {extra}/></g>'

def wobble_circle(cx, cy, r, n=28, amp=4):
    import math
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r + (amp if i % 2 else -amp * 0.6)
        pts.append(f"{cx + rr*math.cos(a):.1f} {cy + rr*math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"

def party_collage(w=980):
    """Paper plate with salad, tikka and one cake slice; a tall glass of water; a paper star and leaves (viewBox 0 0 1000 900)."""
    plate = cut(wobble_circle(420, 470, 330, 40, 5), "#FFF8EC") + cut(wobble_circle(420, 470, 262, 36, 4), "#F3E6CF")
    # half salad and sabzi (green leaves, cucumber, tomato; beans), a quarter of tikka, a quarter of roti/rice
    salad = (cut("M420 470 L420 212 C300 214 176 300 162 470 Z", "#7BB662")
             + cut("M240 330 c40 -30 90 -10 96 30 c-40 24 -86 14 -96 -30 Z", "#4E8F3A")
             + cut(wobble_circle(300, 420, 38, 18, 3), "#E35B3C") + cut(wobble_circle(360, 300, 30, 18, 3), "#E9F2D0"))
    tikka = cut("M420 470 L676 470 C676 360 560 236 420 212 Z", "#E2A046") + "".join(
        cut(f"M{x} {y} h52 v40 h-52 Z", "#C96A2B", f'transform="rotate({r} {x+26} {y+20})"') for x, y, r in [(470, 300, -12), (540, 350, 8), (488, 390, 20)])
    roti = cut("M420 470 L420 728 C560 726 676 620 676 470 Z", "#F0C98A") + cut(wobble_circle(520, 590, 70, 22, 4), "#E3B06B")
    veg = cut("M420 470 L162 470 C176 610 290 724 420 728 Z", "#9CC46B") + "".join(cut(f"M{x} {y} c20 -8 50 -4 64 8 c-20 10 -48 8 -64 -8 Z", "#5E9440") for x, y in [(240, 540), (300, 600), (250, 640), (330, 660)])
    # one slice of plum cake beside the plate, with a "1" tag
    cake = (cut("M720 690 L900 640 L900 720 L720 770 Z", "#7A3A26") + cut("M720 690 L900 640 L860 610 L690 660 Z", "#A65A3C")
            + cut("M690 660 L720 690 L720 770 L690 740 Z", "#5E2A1B")
            + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#F3B84A"/>' for x, y in [(760, 715), (800, 700), (850, 690), (780, 745), (830, 730)]))
    glass = (cut("M770 160 L900 160 L880 540 L790 540 Z", "#D8EEF8") + '<path d="M780 300 L890 300 L880 540 L790 540 Z" fill="#7CC4E6" opacity=".9" filter="url(#pp)"/>'
             + '<path d="M792 190 L806 500" stroke="#fff" stroke-width="10" opacity=".6" stroke-linecap="round"/>')
    star = cut("M120 70 L146 132 L212 136 L160 176 L178 240 L120 204 L62 240 L80 176 L28 136 L94 132 Z", "#F3B84A")
    leaves = (cut("M860 60 c40 10 70 50 60 100 c-50 -10 -74 -54 -60 -100 Z", "#3E7D4A") + cut("M930 90 c30 24 40 70 18 104 c-36 -26 -42 -70 -18 -104 Z", "#56985F")
              + cut(wobble_circle(905, 170, 16, 12, 2), "#C8372D"))
    tag = lambda x, y, t, c: (f'<g filter="url(#ps)"><circle cx="{x}" cy="{y}" r="44" fill="{c}" filter="url(#pp)"/></g>'
                              f'<text x="{x}" y="{y+18}" text-anchor="middle" font-family="YS" font-size="54" fill="#fff">{t}</text>')
    return f"""<svg viewBox="0 0 1000 900" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">{paper_defs()}
{star}{leaves}{plate}{salad}{tikka}{roti}{veg}{cake}{glass}
{tag(140, 700, "1", "#B5462A")}{tag(930, 590, "1", "#B5462A")}{tag(930, 380, "1", "#2F3E8F")}
</svg>"""

def st_party_hi():
    rules = [("#B5462A", "1", "प्लेट", "आधी सलाद-सब्ज़ी, दोबारा प्लेट नहीं"), ("#B5462A", "1", "मीठा", "केक या मिठाई का एक टुकड़ा"),
             ("#2F3E8F", "1", "गिलास पानी", "हर ड्रिंक के बाद; ख़ाली पेट शराब नहीं")]
    ll = "".join(f'<div class="step"><div class="num" style="background:{c};color:#fff">{n}</div>'
                 f'<div style="font-size:34px;line-height:1.3"><b style="font-size:42px;font-family:TD,serif;font-weight:400">{t}:</b> <span style="color:#6A3A22">{s}</span></div></div>' for c, n, t, s in rules)
    return f"""<div class="s hi" style="width:1080px;height:1920px;padding:110px 72px;background:#F6E2B8;color:#4A2412">
 <div style="position:absolute;inset:0;background:radial-gradient(70% 40% at 80% 10%,#F9EBCB 0,transparent 70%),radial-gradient(60% 40% at 10% 90%,#EFD199 0,transparent 70%)"></div>
 <div style="position:relative">
 <div class="kick" style="font-size:32px;color:#B5462A">क्रिसमस · न्यू ईयर पार्टी</div>
 <h1 style="font-size:104px;margin-top:10px">पार्टी में याद रखें<br><span style="color:#B5462A">1 - 1 - 1</span></h1></div>
 <div style="position:absolute;left:90px;top:440px">{party_collage(900)}</div>
 <div style="position:absolute;left:72px;right:72px;top:1250px;display:grid;gap:24px">{ll}</div>
 <div style="position:absolute;left:72px;right:72px;top:1600px;background:#FFF8EC;border-radius:22px;padding:20px 28px;font-size:29px;line-height:1.4;color:#4A2412">
  फैटी लिवर, हेपेटाइटिस B या C, पहले पैंक्रियाटाइटिस, या प्रेगनेंसी: <b>शराब बिल्कुल नहीं।</b> उल्टी के साथ ऊपरी पेट से पीठ तक तेज़ दर्द: तुरंत अस्पताल, 112।</div>
 <div style="position:absolute;left:72px;top:1750px;font-size:26px;color:#6A3A22">और पढ़ें: <b>{PARTY_HI}</b></div>
 <div style="position:absolute;left:0;right:0;bottom:-24px">{foot(pad=72, hi=True)}</div></div>"""

def render(fn, w, h, path, b):
    pg = b.new_page(viewport={"width": w, "height": h})
    tmp = f"{OUT}/tmp.html"
    open(tmp, "w").write(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}{EXTRA_CSS}</style></head><body>{fn()}</body></html>")
    pg.goto(f"file://{tmp}"); pg.wait_for_timeout(700); pg.screenshot(path=path); pg.close()

# ---------------- text ----------------
WA_EN = f"""Has someone in your family had a positive hepatitis B (HBsAg) report?

One positive report is a reason to test the whole family: husband or wife, children, parents, brothers and sisters. The usual tests are HBsAg and anti-HBs. Anyone who is not protected should get the full hepatitis B vaccine course.

Hepatitis B does not spread through food, sharing plates and glasses, or a hug, so there is no need to eat separately. A positive report does not always mean liver damage, and not everyone needs medicines straight away, but everyone needs a few more tests and regular check-ups.

What the report means, which tests come next, who needs treatment and how to protect the family:
👉 https://{HBV}/

Hindi: https://{HBV_HI}/

Yellow eyes with vomiting, or unusual sleepiness, needs a doctor the same day. Vomiting blood, black stools or confusion is an emergency: call 112.
– Dr. Kshitij Lochab, Gastroenterologist, Gurugram (drlochab.com)
(You are receiving this because you agreed to get health tips. Reply STOP to opt out.)"""

WA_HI = f"""क्या परिवार में किसी की हेपेटाइटिस B (HBsAg) रिपोर्ट पॉज़िटिव आई है?

एक पॉज़िटिव रिपोर्ट पूरे परिवार की जाँच की वजह है: पति या पत्नी, बच्चे, माता-पिता, भाई-बहन। आमतौर पर HBsAg और anti-HBs की जाँच होती है। जो सुरक्षित नहीं हैं, उन्हें हेपेटाइटिस B टीके का पूरा कोर्स लगवाना चाहिए।

हेपेटाइटिस B खाने, थाली-गिलास साझा करने या गले मिलने से नहीं फैलता, इसलिए अलग खाने की ज़रूरत नहीं है। पॉज़िटिव रिपोर्ट का मतलब हमेशा लिवर ख़राब होना नहीं है, और हर किसी को तुरंत दवा नहीं चाहिए, लेकिन हर किसी को कुछ और जाँचें और नियमित चेक-अप चाहिए।

रिपोर्ट का मतलब, आगे की जाँचें, किसे इलाज चाहिए और परिवार को कैसे बचाएँ:
👉 https://{HBV_HI}/

उल्टी के साथ पीली आँखें, या असामान्य नींद हो तो उसी दिन डॉक्टर को दिखाएँ। ख़ून की उल्टी, काला मल या भ्रम इमरजेंसी है: 112 पर कॉल करें।
– डॉ. क्षितिज लोचब, गैस्ट्रोएंटेरोलॉजिस्ट, गुरुग्राम (drlochab.com/hi)
(आपने हेल्थ टिप्स पाने की सहमति दी है, इसलिए यह संदेश मिला। बंद करने के लिए STOP लिखें।)"""

if __name__ == "__main__":
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch()
        render(st_hbv, 1080, 1920, f"{OUT}/wa-status-1-hepatitis-b-family.png", b)
        render(st_const, 1080, 1920, f"{OUT}/wa-status-2-winter-constipation.png", b)
        render(st_party_hi, 1080, 1920, f"{OUT}/wa-status-3-party-111-hi.png", b)
        b.close()
    if os.path.exists(f"{OUT}/tmp.html"): os.remove(f"{OUT}/tmp.html")
    for f in os.listdir(OUT):
        if f.endswith(".png"):
            Image.open(f"{OUT}/{f}").convert("RGB").save(f"{OUT}/{f[:-4]}.jpg", quality=92)
            os.remove(f"{OUT}/{f}")
    for name, txt in [("whatsapp-broadcast-en.txt", WA_EN), ("whatsapp-broadcast-hi.txt", WA_HI)]:
        open(f"{OUT}/{name}", "w").write(txt)
    print("done", sorted(os.listdir(OUT)))
