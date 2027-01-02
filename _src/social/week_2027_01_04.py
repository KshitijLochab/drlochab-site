"""WhatsApp content for the week of 4 to 10 Jan 2027 (cold wave and fog; Kharmas until 14 Jan; no major festival this week:
Saphala Ekadashi was Sun 3 Jan, Pausha Amavasya Thu 7 Jan; Lohri Thu 14 Jan and Makar Sankranti Fri 15 Jan fall next week).
Instagram and Google posts are made by their own tasks (Buffer), so this script makes only WhatsApp:
3 Status images (1080x1920), each in a visual style not used on WhatsApp in the last 4 weeks, and the broadcast text (EN + HI).
 1 Mon  4 Jan  Bad breath? Usually the mouth, not the stomach (new answer page)   cinematic journey inside the body: a vertical
               trip from a glowing mouth down a dark food pipe to a closed valve gate above a dim stomach
 2 Wed  6 Jan  ठंड में बवासीर-फ़िशर भड़के? (HI, cold wave)                        hand-drawn whiteboard sketch: marker doodles on a
               dotted board (shivering figure in a razai, empty glass, hard stool stones, sitz tub)
 3 Fri  8 Jan  Worms in children: a parent's worry (pet mein kide)               infographic with icons and numbers: a bright icon
               grid of 4 habits, 4 signs and a "who treats" card
Last 4 weeks on WhatsApp: isometric 3D, thali flat-lay, photo-led (14 Dec); 3D clay world, bold typographic card, paper-cut
collage (21 Dec); cinematic glass 3D, labelled diagram, comic strip (28 Dec). Whiteboard was last used on 5 Dec (HI smog walk),
the icon infographic on 7 Dec (left side pain).
Original drawings only. No doses, no brand names. Every image: logo, name and drlochab.com.
Run: python3 _src/social/week_2027_01_04.py  -> _src/out/week-2027-01-04/"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
from week_2026_10_12 import CSS, foot, SRC
from playwright.sync_api import sync_playwright

OUT = os.path.join(SRC, "out", "week-2027-01-04"); os.makedirs(OUT, exist_ok=True)
BREATH = "drlochab.com/answers/bad-breath-stomach-problem"
BREATH_HI = "drlochab.com/hi/answers/bad-breath-stomach-problem"
PILES_HI = "drlochab.com/hi/answers/piles-fissure-fistula"
WORMS = "drlochab.com/answers/worms-in-stomach"
MK = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'

EXTRA_CSS = """
.hand{font-family:"MK","FT",sans-serif;font-weight:600}
"""

# ---------------- 1. cinematic journey inside the body: bad breath ----------------
def journey(w=1000):
    """Vertical trip (viewBox 0 0 1000 1180): open mouth lit from inside, bacteria on the back of the tongue, a beam of light
    travelling down a dark food pipe, a closed valve gate with a lock-like band, and a dim stomach below."""
    bugs = ""
    for x, y, r, c in [(420, 300, 17, "#9BF0C8"), (470, 318, 13, "#7FE3FF"), (525, 304, 18, "#9BF0C8"), (580, 322, 12, "#FFE27A"),
                       (630, 300, 15, "#7FE3FF"), (450, 340, 11, "#FFE27A"), (560, 345, 14, "#9BF0C8"), (610, 340, 10, "#FFE27A"),
                       (500, 352, 10, "#7FE3FF")]:
        bugs += (f'<g filter="url(#glow)"><circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".9"/>'
                 f'<circle cx="{x - r*0.35}" cy="{y - r*0.2}" r="{r*0.22}" fill="#0A1230"/><circle cx="{x + r*0.35}" cy="{y - r*0.2}" r="{r*0.22}" fill="#0A1230"/></g>')
    stink = "".join(f'<path d="M{x} 250 c-18 -30 18 -50 0 -80 c-18 -30 18 -50 0 -80" stroke="#9BF0C8" stroke-width="6" opacity=".55" {MK}/>'
                    for x in (430, 520, 610))
    rings = "".join(f'<ellipse cx="500" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#3B5BA8" stroke-width="3" opacity="{op}"/>'
                    for y, rx, ry, op in [(520, 96, 20, .55), (590, 88, 18, .45), (660, 82, 17, .38), (730, 78, 16, .3), (800, 76, 15, .25)])
    return f"""<svg viewBox="0 0 1000 1180" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<defs>
 <radialGradient id="mouthLight" cx="50%" cy="45%" r="55%"><stop offset="0" stop-color="#FF9FB2"/><stop offset=".55" stop-color="#C2456A"/><stop offset="1" stop-color="#4A1030"/></radialGradient>
 <linearGradient id="tongue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB8C6"/><stop offset="1" stop-color="#E0708C"/></linearGradient>
 <linearGradient id="pipe" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0B1433"/><stop offset=".5" stop-color="#1D2E66"/><stop offset="1" stop-color="#0B1433"/></linearGradient>
 <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9BF0C8" stop-opacity=".9"/><stop offset="1" stop-color="#9BF0C8" stop-opacity="0"/></linearGradient>
 <radialGradient id="stom" cx="45%" cy="40%" r="70%"><stop offset="0" stop-color="#5A4A86"/><stop offset="1" stop-color="#231A45"/></radialGradient>
 <filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="bloom" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="30"/></filter>
