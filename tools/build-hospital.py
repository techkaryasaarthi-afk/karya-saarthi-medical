from pathlib import Path
from html import escape
import json
import re

ROOT=Path(__file__).resolve().parents[1]
T={}
def entries(lines):
    for line in lines.strip().splitlines():
        key,en,hi,mr=line.split('|')
        T[key]={'en':en,'hi':hi,'mr':mr}

entries("""
photo_note|Photographs are illustrative hospital visuals. Official facility photos of Aadhar Charitable Multispeciality Hospital, Akola will be updated soon.|तस्वीरें सांकेतिक अस्पताल दृश्य हैं। आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल, अकोला की आधिकारिक तस्वीरें जल्द अपडेट की जाएँगी।|ही छायाचित्रे प्रातिनिधिक रुग्णालय दृश्ये आहेत. आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालय, अकोला यांची अधिकृत छायाचित्रे लवकरच अद्ययावत केली जातील.
page_title|Akola, Maharashtra|अकोला, महाराष्ट्र|अकोला, महाराष्ट्र
contact_title|Hospital contact desk|अस्पताल संपर्क डेस्क|रुग्णालय संपर्क कक्ष
nav_main|Main navigation|मुख्य नेविगेशन|मुख्य मार्गदर्शन
nav_mobile|Mobile navigation|मोबाइल नेविगेशन|मोबाइल मार्गदर्शन
nav_footer|Footer navigation|पादलेख नेविगेशन|तळटीप मार्गदर्शन
nav_quick|Quick actions|त्वरित कार्य|जलद कृती
brand|Aadhar Charitable Multispeciality Hospital|आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल|आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालय
sample|Demo|डेमो|डेमो
pending_badge|Updating soon|जल्द अपडेट|लवकरच अद्ययावत
demo|Aadhar Charitable Multispeciality Hospital · Akola, Maharashtra (Demo)|आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल · अकोला, महाराष्ट्र (डेमो)|आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालय · अकोला, महाराष्ट्र (डेमो)
language|Language|भाषा|भाषा
home|Home|होम|मुख्यपृष्ठ
icu_nav|Level 1 ICU|लेवल 1 आईसीयू|लेव्हल 1 आयसीयू
departments|Departments|विभाग|विभाग
qr_nav|QR Patient Demo|QR रोगी डेमो|QR रुग्ण डेमो
rates|Tariff & packages|शुल्क और पैकेज|दर व पॅकेज
doctors|Our doctors|हमारे डॉक्टर|आमचे डॉक्टर
locations|Location|स्थान|ठिकाण
patient_info|Patient information|रोगी जानकारी|रुग्ण माहिती
appointment|Appointment|अपॉइंटमेंट|भेटीची वेळ
book|Book appointment|अपॉइंटमेंट बुक करें|भेटीची वेळ ठरवा
menu|Menu|मेन्यू|मेनू
hero_kicker|Akola, Maharashtra · 5-Bed Level 1 ICU|अकोला, महाराष्ट्र · 5-बेड लेवल 1 आईसीयू|अकोला, महाराष्ट्र · 5 खाटांचे लेव्हल 1 आयसीयू
hero_title|Compassionate multispeciality & critical care in Akola.|अकोला में संवेदनशील मल्टीस्पेशलिटी और गहन देखभाल।|अकोल्यात संवेदनशील मल्टीस्पेशालिटी आणि अतिदक्षता सेवा.
hero_desc|Aadhar Charitable Multispeciality Hospital provides 24x7 emergency support, a dedicated 5-bed Level 1 ICU, and a modern QR-based patient workflow.|आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल में 24x7 आपातकालीन सहायता, 5-बेड लेवल 1 आईसीयू और आधुनिक QR रोगी प्रणाली उपलब्ध है।|आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालयात 24x7 आपत्कालीन सेवा, 5 खाटांचे लेव्हल 1 आयसीयू आणि आधुनिक QR रुग्ण प्रणाली उपलब्ध आहे.
hero_alt|Aadhar Charitable Multispeciality Hospital illustrative exterior|आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल का सांकेतिक बाहरी दृश्य|आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालयाचे प्रातिनिधिक बाह्य दृश्य
icu_beds_stat|ICU Beds (Level 1)|आईसीयू बेड (लेवल 1)|आयसीयू खाटा (लेव्हल 1)
emergency|Emergency & ICU 24x7|आपातकालीन और आईसीयू 24x7|आपत्कालीन आणि आयसीयू 24x7
akola_stat|Akola|अकोला|अकोला
state|Maharashtra|महाराष्ट्र|महाराष्ट्र
qr_stat_label|QR Patient System Demo|QR रोगी प्रणाली डेमो|QR रुग्ण प्रणाली डेमो
stats_note|Hospital highlights|अस्पताल की मुख्य विशेषताएँ|रुग्णालयाची प्रमुख वैशिष्ट्ये
icu_eyebrow|Critical care unit|गहन देखभाल इकाई|अतिदक्षता विभाग
icu_title|Dedicated 5-Bed Level 1 ICU|समर्पित 5-बेड लेवल 1 आईसीयू|समर्पित 5-खाटांचे लेव्हल 1 आयसीयू
icu_desc|Our Intensive Care Unit is equipped for continuous Level 1 monitoring, critical care stabilization, and round-the-clock clinical observation in Akola.|हमारी गहन देखभाल इकाई (ICU) अकोला में निरंतर लेवल 1 निगरानी, गंभीर देखभाल और 24 घंटे चिकित्सीय देखरेख के लिए सुसज्जित है।|आमचा अतिदक्षता विभाग (ICU) अकोल्यात सतत लेव्हल 1 देखरेख, तातडीची अतिदक्षता काळजी आणि 24 तास वैद्यकीय निरीक्षणासाठी सुसज्ज आहे.
icu_metric_1_val|5 Beds|5 बेड|5 खाटा
icu_metric_1_lbl|Dedicated ICU capacity|समर्पित आईसीयू क्षमता|समर्पित आयसीयू क्षमता
icu_metric_2_val|Level 1|लेवल 1|लेव्हल 1
icu_metric_2_lbl|Standard critical care|मानक गहन देखभाल|मानक अतिदक्षता सेवा
icu_metric_3_val|24x7|24x7|24x7
icu_metric_3_lbl|Continuous monitoring|निरंतर निगरानी|सतत देखरेख
icu_alt|Modern Level 1 Intensive Care Unit bay with patient monitoring|रोगी निगरानी के साथ आधुनिक लेवल 1 आईसीयू|रुग्ण देखरेखीसह आधुनिक लेव्हल 1 आयसीयू
services|Departments & services|विभाग और सेवाएँ|विभाग आणि सेवा
services_desc|Core clinical services at Aadhar Charitable Multispeciality Hospital. Additional department details will be updated once confirmed.|आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल की प्रमुख सेवाएँ। अतिरिक्त विभाग विवरण पुष्टि के बाद अपडेट किए जाएँगे।|आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालयातील प्रमुख सेवा. अतिरिक्त विभागांचा तपशील निश्चित झाल्यावर अद्ययावत केला जाईल.
consult_dept|Outpatient care|बाह्य रोगी सेवा|बाह्यरुग्ण सेवा
consult_desc|General and specialist consultations (schedule updating soon).|सामान्य और विशेषज्ञ परामर्श (समय-सारणी जल्द अपडेट होगी)।|सर्वसाधारण आणि विशेषज्ञ सल्ला (वेळापत्रक लवकरच अद्ययावत होईल).
emergency_dept|Emergency care|आपातकालीन देखभाल|आपत्कालीन काळजी
emergency_desc|24x7 emergency assessment and urgent stabilization desk.|24x7 आपातकालीन आकलन और तत्काल देखभाल डेस्क।|24x7 आपत्कालीन मूल्यांकन आणि तातडीच्या काळजीसाठी कक्ष.
pathology|Pathology|पैथोलॉजी|रोगनिदान प्रयोगशाळा
pathology_desc|Sample collection and diagnostic laboratory testing.|नमूना संग्रह और नैदानिक प्रयोगशाला जाँच।|नमुना संकलन आणि निदान प्रयोगशाळा चाचण्या.
radiology|Radiology|रेडियोलॉजी|रेडिओलॉजी
radiology_desc|Diagnostic imaging support.|नैदानिक इमेजिंग सेवाएँ।|निदानासाठी प्रतिमा सेवा.
critical|Level 1 ICU (5 Beds)|लेवल 1 आईसीयू (5 बेड)|लेव्हल 1 आयसीयू (5 खाटा)
critical_desc|Dedicated 5-bed Level 1 intensive and monitored care.|समर्पित 5-बेड लेवल 1 गहन और निगरानी देखभाल।|समर्पित 5-खाटांची लेव्हल 1 अतिदक्षता आणि निरीक्षणाखालील काळजी.
inpatient|Inpatient care|अंतःरोगी सेवा|आंतररुग्ण सेवा
inpatient_desc|Ward and inpatient admission support.|वार्ड और अंतःरोगी भर्ती सेवाएँ।|कक्ष आणि आंतररुग्ण भरती सेवा.
rate_desc|Hospital tariff and health package details will be published once official rates are confirmed.|अस्पताल शुल्क और स्वास्थ्य पैकेज का विवरण आधिकारिक दरें तय होने के बाद प्रकाशित किया जाएगा।|अधिकृत दर निश्चित झाल्यावर रुग्णालय शुल्क आणि आरोग्य पॅकेजचा तपशील प्रसिद्ध केला जाईल.
rates_pending_title|Tariff & health packages updating soon|शुल्क और स्वास्थ्य पैकेज जल्द अपडेट होंगे|दरपत्रक आणि आरोग्य पॅकेज लवकरच अद्ययावत होतील
rates_pending_desc|All sample prices have been removed. Please contact the Aadhar Charitable Multispeciality Hospital desk in Akola for current consultation, ICU, and diagnostic charges.|सभी नमूना कीमतें हटा दी गई हैं। वर्तमान परामर्श, आईसीयू और जाँच शुल्क के लिए कृपया अकोला में आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल डेस्क से संपर्क करें।|सर्व नमुना दर काढून टाकण्यात आले आहेत. सद्य सल्ला, आयसीयू आणि तपासणी शुल्कासाठी कृपया अकोल्यातील आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालय कक्षाशी संपर्क साधा.
updated|Last updated|अंतिम अपडेट|शेवटचे अद्यतन
date|28 December 2026|28 दिसंबर 2026|28 डिसेंबर 2026
download|Download info sheet|जानकारी पत्रक डाउनलोड करें|माहिती पत्रक डाउनलोड करा
doctor_desc|Verified doctor profiles, qualifications, and OPD schedules will be updated once we receive the official hospital roster.|अस्पताल से आधिकारिक सूची प्राप्त होने के बाद सत्यापित डॉक्टर प्रोफाइल, योग्यताएँ और ओपीडी समय अपडेट किए जाएँगे।|रुग्णालयाकडून अधिकृत यादी मिळाल्यावर डॉक्टरांची प्रमाणित माहिती, पात्रता आणि ओपीडी वेळा अद्ययावत केल्या जातील.
doctors_pending_title|Doctor roster updating soon|डॉक्टरों की सूची जल्द अपडेट होगी|डॉक्टरांची यादी लवकरच अद्ययावत होईल
doctors_pending_desc|Dummy doctor profiles have been removed. Official specialist names, registration numbers, and OPD timings for Aadhar Charitable Multispeciality Hospital, Akola will appear here soon.|काल्पनिक डॉक्टर प्रोफाइल हटा दिए गए हैं। आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल, अकोला के विशेषज्ञों के आधिकारिक नाम और समय जल्द यहाँ दिखेंगे।|बनावट डॉक्टर प्रोफाइल काढून टाकले आहेत. आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालय, अकोला येथील तज्ज्ञ डॉक्टरांची अधिकृत नावे आणि वेळा लवकरच येथे दिसतील.
qr_eyebrow|Digital patient workflow|डिजिटल रोगी कार्यप्रणाली|डिजिटल रुग्ण कार्यप्रणाली
qr_title|QR-Based Patient System (Demo)|QR-आधारित रोगी प्रणाली (डेमो)|QR-आधारित रुग्ण प्रणाली (डेमो)
qr_desc|Patients and attendants can scan a bedside or OPD QR code to view live token status, care instructions, or report readiness.|रोगी और परिजन लाइव टोकन स्थिति, देखभाल निर्देश या रिपोर्ट की स्थिति देखने के लिए ओपीडी या बेडसाइड QR कोड स्कैन कर सकते हैं।|रुग्ण आणि नातेवाईक थेट टोकन स्थिती, काळजीच्या सूचना किंवा अहवाल स्थिती पाहण्यासाठी ओपीडी किंवा बेडजवळील QR कोड स्कॅन करू शकतात.
qr_step1|Scan OPD or Bedside QR|ओपीडी या बेडसाइड QR स्कैन करें|ओपीडी किंवा बेडजवळील QR स्कॅन करा
qr_step1d|Each registration slip and ICU/ward bed has a unique QR code.|प्रत्येक पंजीकरण पर्ची और आईसीयू/वार्ड बेड पर एक अद्वितीय QR कोड होता है।|प्रत्येक नोंदणी पावतीवर आणि आयसीयू/वॉर्ड खाटेवर एक स्वतंत्र QR कोड असतो.
qr_step2|Instant Status & Instructions|तुरंत स्थिति और निर्देश|त्वरित स्थिती आणि सूचना
qr_step2d|Check queue position, preparation notes, or care updates on your phone.|अपने फ़ोन पर कतार की स्थिति, जाँच की तैयारी या देखभाल अपडेट देखें।|तुमच्या फोनवर रांगेची स्थिती, तपासणीची तयारी किंवा काळजीचे अपडेट पाहा.
qr_step3|Quick Report Access|रिपोर्ट तक त्वरित पहुँच|अहवालापर्यंत जलद प्रवेश
qr_step3d|View when diagnostic reports are ready for collection or doctor review.|जानें कि जाँच रिपोर्ट संग्रह या डॉक्टर की समीक्षा के लिए कब तैयार हैं।|तपासणी अहवाल कधी तयार आहेत ते तपासा.
qr_tab_opd|OPD Token QR|ओपीडी टोकन QR|ओपीडी टोकन QR
qr_tab_icu|ICU Bed QR|आईसीयू बेड QR|आयसीयू बेड QR
qr_tab_report|Lab Report QR|लैब रिपोर्ट QR|प्रयोगशाळा अहवाल QR
qr_simulate|Simulate QR Scan|QR स्कैन डेमो चलाएँ|QR स्कॅन डेमो पहा
qr_lbl_token|Reference|संदर्भ|संदर्भ
qr_lbl_dept|Unit|इकाई|विभाग
qr_lbl_status|Status|स्थिति|स्थिती
qr_opd_title|OPD Registration QR · Demo|ओपीडी पंजीकरण QR · डेमो|ओपीडी नोंदणी QR · डेमो
qr_opd_token|Token #A-12 (Demo)|टोकन #A-12 (डेमो)|टोकन #A-12 (डेमो)
qr_opd_dept|Outpatient Desk · Akola|ओपीडी डेस्क · अकोला|ओपीडी कक्ष · अकोला
qr_opd_status|Checked in · 2 patients ahead|चेक-इन पूर्ण · 2 रोगी आगे|नोंदणी पूर्ण · 2 रुग्ण पुढे
qr_opd_note|Demo preview only. Live hospital tokens connect to reception.|केवल डेमो पूर्वावलोकन। लाइव टोकन रिसेप्शन से जुड़ते हैं।|केवळ डेमो पूर्वदृश्य. थेट टोकन रिसेप्शनशी जोडलेले असतात.
qr_icu_title|Level 1 ICU Bed QR · Demo|लेवल 1 आईसीयू बेड QR · डेमो|लेव्हल 1 आयसीयू खाट QR · डेमो
qr_icu_token|ICU Bed 03 of 05|आईसीयू बेड 03 / 05|आयसीयू खाट 03 / 05
qr_icu_dept|Level 1 Critical Care · Akola|लेवल 1 गहन देखभाल · अकोला|लेव्हल 1 अतिदक्षता · अकोला
qr_icu_status|24x7 Monitored · Attendant briefing at 5 PM|24x7 निगरानी · परिजन जानकारी शाम 5 बजे|24x7 देखरेख · नातेवाईक माहिती सायं. 5 वाजता
qr_icu_note|Demo preview only. Designed for transparent attendant updates.|केवल डेमो पूर्वावलोकन। परिजनों को स्पष्ट अपडेट देने के लिए।|केवळ डेमो पूर्वदृश्य. नातेवाईकांना स्पष्ट माहिती देण्यासाठी.
qr_rep_title|Diagnostic Report QR · Demo|जाँच रिपोर्ट QR · डेमो|तपासणी अहवाल QR · डेमो
qr_rep_token|Lab ID #AKL-204 (Demo)|लैब ID #AKL-204 (डेमो)|लॅब ID #AKL-204 (डेमो)
qr_rep_dept|Pathology & Diagnostics|पैथोलॉजी और निदान|रोगनिदान प्रयोगशाळा
qr_rep_status|Ready for doctor review|डॉक्टर की समीक्षा के लिए तैयार|डॉक्टरांच्या तपासणीसाठी तयार
qr_rep_note|Demo preview only. No real patient data is stored here.|केवल डेमो पूर्वावलोकन। यहाँ कोई वास्तविक रोगी डेटा संग्रहीत नहीं है।|केवळ डेमो पूर्वदृश्य. येथे कोणताही प्रत्यक्ष रुग्ण डेटा साठवला जात नाही.
schemes|Schemes & insurance|योजनाएँ और बीमा|योजना आणि विमा
scheme_desc|Approved government schemes and empanelled insurers will be listed once hospital documentation is confirmed.|अस्पताल दस्तावेज़ की पुष्टि के बाद स्वीकृत सरकारी योजनाएँ और बीमा कंपनियाँ सूचीबद्ध की जाएँगी।|रुग्णालयाच्या कागदपत्रांची खात्री झाल्यावर मान्यताप्राप्त सरकारी योजना आणि विमा कंपन्यांची यादी दिली जाईल.
insurer1|Cashless TPA (Updating soon)|कैशलेस TPA (जल्द अपडेट)|कॅशलेस TPA (लवकरच अद्ययावत)
insurer2|Charitable Support Desk|चैरिटेबल सहायता डेस्क|धर्मादाय सहाय्य कक्ष
certificates|Registration & certificates|पंजीकरण और प्रमाणपत्र|नोंदणी आणि प्रमाणपत्रे
hospital_reg|Hospital registration number|अस्पताल पंजीकरण संख्या|रुग्णालय नोंदणी क्रमांक
reg_pending|Updating with official hospital details|आधिकारिक अस्पताल विवरण के साथ अपडेट हो रहा है|अधिकृत रुग्णालय तपशीलांसह लवकरच अद्ययावत होईल
preview|Certificate preview|प्रमाणपत्र पूर्वावलोकन|प्रमाणपत्र पूर्वदृश्य
preview_note|Placeholder administrative preview. Official registration details for Aadhar Charitable Multispeciality Hospital, Akola will be added once received.|प्लेसहोल्डर प्रशासनिक पूर्वावलोकन। आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल, अकोला का आधिकारिक पंजीकरण विवरण प्राप्त होने पर जोड़ा जाएगा।|प्रातिनिधिक प्रशासकीय पूर्वदृश्य. आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालय, अकोला यांचा अधिकृत नोंदणी तपशील मिळाल्यावर जोडला जाईल.
rights|Patients’ rights charter|रोगी अधिकार चार्टर|रुग्ण हक्क सनद
rights_pending|Official charter wording pending|आधिकारिक चार्टर का पाठ लंबित है|अधिकृत सनदेचा मजकूर प्रलंबित आहे
rights_desc|This space is reserved for the hospital’s approved official wording.|यह स्थान अस्पताल के अनुमोदित आधिकारिक पाठ के लिए है।|ही जागा रुग्णालयाच्या मंजूर अधिकृत मजकुरासाठी राखीव आहे.
grievance|Complaints & grievance|शिकायत और निवारण|तक्रारी आणि निवारण
grievance_desc|Use the demo grievance form or contact the hospital desk.|डेमो शिकायत फॉर्म का उपयोग करें या अस्पताल डेस्क से संपर्क करें।|डेमो तक्रार फॉर्म वापरा किंवा रुग्णालय कक्षाशी संपर्क करा.
contact_person|Contact person|संपर्क व्यक्ति|संपर्क व्यक्ती
grievance_name|Hospital Grievance Desk (Akola)|अस्पताल शिकायत डेस्क (अकोला)|रुग्णालय तक्रार कक्ष (अकोला)
phone|Phone|फ़ोन|फोन
email|Email|ईमेल|ईमेल
name|Full name|पूरा नाम|पूर्ण नाव
name_hint|Enter your name|अपना नाम लिखें|तुमचे नाव लिहा
message|Complaint details|शिकायत का विवरण|तक्रारीचा तपशील
message_hint|Describe the issue without sensitive medical details|संवेदनशील चिकित्सा विवरण के बिना समस्या लिखें|संवेदनशील वैद्यकीय तपशील न देता समस्या लिहा
submit_grievance|Submit demo complaint|डेमो शिकायत भेजें|डेमो तक्रार पाठवा
demo_form|Demo only. This form does not send or store information.|केवल डेमो। यह फॉर्म जानकारी भेजता या संग्रहीत नहीं करता।|फक्त डेमो. हा फॉर्म माहिती पाठवत किंवा साठवत नाही.
form_done|Demo submission complete. No information was sent or stored.|डेमो सबमिशन पूरा हुआ। कोई जानकारी भेजी या संग्रहीत नहीं की गई।|डेमो सबमिशन पूर्ण झाले. माहिती पाठवली किंवा साठवली नाही.
location_desc|Serving Akola, Maharashtra with 24x7 emergency and Level 1 ICU care. Exact street address will be updated once confirmed.|अकोला, महाराष्ट्र में 24x7 आपातकालीन और लेवल 1 आईसीयू देखभाल। सटीक पता पुष्टि के बाद अपडेट किया जाएगा।|अकोला, महाराष्ट्र येथे 24x7 आपत्कालीन आणि लेव्हल 1 आयसीयू सेवा. अचूक पत्ता निश्चित झाल्यावर अद्ययावत केला जाईल.
akola_campus|Akola, Maharashtra|अकोला, महाराष्ट्र|अकोला, महाराष्ट्र
address|Akola, Maharashtra (Exact address updating soon)|अकोला, महाराष्ट्र (सटीक पता जल्द अपडेट होगा)|अकोला, महाराष्ट्र (अचूक पत्ता लवकरच अद्ययावत होईल)
hours|Emergency & ICU|आपातकालीन और आईसीयू|आपत्कालीन आणि आयसीयू
hours_value|Open 24x7 · OPD timings updating soon|24x7 खुला · ओपीडी समय जल्द अपडेट होगा|24x7 सुरू · ओपीडी वेळा लवकरच अद्ययावत होतील
map|Open Akola map|अकोला का नक्शा खोलें|अकोल्याचा नकाशा उघडा
map_note|Map currently shows Akola city. Exact hospital pin will be updated with the street address.|नक्शा वर्तमान में अकोला शहर दिखाता है। सटीक पते के साथ पिन अपडेट किया जाएगा।|नकाशा सध्या अकोला शहर दाखवतो. अचूक पत्त्यासह पिन अद्ययावत केला जाईल.
journey|Patient journey|रोगी की यात्रा|रुग्णाचा प्रवास
journey_desc|A simple guide from booking and QR check-in to follow-up.|बुकिंग और QR चेक-इन से फॉलो-अप तक सरल मार्गदर्शिका।|बुकिंग आणि QR चेक-इनपासून पाठपुराव्यापर्यंत सोपी मार्गदर्शिका.
step1|Booking|बुकिंग|बुकिंग
step1d|Request a visit online or call the Akola hospital desk.|ऑनलाइन मुलाकात का अनुरोध करें या अकोला अस्पताल डेस्क पर कॉल करें।|ऑनलाइन भेटीची विनंती करा किंवा अकोला रुग्णालय कक्षाला फोन करा.
step2|QR Check-in|QR चेक-इन|QR चेक-इन
step2d|Scan your OPD or bedside QR code for quick token and care details.|त्वरित टोकन और देखभाल विवरण के लिए अपना ओपीडी या बेडसाइड QR कोड स्कैन करें।|त्वरित टोकन आणि काळजीच्या तपशीलासाठी ओपीडी किंवा बेडजवळील QR कोड स्कॅन करा.
step3|Tests and care|जाँच और देखभाल|चाचण्या आणि काळजी
step3d|Complete prescribed lab tests, imaging, or monitored care.|निर्धारित लैब जाँच, इमेजिंग या निगरानी देखभाल पूरी करें।|नियोजित प्रयोगशाळा चाचण्या, इमेजिंग किंवा निरीक्षणाखालील काळजी घ्या.
step4|Consultation|परामर्श|सल्ला
step4d|Discuss your report and next steps with your doctor.|डॉक्टर से अपनी रिपोर्ट और अगले चरणों पर चर्चा करें।|डॉक्टरांशी अहवाल आणि पुढील उपचारांवर चर्चा करा.
step5|Follow-up|फॉलो-अप|पाठपुरावा
step5d|Arrange a follow-up visit if advised.|सलाह मिलने पर अगली मुलाकात तय करें।|सल्ल्यानुसार पुढील भेट ठरवा.
faq|Frequently asked questions|अक्सर पूछे जाने वाले प्रश्न|नेहमी विचारले जाणारे प्रश्न
faq1|How do I book an appointment?|अपॉइंटमेंट कैसे बुक करें?|भेटीची वेळ कशी ठरवावी?
faq1a|Use the appointment form below or the Call / WhatsApp contact buttons.|नीचे दिए गए अपॉइंटमेंट फॉर्म या कॉल / व्हाट्सऐप बटन का उपयोग करें।|खालील भेटीचा फॉर्म किंवा कॉल / व्हॉट्सअॅप बटणे वापरा.
faq2|What ICU facilities are available?|कौन सी आईसीयू सुविधाएँ उपलब्ध हैं?|कोणत्या आयसीयू सुविधा उपलब्ध आहेत?
faq2a|Aadhar Charitable Multispeciality Hospital features a dedicated 5-bed Level 1 ICU with 24x7 monitoring.|आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल में 24x7 निगरानी के साथ समर्पित 5-बेड लेवल 1 आईसीयू है।|आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालयात 24x7 देखरेखीसह समर्पित 5-खाटांचे लेव्हल 1 आयसीयू आहे.
faq3|How does the QR-based patient system work?|QR-आधारित रोगी प्रणाली कैसे काम करती है?|QR-आधारित रुग्ण प्रणाली कशी काम करते?
faq3a|Try the interactive QR Patient System demo above to see OPD token, ICU bed, and report tracking.|ओपीडी टोकन, आईसीयू बेड और रिपोर्ट ट्रैकिंग देखने के लिए ऊपर दिया गया QR डेमो आज़माएँ।|ओपीडी टोकन, आयसीयू खाट आणि अहवाल स्थिती पाहण्यासाठी वरील QR डेमो वापरून पहा.
faq4|Where is the hospital located?|अस्पताल कहाँ स्थित है?|रुग्णालय कुठे आहे?
faq4a|Akola, Maharashtra. Exact street address and official contact numbers are being updated.|अकोला, महाराष्ट्र। सटीक पता और आधिकारिक संपर्क नंबर अपडेट किए जा रहे हैं।|अकोला, महाराष्ट्र. अचूक पत्ता आणि अधिकृत संपर्क क्रमांक अद्ययावत केले जात आहेत.
visit_plan|Plan your visit|अपनी मुलाकात की योजना|तुमच्या भेटीचे नियोजन
appointment_desc|Book an appointment at Aadhar Charitable Multispeciality Hospital, Akola or reach our desk directly.|अकोला में आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल में अपॉइंटमेंट बुक करें या सीधे संपर्क करें।|अकोला येथील आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालयात भेटीची वेळ ठरवा किंवा थेट संपर्क साधा.
select_location|Location|स्थान|ठिकाण
preferred_date|Preferred date|पसंदीदा तारीख|पसंतीची तारीख
consent|I consent to use of these details for this demo appointment request. Read the privacy note.|मैं इस डेमो अपॉइंटमेंट अनुरोध के लिए इन विवरणों के उपयोग की सहमति देता/देती हूँ। गोपनीयता नोट पढ़ें।|या डेमो भेटीच्या विनंतीसाठी तपशील वापरण्यास माझी संमती आहे. गोपनीयता नोंद वाचा.
request|Request appointment|अपॉइंटमेंट अनुरोध|भेटीची विनंती
call|Call|कॉल|कॉल
whatsapp|WhatsApp|व्हाट्सऐप|व्हॉट्सअॅप
directions|Directions|रास्ता|दिशा
emergency_short|Emergency|आपातकाल|आपत्काल
emergency_note|24x7 Emergency & ICU Desk|24x7 आपातकालीन और आईसीयू डेस्क|24x7 आपत्कालीन आणि आयसीयू कक्ष
contact_demo|Demo contact placeholder. Official Akola hospital phone and WhatsApp numbers will be updated soon.|डेमो संपर्क प्लेसहोल्डर। अकोला अस्पताल के आधिकारिक फ़ोन और व्हाट्सऐप नंबर जल्द अपडेट किए जाएँगे।|डेमो संपर्क प्लेसहोल्डर. अकोला रुग्णालयाचे अधिकृत फोन आणि व्हॉट्सअॅप क्रमांक लवकरच अद्ययावत केले जातील.
close|Close|बंद करें|बंद करा
privacy|Privacy note|गोपनीयता नोट|गोपनीयता नोंद
privacy_desc|This demo does not transmit or store form entries. Do not enter real medical information.|यह डेमो फॉर्म की जानकारी भेजता या संग्रहीत नहीं करता। वास्तविक चिकित्सा जानकारी न लिखें।|हा डेमो फॉर्ममधील माहिती पाठवत किंवा साठवत नाही. खरी वैद्यकीय माहिती भरू नका.
footer_note|Aadhar Charitable Multispeciality Hospital · Akola, Maharashtra|आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल · अकोला, महाराष्ट्र|आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालय · अकोला, महाराष्ट्र
skip|Skip to content|मुख्य सामग्री पर जाएँ|मुख्य मजकुराकडे जा
""")

