"""WhatsApp content for the week of 14 to 20 Dec 2026 (Vivah Panchami Mon 14; Kharmas from Wed 16 Dec, so the wedding season ends;
Mokshada Ekadashi / Gita Jayanti Sun 20; winter stomach-bug season).
Instagram and Google posts are made by their own tasks (Buffer), so this script makes only WhatsApp:
3 Status images (1080x1920), each in a visual style not used on WhatsApp in the last 4 weeks, and the broadcast text (EN + HI).
 1 Mon 14 Dec  Tingling hands and feet? Check B12 (new answer page)   isometric 3D-style: food → stomach → small intestine on three tiles, indigo + mint
 2 Wed 16 Dec  खरमास: शादियाँ थमीं, सर्दी की मिठाई शुरू (HI)            Indian food flat-lay: steel thali with gajar halwa, pinni, til laddoo, a palm for portion
 3 Fri 18 Dec  Winter stomach bug? ORS first                           photo-led: his own Apollo portrait with a short overlay, warm coral card
Last week (7 Dec): infographic, split screen, flat vector. 30 Nov: labelled diagram, comic strip, whiteboard sketch.
Original drawings and his own photo only. No doses, no brand names. Every image: logo, name and drlochab.com.
Run: python3 _src/social/week_2026_12_14.py  -> _src/out/week-2026-12-14/"""
import os, sys, base64
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.dirname(HERE))
from week_2026_10_12 import CSS, foot, SRC, STOM
from playwright.sync_api import sync_playwright

OUT = os.path.join(SRC, "out", "week-2026-12-14"); os.makedirs(OUT, exist_ok=True)
B12 = "drlochab.com/answers/vitamin-b12-deficiency-gut-causes"
B12_HI = "drlochab.com/hi/answers/vitamin-b12-deficiency-gut-causes"
BUG = "drlochab.com/answers/stomach-infection-gastroenteritis"
WINTER_HI = "drlochab.com/hi/guides/winter-wedding-season-guide"
PHOTO = "data:image/jpeg;base64," + base64.b64encode(open(f"{SRC}/brand/portrait-apollo-1.jpg", "rb").read()).decode()
MK = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'

EXTRA_CSS = """
.mk2{font-family:"MK",sans-serif}
.step{display:grid;grid-template-columns:84px 1fr;gap:20px;align-items:center}
.num{width:84px;height:84px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:"YS";font-size:46px}
"""

# ---------------- 1. isometric 3D-style B12 path ----------------
def tile(cx, cy, w, top, left, right, d=46):
    """An isometric tile (a flat block) centred on its top face."""
    h = w / 2
    return (f'<path d="M{cx-w/2} {cy} L{cx} {cy+h/2} L{cx} {cy+h/2+d} L{cx-w/2} {cy+d} Z" fill="{left}"/>'
            f'<path d="M{cx+w/2} {cy} L{cx} {cy+h/2} L{cx} {cy+h/2+d} L{cx+w/2} {cy+d} Z" fill="{right}"/>'
            f'<path d="M{cx} {cy-h/2} L{cx+w/2} {cy} L{cx} {cy+h/2} L{cx-w/2} {cy} Z" fill="{top}"/>')

def cyl(cx, cy, rx, hgt, body, topc, line="#1E2466"):
    """An upright cylinder standing at (cx, cy) (bottom centre)."""
    ry = rx * 0.5
    return (f'<path d="M{cx-rx} {cy-hgt} L{cx-rx} {cy} A{rx} {ry} 0 0 0 {cx+rx} {cy} L{cx+rx} {cy-hgt}" fill="{body}" stroke="{line}" stroke-width="5"/>'
            f'<ellipse cx="{cx}" cy="{cy-hgt}" rx="{rx}" ry="{ry}" fill="{topc}" stroke="{line}" stroke-width="5"/>')

