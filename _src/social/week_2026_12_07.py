"""WhatsApp content for the week of 7 to 13 Dec 2026 (no major festival; last wedding muhurat Sat 12 Dec; winter smog season).
Instagram and Google posts are made by their own tasks (Buffer), so this script makes only WhatsApp:
3 Status images (1080x1920), each in a visual style not used on WhatsApp last week, and the broadcast text (EN + HI).
 1 Mon 7 Dec   Left side belly pain? (new answer page)              infographic with icons and numbers, coral + saffron on cream
 2 Wed 9 Dec   Weight-loss injection? Only with a doctor (GLP-1)    split-screen "do vs don't", mint vs rose, plum accent
 3 Fri 11 Dec  शादी का बुफ़े: गरम खाएँ, ताज़ा खाएँ (HI)               flat vector illustration, bright palette (buffet counter)
Last week (30 Nov): clean labelled diagram, comic strip, whiteboard sketch.
Original drawings only. No doses, no brand names. Every image: logo, name and drlochab.com.
Run: python3 _src/social/week_2026_12_07.py  -> _src/out/week-2026-12-07/"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
from week_2026_10_12 import CSS, foot, SRC, STOM
from playwright.sync_api import sync_playwright

OUT = os.path.join(SRC, "out", "week-2026-12-07"); os.makedirs(OUT, exist_ok=True)
ANS = "drlochab.com/answers/pain-in-left-side-of-abdomen"
ANS_HI = "drlochab.com/hi/answers/pain-in-left-side-of-abdomen"
GLP = "drlochab.com/answers/glp-1-medicines-who-should-take-them"
WED_HI = "drlochab.com/hi/guides/winter-wedding-season-guide"

EXTRA_CSS = """
.paper{background:#FFF8EE;color:#2A1F1C}
.flag{display:grid;grid-template-columns:96px 1fr;align-items:center;gap:16px;background:#fff;border-radius:26px;padding:22px 20px;box-shadow:0 6px 0 #F1D9C8;min-height:170px}
.flag p{font-size:33px;line-height:1.2;font-weight:600}
.half{position:absolute;top:0;bottom:0;width:540px;padding:0 44px}
.mk2{font-family:"MK",sans-serif}
"""
MK = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'

# ---------------- original drawings ----------------
def torso(w=760):
    """Infographic torso, front view, with the person's LEFT side (viewer's right) split into an upper and a lower zone (viewBox 0 0 760 900)."""
    body = ("M150 120 C150 70 200 50 260 50 L500 50 C560 50 610 70 610 120 L630 260 C640 330 620 420 610 520 C604 600 620 680 650 760"
            " L670 880 L90 880 L110 760 C140 680 156 600 150 520 C140 420 120 330 130 260 Z")
    colon = "M455 560 L455 760 C455 800 430 812 400 812"
    return f"""<svg viewBox="0 0 760 900" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<defs><clipPath id="bd"><path d="{body}"/></clipPath></defs>
<path d="{body}" fill="#F7E3D3" stroke="#2A1F1C" stroke-width="7" stroke-linejoin="round"/>
<g clip-path="url(#bd)">
 <rect x="380" y="250" width="320" height="270" fill="#E8604C" opacity=".88"/>
 <rect x="380" y="530" width="320" height="360" fill="#F2A93B" opacity=".9"/>
</g>
<path d="M380 250 V880" stroke="#2A1F1C" stroke-width="5" stroke-dasharray="6 16" stroke-linecap="round"/>
<path d="M170 300 Q380 400 590 300 M190 350 Q380 450 570 350" stroke="#2A1F1C" stroke-width="5" {MK} opacity=".55"/>
<circle cx="380" cy="600" r="9" fill="#2A1F1C" opacity=".6"/>
<!-- upper zone icon: a small stomach -->
<g transform="translate(405 292) scale(.38)"><path d="{STOM}" fill="#FFFFFF" stroke="#2A1F1C" stroke-width="14"/></g>
<!-- lower zone icon: the last bend of the colon with gas bubbles -->
<path d="{colon}" stroke="#FFFFFF" stroke-width="46" {MK}/><path d="{colon}" stroke="#2A1F1C" stroke-width="6" {MK} stroke-dasharray="2 20"/>
<circle cx="560" cy="640" r="26" fill="#FFFFFF" stroke="#2A1F1C" stroke-width="5"/><circle cx="600" cy="700" r="16" fill="#FFFFFF" stroke="#2A1F1C" stroke-width="5"/>
<circle cx="545" cy="730" r="12" fill="#FFFFFF" stroke="#2A1F1C" stroke-width="5"/>
<!-- your-left tag -->
<rect x="400" y="130" width="250" height="64" rx="32" fill="#2A1F1C"/><text x="525" y="174" text-anchor="middle" font-family="FT" font-weight="600" font-size="34" fill="#fff">YOUR left →</text>
</svg>"""

def ic_clock(c="#B0362B"):
    return f'<svg viewBox="0 0 100 100" style="width:96px"><circle cx="50" cy="50" r="40" fill="#fff" stroke="{c}" stroke-width="8"/><path d="M50 50 V24 M50 50 L68 62" stroke="{c}" stroke-width="8" {MK}/></svg>'
def ic_thermo(c="#B0362B"):
    return f'<svg viewBox="0 0 100 100" style="width:96px"><path d="M40 16 a10 10 0 0 1 20 0 V58 a20 20 0 1 1 -20 0 Z" fill="#fff" stroke="{c}" stroke-width="7"/><circle cx="50" cy="72" r="11" fill="{c}"/><path d="M50 72 V34" stroke="{c}" stroke-width="8" stroke-linecap="round"/></svg>'
def ic_drop(c="#B0362B"):
    return f'<svg viewBox="0 0 100 100" style="width:96px"><path d="M50 10 C66 34 78 50 78 64 A28 28 0 0 1 22 64 C22 50 34 34 50 10 Z" fill="{c}"/><ellipse cx="40" cy="62" rx="6" ry="10" fill="#fff" opacity=".55"/></svg>'
def ic_cal(c="#B0362B", t="3–4"):
    return (f'<svg viewBox="0 0 100 100" style="width:96px"><rect x="10" y="18" width="80" height="72" rx="12" fill="#fff" stroke="{c}" stroke-width="7"/>'
            f'<rect x="10" y="18" width="80" height="22" rx="10" fill="{c}"/><text x="50" y="78" text-anchor="middle" font-family="YS" font-size="30" fill="{c}">{t}</text></svg>')

def pen(c="#6B4FA0", w=300, bad=False):
    """A generic injection pen (no brand), lying diagonally (viewBox 0 0 300 120)."""
    return f"""<svg viewBox="0 0 300 120" style="width:{w}px" xmlns="http://www.w3.org/2000/svg"><g transform="rotate(-18 150 60)">
<rect x="30" y="38" width="200" height="44" rx="22" fill="#fff" stroke="#2A1F1C" stroke-width="6"/><rect x="150" y="38" width="80" height="44" rx="0" fill="{c}"/>
<rect x="226" y="44" width="36" height="32" rx="10" fill="{c}" stroke="#2A1F1C" stroke-width="6"/><rect x="80" y="50" width="50" height="20" rx="6" fill="#E9E4F3" stroke="#2A1F1C" stroke-width="4"/>
<path d="M30 60 H8" stroke="#2A1F1C" stroke-width="5" stroke-linecap="round"/></g></svg>"""

def rx_card(w=230):
    return f"""<svg viewBox="0 0 230 270" style="width:{w}px" xmlns="http://www.w3.org/2000/svg"><rect x="10" y="10" width="210" height="250" rx="18" fill="#fff" stroke="#2A1F1C" stroke-width="6"/>
<text x="34" y="92" font-family="YS" font-size="70" fill="#0D7466">Rx</text><path d="M40 140 H190 M40 180 H170 M40 220 H130" stroke="#9FC9BF" stroke-width="12" stroke-linecap="round"/>
<circle cx="180" cy="62" r="26" fill="#0D7466"/><path d="M168 62 l9 10 l17 -20" stroke="#fff" stroke-width="7" {MK}/></svg>"""

def steth(w=220):
    return f"""<svg viewBox="0 0 220 220" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<path d="M50 20 V80 a50 50 0 0 0 100 0 V20" stroke="#2A1F1C" stroke-width="10" {MK}/><path d="M100 130 V160 a40 40 0 0 0 80 0 V140" stroke="#2A1F1C" stroke-width="10" {MK}/>
<circle cx="180" cy="128" r="22" fill="#0D7466" stroke="#2A1F1C" stroke-width="6"/><circle cx="50" cy="20" r="9" fill="#2A1F1C"/><circle cx="150" cy="20" r="9" fill="#2A1F1C"/></svg>"""

def dumbbell(w=230):
    return f"""<svg viewBox="0 0 230 120" style="width:{w}px" xmlns="http://www.w3.org/2000/svg"><rect x="60" y="52" width="110" height="16" rx="8" fill="#2A1F1C"/>
<rect x="20" y="20" width="40" height="80" rx="12" fill="#C2453A" stroke="#2A1F1C" stroke-width="6"/><rect x="170" y="20" width="40" height="80" rx="12" fill="#C2453A" stroke="#2A1F1C" stroke-width="6"/></svg>"""

def phone_cart(w=200):
    return f"""<svg viewBox="0 0 200 280" style="width:{w}px" xmlns="http://www.w3.org/2000/svg"><rect x="20" y="10" width="160" height="260" rx="26" fill="#fff" stroke="#2A1F1C" stroke-width="7"/>
<path d="M56 100 h18 l18 70 h62 l14 -50 H84" stroke="#C2453A" stroke-width="9" {MK}/><circle cx="100" cy="196" r="10" fill="#C2453A"/><circle cx="148" cy="196" r="10" fill="#C2453A"/>
<rect x="76" y="30" width="48" height="10" rx="5" fill="#2A1F1C"/></svg>"""

def mark(ok=True, w=120):
    if ok:
        return f'<svg viewBox="0 0 120 120" style="width:{w}px"><circle cx="60" cy="60" r="56" fill="#0D7466"/><path d="M34 62 l18 20 l36 -42" stroke="#fff" stroke-width="13" {MK}/></svg>'
    return f'<svg viewBox="0 0 120 120" style="width:{w}px"><circle cx="60" cy="60" r="56" fill="#B0362B"/><path d="M38 38 L82 82 M82 38 L38 82" stroke="#fff" stroke-width="13" {MK}/></svg>'

def mark_svg(ok):
    if ok:
        return f'<circle cx="50" cy="50" r="48" fill="#0D7466"/><path d="M28 52 l15 17 l30 -36" stroke="#fff" stroke-width="11" {MK}/>'
    return f'<circle cx="50" cy="50" r="48" fill="#B0362B"/><path d="M32 32 L68 68 M68 32 L32 68" stroke="#fff" stroke-width="11" {MK}/>'

def buffet(w=960):
    """Flat vector buffet: steaming covered dishes on the left (good), cut fruit, open chutney and a gol-gappa bowl with flies on the right (skip) (viewBox 0 0 960 760)."""
    steam = lambda x: "".join(f'<path d="M{x+dx} 150 q-18 -30 0 -60 q18 -30 0 -60" stroke="#FFFFFF" stroke-width="10" {MK} opacity=".95"/>' for dx in (-34, 0, 34))
    def chafer(x, col):
        return (f'{steam(x)}<ellipse cx="{x}" cy="300" rx="130" ry="26" fill="#C9851F"/>'
                f'<path d="M{x-130} 300 a130 130 0 0 1 260 0 Z" fill="{col}" stroke="#7A4A0E" stroke-width="6"/>'
                f'<circle cx="{x}" cy="172" r="16" fill="#7A4A0E"/>'
                f'<rect x="{x-120}" y="300" width="240" height="70" rx="10" fill="#E4B25A" stroke="#7A4A0E" stroke-width="6"/>'
                f'<path d="M{x-60} 370 v40 M{x+60} 370 v40" stroke="#7A4A0E" stroke-width="10"/>'
                f'<path d="M{x-30} 395 q10 -16 20 0 q10 16 20 0" stroke="#F36D3B" stroke-width="8" {MK}/>')
    fly = lambda x, y: (f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="10" ry="7" fill="#2A1F1C"/>'
                        f'<ellipse cx="-9" cy="-9" rx="10" ry="6" fill="#BFE3F2" opacity=".9" transform="rotate(-30 -9 -9)"/><ellipse cx="9" cy="-9" rx="10" ry="6" fill="#BFE3F2" opacity=".9" transform="rotate(30 9 -9)"/></g>')
    return f"""<svg viewBox="0 -40 960 640" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<!-- table -->
<rect x="0" y="420" width="960" height="40" rx="12" fill="#B33A5B"/><rect x="0" y="460" width="960" height="140" fill="#D9557A"/>
<path d="M0 460 Q80 540 160 460 Q240 540 320 460 Q400 540 480 460 Q560 540 640 460 Q720 540 800 460 Q880 540 960 460" fill="#F7C35A"/>
<!-- good side: two steaming chafing dishes -->
<g transform="translate(30 40) scale(.88)">{chafer(150, '#F4C25B')}{chafer(420, '#F4C25B')}</g>
<g transform="translate(200 -40)">{mark_svg(True)}</g><g transform="translate(690 -40)">{mark_svg(False)}</g>
<!-- divider -->
<path d="M545 60 V410" stroke="#FFFFFF" stroke-width="8" stroke-dasharray="4 22" stroke-linecap="round"/>
<!-- skip side: cut fruit plate, open chutney bowl, gol-gappa water -->
<g transform="translate(-20 -60) scale(1.04)">
<ellipse cx="700" cy="390" rx="110" ry="26" fill="#FFFFFF" stroke="#7A4A0E" stroke-width="5"/>
<path d="M630 384 l40 -46 l30 46 Z" fill="#F36D3B" stroke="#7A4A0E" stroke-width="4"/><path d="M690 384 a34 34 0 0 1 68 0 Z" fill="#7BC043" stroke="#3F6E1F" stroke-width="4"/>
<path d="M712 384 a22 22 0 0 1 44 0" fill="#E8604C"/><circle cx="734" cy="374" r="3" fill="#2A1F1C"/><circle cx="726" cy="378" r="3" fill="#2A1F1C"/>
<path d="M850 300 h90 l-14 90 h-62 Z" fill="#9BD3E4" stroke="#2B6E86" stroke-width="5"/><path d="M856 332 h78" stroke="#2B6E86" stroke-width="4"/>
<circle cx="878" cy="290" r="18" fill="#E9B15A" stroke="#7A4A0E" stroke-width="4"/><circle cx="912" cy="286" r="16" fill="#E9B15A" stroke="#7A4A0E" stroke-width="4"/>
<path d="M600 300 a40 26 0 0 0 80 0 Z" fill="#3F9E4A" stroke="#245E2B" stroke-width="5"/>
{fly(680, 300)}{fly(760, 330)}{fly(900, 250)}{fly(640, 250)}
<path d="M670 290 q-20 -30 10 -50 M780 320 q20 -26 50 -16" stroke="#2A1F1C" stroke-width="3" fill="none" stroke-dasharray="3 8"/></g>
</svg>"""

# ---------------- WhatsApp Status (1080x1920) ----------------
def st_left_pain():
    flags = [(ic_clock(), "Severe, or lasting more than a few hours"), (ic_thermo(), "With fever or repeated vomiting"),
             (ic_drop(), "Blood in stool or black stools"), (ic_cal(), "Bowel habit changed for 3–4 weeks")]
    fl = "".join(f'<div class="flag">{i}<p>{t}</p></div>' for i, t in flags)
    return f"""<div class="s paper" style="width:1080px;height:1920px;padding:120px 72px">
 <div class="kick" style="font-size:30px;color:#C44A36">Pet ke baayein taraf dard</div>
 <h1 style="font-size:104px;margin-top:16px">Left side<br>belly pain?</h1>
 <div style="position:absolute;left:30px;top:430px">{torso(580)}</div>
 <div style="position:absolute;left:640px;right:56px;top:640px">
  <div style="font-family:YS;font-size:52px;color:#C44A36;line-height:1.05">Upper</div><p style="font-size:36px;line-height:1.25;margin-top:8px">Usually the stomach. Sometimes pancreas or kidney.</p>
  <div style="font-family:YS;font-size:52px;color:#C77A10;line-height:1.05;margin-top:110px">Lower</div><p style="font-size:36px;line-height:1.25;margin-top:8px">Usually gas, constipation or IBS.</p></div>
 <div style="position:absolute;left:72px;right:72px;top:1160px">
  <div style="font-family:YS;font-size:52px;margin-bottom:24px">See a doctor if:</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px">{fl}</div></div>
 <p style="position:absolute;left:72px;right:72px;bottom:160px;font-size:32px;color:#5C4B45">Fainting, or chest pain with sweating: call 112.<br>Full answer on drlochab.com</p>
 {foot(pad=72)}</div>"""

def st_glp1():
    good = [(rx_card(190), "Doctor's prescription"), (steth(170), "Regular check-ups"), (pen("#0D7466", 260), "Licensed pharmacy")]
    bad = [(dumbbell(200), "From a gym or salon"), (phone_cart(130), "From a social-media seller"), (pen("#B0362B", 260), "To lose a few kilos for looks")]
    col = lambda items, c: "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px;height:320px;justify-content:center">{a}'
                                   f'<p style="font-size:38px;line-height:1.15;font-weight:600;text-align:center;color:{c}">{t}</p></div>' for a, t in items)
    return f"""<div class="s" style="width:1080px;height:1920px;background:#2E2240;color:#fff">
 <div style="position:absolute;left:0;right:0;top:0;height:540px;padding:100px 72px 0">
  <div class="kick" style="font-size:30px;color:#D8C8F2">GLP-1 medicines</div>
  <h1 style="font-size:88px;margin-top:14px">Weight-loss injection?<br><em style="color:#F3B84A">Only with a doctor.</em></h1></div>
 <div class="half" style="left:0;top:560px;bottom:330px;background:#E3F3EE;color:#12302C">
  <div style="display:flex;justify-content:center;margin-top:-60px">{mark(True)}</div>{col(good, '#0B4F46')}</div>
 <div class="half" style="left:540px;top:560px;bottom:330px;background:#F8E4E1;color:#12302C">
  <div style="display:flex;justify-content:center;margin-top:-60px">{mark(False)}</div>{col(bad, '#8E2A21')}</div>
 <div style="position:absolute;left:72px;right:72px;bottom:150px">
  <p style="font-size:36px;line-height:1.3;color:#EDE6F7">Severe belly pain or vomiting on it: see a doctor today. With fainting: call 112.</p>
  <p style="font-size:31px;color:#C9BDE0;margin-top:14px">Who really needs it · drlochab.com</p></div>
 {foot(pad=72, light=True)}</div>"""

def st_buffet_hi():
    rows = [("#0D7466", "✓", "भाप निकलता गरम खाना"), ("#0D7466", "✓", "बोतलबंद या उबला पानी"),
            ("#B0362B", "✗", "कटे फल, खुली चटनी, गोलगप्पे का पानी")]
    rr = "".join(f'<div class="mk2" style="font-size:46px;font-weight:600;display:flex;gap:22px;align-items:center"><span style="color:{c};font-size:60px;width:50px">{m}</span>{t}</div>' for c, m, t in rows)
    return f"""<div class="s hi" style="width:1080px;height:1920px;padding:120px 60px;background:#FFE9A8;color:#2A1F1C">
 <div class="kick" style="font-size:36px;color:#B33A5B">शादियों का आख़िरी मुहूर्त · 12 दिसंबर</div>
 <h1 style="font-size:96px;margin-top:12px">शादी का बुफ़े:<br><span style="color:#B33A5B">गरम खाएँ, ताज़ा खाएँ</span></h1>
 <div style="position:absolute;left:60px;top:560px">{buffet(960)}</div>
 <div style="position:absolute;left:60px;right:60px;top:1240px;display:grid;gap:16px">{rr}
  <p class="mk2" style="font-size:36px;line-height:1.35;margin-top:10px;color:#5C4B45">टाइफ़ाइड और पीलिया (हेपेटाइटिस A, E) गंदे पानी और खाने से फैलते हैं।</p></div>
 <p class="mk2" style="position:absolute;left:60px;right:60px;bottom:160px;font-size:32px;color:#5C4B45">उल्टी-दस्त में पानी न रुके या बेहोशी लगे: 112 · पूरी गाइड drlochab.com/hi पर</p>
 {foot(pad=60, hi=True)}</div>"""

def render(fn, w, h, path, b):
    pg = b.new_page(viewport={"width": w, "height": h})
    tmp = f"{OUT}/tmp.html"
    open(tmp, "w").write(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}{EXTRA_CSS}</style></head><body>{fn()}</body></html>")
    pg.goto(f"file://{tmp}"); pg.wait_for_timeout(500); pg.screenshot(path=path); pg.close()

# ---------------- text ----------------
WA_EN = f"""Pain on the left side of your belly?

Most of the time it is gas, constipation or IBS, especially low down on the left. Upper left pain is usually the stomach, and less often the pancreas, spleen or a kidney stone.

See a doctor the same day if the pain is severe or lasts more than a few hours, or comes with fever, vomiting, blood in the stool or black stools. A change in bowel habit for 3 to 4 weeks, or weight loss, also needs a check-up.

What lies on the left, what helps at home, which tests are used, and the warning signs:
👉 https://{ANS}/

Hindi: https://{ANS_HI}/

Fainting, or chest pain with sweating or breathlessness, is an emergency: call 112.
– Dr. Kshitij Lochab, Gastroenterologist, Gurugram (drlochab.com)
(You are receiving this because you agreed to get health tips. Reply STOP to opt out.)"""

WA_HI = f"""पेट के बाईं तरफ़ दर्द?

ज़्यादातर यह गैस, क़ब्ज़ या IBS से होता है, ख़ासकर नीचे बाईं ओर। ऊपर बाईं ओर का दर्द आमतौर पर पेट (आमाशय) से होता है, और कभी-कभी पैंक्रियास, तिल्ली या किडनी की पथरी से।

अगर दर्द तेज़ हो या कुछ घंटों से ज़्यादा रहे, या साथ में बुखार, उल्टी, मल में ख़ून या काला मल हो, तो उसी दिन डॉक्टर को दिखाएँ। 3 से 4 हफ़्ते से पेट साफ़ होने की आदत बदली हो या वज़न घट रहा हो, तो भी जाँच ज़रूरी है।

बाईं तरफ़ क्या होता है, घर पर क्या करें, कौन-सी जाँचें, और ख़तरे के संकेत:
👉 https://{ANS_HI}/

बेहोशी, या पसीने या साँस फूलने के साथ सीने में दर्द इमरजेंसी है: 112 पर कॉल करें।
– डॉ. क्षितिज लोचब, गैस्ट्रोएंटेरोलॉजिस्ट, गुरुग्राम (drlochab.com/hi)
(आपने हेल्थ टिप्स पाने की सहमति दी है, इसलिए यह संदेश मिला। बंद करने के लिए STOP लिखें।)"""

if __name__ == "__main__":
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch()
        render(st_left_pain, 1080, 1920, f"{OUT}/wa-status-1-left-side-pain.png", b)
        render(st_glp1, 1080, 1920, f"{OUT}/wa-status-2-weight-loss-injection.png", b)
        render(st_buffet_hi, 1080, 1920, f"{OUT}/wa-status-3-wedding-buffet-hi.png", b)
        b.close()
    if os.path.exists(f"{OUT}/tmp.html"): os.remove(f"{OUT}/tmp.html")
    for f in os.listdir(OUT):
        if f.endswith(".png"):
            Image.open(f"{OUT}/{f}").convert("RGB").save(f"{OUT}/{f[:-4]}.jpg", quality=92)
            os.remove(f"{OUT}/{f}")
    for name, txt in [("whatsapp-broadcast-en.txt", WA_EN), ("whatsapp-broadcast-hi.txt", WA_HI)]:
        open(f"{OUT}/{name}", "w").write(txt)
    print("done", sorted(os.listdir(OUT)))