entries("""
intro_title|Multispeciality care & 5-bed Level 1 ICU|मल्टीस्पेशलिटी देखभाल और 5-बेड लेवल 1 आईसीयू|मल्टीस्पेशालिटी सेवा आणि 5-खाटांचे लेव्हल 1 आयसीयू
intro_desc|Designed around clear patient communication, 24x7 critical care readiness, and a QR-enabled patient experience in Akola.|अकोला में स्पष्ट रोगी संवाद, 24x7 गहन देखभाल और QR-आधारित रोगी अनुभव के लिए निर्मित।|अकोल्यात स्पष्ट रुग्ण संवाद, 24x7 अतिदक्षता सज्जता आणि QR-आधारित रुग्ण अनुभवासाठी डिझाइन केलेले.
journey_link|Explore patient journey|रोगी की यात्रा देखें|रुग्णाचा प्रवास पाहा
packages_desc|Health check packages and tariff details will be updated once finalized by the hospital.|अस्पताल द्वारा तय किए जाने के बाद स्वास्थ्य जाँच पैकेज और शुल्क विवरण अपडेट किए जाएँगे।|रुग्णालयाकडून निश्चित झाल्यावर आरोग्य तपासणी पॅकेज आणि शुल्काचा तपशील अद्ययावत केला जाईल.
package|Health packages|स्वास्थ्य पैकेज|आरोग्य पॅकेज
about|About|हमारे बारे में|आमच्याविषयी
contact|Contact|संपर्क|संपर्क
services_nav|Services|सेवाएँ|सेवा
about_title|About Aadhar Charitable Multispeciality Hospital|आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल के बारे में|आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालयाविषयी
mission|Our approach to care in Akola|अकोला में देखभाल का हमारा दृष्टिकोण|अकोल्यात काळजीबाबत आमचा दृष्टिकोन
mission_desc|Providing accessible multispeciality healthcare, a 5-bed Level 1 ICU, and transparent patient communication for Akola and nearby communities.|अकोला और आसपास के समुदायों के लिए सुलभ मल्टीस्पेशलिटी स्वास्थ्य सेवा, 5-बेड लेवल 1 आईसीयू और पारदर्शी संवाद।|अकोला आणि आसपासच्या नागरिकांसाठी सुलभ मल्टीस्पेशालिटी आरोग्यसेवा, 5 खाटांचे लेव्हल 1 आयसीयू आणि पारदर्शक संवाद.
values|What guides our care|हमारी देखभाल के मार्गदर्शक सिद्धांत|आमच्या काळजीची दिशा
care_value|Patient-centred care|रोगी-केंद्रित देखभाल|रुग्णकेंद्रित काळजी
care_value_desc|Make space for questions and individual needs.|प्रश्नों और व्यक्तिगत ज़रूरतों के लिए जगह दें।|प्रश्न आणि वैयक्तिक गरजांसाठी वेळ द्या.
personal_value|Personal attention|व्यक्तिगत ध्यान|वैयक्तिक लक्ष
personal_value_desc|Discuss care options with each patient.|हर रोगी से देखभाल के विकल्पों पर चर्चा करें।|प्रत्येक रुग्णाशी काळजीच्या पर्यायांवर चर्चा करा.
prevention_value|Critical & preventive care|गहन और निवारक देखभाल|अतिदक्षता आणि प्रतिबंधात्मक काळजी
prevention_value_desc|Combine 24x7 Level 1 ICU readiness with routine health guidance.|24x7 लेवल 1 आईसीयू तत्परता और नियमित स्वास्थ्य मार्गदर्शन।|24x7 लेव्हल 1 आयसीयू सज्जता आणि नियमित आरोग्य मार्गदर्शन.
transparency_value|Clear information|स्पष्ट जानकारी|स्पष्ट माहिती
transparency_value_desc|Keep patients informed with QR-based updates and clear guidance.|QR-आधारित अपडेट और स्पष्ट मार्गदर्शन से रोगियों को सूचित रखें।|QR-आधारित अपडेट आणि स्पष्ट मार्गदर्शनाद्वारे रुग्णांना माहिती द्या.
contact_intro|Reach Aadhar Charitable Multispeciality Hospital, Akola or use the demo message form below.|अकोला में आधार चैरिटेबल मल्टीस्पेशलिटी अस्पताल से संपर्क करें या नीचे डेमो संदेश फॉर्म का उपयोग करें।|अकोला येथील आधार चॅरिटेबल मल्टीस्पेशालिटी रुग्णालयाशी संपर्क साधा किंवा खालील डेमो संदेश फॉर्म वापरा.
email_us|Send us an email|हमें ईमेल करें|आम्हाला ईमेल करा
phone_us|Call the desk|डेस्क पर कॉल करें|कक्षाला फोन करा
message_us|Send a message|संदेश भेजें|संदेश पाठवा
first_name|First name|पहला नाम|पहिले नाव
last_name|Last name|उपनाम|आडनाव
subject|Subject|विषय|विषय
message_general|Message|संदेश|संदेश
message_general_hint|Write your message|अपना संदेश लिखें|तुमचा संदेश लिहा
send_message|Submit demo message|डेमो संदेश भेजें|डेमो संदेश पाठवा
photo_credit|Photo credit|फोटो श्रेय|छायाचित्र श्रेय
footer_explore|Explore|जानें|माहिती
footer_patient|Patient resources|रोगी संसाधन|रुग्ण मार्गदर्शक
footer_support|Help & information|सहायता और जानकारी|मदत आणि माहिती
privacy_data|Form information|फॉर्म की जानकारी|फॉर्ममधील माहिती
privacy_data_desc|Demo forms do not transmit or store your entries.|डेमो फॉर्म आपकी जानकारी भेजते या संग्रहीत नहीं करते।|डेमो फॉर्म तुमची माहिती पाठवत किंवा साठवत नाहीत.
privacy_choice|Your privacy|आपकी गोपनीयता|तुमची गोपनीयता
privacy_choice_desc|Use sample details only. Avoid entering medical records or sensitive information.|केवल नमूना विवरण दें। चिकित्सा रिकॉर्ड या संवेदनशील जानकारी न लिखें।|फक्त नमुना तपशील वापरा. वैद्यकीय नोंदी किंवा संवेदनशील माहिती भरू नका.
privacy_contact|Privacy contact|गोपनीयता संपर्क|गोपनीयता संपर्क
grievance_steps|How to raise a concern|शिकायत कैसे दर्ज करें|तक्रार कशी नोंदवावी
grievance_step1|Describe the issue clearly.|समस्या स्पष्ट रूप से लिखें।|समस्या स्पष्टपणे लिहा.
grievance_step2|Include a contact detail for a response.|जवाब के लिए संपर्क विवरण दें।|उत्तरासाठी संपर्क तपशील द्या.
grievance_step3|Use the form to try the demo process.|डेमो प्रक्रिया के लिए फॉर्म का उपयोग करें।|डेमो प्रक्रिया पाहण्यासाठी फॉर्म वापरा.
grievance_form_link|Go to complaint form|शिकायत फॉर्म पर जाएँ|तक्रार फॉर्मकडे जा
""")