def b12_iso(w=1000):
    """Three isometric tiles stepping down from top left: food, stomach, small intestine, joined by a dotted B12 path (viewBox 0 0 1000 1000)."""
    T = ("#FFFFFF", "#C9CDF2", "#9EA5E6")          # top, left, right faces
    S = ("#DDF5EC", "#A6DCC8", "#7EC7AE")
    # food on tile 1: a glass of milk, an egg, a bowl of curd
    food = (cyl(180, 250, 40, 120, "#FFFFFF", "#F7F7FF") + '<path d="M140 170 h80" stroke="#C9CDF2" stroke-width="5"/>'
            + '<ellipse cx="290" cy="248" rx="46" ry="58" fill="#FFF6E2" stroke="#1E2466" stroke-width="5"/>'
            + '<path d="M300 300 a60 30 0 0 0 120 0 Z" fill="#FFFFFF" stroke="#1E2466" stroke-width="5"/><ellipse cx="360" cy="300" rx="60" ry="18" fill="#F7F7FF" stroke="#1E2466" stroke-width="5"/>')
    # stomach on tile 2, standing like a sculpture with a soft 3D gradient, acid drops and the intrinsic-factor "carrier" dots
    stom = (f'<g transform="translate(395 230) scale(.62)"><path d="{STOM}" fill="url(#sg)" stroke="#1E2466" stroke-width="9"/></g>'
            '<path d="M560 420 q10 -20 20 0 a10 10 0 0 1 -20 0 Z" fill="#F3B84A"/><path d="M600 450 q10 -20 20 0 a10 10 0 0 1 -20 0 Z" fill="#F3B84A"/>')
    # small intestine on tile 3: a coil of tube, shaded
    coil = "".join(f'<path d="M{690} {640+k*34} q70 -40 140 0 q-70 40 -140 0" stroke="#1E2466" stroke-width="40" {MK}/>'
                   f'<path d="M{690} {640+k*34} q70 -40 140 0 q-70 40 -140 0" stroke="#F49A8B" stroke-width="30" {MK}/>' for k in range(4))
    path = "M300 360 C 380 420, 420 470, 470 520 M620 560 C 680 600, 700 610, 720 620"
    pill = lambda x, y: (f'<g transform="translate({x} {y})"><circle r="30" fill="#E8604C" stroke="#1E2466" stroke-width="5"/>'
                         f'<text y="10" text-anchor="middle" font-family="FT" font-weight="600" font-size="26" fill="#fff">B12</text></g>')
    return f"""<svg viewBox="0 0 1000 1000" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id="sg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFC9BF"/><stop offset=".55" stop-color="#F48C7B"/><stop offset="1" stop-color="#D2604F"/></linearGradient></defs>
<ellipse cx="520" cy="960" rx="420" ry="30" fill="#1E2466" opacity=".12"/>
{tile(270, 270, 380, *T)}{tile(520, 520, 380, *S)}{tile(770, 770, 380, *T)}
{food}{stom}{coil}
<path d="{path}" stroke="#E8604C" stroke-width="9" stroke-dasharray="2 22" {MK}/>
{pill(420, 440)}{pill(860, 600)}
</svg>"""

def st_b12():
    labs = [("#E8604C", "1", "Food", "Milk, curd, paneer, eggs, fish"), ("#0D7466", "2", "Stomach", "Acid and a carrier protein free it"),
            ("#3B45A8", "3", "Small intestine", "The last part absorbs it")]
    ll = "".join(f'<div class="step"><div class="num" style="background:{c};color:#fff">{n}</div>'
                 f'<div><b style="font-size:42px;display:block">{t}</b><span style="font-size:32px;color:#4A4F7A">{s}</span></div></div>' for c, n, t, s in labs)
    return f"""<div class="s" style="width:1080px;height:1920px;padding:110px 72px;background:linear-gradient(180deg,#EEF0FF 0%,#E3F6EF 100%);color:#1E2466">
 <div class="kick" style="font-size:30px;color:#3B45A8">B12 ki kami</div>
 <h1 style="font-size:100px;line-height:1.02;margin-top:14px">Tingling hands<br>and feet?<br><span style="color:#E8604C">Check B12.</span></h1>
 <div style="position:absolute;left:350px;top:560px">{b12_iso(720)}</div>
 <div style="position:absolute;left:72px;top:640px;width:380px;display:grid;gap:56px">{ll}</div>
 <div style="position:absolute;left:72px;right:72px;top:1370px;background:#1E2466;color:#fff;border-radius:30px;padding:34px 40px">
  <div style="font-family:YS;font-size:50px;line-height:1.1">A break at any step = low B12</div>
  <p style="font-size:33px;line-height:1.3;margin-top:14px;color:#D8DBFF">Vegetarian diet · years of acidity tablets or metformin · gastritis or celiac disease</p></div>
 <p style="position:absolute;left:72px;right:72px;bottom:160px;font-size:31px;line-height:1.3;color:#4A4F7A">Numbness spreading or trouble walking: see a doctor soon. Full answer on drlochab.com</p>
 {foot(pad=72)}</div>"""

