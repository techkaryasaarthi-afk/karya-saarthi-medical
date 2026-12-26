from pathlib import Path
from html import escape
import json

ROOT=Path(__file__).resolve().parents[1]
T={}
def entries(lines):
    for line in lines.strip().splitlines():
        key,en,hi,mr=line.split('|')
        T[key]={'en':en,'hi':hi,'mr':mr}

entries("""
doc4|Dr Neha Joshi|डॉ नेहा जोशी|डॉ नेहा जोशी
doc5|Dr Vikram More|डॉ विक्रम मोरे|डॉ विक्रम मोरे
doc6|Dr Kavita Shinde|डॉ कविता शिंदे|डॉ कविता शिंदे
qual4|MBBS, MD (Paediatrics)|MBBS, MD (बाल रोग)|MBBS, MD (बालरोग)
qual5|MBBS, MD (Anaesthesia)|MBBS, MD (एनेस्थीसिया)|MBBS, MD (भूलशास्त्र)
qual6|MBBS, MD (Pathology)|MBBS, MD (पैथोलॉजी)|MBBS, MD (रोगनिदानशास्त्र)
spec4|Paediatrics|बाल रोग|बालरोग
spec5|Anaesthesia|एनेस्थीसिया|भूलशास्त्र
spec6|Pathology|पैथोलॉजी|रोगनिदानशास्त्र
opd4|Mon–Fri, 9 am–12 pm|सोम–शुक्र, सुबह 9–दोपहर 12 बजे|सोम–शुक्र, सकाळी 9–दुपारी 12
opd5|Mon–Sat, 1 pm–4 pm|सोम–शनि, दोपहर 1–शाम 4 बजे|सोम–शनि, दुपारी 1–सायं. 4
opd6|Tue–Sat, 10 am–2 pm|मंगल–शनि, सुबह 10–दोपहर 2 बजे|मंगळ–शनि, सकाळी 10–दुपारी 2
photo_note|Photographs show other hospitals for illustration. They are not Dooms Hospital campuses.|तस्वीरें उदाहरण के लिए अन्य अस्पतालों की हैं। ये डूम्स अस्पताल के परिसर नहीं हैं।|ही छायाचित्रे उदाहरणासाठी इतर रुग्णालयांची आहेत. हे डूम्स रुग्णालयाचे परिसर नाहीत.
previous|Previous doctors|पिछले डॉक्टर|मागील डॉक्टर
next|Next doctors|अगले डॉक्टर|पुढील डॉक्टर
page_title|Maharashtra hospital demo|महाराष्ट्र अस्पताल डेमो|महाराष्ट्र रुग्णालय डेमो
contact_title|Sample contact desk|नमूना संपर्क डेस्क|नमुना संपर्क कक्ष
nav_main|Main navigation|मुख्य नेविगेशन|मुख्य मार्गदर्शन
nav_mobile|Mobile navigation|मोबाइल नेविगेशन|मोबाइल मार्गदर्शन
nav_footer|Footer navigation|पादलेख नेविगेशन|तळटीप मार्गदर्शन
nav_quick|Quick actions|त्वरित कार्य|जलद कृती
brand|Dooms Hospital|डूम्स अस्पताल|डूम्स रुग्णालय
sample|Sample|नमूना|नमुना
demo|Hospital demo · All details are sample data.|अस्पताल डेमो · सभी विवरण नमूना डेटा हैं।|रुग्णालय डेमो · सर्व तपशील नमुना डेटा आहेत.
language|Language|भाषा|भाषा
home|Home|होम|मुख्यपृष्ठ
departments|Departments|विभाग|विभाग
rates|Rate list|दर सूची|दरपत्रक
doctors|Our doctors|हमारे डॉक्टर|आमचे डॉक्टर
locations|Locations|स्थान|ठिकाणे
patient_info|Patient information|रोगी जानकारी|रुग्ण माहिती
appointment|Appointment|अपॉइंटमेंट|भेटीची वेळ
book|Book appointment|अपॉइंटमेंट बुक करें|भेटीची वेळ ठरवा
menu|Menu|मेन्यू|मेनू
hero_kicker|Maharashtra hospital demo|महाराष्ट्र अस्पताल डेमो|महाराष्ट्र रुग्णालय डेमो
hero_title|Care for every stage of your health.|आपकी सेहत के हर चरण में देखभाल।|आरोग्याच्या प्रत्येक टप्प्यावर काळजी.
hero_desc|Explore hospital departments, transparent sample rates and patient services in one place.|अस्पताल के विभाग, नमूना दर और रोगी सेवाएँ एक ही जगह देखें।|रुग्णालयातील विभाग, नमुना दर आणि रुग्ण सेवा एकाच ठिकाणी पाहा.
explore_rates|Explore rates|दर देखें|दर पाहा
hero_alt|Illustrative hospital exterior|अस्पताल का सांकेतिक बाहरी दृश्य|रुग्णालयाचे प्रातिनिधिक बाह्य दृश्य
beds|Beds|बेड|खाटा
emergency|Emergency 24x7|आपातकालीन सेवा 24x7|आपत्कालीन सेवा 24x7
doctor_count|Doctors|डॉक्टर|डॉक्टर
dept_count|Departments|विभाग|विभाग
stats_note|Sample hospital capacity|अस्पताल की नमूना क्षमता|रुग्णालयाची नमुना क्षमता
services|Departments & services|विभाग और सेवाएँ|विभाग आणि सेवा
services_desc|Explore the sample departments and their services.|नमूना विभागों और उनकी सेवाओं को देखें।|नमुना विभाग आणि त्यांच्या सेवा पाहा.
consult_dept|Outpatient care|बाह्य रोगी सेवा|बाह्यरुग्ण सेवा
consult_desc|General and specialist consultations.|सामान्य और विशेषज्ञ परामर्श।|सर्वसाधारण आणि विशेषज्ञ सल्ला.
emergency_dept|Emergency care|आपातकालीन देखभाल|आपत्कालीन काळजी
emergency_desc|Emergency assessment and urgent care desk.|आपातकालीन आकलन और तत्काल देखभाल डेस्क।|आपत्कालीन मूल्यांकन आणि तातडीच्या काळजीसाठी कक्ष.
pathology|Pathology|पैथोलॉजी|रोगनिदान प्रयोगशाळा
pathology_desc|Sample collection and laboratory testing.|नमूना संग्रह और प्रयोगशाला जाँच।|नमुना संकलन आणि प्रयोगशाळा चाचण्या.
radiology|Radiology|रेडियोलॉजी|रेडिओलॉजी
radiology_desc|Diagnostic imaging services.|नैदानिक इमेजिंग सेवाएँ।|निदानासाठी प्रतिमा सेवा.
critical|Critical care|गहन देखभाल|अतिदक्षता सेवा
critical_desc|ICU and monitored care.|आईसीयू और निगरानी देखभाल।|आयसीयू आणि निरीक्षणाखालील काळजी.
inpatient|Inpatient care|अंतःरोगी सेवा|आंतररुग्ण सेवा
inpatient_desc|Room, bed and ward services.|कमरा, बेड और वार्ड सेवाएँ।|खोली, खाट आणि कक्ष सेवा.
rate_desc|Search sample charges by service or category.|सेवा या श्रेणी के अनुसार नमूना शुल्क खोजें।|सेवा किंवा श्रेणीनुसार नमुना शुल्क शोधा.
updated|Last updated|अंतिम अपडेट|शेवटचे अद्यतन
date|26 December 2026|26 दिसंबर 2026|26 डिसेंबर 2026
download|Download PDF|PDF डाउनलोड करें|PDF डाउनलोड करा
search|Search services|सेवाएँ खोजें|सेवा शोधा
search_hint|Search by service or category|सेवा या श्रेणी से खोजें|सेवा किंवा श्रेणीनुसार शोधा
category|Category|श्रेणी|श्रेणी
all|All categories|सभी श्रेणियाँ|सर्व श्रेणी
service|Service|सेवा|सेवा
price|Price|कीमत|किंमत
consultation|Consultation|परामर्श|सल्ला
room|Room & bed|कमरा और बेड|खोली आणि खाट
icu|ICU|आईसीयू|आयसीयू
procedure|Procedures|प्रक्रियाएँ|प्रक्रिया
lab|Lab tests|लैब जाँच|प्रयोगशाळा चाचण्या
imaging|Imaging|इमेजिंग|प्रतिमा तपासणी
package|Packages|पैकेज|पॅकेज
general_visit|General consultation|सामान्य परामर्श|सर्वसाधारण सल्ला
specialist_visit|Specialist consultation|विशेषज्ञ परामर्श|विशेषज्ञ सल्ला
shared_room|Shared room per day|साझा कमरा प्रति दिन|सामायिक खोली प्रतिदिन
private_room|Private room per day|निजी कमरा प्रति दिन|स्वतंत्र खोली प्रतिदिन
icu_day|ICU bed per day|आईसीयू बेड प्रति दिन|आयसीयू खाट प्रतिदिन
dressing|Wound dressing|घाव की ड्रेसिंग|जखमेची मलमपट्टी
cbc|Complete blood count (CBC)|पूर्ण रक्त गणना (CBC)|संपूर्ण रक्तगणना (CBC)
lipid|Lipid profile|लिपिड प्रोफाइल|लिपिड प्रोफाइल
hba1c|HbA1c|HbA1c|HbA1c
thyroid|Thyroid profile|थायरॉइड प्रोफाइल|थायरॉइड प्रोफाइल
xray|X-ray|एक्स-रे|क्ष-किरण तपासणी
ultrasound|Ultrasound|अल्ट्रासाउंड|अल्ट्रासाऊंड
essential|Essential health check|बुनियादी स्वास्थ्य जाँच|मूलभूत आरोग्य तपासणी
comprehensive|Comprehensive health check|व्यापक स्वास्थ्य जाँच|सर्वसमावेशक आरोग्य तपासणी
no_results|No matching services. Try another search or category.|कोई सेवा नहीं मिली। दूसरी खोज या श्रेणी चुनें।|जुळणारी सेवा नाही. दुसरा शोध किंवा श्रेणी निवडा.
results|Services shown|दिखाई गई सेवाएँ|दाखवलेल्या सेवा
sample_rates|Sample rates are illustrative and are not a quotation.|नमूना दर केवल उदाहरण हैं, वास्तविक कोटेशन नहीं।|नमुना दर केवळ उदाहरणार्थ आहेत, प्रत्यक्ष दरपत्रक नाही.
doctor_desc|Sample profiles with illustrative stock portraits. The people pictured are not the named doctors. Credentials and timings are fictional.|सांकेतिक स्टॉक तस्वीरों के साथ नमूना प्रोफाइल। तस्वीरों में दिख रहे लोग नामित डॉक्टर नहीं हैं। योग्यताएँ और समय काल्पनिक हैं।|प्रातिनिधिक स्टॉक छायाचित्रांसह नमुना प्रोफाइल. छायाचित्रांतील व्यक्ती नमूद केलेले डॉक्टर नाहीत. पात्रता आणि वेळा काल्पनिक आहेत.
doc1|Dr Asha Kulkarni|डॉ आशा कुलकर्णी|डॉ आशा कुलकर्णी
doc2|Dr Rohan Deshmukh|डॉ रोहन देशमुख|डॉ रोहन देशमुख
doc3|Dr Meera Patil|डॉ मीरा पाटिल|डॉ मीरा पाटील
qual1|MBBS, MD (General Medicine)|MBBS, MD (सामान्य चिकित्सा)|MBBS, MD (सामान्य वैद्यक)
qual2|MBBS, MS (Orthopaedics)|MBBS, MS (अस्थि रोग)|MBBS, MS (अस्थिरोग)
qual3|MBBS, MD (Radiodiagnosis)|MBBS, MD (रेडियोडायग्नोसिस)|MBBS, MD (रेडिओडायग्नोसिस)
spec1|General medicine|सामान्य चिकित्सा|सामान्य वैद्यक
spec2|Orthopaedics|अस्थि रोग|अस्थिरोग
spec3|Radiology|रेडियोलॉजी|रेडिओलॉजी
registration|Registration no.|पंजीकरण संख्या|नोंदणी क्रमांक
opd|OPD timings|ओपीडी समय|ओपीडी वेळा
opd1|Mon–Sat, 9 am–1 pm|सोम–शनि, सुबह 9–दोपहर 1 बजे|सोम–शनि, सकाळी 9–दुपारी 1
opd2|Tue–Sat, 2 pm–5 pm|मंगल–शनि, दोपहर 2–शाम 5 बजे|मंगळ–शनि, दुपारी 2–सायं. 5
opd3|Mon–Fri, 10 am–2 pm|सोम–शुक्र, सुबह 10–दोपहर 2 बजे|सोम–शुक्र, सकाळी 10–दुपारी 2
portrait|Illustrative doctor portrait|डॉक्टर का सांकेतिक चित्र|डॉक्टरांचे प्रातिनिधिक छायाचित्र
schemes|Schemes & insurance|योजनाएँ और बीमा|योजना आणि विमा
scheme_desc|Sample scheme and insurer list. Participation is not verified.|नमूना योजना और बीमाकर्ता सूची। भागीदारी सत्यापित नहीं है।|नमुना योजना आणि विमा कंपन्यांची यादी. सहभागाची पडताळणी झालेली नाही.
insurer1|Sample insurer A|नमूना बीमाकर्ता A|नमुना विमा कंपनी A
insurer2|Sample insurer B|नमूना बीमाकर्ता B|नमुना विमा कंपनी B
certificates|Registration & certificates|पंजीकरण और प्रमाणपत्र|नोंदणी आणि प्रमाणपत्रे
hospital_reg|Hospital registration number|अस्पताल पंजीकरण संख्या|रुग्णालय नोंदणी क्रमांक
preview|Certificate preview|प्रमाणपत्र पूर्वावलोकन|प्रमाणपत्र पूर्वदृश्य
preview_note|Sample administrative document only. This is not an issued certificate or accreditation.|केवल नमूना प्रशासनिक दस्तावेज़। यह जारी प्रमाणपत्र या मान्यता नहीं है।|केवळ नमुना प्रशासकीय दस्तऐवज. हे जारी प्रमाणपत्र किंवा मानांकन नाही.
rights|Patients’ rights charter|रोगी अधिकार चार्टर|रुग्ण हक्क सनद
rights_pending|Official charter wording pending|आधिकारिक चार्टर का पाठ लंबित है|अधिकृत सनदेचा मजकूर प्रलंबित आहे
rights_desc|This space is reserved for the hospital’s approved official wording.|यह स्थान अस्पताल के अनुमोदित आधिकारिक पाठ के लिए है।|ही जागा रुग्णालयाच्या मंजूर अधिकृत मजकुरासाठी राखीव आहे.
grievance|Complaints & grievance|शिकायत और निवारण|तक्रारी आणि निवारण
grievance_desc|Use the sample grievance form or contact the sample desk.|नमूना शिकायत फॉर्म का उपयोग करें या नमूना डेस्क से संपर्क करें।|नमुना तक्रार फॉर्म वापरा किंवा नमुना कक्षाशी संपर्क करा.
contact_person|Contact person|संपर्क व्यक्ति|संपर्क व्यक्ती
grievance_name|Sample grievance officer|नमूना शिकायत अधिकारी|नमुना तक्रार अधिकारी
phone|Phone|फ़ोन|फोन
email|Email|ईमेल|ईमेल
name|Full name|पूरा नाम|पूर्ण नाव
name_hint|Enter your name|अपना नाम लिखें|तुमचे नाव लिहा
message|Complaint details|शिकायत का विवरण|तक्रारीचा तपशील
message_hint|Describe the issue without sensitive medical details|संवेदनशील चिकित्सा विवरण के बिना समस्या लिखें|संवेदनशील वैद्यकीय तपशील न देता समस्या लिहा
submit_grievance|Submit sample complaint|नमूना शिकायत भेजें|नमुना तक्रार पाठवा
demo_form|Demo only. This form does not send or store information.|केवल डेमो। यह फॉर्म जानकारी भेजता या संग्रहीत नहीं करता।|फक्त डेमो. हा फॉर्म माहिती पाठवत किंवा साठवत नाही.
form_done|Sample submission complete. No information was sent or stored.|नमूना सबमिशन पूरा हुआ। कोई जानकारी भेजी या संग्रहीत नहीं की गई।|नमुना सबमिशन पूर्ण झाले. माहिती पाठवली किंवा साठवली नाही.
location_desc|Sample locations, city maps and visiting hours.|नमूना स्थान, शहर के नक्शे और समय।|नमुना ठिकाणे, शहरांचे नकाशे आणि वेळा.
mumbai|Mumbai|मुंबई|मुंबई
pune|Pune|पुणे|पुणे
nagpur|Nagpur|नागपुर|नागपूर
address|Sample campus|नमूना परिसर|नमुना परिसर
state|Maharashtra|महाराष्ट्र|महाराष्ट्र
hours|Visiting hours|मिलने का समय|भेटीच्या वेळा
hours_value|Mon–Sat, 9 am–5 pm|सोम–शनि, सुबह 9–शाम 5 बजे|सोम–शनि, सकाळी 9–सायं. 5
map|Open city map|शहर का नक्शा खोलें|शहराचा नकाशा उघडा
map_note|Map shows the city centre, not a hospital address.|नक्शा शहर का केंद्र दिखाता है, अस्पताल का पता नहीं।|नकाशा शहराचे केंद्र दाखवतो, रुग्णालयाचा पत्ता नाही.
journey|Patient journey|रोगी की यात्रा|रुग्णाचा प्रवास
journey_desc|A simple guide from booking to follow-up.|बुकिंग से फॉलो-अप तक सरल मार्गदर्शिका।|बुकिंगपासून पाठपुराव्यापर्यंत सोपी मार्गदर्शिका.
step1|Booking|बुकिंग|बुकिंग
step1d|Request a visit and confirm the time.|मुलाकात का अनुरोध करें और समय की पुष्टि करें।|भेटीची विनंती करा आणि वेळ निश्चित करा.
step2|Visit or collection|मुलाकात या नमूना संग्रह|भेट किंवा नमुना संकलन
step2d|Confirm where to attend or provide a sample.|कहाँ आना है या नमूना देना है, इसकी पुष्टि करें।|कुठे यायचे किंवा नमुना द्यायचा ते निश्चित करा.
step3|Tests and report|जाँच और रिपोर्ट|चाचण्या आणि अहवाल
step3d|Ask when your report will be ready.|रिपोर्ट कब तैयार होगी, पूछें।|अहवाल कधी तयार होईल ते विचारा.
step4|Consultation|परामर्श|सल्ला
step4d|Discuss your report with your doctor.|डॉक्टर से अपनी रिपोर्ट पर चर्चा करें।|डॉक्टरांशी अहवालावर चर्चा करा.
step5|Follow-up|फॉलो-अप|पाठपुरावा
step5d|Arrange a follow-up if advised.|सलाह मिलने पर अगली मुलाकात तय करें।|सल्ल्यानुसार पुढील भेट ठरवा.
faq|Frequently asked questions|अक्सर पूछे जाने वाले प्रश्न|नेहमी विचारले जाणारे प्रश्न
faq1|How do I book a visit?|मुलाकात कैसे बुक करें?|भेटीची वेळ कशी ठरवावी?
faq1a|Use the appointment form to explore the demo booking flow.|डेमो बुकिंग के लिए अपॉइंटमेंट फॉर्म देखें।|डेमो बुकिंगसाठी भेटीचा फॉर्म वापरा.
faq2|Do I need to fast before a test?|क्या जाँच से पहले उपवास चाहिए?|चाचणीपूर्वी उपवास करावा का?
faq2a|Preparation depends on the test. Ask your care team for instructions.|तैयारी जाँच पर निर्भर करती है। अपनी देखभाल टीम से निर्देश पूछें।|तयारी चाचणीनुसार बदलते. काळजी घेणाऱ्या टीमकडून सूचना घ्या.
faq3|When will I receive my report?|रिपोर्ट कब मिलेगी?|अहवाल कधी मिळेल?
faq3a|Report times vary. Confirm the expected time when booking.|रिपोर्ट का समय अलग हो सकता है। बुकिंग के समय पूछें।|अहवालाची वेळ बदलू शकते. बुकिंगवेळी अपेक्षित वेळ विचारा.
faq4|Where are the locations?|स्थान कहाँ हैं?|ठिकाणे कुठे आहेत?
faq4a|See the sample location cards and city maps above.|ऊपर नमूना स्थान कार्ड और शहर के नक्शे देखें।|वरील नमुना ठिकाणांची कार्डे आणि शहरांचे नकाशे पाहा.
visit_plan|Plan your visit|अपनी मुलाकात की योजना|तुमच्या भेटीचे नियोजन
appointment_desc|Choose a location and preferred date in the sample appointment form.|नमूना फॉर्म में स्थान और पसंदीदा तारीख चुनें।|नमुना भेट फॉर्ममध्ये ठिकाण आणि पसंतीची तारीख निवडा.
select_location|Select a location|स्थान चुनें|ठिकाण निवडा
preferred_date|Preferred date|पसंदीदा तारीख|पसंतीची तारीख
consent|I consent to use of these details for this sample request. Read the privacy note.|मैं इस नमूना अनुरोध के लिए इन विवरणों के उपयोग की सहमति देता/देती हूँ। गोपनीयता नोट पढ़ें।|या नमुना विनंतीसाठी तपशील वापरण्यास माझी संमती आहे. गोपनीयता नोंद वाचा.
request|Request appointment|अपॉइंटमेंट अनुरोध|भेटीची विनंती
call|Call|कॉल|कॉल
whatsapp|WhatsApp|व्हाट्सऐप|व्हॉट्सअॅप
directions|Directions|रास्ता|दिशा
emergency_short|Emergency|आपातकाल|आपत्काल
emergency_note|Sample emergency desk|नमूना आपातकालीन डेस्क|नमुना आपत्कालीन कक्ष
contact_demo|Sample contact only. Replace this number before using real contact actions.|केवल नमूना संपर्क। वास्तविक संपर्क से पहले यह नंबर बदलें।|फक्त नमुना संपर्क. प्रत्यक्ष संपर्कासाठी आधी हा क्रमांक बदला.
close|Close|बंद करें|बंद करा
privacy|Privacy note|गोपनीयता नोट|गोपनीयता नोंद
privacy_desc|This demo does not transmit or store form entries. Do not enter real medical information.|यह डेमो फॉर्म की जानकारी भेजता या संग्रहीत नहीं करता। वास्तविक चिकित्सा जानकारी न लिखें।|हा डेमो फॉर्ममधील माहिती पाठवत किंवा साठवत नाही. खरी वैद्यकीय माहिती भरू नका.
footer_note|Sample hospital website · Maharashtra|नमूना अस्पताल वेबसाइट · महाराष्ट्र|नमुना रुग्णालय वेबसाइट · महाराष्ट्र
skip|Skip to content|मुख्य सामग्री पर जाएँ|मुख्य मजकुराकडे जा
""")