def tr(k):return f'<span data-i18n="{k}">{escape(T[k]["en"])}</span>'
def opt(k,value):return f'<option value="{value}" data-i18n="{k}">{escape(T[k]["en"])}</option>'
def attr(k,name):return f'{name}="{escape(T[k]["en"],quote=True)}" data-i18n-{name}="{k}"'
def heading(k,desc=None,eyebrow=None):
    return '<div class="h-section-heading">'+(f'<div class="h-eyebrow">{tr(eyebrow)}</div>' if eyebrow else '')+f'<h2>{tr(k)}</h2>'+(f'<p>{tr(desc)}</p>' if desc else '')+'</div>'
def badge(k='sample'):return f'<span class="h-badge">{tr(k)}</span>'
def button(k,href,secondary=False):return f'<a class="button {"h-secondary" if secondary else "is-primary"} h-button" href="{href}">{tr(k)}</a>'
def section(id,inner,cls=''):return f'<section id="{id}" class="h-section {cls}"><div class="h-container">{inner}</div></section>'
icons={
 'cross':'<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
 'call':'<path d="M7 3l3 5-2 2c1.5 3 3 4.5 6 6l2-2 5 3-1 4C10 21 3 14 3 5z"/>',
 'whatsapp':'<path d="M4 20l1.5-4A8 8 0 1 1 9 19l-5 1z"/><path d="M9 8c0 4 3 7 7 7"/>',
 'directions':'<path d="M12 22s7-7 7-13a7 7 0 0 0-14 0c0 6 7 13 7 13z"/><circle cx="12" cy="9" r="2"/>',
 'emergency':'<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z"/>',
 'departments':'<path d="M3 21h18M5 21V8l7-5 7 5v13M9 21v-6h6v6M10 9h4"/>',
 'pathology':'<path d="M9 3h6M10 3v7l-5 8a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-8V3M8 15h8"/>',
 'radiology':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="4"/>',
 'critical':'<path d="M2 12h5l3-7 4 14 3-7h5"/>',
 'inpatient':'<path d="M3 18V6m0 9h18v5m0-5v-4H9v4M5 10h3v5"/>',
 'qr':'<path d="M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM6 6h1v1H6zM17 6h1v1h-1zM6 17h1v1H6zM14 14h3v3h-3zM19 14h2v2h-2zM14 19h2v2h-2zM18 18h3v3h-3z"/>',
}
def icon(k):return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icons[k]}</svg>'

