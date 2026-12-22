# -*- coding: utf-8 -*-
"""يبني شريط شعارات (sprite) لكل الأندية ويحفظه base64 للصفحة."""
import json, os, io, urllib.request
from PIL import Image
import build as B
import sitelib as S

TILE = 24
WIKI = {
 "بيراميدز": "Pyramids_FC", "الأهلي": "Al_Ahly_SC", "الزمالك": "Zamalek_SC",
 "سيراميكا كليوباترا": "Ceramica_Cleopatra_FC", "الاتحاد السكندري": "Al_Ittihad_Alexandria_SC",
 "زد": "ZED_FC", "مودرن سبورت": "Modern_Sport_FC", "المقاولون العرب": "Al_Mokawloon_Al_Arab_SC",
 "البنك الأهلي": "National_Bank_of_Egypt_SC", "القناة": "El_Qanah_SC", "غزل المحلة": "Ghazl_El_Mahalla_SC",
 "وادي دجلة": "Wadi_Degla_SC", "أبوقير للأسمدة": "Abo_Qir_Semad_SC", "بترول أسيوط": "Petrol_Asyut_SC",
 "إنبي": "ENPPI_SC", "طلائع الجيش": "Tala'ea_El_Gaish_SC", "المصري": "Al_Masry_SC",
 "الإسماعيلي": "Ismaily_SC", "الجونة": "El_Gouna_FC", "سموحة": "Smouha_SC",
 "بلدية المحلة": "Baladiyat_El_Mahalla_SC", "بتروجت": "Petrojet_SC",
}

# شعارات أندية الدوري المصري من صفحات الأندية نفسها على ويكيبيديا (المصدر العام لا يوفرها)
EXTRA = {
 "8312": "https://upload.wikimedia.org/wikipedia/en/7/71/Al-Ittihad_Alexandria_Club_logo.png",
 "12252": "https://upload.wikimedia.org/wikipedia/en/thumb/f/f6/El_Qanah_FC_logo.svg/330px-El_Qanah_FC_logo.svg.png",
 "8310": "https://upload.wikimedia.org/wikipedia/en/2/27/Al_Mokawloon_Al_Arab_SC_logo.png",
 "50527": "https://upload.wikimedia.org/wikipedia/en/d/da/National_Bank_of_Egypt_SC_logo.png",
 "8309": "https://upload.wikimedia.org/wikipedia/en/3/3f/Smouha_SC_logo.png",
 "8610": "https://upload.wikimedia.org/wikipedia/en/b/b0/Ghazl_El_Mahalla_SC_new_logo.png",
 "8311": "https://upload.wikimedia.org/wikipedia/en/0/08/Wadi_Degla_Logo.png",
 "8306": "https://upload.wikimedia.org/wikipedia/en/5/56/Tala%27ea_El_Gaish_Logo_2017.png",
 "12254": "https://upload.wikimedia.org/wikipedia/ar/1/17/Asyut.png",
}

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

def readable(t):
    """شعار رفيع أو أبيض بيختفي على الأخضر الغامق — نحطه على قرص فاتح هادي."""
    from PIL import ImageDraw
    px = list(t.convert("RGBA").getdata())
    vis = [p for p in px if p[3] > 40]
    cov = len(vis) / float(len(px))
    lum = (sum(0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2] for p in vis) / len(vis)) if vis else 0
    if cov >= 0.20 and lum <= 205:
        return t
    disc = Image.new("RGBA", (TILE, TILE), (0, 0, 0, 0))
    d = ImageDraw.Draw(disc)
    d.ellipse((0, 0, TILE - 1, TILE - 1), fill=(243, 245, 240, 235))
    disc.alpha_composite(t)
    return disc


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
    # مصر من 365Scores — نجيب نسخة الصورة الصح لكل نادي
    try:
        j = S.get("https://webws.365scores.com/web/standings/?appTypeId=5&langId=1&timezoneName=Africa%2FCairo&competitions=552&live=false&withSeasons=true")
        ids = [((r.get("competitor") or {}).get("id")) for r in (j.get("standings") or [{}])[0].get("rows") or []]
        ids = [i for i in ids if i]
        meta_path = os.path.join(RAW, "meta.json")
        meta = {}
        if os.path.exists(meta_path):
            try:
                meta = json.load(open(meta_path, encoding="utf-8"))
            except Exception:
                meta = {}
        for cid in ids:
            ver = meta.get(str(cid))
            if not ver:
                try:
                    cj = S.get("https://webws.365scores.com/web/competitors/?competitors=%s" % cid)
                    cc = (cj.get("competitors") or [{}])[0]
                    ver = cc.get("imageVersion") or 2
                    meta[str(cid)] = ver
                except Exception:
                    ver = 2
            urls["egy:%s" % cid] = "https://imagecache.365scores.com/images/competitors/%s/%s.png" % (ver, cid)
        for cid, u in EXTRA.items():
            urls["egy:%s" % cid] = u
        json.dump(meta, open(meta_path, "w", encoding="utf-8"))
    except Exception:
        pass

    import hashlib
    blobs = {}
    for key, url in sorted(urls.items()):
        data = fetch(url, key)
        if data:
            blobs[key] = data
    counts = {}
    for k, b in blobs.items():
        if not k.startswith("egy:"):
            continue
        counts[hashlib.md5(b).hexdigest()] = counts.get(hashlib.md5(b).hexdigest(), 0) + 1
    tiles, index = [], {}
    for key, data in blobs.items():
        if key.startswith("egy:") and counts.get(hashlib.md5(data).hexdigest(), 0) > 1:
            continue  # صورة مكررة = بديل عام من المصدر، نجرب ويكيبيديا بعدين
        t = tile(data)
        if not t:
            continue
        index[key] = len(tiles)
        tiles.append(t)
    # ويكيبيديا للأندية المصرية اللي ملهاش شعار حقيقي في المصدر
    try:
        eg = S.egypt_table()
        have = set(k.split(":")[1] for k in index if k.startswith("egy:"))
        for r in eg:
            if r["id"] in have:
                continue
            name = r["n"]
            en = WIKI.get(name)
            data = None
            if en:
                data = fetch("https://en.wikipedia.org/api/rest_v1/page/summary/" + en, "wiki_" + r["id"])
            if not data or b"thumbnail" not in data[:4000]:
                data = None
            if not data:
                # بحث ويكيبيديا كبديل
                try:
                    q = S.get("https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch=%s&srlimit=1&format=json" % (name.replace(" ", "%20") + " football club"))
                    title = ((q.get("query") or {}).get("search") or [{}])[0].get("title", "").replace(" ", "_")
                    if title:
                        data = fetch("https://en.wikipedia.org/api/rest_v1/page/summary/" + title, "wiki2_" + r["id"])
                except Exception:
                    data = None
            if data:
                try:
                    j = json.loads(data.decode("utf-8"))
                    u = (j.get("thumbnail") or {}).get("source")
                except Exception:
                    u = None
                if u:
                    data = fetch(u, "wikiimg_" + r["id"])
            if not data:
                continue
            t = tile(data)
            if not t:
                continue
            index["egy:" + r["id"]] = len(tiles)
            tiles.append(t)
    except Exception:
        pass

    if not tiles:
        print("no badges")
        return
    sprite = Image.new("RGBA", (TILE, TILE * len(tiles)), (0, 0, 0, 0))
    for i, t in enumerate(tiles):
        t = readable(t)
        sprite.paste(t, (0, i * TILE), t)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "badges.png")
    q = sprite.convert("P", palette=Image.ADAPTIVE, colors=256, dither=Image.Dither.NONE)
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