entries("""
old_hero|Preventive health for living healthier for longer.|लंबे समय तक स्वस्थ रहने के लिए निवारक स्वास्थ्य।|दीर्घकाळ निरोगी राहण्यासाठी प्रतिबंधात्मक आरोग्यसेवा.
intro_title|Preventive health and diagnostics|निवारक स्वास्थ्य और निदान|प्रतिबंधात्मक आरोग्य आणि निदान
intro_desc|Explore the hospital’s sample diagnostic services and consultation options.|अस्पताल की नमूना नैदानिक सेवाएँ और परामर्श विकल्प देखें।|रुग्णालयाच्या नमुना निदान सेवा आणि सल्ल्याचे पर्याय पाहा.
journey_link|Explore patient journey|रोगी की यात्रा देखें|रुग्णाचा प्रवास पाहा
packages_desc|Compare sample health check packages and their included tests.|नमूना स्वास्थ्य जाँच पैकेज और उनकी शामिल जाँचों की तुलना करें।|नमुना आरोग्य तपासणी पॅकेज आणि त्यातील चाचण्यांची तुलना करा.
thyroid_package|Thyroid & wellness check|थायरॉइड और वेलनेस जाँच|थायरॉइड आणि वेलनेस तपासणी
thyroid_package_desc|Thyroid profile, vitamin D and CBC|थायरॉइड प्रोफाइल, विटामिन D और CBC|थायरॉइड प्रोफाइल, व्हिटॅमिन D आणि CBC
essential_desc|CBC, lipid profile and HbA1c|CBC, लिपिड प्रोफाइल और HbA1c|CBC, लिपिड प्रोफाइल आणि HbA1c
comprehensive_desc|CBC, lipid profile, HbA1c and thyroid profile|CBC, लिपिड प्रोफाइल, HbA1c और थायरॉइड प्रोफाइल|CBC, लिपिड प्रोफाइल, HbA1c आणि थायरॉइड प्रोफाइल
request_visit|Request an appointment|अपॉइंटमेंट का अनुरोध करें|भेटीची विनंती करा
news_title|Clinic news and resources|क्लिनिक समाचार और संसाधन|क्लिनिक बातम्या आणि मार्गदर्शक
news_desc|Practical guides for planning your visit.|अपनी मुलाकात की योजना के लिए उपयोगी मार्गदर्शिकाएँ।|भेटीचे नियोजन करण्यासाठी उपयुक्त मार्गदर्शक.
guide1|Preparing for a diagnostic visit|नैदानिक मुलाकात की तैयारी|निदान भेटीची तयारी
guide1d|Ask the clinic about preparation instructions for your booked test.|बुक की गई जाँच की तैयारी के निर्देश क्लिनिक से पूछें।|निश्चित केलेल्या चाचणीच्या तयारीबद्दल क्लिनिकला विचारा.
guide2|Understanding your test report|अपनी जाँच रिपोर्ट समझना|चाचणीचा अहवाल समजून घेणे
guide2d|Ask your doctor to explain the report in the context of your care.|अपनी देखभाल के संदर्भ में रिपोर्ट समझाने के लिए डॉक्टर से पूछें।|तुमच्या काळजीच्या संदर्भात अहवाल समजावून सांगण्यास डॉक्टरांना सांगा.
guide3|Planning a follow-up consultation|फॉलो-अप परामर्श की योजना|पाठपुरावा भेटीचे नियोजन
guide3d|Keep your report and note any questions for your doctor.|अपनी रिपोर्ट रखें और डॉक्टर के लिए प्रश्न लिखें।|अहवाल जवळ ठेवा आणि डॉक्टरांसाठी प्रश्न नोंदवा.
guide4|Booking an appointment|अपॉइंटमेंट बुक करना|भेटीची वेळ ठरवणे
guide4d|Confirm your preferred location and time with the clinic.|पसंदीदा स्थान और समय की क्लिनिक से पुष्टि करें।|पसंतीचे ठिकाण आणि वेळ क्लिनिकशी निश्चित करा.
guide|Patient guide|रोगी मार्गदर्शिका|रुग्ण मार्गदर्शक
""")

