#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يولّد index.html لتوقعات مباريات اليوم في الدوريات الكبيرة (بتوقيت القاهرة)."""
import json, math, os, sys, datetime, urllib.request
from zoneinfo import ZoneInfo

AR = {
    "Al Ahly SC": "الأهلي", "Zamalek SC": "الزمالك", "Al Ittehad": "الاتحاد السكندري",
    "Modern Sport FC": "مودرن سبورت", "Petrojet": "بتروجت", "El Gounah": "الجونة",
    "Smouha SC": "سموحة", "Ceramica Cleopatra": "سيراميكا كليوباترا", "Ismaily SC": "الإسماعيلي",
    "National Bank Of Egypt": "البنك الأهلي", "El Qanah FC": "القناة", "Ghazl El-Mehalla": "غزل المحلة",
    "Al Mokawloon Al Arab": "المقاولون العرب", "Wadi Degla": "وادي دجلة", "Abo Qir Semad": "أبوقير للأسمدة",
    "Petrol Asyut": "بترول أسيوط", "ENPPI": "إنبي", "Pyramids": "بيراميدز", "ZED FC": "زد",
    "Tala'ea El Gaish": "طلائع الجيش", "El Masry": "المصري", "Baladiyat El Mahalla": "بلدية المحلة",
    "Hull City": "هال سيتي", "Coventry City": "كوفنتري سيتي", "AFC Bournemouth": "بورنموث",
    "Bournemouth": "بورنموث", "Leeds United": "ليدز يونايتد", "Burnley": "بيرنلي",
    "Sunderland": "سندرلاند", "Wolves": "وولفرهامبتون", "Wolverhampton Wanderers": "وولفرهامبتون",
    "West Ham United": "وست هام", "Nottingham Forest": "نوتنجهام فورست", "Everton": "إيفرتون",
    "Crystal Palace": "كريستال بالاس", "Brentford": "برينتفورد", "Fulham": "فولهام",
    "Newcastle United": "نيوكاسل يونايتد", "Tottenham Hotspur": "توتنهام", "Aston Villa": "أستون فيلا",
    "Manchester United": "مانشستر يونايتد", "Manchester City": "مانشستر سيتي", "Arsenal": "أرسنال",
    "Chelsea": "تشيلسي", "Liverpool": "ليفربول", "Brighton & Hove Albion": "برايتون",
    "FC Porto": "بورتو", "Porto": "بورتو", "Famalicão": "فاماليكاو", "Famalicao": "فاماليكاو", "Famicailao": "فاماليكاو", "FC Famalicão": "فاماليكاو", "FC Famalicao": "فاماليكاو", "Famalicão": "فاماليكاو",
    "Sporting CP": "سبورتينج لشبونة", "Estoril": "إستوريل", "Braga": "براغا",
    "Vitoria de Guimaraes": "فيتوريا غيماريش", "Benfica": "بنفيكا", "Gil Vicente": "جيل فيسنتي",
    "Rio Ave": "ريو أفي", "Moreirense": "موريرينزي", "Arouca": "أروكا", "Casa Pia": "كازا بيا",
    "Farense": "فارينزي", "Nacional": "ناسيونال", "Santa Clara": "سانتا كلارا",
    "Trabzonspor": "طرابزون سبور", "Kocaelispor": "كوجالي سبور", "Galatasaray": "غلطة سراي",
    "Fenerbahce": "فنربخشة", "Besiktas": "بشكتاش", "Basaksehir": "باشاك شهير",
    "Kasimpasa": "قاسم باشا", "Antalyaspor": "أنطاليا سبور", "Alanyaspor": "ألانيا سبور",
    "Rizespor": "ريزا سبور", "Samsunspor": "سامسون سبور", "Gaziantep": "غازي عنتاب",
 # England
 "Arsenal":"أرسنال","Aston Villa":"أستون فيلا","Bournemouth":"بورنموث","Brentford":"برينتفورد",
 "Brighton & Hove Albion":"برايتون","Brighton":"برايتون","Burnley":"بيرنلي","Chelsea":"تشيلسي",
 "Crystal Palace":"كريستال بالاس","Everton":"إيفرتون","Fulham":"فولهام","Leeds United":"ليدز يونايتد",
 "Liverpool":"ليفربول","Manchester City":"مانشستر سيتي","Manchester United":"مانشستر يونايتد",
 "Newcastle United":"نيوكاسل يونايتد","Nottingham Forest":"نوتينجهام فورست","Sunderland":"سندرلاند",
 "Tottenham Hotspur":"توتنهام","West Ham United":"وست هام","Wolverhampton Wanderers":"وولفرهامبتون",
 "Wolves":"وولفرهامبتون","Leicester City":"ليستر سيتي","Ipswich Town":"إبسويتش تاون","Southampton":"ساوثهامبتون",
 "Sheffield United":"شيفيلد يونايتد","Luton Town":"لوتون تاون","Norwich City":"نورويتش سيتي",
 # Spain
 "Real Madrid":"ريال مدريد","Barcelona":"برشلونة","Atlético Madrid":"أتلتيكو مدريد","Atletico Madrid":"أتلتيكو مدريد",
 "Athletic Club":"أتلتيك بلباو","Athletic Bilbao":"أتلتيك بلباو","Real Betis":"ريال بيتيس","Real Sociedad":"ريال سوسييداد",
 "Villarreal":"فياريال","Sevilla":"إشبيلية","Valencia":"فالنسيا","Celta Vigo":"سيلتا فيجو","Girona":"جيرونا",
 "Osasuna":"أوساسونا","Rayo Vallecano":"رايو فاييكانو","Mallorca":"مايوركا","Getafe":"خيتافي","Alavés":"ألافيس",
 "Alaves":"ألافيس","Espanyol":"إسبانيول","Elche":"إلتشي","Levante":"ليفانتي","Real Oviedo":"ريال أوفييدو",
 "Deportivo La Coruña":"ديبورتيفو لاكورونيا","Las Palmas":"لاس بالماس","Valladolid":"بلد الوليد",
 # Italy
 "Inter Milan":"إنتر ميلان","Internazionale":"إنتر ميلان","AC Milan":"ميلان","Milan":"ميلان","Juventus":"يوفنتوس",
 "Napoli":"نابولي","Roma":"روما","Lazio":"لاتسيو","Atalanta":"أتالانتا","Fiorentina":"فيورنتينا","Bologna":"بولونيا",
 "Torino":"تورينو","Udinese":"أودينيزي","Genoa":"جنوى","Como":"كومو","Cagliari":"كالياري","Lecce":"ليتشي",
 "Hellas Verona":"هيلاس فيرونا","Verona":"هيلاس فيرونا","Parma":"بارما","Sassuolo":"ساسولو","Pisa":"بيزا",
 "Cremonese":"كريمونيزي","Empoli":"إمبولي","Monza":"مونزا","Frosinone":"فروزينوني","Salernitana":"ساليرنيتانا",
 # Germany
 "Bayern Munich":"بايرن ميونخ","Bayern München":"بايرن ميونخ","Borussia Dortmund":"بوروسيا دورتموند",
 "RB Leipzig":"لايبزيج","Bayer Leverkusen":"باير ليفركوزن","Eintracht Frankfurt":"أينتراخت فرانكفورت",
 "VfB Stuttgart":"شتوتجارت","SC Freiburg":"فرايبورج","TSG Hoffenheim":"هوفنهايم","Hoffenheim":"هوفنهايم",
 "Werder Bremen":"فيردر بريمن","VfL Wolfsburg":"فولفسبورج","Wolfsburg":"فولفسبورج","Mainz 05":"ماينز","Mainz":"ماينز",
 "FC Augsburg":"أوجسبورج","Augsburg":"أوجسبورج","Union Berlin":"يونيون برلين","Borussia Mönchengladbach":"بوروسيا مونشنغلادباخ",
 "Hamburger SV":"هامبورغ","Hamburg":"هامبورغ","1. FC Köln":"كولن","Cologne":"كولن","St. Pauli":"سانت باولي",
 "1. FC Heidenheim":"هايدنهايم","Heidenheim":"هايدنهايم","VfL Bochum":"بوخوم","Holstein Kiel":"هولشتاين كيل",
 # Europe / CL
 "Paris Saint-Germain":"باريس سان جيرمان","PSG":"باريس سان جيرمان","Marseille":"مارسيليا","Monaco":"موناكو","Lille":"ليل",
 "Lyon":"ليون","Benfica":"بنفيكا","Porto":"بورتو","Sporting CP":"سبورتينج لشبونة","Ajax":"أياكس","PSV Eindhoven":"بي إس في",
 "PSV":"بي إس في","Feyenoord":"فينورد","Club Brugge":"كلوب بروج","Celtic":"سلتيك","Rangers":"رينجرز",
 "Galatasaray":"غلطة سراي","Fenerbahce":"فنربخشة","Fenerbahçe":"فنربخشة","Olympiacos":"أولمبياكوس",
 "Shakhtar Donetsk":"شاختار دونيتسك","RB Salzburg":"سالزبورغ","Slavia Prague":"سلافيا براغ","FC Copenhagen":"كوبنهاجن",
 "Bodo/Glimt":"بودو جليمت","Qarabag":"قره باغ","Pafos":"بافوس","Union Saint-Gilloise":"سان جيلواز","Kairat Almaty":"كايرات",
 "Club Atlético de Madrid":"أتلتيكو مدريد","Bayer 04 Leverkusen":"باير ليفركوزن","Inter":"إنتر ميلان",
 # Egypt (365scores)
 "Al Ahly":"الأهلي","Zamalek":"الزمالك","Pyramids":"بيراميدز","Ismaily":"الإسماعيلي","ENPPI":"إنبي",
 "Petrol Asyut":"بترول أسيوط","Abo Qir Semad":"أبوقير للأسمدة","Wadi Degla":"وادي دجلة","Ghazl El-Mehalla":"غزل المحلة",
 "Al Mokawloon Al Arab":"المقاولون العرب","National Bank Of Egypt":"البنك الأهلي","El Qanah FC":"القناة",
 "Ceramica Cleopatra":"سيراميكا كليوباترا","Al Masry":"المصري","Smouha":"سموحة","El Gouna":"الجونة","Pharco":"فاركو",
 "Zed FC":"زد","Modern Sport":"مودرن سبورت","Ittihad Alexandria":"الاتحاد السكندري","El Geish":"طلائع الجيش",
 "Baladeyet El Mahalla":"بلدية المحلة","Haras El Hodoud":"حرس الحدود","Al Ittihad":"الاتحاد السكندري",
 "El Sekka El Hadid":"السكة الحديد","Aswan":"أسوان","El Dakhleya":"الداخلية","Al Nasr":"النصر","Olympic":"الأوليمبي",
 "Aluminium":"الألومنيوم","Sporting Alexandria":"سبورتنج","Tala'ea El Gaish":"طلائع الجيش",
}
AR.update({
 "Braga":"براغا","Famalicão":"فاماليكاو","Estoril":"إستوريل","Rio Ave":"ريو آفي","Arouca":"أروكا",
 "Moreirense":"موريرينسي","Casa Pia":"كازا بيا","Gil Vicente":"جيل فيسنتي","Nacional":"ناسيونال",
 "Santa Clara":"سانتا كلارا","Estrela Amadora":"إستريلا أمادورا","Vitória Guimarães":"فيتوريا غيماريش",
 "Académico de Viseu":"أكاديميكو دي فيزيو","AVS":"أفيس","Alverca":"ألفيركا","Tondela":"تونديلا",
 "Al Hilal":"الهلال","Al Nassr":"النصر","Al Ittihad":"اتحاد جدة","Al Ahli":"أهلي جدة","Al Shabab":"الشباب",
 "Al Riyadh":"الرياض","Al Taawoun":"التعاون","Al Fateh":"الفتح","Al Ettifaq":"الاتفاق","Al Khaleej":"الخليج",
 "Damac":"ضمك","Al Fayha":"الفيحاء","Al Raed":"الرائد","Al Okhdood":"الأخدود","Al Qadsiah":"القادسية",
 "Al Kholood":"الخلود","Neom":"نيوم","Al Najma":"النجمة","Al Hazem":"الحزم","Al Wehda":"الوحدة",
 "Galatasaray":"غلطة سراي","Fenerbahce":"فنربخشة","Fenerbahçe":"فنربخشة","Besiktas":"بشكتاش",
 "Trabzonspor":"طرابزون سبور","Basaksehir":"باشاك شهير","Kocaelispor":"كوجالي سبور","Konyaspor":"قونيا سبور",
 "Antalyaspor":"أنطاليا سبور","Alanyaspor":"ألانيا سبور","Kasimpasa":"قاسم باشا","Rizespor":"ريزه سبور",
 "Samsunspor":"سامسون سبور","Gaziantep":"غازي عنتاب","Goztepe":"جوزتيبي","Eyupspor":"أيوب سبور",
 "Karagumruk":"قراغمرك","Sivasspor":"سيواس سبور","Kayserispor":"قايسري سبور",
 "Ajax":"أياكس","PSV":"بي إس في","Feyenoord":"فينورد","AZ Alkmaar":"ألكمار","Twente":"تفينتي",
 "Utrecht":"أوتريخت","Heerenveen":"هيرينفين","Sparta Rotterdam":"سبارتا روتردام","Groningen":"خرونينجن",
 "NEC":"نيميخن","Fortuna Sittard":"فورتونا سيتارد","PEC Zwolle":"زفوله","Heracles":"هيراكليس",
 "Telstar":"تيلستار","Excelsior":"إكسلسيور","NAC Breda":"ناك بريدا","Volendam":"فولندام",
 "Club Brugge":"كلوب بروج","Anderlecht":"أندرلخت","Genk":"خينك","Gent":"خنت","Standard Liège":"ستاندارد لييج",
 "Antwerp":"أنتويرب","Cercle Brugge":"سيركل بروج","Mechelen":"مكلين","Charleroi":"شارلروا","Westerlo":"فيسترلو",
 "Sint-Truiden":"سينت ترويدن","Dender":"دندر","Zulte Waregem":"زولتي فاريجم","OH Leuven":"أو إتش لوفين",
 "Union Saint-Gilloise":"سان جيلواز",
 "Celtic":"سلتيك","Rangers":"رينجرز","Hearts":"هارتس","Hibernian":"هيبرنيان","Aberdeen":"أبردين",
 "Dundee United":"دندي يونايتد","Motherwell":"مذرويل","St Mirren":"سانت ميرين","Kilmarnock":"كيلمارنوك",
 "Dundee":"دندي","Falkirk":"فالكيرك","Livingston":"ليفينجستون",
 "América":"أمريكا","Guadalajara":"غوادالاخارا","Cruz Azul":"كروز أزول","Tigres":"تيغريس","Monterrey":"مونتيري",
 "Pumas":"بوماس","Toluca":"تولوكا","León":"ليون","Santos Laguna":"سانتوس لاغونا","Pachuca":"باتشوكا",
 "Atlas":"أطلس","Necaxa":"نيكاكسا","Puebla":"بويبلا","Querétaro":"كيريتارو","Juárez":"خواريز",
 "Mazatlán":"مازاتلان","Tijuana":"تيخوانا","Atlético San Luis":"أتلتيكو سان لويس",
 "Flamengo":"فلامينجو","Palmeiras":"بالميراس","Corinthians":"كورينثيانز","São Paulo":"ساو باولو",
 "Fluminense":"فلومينينسي","Vasco da Gama":"فاسكو دا جاما","Botafogo":"بوتافوجو","Internacional":"إنترناسيونال",
 "Grêmio":"غريميو","Cruzeiro":"كروزيرو","Atlético Mineiro":"أتلتيكو مينيرو","Bahia":"باهيا","Fortaleza":"فورتاليزا",
 "Athletico Paranaense":"أتلتيكو بارانينسي","Bragantino":"براغانتينو","Santos":"سانتوس","Ceará":"سيارا",
 "Juventude":"يوفنتودي","Mirassol":"ميراسول","Vitória":"فيتوريا",
 "River Plate":"ريفر بليت","Boca Juniors":"بوكا جونيورز","Racing Club":"راسينج","Independiente":"إندبندينتي",
 "San Lorenzo":"سان لورينزو","Vélez Sarsfield":"فيليز سارسفيلد","Estudiantes":"إستوديانتس","Talleres":"تاليريس",
 "Newell's Old Boys":"نيويلز أولد بويز","Rosario Central":"روزاريو سنترال","Lanús":"لانوس","Huracán":"هوراكان",
 "Argentinos Juniors":"أرخنتينوس جونيورز","Defensa y Justicia":"دفينسا وخوستيسيا","Godoy Cruz":"جودوي كروز",
 "Banfield":"بانفيلد","Tigre":"تيغري","Platense":"بلاتينسي","Instituto":"إنستيتوتو","Belgrano":"بلغرانو",
})