</defs>
<!-- depth fog -->
<ellipse cx="500" cy="330" rx="420" ry="230" fill="#C2456A" opacity=".35" filter="url(#bloom)"/>
<ellipse cx="500" cy="1000" rx="330" ry="150" fill="#5A4A86" opacity=".3" filter="url(#bloom)"/>
<!-- open mouth: lips, teeth, tongue -->
<path d="M180 330 C220 170 360 120 500 150 C640 120 780 170 820 330 C780 470 640 520 500 520 C360 520 220 470 180 330 Z" fill="url(#mouthLight)"/>
<path d="M180 330 C220 170 360 120 500 150 C640 120 780 170 820 330" stroke="#FF8FA8" stroke-width="26" {MK}/>
<path d="M180 330 C220 470 360 520 500 520 C640 520 780 470 820 330" stroke="#FF8FA8" stroke-width="26" {MK}/>
{"".join(f'<rect x="{x}" y="176" width="52" height="58" rx="14" fill="#FFF8F0" stroke="#F3D9CF" stroke-width="3"/>' for x in range(334, 640, 56))}
<path d="M300 400 C330 300 670 300 700 400 C680 470 320 470 300 400 Z" fill="url(#tongue)" stroke="#FFC7D6" stroke-width="4"/>
<path d="M360 330 C420 300 580 300 640 330 C610 360 390 360 360 330 Z" fill="#F4F1DE" opacity=".8"/>
{bugs}
{stink}
<!-- beam down the food pipe -->
<rect x="420" y="470" width="160" height="420" rx="70" fill="url(#pipe)" stroke="#3B5BA8" stroke-width="4"/>
{rings}
<rect x="488" y="470" width="24" height="400" rx="12" fill="url(#beam)" filter="url(#glow)"/>
<!-- valve gate, closed -->
<g filter="url(#glow)">
 <rect x="392" y="868" width="216" height="40" rx="20" fill="#FFD36B" stroke="#FFF1C4" stroke-width="4"/>
 <circle cx="500" cy="888" r="30" fill="#0A1230" stroke="#FFD36B" stroke-width="7"/>
 <path d="M486 888 h28 M500 874 v28" stroke="#FFD36B" stroke-width="7" stroke-linecap="round" transform="rotate(45 500 888)"/>
