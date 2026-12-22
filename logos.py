# -*- coding: utf-8 -*-
"""يبني شريط شعارات (sprite) لكل الأندية ويحفظه base64 للصفحة."""
import json, os, io, urllib.request
from PIL import Image
import build as B
import sitelib as S

TILE = 24
RAW = os.path.join(os.path.dirname(os.path.abspath(__file__)), "logos_raw")
os.makedirs(RAW, exist_ok=True)

def fetch(url, key):
    p = os.path.join(RAW, key.replace(":", "_") + ".img")
    if os.path.exists(p) and os.path.getsize(p) > 200:
        return open(p, "rb").read()
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            data = r.read()
        open(p, "wb").write(data)
        return data
    except Exception:
        return None

def tile(data):
    try:
        im = Image.open(io.BytesIO(data)).convert("RGBA")
        im.thumbnail((TILE - 4, TILE - 4), Image.LANCZOS)
        canvas = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
        canvas.paste(im, ((TILE - im.width) // 2, (TILE - im.height) // 2), im)
        return canvas
    except Exception:
        return None

def main():
    urls = {}
    for slug, _ in B.ESPN_LEAGUES:
        if slug not in S.MAIN:
            continue
        try:
            st = B.espn_standings(slug)
        except Exception:
            continue
        for tid, s in st.items():
            if s.get("logo"):
                urls["%s:%s" % (slug, tid)] = s["logo"]
    # مصر من 365Scores
    try:
        j = S.get("https://webws.365scores.com/web/standings/?appTypeId=5&langId=1&timezoneName=Africa%2FCairo&competitions=552&live=false&withSeasons=true")
        for r in (j.get("standings") or [{}])[0].get("rows") or []:
            c = r.get("competitor") or {}
            if c.get("id"):
                urls["egy:%s" % c["id"]] = "https://imagecache.365scores.com/images/competitors/%s/%s.png" % (c.get("imageVersion", 2), c["id"])
    except Exception:
        pass

    tiles, index = [], {}
    for key, url in sorted(urls.items()):
        data = fetch(url, key)
        if not data:
            continue
        t = tile(data)
        if not t:
            continue
        index[key] = len(tiles)
        tiles.append(t)
    if not tiles:
        print("no badges")
        return
    sprite = Image.new("RGBA", (TILE, TILE * len(tiles)), (0, 0, 0, 0))
    for i, t in enumerate(tiles):
        sprite.paste(t, (0, i * TILE), t)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "badges.png")
    q = sprite.convert("P", palette=Image.ADAPTIVE, colors=64)
    q.save(out, optimize=True)
    import base64
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "badges_b64.txt"), "w").write(
        "data:image/png;base64," + base64.b64encode(open(out, "rb").read()).decode())
    json.dump({"tile": TILE, "index": index, "count": len(tiles)},
              open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "badges.json"), "w", encoding="utf-8"),
              ensure_ascii=False)
    print("badges:", len(tiles), "sprite bytes:", os.path.getsize(out))

if __name__ == "__main__":
    main()
