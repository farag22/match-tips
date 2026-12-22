# -*- coding: utf-8 -*-
"""أسماء اللاعبين بالعربي — قاموس يدوي لحد ما نلاقي مصدر عربي موثوق."""
AR = {
 "Erling Haaland": "إيرلينغ هالاند",
 "Dominic Calvert-Lewin": "دومينيك كالفرت-ليوين",
 "Nicolas Jackson": "نيكولاس جاكسون",
 "Harvey Barnes": "هارفي بارنز",
 "Thierno Barry": "تييرنو باري",
 "Bruno Fernandes": "برونو فيرنانديز",
 "Raphinha": "رافينيا",
 "Kylian Mbappé": "كيليان مبابي",
 "Kylian Mbappe": "كيليان مبابي",
 "Yassir Zabiri": "ياسر زابيري",
 "Lamine Yamal": "لامين يامال",
 "Ante Budimir": "أنتي بوديمير",
 "Fermín López": "فيرمين لوبيز",
 "Fermin Lopez": "فيرمين لوبيز",
 "Donyell Malen": "دونيل مالين",
 "Gustavo Varela": "غوستافو فاريلا",
 "Nikola Krstovic": "نيكولا كرستوفيتش",
 "Marcus Thuram": "ماركوس تورام",
 "Pio Esposito": "بيو إسبوزيتو",
 "Antonio Raimondo": "أنطونيو رايموندو",
 "Patrik Schick": "باتريك شيك",
 "Niclas Füllkrug": "نيكلاس فولكروغ",
 "Niclas Fullkrug": "نيكلاس فولكروغ",
 "Phillip Tietz": "فيليب تيتز",
 "Igor Matanovic": "إيغور ماتانوفيتش",
 "Younes Ebnoutalib": "يونس ابن طالب",
 "Michael Gregoritsch": "ميشائيل غريغوريتش",
 "Esteban Lepaul": "إستيبان لوبول",
 "Amine Gouiri": "أمين غويري",
 "Lassine Sinayoko": "لاسين سينايوكو",
 "Elye Wahi": "إلي واهي",
 "Cameron Archer": "كاميرون آرتشر",
 "Boulaye Dia": "بولاي ديا",
 "Ivan Toney": "إيفان توني",
 "Cristiano Ronaldo": "كريستيانو رونالدو",
 "Youssef En-Nesyri": "يوسف النصيري",
 "Julien Domingues": "جوليان دومينغيز",
 "Ollie Watkins": "أولي واتكينز",
 "Alexandre Mendy": "ألكسندر ميندي",
 "Mohamed Salah": "محمد صلاح",
 "Harry Kane": "هاري كين",
 "Robert Lewandowski": "روبرت ليفاندوفسكي",
 "Vinícius Júnior": "فينيسيوس جونيور",
 "Vinicius Junior": "فينيسيوس جونيور",
 "Jude Bellingham": "جود بيلينغهام",
 "Bukayo Saka": "بوكايو ساكا",
 "Alexander Isak": "ألكسندر إيساك",
 "Cole Palmer": "كول بالمر",
 "Phil Foden": "فيل فودين",
 "Marcus Rashford": "ماركوس راشفورد",
 "Lautaro Martínez": "لاوتارو مارتينيز",
 "Lautaro Martinez": "لاوتارو مارتينيز",
 "Romelu Lukaku": "روميلو لوكاكو",
 "Karim Benzema": "كريم بنزيما",
 "Antoine Griezmann": "أنطوان غريزمان",
 "Ousmane Dembélé": "عثمان ديمبيلي",
 "Ousmane Dembele": "عثمان ديمبيلي",
 "Rafael Leão": "رافاييل لياو",
 "Rafael Leao": "رافاييل لياو",
 "Serhou Guirassy": "سيرهو غيراسي",
 "Omar Marmoush": "عمر مرموش",
 "Mostafa Mohamed": "مصطفى محمد",
 "Mohamed Sherif": "محمد شريف",
}


def ar(name):
    return AR.get((name or "").strip(), name)


def fix(scorers):
    out = {}
    for lg, rows in (scorers or {}).items():
        out[lg] = [dict(r, name=ar(r.get("name"))) for r in (rows or [])]
    return out