</g>
<!-- dim stomach -->
<path d="M470 910 C470 930 520 930 560 950 C680 1000 700 1110 610 1150 C520 1190 370 1160 350 1080 C336 1020 380 990 430 960 C460 944 470 930 470 910 Z" fill="url(#stom)" stroke="#6F63A6" stroke-width="4" opacity=".9"/>
<path d="M420 1060 q30 -20 60 0 q30 20 60 0" stroke="#8E84C2" stroke-width="5" opacity=".6" {MK}/>
</svg>"""

def st_breath():
    tags = [("top:880px;left:72px", "#9BF0C8", "↑ 8 or 9 in 10", "start up here:<br>tongue, teeth<br>and gums"),
            ("top:1090px;right:72px;text-align:right", "#FFD36B", "Valve closed", "most of the time,<br>so stomach smells<br>rarely come up")]
    tt = "".join(f'<div style="position:absolute;{pos};width:330px"><b style="display:block;font-size:44px;color:{c};font-family:YS;font-weight:400">{a}</b>'
                 f'<span style="font-size:30px;line-height:1.3;color:#D7DEF5">{b}</span></div>' for pos, c, a, b in tags)
    steps = [("Tongue", "Clean the back of your tongue every day"), ("Dentist", "Check-up and cleaning every 6 to 12 months"),
             ("Water", "Sip through the day; no tobacco or gutka")]
    ss = "".join(f'<div style="display:flex;gap:20px;align-items:center"><div style="min-width:170px;background:#9BF0C8;color:#0A1230;border-radius:16px;padding:12px 0;text-align:center;font-weight:600;font-size:30px">{a}</div>'
                 f'<div style="font-size:30px;line-height:1.28;color:#fff">{b}</div></div>' for a, b in steps)
    return f"""<div class="s" style="width:1080px;height:1920px;padding:100px 72px;background:linear-gradient(180deg,#140A2A 0%,#0A1230 45%,#05081A 100%);color:#fff">
 <div class="kick" style="font-size:30px;color:#FF9FB2">Muh se badbu?</div>
 <h1 style="font-size:96px;line-height:1.0;margin-top:14px">Bad breath?<br><span style="color:#9BF0C8">Usually the mouth,<br>not the stomach.</span></h1>
 <div style="position:absolute;left:130px;top:430px">{journey(820)}</div>
 {tt}
 <div style="position:absolute;left:72px;right:72px;top:1440px;display:grid;gap:16px">{ss}</div>
 <div style="position:absolute;left:72px;right:72px;top:1680px;font-size:25px;line-height:1.4;color:#AEB9DD">With heartburn, trouble swallowing or weight loss: see a doctor.<br><b style="color:#fff">{BREATH}</b></div>
 {foot(pad=72, light=True, size=.9)}</div>"""

# ---------------- 2. hand-drawn whiteboard: cold wave, piles and fissure flare (Hindi) ----------------
def board_art():
    """Marker doodles (viewBox 0 0 940 700): a window with snow and 'कोल्ड वेव', a stick figure in a razai on a toilet-free bed,
    an almost empty glass, hard stool 'stones' with strain marks, and a warm sitz tub with steam."""
    B, R, G, K = "#2563B8", "#D2342A", "#1E8A4C", "#22252B"
    return f"""<svg viewBox="0 0 940 700" style="width:940px" xmlns="http://www.w3.org/2000/svg">
