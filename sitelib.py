#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني موقع كامل (صفحة واحدة بـhash routing) من نفس مصادر build.py المجانية."""
import json, datetime, sys, os, urllib.request
import build as B

CAIRO = B.CAIRO

BADGES = {}
try:
    import json as _j, os as _o
    BADGES = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "badges.json"), encoding="utf-8"))
except Exception:
    BADGES = {"index": {}, "tile": 24}
BI = BADGES.get("index", {})
MAIN = ["eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "ksa.1", "por.1", "tur.1", "uefa.champions", "egy"]
SCORER_LEAGUES = ["eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "ksa.1"]

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)

def scorers():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "scorers.json")
    try:
        d = json.load(open(path, encoding="utf-8"))
        if (datetime.datetime.now().timestamp() - d.get("_ts", 0)) < 86400:
            return d.get("leagues", {})
    except Exception:
        d = {}
    out = {}
    year = datetime.datetime.now(CAIRO).year
    for slug in SCORER_LEAGUES:
        try:
            j = get("https://sports.core.api.espn.com/v2/sports/soccer/leagues/%s/seasons/%d/types/1/leaders" % (slug, year))
            cat = next((c for c in j.get("categories", []) if c.get("name") == "goalsLeaders"), None)
            if not cat:
                continue
            rows = []
            for l in cat.get("leaders", [])[:6]:
                ref = l.get("athlete", {}).get("$ref", "")
                if not ref:
                    continue
                a = get(ref.replace("http://", "https://"))
                rows.append({"name": a.get("displayName", ""), "goals": int(l.get("value") or 0),
                             "photo": (a.get("headshot") or {}).get("href", "")})
            if rows:
                out[slug] = rows
        except Exception:
            continue
    json.dump({"_ts": datetime.datetime.now().timestamp(), "leagues": out}, open(path, "w", encoding="utf-8"), ensure_ascii=False)
    return out

def match_obj(m, lg_name):
    hn, an = B.ar(m["home"]["name"]), B.ar(m["away"]["name"])
    hst = None
    return {
        "id": str(m.get("eid") or ""),
        "lg": m["league"], "lgn": lg_name,
        "h": hn, "a": an,
        "hid": str(m["home"]["id"]), "aid": str(m["away"]["id"]),
        "hl": m["home"].get("logo") or "", "al": m["away"].get("logo") or "",
        "hs": m["home"].get("score"), "as": m["away"].get("score"),
        "st": m.get("state"), "dt": m.get("detail") or "",
        "kick": m["kick"].isoformat() if hasattr(m["kick"], "isoformat") else str(m["kick"]),
    }

def egypt_table():
    try:
        j = get("https://webws.365scores.com/web/standings/?appTypeId=5&langId=1&timezoneName=Africa%2FCairo&competitions=552&live=false&withSeasons=true")
        rows = (j.get("standings") or [{}])[0].get("rows") or []
        out = []
        for r in rows:
            c = r.get("competitor") or {}
            out.append({"id": str(c.get("id", "")), "n": B.ar(c.get("name", "")),
                        "gp": r.get("gamePlayed"), "w": r.get("gamesWon"), "d": r.get("gamesEven"),
                        "l": r.get("gamesLost"), "gf": r.get("for"), "ga": r.get("against"),
                        "pts": int(r.get("points") or 0),
                        "logo": ""})
        out.sort(key=lambda x: (-x["pts"], -((x["gf"] or 0) - (x["ga"] or 0))))
        for r in out:
            r["bi"] = BI.get("egy:%s" % r["id"], -1)
        return out
    except Exception:
        return []