AR.update({
 "ADO Den Haag": "دين هاغ",
 "AEK Athens": "أيك أثينا",
 "AS Nancy Lorraine": "نانسي",
 "Ajax Amsterdam": "أياكس أمستردام",
 "Albacete": "ألباسيتي",
 "Almería": "ألميريا",
 "Amed SFK": "أميد سبور",
 "Annecy": "أنسي",
 "Arezzo": "أريتسو",
 "Aris": "أريس",
 "Ascoli": "أسكولي",
 "Asteras Tripoli": "أستيراس تريبولي",
 "Atromitos": "أتروميتوس",
 "Benevento": "بينيفينتو",
 "Birmingham City": "برمنغهام سيتي",
 "Blackburn Rovers": "بلاكبيرن روفرز",
 "Bolton Wanderers": "بولتون واندررز",
 "Boulogne": "بولوني",
 "Bristol City": "بريستول سيتي",
 "Burgos": "بورغوس",
 "C.D. Nacional": "ناسيونال ماديرا",
 "CD Sabadell": "ساباديل",
 "Cardiff City": "كارديف سيتي",
 "Carrarese": "كاراريزي",
 "Castellón": "كاستيون",
 "Catanzaro": "كاتانزارو",
 "Caykur Rizespor": "تشايكور ريزه سبور",
 "Cercle Brugge KSV": "سيركل بروج",
 "Cesena": "تشيزينا",
 "Ceuta": "سبتة",
 "Charlton Athletic": "تشارلتون أثلتيك",
 "Clermont Foot": "كليرمون فوت",
 "Cádiz": "قادش",
 "Córdoba": "قرطبة",
 "Derby County": "ديربي كاونتي",
 "Dijon FCO": "ديجون",
 "Dunkerque": "دونكيرك",
 "Eibar": "إيبار",
 "Eldense": "إلدنسي",
 "Erzurum BB": "أرضروم سبور",
 "Estrela": "إستوريل",
 "FC Andorra": "أندورا",
 "FC Groningen": "غرونينغن",
 "FC Twente": "تفينتي",
 "FC Utrecht": "أوتريخت",
 "Feyenoord Rotterdam": "فينورد روتردام",
 "Gaziantep FK": "غازي عنتاب",
 "Genclerbirligi": "غينتشلربيرليغي",
 "Go Ahead Eagles": "غو أهيد إيغلز",
 "Granada": "غرناطة",
 "Grenoble": "غرينوبل",
 "Guingamp": "غانغان",
 "Heart of Midlothian": "هارت أوف ميدلوثيان",
 "Iraklis": "إيراكليس",
 "Istanbul Basaksehir": "إسطنبول باشاك شهير",
 "Juve Stabia": "يوفي ستابيا",
 "KAA Gent": "غينت",
 "KV Kortrijk": "كورتريك",
 "KV Mechelen": "مكلين",
 "KVC Westerlo": "فيسترلو",
 "Kalamata": "كالاماتا",
 "Kifisia": "كيفيسيا",
 "Leganés": "ليغانيس",
 "Levadiakos": "ليفادياكوس",
 "Lincoln City": "لينكولن سيتي",
 "Lommel SK": "لوميل",
 "Mantova": "مانتوفا",
 "Maritimo": "ماريتيمو",
 "Metz": "ميتز",
 "Middlesbrough": "ميدلسبره",
 "Millwall": "ميلوول",
 "Modena": "مودينا",
 "Montpellier": "مونبلييه",
 "NEC Nijmegen": "نيميغن",
 "Nantes": "نانت",
 "OFI Crete": "أوفي كريت",
 "Oud-Heverlee Leuven": "لوفين",
 "PAOK": "باوك",
 "Padova": "بادوفا",
 "Palermo": "باليرمو",
 "Panathinaikos": "باناثينايكوس",
 "Panetolikos": "بانيتوليكوس",
 "Pau": "بو",
 "Portsmouth": "بورتسموث",
 "Preston North End": "بريستون نورث إند",
 "Queens Park Rangers": "كوينز بارك رينجرز",
 "RAAL La Louvière": "لالوفيار",
 "RC Celta Fortuna": "سيلتا فورتونا",
 "Racing Genk": "غنك",
 "Real Sociedad II": "ريال سوسييداد ب",
 "Real Valladolid": "بلد الوليد",
 "Red Star FC 93": "ريد ستار",
 "Rodez Aveyron": "روديز",
 "Royal Charleroi SC": "شارلروا",
 "SC Cambuur": "كامبور",
 "Saint-Étienne": "سانت إتيان",
 "Sampdoria": "سامبدوريا",
 "Sint-Truidense": "سينت ترويدن",
 "Sochaux": "سوشو",
 "Sporting Gijón": "سبورتينغ خيخون",
 "St Johnstone": "سانت جونستون",
 "Stade Laval": "لافال",
 "Stade de Reims": "ريمس",
 "Standard Liege": "ستاندارد لياج",
 "Stoke City": "ستوك سيتي",
 "Sudtirol": "سودتيرول",
 "Swansea City": "سوانزي سيتي",
 "Tenerife": "تينيريفي",
 "US Avellino": "أفيلينو",
 "Union St.-Gilloise": "يونيون سان جيلواز",
 "Vicenza": "فيتشنزا",
 "Virtus Entella": "فيرتوس إنتيلا",
 "Vitória de Guimaraes": "فيتوريا غيماريش",
 "Volos NFC": "فولوس",
 "Waasland-Beveren": "واسلاند بيفيرين",
 "Watford": "واتفورد",
 "West Bromwich Albion": "وست بروميتش ألبيون",
 "Willem II": "فيلم الثاني",
 "Wrexham": "ريكسهام",
 "Zulte-Waregem": "زولتي فاريغيم",
 "Çorum FK": "تشوروم"
})