# ---------------- 2. thali flat-lay: winter sweets (HI) ----------------
def thali(w=960):
    """Top-down steel thali on a block-print cloth: one small katori of gajar halwa, one pinni, one til-gud laddoo, a glass of warm water,
    and beside it an open palm marking the portion (viewBox 0 0 960 820)."""
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#F6C453" opacity=".85"/>' for x in range(30, 960, 70) for y in range(30, 820, 70))
    flecks = "".join(f'<rect x="{x}" y="{y}" width="12" height="6" rx="3" fill="#7DB04B" transform="rotate({r} {x} {y})"/>'
                     for x, y, r in [(372, 300, 20), (410, 330, -30), (440, 290, 50), (395, 360, 10), (455, 345, -15), (360, 340, 70)])
    seeds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="#FFF7E3" transform="rotate({r} {x} {y})"/>'
                    for x, y, r in [(585, 470, 20), (605, 492, -40), (620, 465, 60), (598, 515, 10), (632, 500, -20), (570, 498, 45), (612, 445, 0)])
    return f"""<svg viewBox="0 0 960 820" style="width:{w}px" xmlns="http://www.w3.org/2000/svg">
<defs><radialGradient id="st" cx="40%" cy="35%" r="70%"><stop offset="0" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#DCE3E6"/><stop offset="1" stop-color="#AEB9BF"/></radialGradient>
<radialGradient id="hl" cx="45%" cy="40%" r="60%"><stop offset="0" stop-color="#F7894A"/><stop offset="1" stop-color="#D9531E"/></radialGradient></defs>
<rect width="960" height="820" rx="40" fill="#8E2F4C"/>{dots}
<!-- thali -->
<circle cx="470" cy="420" r="330" fill="#9AA7AE"/><circle cx="470" cy="420" r="316" fill="url(#st)"/><circle cx="470" cy="420" r="262" fill="none" stroke="#B9C4C9" stroke-width="5"/>
<!-- katori of gajar halwa -->
<circle cx="410" cy="330" r="104" fill="#9AA7AE"/><circle cx="410" cy="330" r="92" fill="url(#hl)"/>{flecks}
<!-- pinni -->
<circle cx="610" cy="300" r="62" fill="#8A5A2B"/><circle cx="596" cy="286" r="40" fill="#A8733D" opacity=".7"/>
<!-- til-gud laddoo -->
<circle cx="600" cy="485" r="60" fill="#C98B3C"/><circle cx="588" cy="470" r="34" fill="#DDA45A" opacity=".7"/>{seeds}
<!-- glass of warm water -->
<circle cx="380" cy="560" r="64" fill="#CFEAF2" stroke="#7FB5C6" stroke-width="8"/><path d="M350 548 q14 -18 28 0 q14 18 28 0" stroke="#7FB5C6" stroke-width="6" {MK}/>
<!-- open palm, beside the thali -->
<g transform="translate(790 560) rotate(-12)">
 <path d="M-62 40 C-70 -20 -64 -40 -50 -46 L-48 -120 a16 16 0 0 1 32 0 L-14 -60 L-12 -150 a16 16 0 0 1 32 0 L22 -62 L26 -140 a16 16 0 0 1 32 0 L58 -50 L66 -108 a15 15 0 0 1 30 2 L88 10 C84 70 50 110 0 112 C-40 112 -58 80 -62 40 Z"
  fill="#F4C9A1" stroke="#6B3B1F" stroke-width="7" stroke-linejoin="round"/>
 <path d="M-62 40 C-80 20 -110 0 -118 -24 a14 14 0 0 1 24 -12 L-58 6" fill="#F4C9A1" stroke="#6B3B1F" stroke-width="7" stroke-linejoin="round"/>
 <circle cx="12" cy="30" r="40" fill="#D9531E" opacity=".85"/></g>
<rect x="700" y="690" width="210" height="66" rx="33" fill="#FFF1DC"/><text x="805" y="735" text-anchor="middle" font-family="MK" font-weight="600" font-size="38" fill="#8E2F4C">हथेली भर</text>
</svg>"""

