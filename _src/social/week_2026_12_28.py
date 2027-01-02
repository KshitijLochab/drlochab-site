"""WhatsApp content for the week of 28 Dec 2026 to 3 Jan 2027 (New Year's Eve Thu 31 Dec, New Year's Day Fri 1 Jan; Kharmas, winter).
Instagram and Google posts are made by their own tasks (Buffer), so this script makes only WhatsApp:
3 Status images (1080x1920), each in a visual style not used on WhatsApp in the last 4 weeks, and the broadcast text (EN + HI).
 1 Mon 28 Dec  Mouth ulcers (chhale) keep coming back? (new answer page)     cinematic glass 3D: glowing glass mouth, light path to a glass gut, gold capsules
 2 Wed 30 Dec  Burping, then hiccups? The stomach filled too fast            clean labelled diagram: side view of food pipe, stomach air bubble and diaphragm
 3 Fri  1 Jan  नया साल: पेट के लिए 3 छोटे संकल्प (HI)                          comic strip, 2x2 grid with a stomach mascot (not the 3-panel germ strip of 3 Dec)
Last 4 weeks on WhatsApp: infographic, split screen, flat vector (7 Dec); isometric 3D, thali flat-lay, photo-led (14 Dec);
3D clay world, bold typographic card, paper-cut collage (21 Dec). Comic strip and whiteboard were last used on 3 and 5 Dec, labelled diagram on 30 Nov.
Original drawings only. No doses, no brand names. Every image: logo, name and drlochab.com.
Run: python3 _src/social/week_2026_12_28.py  -> _src/out/week-2026-12-28/"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
from week_2026_10_12 import CSS, foot, SRC
from playwright.sync_api import sync_playwright

OUT = os.path.join(SRC, "out", "week-2026-12-28"); os.makedirs(OUT, exist_ok=True)
MOUTH = "drlochab.com/answers/mouth-ulcers-stomach-problem"
MOUTH_HI = "drlochab.com/hi/answers/mouth-ulcers-stomach-problem"
BURP = "drlochab.com/answers/burping-and-hiccups"
GUT_HI = "drlochab.com/hi/diet-charts/gut-healthy-diet"
MK = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'

EXTRA_CSS = """
.step{display:grid;grid-template-columns:84px 1fr;gap:24px;align-items:center}
.num{width:84px;height:84px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:"YS";font-size:34px}
.lbl{font-size:27px;line-height:1.25}
"""

# ---------------- 1. cinematic glass 3D: mouth ulcers ----------------
def glass_scene(w=1000):
    """Glass lips and tongue with a glowing ulcer, a beam of light down to a glass gut coil holding three gold capsules (viewBox 0 0 1000 900)."""
    caps = ""
    for x, y, r, t in [(360, 700, -24, "Iron"), (500, 740, 8, "B12"), (640, 700, 26, "Folate")]:
        caps += (f'<g transform="translate({x} {y}) rotate({r})" filter="url(#glow)">'
                 f'<rect x="-62" y="-28" width="124" height="56" rx="28" fill="url(#gold)"/>'
                 f'<rect x="-62" y="-28" width="62" height="56" rx="28" fill="#FFF3C4" opacity=".55"/>'
                 f'<ellipse cx="-20" cy="-14" rx="30" ry="6" fill="#fff" opacity=".7"/></g>'
                 f'<text x="{x}" y="{y + 82}" text-anchor="middle" font-family="FT" font-weight="600" font-size="30" fill="#FFE6A3">{t}</text>')
    return f"""<svg viewBox="0 0 1000 900" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<defs>
 <linearGradient id="glassA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BDF3FF" stop-opacity=".55"/><stop offset="1" stop-color="#3C8FB8" stop-opacity=".18"/></linearGradient>
 <linearGradient id="glassB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFC7D6" stop-opacity=".55"/><stop offset="1" stop-color="#B8476A" stop-opacity=".25"/></linearGradient>
 <radialGradient id="hot" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#FFF1D6"/><stop offset=".35" stop-color="#FF8A5B"/><stop offset="1" stop-color="#FF3D3D" stop-opacity="0"/></radialGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE7A0"/><stop offset=".5" stop-color="#F3B84A"/><stop offset="1" stop-color="#C9851F"/></linearGradient>
 <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF9E7A" stop-opacity=".9"/><stop offset="1" stop-color="#FFD36B" stop-opacity=".9"/></linearGradient>
 <filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="bloom" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="26"/></filter>