nav_items=[('home','index.html'),('icu_nav','index.html#icu'),('services_nav','index.html#departments'),('qr_nav','index.html#qr-system'),('about','company-pages/about.html'),('contact','contact-pages/contact-v2.html')]
def nav_links():
    return ''.join(f'<a href="{href}">{tr(key)}</a>' for key,href in nav_items)

header=f'''<a class="h-skip" href="#main">{tr('skip')}</a>
<header class="h-header"><div class="h-header-inner">
<a class="h-brand" href="index.html"><span class="h-brand-icon">{icon('cross')}</span>{tr('brand')}</a>
<nav class="h-desktop-nav" {attr('nav_main','aria-label')}>{nav_links()}</nav>
<div class="h-header-actions"><label class="h-language"><span class="h-sr">{tr('language')}</span>
<select id="language-switcher" {attr('language','aria-label')}><option value="mr">मराठी</option><option value="hi">हिन्दी</option><option value="en" selected>English</option></select></label>
{button('book','index.html#appointment')}</div>
<details class="h-mobile-menu"><summary>{tr('menu')}</summary><nav {attr('nav_mobile','aria-label')}>{nav_links()}</nav></details>
</div></header>'''

hero=f'''<main id="main"><section id="top" class="h-hero-wrap"><div class="h-hero">
<img src="media/hospital-exterior.jpg" {attr('hero_alt','alt')} fetchpriority="high">
<div class="h-hero-content"><div class="h-hero-kicker">{tr('hero_kicker')}</div><h1>{tr('hero_title')}</h1><p>{tr('hero_desc')}</p>
<div class="h-hero-actions">{button('book','#appointment')}{button('icu_nav','#icu',True)}</div></div>
<div class="h-hero-note">{badge()}</div></div></section>'''

