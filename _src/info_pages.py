"""Two practical pages (EN + HI), 18 Dec 2026, from the 6 Dec review plan that Dr. Lochab approved:
- /your-first-visit/: how to book, what to bring, what happens at the consultation, where tests and procedures are done.
- /for-doctors/: how to refer, what EUS and ERCP can answer, the urgent pathway at Apollo Hospitals.
Facts must match the rest of the site: clinics and timings come from clinics.py; procedures are done by him at Apollo Hospitals,
Golf Course Road; Arcura Clinic and Apollo Clinic are for consultations only; no POEM, ESD or third-space endoscopy; no prices;
patients aged 12 and above. Built by build_pages.build()."""
import clinics

UPD = ("2026-12-18", "18 December 2026", "18 दिसंबर 2026")

def _where(lang):
    return clinics.schedule_sentence(lang)

PAGES = {
 "visit": dict(
  en=dict(slug="your-first-visit", eyebrow="Before you come",
   title="Your first visit to Dr. Kshitij Lochab: what to expect",
   h1="Your first visit: what to expect",
   desc="Seeing Dr. Kshitij Lochab, gastroenterologist in Gurugram: how to book, which clinic, what to bring, what happens at the visit, and where tests are done.",
   lead="A first consultation is a conversation, an examination and a plan. Coming prepared, with your reports and a list of your medicines, helps make the most of it.",
   secs=[
    ("How to book", ["Call or WhatsApp +91 96671 04882 and say which clinic and day suit you. You can also book on Practo for Arcura Clinic, or on Apollo 24|7 for Apollo Clinic.",
                     "- " + _where("en").replace(". ", "\n- ").rstrip("."),
                     "Video consultations are available for follow-ups, reviewing reports and diet advice. For new symptoms, a first visit in person is better, so that you can be examined."]),
    ("What to bring", ["- All previous reports: blood tests, ultrasound, CT or MRI scans, endoscopy, colonoscopy and biopsy reports",
                       "- Every medicine and supplement you take, or photos of the strips, including Ayurvedic, homeopathic and gym products",
                       "- Your sugar or blood pressure readings, if you check them at home",
                       "- A family member, if you would like one with you. Teenagers aged 12 to 17 should come with a parent",
                       "No fasting is needed for a consultation."]),
    ("Before you come, note down", ["- When the problem started, and whether it is getting better or worse",
                                    "- What makes it better or worse: meals, particular foods, stress, passing stool",
                                    "- Any change in bowel habit, blood in the stool or black stools, weight loss, or yellow eyes",
                                    "- Illnesses and operations in the past, and bowel, stomach or liver illness in the family",
                                    "- The two or three questions you most want answered"]),
    ("At the consultation", ["Dr. Lochab will ask about your symptoms, examine your abdomen and go through your reports. He will explain what is most likely going on, what else needs to be ruled out, and the options, in English or Hindi. You leave with a written plan: medicines if needed, diet advice, tests if needed, and when to follow up."]),
    ("Tests and procedures", ["Blood tests and an ultrasound can usually be done close to where you live. Dr. Lochab performs endoscopy, colonoscopy, endoscopic ultrasound (EUS) and ERCP himself at Apollo Hospitals, Golf Course Road, on a planned day. Arcura Clinic and Apollo Clinic are for consultations only. If a procedure is advised, you will be told how to prepare; the preparation guides on this site help you plan the day."]),
    ("When not to wait for an appointment", ["Vomiting blood, black and tarry stools, severe belly pain, fainting, or confusion or drowsiness in someone with liver disease are emergencies: call 112 or go to the nearest emergency department. Urgent daytime consultations are at Apollo Hospitals only; call or WhatsApp first."]),
   ],
   faqs=[["Do I need a referral letter?", "No. You can book directly. If another doctor has seen you, bring their notes."],
         ["How long does the first visit take?", "Long enough to go through your history, examination and reports properly. Bringing your reports in order and a list of your medicines saves time."],
         ["Can a family member come instead of the patient?", "A family member can discuss reports, but a first visit for new symptoms needs the patient, so that they can be examined."],
         ["Is an endoscopy done on the same day?", "Usually not. It is planned on a separate day at Apollo Hospitals, Golf Course Road, with fasting and other preparation explained in advance. Emergencies are handled the same day there."]]),
  hi=dict(eyebrow="आने से पहले",
   title="डॉ. क्षितिज लोचब के पास पहली बार: क्या उम्मीद करें",
   h1="पहली बार दिखाने आ रहे हैं: क्या उम्मीद करें",
   desc="गुरुग्राम में गैस्ट्रोएंटेरोलॉजिस्ट डॉ. क्षितिज लोचब को दिखाना: अपॉइंटमेंट कैसे लें, कौन-सा क्लिनिक, क्या लाएँ, परामर्श में क्या होता है, और जाँच कहाँ होती है।",
   lead="पहला परामर्श बातचीत, जाँच (एग्ज़ामिनेशन) और आगे की योजना है। अपनी रिपोर्ट और दवाओं की सूची साथ लाने से इसका पूरा फ़ायदा मिलता है।",
   secs=[
    ("अपॉइंटमेंट कैसे लें", ["+91 96671 04882 पर कॉल या WhatsApp करें और बताएँ कि कौन-सा क्लिनिक और दिन आपके लिए ठीक है। आर्क्योरा क्लिनिक के लिए Practo पर, और अपोलो क्लिनिक के लिए अपोलो 24|7 पर भी अपॉइंटमेंट ले सकते हैं।",
                              "- " + _where("hi").replace("। ", "\n- ").rstrip("।"),
                              "फ़ॉलो-अप, रिपोर्ट दिखाने और डाइट सलाह के लिए वीडियो परामर्श होता है। नए लक्षणों में पहली बार आमने-सामने दिखाना बेहतर है, ताकि जाँच हो सके।"]),
    ("क्या लाएँ", ["- पुरानी सभी रिपोर्ट: ब्लड टेस्ट, अल्ट्रासाउंड, CT या MRI, एंडोस्कोपी, कोलोनोस्कोपी और बायोप्सी रिपोर्ट",
                   "- हर दवा और सप्लीमेंट, या उनके पत्तों की फ़ोटो, आयुर्वेदिक, होम्योपैथिक और जिम वाले प्रोडक्ट समेत",
                   "- अगर घर पर नापते हैं तो शुगर या ब्लड प्रेशर की रीडिंग",
                   "- चाहें तो परिवार का कोई सदस्य। 12 से 17 साल के किशोर माता-पिता के साथ आएँ",
                   "परामर्श के लिए भूखे रहने की ज़रूरत नहीं है।"]),
    ("आने से पहले लिख लें", ["- परेशानी कब शुरू हुई, और बढ़ रही है या घट रही है",
                             "- किससे बढ़ती या घटती है: खाना, कोई ख़ास चीज़, तनाव, शौच",
                             "- पेट साफ़ होने की आदत में बदलाव, मल में ख़ून या काला मल, वज़न घटना, या आँखें पीली होना",
                             "- पहले की बीमारियाँ और ऑपरेशन, और परिवार में आँत, पेट या लिवर की बीमारी",
                             "- वे दो-तीन सवाल जिनका जवाब आप सबसे ज़्यादा चाहते हैं"]),
    ("परामर्श में क्या होता है", ["डॉ. लोचब आपके लक्षणों के बारे में पूछेंगे, पेट की जाँच करेंगे और आपकी रिपोर्ट देखेंगे। वे हिंदी या अंग्रेज़ी में समझाएँगे कि सबसे संभावित वजह क्या है, और किन बातों को जाँचना बाक़ी है, और आपके विकल्प क्या हैं। आपको लिखी हुई योजना मिलती है: ज़रूरत हो तो दवाएँ, खाने की सलाह, ज़रूरत हो तो जाँचें, और दोबारा कब दिखाना है।"]),
    ("जाँच और प्रोसीजर", ["ब्लड टेस्ट और अल्ट्रासाउंड आमतौर पर घर के पास करवाए जा सकते हैं। एंडोस्कोपी, कोलोनोस्कोपी, एंडोस्कोपिक अल्ट्रासाउंड (EUS) और ERCP डॉ. लोचब ख़ुद अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड में तय दिन पर करते हैं। आर्क्योरा क्लिनिक और अपोलो क्लिनिक में सिर्फ़ परामर्श होता है। प्रोसीजर की सलाह दी जाए तो तैयारी बताई जाती है; इस साइट की तैयारी गाइड से दिन की योजना बनाने में मदद मिलती है।"]),
    ("कब अपॉइंटमेंट का इंतज़ार न करें", ["ख़ून की उल्टी, काला तारकोल जैसा मल, पेट में तेज़ दर्द, बेहोशी, या लिवर के मरीज़ में भ्रम या बहुत नींद आना इमरजेंसी है: 112 पर कॉल करें या नज़दीकी इमरजेंसी विभाग जाएँ। दिन में अर्जेंट परामर्श सिर्फ़ अपोलो हॉस्पिटल्स में होता है; पहले कॉल या WhatsApp करें।"]),
   ],
   faqs=[["क्या रेफ़रल लेटर चाहिए?", "नहीं। आप सीधे अपॉइंटमेंट ले सकते हैं। अगर किसी और डॉक्टर ने देखा है, तो उनके नोट्स साथ लाएँ।"],
         ["पहली बार दिखाने में कितना समय लगता है?", "इतना कि आपकी बीमारी का इतिहास, जाँच और रिपोर्ट ठीक से देखी जा सकें। रिपोर्ट क्रम से और दवाओं की सूची साथ लाने से समय बचता है।"],
         ["क्या मरीज़ की जगह परिवार का कोई सदस्य आ सकता है?", "परिवार का सदस्य रिपोर्ट पर बात कर सकता है, लेकिन नए लक्षणों में पहली बार मरीज़ का आना ज़रूरी है, ताकि जाँच हो सके।"],
         ["क्या एंडोस्कोपी उसी दिन होती है?", "आमतौर पर नहीं। यह अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड में अलग दिन तय होती है, और भूखे रहने व बाक़ी तैयारी पहले से बताई जाती है। इमरजेंसी में वहीं उसी दिन देखा जाता है।"]])),
 "doctors": dict(
  en=dict(slug="for-doctors", eyebrow="For referring doctors",
   title="Referrals for endoscopy, EUS and ERCP in Gurugram | Dr. Kshitij Lochab",
   h1="For doctors: referrals to Dr. Kshitij Lochab",
   desc="How to refer a patient to Dr. Kshitij Lochab, gastroenterologist in Gurugram: the referral line, what EUS and ERCP can answer, and urgent cases at Apollo Hospitals.",
   lead="Dr. Kshitij Lochab is a consultant gastroenterologist and therapeutic endoscopist in Gurugram (DrNB Gastroenterology, Medanta; Advanced Fellowship in EUS and ERCP; Associate Consultant, Apollo Hospitals, Golf Course Road). He welcomes referrals for outpatient gastroenterology and hepatology, diagnostic and therapeutic endoscopy, EUS and ERCP.",
   secs=[
    ("How to refer", ["- WhatsApp +91 96671 04882 with the patient's name and age, the clinical question, and photos of the key reports, or ask the patient to call or WhatsApp the same number",
                      "- Outpatient consultations: " + _where("en").replace("Urgent daytime consultations are at Apollo Hospitals only.", "").strip(),
                      "- Procedures (endoscopy, colonoscopy, EUS, ERCP) are performed by him at Apollo Hospitals, Golf Course Road. Arcura Clinic and Apollo Clinic are for consultations only",
                      "With the patient's consent, you can ask for a short summary of the assessment and plan, so that care continues with you."]),
    ("What EUS can answer", ["- Pancreatic cysts and solid lesions: characterisation and EUS-guided needle sampling (FNA/FNB)",
                             "- Suspected common bile duct stones or microlithiasis when ultrasound or MRCP is inconclusive",
                             "- Staging of oesophageal, gastric, pancreatic and rectal growths, and sampling of nearby lymph nodes",
                             "- Subepithelial lesions of the oesophagus, stomach and duodenum",
                             "- Drainage of pseudocysts and walled-off necrosis after pancreatitis"]),
    ("What ERCP can treat", ["- Common bile duct stones, including cholangitis",
                             "- Biliary obstruction from benign or malignant strictures (stenting), with brushings when needed",
                             "- Bile leaks after gallbladder surgery",
                             "- Selected pancreatic duct stones and strictures in chronic pancreatitis",
                             "Other procedures he performs include variceal banding, endoscopic control of bleeding, polypectomy and EMR, dilatation and stenting, and PEG feeding tubes."]),
    ("Urgent cases", ["For suspected cholangitis, upper or lower GI bleeding, food bolus obstruction, or severe acute pancreatitis, send the patient to the emergency department at Apollo Hospitals, Golf Course Road, and call or WhatsApp +91 96671 04882. Urgent daytime consultations are at Apollo Hospitals only. If the patient is unstable, arrange transfer by ambulance (112)."]),
    ("Registration", ["Haryana Medical Council, Reg. No. HN-23524."]),
   ],
   faqs=[["Which patients should be referred for EUS rather than more imaging?", "Pancreatic cysts or masses that need sampling or characterisation, suspected bile duct stones with an inconclusive MRCP, and staging of upper GI and pancreatic growths. A short call or WhatsApp to discuss the case is welcome."],
         ["Does he see teenagers?", "Yes, aged 12 and above. Younger children should be referred to a paediatric gastroenterologist."],
         ["Can reports be reviewed before the patient travels?", "Yes. Send the key reports on WhatsApp with the clinical question, and he will advise whether a consultation, a procedure or urgent care is needed."]]),
  hi=dict(eyebrow="रेफ़र करने वाले डॉक्टरों के लिए",
   title="गुरुग्राम में एंडोस्कोपी, EUS और ERCP के लिए रेफ़रल | डॉ. क्षितिज लोचब",
   h1="डॉक्टरों के लिए: डॉ. क्षितिज लोचब को रेफ़रल",
   desc="गुरुग्राम में गैस्ट्रोएंटेरोलॉजिस्ट डॉ. क्षितिज लोचब को मरीज़ कैसे रेफ़र करें: रेफ़रल नंबर, EUS और ERCP किन सवालों का जवाब देते हैं, और अपोलो हॉस्पिटल्स में अर्जेंट केस।",
   lead="डॉ. क्षितिज लोचब गुरुग्राम में कंसल्टेंट गैस्ट्रोएंटेरोलॉजिस्ट और थेराप्यूटिक एंडोस्कोपिस्ट हैं (DrNB गैस्ट्रोएंटेरोलॉजी, मेदांता; EUS और ERCP में एडवांस्ड फ़ेलोशिप; एसोसिएट कंसल्टेंट, अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड)। वे OPD गैस्ट्रोएंटेरोलॉजी और हेपेटोलॉजी, डायग्नोस्टिक और थेराप्यूटिक एंडोस्कोपी, EUS और ERCP के लिए रेफ़रल लेते हैं।",
   secs=[
    ("कैसे रेफ़र करें", ["- +91 96671 04882 पर WhatsApp करें: मरीज़ का नाम और उम्र, क्लिनिकल सवाल, और मुख्य रिपोर्ट की फ़ोटो; या मरीज़ से इसी नंबर पर कॉल या WhatsApp करने को कहें",
                         "- OPD परामर्श: " + _where("hi").replace("दिन में अर्जेंट परामर्श सिर्फ़ अपोलो हॉस्पिटल्स में।", "").strip(),
                         "- प्रोसीजर (एंडोस्कोपी, कोलोनोस्कोपी, EUS, ERCP) वे अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड में करते हैं। आर्क्योरा क्लिनिक और अपोलो क्लिनिक में सिर्फ़ परामर्श होता है",
                         "मरीज़ की सहमति से आप जाँच और आगे की योजना का छोटा सार माँग सकते हैं, ताकि इलाज आपके साथ जारी रहे।"]),
    ("EUS किन सवालों का जवाब देता है", ["- पैंक्रियास की सिस्ट और गाँठें: पहचान और EUS-गाइडेड नीडल सैंपल (FNA/FNB)",
                                       "- अल्ट्रासाउंड या MRCP से साफ़ न हो तो कॉमन बाइल डक्ट की पथरी या माइक्रोलिथियासिस का शक",
                                       "- खाने की नली, पेट, पैंक्रियास और रेक्टम की गाँठों की स्टेजिंग, और पास की लिम्फ़ नोड से सैंपल",
                                       "- खाने की नली, पेट और ड्यूडेनम की सबएपिथीलियल गाँठें",
                                       "- पैंक्रियाटाइटिस के बाद स्यूडोसिस्ट और वॉल्ड-ऑफ़ नेक्रोसिस की ड्रेनेज"]),
    ("ERCP से क्या इलाज होता है", ["- कॉमन बाइल डक्ट की पथरी, कोलैंजाइटिस समेत",
                                   "- साधारण या कैंसर वाली सिकुड़न से पित्त की नली बंद होना (स्टेंट), ज़रूरत हो तो ब्रशिंग के साथ",
                                   "- पित्ताशय के ऑपरेशन के बाद पित्त का रिसाव",
                                   "- पुरानी पैंक्रियाटाइटिस में चुनिंदा पैंक्रियाटिक डक्ट की पथरी और सिकुड़न",
                                   "वे वैरिसियल बैंडिंग, ब्लीडिंग का एंडोस्कोपिक इलाज, पॉलिप निकालना और EMR, डाइलेटेशन और स्टेंटिंग, और PEG फ़ीडिंग ट्यूब भी करते हैं।"]),
    ("अर्जेंट केस", ["कोलैंजाइटिस के शक, ऊपरी या निचली GI ब्लीडिंग, खाना अटकने (फ़ूड बोलस), या गंभीर एक्यूट पैंक्रियाटाइटिस में मरीज़ को अपोलो हॉस्पिटल्स, गोल्फ़ कोर्स रोड की इमरजेंसी में भेजें और +91 96671 04882 पर कॉल या WhatsApp करें। दिन में अर्जेंट परामर्श सिर्फ़ अपोलो हॉस्पिटल्स में होता है। मरीज़ की हालत स्थिर न हो तो एम्बुलेंस (112) से भेजें।"]),
    ("रजिस्ट्रेशन", ["हरियाणा मेडिकल काउंसिल, रजि. नं. HN-23524।"]),
   ],
   faqs=[["किन मरीज़ों को और इमेजिंग के बजाय EUS के लिए रेफ़र करें?", "पैंक्रियास की सिस्ट या गाँठ जिसकी पहचान या सैंपल चाहिए, MRCP साफ़ न हो और बाइल डक्ट की पथरी का शक हो, और ऊपरी GI व पैंक्रियास की गाँठों की स्टेजिंग। केस पर बात करने के लिए छोटी कॉल या WhatsApp का स्वागत है।"],
         ["क्या वे किशोरों को देखते हैं?", "हाँ, 12 साल और उससे बड़े। छोटे बच्चों को पीडियाट्रिक गैस्ट्रोएंटेरोलॉजिस्ट के पास भेजना बेहतर है।"],
         ["क्या मरीज़ के आने से पहले रिपोर्ट देखी जा सकती हैं?", "हाँ। मुख्य रिपोर्ट और क्लिनिकल सवाल WhatsApp पर भेजें; वे बताएँगे कि परामर्श, प्रोसीजर या अर्जेंट इलाज की ज़रूरत है।"]])),
}
PAGES["visit"]["hi"]["slug"] = PAGES["visit"]["en"]["slug"]
PAGES["doctors"]["hi"]["slug"] = PAGES["doctors"]["en"]["slug"]
LINKS = {"en": ("Your first visit", "For doctors"), "hi": ("पहली बार दिखाने आ रहे हैं", "डॉक्टरों के लिए")}