AR.update({"Abha": "أبها", "Al Diriyah": "الدرعية", "Al Faisaly": "الفيصلي", "Neom SC": "نيوم"})


AR.update({"1. FC Union Berlin": "يونيون برلين", "AGF": "أرهوس", "AJ Auxerre": "أوكسير", "AS FAR": "الجيش الملكي", "AS Maniema Union": "مانيما يونيون", "AS Monaco": "موناكو", "AS Roma": "روما", "ASKO Kara": "أسكو كارا", "Adelaide United FC": "أديلايد يونايتد", "Al Ahli Tripoli": "الأهلي طرابلس", "Al Ain": "العين", "Al Hilal Omdurman": "الهلال السوداني", "Al Jazira Club": "الجزيرة", "Al Sadd": "السد", "Al Wahda FC": "الوحدة", "Al Wasl": "الوصل", "Al-Faisaly SC": "الفيصلي", "Al-Gharafa": "الغرافة", "Al-Hussein SC": "الحسين إربد", "Al-Khaldiya SC": "الخالدية", "Al-Muharraq SC": "المحرق", "Al-Nahda Club": "النهضة", "Al-Quwa Al-Jawiya": "القوة الجوية", "Al-Rayyan SC": "الريان", "Al-Seeb Club": "السيب", "Al-Shamal": "الشمال", "Al-Shorta SC": "الشرطة", "Albania": "ألبانيا", "Andorra": "أندورا", "Angers": "أنجيه", "Ararat-Armenia": "أرارات أرمينيا", "Arkadag FK": "أركاداغ", "Armenia": "أرمينيا", "Associação Black Bulls": "بلاك بولز", "Atlante": "أتلانتي", "Atlético Tucumán": "أتلتيكو توكومان", "Atlético de San Luis": "أتلتيكو سان لويس", "Atlético-MG": "أتلتيكو مينيرو", "Austria": "النمسا", "Azam FC": "أزام", "Azerbaijan": "أذربيجان", "BG Pathum United": "باثوم يونايتد", "Barracas Central": "باراكاس سنترال", "Beijing Guoan": "بكين غوان", "Belarus": "بيلاروسيا", "Belgium": "بلجيكا", "Belgrano (Córdoba)": "بيلغرانو", "Borac Banja Luka": "بوراتس بانيا لوكا", "Bosnia-Herzegovina": "البوسنة والهرسك", "Brest": "بريست", "Bulgaria": "بلغاريا", "Buriram United": "بوريهام يونايتد", "CD Primeiro de Agosto": "بريميرو دي أغوستو", "CR Belouizdad": "شباب بلوزداد", "CSKA Sofia": "سسكا صوفيا", "Central Córdoba (Santiago del Estero)": "سنترال كوردوبا", "Club Africain": "النادي الإفريقي", "Club Sportif Sfaxien": "الصفاقسي", "Colombe Sportiv Du Dja Et Lobo": "كولومب دو جا", "Cong An Ha Noi": "كونغ آن هانوي", "Coritiba": "كوريتيبا", "Croatia": "كرواتيا", "Cyprus": "قبرص", "Czechia": "التشيك", "Daejeon Hana Citizen FC": "دايجون هانا", "Denmark": "الدنمارك", "Deportivo": "ديبورتيفو", "Deportivo Madryn": "ديبورتيفو مادرين", "Deportivo Riestra": "ديبورتيفو ريسترا", "Dinamo Zagreb": "دينامو زغرب", "Durban City": "ديربان سيتي", "East Bengal FC": "إيست بنغال", "Egnatia": "إغناتيا", "England": "إنجلترا", "Esperance Sportive de Tunis": "الترجي التونسي", "Esteghlal FC": "استقلال طهران", "Estonia": "إستونيا", "Estudiantes de La Plata": "إستوديانتس لابلاتا", "F.C. København": "كوبنهاغن", "FC Cologne": "كولونيا", "FC Juárez": "خواريز", "FC Lugano": "لوغانو", "FC Midtjylland": "ميتيولاند", "FC Nasaf": "ناساف", "FC Nordsjælland": "نورشيلاند", "FC Nouadhibou": "نواذيبو", "FC Seoul": "سول", "FC Thun": "تون", "Faroe Islands": "جزر فارو", "Ferencvaros": "فرينتسفاروش", "Finland": "فنلندا", "France": "فرنسا", "Gamba Osaka": "غامبا أوساكا", "Gangwon FC": "غانغوون", "Georgia": "جورجيا", "Germany": "ألمانيا", "Gibraltar": "جبل طارق", "Gimnasia (Mendoza)": "خيمناسيا مندوزا", "Gimnasia La Plata": "خيمناسيا لابلاتا", "Godoy Cruz Antonio Tomba": "غودوي كروز", "Gol Gohar Sirjan FC": "غول غوهر", "Greece": "اليونان", "Hajduk Split": "هايدوك سبليت", "Hamburg SV": "هامبورغ", "Hapoel Be'er": "هبوعيل بئر السبع", "Horoya": "هورويا", "Hungary": "المجر", "Iberia 1999": "إيبيريا", "Iceland": "آيسلندا", "Independiente Rivadavia": "إندبندينتي ريفادافيا", "Instituto (Córdoba)": "إنستيتوتو", "Inter D'Escaldes": "إنتر إسكالديش", "Israel": "إسرائيل", "Italy": "إيطاليا", "Jablonec": "يابلونيتس", "Jagiellonia Bialystok": "ياغيلونيا بياويستوك", "Jeonbuk Hyundai Motors": "جيونبوك", "Johor Darul Ta'zim": "جوهور", "Kashima Antlers": "كاشيما أنتلرز", "Kashiwa Reysol": "كاشيوا ريسول", "Kauno Zalgiris": "كاونو جالغيريس", "Kazakhstan": "كازاخستان", "Kitchee SC": "كيتشي", "Kosovo": "كوسوفو", "KuPS Kuopio": "كووبس", "Kuching City": "كوتشينغ سيتي", "Kuwait SC": "الكويت", "Kyoto Sanga": "كيوتو سانغا", "LASK Linz": "لاسك لينز", "Latvia": "لاتفيا", "Le Havre AC": "لوهافر", "Le Mans": "لومان", "Lech Poznan": "ليخ بوزنان", "Lens": "لانس", "Levski Sofia": "ليفسكي صوفيا", "Liechtenstein": "ليختنشتاين", "Lillestrom": "ليلستروم", "Lincoln Red Imps": "لينكولن ريد إيمبس", "Lion City Sailors FC": "لايون سيتي", "Lithuania": "ليتوانيا", "Lorient": "لوريان", "Luxembourg": "لوكسمبورغ", "MC Alger": "مولودية الجزائر", "Machida Zelvia": "ماتشيدا زيلفيا", "Maghreb As De Fès": "المغرب الفاسي", "Malta": "مالطا", "Melbourne Victory": "ملبورن فيكتوري", "Mjällby AIF": "ميالبي", "Moldova": "مولدوفا", "Montenegro": "الجبل الأسود", "Málaga": "مالقا", "NK Celje": "تسيليه", "Neftchi Fergana": "نفتشي فرغانة", "Netherlands": "هولندا", "Newcastle Jets": "نيوكاسل جتس", "Nice": "نيس", "North Macedonia": "مقدونيا الشمالية", "Northern Ireland": "إيرلندا الشمالية", "Norway": "النرويج", "Novorizontino": "نوفوريزونتينو", "Omonia Nicosia": "أومونيا نيقوسيا", "Orlando Pirates": "أورلاندو بايرتس", "PKR Svay Rieng": "سفاي رينغ", "Pakhtakor": "باختاكور", "Paris FC": "باريس إف سي", "Persib Bandung": "برسيب باندونغ", "Petro de Luanda": "بترو أتلتيكو", "Phnom Penh Crown FC": "بنوم بنه", "Pohang Steelers": "بوهاينغ ستيلرز", "Poland": "بولندا", "Port FC": "بورت", "Portugal": "البرتغال", "Pumas UNAM": "بوماس", "Pyramids FC": "بيراميدز", "RSB Berkane": "نهضة بركان", "Racing Santander": "راسينغ سانتاندير", "Raja Casablanca": "الرجاء البيضاوي", "Ratchaburi FC": "راتشابوري", "Red Arrows": "ريد أروز", "Red Bull Bragantino": "براغانتينو", "Red Star Belgrade": "النجم الأحمر", "Republic of Ireland": "إيرلندا", "Riga FC": "ريغا", "Romania": "رومانيا", "Réal Bamako": "ريال باماكو", "SC Paderborn 07": "بادربورن", "SK Brann": "بران", "SK Sturm Graz": "شتورم غراتس", "SV Elversberg": "إلفرسبرغ", "Sabah FK": "صباح", "San Marino": "سان مارينو", "Sarmiento (Junín)": "سارمينتو", "Schalke 04": "شالكه", "Scotland": "اسكتلندا", "Serbia": "صربيا", "Shabab Al Ahli": "شباب الأهلي", "Shanghai Port FC": "شنغهاي بورت", "Shanghai Shenhua FC": "شنغهاي شينهوا", "Simba SC": "سيمبا", "Singida Black Stars": "سينغيدا", "Slovakia": "سلوفاكيا", "Slovan Bratislava": "سلوفان براتيسلافا", "Slovenia": "سلوفينيا", "Spain": "إسبانيا", "Sparta Prague": "سبارتا براغ", "Stade Rennais": "رين", "Strasbourg": "ستراسبورغ", "Sweden": "السويد", "Switzerland": "سويسرا", "Tai Po FC": "تاي بو", "Talleres (Córdoba)": "تاليريس", "Tampines Rovers FC": "تامبينس", "The Cong-Viettel FC": "فييتل", "Tigres UANL": "تيغريس", "Torreense": "تورينسي", "Toulouse": "تولوز", "Tractor": "تراكتور", "Troyes": "تروا", "Türkiye": "تركيا", "USM Alger": "اتحاد الجزائر", "Ukraine": "أوكرانيا", "Universitatea Craiova": "جامعة كرايوفا", "Unión (Santa Fe)": "أونيون سانتا في", "Venezia": "فينيسيا", "Viking FK": "فيكينغ", "Viktoria Plzen": "فيكتوريا بلزن", "Vila Nova": "فيلا نوفا", "Vissel Kobe": "فيسل كوبي", "Wales": "ويلز", "Wiliete SC": "ويليتي", "Young Africans": "يونغ أفريكانز"})