stats='<div class="h-stats h-container" '+attr('stats_note','aria-label')+'>'
for val_html,k in [('5','icu_beds_stat'),('24x7','emergency'),(tr('akola_stat'),'state'),('QR','qr_stat_label')]:
    stats+=f'<div class="h-stat"><strong>{val_html}</strong><div>{tr(k)}</div></div>'
stats+='</div>'

intro_block=f'''<section class="h-section h-intro"><div class="h-container h-split">
<div class="h-intro-image"><img src="media/hospital-corridor.jpg" alt="" loading="lazy"></div>
<div>{heading('intro_title','intro_desc')}{button('journey_link','#patient-journey',True)}</div></div></section>'''

icu_section=f'''<div class="h-split h-icu-split">
<div class="h-icu-photo"><img src="media/icu-care.jpg" {attr('icu_alt','alt')} loading="lazy"></div>
<div>{heading('icu_title','icu_desc','icu_eyebrow')}
<div class="h-icu-highlights">
<div class="h-icu-metric"><strong>{tr('icu_metric_1_val')}</strong><span>{tr('icu_metric_1_lbl')}</span></div>
<div class="h-icu-metric"><strong>{tr('icu_metric_2_val')}</strong><span>{tr('icu_metric_2_lbl')}</span></div>
<div class="h-icu-metric"><strong>{tr('icu_metric_3_val')}</strong><span>{tr('icu_metric_3_lbl')}</span></div>
</div>
<div class="h-icu-actions">{button('book','#appointment')}{button('contact','contact-pages/contact-v2.html',True)}</div>
</div></div>'''