def st_sweets_hi():
    rows = [("1", "खाने के बाद, खाली पेट नहीं"), ("2", "सोने से ठीक पहले नहीं"), ("3", "डायबिटीज़ हो तो डॉक्टर से पूछें")]
    rr = "".join(f'<div class="step"><div class="num" style="background:#8E2F4C;color:#fff">{n}</div>'
                 f'<div class="mk2" style="font-size:46px;font-weight:600">{t}</div></div>' for n, t in rows)
    return f"""<div class="s hi" style="width:1080px;height:1920px;padding:110px 60px;background:#FFF1DC;color:#3A1A24">
 <div class="kick mk2" style="font-size:36px;color:#8E2F4C">खरमास शुरू · शादियाँ थमीं, सर्दी की मिठाई शुरू</div>
 <h1 style="font-size:78px;line-height:1.15;margin-top:14px">गाजर हलवा, पिन्नी, तिल लड्डू:<br><span style="color:#D9531E">हथेली भर, दिन में एक बार</span></h1>
 <div style="position:absolute;left:110px;top:470px">{thali(860)}</div>
 <div style="position:absolute;left:60px;right:60px;top:1250px;display:grid;gap:22px">{rr}</div>
 <p class="mk2" style="position:absolute;left:60px;right:60px;bottom:160px;font-size:32px;color:#6B4A52">घी और मेवा भारी पड़ें तो पेट फूलता है · सर्दी की पूरी गाइड drlochab.com/hi पर</p>
 {foot(pad=60, hi=True)}</div>"""

# ---------------- 3. photo-led: winter stomach bug ----------------
def ors_glass(w=120):
    return (f'<svg viewBox="0 0 100 120" style="width:{w}px"><path d="M14 10 h72 l-8 100 h-56 Z" fill="#fff" stroke="#12302C" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M20 40 h60 l-5 66 h-50 Z" fill="#F8B26A"/><text x="50" y="84" text-anchor="middle" font-family="FT" font-weight="600" font-size="22" fill="#12302C">ORS</text></svg>')

def st_bug():
    steps = [("1", "WHO ORS: a glass after every loose motion"), ("2", "Light home food: khichdi, curd rice, banana"), ("3", "No antibiotics on your own")]
    ss = "".join(f'<div class="step"><div class="num" style="background:#E8604C;color:#fff">{n}</div><div style="font-size:40px;font-weight:600;line-height:1.2">{t}</div></div>' for n, t in steps)
    return f"""<div class="s" style="width:1080px;height:1920px;background:#FFF4EC;color:#12302C">
 <div style="position:absolute;left:0;right:0;top:0;height:1000px;background:url({PHOTO}) 46% 0/auto 1000px no-repeat"></div>
 <div style="position:absolute;left:0;right:0;top:480px;height:520px;background:linear-gradient(180deg,rgba(18,48,44,0) 0%,rgba(18,48,44,.9) 60%)"></div>
 <div style="position:absolute;left:72px;top:96px;background:#fff;border-radius:40px;padding:12px 26px;font-size:28px;font-weight:600;color:#0B6A5E">Winter stomach bug season</div>
 <h1 style="position:absolute;left:72px;right:72px;top:690px;font-size:90px;color:#fff;line-height:1.02">Vomiting, loose motions?<br><span style="color:#FFC98B">ORS first.</span></h1>
 <div style="position:absolute;right:72px;top:1040px">{ors_glass(150)}</div>
 <div style="position:absolute;left:72px;right:250px;top:1050px;display:grid;gap:34px">{ss}</div>
 <div style="position:absolute;left:72px;right:72px;top:1480px;background:#F8E4E1;border-left:14px solid #B0362B;border-radius:22px;padding:28px 34px">
  <b style="font-size:40px;color:#8E2A21">Go to hospital if</b>
  <p style="font-size:34px;line-height:1.3;margin-top:8px">fluids won't stay down, very little urine, blood in stool, high fever or drowsiness. Emergency: call 112.</p></div>
 <p style="position:absolute;left:72px;right:72px;bottom:150px;font-size:30px;color:#4A615D">Stomach infection: full answer on drlochab.com</p>
 {foot(pad=72)}</div>"""