def ar(n):
    if not n: return ""
    return AR.get(n, n)


CAIRO = ZoneInfo("Africa/Cairo")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122 Safari/537.36"

def get_json(url, timeout=25, tries=3):
    err = None
    for _ in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            err = e
    raise err

ESPN_LEAGUES = [
    ("eng.1", "الدوري الإنجليزي الممتاز"),
    ("esp.1", "الدوري الإسباني"),
    ("ita.1", "الدوري الإيطالي"),
    ("ger.1", "الدوري الألماني"),
    ("fra.1", "الدوري الفرنسي"),
    ("uefa.champions", "دوري أبطال أوروبا"),
    ("uefa.europa", "الدوري الأوروبي"),
    ("uefa.europa.conf", "دوري المؤتمر الأوروبي"),
    ("ksa.1", "الدوري السعودي"),
    ("eng.fa", "كأس إنجلترا"),
    ("eng.league_cup", "كأس الرابطة الإنجليزية"),
    ("esp.copa_del_rey", "كأس ملك إسبانيا"),
    ("ita.coppa_italia", "كأس إيطاليا"),
    ("ger.dfb_pokal", "كأس ألمانيا"),
    ("ksa.kings.cup", "كأس خادم الحرمين الشريفين"),
    ("caf.champions", "دوري أبطال أفريقيا"),
    ("caf.confed", "كأس الكونفدرالية الأفريقية"),
    ("afc.champions", "دوري أبطال آسيا"),
    ("afc.cup", "دوري أبطال آسيا ٢"),
    ("ned.1", "الدوري الهولندي"),
    ("por.1", "الدوري البرتغالي"),
    ("tur.1", "الدوري التركي"),
    ("bel.1", "الدوري البلجيكي"),
    ("sco.1", "الدوري الاسكتلندي"),
    ("mex.1", "الدوري المكسيكي"),
    ("bra.1", "الدوري البرازيلي"),
    ("arg.1", "الدوري الأرجنتيني"),
    ("uefa.nations", "دوري الأمم الأوروبية"),
    ("uefa.super_cup", "كأس السوبر الأوروبي"),
    ("fifa.intercontinental_cup", "كأس القارات للأندية"),
]
EGY_NAME = "الدوري المصري"

def fmt_time(dt):
    s = dt.strftime("%I:%M")
    h, m = s.split(":")
    h = str(int(h))
    ampm = "ص" if dt.hour < 12 else "م"
    return f"{h}:{m} {ampm}"

AR_DAYS = ["الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت","الأحد"]
AR_MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]

def long_date(d):
    return f"{AR_DAYS[d.weekday()]} {d.day} {AR_MONTHS[d.month-1]} {d.year}"

# ---------- إحصائيات ----------
def espn_standings(slug):
    out = {}
    try:
        d = get_json(f"https://site.web.api.espn.com/apis/v2/sports/soccer/{slug}/standings")
    except Exception:
        return out
    for ch in d.get("children", []):
        for e in (ch.get("standings") or {}).get("entries", []):
            t = e.get("team") or {}
            st = {}
            for s in e.get("stats", []):
                st[s.get("name")] = s.get("value")
            logos = t.get("logos") or []
            out[str(t.get("id"))] = {
                "name": t.get("displayName"),
                "logo": logos[0].get("href") if logos else None,
                "gp": st.get("gamesPlayed"), "w": st.get("wins"), "d": st.get("ties"),
                "l": st.get("losses"), "gf": st.get("pointsFor"), "ga": st.get("pointsAgainst"),
                "pts": st.get("points"),
            }
    return out

def espn_matches(slug, day):
    evs = []
    for d0 in (day, day + datetime.timedelta(days=1)):
        try:
            d = get_json(f"https://site.web.api.espn.com/apis/site/v2/sports/soccer/{slug}/scoreboard?dates={d0:%Y%m%d}")
            evs += d.get("events", [])
        except Exception:
            continue
    out = []
    for e in evs:
        try:
            comp = e["competitions"][0]
            kick = datetime.datetime.fromisoformat(e["date"].replace("Z", "+00:00")).astimezone(CAIRO)
            if kick.date() != day:
                continue
            home = away = None
            for c in comp["competitors"]:
                t = c["team"]
                logos = t.get("logos") or []
                item = {"id": str(t.get("id")), "name": t.get("displayName") or t.get("name"),
                        "short": t.get("shortDisplayName") or t.get("name"),
                        "abbr": t.get("abbreviation"),
                        "logo": logos[0].get("href") if logos else None,
                        "form": c.get("form"), "score": c.get("score")}
                if c.get("homeAway") == "home": home = item
                else: away = item
            if not home or not away: continue
            st = (e.get("status") or {}).get("type") or {}
            out.append({"league": slug, "kick": kick, "home": home, "away": away, "eid": e.get("id"),
                        "state": st.get("state"), "detail": st.get("shortDetail") or st.get("detail") or "",
                        "completed": bool(st.get("completed")), "venue": (comp.get("venue") or {}).get("fullName")})
        except Exception:
            continue
    return out

def egypt_data(day):
    d1 = day.strftime("%d/%m/%Y")
    try:
        g = get_json("https://webws.365scores.com/web/games/?appTypeId=5&langId=1&timezoneName=Africa/Cairo&sports=1&startDate=%s&endDate=%s" % (d1.replace("/", "%2F"), d1.replace("/", "%2F")))
    except Exception:
        g = {"games": []}
    stats = {}
    try:
        s = get_json("https://webws.365scores.com/web/standings/?appTypeId=5&langId=1&competitions=552&live=false&withSeasons=false")
        for row in (s.get("standings") or [{}])[0].get("rows", []):
            c = row.get("competitor") or {}
            form = ""
            for gg in (row.get("detailedRecentForm") or [])[:5]:
                h = gg.get("homeCompetitor") or {}; a2 = gg.get("awayCompetitor") or {}
                if str(h.get("id")) == str(c.get("id")):
                    mine, other = h.get("score"), a2.get("score")
                else:
                    mine, other = a2.get("score"), h.get("score")
                if mine is None or other is None: continue
                form += "W" if mine > other else ("D" if mine == other else "L")
            stats[str(c.get("id"))] = {"gp": row.get("gamePlayed"), "w": row.get("gamesWon"), "d": row.get("gamesEven"),
                                    "l": row.get("gamesLost"), "gf": row.get("for"), "ga": row.get("against"),
                                    "pts": row.get("points"), "logo": None, "form": form or None}
    except Exception:
        pass
    out = []
    for x in g.get("games", []):
        if x.get("competitionId") != 552: continue
        try:
            kick = datetime.datetime.fromisoformat(x["startTime"]).astimezone(CAIRO)
            if kick.date() != day: continue
            h = x["homeCompetitor"]; a = x["awayCompetitor"]
            sg = x.get("statusGroup")
            state = "pre" if sg == 2 else ("post" if sg == 4 else "in")
            def team(c):
                return {"id": str(c.get("id")), "name": c.get("name"), "short": c.get("name"),
                        "abbr": c.get("symbolicName"),
                        "logo": None, "form": None, "score": c.get("score") if state != "pre" else None}
            out.append({"league": "egy", "kick": kick, "home": team(h), "away": team(a),
                        "state": state, "detail": x.get("statusText") or "", "completed": state == "post"})
        except Exception:
            continue
    return out, stats