departments=heading('services','services_desc')
departments+='<div class="h-grid h-grid-3">'
for title,desc,ico in [('consult_dept','consult_desc','departments'),('emergency_dept','emergency_desc','emergency'),('critical','critical_desc','critical'),('pathology','pathology_desc','pathology'),('radiology','radiology_desc','radiology'),('inpatient','inpatient_desc','inpatient')]:
    departments+=f'<article class="h-card h-dept-card"><div class="h-icon">{icon(ico)}</div><h3>{tr(title)}</h3><p>{tr(desc)}</p></article>'
departments+='</div>'

qr_demo=f'''<div class="h-split">
<div>{heading('qr_title','qr_desc','qr_eyebrow')}
<div class="h-qr-steps">
<div class="h-qr-step"><span>1</span><div><b>{tr('qr_step1')}</b><p class="h-note">{tr('qr_step1d')}</p></div></div>
<div class="h-qr-step"><span>2</span><div><b>{tr('qr_step2')}</b><p class="h-note">{tr('qr_step2d')}</p></div></div>
<div class="h-qr-step"><span>3</span><div><b>{tr('qr_step3')}</b><p class="h-note">{tr('qr_step3d')}</p></div></div>
</div></div>
<div class="h-qr-card">
<div class="h-qr-tabs" role="group" {attr('qr_title','aria-label')}>
<button type="button" data-qr-mode="opd" aria-pressed="true">{tr('qr_tab_opd')}</button>
<button type="button" data-qr-mode="icu" aria-pressed="false">{tr('qr_tab_icu')}</button>
<button type="button" data-qr-mode="report" aria-pressed="false">{tr('qr_tab_report')}</button>
</div>
<div class="h-qr-stage">
<div class="h-qr-code" aria-hidden="true">{icon('qr')}</div>
<div class="h-qr-preview">
<div>{badge()}</div>
<h3 id="qr-demo-title">{tr('qr_opd_title')}</h3>
<dl>
<dt>{tr('qr_lbl_token')}</dt><dd id="qr-demo-token">{tr('qr_opd_token')}</dd>
<dt>{tr('qr_lbl_dept')}</dt><dd id="qr-demo-dept">{tr('qr_opd_dept')}</dd>
<dt>{tr('qr_lbl_status')}</dt><dd id="qr-demo-status">{tr('qr_opd_status')}</dd>
</dl>
<p class="h-note" id="qr-demo-note">{tr('qr_opd_note')}</p>
</div></div>
<div><button type="button" class="button is-primary h-button" id="qr-simulate-scan">{tr('qr_simulate')}</button></div>
</div></div>'''

doctors=heading('doctors','doctor_desc')+f'''<div class="h-reserved">{badge('pending_badge')}<h3>{tr('doctors_pending_title')}</h3><p>{tr('doctors_pending_desc')}</p></div>'''