def render(fn, w, h, path, b):
    pg = b.new_page(viewport={"width": w, "height": h})
    tmp = f"{OUT}/tmp.html"
    open(tmp, "w").write(f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}{EXTRA_CSS}</style></head><body>{fn()}</body></html>")
    pg.goto(f"file://{tmp}"); pg.wait_for_timeout(600); pg.screenshot(path=path); pg.close()

# ---------------- text ----------------
WA_EN = f"""Tingling in your hands and feet? Tired all the time? Get your vitamin B12 checked.

Low B12 is very common in India. It comes almost only from milk, curd, paneer, eggs, fish and meat, so vegetarians are most at risk. But the stomach and small intestine must also absorb it, so years of acidity tablets or metformin, gastritis, celiac disease or Crohn's disease can also lower it, even in people who eat meat.

Left untreated for long, low B12 can damage the nerves for good. Ask your doctor for a simple blood test, and do not start folic acid alone or stop your diabetes or acidity medicines on your own.

How B12 is absorbed, the gut causes, which tests help and when an endoscopy is needed:
👉 https://{B12}/

Hindi: https://{B12_HI}/

Numbness spreading up the legs or trouble walking needs a doctor soon. Chest pain with breathlessness, or fainting, is an emergency: call 112.
– Dr. Kshitij Lochab, Gastroenterologist, Gurugram (drlochab.com)
(You are receiving this because you agreed to get health tips. Reply STOP to opt out.)"""

WA_HI = f"""हाथ-पैरों में झनझनाहट? हर समय थकान? विटामिन B12 की जाँच करवाएँ।

भारत में B12 की कमी बहुत आम है। यह लगभग सिर्फ़ दूध, दही, पनीर, अंडे, मछली और मीट से मिलता है, इसलिए शाकाहारी लोगों में ख़तरा सबसे ज़्यादा है। लेकिन इसे पेट और छोटी आँत को सोखना भी होता है, इसलिए सालों तक एसिडिटी की गोलियाँ या मेटफ़ॉर्मिन, गैस्ट्राइटिस, सीलिएक या क्रोहन बीमारी से भी यह कम हो सकता है, मीट खाने वालों में भी।

लंबे समय तक इलाज न हो तो B12 की कमी नसों को हमेशा के लिए नुकसान पहुँचा सकती है। डॉक्टर से एक आसान ब्लड टेस्ट के बारे में पूछें, और अपने आप सिर्फ़ फ़ोलिक एसिड शुरू न करें, न ही डायबिटीज़ या एसिडिटी की दवा बंद करें।

B12 कैसे सोखा जाता है, पेट से जुड़ी वजहें, कौन-सी जाँचें और कब एंडोस्कोपी चाहिए:
👉 https://{B12_HI}/

पैरों में ऊपर तक बढ़ता सुन्नपन या चलने में दिक्कत हो तो जल्दी डॉक्टर को दिखाएँ। साँस फूलने के साथ सीने में दर्द, या बेहोशी इमरजेंसी है: 112 पर कॉल करें।
– डॉ. क्षितिज लोचब, गैस्ट्रोएंटेरोलॉजिस्ट, गुरुग्राम (drlochab.com/hi)
(आपने हेल्थ टिप्स पाने की सहमति दी है, इसलिए यह संदेश मिला। बंद करने के लिए STOP लिखें।)"""

if __name__ == "__main__":
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch()
        render(st_b12, 1080, 1920, f"{OUT}/wa-status-1-b12-tingling.png", b)
        render(st_sweets_hi, 1080, 1920, f"{OUT}/wa-status-2-winter-sweets-hi.png", b)
        render(st_bug, 1080, 1920, f"{OUT}/wa-status-3-winter-stomach-bug.png", b)
        b.close()
    if os.path.exists(f"{OUT}/tmp.html"): os.remove(f"{OUT}/tmp.html")
    for f in os.listdir(OUT):
        if f.endswith(".png"):
            Image.open(f"{OUT}/{f}").convert("RGB").save(f"{OUT}/{f[:-4]}.jpg", quality=92)
            os.remove(f"{OUT}/{f}")
    for name, txt in [("whatsapp-broadcast-en.txt", WA_EN), ("whatsapp-broadcast-hi.txt", WA_HI)]:
        open(f"{OUT}/{name}", "w").write(txt)
    print("done", sorted(os.listdir(OUT)))