<!-- window with snowflakes -->
<rect x="30" y="30" width="250" height="210" rx="10" fill="none" stroke="{K}" stroke-width="6"/>
<path d="M155 30 V240 M30 135 H280" stroke="{K}" stroke-width="5"/>
{"".join(f'<g stroke="{B}" stroke-width="4" stroke-linecap="round"><path d="M{x-14} {y} h28 M{x} {y-14} v28 M{x-10} {y-10} l20 20 M{x+10} {y-10} l-20 20"/></g>' for x, y in [(80, 80), (215, 95), (100, 190), (230, 195), (175, 160)])}
<text x="155" y="285" text-anchor="middle" font-family="MK" font-weight="600" font-size="34" fill="{B}">कोल्ड वेव</text>
<!-- stick figure wrapped in a razai -->
<circle cx="470" cy="90" r="40" fill="none" stroke="{K}" stroke-width="6"/>
<path d="M455 86 h6 M481 86 h6 M458 110 q12 -8 24 0" stroke="{K}" stroke-width="5" {MK}/>
<path d="M400 140 C420 120 520 120 540 140 L570 300 C520 320 420 320 370 300 Z" fill="#FDE3B8" stroke="{R}" stroke-width="6" stroke-linejoin="round"/>
<path d="M395 190 l160 0 M385 240 l175 0" stroke="{R}" stroke-width="4" stroke-dasharray="12 10"/>
<path d="M350 120 q-14 -10 0 -20 M360 150 q-14 -10 0 -20 M590 120 q14 -10 0 -20 M580 150 q14 -10 0 -20" stroke="{B}" stroke-width="4" {MK}/>
<text x="470" y="355" text-anchor="middle" font-family="MK" font-weight="600" font-size="30" fill="{K}">प्यास कम लगती है</text>
<!-- almost empty glass -->
<path d="M690 60 L720 300 H830 L860 60 Z" fill="none" stroke="{K}" stroke-width="6" stroke-linejoin="round"/>
<path d="M715 262 L720 300 H830 L835 262 Z" fill="#9CCBF2" stroke="{B}" stroke-width="4"/>
<text x="775" y="355" text-anchor="middle" font-family="MK" font-weight="600" font-size="30" fill="{B}">पानी कम</text>
<!-- arrow down to hard stools -->
<path d="M470 390 C470 430 470 440 470 470 M450 450 l20 24 l20 -24" stroke="{K}" stroke-width="6" {MK}/>
<!-- hard stool stones with strain marks -->
{"".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#B07A4C" stroke="#5E3518" stroke-width="5"/>' for x, y, rx, ry in [(360, 560, 40, 30), (440, 585, 34, 26), (515, 555, 38, 29), (590, 585, 30, 24)])}
<path d="M300 520 l-24 -18 M300 560 l-30 0 M300 600 l-24 18 M650 520 l24 -18 M650 560 l30 0 M650 600 l24 18" stroke="{R}" stroke-width="6" stroke-linecap="round"/>
<text x="475" y="670" text-anchor="middle" font-family="MK" font-weight="600" font-size="32" fill="{R}">सख़्त मल + ज़ोर = बवासीर-फ़िशर भड़कते हैं</text>
<!-- warm sitz tub with steam -->
<path d="M720 520 h180 l-18 110 h-144 Z" fill="#E6F2EF" stroke="{G}" stroke-width="6" stroke-linejoin="round"/>
<path d="M730 548 h160" stroke="{B}" stroke-width="5"/>
<path d="M760 500 c-14 -20 14 -30 0 -50 M810 500 c-14 -20 14 -30 0 -50 M860 500 c-14 -20 14 -30 0 -50" stroke="{R}" stroke-width="5" opacity=".8" {MK}/>
</svg>"""

def st_cold_hi():
    steps = [("#1E8A4C", "1", "सुबह गुनगुना पानी, दिन भर 8 से 10 गिलास, चाहे प्यास न लगे"),
             ("#2563B8", "2", "सर्दी का फ़ाइबर: अमरूद, संतरा, सरसों का साग, मेथी, बाजरे की रोटी"),
             ("#D2342A", "3", "ज़ोर न लगाएँ, फ़ोन लेकर देर तक न बैठें; दर्द हो तो गुनगुने पानी में 10 मिनट बैठें")]
    ss = "".join(f'<div style="display:flex;gap:22px;align-items:flex-start"><div class="hand" style="min-width:70px;height:70px;border:5px solid {c};color:{c};border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:38px;transform:rotate(-4deg)">{n}</div>'
                 f'<div class="hand" style="font-size:36px;line-height:1.35;color:#22252B;padding-top:4px">{t}</div></div>' for c, n, t in steps)
    return f"""<div class="s hi" style="width:1080px;height:1920px;padding:96px 70px;background:#FBFBF7;color:#22252B">
 <div style="position:absolute;inset:0;background-image:radial-gradient(#D8DCE2 2.4px,transparent 2.4px);background-size:36px 36px"></div>
 <div style="position:absolute;inset:26px;border:10px solid #C9CED6;border-radius:26px"></div>
 <div style="position:relative">
  <div class="kick hand" style="font-size:34px;color:#2563B8">ठंड का मौसम</div>
  <h1 style="font-size:84px;margin-top:6px;color:#22252B">ठंड में बवासीर-फ़िशर<br><span style="color:#D2342A;text-decoration:underline;text-decoration-thickness:6px;text-underline-offset:14px">भड़क गए?</span></h1>
 </div>
 <div style="position:absolute;left:70px;top:420px">{board_art()}</div>
 <div style="position:absolute;left:90px;right:90px;top:1150px;display:grid;gap:26px">{ss}</div>
 <div class="hand" style="position:absolute;left:90px;right:90px;top:1520px;border:5px dashed #D2342A;border-radius:22px;padding:18px 24px;font-size:30px;line-height:1.38;color:#22252B;background:#FFF6F4">
  <span style="color:#D2342A">डॉक्टर को दिखाएँ:</span> मल में ख़ून, वज़न घटना, 45 के बाद नई क़ब्ज़। बहुत ख़ून आए या चक्कर आएँ तो 112।</div>
 <div class="hand" style="position:absolute;left:90px;top:1720px;font-size:26px;color:#4A615D"><b style="color:#0B6A5E">{PILES_HI}</b></div>
 {foot(pad=70, hi=True, size=.85)}</div>"""

# ---------------- 3. infographic with icons: worms in children ----------------
def icon(kind, c):
    """Simple round icons (viewBox 0 0 120 120)."""
    d = {
     "hands": f'<path d="M40 86 C30 70 30 52 40 44 L48 64 M80 86 C90 70 90 52 80 44 L72 64" stroke="{c}" stroke-width="7" {MK}/>'
              f'<path d="M60 26 c-8 12 -8 18 0 22 c8 -4 8 -10 0 -22 Z" fill="#7FC8F8"/><path d="M40 96 h40" stroke="{c}" stroke-width="7" stroke-linecap="round"/>',
     "shoe": f'<path d="M24 78 C24 60 40 56 50 46 L64 56 C72 62 92 62 98 72 L98 84 H24 Z" fill="{c}"/><path d="M20 90 h82" stroke="#1E1A3A" stroke-width="6" stroke-linecap="round"/>',
     "water": f'<path d="M60 20 C44 44 34 58 34 74 A26 26 0 0 0 86 74 C86 58 76 44 60 20 Z" fill="{c}"/><path d="M48 76 q4 12 16 12" stroke="#fff" stroke-width="6" {MK}/>',
     "nail": f'<path d="M44 96 V50 A16 16 0 0 1 76 50 V96" fill="#FFD9C2" stroke="{c}" stroke-width="6"/><path d="M48 56 A12 12 0 0 1 72 56 V64 H48 Z" fill="#fff" stroke="{c}" stroke-width="4"/>'
             f'<path d="M84 30 l14 -14 M92 40 l18 -6" stroke="#1E1A3A" stroke-width="5" stroke-linecap="round"/>',
     "moon": f'<path d="M72 24 A38 38 0 1 0 98 80 A30 30 0 1 1 72 24 Z" fill="{c}"/><path d="M30 30 l6 6 M40 20 l0 8" stroke="#FFD36B" stroke-width="5" stroke-linecap="round"/>',
     "belly": f'<ellipse cx="60" cy="66" rx="34" ry="30" fill="#FFD9C2" stroke="{c}" stroke-width="6"/><path d="M44 60 l8 8 l-8 8 M76 60 l-8 8 l8 8" stroke="{c}" stroke-width="5" {MK}/>',
     "worm": f'<path d="M24 76 C34 56 50 92 62 70 C74 48 88 84 98 62" stroke="{c}" stroke-width="12" {MK}/><circle cx="98" cy="60" r="4" fill="#1E1A3A"/>',
     "drop": f'<path d="M60 20 C44 44 34 58 34 74 A26 26 0 0 0 86 74 C86 58 76 44 60 20 Z" fill="{c}"/><path d="M50 74 h20" stroke="#fff" stroke-width="7" stroke-linecap="round"/>',
    }[kind]
    return f'<svg viewBox="0 0 120 120" style="width:120px;height:120px"><circle cx="60" cy="60" r="58" fill="#fff"/>{d}</svg>'

def st_worms():
    habits = [("hands", "#0D7466", "1", "Wash hands with soap", "after the toilet and before eating"),
              ("shoe", "#C9851F", "2", "Footwear outside", "no barefoot play in soil"),
              ("water", "#2E8BD0", "3", "Clean water, washed food", "wash fruit and salad well"),
              ("nail", "#B0362B", "4", "Short, clean nails", "and no nail biting")]
    signs = [("moon", "#5A4A86", "Itching at the bottom at night"), ("belly", "#C25A47", "Tummy pain, poor appetite"),
             ("worm", "#C9851F", "A worm seen in stool"), ("drop", "#B0362B", "Pale and tired (low iron)")]
    hh = "".join(f'<div style="background:#fff;border-radius:28px;padding:22px 20px;display:flex;gap:18px;align-items:center;box-shadow:0 8px 0 rgba(30,26,58,.12)">'
                 f'<div style="position:relative">{icon(k, c)}<div style="position:absolute;top:-8px;left:-8px;width:46px;height:46px;border-radius:50%;background:{c};color:#fff;font-weight:600;font-size:26px;display:flex;align-items:center;justify-content:center">{n}</div></div>'
                 f'<div><b style="display:block;font-size:34px;line-height:1.15;color:#1E1A3A">{t}</b><span style="font-size:27px;color:#4A4668">{s}</span></div></div>' for k, c, n, t, s in habits)
    sg = "".join(f'<div style="text-align:center"><div style="display:flex;justify-content:center">{icon(k, c)}</div>'
                 f'<div style="font-size:26px;line-height:1.25;margin-top:8px;color:#1E1A3A;font-weight:600">{t}</div></div>' for k, c, t in signs)
    return f"""<div class="s" style="width:1080px;height:1920px;padding:96px 64px;background:linear-gradient(180deg,#CDEBFF 0%,#E6F6EE 100%);color:#1E1A3A">
 <div class="kick" style="font-size:30px;color:#0D7466">Pet mein kide?</div>
 <h1 style="font-size:90px;margin-top:12px">Worms in children:<br><span style="color:#C25A47">4 habits stop them.</span></h1>
 <div style="display:grid;gap:18px;margin-top:40px">{hh}</div>
 <div style="margin-top:38px;background:#FFF4D6;border-radius:28px;padding:26px 24px 28px">
  <div style="font-family:YS;font-size:44px;text-align:center;margin-bottom:16px">Signs to watch for</div>
  <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:12px">{sg}</div></div>
 <div style="margin-top:28px;background:#1E1A3A;color:#fff;border-radius:24px;padding:22px 26px;font-size:28px;line-height:1.38">
  <b style="color:#FFD36B">Deworming:</b> under 12, ask your child's doctor (school deworming rounds help). 12 and above, ask a doctor; no medicines on your own.</div>
 <div style="margin-top:18px;font-size:25px;color:#3C3860">Blood in stool, or pain with vomiting and a swollen tummy: see a doctor today. &nbsp;<b style="color:#0B6A5E">{WORMS}</b></div>
 {foot(pad=64, size=.9)}</div>"""

def render(fn, w, h, path, b):
    pg = b.new_page(viewport={"width": w, "height": h})
    tmp = f"{OUT}/tmp.html"
    open(tmp, "w").write(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}{EXTRA_CSS}</style></head><body>{fn()}</body></html>")
    pg.goto(f"file://{tmp}"); pg.wait_for_timeout(900); pg.screenshot(path=path); pg.close()

# ---------------- broadcast text ----------------
WA_EN = f"""Bad breath? It usually starts in the mouth, not the stomach.

Many of us blame acidity, gas or 'pet ki garmi'. In 8 or 9 out of 10 people, the smell is made by bacteria on the back of the tongue, between the teeth and in swollen gums.

What helps most:
1. Clean the back of your tongue every day
2. Brush twice a day and clean between your teeth
3. See a dentist every 6 to 12 months; drink water; stop tobacco and gutka

Saunf and mouthwash only cover the smell for a while.

See a doctor if bad breath comes with heartburn, trouble swallowing, food coming back up, vomiting or weight loss.

Where bad breath comes from, the rare stomach and body causes, and what to do:
👉 https://{BREATH}/

Hindi: https://{BREATH_HI}/

– Dr. Kshitij Lochab, Gastroenterologist, Gurugram (drlochab.com)
(You are receiving this because you agreed to get health tips. Reply STOP to opt out.)"""

WA_HI = f"""मुँह से बदबू? ज़्यादातर यह पेट से नहीं, मुँह से आती है।

हम में से बहुत लोग इसे एसिडिटी, गैस या 'पेट की गर्मी' से जोड़ते हैं। पर हर 10 में से 8 या 9 लोगों में बदबू जीभ के पिछले हिस्से, दाँतों के बीच और सूजे मसूड़ों में रहने वाले बैक्टीरिया से बनती है।

सबसे ज़्यादा क्या मदद करता है:
1. रोज़ जीभ का पिछला हिस्सा साफ़ करें
2. दिन में दो बार ब्रश करें और दाँतों के बीच सफ़ाई करें
3. हर 6 से 12 महीने में डेंटिस्ट को दिखाएँ; पानी पीते रहें; तंबाकू और गुटखा छोड़ें

सौंफ़ और माउथवॉश गंध को बस थोड़ी देर ढकते हैं।

अगर बदबू के साथ सीने में जलन, निगलने में दिक्कत, खाना वापस आना, उल्टी या वज़न घटना हो, तो डॉक्टर को दिखाएँ।

बदबू कहाँ से आती है, पेट और शरीर की कम आम वजहें, और क्या करें:
👉 https://{BREATH_HI}/

– डॉ. क्षितिज लोचब, गैस्ट्रोएंटेरोलॉजिस्ट, गुरुग्राम (drlochab.com/hi)
(आपको यह संदेश इसलिए मिला क्योंकि आपने हेल्थ टिप्स पाने की सहमति दी थी। बंद करने के लिए STOP लिखें।)"""

PLAN = f"""WhatsApp, week of 4 to 10 Jan 2027
Mon 4 Jan   Status 1 (EN): Bad breath? Usually the mouth, not the stomach  -> https://{BREATH}/
            Broadcast (EN, then HI): new answer page on bad breath
Wed 6 Jan   Status 2 (HI): ठंड में बवासीर-फ़िशर भड़क गए? (cold wave)        -> https://{PILES_HI}/
Fri 8 Jan   Status 3 (EN): Worms in children: 4 habits stop them         -> https://{WORMS}/
"""

if __name__ == "__main__":
    with sync_playwright() as p:
        b = p.chromium.launch()
        render(st_breath, 1080, 1920, f"{OUT}/wa_status_1_bad_breath_en.png", b)
        render(st_cold_hi, 1080, 1920, f"{OUT}/wa_status_2_cold_wave_piles_hi.png", b)
        render(st_worms, 1080, 1920, f"{OUT}/wa_status_3_worms_children_en.png", b)
        b.close()
    os.remove(f"{OUT}/tmp.html")
    open(f"{OUT}/whatsapp_broadcast_en.txt", "w").write(WA_EN + "\n")
    open(f"{OUT}/whatsapp_broadcast_hi.txt", "w").write(WA_HI + "\n")
    open(f"{OUT}/posting_plan.txt", "w").write(PLAN)
    print("Made:", sorted(os.listdir(OUT)))