rates_and_packages=heading('rates','rate_desc')+f'''<div class="h-reserved">{badge('pending_badge')}<h3>{tr('rates_pending_title')}</h3><p>{tr('rates_pending_desc')}</p>
<div class="h-icu-actions">{button('book','#appointment')}<a class="button h-button h-secondary" id="pdf-download" href="downloads/rates-en.pdf" download>{tr('download')}</a></div></div>'''

locations=heading('locations','location_desc')+f'''<div class="h-location-single">
<article class="h-location-showcase"><div class="h-location-visual">
<img src="media/hospital-exterior.jpg" {attr('hero_alt','alt')} loading="lazy"><div class="h-location-overlay">{badge('pending_badge')}<h3>{tr('akola_campus')}</h3>
<p>{tr('address')}</p><p>{tr('hours_value')}</p></div></div>
<p class="h-note h-photo-note">{tr('photo_note')}</p></article>
<div class="h-location-map-card">
<h3>{tr('akola_campus')}</h3>
<p class="h-note">{tr('map_note')}</p>
<iframe {attr('map','title')} loading="lazy" src="https://maps.google.com/maps?q=Akola%2CMaharashtra%2CIndia&amp;output=embed"></iframe>
<a class="h-text-link" href="https://maps.google.com/?q=Akola%2CMaharashtra%2CIndia" target="_blank" rel="noopener noreferrer">{tr('map')} ↗</a>
</div></div>'''

schemes=heading('schemes','scheme_desc')+'<div class="h-grid h-grid-4">'
for label in ['PM-JAY','MJPJAY',tr('insurer1'),tr('insurer2')]:
    schemes+=f'<div class="h-card h-scheme">{badge("pending_badge")}<h3>{label}</h3></div>'
schemes+='</div>'

cert=heading('certificates')+f'''<div class="h-card h-cert"><div><p>{tr('hospital_reg')} {badge('pending_badge')}</p><strong>{tr('reg_pending')}</strong></div>
<details><summary>{tr('preview')}</summary><div class="h-certificate"><div class="h-watermark">DEMO</div>
<h3>{tr('brand')}</h3><p>{tr('akola_campus')}</p><p>{tr('date')}</p><p>{tr('preview_note')}</p></div></details></div>'''

rights=heading('rights')+f'<div class="h-reserved"><h3>{tr("rights_pending")}</h3><p>{tr("rights_desc")}</p></div>'

grievance=heading('grievance','grievance_desc')+f'''<div class="h-split"><div class="h-card h-contact"><h3>{tr('contact_person')}</h3><p>{tr('grievance_name')} {badge()}</p>
<dl><dt>{tr('phone')}</dt><dd>+91 00000 00000</dd><dt>{tr('email')}</dt><dd>contact@example.com</dd></dl>
<div class="h-grievance-guide"><h3>{tr('grievance_steps')}</h3><ol><li>{tr('grievance_step1')}</li>
<li>{tr('grievance_step2')}</li><li>{tr('grievance_step3')}</li></ol>
<a class="h-text-link" href="index.html#grievance-form">{tr('grievance_form_link')} ↓</a></div></div>
<form id="grievance-form" class="h-form" data-demo-form><label>{tr('name')}<input required {attr('name_hint','placeholder')} autocomplete="off"></label>
<label>{tr('email')}<input type="email" required placeholder="sample@example.com" autocomplete="off"></label>
<label>{tr('message')}<textarea required rows="4" {attr('message_hint','placeholder')}></textarea></label>
<p class="h-note">{tr('demo_form')}</p><button class="button is-primary h-button" type="submit">{tr('submit_grievance')}</button><p class="h-form-status" role="status"></p></form></div>'''

journey=heading('journey','journey_desc')+'<div class="h-journey-showcase">'
for i,photo in enumerate(['hospital-corridor','hospital-exterior','hospital-imaging','hospital-consultation','hospital-community'],1):
    curve=''
    if i<5:
        a,b=(0,64) if i%2 else (64,0)
        curve=f'<svg class="h-journey-curve" viewBox="0 0 64 100" preserveAspectRatio="none" aria-hidden="true"><path d="M{a} 0 C{a} 50 {b} 50 {b} 100" vector-effect="non-scaling-stroke"/></svg>'
    journey+=f'''<article class="h-journey-row">{curve}<div class="h-journey-photo"><img src="media/{photo}.jpg" {attr("hero_alt","alt")} loading="lazy"></div>
<div class="h-journey-marker"><span>0{i}</span></div><div class="h-journey-copy"><h3>{tr("step"+str(i))}</h3><p>{tr("step"+str(i)+"d")}</p></div></article>'''
journey+='</div>'

faq=heading('faq')+'<div class="h-faq">'
for i in range(1,5):faq+=f'<details><summary>{tr("faq"+str(i))}</summary><p>{tr("faq"+str(i)+"a")}</p></details>'
faq+='</div>'

appointment=f'''<div class="h-split h-appointment"><div>{heading('appointment','appointment_desc','visit_plan')}
<p class="h-note">{tr('demo_form')}</p><div class="h-contact-actions"><button type="button" data-sample-contact="call">{icon('call')}{tr('call')}</button><button type="button" data-sample-contact="whatsapp">{icon('whatsapp')}{tr('whatsapp')}</button></div></div>
<form id="appointment-form" class="h-form" data-demo-form><div class="h-form-grid">
<label>{tr('name')}<input required {attr('name_hint','placeholder')} autocomplete="off"></label>
<label>{tr('phone')}<input type="tel" required pattern="[+0-9 ()-]{{10,18}}" placeholder="+91 00000 00000" autocomplete="off"></label>
<label>{tr('locations')}<select required>{opt('akola_campus','akola')}</select></label>
<label>{tr('preferred_date')}<input type="date" required></label></div>
<label class="h-consent"><input type="checkbox" required><span>{tr('consent')} <a href="#privacy">{tr('privacy')}</a></span></label>
<button class="button is-primary h-button" type="submit">{tr('request')}</button><p class="h-form-status" role="status"></p></form></div>'''

privacy=heading('privacy','privacy_desc')+f'''<div class="h-grid h-grid-3 h-privacy-grid">
<div class="h-card h-dept-card"><h3>{tr('privacy_data')}</h3><p>{tr('privacy_data_desc')}</p></div>
<div class="h-card h-dept-card"><h3>{tr('privacy_choice')}</h3><p>{tr('privacy_choice_desc')}</p></div>
<div class="h-card h-dept-card"><h3>{tr('privacy_contact')}</h3><p>privacy@example.com {badge()}</p></div></div>'''

body=header+hero+stats+intro_block
for id,content,cls in [
    ('icu',icu_section,'h-tinted'),
    ('departments',departments,''),
    ('qr-system',qr_demo,'h-tinted'),
    ('doctors',doctors,''),
    ('rates',rates_and_packages,'h-tinted'),
    ('locations',locations,''),
    ('patient-journey',journey,'h-tinted'),
    ('registration',cert,''),
    ('insurance',schemes,'h-tinted'),
    ('rights',rights,''),
    ('grievance',grievance,'h-tinted'),
    ('faq',faq,''),
    ('appointment',appointment,'h-tinted'),
    ('privacy',privacy,'')
]:
    body+=section(id,content,cls)
body+='</main>'