entries("""
about|About|हमारे बारे में|आमच्याविषयी
contact|Contact|संपर्क|संपर्क
services_nav|Services|सेवाएँ|सेवा
about_title|About our hospital|हमारे अस्पताल के बारे में|आमच्या रुग्णालयाविषयी
mission|Our approach to care|देखभाल का हमारा दृष्टिकोण|काळजीबाबत आमचा दृष्टिकोन
mission_desc|Explore the sample hospital’s departments, patient services and approach to preventive care.|नमूना अस्पताल के विभाग, रोगी सेवाएँ और निवारक देखभाल का दृष्टिकोण जानें।|नमुना रुग्णालयाचे विभाग, रुग्ण सेवा आणि प्रतिबंधात्मक काळजीचा दृष्टिकोन जाणून घ्या.
values|What guides our care|हमारी देखभाल के मार्गदर्शक सिद्धांत|आमच्या काळजीची दिशा
care_value|Patient-centred care|रोगी-केंद्रित देखभाल|रुग्णकेंद्रित काळजी
care_value_desc|Make space for questions and individual needs.|प्रश्नों और व्यक्तिगत ज़रूरतों के लिए जगह दें।|प्रश्न आणि वैयक्तिक गरजांसाठी वेळ द्या.
personal_value|Personal attention|व्यक्तिगत ध्यान|वैयक्तिक लक्ष
personal_value_desc|Discuss care options with each patient.|हर रोगी से देखभाल के विकल्पों पर चर्चा करें।|प्रत्येक रुग्णाशी काळजीच्या पर्यायांवर चर्चा करा.
prevention_value|Preventive care|निवारक देखभाल|प्रतिबंधात्मक काळजी
prevention_value_desc|Help patients plan routine health visits.|रोगियों को नियमित स्वास्थ्य मुलाकातों की योजना बनाने में मदद करें।|रुग्णांना नियमित आरोग्य भेटींचे नियोजन करण्यास मदत करा.
transparency_value|Clear information|स्पष्ट जानकारी|स्पष्ट माहिती
transparency_value_desc|Share sample rates and visit information in an accessible format.|नमूना दर और मुलाकात की जानकारी सुलभ रूप में साझा करें।|नमुना दर आणि भेटीची माहिती सुलभ स्वरूपात द्या.
contact_title|We’re just a hello away|हमसे संपर्क करना आसान है|आमच्याशी संपर्क साधा
contact_intro|Find sample contact details or use the message form below.|नमूना संपर्क विवरण देखें या नीचे संदेश फॉर्म का उपयोग करें।|नमुना संपर्क तपशील पाहा किंवा खालील संदेश फॉर्म वापरा.
email_us|Send us an email|हमें ईमेल करें|आम्हाला ईमेल करा
phone_us|Call the desk|डेस्क पर कॉल करें|कक्षाला फोन करा
message_us|Send a message|संदेश भेजें|संदेश पाठवा
first_name|First name|पहला नाम|पहिले नाव
last_name|Last name|उपनाम|आडनाव
subject|Subject|विषय|विषय
message_general|Message|संदेश|संदेश
message_general_hint|Write your sample message|अपना नमूना संदेश लिखें|तुमचा नमुना संदेश लिहा
send_message|Submit sample message|नमूना संदेश भेजें|नमुना संदेश पाठवा
""" )