</defs>
<!-- depth fog -->
<ellipse cx="500" cy="260" rx="430" ry="190" fill="#2C6E9B" opacity=".25" filter="url(#bloom)"/>
<ellipse cx="500" cy="720" rx="420" ry="160" fill="#C9851F" opacity=".18" filter="url(#bloom)"/>
<!-- glass mouth: upper and lower lip, teeth, tongue -->
<g filter="url(#glow)">
 <path d="M190 250 C260 150 380 140 500 190 C620 140 740 150 810 250 C700 236 600 244 500 262 C400 244 300 236 190 250 Z" fill="url(#glassB)" stroke="#FFC7D6" stroke-width="4"/>
 <path d="M190 262 C300 430 700 430 810 262 C700 300 600 312 500 312 C400 312 300 300 190 262 Z" fill="url(#glassB)" stroke="#FFC7D6" stroke-width="4"/>
 <path d="M270 262 L730 262 L716 290 L284 290 Z" fill="url(#glassA)" stroke="#BDF3FF" stroke-width="3"/>
 {"".join(f'<line x1="{x}" y1="262" x2="{x}" y2="290" stroke="#BDF3FF" stroke-width="2" opacity=".7"/>' for x in range(330, 700, 46))}
 <path d="M330 300 C380 380 620 380 670 300 C600 318 400 318 330 300 Z" fill="#FF8FA8" opacity=".35" stroke="#FFC7D6" stroke-width="3"/>
</g>
<path d="M240 232 C320 180 400 178 470 206" stroke="#fff" stroke-width="6" opacity=".55" {MK}/>
<!-- the ulcer, glowing on the inner lower lip -->
<circle cx="600" cy="352" r="70" fill="url(#hot)" filter="url(#bloom)"/>
<circle cx="600" cy="352" r="20" fill="#FFF6E0" stroke="#FF5A4A" stroke-width="8"/>
<!-- light path down to the gut -->
<path d="M600 380 C600 470 470 470 500 560" stroke="url(#beam)" stroke-width="7" stroke-dasharray="2 18" {MK} filter="url(#glow)"/>
<!-- glass gut coil -->
<g filter="url(#glow)" opacity=".95">
 <path d="M270 600 C270 560 330 560 360 590 C400 630 460 560 500 590 C540 620 600 560 640 590 C680 620 730 560 730 610 C730 660 690 660 660 650"
   stroke="#BDF3FF" stroke-width="40" opacity=".35" {MK}/>
 <path d="M270 600 C270 560 330 560 360 590 C400 630 460 560 500 590 C540 620 600 560 640 590 C680 620 730 560 730 610 C730 660 690 660 660 650"
   stroke="#BDF3FF" stroke-width="5" {MK}/>