# ---------- الموديل ----------
def form_stats(f):
    if not f: return None
    f = "".join(ch for ch in f.upper() if ch in "WDL")[-5:]
    if not f: return None
    pts = sum(3 if c == "W" else 1 if c == "D" else 0 for c in f)
    return {"n": len(f), "pts": pts, "w": f.count("W"), "d": f.count("D"), "l": f.count("L"), "s": f}

def rates(st, avg=1.35, k=7.0):
    if not st: return None
    try: gp = float(st.get("gp") or 0)
    except Exception: gp = 0.0
    if gp < 3: return None
    gf = float(st.get("gf") or 0); ga = float(st.get("ga") or 0)
    return {"gf": gf/gp, "ga": ga/gp, "sgf": (gf + k*avg)/(gp + k), "sga": (ga + k*avg)/(gp + k),
            "ppg": float(st.get("pts") or 0)/gp, "gp": gp}

def pois(k, lam):
    return math.exp(-lam) * (lam ** k) / math.factorial(k)

def predict(home_st, away_st, home_form, away_form, league_avg):
    avg = league_avg if league_avg and league_avg > 0.8 else 1.35
    hr = rates(home_st, avg); ar_ = rates(away_st, avg)
    if hr and ar_:
        lh = 1.33 * (hr["sgf"]/avg) * (ar_["sga"]/avg)
        la = 1.10 * (ar_["sgf"]/avg) * (hr["sga"]/avg)
    elif hr:
        lh = 1.33 * (hr["sgf"]/avg); la = 1.10 * (hr["sga"]/avg)
    elif ar_:
        lh = 1.33 * (ar_["sga"]/avg); la = 1.10 * (ar_["sgf"]/avg)
    else:
        lh, la = 1.42, 1.12
    hf = form_stats(home_form); af = form_stats(away_form)
    if hf: lh *= 1 + 0.03 * (hf["pts"] - 7)
    if af: la *= 1 + 0.03 * (af["pts"] - 7)
    lh = max(0.35, min(3.6, lh)); la = max(0.30, min(3.6, la))
    ph = pd = pa = 0.0
    best = (0, 0, 0.0)
    for i in range(9):
        for j in range(9):
            p = pois(i, lh) * pois(j, la)
            if i > j: ph += p
            elif i == j: pd += p
            else: pa += p
            if p > best[2]: best = (i, j, p)
    tot = ph + pd + pa
    ph, pd, pa = ph/tot, pd/tot, pa/tot
    w = 0.14
    ph = ph*(1-w) + 0.42*w; pd = pd*(1-w) + 0.26*w; pa = pa*(1-w) + 0.32*w
    tot = ph + pd + pa; ph, pd, pa = ph/tot, pd/tot, pa/tot
    pick = max((("home", ph), ("draw", pd), ("away", pa)), key=lambda x: x[1])
    best = (0, 0, 0.0)
    for i in range(9):
        for j in range(9):
            if pick[0] == "home" and not i > j: continue
            if pick[0] == "draw" and not i == j: continue
            if pick[0] == "away" and not i < j: continue
            p2 = pois(i, lh) * pois(j, la)
            if p2 > best[2]: best = (i, j, p2)
    att_h = (hr["sgf"]/avg) if hr else 1.0
    att_a = (ar_["sgf"]/avg) if ar_ else 1.0
    def_c = (hr["sga"]/avg) if hr else 1.0
    def_a = (ar_["sga"]/avg) if ar_ else 1.0
    ch = max(2.2, min(8.5, 4.6 * (0.72 + 0.45*att_h + 0.10*def_a)))
    ca = max(2.0, min(8.5, 4.6 * (0.66 + 0.45*att_a + 0.10*def_c)))
    kh = max(0.8, min(4.2, 1.95 * (0.85 + 0.22*def_c + 0.10*att_a)))
    ka = max(0.8, min(4.2, 1.95 * (0.85 + 0.22*def_a + 0.10*att_h)))
    return {"h": ph, "d": pd, "a": pa, "pick": pick[0], "p": pick[1], "lh": lh, "la": la,
            "have": bool(hr and ar_), "hr": hr, "ar": ar_,
            "score": (best[0], best[1]), "conf": best[2],
            "corners": (round(ch, 1), round(ca, 1)), "cards": (round(kh, 1), round(ka, 1))}

def form_words(fs):
    if not fs: return None
    parts = []
    if fs["w"]: parts.append("فوز" if fs["w"] == 1 else f"{fs['w']} فوز")
    if fs["d"]: parts.append("تعادل" if fs["d"] == 1 else f"{fs['d']} تعادل")
    if fs["l"]: parts.append("خسارة" if fs["l"] == 1 else f"{fs['l']} خسارة")
    return " و".join(parts)

def reasons(m, pr):
    out = []
    hf = form_stats(m["home"].get("form")); af = form_stats(m["away"].get("form"))
    hn, an = ar(m["home"]["name"]), ar(m["away"]["name"])
    if hf or af:
        bits = []
        if hf: bits.append(f"{hn} آخر {hf['n']}: {form_words(hf)}")
        if af: bits.append(f"{an} آخر {af['n']}: {form_words(af)}")
        out.append(" · ".join(bits))
    if pr.get("hr") and pr.get("ar"):
        out.append(f"{hn} يسجل {pr['hr']['gf']:.1f} ويستقبل {pr['hr']['ga']:.1f} في المباراة، و{an} يسجل {pr['ar']['gf']:.1f} ويستقبل {pr['ar']['ga']:.1f}")
    elif pr.get("hr"):
        out.append(f"{hn} يسجل {pr['hr']['gf']:.1f} ويستقبل {pr['hr']['ga']:.1f} في المباراة في المتوسط")
    elif pr.get("ar"):
        out.append(f"{an} يسجل {pr['ar']['gf']:.1f} ويستقبل {pr['ar']['ga']:.1f} في المباراة في المتوسط")
    if not out:
        out.append("بيانات الفريقين في الموسم ده محدودة، فالتوقع مبني على أفضلية الملعب فقط")
    return out[:2]

def strength_word(p):
    if p >= 0.55: return "توقع واضح"
    if p >= 0.45: return "توقع متوسط"
    return "مباراة متكافئة"