body+=f'''<footer class="h-footer"><div class="h-container"><div class="h-footer-grid">
<div class="h-footer-brand"><a class="h-brand" href="index.html"><span class="h-brand-icon">{icon('cross')}</span>{tr('brand')}</a><p>{tr('footer_note')}</p></div>
<nav {attr('nav_footer','aria-label')}>'''
for title,links in [
    ('footer_explore',[('about','company-pages/about.html'),('icu_nav','index.html#icu'),('services_nav','index.html#departments'),('qr_nav','index.html#qr-system'),('contact','contact-pages/contact-v2.html')]),
    ('footer_patient',[('doctors','index.html#doctors'),('rates','index.html#rates'),('locations','index.html#locations'),('faq','index.html#faq'),('appointment','index.html#appointment')]),
    ('footer_support',[('certificates','index.html#registration'),('rights','index.html#rights'),('grievance','index.html#grievance'),('schemes','index.html#insurance'),('privacy','index.html#privacy')])]:
    body+=f'<div class="h-footer-column"><h3>{tr(title)}</h3>'
    for key,href in links:body+=f'<a href="{href}">{tr(key)}</a>'
    body+='</div>'
body+='</nav></div></div></footer>'

body+=f'<nav class="h-mobile-bar" {attr("nav_quick","aria-label")}>'
for k,ico in [('call','call'),('whatsapp','whatsapp')]:
    body+=f'<button type="button" data-sample-contact="{k}">{icon(ico)}{tr(k)}</button>'
for k,ico,id in [('emergency_short','emergency','emergency-desk'),('directions','directions','locations')]:
    body+=f'<a href="#{id}">{icon(ico)}{tr(k)}</a>'
body+='</nav>'

body=body.replace('<article class="h-card h-dept-card"><div class="h-icon">'+icon('emergency'),'<article id="emergency-desk" class="h-card h-dept-card"><div class="h-icon">'+icon('emergency'),1)
body+=f'''<dialog id="sample-contact-dialog"><div class="h-dialog"><h2>{tr('contact_title')}</h2><p>+91 00000 00000 {badge()}</p><p>{tr('contact_demo')}</p><button type="button" class="button is-primary h-button" id="close-contact">{tr('close')}</button></div></dialog>
<script src="js/hospital-i18n.js"></script><script src="js/hospital-app.js"></script><script src="js/patient-journey.js"></script><script src="js/clinic-motion.bundle.js" defer></script>'''

head='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Aadhar Charitable Multispeciality Hospital | Akola, Maharashtra</title>
<meta name="description" content="Aadhar Charitable Multispeciality Hospital in Akola, Maharashtra — 5-bed Level 1 ICU, 24x7 emergency care, QR patient system demo, and appointment booking.">
<link rel="icon" href="media/hospital-mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/hospital-template.css"><link rel="stylesheet" href="css/hospital.css"></head><body>'''

(ROOT/'index.html').write_text(head+body+'</body></html>')
(ROOT/'js/hospital-i18n.js').write_text('window.HOSPITAL_I18N = '+json.dumps(T,ensure_ascii=False,separators=(',',':'))+';\n')

for lang in ['en','hi','mr']:
    title=escape(T['rates'][lang]);sample=escape(T['pending_badge'][lang])
    doc=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><style>
    @font-face{{font-family:Fig;src:url('../media/fonts/figtree-latin-400-normal.woff2')}}
    @font-face{{font-family:Deva;src:url('../media/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}}
    body{{font-family:Fig,Deva,sans-serif;color:#171717;font-size:12pt}}h1{{font-size:24pt}}@page{{size:A4;margin:18mm}}
    </style></head><body><p>{escape(T['brand'][lang])} · {escape(T['akola_campus'][lang])} · {sample}</p><h1>{title}</h1>
    <p>{escape(T['updated'][lang])} · {escape(T['date'][lang])}</p>
    <h2>{escape(T['rates_pending_title'][lang])}</h2>
    <p>{escape(T['rates_pending_desc'][lang])}</p></body></html>'''
    (ROOT/f'downloads/rates-{lang}.html').write_text(doc)
print('Hospital page and translations generated.')

footer_markup=body[body.index('<footer'):body.index('<nav class="h-mobile-bar"')]
footer_markup=re.sub(r'href="#([^"]+)"',r'href="index.html#\1"',footer_markup)
mobile_markup=body[body.index('<nav class="h-mobile-bar"'):body.index('<dialog')]
mobile_markup=re.sub(r'href="#([^"]+)"',r'href="index.html#\1"',mobile_markup)
scripts_markup=body[body.index('<dialog'):]

def secondary(path,title,content,page):
    page_head=head.replace('<head>','<head><base href="../">').replace('Aadhar Charitable Multispeciality Hospital | Akola, Maharashtra','Aadhar Charitable Multispeciality Hospital | '+title)
    page_header=header.replace('href="#main"',f'href="{path}#main"')
    html_doc=page_head.replace('</head><body>','</head><body data-page="'+page+'">')
    html_doc+=page_header+'<main id="main">'+content+'</main>'+footer_markup+mobile_markup+scripts_markup+'</body></html>'
    (ROOT/path).write_text(html_doc)

about_content=f'''<section class="h-section h-page-intro"><div class="h-container">
<div class="h-page-title"><div class="h-eyebrow">{tr('about')}</div><h1>{tr('about_title')}</h1></div>
<div class="h-split h-page-mission"><div class="h-page-photo"><img src="media/about/team.jpg" alt="" loading="eager"></div>
<div>{heading('mission','mission_desc')}{button('icu_nav','index.html#icu')}</div></div></div></section>'''
about_values=heading('values')+'<div class="h-grid h-grid-4">'
for key,desc,im in [('care_value','care_value_desc','care'),('personal_value','personal_value_desc','personal'),('prevention_value','prevention_value_desc','prevention'),('transparency_value','transparency_value_desc','transparency')]:
    about_values+=f'<article class="h-card h-dept-card"><div class="h-icon"><img src="media/about/{im}.svg" alt=""></div><h3>{tr(key)}</h3><p>{tr(desc)}</p></article>'
about_values+='</div>'
about_content+=section('values',about_values,'h-tinted')+section('doctors',doctors)
secondary('company-pages/about.html','About',about_content,'about')

contact_content=f'''<section class="h-section h-contact-hero"><div class="h-container h-split">
<div><div class="h-eyebrow">{tr('contact')}</div><h1>{tr('contact_title')}</h1><p>{tr('contact_intro')}</p>
<div class="h-page-contact-links">'''
for key,im,value in [('email_us','email','contact@example.com'),('phone_us','phone','+91 00000 00000'),('message_us','message','')]:
    href='contact-pages/contact-v2.html#contact-form'
    contact_content+=f'<a class="h-card h-contact-tile" href="{href}"><span class="h-icon"><img src="media/contact/{im}.svg" alt=""></span><span><b>{tr(key)}</b><small>{value if value else escape(T["sample"]["en"])}</small></span></a>'
contact_content+=f'''</div></div><div class="h-page-photo"><img src="media/contact/reception.jpg" alt=""></div>
</div></section>'''
contact_form=f'''<div class="h-split h-appointment"><div>{heading('message_us','demo_form')}</div>
<form id="contact-form" class="h-form" data-demo-form><div class="h-form-grid">
<label>{tr('first_name')}<input required {attr('name_hint','placeholder')}></label>
<label>{tr('last_name')}<input required {attr('name_hint','placeholder')}></label>
<label>{tr('email')}<input type="email" required placeholder="sample@example.com"></label>
<label>{tr('phone')}<input type="tel" required placeholder="+91 00000 00000"></label></div>
<label>{tr('subject')}<input required></label>
<label>{tr('message_general')}<textarea rows="5" required {attr('message_general_hint','placeholder')}></textarea></label>
<p class="h-note">{tr('demo_form')}</p><button class="button is-primary h-button" type="submit">{tr('send_message')}</button>
<p class="h-form-status" role="status"></p></form></div>'''
contact_content+=section('contact-message',contact_form,'h-tinted')+section('faq',faq)+section('privacy',privacy)
secondary('contact-pages/contact-v2.html','Contact',contact_content,'contact')