def attach_extras(matches):
    """تشكيل الفريقين والمواجهات المباشرة — بنجيبها وقت البناء وندفنها في الصفحة."""
    import json as _j
    import urllib.request as _u

    def get(u):
        r = _u.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        return _j.load(_u.urlopen(r, timeout=8))

    FORM = {}

    def team_form(lg, tid):
        key = "%s:%s" % (lg, tid)
        if key in FORM:
            return FORM[key]
        out = []
        try:
            d = get("https://site.web.api.espn.com/apis/site/v2/sports/soccer/%s/teams/%s/schedule" % (lg, tid))
            for e in (d.get("events") or []):
                comp = (e.get("competitions") or [{}])[0]
                cs = comp.get("competitors") or []
                me = next((c for c in cs if str(((c.get("team") or {}).get("id"))) == str(tid)), None)
                op = next((c for c in cs if c is not me), None)
                if not me or not op:
                    continue
                hs, as_ = me.get("score"), op.get("score")
                try:
                    hs, as_ = float(hs.get("value") if isinstance(hs, dict) else hs), float(as_.get("value") if isinstance(as_, dict) else as_)
                except Exception:
                    continue
                out.append((e.get("date") or "", "W" if hs > as_ else ("D" if hs == as_ else "L")))
            out.sort(reverse=True)
            out = [x[1] for x in out[:5]]
        except Exception:
            out = []
        FORM[key] = out
        return out

    STAT_ROWS = [("possessionPct", "الاستحواذ", "%"), ("totalShots", "التسديدات", ""),
                 ("shotsOnTarget", "على المرمى", ""), ("wonCorners", "ركنيات", ""),
                 ("yellowCards", "بطاقات صفراء", ""), ("foulsCommitted", "أخطاء", ""),
                 ("offsides", "تسلل", ""), ("saves", "تصديات", ""), ("passPct", "دقة التمرير", "%")]

    for m in matches:
        lg, eid = m.get("lg"), m.get("id")
        if not lg or not eid:
            continue
        try:
            s = get("https://site.web.api.espn.com/apis/site/v2/sports/soccer/%s/summary?event=%s" % (lg, eid))
        except Exception:
            continue
        ex = {}
        # إحصائيات الماتش الحقيقية (بعد صافرة البداية أو بعد النهاية) من ESPN
        if m.get("st") in ("in", "post"):
            try:
                bt = (s.get("boxscore") or {}).get("teams") or []
                vals = {}
                for t in bt:
                    tid = str(((t.get("team") or {}).get("id")))
                    vals[tid] = {x.get("name"): x.get("displayValue") for x in (t.get("statistics") or [])}
                hv = vals.get(str(m.get("hid"))) or {}
                av = vals.get(str(m.get("aid"))) or {}
                rows = []
                for key, label, unit in STAT_ROWS:
                    a, b = hv.get(key), av.get(key)
                    if a is None or b is None:
                        continue
                    try:
                        fa, fb = float(a), float(b)
                    except Exception:
                        continue
                    if unit == "%" and fa <= 1 and fb <= 1:
                        fa, fb = fa * 100, fb * 100
                    rows.append([label, fa, fb, unit])
                if rows:
                    ex["ms"] = rows
            except Exception:
                pass
        # فورمة آخر ٥ لكل فريق
        try:
            fh = team_form(lg, m.get("hid"))
            fa = team_form(lg, m.get("aid"))
            if fh or fa:
                ex["fh"], ex["fa"] = fh, fa
        except Exception:
            pass
        ss = [x for x in (s.get("seasonseries") or []) if x.get("events")]
        if ss:
            rows = []
            for ev in ss[0]["events"][:5]:
                cs = ev.get("competitors") or (((ev.get("competitions") or [{}])[0]).get("competitors") or [])
                home = next((x for x in cs if x.get("homeAway") == "home"), cs[0] if cs else {})
                away = next((x for x in cs if x.get("homeAway") == "away"), cs[1] if len(cs) > 1 else {})

                def nm(t):
                    tt = t.get("team") or {}
                    return tt.get("shortDisplayName") or tt.get("displayName") or ""

                rows.append([(ev.get("date") or "")[:10], nm(home), home.get("score"), away.get("score"), nm(away)])
            if rows:
                ex["h2h"] = rows
                ex["h2t"] = ss[0].get("shortSummary") or ""
        lin = []
        for t in (s.get("rosters") or []):
            st = [p for p in (t.get("roster") or []) if p.get("starter")]
            if not st:
                continue
            lin.append({
                "t": ((t.get("team") or {}).get("displayName") or ""),
                "f": t.get("formation") or "",
                "p": [[p.get("jersey") or "",
                       ((p.get("athlete") or {}).get("shortName") or (p.get("athlete") or {}).get("displayName") or ""),
                       ((p.get("position") or {}).get("abbreviation") or "")] for p in st],
            })
        if lin:
            ex["lin"] = lin
        if ex:
            m["ex"] = ex