entries("""
photo_credit|Photo credit|फोटो श्रेय|छायाचित्र श्रेय
footer_explore|Explore|जानें|माहिती
footer_patient|Patient resources|रोगी संसाधन|रुग्ण मार्गदर्शक
footer_support|Help & information|सहायता और जानकारी|मदत आणि माहिती
privacy_data|Form information|फॉर्म की जानकारी|फॉर्ममधील माहिती
privacy_data_desc|Demo forms do not transmit or store your entries.|डेमो फॉर्म आपकी जानकारी भेजते या संग्रहीत नहीं करते।|डेमो फॉर्म तुमची माहिती पाठवत किंवा साठवत नाहीत.
privacy_choice|Your privacy|आपकी गोपनीयता|तुमची गोपनीयता
privacy_choice_desc|Use sample details only. Avoid entering medical records or sensitive information.|केवल नमूना विवरण दें। चिकित्सा रिकॉर्ड या संवेदनशील जानकारी न लिखें।|फक्त नमुना तपशील वापरा. वैद्यकीय नोंदी किंवा संवेदनशील माहिती भरू नका.
privacy_contact|Privacy contact|गोपनीयता संपर्क|गोपनीयता संपर्क
""" )

entries("""
hospital_photo1|Bombay Hospital, Mumbai|बॉम्बे अस्पताल, मुंबई|बॉम्बे रुग्णालय, मुंबई
hospital_photo2|Sassoon Hospital, Pune|ससून अस्पताल, पुणे|ससून रुग्णालय, पुणे
hospital_photo3|Government Medical College & Hospital, Nagpur|सरकारी मेडिकल कॉलेज और अस्पताल, नागपुर|शासकीय वैद्यकीय महाविद्यालय आणि रुग्णालय, नागपूर
""")