</g>
{caps}
</svg>"""

def st_mouth():
    steps = [("#FF8A5B", "1–2<br>wks", "One ulcer", "Usually heals on its own. Soft, cool food; skip spicy and sour."),
             ("#F3B84A", "Again?", "Keeps coming back", "Ask for a blood test: iron, B12, folate. Celiac and Crohn's can start in the mouth."),
             ("#FF5A6E", "3<br>wks", "Not healed", "See a doctor or dentist, especially if you use tobacco or gutka.")]
    ll = "".join(f'<div class="step"><div class="num" style="background:{c};color:#16112E;font-family:FT;font-weight:600;font-size:{24 if "<br>" in n else 22}px;line-height:1">{n}</div>'
                 f'<div><b style="font-size:40px;display:block;color:#fff">{t}</b><span style="font-size:29px;color:#C9D3F2;line-height:1.3">{s}</span></div></div>' for c, n, t, s in steps)
    return f"""<div class="s" style="width:1080px;height:1920px;padding:110px 72px;background:radial-gradient(90% 60% at 50% 38%,#1B2A5E 0%,#0E1533 60%,#070A1C 100%);color:#fff">
 <div class="kick" style="font-size:30px;color:#FF9E7A">Munh ke chhale</div>
 <h1 style="font-size:100px;line-height:1.0;margin-top:16px">Chhale again?<br><span style="color:#FFD36B">It's not<br>'pet ki garmi'.</span></h1>
 <div style="position:absolute;left:90px;top:450px">{glass_scene(900)}</div>
 <div style="position:absolute;left:72px;right:72px;top:1300px;display:grid;gap:26px">{ll}</div>
 <div style="position:absolute;left:72px;right:72px;top:1700px;font-size:25px;line-height:1.35;color:#C9D3F2">Lips or tongue swelling with trouble breathing: call 112. &nbsp;More: <b style="color:#fff">{MOUTH}</b></div>
 {foot(pad=72, light=True)}</div>"""

# ---------------- 2. clean labelled diagram: burping and hiccups ----------------
def burp_diagram(w=960):
    """Side view: food pipe into the stomach, an air bubble at the top of the stomach, the diaphragm dome above it, leader lines to labels (viewBox 0 0 960 860)."""
    return f"""<svg viewBox="0 0 960 860" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="st" cx="40%" cy="40%" r="70%"><stop offset="0" stop-color="#FFD2C8"/><stop offset="1" stop-color="#E98A78"/></radialGradient></defs>