def check():
    for k, P in PAGES.items():
        a, b = P["en"], P["hi"]
        assert len(a["secs"]) == len(b["secs"]) and len(a["faqs"]) == len(b["faqs"]), k
        for (_, x), (_, y) in zip(a["secs"], b["secs"]):
            assert len(x) == len(y), (k, x[0][:40])
        for X in (a, b):
            s = X["desc"] + X["lead"] + str(X["secs"]) + str(X["faqs"])
            assert not any(w in s for w in ("POEM", "ESD", "third-space", "best ", "Best ", "No. 1", "No.1")), k

def render(lang, bp, key):
    check()
    X = PAGES[key][lang]; e = bp.e; t = bp.L[lang]
    path, path_en, path_hi = f"{bp.pre(lang)}{X['slug']}/", f"/{X['slug']}/", f"/hi/{X['slug']}/"
    body = [f'<p class="lead">{e(X["lead"])}</p>']
    for h, parts in X["secs"]:
        out, run = [], []
        for line in "\n".join(parts).split("\n"):   # paragraphs and bullet runs, in order
            if line.startswith("- "):
                run.append(line[2:]); continue
            if run: out.append(bp.ul(run)); run = []
            out.append(f"<p>{e(line)}</p>")
        if run: out.append(bp.ul(run))
        body.append(f"<section><h2>{e(h)}</h2>" + "".join(out) + "</section>")
    if key == "visit":
        import prep_guides
        body.append(f'<section><h2>{"Preparation guides" if lang == "en" else "तैयारी गाइड"}</h2>'
                    + bp.links([(f"{bp.pre(lang)}guides/colonoscopy-preparation/", "Colonoscopy preparation" if lang == "en" else "कोलोनोस्कोपी की तैयारी"),
                                (f"{bp.pre(lang)}guides/endoscopy-preparation/", "Endoscopy preparation" if lang == "en" else "एंडोस्कोपी की तैयारी"),
                                (f"{bp.pre(lang)}gastroenterologist-in-gurgaon/", "Clinic addresses and directions" if lang == "en" else "क्लिनिक के पते और रास्ता")]) + "</section>")
    else:
        body.append(f'<section><h2>{"Procedure details" if lang == "en" else "प्रोसीजर की जानकारी"}</h2>'
                    + bp.links([(bp.url(lang, "procedures", s), n) for s, n in (
                        ("endoscopic-ultrasound-eus", "Endoscopic ultrasound (EUS)" if lang == "en" else "एंडोस्कोपिक अल्ट्रासाउंड (EUS)"), ("ercp", "ERCP"),
                        ("upper-gi-endoscopy", "Upper GI endoscopy" if lang == "en" else "अपर GI एंडोस्कोपी"), ("colonoscopy", "Colonoscopy" if lang == "en" else "कोलोनोस्कोपी"))])
                    + f'<p><a href="{bp.pre(lang)}about-dr-kshitij-lochab/">{"Training and qualifications" if lang == "en" else "ट्रेनिंग और योग्यता"} →</a></p></section>')
    body.append(bp.faq_html(lang, X["faqs"]))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "url": bp.SITE + path, "name": X["title"], "inLanguage": lang, "about": {"@id": "https://drlochab.com/#physician"},
         "dateModified": UPD[0] + "T09:00:00+05:30"},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": t["home"], "item": bp.SITE + bp.pre(lang)},
                                                       {"@type": "ListItem", "position": 2, "name": X["h1"], "item": bp.SITE + path}]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in X["faqs"]]}]}
    head = bp.head(lang, X["title"], X["desc"], path_en, path_hi, ld)
    crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{bp.pre(lang)}">{e(t["home"])}</a><span>›</span><span aria-current="page">{e(X["h1"])}</span></nav>'
    html = (head + bp.header(lang, path_hi if lang == "en" else path_en)
            + f'<main class="wrap grid"><article>{crumbs}<p class="eyebrow">{e(X["eyebrow"])}</p><h1>{e(X["h1"])}</h1>{bp.byline(lang, UPD)}' + "".join(body)
            + f"</article>{bp.aside(lang)}</main>" + bp.footer(lang))
    return path, path_en, path_hi, html