# ---------- الرسم ----------
def _load_js():
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "assistant.js"), encoding="utf-8") as f:
            return f.read()
    except Exception:
        return ""

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&display=swap');
*{box-sizing:border-box;margin:0}
body{font-family:Cairo,-apple-system,"Segoe UI",Tahoma,sans-serif;background:#06170f;color:#eaf7f0;line-height:1.6;-webkit-text-size-adjust:100%}
a{color:inherit}
.hero{background:radial-gradient(120% 100% at 50% 0%,#0f5132 0%,#072a1c 55%,#04150e 100%);padding:22px 16px 26px;position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,transparent 49.6%,rgba(255,255,255,.06) 49.6%,rgba(255,255,255,.06) 50.4%,transparent 50.4%),radial-gradient(circle at 50% 118%,transparent 58px,rgba(255,255,255,.08) 59px,rgba(255,255,255,.08) 60px,transparent 61px);pointer-events:none}
.hero .in{max-width:760px;margin:0 auto;position:relative}
.brand{display:flex;justify-content:space-between;align-items:center;font-weight:900;font-size:13px;color:#8ff0c0}
.brand .g{color:#f0c869}
h1{font-size:27px;line-height:1.25;margin:10px 0 4px;font-weight:900;color:#fff}
.sub{font-size:13px;color:#9dc4b3}
.pill{display:inline-block;margin-top:12px;background:rgba(240,200,105,.14);border:1px solid rgba(240,200,105,.35);color:#f6d98b;font-size:11.5px;padding:6px 12px;border-radius:999px;font-weight:700}
.wrap{max-width:760px;margin:0 auto;padding:16px 14px 40px}
.league h2,.liveblock h2,.finblock h2{font-size:16px;margin:22px 0 10px;display:flex;align-items:center;gap:8px;color:#8ff0c0;font-weight:800}
.count{font-size:11.5px;font-weight:700;color:#0b3d2a;background:#8ff0c0;border-radius:20px;padding:2px 9px}
.dot{width:8px;height:8px;border-radius:50%;background:#ff4d6d;box-shadow:0 0 0 4px rgba(255,77,109,.18);display:inline-block}
.stat{background:linear-gradient(120deg,#123c2a,#0a2419);border:1px solid #245c42;border-radius:14px;padding:12px 14px;font-size:13px;color:#cfe9dc;margin:0 0 12px}
.stat b{color:#8ff0c0;font-size:16px}
.card{background:linear-gradient(180deg,#0e2a20,#0a2118);border:1px solid #1b4632;border-radius:18px;padding:13px;margin:0 0 12px;box-shadow:0 10px 24px -16px #000}
.card.live{border-color:#2c6a4d}
.mh{display:flex;justify-content:space-between;font-size:11.5px;color:#84a898;margin-bottom:9px}
.stt{font-weight:700;color:#a9d6c1}
.stt.live{color:#ff8fa3;font-weight:800}
.row{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:6px}
.tm{display:flex;flex-direction:column;align-items:center;gap:7px;font-size:12.5px;font-weight:700;text-align:center;color:#e6f6ee}
.tm img{width:40px;height:40px;object-fit:contain}
.tm .lg{width:40px;height:40px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:12px;background:linear-gradient(160deg,#1b4a35,#0d2a1f);border:1px solid #2a6349;color:#c8f5df}
.mid{text-align:center}
.sc{font-size:23px;font-weight:900;letter-spacing:.5px;color:#fff}
.pre{font-size:10.5px;color:#f0c869;font-weight:700;margin-top:1px}
.bars{display:flex;height:8px;border-radius:6px;overflow:hidden;margin:11px 0 5px;background:#12301f}
.bars i{display:block;height:100%}
.bars .b1{background:linear-gradient(90deg,#12a97b,#8ff0c0)}
.bars .b2{background:#5b7a6b}
.bars .b3{background:linear-gradient(90deg,#3b82f6,#93c5fd)}
.lgd{display:flex;justify-content:space-between;font-size:10.5px;color:#84a898}
.nums{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin:11px 0 0}
.nums>div{background:#0b2419;border:1px solid #17402e;border-radius:11px;padding:7px 4px;text-align:center}
.nums b{display:block;font-size:13.5px;color:#8ff0c0;font-weight:900}
.nums span{display:block;font-size:9.5px;color:#7fa593;line-height:1.35}
.pick2{margin:10px 0 0;font-size:12.5px;color:#cfe9dc}
.pick2 b{color:#f0c869}
.why{margin:8px 0 0;padding:0;list-style:none;font-size:11.5px;color:#8fb8a5}
.why li{padding-right:12px;position:relative;margin:2px 0}
.why li:before{content:"•";position:absolute;right:0;color:#f0c869}
.verdict{margin:10px 0 0;font-size:12.5px;font-weight:800;border-radius:10px;padding:7px 10px}
.verdict.hit{background:rgba(143,240,192,.12);color:#8ff0c0}
.verdict.miss{background:rgba(255,77,109,.12);color:#ff9fb0}
.verdict.live{background:rgba(255,255,255,.06);color:#cfe9dc}
.ico{font-weight:900}
.sep{margin:26px 0 4px;padding-top:10px;border-top:1px solid #17402e}
.sep h2{font-size:17px;color:#f0c869;margin:0}
.empty{background:#0b2419;border:1px dashed #245c42;border-radius:14px;padding:18px;text-align:center;color:#9dc4b3;font-size:13px}
details.method{background:#0b2419;border:1px solid #17402e;border-radius:14px;padding:12px 14px;font-size:12.5px;color:#a9d6c1;margin:20px 0 0}
details.method summary{font-weight:800;color:#8ff0c0;cursor:pointer}
footer{margin:22px 0 0;font-size:11.5px;color:#7fa593;text-align:center;line-height:1.9}
footer .src{color:#5d7d6d}
.warn{margin:14px 0 0;background:rgba(240,200,105,.12);border:1px solid rgba(240,200,105,.3);color:#f6d98b;border-radius:12px;padding:9px 12px;font-size:12px;font-weight:700}
.warn.bottom{background:rgba(255,77,109,.10);border-color:rgba(255,77,109,.3);color:#ffc2cc}
@media(min-width:640px){h1{font-size:32px}.wrap,.hero .in{max-width:900px}}

.ev{margin-top:9px}
.evrow{display:flex;gap:8px;font-size:11px;color:#a9d6c1;padding:5px 0;border-top:1px solid #17402e;line-height:1.5}
.evm{color:#f0c869;font-weight:800;min-width:28px}
.wp{display:flex;justify-content:space-between;gap:6px;font-size:11px;color:#cfe9dc;background:#0b2419;border:1px solid #17402e;border-radius:10px;padding:6px 10px;margin-top:9px}
.askbtn{position:fixed;bottom:14px;left:14px;z-index:40;background:linear-gradient(180deg,#f0c869,#d9a83c);color:#20160a;border:0;border-radius:999px;padding:9px 13px;font-family:inherit;font-weight:900;font-size:11.5px;opacity:.96;box-shadow:0 10px 24px -8px rgba(0,0,0,.7);cursor:pointer}
.sheet{position:fixed;inset:0;background:rgba(3,12,8,.78);z-index:50;display:none;flex-direction:column;justify-content:flex-end;padding:14px}
.sheet.open{display:flex}
.sh{display:flex;justify-content:space-between;align-items:center;padding:0 4px 8px;color:#8ff0c0;font-weight:900;font-size:14px}
.shx{font-size:12px;color:#a9d6c1;cursor:pointer;font-weight:700}
#shb{background:#0b2419;border:1px solid #17402e;border-radius:16px 16px 0 0;padding:14px;max-height:52vh;overflow:auto;color:#cfe9dc;font-size:12.5px}
.shf{display:flex;gap:8px;background:#0b2419;border:1px solid #17402e;border-top:0;border-radius:0 0 16px 16px;padding:10px}
.shf input{flex:1;background:#06170f;border:1px solid #1b4632;border-radius:10px;padding:10px;color:#eaf7f0;font-family:inherit;font-size:13px}
.shf button{background:#f0c869;color:#20160a;border:0;border-radius:10px;padding:10px 14px;font-family:inherit;font-weight:900;font-size:13px}
.msg{color:#a9d6c1;line-height:1.8}
.ansh{font-weight:900;color:#fff;font-size:14px;margin-bottom:3px}
.ansl{font-size:11px;color:#84a898;margin-bottom:8px}
.ansr{margin:6px 0;color:#cfe9dc}
.ansg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin:8px 0}
.ansg>div{background:#0e2a20;border:1px solid #17402e;border-radius:10px;padding:6px;text-align:center}
.ansg b{display:block;color:#8ff0c0;font-size:13px}
.ansg span{font-size:9.5px;color:#7fa593}
.answhy{font-size:11.5px;color:#8fb8a5;margin-top:8px;line-height:1.7}
.ansd{font-size:10.5px;color:#5d7d6d;margin-top:8px}
.wrap{padding-bottom:86px}

.blk{margin-top:10px}
.tiles{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:10px}
.tile{background:#0b2419;border:1px solid #17402e;border-radius:14px;padding:10px;display:flex;flex-direction:column;align-items:flex-start;gap:2px}
.tile .ic{font-size:15px;line-height:1;margin-bottom:3px}
.tile b{font-size:15px;color:#8ff0c0;font-weight:900}
.tile span{font-size:10px;color:#7fa593}
.ic.flag{width:16px;height:16px;background:linear-gradient(135deg,#f0c869 50%,#d9a83c 50%);clip-path:polygon(0 0,100% 18%,100% 82%,0 100%)}
.ic.cardic{width:12px;height:16px;border-radius:2px;background:linear-gradient(180deg,#ffd84d,#e0a800)}
.pred{margin-top:10px;background:linear-gradient(120deg,#123c2a,#0a2419);border:1px solid #245c42;border-radius:14px;padding:10px 12px;display:flex;justify-content:space-between;align-items:center;gap:8px}
.pred .prh{font-size:11px;color:#9dc4b3;font-weight:700}
.pred .prb{text-align:left}
.pred .prb b{display:block;color:#f0c869;font-size:14px;font-weight:900}
.pred .prb span{font-size:10.5px;color:#a9d6c1}

.stats{margin-top:10px;background:#0b2419;border:1px solid #17402e;border-radius:14px;padding:10px 12px}
.shd{display:flex;justify-content:space-between;gap:6px;font-size:10px;color:#7fa593;margin-bottom:8px}
.shd span:nth-child(2){color:#8ff0c0;font-weight:700}
.srow{display:grid;grid-template-columns:34px 1fr 34px;align-items:center;gap:8px;margin:7px 0}
.sv{font-size:12px;font-weight:800;color:#cfe9dc;text-align:center}
.strack{display:flex;height:7px;border-radius:6px;overflow:hidden;background:#12301f}
.strack .sh{background:linear-gradient(90deg,#12a97b,#8ff0c0)}
.strack .sa{background:linear-gradient(90deg,#3b82f6,#93c5fd)}
.slab{grid-column:1/4;text-align:center;font-size:10px;color:#7fa593;margin-top:-3px}

.topblock{margin:6px 0 4px}
.topblock h2{font-size:16px;margin:6px 0 10px;display:flex;align-items:center;gap:8px;color:#f0c869;font-weight:800}
.tbox{background:#0b2419;border:1px solid #245c42;border-radius:16px;padding:10px 12px}
.thd{display:grid;grid-template-columns:1fr auto 46px;gap:8px;font-size:10px;color:#7fa593;padding-bottom:6px;border-bottom:1px solid #17402e}
.thd span:nth-child(2),.thd span:nth-child(3){text-align:center}
.trow{display:grid;grid-template-columns:1fr auto 46px;gap:8px;align-items:center;padding:8px 0;border-bottom:1px solid #12301f}
.trow:last-child{border:0}
.tt{font-size:12.5px;color:#e6f6ee;display:flex;gap:5px;align-items:center;flex-wrap:wrap}
.tt span{color:#5d7d6d;font-size:10px}
.tp{font-size:11px;color:#a9d6c1;text-align:center;white-space:nowrap}
.tc{font-size:12px;font-weight:900;color:#8ff0c0;text-align:center}
.tnote{font-size:10px;color:#7fa593;margin-top:7px;text-align:center}

.chips{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:10px 0}
.chip{background:#0c2118;border:1px solid #1e4a35;border-radius:14px;padding:9px 10px;display:flex;flex-direction:column;gap:3px;align-items:center}
.chip .ic{font-size:15px;line-height:1}
.chip b{font-size:10.5px;color:#9fc7b3;font-weight:600}
.chip .cv{font-size:12.5px;color:#eaf7f0;font-weight:800;direction:ltr}
.stats{margin:10px 0;background:#0b2419;border:1px solid #1e4a35;border-radius:14px;padding:8px 10px}
.shd{display:grid;grid-template-columns:1fr auto 1fr;font-size:10px;color:#8fb5a2;padding-bottom:6px;border-bottom:1px solid #173a2b;text-align:center}
.srow{display:grid;grid-template-columns:34px 1fr 34px;grid-template-areas:"hv track av" "lab lab lab";gap:3px 8px;padding:6px 0;border-bottom:1px solid #12301f;align-items:center}
.srow:last-child{border:0}
.sv{font-size:11px;color:#dff3e8;font-weight:800;text-align:center;direction:ltr}
.srow .sv:first-child{grid-area:hv}
.srow .sv:last-of-type{grid-area:av}
.strack{grid-area:track;display:flex;height:6px;border-radius:6px;overflow:hidden;background:#102a1e}
.strack .sh{background:#f0c869;height:100%}
.strack .sa{background:#4fd1a0;height:100%}
.slab{grid-area:lab;font-size:9.5px;color:#8fb5a2;text-align:center}
"""

TEAM_STATS = {}
ASSIST = []

def load_teamstats():
    global TEAM_STATS
    try:
        p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "team_stats.json")
        with open(p, encoding="utf-8") as f:
            TEAM_STATS = json.load(f)
    except Exception:
        TEAM_STATS = {}

def _league_block(ms, titles, stats_map, league_avgs):
    ms = sorted(ms, key=lambda x: x["kick"])
    lg = ms[0]["league"]
    out = [f'<section class="league"><h2>{titles.get(lg, lg)} <span class="count">{len(ms)}</span></h2>']
    for m in ms:
        m["lname"] = titles.get(lg, lg)
        out.append(card(m, stats_map, league_avgs))
    out.append("</section>")
    return "".join(out)

def _grouped(ms, titles, order, stats_map, league_avgs):
    groups = {}
    for m in ms:
        groups.setdefault(m["league"], []).append(m)
    seq = [x for x in order if x in groups] + [x for x in groups if x not in order]
    return "".join(_league_block(groups[lg], titles, stats_map, league_avgs) for lg in seq)

def _verdict_icon(ok):
    return '<span class="ico ok">✓</span>' if ok else '<span class="ico no">✗</span>'

def render(day, matches, stats_map, league_avgs, updated, tomorrow=None, tday=None):
    JS = _load_js()
    order = [x for x, _ in ESPN_LEAGUES] + ["egy"]
    titles = {x: t for x, t in ESPN_LEAGUES}; titles["egy"] = EGY_NAME
    live = [m for m in matches if m.get("state") == "in"]
    pre = [m for m in matches if m.get("state") == "pre"]
    post = [m for m in matches if m.get("state") == "post" or m.get("completed")]
    correct = sum(1 for m in post if m.get("hit"))
    body = []
    if live:
        body.append(f'<section class="liveblock"><h2><span class="dot"></span>مباشر الآن <span class="count">{len(live)}</span></h2>')
        for m in sorted(live, key=lambda x: x["kick"]):
            m["lname"] = titles.get(m["league"], m["league"])
            body.append(card(m, stats_map, league_avgs))
        body.append("</section>")
    if pre:
        body.append(_grouped(pre, titles, order, stats_map, league_avgs))
    if post:
        for m in post: m["lname"] = titles.get(m["league"], m["league"])
        cards = [card(m, stats_map, league_avgs) for m in sorted(post, key=lambda x: x["kick"])]
        correct = sum(1 for m in post if m.get("hit"))
        body.append(f'<section class="finblock"><h2>انتهت النهاردة <span class="count">{len(post)}</span></h2>'
                    f'<div class="stat">توقعاتنا اللي طلعت صح: <b>{correct}</b> من <b>{len(post)}</b></div>'
                    + "".join(cards) + "</section>")
    if not matches:
        body.append('<div class="empty">مفيش مباريات في البطولات المتابَعة النهاردة.</div>')
    if tomorrow:
        body.append(f'<div class="sep"><h2>مباريات بكرة · {long_date(tday)}</h2></div>')
        body.append(_grouped(tomorrow, titles, order, stats_map, league_avgs))
    top = sorted([a for a in ASSIST if a.get("state") == "pre" and a.get("conf", 0) >= 8],
                 key=lambda a: -a["conf"])[:4]
    if top:
        rows = "".join(
            f'<div class="trow"><div class="tt"><b>{a["h"]}</b><span>×</span><b>{a["a"]}</b></div>'
            f'<div class="tp">{a["pick"]} · {a["score"]}</div><div class="tc">{a["conf"]}%</div></div>'
            for a in top)
        blk = ('<section class="topblock"><h2>أعلى ثقة <span class="count">%d</span></h2>'
               '<div class="tbox"><div class="thd"><span>المباراة</span><span>التوقع</span><span>الثقة</span></div>%s</div>'
               '<div class="tnote">المباريات اللي أرقامها أوضح. الثقة تقدير من البيانات مش وعد بنتيجة.</div></section>'
               % (len(top), rows))
        idx = next((i for i, b in enumerate(body) if b.lstrip().startswith('<section class="lg"')), len(body))
        body.insert(idx, blk)
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#0b1b33">
<title>توقعات مباريات اليوم — {day.day} {AR_MONTHS[day.month-1]} {day.year}</title>
<meta name="description" content="توقعات تحليلية لمباريات اليوم في الدوريات الكبيرة والعربية والأوروبية، بتوقيت القاهرة.">
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="inner">
<p class="kicker">تحليل المباريات · بتوقيت القاهرة</p>
<h1>توقعات مباريات اليوم</h1>
<p class="date">{long_date(day)}</p>
<div class="warn">توقعات تحليلية مش ضمان، ومفيش أي نصيحة مالية أو مراهنات.</div>
</div></header>
<div class="wrap">
<main>{''.join(body)}</main>
<details class="method"><summary>إزاي بنحسب التوقع؟</summary>
<p>التوقع مبني على فورمة كل فريق في آخر ٥ مباريات، ومعدل الأهداف اللي بيسجلها ويستقبلها في الموسم، وأفضلية الملعب. بنحوّل ده لأرقام احتمال لكل نتيجة (فوز الفريق الأول / تعادل / فوز الفريق التاني). الأرقام تقديرية ومش ضمان، ومفيش أي محتوى بيشجع على المراهنات.</p>
<p class="src">مصادر البيانات: ESPN و365Scores.</p>
</details>
<div class="warn bottom">توقعات تحليلية مش ضمان، ومفيش أي نصيحة مالية أو مراهنات.</div>
<footer>آخر تحديث: {updated}<br>الصفحة بتتحدّث لوحدها كل ١٠ دقايق وقت المباريات <span class="src">· بتوقيت القاهرة</span></footer>
</div>
<script id="mt-data" type="application/json">{json.dumps(ASSIST, ensure_ascii=False)}</script>
{JS}
<script>setTimeout(function(){{location.reload();}}, 3600000);</script>
</body></html>
"""

def _bar(pr):
    return (f'<div class="bars"><i class="b1" style="width:{pr["h"]*100:.1f}%"></i>'
            f'<i class="b2" style="width:{pr["d"]*100:.1f}%"></i>'
            f'<i class="b3" style="width:{pr["a"]*100:.1f}%"></i></div>')

def _stats_block(m, hn, an):
    th = TEAM_STATS.get(f'{m["league"]}:{m["home"]["id"]}') or {}
    ta = TEAM_STATS.get(f'{m["league"]}:{m["away"]["id"]}') or {}
    if not th or not ta:
        return ""
    rows = [
        ("مجموع الأهداف", ("gf", "ga"), False),
        ("الأهداف المسجلة", ("gf",), False),
        ("الأهداف المستقبلة", ("ga",), False),
        ("الاستحواذ", ("poss",), True),
        ("إجمالي التسديدات", ("shots",), False),
        ("على المرمى", ("sot",), False),
        ("خارج المرمى", ("soff",), False),
        ("ركنيات", ("corners",), False),
        ("بطاقات صفراء", ("cards",), False),
    ]
    out = []
    for label, keys, pct in rows:
        def val(t):
            vs = [t.get(k) for k in keys if t.get(k) is not None]
            if len(vs) != len(keys):
                return None
            return sum(float(v) for v in vs)
        hv, av = val(th), val(ta)
        if hv is None or av is None:
            continue
        tot = hv + av
        hw = 50.0 if tot <= 0 else hv / tot * 100.0
        fmt = (lambda x: f"{x:.0f}%") if pct else (lambda x: f"{x:.1f}")
        out.append('<div class="srow"><div class="sv">%s</div><div class="strack"><i class="sh" style="width:%.1f%%"></i><i class="sa" style="width:%.1f%%"></i></div><div class="sv">%s</div><div class="slab">%s</div></div>' % (fmt(hv), hw, 100 - hw, fmt(av), label))
    if not out:
        return ""
    return ('<div class="stats"><div class="shd"><span>%s</span><span>متوسط آخر ٥ مباريات</span><span>%s</span></div>%s</div>' % (hn, an, "".join(out)))

def card(m, stats_map, league_avgs):
    hn, an = ar(m["home"]["name"]), ar(m["away"]["name"])
    hst = stats_map.get(m["league"], {}).get(m["home"]["id"])
    ast = stats_map.get(m["league"], {}).get(m["away"]["id"])
    ts_h0 = TEAM_STATS.get(f'{m["league"]}:{m["home"]["id"]}') or {}
    ts_a0 = TEAM_STATS.get(f'{m["league"]}:{m["away"]["id"]}') or {}
    if not hst and ts_h0.get("gf") and ts_h0.get("n"):
        hst = {"gp": ts_h0["n"], "gf": ts_h0["gf"]*ts_h0["n"], "ga": ts_h0["ga"]*ts_h0["n"], "pts": None}
    if not ast and ts_a0.get("gf") and ts_a0.get("n"):
        ast = {"gp": ts_a0["n"], "gf": ts_a0["gf"]*ts_a0["n"], "ga": ts_a0["ga"]*ts_a0["n"], "pts": None}
    hform = m["home"].get("form") or (hst or {}).get("form") or ts_h0.get("form")
    aform = m["away"].get("form") or (ast or {}).get("form") or ts_a0.get("form")
    pr = predict(hst, ast, hform, aform, league_avgs.get(m["league"]))
    mm = dict(m); mm["home"] = dict(m["home"], form=hform); mm["away"] = dict(m["away"], form=aform)
    def team_html(t, nm):
        if t.get("logo"):
            return f'<div class="tm"><img src="{t["logo"]}" alt="{nm}" loading="lazy" onerror="this.style.display=\'none\'"><span>{nm}</span></div>'
        ini = (t.get("abbr") or nm[:3]).upper()
        return f'<div class="tm"><div class="lg">{ini}</div><span>{nm}</span></div>'
    pick_name = hn if pr["pick"] == "home" else (an if pr["pick"] == "away" else "تعادل")
    pick_label = ("فوز " + pick_name) if pr["pick"] != "draw" else "التعادل"
    sh, sa = pr["score"]
    ts_h = TEAM_STATS.get(f'{m["league"]}:{m["home"]["id"]}')
    ts_a = TEAM_STATS.get(f'{m["league"]}:{m["away"]["id"]}')
    if ts_h and ts_a:
        pr["corners"] = (ts_h["corners"], ts_a["corners"])
        pr["cards"] = (ts_h["cards"], ts_a["cards"])
    try:
        ASSIST.append({"h": hn, "a": an, "lg": m.get("lname", ""), "kick": fmt_time(m["kick"]),
                       "state": m.get("state"), "pick": pick_label, "conf": round(pr["conf"]*100),
                       "score": f'{sh}-{sa}',
                       "hp": round(pr["h"], 3), "dp": round(pr["d"], 3), "ap": round(pr["a"], 3),
                       "lh": round(pr["lh"], 2), "la": round(pr["la"], 2),
                       "ch": pr["corners"][0], "ca": pr["corners"][1],
                       "kh": pr["cards"][0], "ka": pr["cards"][1],
                       "why": " ".join(reasons(mm, pr)),
                       "sh": m["home"].get("score"), "sa": m["away"].get("score")})
    except Exception:
        pass
    lname = m.get("lname", "")
    if m.get("state") == "post" or m.get("completed"):
        rsh = m["home"].get("score"); rsa = m["away"].get("score")
        try: rsh = int(float(rsh)); rsa = int(float(rsa))
        except Exception: rsh = rsa = None
        ok = False
        if rsh is not None and rsa is not None:
            ok = (pr["pick"] == "home" and rsh > rsa) or (pr["pick"] == "away" and rsa > rsh) or (pr["pick"] == "draw" and rsh == rsa)
            m["hit"] = ok
        sc = f'{rsh} - {rsa}' if rsh is not None else 'انتهت'
        return f'''<article class="card"><div class="mh"><span class="lg2">{lname}</span><span class="stt">انتهت</span></div>
<div class="row">{team_html(m["home"], hn)}<div class="mid"><div class="sc">{sc}</div><div class="pre">توقعنا {sh}-{sa}</div></div>{team_html(m["away"], an)}</div>
<div class="verdict {'hit' if ok else 'miss'}">{_verdict_icon(ok)} {pick_label} ({round(pr["p"]*100)}%)</div></article>'''
    if m.get("state") == "in":
        rsh = m["home"].get("score"); rsa = m["away"].get("score")
        try: sc = f'{int(float(rsh))} - {int(float(rsa))}'
        except Exception: sc = '—'
        return f'''<article class="card live" data-ev="{m.get("eid","")}" data-lg="{m["league"]}" data-lh="{pr["lh"]:.2f}" data-la="{pr["la"]:.2f}" data-h="{hn}" data-a="{an}"><div class="mh"><span class="lg2">{lname}</span><span class="stt live">{m.get("detail") or "مباشر"}</span></div>
<div class="row">{team_html(m["home"], hn)}<div class="mid"><div class="sc">{sc}</div><div class="pre">توقعنا {sh}-{sa}</div></div>{team_html(m["away"], an)}</div>
<div class="wp"><span>فرصة فوز {hn} {round(pr["h"]*100)}%</span><span>تعادل {round(pr["d"]*100)}%</span><span>فوز {an} {round(pr["a"]*100)}%</span></div>
<div class="verdict live">توقعنا {pick_label} ({round(pr["p"]*100)}%)</div>
<div class="ev"></div></article>'''

    why = "".join(f"<li>{r}</li>" for r in reasons(mm, pr))
    conf_txt = "ثقة عالية" if pr["conf"] >= 0.12 else ("ثقة متوسطة" if pr["conf"] >= 0.08 else "ثقة منخفضة")
    sb = _stats_block(m, hn, an)
    if not sb:
        sb = ('<div class="chips"><div class="chip"><span class="ic">🚩</span><b>الركنيات المتوقعة</b>'
              '<span class="cv">%s · %s</span></div><div class="chip"><span class="ic">🟨</span>'
              '<b>الكروت الصفراء</b><span class="cv">%s · %s</span></div></div>'
              % (pr["corners"][0], pr["corners"][1], pr["cards"][0], pr["cards"][1]))
    return f'''<article class="card">
<div class="mh"><span class="lg2">{lname}</span><span class="stt">{fmt_time(m["kick"])}</span></div>
<div class="row">{team_html(m["home"], hn)}<div class="mid"><div class="sc">{sh} - {sa}</div><div class="pre">{conf_txt} · {round(pr["conf"]*100)}%</div></div>{team_html(m["away"], an)}</div>
<div class="blk">
{_bar(pr)}
<div class="lgd"><span>{hn} {round(pr["h"]*100)}%</span><span>تعادل {round(pr["d"]*100)}%</span><span>{an} {round(pr["a"]*100)}%</span></div>
</div>
{sb}
<div class="pred"><div class="prh">التوقع</div><div class="prb"><b>{pick_label}</b><span>{round(pr["p"]*100)}% احتمال · {conf_txt}</span></div></div>
<div class="blk"><ul class="why">{why}</ul></div>
</article>'''


def collect(d):
    matches, stats_map, league_avgs = [], {}, {}
    for slug, _ in ESPN_LEAGUES:
        ms = espn_matches(slug, d)
        if not ms: continue
        matches += ms
        st = espn_standings(slug)
        stats_map[slug] = st
        gfs = [x["gf"]/x["gp"] for x in st.values() if x.get("gp") and x.get("gf") is not None and x["gp"] >= 5]
        league_avgs[slug] = (sum(gfs)/len(gfs)) if gfs else 1.35
    egy, egy_stats = egypt_data(d)
    if egy:
        stats_map["egy"] = egy_stats
        gfs = [x["gf"]/x["gp"] for x in egy_stats.values() if x.get("gp") and x.get("gf") is not None and x["gp"] >= 3]
        league_avgs["egy"] = (sum(gfs)/len(gfs)) if gfs else 1.35
        matches += egy
    return matches, stats_map, league_avgs

def main():
    argv = sys.argv[1:]
    if "--date" in argv:
        d = datetime.date.fromisoformat(argv[argv.index("--date") + 1])
    else:
        d = datetime.datetime.now(CAIRO).date()
    load_teamstats()
    matches, stats_map, league_avgs = collect(d)
    upcoming = [m for m in matches if m.get("state") == "pre"]
    tomorrow = None; tday = d + datetime.timedelta(days=1)
    if len(upcoming) < 3:
        tomorrow, _, _ = collect(tday)
        if not tomorrow: tomorrow = None
    updated = datetime.datetime.now(CAIRO).strftime("%d/%m/%Y %I:%M %p").replace("AM", "ص").replace("PM", "م")
    html = render(d, matches, stats_map, league_avgs, updated, tomorrow, tday)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"today={len(matches)} upcoming={len(upcoming)} tomorrow={len(tomorrow or [])} bytes={len(html)}")

if __name__ == "__main__":
    # ١) الموقع الكامل (الرئيسية + الدوريات + الجداول + المباريات + التوقعات)
    try:
        import sitelib, site_html
        data = sitelib.build_data()
        try:
            news = json.load(open("news.json", encoding="utf-8"))
        except Exception:
            news = []
        try:
            ads = json.load(open("adcodes.json", encoding="utf-8"))
        except Exception:
            ads = {}
        open("index.html", "w", encoding="utf-8").write(site_html.render(data, news, ads=ads))
        print("site: matches %d tables %d ads %s" % (len(data["matches"]), len(data["tables"]), ",".join(sorted(ads)) or "off"))
        # صفحات ثابتة بعناوين حقيقية للفهرسة + sitemap + robots
        try:
            import seopages, os
            built = []
            for path, route, seo in seopages.pages(data, news):
                page = site_html.render(data, news, route=route, seo=seo, ads=ads)
                if path == "/":
                    open("index.html", "w", encoding="utf-8").write(page)
                    site_page = page
                else:
                    for base_dir in (".", "_site"):
                        d = os.path.join(os.path.dirname(os.path.abspath(__file__)), base_dir, path.strip("/"))
                        os.makedirs(d, exist_ok=True)
                        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page)
                built.append(path)
            sm, rb = seopages.sitemap(data, built), seopages.ROBOTS
            for base_dir in (".", "_site"):
                dd = os.path.join(os.path.dirname(os.path.abspath(__file__)), base_dir)
                os.makedirs(dd, exist_ok=True)
                open(os.path.join(dd, "sitemap.xml"), "w", encoding="utf-8").write(sm)
                open(os.path.join(dd, "robots.txt"), "w", encoding="utf-8").write(rb)
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_site", "index.html"), "w", encoding="utf-8").write(
                open("index.html", encoding="utf-8").read())
            # ملفات تحقق جوجل
            import glob, shutil
            for gv in glob.glob("google*.html"):
                shutil.copy(gv, os.path.join(os.path.dirname(os.path.abspath(__file__)), "_site", gv))
            print("seo pages:", len(built))
        except Exception as e:
            print("seo pages failed:", e)
    except Exception as e:
        print("site build failed:", e)