entries("""
grievance_steps|How to raise a concern|शिकायत कैसे दर्ज करें|तक्रार कशी नोंदवावी
grievance_step1|Describe the issue clearly.|समस्या स्पष्ट रूप से लिखें।|समस्या स्पष्टपणे लिहा.
grievance_step2|Include a sample contact detail for a response.|जवाब के लिए नमूना संपर्क विवरण दें।|उत्तरासाठी नमुना संपर्क तपशील द्या.
grievance_step3|Use the form to try the demo process.|डेमो प्रक्रिया के लिए फॉर्म का उपयोग करें।|डेमो प्रक्रिया पाहण्यासाठी फॉर्म वापरा.
grievance_form_link|Go to complaint form|शिकायत फॉर्म पर जाएँ|तक्रार फॉर्मकडे जा
rate_filters|Filter by category|श्रेणी से फ़िल्टर करें|श्रेणीनुसार गाळा
""")

def tr(k):return f'<span data-i18n="{k}">{escape(T[k]["en"])}</span>'
def opt(k,value):return f'<option value="{value}" data-i18n="{k}">{escape(T[k]["en"])}</option>'
def attr(k,name):return f'{name}="{escape(T[k]["en"],quote=True)}" data-i18n-{name}="{k}"'
def heading(k,desc=None,eyebrow=None):
    return '<div class="h-section-heading">'+(f'<div class="h-eyebrow">{tr(eyebrow)}</div>' if eyebrow else '')+f'<h2>{tr(k)}</h2>'+(f'<p>{tr(desc)}</p>' if desc else '')+'</div>'
