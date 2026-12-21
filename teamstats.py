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
        d = get_json(f"https://site.api.espn.com/apis/site/v2/sports/soccer/{lg}/summary?event={ev_id}")
    except Exception:
        return None
    for t in (d.get("boxscore") or {}).get("teams", []):
        if str((t.get("team") or {}).get("id")) == str(team_id):
            c = stat_val(t, "wonCorners"); y = stat_val(t, "yellowCards"); r = stat_val(t, "redCards")
            if c is None and y is None: return None
            return (c or 0.0, (y or 0.0) + (r or 0.0))
    return None

def team_recent(lg, team_id, n=5):
    try:
        d = get_json(f"https://site.api.espn.com/apis/site/v2/sports/soccer/{lg}/teams/{team_id}/schedule")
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
    cache = load()
    fetched = 0
    now = time.time()
    for slug, _ in B.ESPN_LEAGUES:
        try:
            ms = B.espn_matches(slug, today)
        except Exception:
            continue
        for m in ms:
            for side in ("home", "away"):
                tid = m[side]["id"]; key = f"{slug}:{tid}"
                rec = cache.get(key) or {}
                if rec.get("ts") and now - rec["ts"] < MAX_AGE_H * 3600:
                    continue
                if fetched >= MAX_FETCH:
                    break
                evs = team_recent(slug, tid)
                cs, ys, n = 0.0, 0.0, 0
                for ev in evs:
                    st = match_stats(slug, ev, tid)
                    if st:
                        cs += st[0]; ys += st[1]; n += 1
                    fetched += 1
                    time.sleep(0.12)
                if n:
                    cache[key] = {"corners": round(cs/n, 2), "cards": round(ys/n, 2), "n": n, "ts": now}
    save(cache)
    print(f"team_stats: {len(cache)} teams, fetched {fetched} matches")

if __name__ == "__main__":
    main()
