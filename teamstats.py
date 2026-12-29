#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""يبني/يحدّث team_stats.json: متوسط الركنيات والكروت لكل فريق من آخر ٥ مباريات (ESPN)."""
import json, os, sys, time, datetime, urllib.request

UA = "Mozilla/5.0 (compatible; MatchTips/1.0)"
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "team_stats.json")
MAX_FETCH = 140
MAX_AGE_H = 12

def get_json(url, timeout=20, tries=2):
    err = None
    for _ in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:
            err = e
    raise err

def load():
    try:
        with open(CACHE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}

def save(d):
    with open(CACHE, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)

def stat_val(t, name):
    for s in t.get("statistics", []):
        if s.get("name") == name:
            try: return float(s.get("displayValue"))
            except Exception: return None
    return None

def match_stats(lg, ev_id, team_id):
    try:
        d = get_json(f"https://site.web.api.espn.com/apis/site/v2/sports/soccer/{lg}/summary?event={ev_id}")
    except Exception:
        return None
    gf = ga = None
    try:
        comp = (d.get("header") or {}).get("competitions", [{}])[0]
        for c in comp.get("competitors", []):
            sc = c.get("score")
            if sc is None: continue
            if str((c.get("team") or {}).get("id")) == str(team_id): gf = float(sc)
            else: ga = float(sc)
    except Exception:
        pass
    m = {"gf": gf, "ga": ga}
    for t in (d.get("boxscore") or {}).get("teams", []):
        if str((t.get("team") or {}).get("id")) == str(team_id):
            c = stat_val(t, "wonCorners"); y = stat_val(t, "yellowCards"); r = stat_val(t, "redCards")
            poss = stat_val(t, "possessionPct"); shots = stat_val(t, "totalShots")
            sot = stat_val(t, "shotsOnTarget"); blocked = stat_val(t, "blockedShots")
            m["corners"] = c
            if y is not None or r is not None:
                m["cards"] = (y or 0.0) + (r or 0.0)
            m["poss"] = poss; m["shots"] = shots; m["sot"] = sot
            if shots is not None and sot is not None:
                m["soff"] = max(0.0, shots - sot - (blocked or 0.0))
            break
    if all(v is None for k, v in m.items() if k not in ("gf", "ga")):
        return None
    return m

def team_recent(lg, team_id, n=5):
    try:
        d = get_json(f"https://site.web.api.espn.com/apis/site/v2/sports/soccer/{lg}/teams/{team_id}/schedule")
    except Exception:
        return []
    evs = []
    for e in d.get("events", []):
        st = ((e.get("competitions") or [{}])[0].get("status") or {}).get("type") or {}
        if st.get("completed"):
            evs.append(e.get("id"))
    return evs[-n:]

def main():
    sys.path.insert(0, HERE)
    import build as B
    today = datetime.datetime.now(B.CAIRO).date()
    days = [today, today + datetime.timedelta(days=1)]
    cache = load()
    fetched = 0
    now = time.time()
    for slug, _ in B.ESPN_LEAGUES:
        ms = []
        for d0 in days:
            try:
                ms += B.espn_matches(slug, d0)
            except Exception:
                pass
        for m in ms:
            for side in ("home", "away"):
                tid = m[side]["id"]; key = f"{slug}:{tid}"
                rec = cache.get(key) or {}
                if rec.get("ts") and now - rec["ts"] < MAX_AGE_H * 3600:
                    continue
                if fetched >= MAX_FETCH:
                    break
                evs = team_recent(slug, tid)
                acc = {}
                n = ng = 0
                form = ""
                for ev in evs:
                    st = match_stats(slug, ev, tid)
                    if st:
                        n += 1
                        for k in ("gf", "ga", "corners", "cards", "poss", "shots", "sot", "soff"):
                            v = st.get(k)
                            if v is not None:
                                acc[k] = acc.get(k, 0.0) + float(v)
                        if st.get("gf") is not None and st.get("ga") is not None:
                            ng += 1
                            form += "W" if st["gf"] > st["ga"] else ("D" if st["gf"] == st["ga"] else "L")
                    fetched += 1
                    time.sleep(0.12)
                if n:
                    rec = {"n": n, "ts": now, "form": form}
                    for k, v in acc.items():
                        rec[k] = round(v/n, 2)
                    cache[key] = rec
    save(cache)
    print(f"team_stats: {len(cache)} teams, fetched {fetched} matches")

if __name__ == "__main__":
    main()