def badge():return f'<span class="h-badge">{tr("sample")}</span>'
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
}
def icon(k):return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{icons[k]}</svg>'

nav_items=[('home','index.html'),('about','company-pages/about.html'),('services_nav','index.html#departments'),('contact','contact-pages/contact-v2.html')]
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
<div class="h-hero-content"><h1>{tr('old_hero')}</h1>
<div class="h-hero-actions">{button('book','#appointment')}{button('directions','#locations',True)}</div></div>
<div class="h-hero-note">{badge()}</div></div></section>'''
intro_block=f'''<section class="h-section h-intro"><div class="h-container h-split">
<div class="h-intro-image"><img src="media/hospital-corridor.jpg" alt="" loading="lazy"></div>
<div>{heading('intro_title','intro_desc')}{button('journey_link','#patient-journey',True)}</div></div></section>'''
stats='<div class="h-stats h-container" aria-label="Sample hospital capacity">'
for n,k in [('6','dept_count'),('3','doctor_count'),('40','beds'),('24x7','emergency')]:
    stats+=f'<div class="h-stat"><strong>{n}</strong><div>{tr(k)} {badge()}</div></div>'
stats+='</div>'

departments=heading('services','services_desc')
departments+='<div class="h-grid h-grid-3">'
for title,desc,ico in [('consult_dept','consult_desc','departments'),('emergency_dept','emergency_desc','emergency'),('pathology','pathology_desc','pathology'),('radiology','radiology_desc','radiology'),('critical','critical_desc','critical'),('inpatient','inpatient_desc','inpatient')]:
    departments+=f'<article class="h-card h-dept-card"><div class="h-icon">{icon(ico)}</div><h3>{tr(title)}</h3><p>{tr(desc)}</p></article>'
departments+='</div>'

categories=['consultation','room','icu','procedure','lab','imaging','package']
rates=[('general_visit','consultation',500),('specialist_visit','consultation',800),('shared_room','room',1500),('private_room','room',3500),('icu_day','icu',7500),('dressing','procedure',600),('cbc','lab',350),('lipid','lab',550),('hba1c','lab',600),('thyroid','lab',700),('xray','imaging',500),('ultrasound','imaging',1200),('essential','package',799),('comprehensive','package',2499)]
rate_html=heading('rates','rate_desc')+f'''<div class="h-rate-meta"><p>{tr('updated')} · {tr('date')} {badge()}</p>
<a class="button h-button h-secondary" id="pdf-download" href="downloads/rates-en.pdf" download>{tr('download')}</a></div>
<div class="h-rate-filters"><label>{tr('search')}<input id="rate-search" type="search" {attr('search_hint','placeholder')}></label>
<label class="h-category-select" hidden>{tr('category')}<select id="rate-category">{opt('all','all')}'''
for c in categories:rate_html+=opt(c,c)
rate_html+='</select></label></div><div class="h-rate-chips" role="group" '+attr('category','aria-label')+'>'
for c in ['all']+categories:
    rate_html+=f'<button type="button" data-rate-chip="{c}" aria-pressed="{str(c=="all").lower()}">{tr(c)}</button>'
rate_html+='</div><div class="h-table-wrap"><table class="h-rate-table"><thead><tr>'
for k in ['service','category','price']:rate_html+=f'<th scope="col">{tr(k)}</th>'
rate_html+='</tr></thead><tbody>'
for service,cat,price in rates:
    rate_html+=f'<tr data-rate-category="{cat}"><th scope="row">{tr(service)}</th><td>{tr(cat)}</td><td class="h-price">₹{price:,}</td></tr>'
rate_html+=f'</tbody></table></div><p id="rate-count" role="status"></p><p id="rate-empty" hidden>{tr("no_results")}</p><p class="h-note">{tr("sample_rates")}</p>'

packages=heading('package','packages_desc')+'<div class="h-grid h-grid-3 h-packages">'
for title,desc,price in [('essential','essential_desc','₹799'),('thyroid_package','thyroid_package_desc','₹1,499'),('comprehensive','comprehensive_desc','₹2,499')]:
    packages+=f'<article class="h-card h-package"><div>{badge()}<h3>{tr(title)}</h3><p>{tr(desc)}</p></div><strong>{price}</strong>{button("book","#appointment")}</article>'
packages+='</div>'

doctors='<div class="h-doctor-stage"><div class="h-doctor-sticky">'+heading('doctors','doctor_desc')+f'''<div class="h-carousel-controls">
<button type="button" data-doctor-prev {attr('previous','aria-label')}>←</button>
<button type="button" data-doctor-next {attr('next','aria-label')}>→</button></div>
<div class="h-grid h-grid-3 team-grid h-doctor-track" tabindex="0">'''
for i in range(1,7):
    doctors+=f'''<article class="team-item h-team-item"><div class="h-team-image">