def build_data():
    B.load_teamstats()
    today = datetime.datetime.now(CAIRO).date()
    leagues = []
    for slug, name in B.ESPN_LEAGUES:
        leagues.append({"slug": slug, "name": name})
    leagues.append({"slug": "egy", "name": "الدوري المصري"})
    lname = {l["slug"]: l["name"] for l in leagues}

    matches = []
    days = [today - datetime.timedelta(days=1), today, today + datetime.timedelta(days=1)]
    for slug, _ in B.ESPN_LEAGUES:
        for d in days:
            if d != today and slug not in MAIN:
                continue
            try:
                for m in B.espn_matches(slug, d):
                    matches.append(match_obj(m, lname.get(slug, slug)))
            except Exception:
                continue
    seen_ids = set()
    try:
        # مباريات مصر إمبارح كمان، عشان نتايجها تتسجل في سجل التوقعات بعد ما اليوم يخلص
        import hashlib as _hl
        yday = today - datetime.timedelta(days=1)
        egy_prev, _ = B.egypt_data(yday)
        for m in egy_prev:
            o = match_obj(m, "الدوري المصري")
            key = "%s|%s|%s" % (o.get("h"), o.get("a"), (o.get("kick") or "")[:10])
            if not o.get("id"):
                o["id"] = "eg-" + _hl.md5(key.encode("utf-8")).hexdigest()[:10]
            if o["id"] not in seen_ids:
                seen_ids.add(o["id"])
                matches.append(o)
    except Exception:
        pass
    try:
        egy, est = B.egypt_data(today)
        import hashlib
        for m in egy:
            o = match_obj(m, "الدوري المصري")
            try:
                fh = ((est.get(str(m["home"]["id"])) or {}).get("form") or "")
                fa = ((est.get(str(m["away"]["id"])) or {}).get("form") or "")
                if fh or fa:
                    o["ex"] = {"fh": list(fh[-5:]), "fa": list(fa[-5:])}
            except Exception:
                pass
            if not o.get("id"):
                # مباريات مصر بتيجي من مصدر من غير id ثابت، فبنعمل id ثابت من الفريقين والتاريخ
                key = "%s|%s|%s" % (o.get("h"), o.get("a"), (o.get("kick") or "")[:10])
                o["id"] = "eg-" + hashlib.md5(key.encode("utf-8")).hexdigest()[:10]
            if o["id"] in seen_ids:
                continue
            seen_ids.add(o["id"])
            matches.append(o)
    except Exception:
        pass

    tables = {}
    for slug, _ in B.ESPN_LEAGUES:
        if slug not in MAIN:
            continue
        try:
            st = B.espn_standings(slug)
            rows = []
            for tid, s in st.items():
                if not s.get("gp"):
                    continue
                rows.append({"id": str(tid), "n": B.ar(s["name"]), "gp": s.get("gp"), "w": s.get("w"), "d": s.get("d"),
                             "l": s.get("l"), "gf": s.get("gf"), "ga": s.get("ga"), "pts": s.get("pts"),
                             "logo": s.get("logo") or ""})
            rows.sort(key=lambda x: (-(x["pts"] or 0), -((x["gf"] or 0) - (x["ga"] or 0))))
            for r in rows:
                r["bi"] = BI.get("%s:%s" % (slug, r["id"]), -1)
            if rows:
                tables[slug] = rows
        except Exception:
            continue

    # حارس البيانات القديمة: مباراة "مباشرة" بدأت من أكتر من ٣ ساعات تعتبر منتهية
    now = datetime.datetime.now(CAIRO)
    for m in matches:
        try:
            k = datetime.datetime.fromisoformat(m["kick"])
            if k.tzinfo is None:
                k = k.replace(tzinfo=CAIRO)
            if m.get("st") == "in" and (now - k).total_seconds() > 3 * 3600:
                m["st"] = "post"
                m["dt"] = "انتهت"
                m["stale_fix"] = True
        except Exception:
            pass

    # جدول مصر لازم يكون جاهز قبل حساب النسب، ومفاتيح الفريقين مختلفة بين المصدرين فبنطابق بالاسم
    try:
        eg = egypt_table()
        if eg:
            tables["egy"] = eg
    except Exception:
        pass

    def _norm(s):
        s = (s or "").replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي").replace("ة", "ه")
        return "".join(ch for ch in s if ch.isalnum() or ch.isspace()).strip()

    # predictions per match
    for m in matches:
        rows = tables.get(m["lg"]) or []
        def row(tid, nm):
            for r in rows:
                if r["id"] == tid:
                    return r
            nn = _norm(nm)
            if nn:
                loose = [r for r in rows if _norm(r.get("n")) and (nn in _norm(r.get("n")) or _norm(r.get("n")) in nn)]
                if len(loose) == 1:
                    return loose[0]
            return None
        hr, ar_ = row(m["hid"], m.get("h")), row(m["aid"], m.get("a"))
        hst = {"gp": hr["gp"], "gf": hr["gf"], "ga": hr["ga"], "pts": hr["pts"]} if hr and hr.get("gp") else None
        ast = {"gp": ar_["gp"], "gf": ar_["gf"], "ga": ar_["ga"], "pts": ar_["pts"]} if ar_ and ar_.get("gp") else None
        avg = 1.35
        if rows:
            g = [r["gf"]/r["gp"] for r in rows if r.get("gp") and r.get("gf") is not None and r["gp"] >= 5]
            if g:
                avg = sum(g)/len(g)
        if not (hst and ast and (hst.get("gp") or 0) >= 5 and (ast.get("gp") or 0) >= 5):
            m["pr"] = {"nodata": True,
                       "why": ["البيانات مش كافية: محتاجين ٥ ماتشات على الأقل لكل فريق في جدول الدوري عشان نحسب نسبة."]}
            continue
        pr = B.predict(hst, ast, None, None, avg)
        pick_name = m["h"] if pr["pick"] == "home" else (m["a"] if pr["pick"] == "away" else "تعادل")
        pick = ("فوز " + pick_name) if pr["pick"] != "draw" else "التعادل"
        m["pr"] = {"hp": round(pr["h"], 3), "dp": round(pr["d"], 3), "ap": round(pr["a"], 3),
                   "pick": pick, "score": "%d-%d" % pr["score"], "conf": round(pr["conf"]*100),
                   "nodata": False,
                   "lh": round(pr["lh"], 2), "la": round(pr["la"], 2),
                   "gh": round((hr["gf"] or 0)/float(hr["gp"]), 2), "gah": round((hr["ga"] or 0)/float(hr["gp"]), 2),
                   "ga": round((ar_["gf"] or 0)/float(ar_["gp"]), 2), "gaa": round((ar_["ga"] or 0)/float(ar_["gp"]), 2),
                   "pos_h": next((i+1 for i, r in enumerate(rows) if r is hr), None),
                   "pos_a": next((i+1 for i, r in enumerate(rows) if r is ar_), None),
                   "pts_h": hr.get("pts"), "pts_a": ar_.get("pts"),
                   "inputs": [
                       ["%s: أهداف مسجلة في الماتش" % m["h"], "%.2f" % ((hr["gf"] or 0)/float(hr["gp"]))],
                       ["%s: أهداف مستقبلة في الماتش" % m["h"], "%.2f" % ((hr["ga"] or 0)/float(hr["gp"]))],
                       ["%s: أهداف مسجلة في الماتش" % m["a"], "%.2f" % ((ar_["gf"] or 0)/float(ar_["gp"]))],
                       ["%s: أهداف مستقبلة في الماتش" % m["a"], "%.2f" % ((ar_["ga"] or 0)/float(ar_["gp"]))],
                       ["متوسط أهداف الدوري", "%.2f" % avg],
                       ["أفضلية الأرض", "المضيف ×١.٣٣ والضيف ×١.١٠"],
                   ],
                   "why": [], "chips": None, "stats": None}
        th = B.TEAM_STATS.get("%s:%s" % (m["lg"], m["hid"])) or {}
        ta = B.TEAM_STATS.get("%s:%s" % (m["lg"], m["aid"])) or {}
        m["pr"]["chips"] = [pr["corners"][0], pr["corners"][1], pr["cards"][0], pr["cards"][1]]
        if th and ta:
            specs = [("مجموع الأهداف", ("gf", "ga"), False), ("الأهداف المسجلة", ("gf",), False),
                     ("الأهداف المستقبلة", ("ga",), False), ("الاستحواذ", ("poss",), True),
                     ("إجمالي التسديدات", ("shots",), False), ("على المرمى", ("sot",), False),
                     ("خارج المرمى", ("soff",), False), ("ركنيات", ("corners",), False),
                     ("بطاقات صفراء", ("cards",), False)]
            out = []
            for label, keys, pct in specs:
                def val(t):
                    vs = [t.get(k) for k in keys if t.get(k) is not None]
                    return sum(float(v) for v in vs) if len(vs) == len(keys) else None
                hv, av = val(th), val(ta)
                if hv is None or av is None:
                    continue
                tot = hv + av
                hw = 50.0 if tot <= 0 else hv/tot*100.0
                f = (lambda x: "%.0f%%" % x) if pct else (lambda x: "%.1f" % x)
                out.append([f(hv), f(av), round(hw, 1), label])
            if out:
                m["pr"]["stats"] = out

    for m in matches:
        m["hbi"] = BI.get("%s:%s" % (m["lg"], m["hid"]), -1)
        m["abi"] = BI.get("%s:%s" % (m["lg"], m["aid"]), -1)

    try:
        attach_extras(matches)
    except Exception as e:
        print("extras skipped:", e)

    record = {"total": 0, "hits": 0, "rate": None, "last": []}
    try:
        import predict as P
        for m in matches:
            if m.get("pr"):
                m["pr"]["why"] = P.reasons(m, tables.get(m.get("lg")) or [], m["pr"])
        record = P.update_log({"matches": matches})
        for e in (record.get("last") or []):
            e["h"] = B.ar(e.get("h") or "")
            e["a"] = B.ar(e.get("a") or "")
        # الماتشات اللي خلصت ومسجلة في السجل: نعرض نفس التوقع اللي اتنشر قبل صافرة البداية
        try:
            hist = P.load_log().get("history") or {}
            for m in matches:
                e = hist.get(str(m.get("id")))
                if not e or not m.get("pr") or m["pr"].get("nodata"):
                    continue
                if e.get("pick"):
                    m["pr"]["pick"] = e["pick"]
                if e.get("hp") is not None and e.get("dp") is not None and e.get("ap") is not None:
                    m["pr"]["hp"], m["pr"]["dp"], m["pr"]["ap"] = e["hp"], e["dp"], e["ap"]
                m["pr"]["logged"] = True
        except Exception as e2:
            print("logged picks skipped:", e2)
    except Exception as e:
        print("reasons/record skipped:", e)

    return {"built": datetime.datetime.now(CAIRO).strftime("%Y-%m-%d %H:%M"),
            "btile": BADGES.get("tile", 24),
            "built_ts": datetime.datetime.now(CAIRO).isoformat(),
            "today": today.isoformat(), "leagues": leagues, "matches": matches,
            "tables": tables, "scorers": __import__("arnames").fix(scorers()), "record": record}

if __name__ == "__main__":
    d = build_data()
    json.dump(d, open("site-data.json", "w", encoding="utf-8"), ensure_ascii=False)
    print("leagues", len(d["leagues"]), "matches", len(d["matches"]), "tables", len(d["tables"]), "scorers", len(d["scorers"]))
