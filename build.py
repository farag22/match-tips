#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يولّد index.html لتوقعات مباريات اليوم في الدوريات الكبيرة (بتوقيت القاهرة)."""
import json, math, os, sys, datetime, urllib.request
from zoneinfo import ZoneInfo

AR = {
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
        d = get_json(f"https://site.api.espn.com/apis/v2/sports/soccer/{slug}/standings")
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
            d = get_json(f"https://site.api.espn.com/apis/site/v2/sports/soccer/{slug}/scoreboard?dates={d0:%Y%m%d}")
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
            out.append({"league": slug, "kick": kick, "home": home, "away": away,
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
    for i in range(9):
        for j in range(9):
            p = pois(i, lh) * pois(j, la)
            if i > j: ph += p
            elif i == j: pd += p
            else: pa += p
    tot = ph + pd + pa
    ph, pd, pa = ph/tot, pd/tot, pa/tot
    w = 0.14
    ph = ph*(1-w) + 0.42*w; pd = pd*(1-w) + 0.26*w; pa = pa*(1-w) + 0.32*w
    tot = ph + pd + pa; ph, pd, pa = ph/tot, pd/tot, pa/tot
    pick = max((("home", ph), ("draw", pd), ("away", pa)), key=lambda x: x[1])
    return {"h": ph, "d": pd, "a": pa, "pick": pick[0], "p": pick[1], "lh": lh, "la": la,
            "have": bool(hr and ar_), "hr": hr, "ar": ar_}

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
CSS = """
*{box-sizing:border-box}
body{margin:0;background:#f3f5fa;color:#0f172a;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Tahoma,"Noto Kufi Arabic","Helvetica Neue",Arial,sans-serif;line-height:1.65;-webkit-text-size-adjust:100%}
a{color:inherit}
.wrap{max-width:720px;margin:0 auto;padding:0 14px 40px}
header.top{background:linear-gradient(160deg,#0b1b33 0%,#12304f 55%,#0b1b33 100%);color:#fff;padding:22px 14px 26px;position:relative;overflow:hidden}
header.top:after{content:"";position:absolute;inset:auto 0 0 0;height:4px;background:linear-gradient(90deg,#c9a227,#0f766e,#c9a227)}
header .inner{max-width:720px;margin:0 auto}
.kicker{font-size:12px;letter-spacing:.5px;color:#c9d3e0;margin:0 0 6px}
h1{margin:0;font-size:25px;line-height:1.3;font-weight:800}
.date{margin:8px 0 0;font-size:14px;color:#cfe0ee}
.warn{background:#fff7e6;border:1px solid #f2d38b;color:#6b4a00;border-radius:12px;padding:10px 12px;font-size:13px;margin:14px 0 0;font-weight:600}
.warn.bottom{margin:26px 0 0;background:#fff1f1;border-color:#f3b8b8;color:#7a1c1c}
main{padding-top:16px}
.league{margin:22px 0 0}
.league h2{font-size:17px;margin:0 0 10px;display:flex;align-items:center;gap:8px;color:#0b1b33}
.league h2 span.count{font-size:12px;font-weight:600;color:#64748b;background:#e8edf6;border-radius:20px;padding:2px 9px}
.card{background:#fff;border:1px solid #e6eaf2;border-radius:16px;padding:14px;margin:0 0 12px;box-shadow:0 1px 2px rgba(15,23,42,.05)}
.mtop{display:flex;justify-content:space-between;align-items:center;font-size:12px;color:#64748b;margin-bottom:10px}
.mtop .time{font-weight:700;color:#0b1b33;background:#eef2f9;border-radius:8px;padding:3px 8px}
.mtop .st.live{color:#b91c1c;font-weight:700}
.teams{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:8px}
.team{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center}
.team img{width:38px;height:38px;object-fit:contain}
.team .ini{width:38px;height:38px;border-radius:50%;background:#eef2f9;display:flex;align-items:center;justify-content:center;font-weight:800;color:#334155;font-size:14px}
.team .nm{font-size:14px;font-weight:700;line-height:1.3}
.vs{font-size:12px;color:#94a3b8;font-weight:700}
.score{font-size:22px;font-weight:800;color:#0b1b33}
.pick{margin:12px 0 0;display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:14px}
.pick b{font-size:15px}
.badge{font-size:11px;font-weight:700;border-radius:20px;padding:3px 9px;background:#e7f5f0;color:#0f766e}
.badge.mid{background:#eef2f9;color:#475569}
.bars{display:flex;height:9px;border-radius:6px;overflow:hidden;margin:9px 0 6px;background:#eef2f9}
.bars i{display:block;height:100%}
.bars .b1{background:#0f766e}.bars .b2{background:#94a3b8}.bars .b3{background:#2563eb}
.legend{display:flex;justify-content:space-between;font-size:11px;color:#64748b}
.why{margin:10px 0 0;padding:0;list-style:none;font-size:12.5px;color:#475569}
.why li{padding-right:14px;position:relative;margin:2px 0}
.why li:before{content:"•";position:absolute;right:0;color:#c9a227}
.verdict{margin:10px 0 0;font-size:13px;font-weight:700;border-radius:10px;padding:8px 10px}
.verdict.hit{background:#e7f5f0;color:#0f766e}
.verdict.miss{background:#fdf2f2;color:#a13b3b}
.verdict.live{background:#eef2f9;color:#334155}
.empty{background:#fff;border:1px dashed #cbd5e1;border-radius:14px;padding:18px;text-align:center;color:#64748b;font-size:14px}
footer{margin:26px 0 0;font-size:12px;color:#64748b;text-align:center;line-height:1.9}
footer .src{color:#94a3b8}
details.method{background:#fff;border:1px solid #e6eaf2;border-radius:14px;padding:12px 14px;font-size:13px;color:#475569;margin:18px 0 0}
details.method summary{font-weight:700;color:#0b1b33;cursor:pointer}
.sep{margin:30px 0 6px;padding-top:8px;border-top:2px solid #e2e8f2}
.sep h2{font-size:18px;margin:0;color:#0b1b33}
@media(min-width:560px){h1{font-size:30px}.card{padding:16px}}
"""

def _league_block(ms, titles, stats_map, league_avgs):
    ms = sorted(ms, key=lambda x: x["kick"])
    lg = ms[0]["league"]
    out = [f'<section class="league"><h2>{titles.get(lg, lg)} <span class="count">{len(ms)}</span></h2>']
    for m in ms:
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
            body.append(card(m, stats_map, league_avgs))
        body.append("</section>")
    if pre:
        body.append(_grouped(pre, titles, order, stats_map, league_avgs))
    if post:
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
<script>setTimeout(function(){{location.reload();}}, 300000);</script>
</body></html>"""

def card(m, stats_map, league_avgs):
    hn, an = ar(m["home"]["name"]), ar(m["away"]["name"])
    hst = stats_map.get(m["league"], {}).get(m["home"]["id"])
    ast = stats_map.get(m["league"], {}).get(m["away"]["id"])
    hform = m["home"].get("form") or (hst or {}).get("form")
    aform = m["away"].get("form") or (ast or {}).get("form")
    pr = predict(hst, ast, hform, aform, league_avgs.get(m["league"]))
    mm = dict(m); mm["home"] = dict(m["home"], form=hform); mm["away"] = dict(m["away"], form=aform)
    def team_html(t, nm):
        if t.get("logo"):
            return f'<div class="team"><img src="{t["logo"]}" alt="{nm}" loading="lazy" onerror="this.style.display=\'none\'"><span class="nm">{nm}</span></div>'
        ini = (t.get("abbr") or nm[:3]).upper()
        return f'<div class="team"><div class="ini">{ini}</div><span class="nm">{nm}</span></div>'
    pick_name = hn if pr["pick"] == "home" else (an if pr["pick"] == "away" else "تعادل")
    pick_label = ("فوز " + pick_name) if pr["pick"] != "draw" else "التعادل"
    if m.get("state") == "post" or m.get("completed"):
        sh = m["home"].get("score"); sa = m["away"].get("score")
        try: sh = int(float(sh)); sa = int(float(sa))
        except Exception: sh = sa = None
        ok = False
        if sh is not None and sa is not None:
            ok = (pr["pick"] == "home" and sh > sa) or (pr["pick"] == "away" and sa > sh) or (pr["pick"] == "draw" and sh == sa)
            m["hit"] = ok
        sc = f'<div class="score">{sh} - {sa}</div>' if sh is not None else '<div class="vs">انتهت</div>'
        return f'''<article class="card"><div class="mtop"><span class="time">{fmt_time(m["kick"])}</span><span class="st">انتهت</span></div>
<div class="teams">{team_html(m["home"], hn)}{sc}{team_html(m["away"], an)}</div>
<div class="verdict {'hit' if ok else 'miss'}">{_verdict_icon(ok)} توقعنا {pick_label} ({round(pr["p"]*100)}%)</div></article>'''
    if m.get("state") == "in":
        sh = m["home"].get("score"); sa = m["away"].get("score")
        try: sc = f'<div class="score">{int(float(sh))} - {int(float(sa))}</div>'
        except Exception: sc = '<div class="vs">جارية</div>'
        return f'''<article class="card"><div class="mtop"><span class="time">{fmt_time(m["kick"])}</span><span class="st live">{m.get("detail") or "مباشر"}</span></div>
<div class="teams">{team_html(m["home"], hn)}{sc}{team_html(m["away"], an)}</div>
<div class="verdict live">توقعنا {pick_label} ({round(pr["p"]*100)}%)</div></article>'''
    badge_cls = "" if pr["p"] >= 0.45 else " mid"
    why = "".join(f"<li>{r}</li>" for r in reasons(mm, pr))
    return f'''<article class="card">
<div class="mtop"><span class="time">{fmt_time(m["kick"])}</span><span class="st">لم تبدأ</span></div>
<div class="teams">{team_html(m["home"], hn)}<div class="vs">VS</div>{team_html(m["away"], an)}</div>
<div class="pick"><span class="badge{badge_cls}">{strength_word(pr["p"])}</span><span>التوقع: <b>{pick_label}</b> — {round(pr["p"]*100)}%</span></div>
<div class="bars"><i class="b1" style="width:{pr["h"]*100:.1f}%"></i><i class="b2" style="width:{pr["d"]*100:.1f}%"></i><i class="b3" style="width:{pr["a"]*100:.1f}%"></i></div>
<div class="legend"><span>{hn} {round(pr["h"]*100)}%</span><span>تعادل {round(pr["d"]*100)}%</span><span>{an} {round(pr["a"]*100)}%</span></div>
<ul class="why">{why}</ul>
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
    main()