<img class="team-item-image" src="media/doctor-portraits/profile-{i}.jpg" {attr('portrait','alt')} loading="lazy"></div>
<div class="team-item-content"><div><h3>{tr('doc'+str(i))}</h3><p>{tr('spec'+str(i))}</p></div>{badge()}</div>
<div class="h-team-details"><p>{tr('qual'+str(i))}</p><dl><dt>{tr('registration')}</dt><dd>SAMPLE-MMC-00{i}</dd><dt>{tr('opd')}</dt><dd>{tr('opd'+str(i))}</dd></dl></div></article>'''
doctors+='</div></div></div>'

schemes=heading('schemes','scheme_desc')+'<div class="h-grid h-grid-4">'
for label in [tr('scheme_a') if 'scheme_a' in T else 'PM-JAY','MJPJAY',tr('insurer1'),tr('insurer2')]:
    schemes+=f'<div class="h-card h-scheme">{badge()}<h3>{label}</h3></div>'
schemes+='</div>'

cert=heading('certificates')+f'''<div class="h-card h-cert"><div><p>{tr('hospital_reg')} {badge()}</p><strong>MH-SAMPLE-001</strong></div>
<details><summary>{tr('preview')}</summary><div class="h-certificate"><div class="h-watermark">SAMPLE</div>
<h3>{tr('brand')}</h3><p>{tr('hospital_reg')} · MH-SAMPLE-001</p><p>{tr('date')}</p><p>{tr('preview_note')}</p></div></details></div>'''
rights=heading('rights')+f'<div class="h-reserved"><h3>{tr("rights_pending")}</h3><p>{tr("rights_desc")}</p></div>'
grievance=heading('grievance','grievance_desc')+f'''<div class="h-split"><div class="h-card h-contact"><h3>{tr('contact_person')}</h3><p>{tr('grievance_name')} {badge()}</p>
<dl><dt>{tr('phone')}</dt><dd>+91 00000 00000</dd><dt>{tr('email')}</dt><dd>grievance@example.com</dd></dl>
<div class="h-grievance-guide"><h3>{tr('grievance_steps')}</h3><ol><li>{tr('grievance_step1')}</li>
<li>{tr('grievance_step2')}</li><li>{tr('grievance_step3')}</li></ol>
<a class="h-text-link" href="index.html#grievance-form">{tr('grievance_form_link')} ↓</a></div></div>
<form id="grievance-form" class="h-form" data-demo-form><label>{tr('name')}<input required {attr('name_hint','placeholder')} autocomplete="off"></label>
<label>{tr('email')}<input type="email" required placeholder="sample@example.com" autocomplete="off"></label>
<label>{tr('message')}<textarea required rows="4" {attr('message_hint','placeholder')}></textarea></label>
<p class="h-note">{tr('demo_form')}</p><button class="button is-primary h-button" type="submit">{tr('submit_grievance')}</button><p class="h-form-status" role="status"></p></form></div>'''

photo_credits=json.loads((ROOT/'media/hospital-photo-credits.json').read_text())
locations=heading('locations','location_desc')+'<div class="h-grid h-grid-3 h-location-grid">'
for n,(city,query) in enumerate([('mumbai','Mumbai'),('pune','Pune'),('nagpur','Nagpur')],1):
    photo=f'location-{n}'
    credit=photo_credits[n-1]
    author,source,license_name,license_url=credit['author'],credit['source'],credit['license'],credit['license_url']
    locations+=f'''<article class="h-location-showcase"><div class="h-location-visual">
<img src="media/{photo}.jpg" {attr("hospital_photo"+str(n),"alt")} loading="lazy"><div class="h-location-overlay">{badge()}<h3>{tr(city)}</h3>
<p>{tr('address')}, {tr(city)}, {tr('state')}</p><p>{tr('hours_value')}</p></div></div>
<p class="h-location-caption">{tr("hospital_photo"+str(n))}</p><details class="h-map-details"><summary>{tr('map')}</summary><p class="h-note">{tr('map_note')}</p>
<iframe {attr('map','title')} loading="lazy" src="https://maps.google.com/maps?q={query}%2CMaharashtra%2CIndia&amp;output=embed"></iframe>
<a class="h-text-link" href="https://maps.google.com/?q={query}%2CMaharashtra%2CIndia" target="_blank" rel="noopener noreferrer">{tr('map')} ↗</a></details>
<p class="h-photo-credit">{tr('photo_credit')} · <a href="{source}" target="_blank" rel="noopener noreferrer">{author}</a> · <a href="{license_url}" target="_blank" rel="noopener noreferrer">{license_name}</a></p></article>'''
locations+='</div><p class="h-note h-photo-note">'+tr('photo_note')+'</p>'

journey=heading('journey','journey_desc')+'<div class="h-journey-showcase">'
for i,photo in enumerate(['hospital-corridor','hospital-exterior','hospital-imaging','hospital-consultation','hospital-community'],1):
    curve=''
    if i<5:
        a,b=(0,64) if i%2 else (64,0)
        curve=f'<svg class="h-journey-curve" viewBox="0 0 64 100" preserveAspectRatio="none" aria-hidden="true"><path d="M{a} 0 C{a} 50 {b} 50 {b} 100" vector-effect="non-scaling-stroke"/></svg>'
    journey+=f'''<article class="h-journey-row">{curve}<div class="h-journey-photo"><img src="media/{photo}.jpg" {attr("hospital_photo"+str(n),"alt")} loading="lazy"></div>