<!-- body outline (side view) -->
<path d="M300 40 C300 120 280 160 250 230 C200 360 200 560 250 700 " stroke="#B9CFCA" stroke-width="6" {MK}/>
<path d="M560 40 C560 120 600 170 640 230 C700 330 720 520 690 680 " stroke="#B9CFCA" stroke-width="6" {MK}/>
<!-- diaphragm dome -->
<path d="M220 330 C300 220 560 210 690 320" stroke="#0B6A5E" stroke-width="14" {MK}/>
<path d="M220 330 C300 220 560 210 690 320" stroke="#7FD1C1" stroke-width="4" stroke-dasharray="10 14" {MK}/>
<!-- food pipe -->
<path d="M430 40 C430 160 436 260 448 340" stroke="#E98A78" stroke-width="34" {MK}/>
<path d="M430 40 C430 160 436 260 448 340" stroke="#FFD2C8" stroke-width="12" {MK}/>
<!-- stomach -->
<path d="M448 330 C470 300 560 300 590 350 C640 430 630 560 560 610 C500 650 400 640 370 590 C350 556 380 520 420 500 C450 486 450 420 440 380 Z" fill="url(#st)" stroke="#C25A47" stroke-width="6"/>
<!-- air bubble at the top of the stomach -->
<path d="M462 352 C490 322 560 322 580 362 C560 384 490 386 462 352 Z" fill="#FFFFFF" stroke="#6DB4EA" stroke-width="5"/>
{"".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#6DB4EA" stroke-width="4"/>' for x, y, r in [(500, 410, 14), (540, 440, 10), (470, 450, 8), (520, 480, 7)])}
<!-- burp arrow up the food pipe -->
<path d="M400 300 C390 220 392 150 396 80" stroke="#3F84BE" stroke-width="8" {MK}/><path d="M380 104 L396 76 L414 102" stroke="#3F84BE" stroke-width="8" {MK}/>
<!-- jolt marks at the diaphragm -->
<path d="M650 250 l26 -18 l-6 26 l28 -14" stroke="#C9851F" stroke-width="7" {MK}/>
<path d="M240 250 l-26 -18 l6 26 l-28 -14" stroke="#C9851F" stroke-width="7" {MK}/>
<!-- leader lines -->
<path d="M396 120 L318 120" stroke="#12302C" stroke-width="3"/><circle cx="396" cy="120" r="6" fill="#12302C"/>
<path d="M560 350 L766 430" stroke="#12302C" stroke-width="3"/><circle cx="560" cy="350" r="6" fill="#12302C"/>
<path d="M670 300 L766 210" stroke="#12302C" stroke-width="3"/><circle cx="670" cy="300" r="6" fill="#12302C"/>
<path d="M560 600 L766 690" stroke="#12302C" stroke-width="3"/><circle cx="560" cy="600" r="6" fill="#12302C"/>
</svg>"""

def st_burp():
    lab = lambda top, left, w, t, s, col: (f'<div class="lbl" style="position:absolute;top:{top}px;left:{left}px;width:{w}px">'
                                           f'<b style="color:{col};font-size:31px;display:block">{t}</b><span style="color:#4A615D">{s}</span></div>')
    tips = [("20 min", "Give every meal 20 minutes; chew with your mouth closed"),
            ("No fizz", "Skip cold drinks, soda and chewing gum"),
            ("Small", "Smaller plates; a short walk, not a nap, after meals")]
    tt = "".join(f'<div class="step" style="grid-template-columns:150px 1fr"><div style="background:#0B6A5E;color:#fff;border-radius:18px;padding:14px 0;text-align:center;font-weight:600;font-size:30px">{a}</div>'
                 f'<div style="font-size:31px;line-height:1.3;color:#12302C">{b}</div></div>' for a, b in tips)
    return f"""<div class="s" style="width:1080px;height:1920px;padding:110px 72px;background:#F3F7F6;color:#12302C">
 <div style="position:absolute;inset:0;background-image:linear-gradient(#E1ECE9 1px,transparent 1px),linear-gradient(90deg,#E1ECE9 1px,transparent 1px);background-size:54px 54px;opacity:.7"></div>
 <div style="position:relative">
  <div class="kick" style="font-size:30px;color:#0D7466">Dakaar aur hichki</div>
  <h1 style="font-size:92px;margin-top:14px">Burp, then hiccups?<br><span style="color:#C25A47">The stomach filled<br>too fast.</span></h1>
 </div>
 <div style="position:absolute;left:60px;top:540px">{burp_diagram(960)}</div>
 {lab(612, 72, 240, "Burp", "air swallowed with food comes back up", "#3F84BE")}
 {lab(700, 836, 210, "Diaphragm", "a stretched stomach can jolt it: hic!", "#C9851F")}
 {lab(928, 836, 210, "Air bubble", "fizz and fast eating add air", "#3F84BE")}
 {lab(1188, 836, 210, "Full stomach", "big, spicy or late meals", "#C25A47")}
 <div style="position:absolute;left:72px;right:72px;top:1325px;display:grid;gap:20px">{tt}</div>
 <div style="position:absolute;left:72px;right:72px;top:1595px;background:#FFFFFF;border:3px solid #D3E0DC;border-radius:22px;padding:20px 26px;font-size:27px;line-height:1.35">
  <b style="color:#B0362B">See a doctor</b> if hiccups last over 48 hours, or come with weight loss, vomiting or trouble swallowing.</div>
 <div style="position:absolute;left:72px;top:1742px;font-size:25px;color:#4A615D">More: <b style="color:#0B6A5E">{BURP}</b></div>
 {foot(pad=72)}</div>"""

# ---------------- 3. comic strip (2x2): New Year resolutions for the gut (Hindi) ----------------
def mascot(x, y, s=1, mood="happy"):
    """A round stomach mascot with arms, at (x, y), scale s."""
    mouth = '<path d="M-22 18 q22 20 44 0" stroke="#5A1E14" stroke-width="6" fill="none" stroke-linecap="round"/>' if mood == "happy" else \
            '<path d="M-18 26 q18 -12 36 0" stroke="#5A1E14" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-10 -96 C-10 -120 20 -120 20 -96 L20 -70" stroke="#E98A78" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<path d="M-70 -40 C-80 -90 -10 -96 30 -80 C90 -60 96 30 50 66 C10 96 -60 84 -76 40 C-86 10 -64 -10 -70 -40 Z" fill="#F4A898" stroke="#5A1E14" stroke-width="6"/>'
            f'<circle cx="-22" cy="-14" r="8" fill="#5A1E14"/><circle cx="22" cy="-14" r="8" fill="#5A1E14"/>'
            f'<circle cx="-40" cy="12" r="10" fill="#E9767F" opacity=".6"/><circle cx="44" cy="12" r="10" fill="#E9767F" opacity=".6"/>{mouth}'
            f'<path d="M-76 10 L-116 -26" stroke="#5A1E14" stroke-width="7" stroke-linecap="round"/><path d="M80 10 L120 -24" stroke="#5A1E14" stroke-width="7" stroke-linecap="round"/></g>')

def panel(art, cap, num, bg):
    return (f'<div style="position:relative;background:{bg};border:6px solid #1E1A3A;border-radius:18px;overflow:hidden;box-shadow:8px 8px 0 #1E1A3A">'
            f'<div style="position:absolute;top:14px;left:16px;width:56px;height:56px;border-radius:50%;background:#1E1A3A;color:#FFE27A;font-family:YS;font-size:32px;display:flex;align-items:center;justify-content:center">{num}</div>'
            f'<svg viewBox="0 0 440 360" style="width:100%;height:410px;display:block" xmlns="http://www.w3.org/2000/svg">{art}</svg>'
            f'<div style="padding:4px 22px 24px;font-size:36px;line-height:1.3;color:#1E1A3A;font-weight:600">{cap}</div></div>')

def bubble(x, y, w, h, text, size=34):
    return (f'<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="#fff" stroke="#1E1A3A" stroke-width="5"/>'
            f'<path d="M{x+40} {y+h-2} l-14 30 l40 -30" fill="#fff" stroke="#1E1A3A" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x+30} {y+h-3} h44" stroke="#fff" stroke-width="7"/>'
            f'<text x="{x+w/2}" y="{y+h/2+size*0.36}" text-anchor="middle" font-family="MK" font-weight="600" font-size="{size}" fill="#1E1A3A">{text}</text></g>')

def st_newyear_hi():
    # 1: thali, half vegetables and salad
    p1 = (f'<circle cx="270" cy="230" r="110" fill="#fff" stroke="#1E1A3A" stroke-width="6"/>'
          f'<path d="M270 230 L270 120 A110 110 0 0 0 270 340 Z" fill="#7BC27A" stroke="#1E1A3A" stroke-width="5"/>'
          f'<path d="M270 230 L380 230 A110 110 0 0 0 270 120 Z" fill="#F3C25A" stroke="#1E1A3A" stroke-width="5"/>'
          f'<path d="M270 230 L270 340 A110 110 0 0 0 380 230 Z" fill="#E9A36B" stroke="#1E1A3A" stroke-width="5"/>'
          + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#E35B3C"/>' for x, y in [(215, 190), (230, 270), (205, 240)])
          + mascot(100, 250, .62) + bubble(150, 30, 250, 70, "आधी थाली हरी!", 32))
    # 2: walking mascot with a clock
    p2 = (mascot(170, 230, .72)
          + '<path d="M140 300 l-30 50 M200 300 l34 46" stroke="#5A1E14" stroke-width="8" stroke-linecap="round"/>'
          + '<path d="M60 340 h330" stroke="#1E1A3A" stroke-width="4" stroke-dasharray="14 12"/>'
          + '<circle cx="340" cy="170" r="66" fill="#fff" stroke="#1E1A3A" stroke-width="6"/>'
          + '<path d="M340 170 L340 124 M340 170 L374 186" stroke="#1E1A3A" stroke-width="7" stroke-linecap="round"/>'
          + '<path d="M340 104 A66 66 0 0 1 397 137 L340 170 Z" fill="#7BC27A" opacity=".7"/>'
          + '<text x="340" y="268" text-anchor="middle" font-family="FT" font-weight="600" font-size="34" fill="#1E1A3A">10 min</text>')
    # 3: a "liver tonic" bottle crossed out, mascot shaking its head
    p3 = (mascot(330, 240, .66, mood="no")
          + '<rect x="90" y="140" width="110" height="170" rx="20" fill="#C9B3F2" stroke="#1E1A3A" stroke-width="6"/>'
          + '<rect x="115" y="110" width="60" height="36" rx="8" fill="#1E1A3A"/>'
          + '<rect x="104" y="190" width="82" height="60" rx="8" fill="#fff" stroke="#1E1A3A" stroke-width="4"/>'
          + '<text x="145" y="230" text-anchor="middle" font-family="MK" font-weight="600" font-size="24" fill="#1E1A3A">टॉनिक</text>'
          + '<path d="M60 110 L230 330 M230 110 L60 330" stroke="#D2342A" stroke-width="14" stroke-linecap="round"/>'
          + bubble(250, 40, 170, 70, "पहले पूछें", 30))
    # 4: 2027 calendar with ticks
    ticks = "".join(f'<path d="M{x-12} {y} l9 10 l18 -20" stroke="#0B6A5E" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                    for x, y in [(118, 214), (178, 214), (238, 214), (298, 214), (118, 264), (178, 264), (238, 264)])
    p4 = ('<rect x="70" y="90" width="300" height="240" rx="18" fill="#fff" stroke="#1E1A3A" stroke-width="6"/>'
          '<rect x="70" y="90" width="300" height="70" rx="18" fill="#D2342A" stroke="#1E1A3A" stroke-width="6"/>'
          '<text x="220" y="140" text-anchor="middle" font-family="YS" font-size="42" fill="#fff">2027</text>'
          + "".join(f'<rect x="{x-26}" y="{y-22}" width="44" height="40" rx="6" fill="#F3F7F6" stroke="#D3E0DC" stroke-width="2"/>' for y in (214, 264, 310) for x in (118, 178, 238, 298) if not (y == 310 and x > 178))
          + ticks + mascot(390, 300, .42))
    grid = "".join([panel(p1, "हर खाने में आधी थाली सब्ज़ी, सलाद और फल", "1", "#FFF4D6"),
                    panel(p2, "खाने के बाद 10 मिनट टहलें, लेटें नहीं", "2", "#DDF2E9"),
                    panel(p3, "बिना डॉक्टर की सलाह कोई 'लिवर टॉनिक' या सप्लीमेंट नहीं", "3", "#EDE4FF"),
                    panel(p4, "रोज़ एक टिक: छोटी आदत, बड़ा फ़र्क़", "✓", "#FFE3DE")])
    return f"""<div class="s hi" style="width:1080px;height:1920px;padding:100px 64px;background:#FFE27A;color:#1E1A3A">
 <div style="position:absolute;inset:0;background-image:radial-gradient(#F3C83E 3px,transparent 3px);background-size:30px 30px;opacity:.6"></div>
 <div style="position:relative">
  <div class="kick" style="font-size:32px;color:#B5262A">नया साल 2027 मुबारक</div>
  <h1 style="font-size:92px;margin-top:6px">पेट के लिए<br><span style="color:#B5262A">3 छोटे संकल्प</span></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:40px">{grid}</div>
  <div style="margin-top:36px;background:#fff;border:5px solid #1E1A3A;border-radius:18px;padding:18px 24px;font-size:28px;line-height:1.4">
   पेट के लिए अच्छे खाने का पूरा चार्ट, मुफ़्त:<br><b style="color:#0B6A5E">{GUT_HI}</b></div>
 </div>
 <div style="position:absolute;left:0;right:0;bottom:-16px;background:#FFE27A">{foot(pad=64, hi=True)}</div></div>"""

def render(fn, w, h, path, b):
    pg = b.new_page(viewport={"width": w, "height": h})
    tmp = f"{OUT}/tmp.html"
    open(tmp, "w").write(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}{EXTRA_CSS}</style></head><body>{fn()}</body></html>")
    pg.goto(f"file://{tmp}"); pg.wait_for_timeout(800); pg.screenshot(path=path); pg.close()

# ---------------- broadcast text ----------------
WA_EN = f"""Do mouth ulcers (chhale) keep coming back?

Many of us blame 'pet ki garmi' or constipation, but there is no good evidence for that. Most ulcers come from a bite, a sharp tooth, stress or poor sleep, and heal on their own in one to two weeks.

Ulcers that keep returning are different: they can be the first sign of low iron, vitamin B12 or folate, or of celiac disease or Crohn's disease. A simple blood test is a better next step than a home remedy.

Any ulcer that has not healed in 3 weeks should be checked by a doctor or dentist, especially if you use tobacco, gutka or paan.

Common causes, what helps an ulcer heal, and when to see a doctor:
👉 https://{MOUTH}/

Hindi: https://{MOUTH_HI}/

Sudden swelling of the lips, tongue or throat with trouble breathing is an emergency: call 112.
– Dr. Kshitij Lochab, Gastroenterologist, Gurugram (drlochab.com)
(You are receiving this because you agreed to get health tips. Reply STOP to opt out.)"""

WA_HI = f"""क्या मुँह में छाले बार-बार होते हैं?

हम में से बहुत लोग इसे 'पेट की गर्मी' या क़ब्ज़ से जोड़ते हैं, लेकिन इसका कोई पक्का सबूत नहीं है। ज़्यादातर छाले गाल कटने, नुकीले दाँत, तनाव या नींद की कमी से होते हैं, और एक-दो हफ़्ते में अपने आप भर जाते हैं।

बार-बार लौटने वाले छाले अलग बात है: ये आयरन, विटामिन B12 या फ़ोलेट की कमी, या सीलिएक बीमारी या क्रोहन डिज़ीज़ का पहला संकेत हो सकते हैं। घरेलू नुस्ख़े से बेहतर अगला क़दम एक आसान ख़ून की जाँच है।

जो छाला 3 हफ़्ते में न भरे, उसे डॉक्टर या डेंटिस्ट को ज़रूर दिखाएँ, ख़ासकर अगर आप तंबाकू, गुटखा या पान लेते हैं।

आम वजहें, छाला जल्दी कैसे भरे, और कब डॉक्टर को दिखाएँ:
👉 https://{MOUTH_HI}/

होंठ, जीभ या गले में अचानक सूजन के साथ साँस लेने में दिक्कत इमरजेंसी है: 112 पर कॉल करें।
– डॉ. क्षितिज लोचब, गैस्ट्रोएंटेरोलॉजिस्ट, गुरुग्राम (drlochab.com/hi)
(आपने हेल्थ टिप्स पाने की सहमति दी है, इसलिए यह संदेश मिला। बंद करने के लिए STOP लिखें।)"""

if __name__ == "__main__":
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch()
        render(st_mouth, 1080, 1920, f"{OUT}/wa-status-1-mouth-ulcers.png", b)
        render(st_burp, 1080, 1920, f"{OUT}/wa-status-2-burping-hiccups.png", b)
        render(st_newyear_hi, 1080, 1920, f"{OUT}/wa-status-3-new-year-hi.png", b)
        b.close()
    if os.path.exists(f"{OUT}/tmp.html"): os.remove(f"{OUT}/tmp.html")
    for f in os.listdir(OUT):
        if f.endswith(".png"):
            Image.open(f"{OUT}/{f}").convert("RGB").save(f"{OUT}/{f[:-4]}.jpg", quality=92)
            os.remove(f"{OUT}/{f}")
    for name, txt in [("whatsapp-broadcast-en.txt", WA_EN), ("whatsapp-broadcast-hi.txt", WA_HI)]:
        open(f"{OUT}/{name}", "w").write(txt)
    print("done", sorted(os.listdir(OUT)))