<div class="h-journey-marker"><span>0{i}</span></div><div class="h-journey-copy"><h3>{tr("step"+str(i))}</h3><p>{tr("step"+str(i)+"d")}</p></div></article>'''
journey+='</div>'

news=heading('news_title','news_desc')+'<div class="h-grid h-grid-3 h-news-guides">'
for i in range(1,5):
    news+=f'<article class="h-card h-guide"><div>{badge()} <span>{tr("guide")}</span></div><h3>{tr("guide"+str(i))}</h3><p>{tr("guide"+str(i)+"d")}</p></article>'
news+='</div>'
faq=heading('faq')+'<div class="h-faq">'
for i in range(1,5):faq+=f'<details><summary>{tr("faq"+str(i))}</summary><p>{tr("faq"+str(i)+"a")}</p></details>'
faq+='</div>'
appointment=f'''<div class="h-split h-appointment"><div>{heading('request_visit','appointment_desc','visit_plan')}
<p class="h-note">{tr('demo_form')}</p><div class="h-contact-actions"><button type="button" data-sample-contact="call">{icon('call')}{tr('call')}</button><button type="button" data-sample-contact="whatsapp">{icon('whatsapp')}{tr('whatsapp')}</button></div></div>
<form id="grievance-form" class="h-form" data-demo-form><div class="h-form-grid">
<label>{tr('name')}<input required {attr('name_hint','placeholder')} autocomplete="off"></label>
<label>{tr('phone')}<input type="tel" required pattern="[+0-9 ()-]{{10,18}}" placeholder="+91 00000 00000" autocomplete="off"></label>
<label>{tr('locations')}<select required>{opt('select_location','')}{opt('mumbai','mumbai')}{opt('pune','pune')}{opt('nagpur','nagpur')}</select></label>
<label>{tr('preferred_date')}<input type="date" required></label></div>
<label class="h-consent"><input type="checkbox" required><span>{tr('consent')} <a href="#privacy">{tr('privacy')}</a></span></label>
<button class="button is-primary h-button" type="submit">{tr('request')}</button><p class="h-form-status" role="status"></p></form></div>'''
privacy=heading('privacy','privacy_desc')+f'''<div class="h-grid h-grid-3 h-privacy-grid">
<div class="h-card h-dept-card"><h3>{tr('privacy_data')}</h3><p>{tr('privacy_data_desc')}</p></div>
<div class="h-card h-dept-card"><h3>{tr('privacy_choice')}</h3><p>{tr('privacy_choice_desc')}</p></div>
<div class="h-card h-dept-card"><h3>{tr('privacy_contact')}</h3><p>privacy@example.com {badge()}</p></div></div>'''
body=header+hero+stats+intro_block
for id,content,cls in [('departments',departments,'h-tinted'),('packages',packages,''),('doctors',doctors,''),('rates',rate_html,'h-tinted'),('locations',locations,''),('patient-journey',journey,''),('registration',cert,'h-tinted'),('insurance',schemes,''),('rights',rights,'h-tinted'),('grievance',grievance,''),('news',news,'h-tinted'),('faq',faq,''),('appointment',appointment,'h-tinted'),('privacy',privacy,'')]:
    body+=section(id,content,cls)
body+='</main>'
body+=f'''<footer class="h-footer"><div class="h-container"><div class="h-footer-grid">
<div class="h-footer-brand"><a class="h-brand" href="index.html"><span class="h-brand-icon">{icon('cross')}</span>{tr('brand')}</a><p>{tr('footer_note')}</p></div>
<nav {attr('nav_footer','aria-label')}>'''
for title,links in [
    ('footer_explore',[('about','company-pages/about.html'),('services_nav','index.html#departments'),('rates','index.html#rates'),('doctors','index.html#doctors'),('contact','contact-pages/contact-v2.html')]),
    ('footer_patient',[('journey','index.html#patient-journey'),('locations','index.html#locations'),('faq','index.html#faq'),('appointment','index.html#appointment')]),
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
# A sample desk anchor without implying a working emergency service.
body=body.replace('<div class="h-grid h-grid-3">','<div class="h-grid h-grid-3">',1)
body=body.replace('<article class="h-card h-dept-card"><div class="h-icon">'+icon('emergency'),'<article id="emergency-desk" class="h-card h-dept-card"><div class="h-icon">'+icon('emergency'),1)
body+=f'''<dialog id="sample-contact-dialog"><div class="h-dialog"><h2>{tr('contact_title')}</h2><p>+91 00000 00000 {badge()}</p><p>{tr('contact_demo')}</p><button type="button" class="button is-primary h-button" id="close-contact">{tr('close')}</button></div></dialog>
<script src="js/hospital-i18n.js"></script><script src="js/hospital-app.js"></script><script src="js/patient-journey.js"></script><script src="js/clinic-motion.bundle.js" defer></script>'''
head='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dooms Hospital | Maharashtra Hospital Demo</title>
<meta name="description" content="Sample hospital information, rates, doctors and patient services for a Maharashtra hospital demo.">
<link rel="icon" href="media/hospital-mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="css/hospital-template.css"><link rel="stylesheet" href="css/hospital.css"></head><body>'''
(ROOT/'index.html').write_text(head+body+'</body></html>')
(ROOT/'js/hospital-i18n.js').write_text('window.HOSPITAL_I18N = '+json.dumps(T,ensure_ascii=False,separators=(',',':'))+';\n')
# Print-ready source for each language; the PDF files are generated from these pages.
for lang in ['en','hi','mr']:
    rows=''.join(f'<tr><td>{escape(T[s][lang])}</td><td>{escape(T[c][lang])}</td><td>₹{v:,}</td></tr>' for s,c,v in rates)
    title=escape(T['rates'][lang]);sample=escape(T['sample'][lang])
    doc=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{title}</title><style>
    @font-face{{font-family:Fig;src:url('../media/fonts/figtree-latin-400-normal.woff2')}}
    @font-face{{font-family:Deva;src:url('../media/fonts/noto-sans-devanagari-devanagari-400-normal.woff2')}}
    body{{font-family:Fig,Deva,sans-serif;color:#171717;font-size:12pt}}h1{{font-size:25pt}}table{{border-collapse:collapse;width:100%}}td,th{{padding:9px;border-bottom:1px solid #ddd;text-align:left}}@page{{size:A4;margin:18mm}}
    </style></head><body><p>{escape(T['brand'][lang])} · {sample}</p><h1>{title}</h1>
    <p>{escape(T['updated'][lang])} · {escape(T['date'][lang])}</p><table><thead><tr>'''
    doc+=''.join(f'<th>{escape(T[k][lang])}</th>' for k in ['service','category','price'])+'</tr></thead><tbody>'+rows+'</tbody></table>'
    doc+=f'<p>{escape(T["sample_rates"][lang])}</p></body></html>'
    (ROOT/f'downloads/rates-{lang}.html').write_text(doc)
print('Hospital page and translations generated.')

# Secondary pages use the same navigation, translations and local assets.
import re
footer_markup=body[body.index('<footer'):body.index('<nav class="h-mobile-bar"')]
footer_markup=re.sub(r'href="#([^"]+)"',r'href="index.html#\1"',footer_markup)
mobile_markup=body[body.index('<nav class="h-mobile-bar"'):body.index('<dialog')]
mobile_markup=re.sub(r'href="#([^"]+)"',r'href="index.html#\1"',mobile_markup)
scripts_markup=body[body.index('<dialog'):]
def secondary(path,title,content,page):
    page_head=head.replace('<head>','<head><base href="../">').replace('Dooms Hospital | Maharashtra Hospital Demo','Dooms Hospital | '+title)
    page_header=header.replace('href="#main"',f'href="{path}#main"')
    html_doc=page_head+f'<div class="unused"></div>' if False else page_head
    html_doc=html_doc.replace('</head><body>','</head><body data-page="'+page+'">')
    html_doc+=page_header+'<main id="main">'+content+'</main>'+footer_markup+mobile_markup+scripts_markup+'</body></html>'
    (ROOT/path).write_text(html_doc)

about_content=f'''<section class="h-section h-page-intro"><div class="h-container">
<div class="h-page-title"><div class="h-eyebrow">{tr('about')}</div><h1>{tr('about_title')}</h1></div>
<div class="h-split h-page-mission"><div class="h-page-photo"><img src="media/about/team.jpg" alt="" loading="eager"></div>
<div>{heading('mission','mission_desc')}{button('services_nav','index.html#departments')}</div></div></div></section>'''
about_values=heading('values')+'<div class="h-grid h-grid-4">'
for key,desc,im in [('care_value','care_value_desc','care'),('personal_value','personal_value_desc','personal'),('prevention_value','prevention_value_desc','prevention'),('transparency_value','transparency_value_desc','transparency')]:
    about_values+=f'<article class="h-card h-dept-card"><div class="h-icon"><img src="media/about/{im}.svg" alt=""></div><h3>{tr(key)}</h3><p>{tr(desc)}</p></article>'
about_values+='</div>'
about_content+=section('values',about_values,'h-tinted')+section('doctors',doctors)
secondary('company-pages/about.html','About',''.join(about_content),'about')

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
