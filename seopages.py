# -*- coding: utf-8 -*-
"""صفحات ثابتة بعناوين URLs حقيقية عشان جوجل يقدر يفهرسها (مش hash routes)."""
import html


def esc(x):
    return html.escape(str(x or ""), quote=False)


def _fmt(iso):
    try:
        import datetime
        d = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
        return d.astimezone(datetime.timezone(datetime.timedelta(hours=2))).strftime("%H:%M")
    except Exception:
        return ""


def _num(x):
    try:
        f = float(x)
        return str(int(f)) if f == int(f) else ("%.1f" % f)
    except Exception:
        return str(x)


def match_line(m):
    st = m.get("st")
    if st == "post" and m.get("hs") is not None and m.get("as") is not None:
        mid = " %s-%s " % (_num(m["hs"]), _num(m["as"]))
    elif st == "in" and m.get("hs") is not None and m.get("as") is not None:
        mid = " (مباشر %s-%s) " % (_num(m["hs"]), _num(m["as"]))
    else:
        mid = " × "
    return "<li>%s: %s%s%s — %s</li>" % (
        esc(m.get("lgn")), esc(m.get("h")), mid, esc(m.get("a")), _fmt(m.get("kick")) or "—")


def pages(data, news):
    out = []
    ms = data.get("matches") or []
    leagues = data.get("leagues") or []

    # الرئيسية
    today = data.get("today") or ""
    tod = [m for m in ms if (m.get("kick") or "")[:10] == today]
    prev = sorted([m for m in ms if (m.get("kick") or "")[:10] < today], key=lambda m: m.get("kick") or "", reverse=True)
    nxt = sorted([m for m in ms if (m.get("kick") or "")[:10] > today], key=lambda m: m.get("kick") or "")
    body = ["<h2>مباريات اليوم</h2>"]
    if tod:
        body.append("<ul>")
        body += [match_line(m) for m in tod]
        body.append("</ul>")
    else:
        body.append("<p>مفيش مباريات النهاردة في الدوريات المتابَعة. أقرب المباريات تحت.</p>")
    if nxt:
        body.append("<h2>مباريات قادمة</h2><ul>")
        body += [match_line(m) for m in nxt]
        body.append("</ul>")
    if prev:
        body.append('<h2>نتائج سابقة</h2><ul>')
        body += [match_line(m) for m in prev]
        body.append('</ul><p><a href="/archive/">أرشيف كل النتائج</a></p>')
    body.append("<h2>الدوريات</h2><ul>")
    body += ['<li><a href="/league/%s/">%s</a></li>' % (esc(l["slug"]), esc(l["name"])) for l in leagues]
    body.append("</ul>")
    out.append(("/", "", {
        "title": "مباريات اليوم بالعربي · نتائج وجداول وتوقعات | كورقليف",
        "desc": "مباريات اليوم في الدوريات الكبرى بالعربي، نتائج مباشرة، جداول الترتيب، وتوقعات تحليلية لكل مباراة بتوقيت القاهرة.",
        "path": "/", "h1": "مباريات اليوم ونتائج الكورة", "body": "".join(body)}))

    # التوقعات
    prs = sorted([m for m in ms if m.get("pr")], key=lambda m: -(m["pr"].get("conf") or 0))
    body = ['<ul>']
    body += ['<li>%s × %s — توقع %s بنتيجة %s، ونسبة الاحتمال: فوز %s %s%% / تعادل %s%% / فوز %s %s%%</li>' % (
        esc(m.get("h")), esc(m.get("a")), esc(m["pr"].get("pick")), esc(m["pr"].get("score")),
        esc(m.get("h")), round((m["pr"].get("hp") or 0) * 100), round((m["pr"].get("dp") or 0) * 100),
        esc(m.get("a")), round((m["pr"].get("ap") or 0) * 100))
        for m in prs if not m["pr"].get("nodata")]
    body.append("</ul><p>التوقعات تحليلية مبنية على نتائج الفريقين وإحصاءاتهما، مش ضمان، ومفيش أي نصيحة مالية أو مراهنات.</p>")
    out.append(("/predictions/", "/predictions", {
        "title": "توقعات مباريات اليوم · نتيجة متوقعة وثقة لكل مباراة | كورقليف",
        "desc": "توقع كل مباراة النهاردة: النتيجة المتوقعة، احتمال الفوز والتعادل، ودرجة الثقة، مبني على أرقام الفريقين.",
        "path": "/predictions/", "h1": "توقعات مباريات اليوم", "body": "".join(body)}))

    # الأرشيف — كل ماتش خلص بنتيجته
    fin = sorted([m for m in ms if m.get("st") == "post"], key=lambda m: (m.get("kick") or ""), reverse=True)
    body = ["<h2>نتائج الماتشات اللي خلصت</h2><ul>"]
    body += [match_line(m) for m in fin]
    body.append("</ul><p>النتائج هنا بالنتيجة النهائية لكل ماتش. مباريات النهاردة واللي جاي على <a href=\"/\">الرئيسية</a>، والتوقعات على <a href=\"/predictions/\">صفحة التوقعات</a>.</p>")
    out.append(("/archive/", "/archive", {
        "title": "أرشيف نتائج مباريات الكورة · كل ماتش خلص بنتيجته | كورقليف",
        "desc": "أرشيف نتائج مباريات الكورة بالعربي: كل ماتش خلص بنتيجته النهائية، في الدوريات الكبرى والعربية، مرتب بالأحدث.",
        "path": "/archive/", "h1": "أرشيف النتائج", "body": "".join(body)}))
    for l in leagues:
        lf = [m for m in fin if m.get("lg") == l["slug"]]
        if not lf:
            continue
        b = ["<h2>نتائج %s</h2><ul>" % esc(l["name"])]
        b += [match_line(m) for m in lf]
        b.append("</ul><p><a href=\"/archive/\">كل الأرشيف</a> · <a href=\"/league/%s/\">جدول %s</a></p>" % (esc(l["slug"]), esc(l["name"])))
        out.append(("/archive/%s/" % l["slug"], "/archive/" + l["slug"], {
            "title": "أرشيف نتائج %s · كل ماتش خلص | كورقليف" % esc(l["name"]),
            "desc": "نتائج مباريات %s اللي خلصت، بالأهداف والنتيجة النهائية، مرتبة بالأحدث." % esc(l["name"]),
            "path": "/archive/%s/" % l["slug"], "h1": "أرشيف نتائج " + esc(l["name"]), "body": "".join(b)}))

    # الأخبار
    body = ["<ul>"]
    body += ["<li><b>%s</b> — %s <span>(%s)</span></li>" % (esc(n.get("t")), esc(n.get("b")), esc(n.get("s"))) for n in (news or [])[:15]]
    body.append("</ul>")
    out.append(("/news/", "/news", {
        "title": "أخبار الكورة النهاردة بالعربي | كورقليف",
        "desc": "أخبار الكورة المصرية والعالمية النهاردة، مكتوبة بالعربي ومصدرها مذكور مع كل خبر.",
        "path": "/news/", "h1": "أخبار الكورة", "body": "".join(body)}))

    # الدوريات
    body = ["<ul>"]
    body += ['<li><a href="/league/%s/">%s</a> — جدول الترتيب والهدافين ومباريات اليوم</li>' % (esc(l["slug"]), esc(l["name"])) for l in leagues]
    body.append("</ul>")
    out.append(("/leagues/", "/leagues", {
        "title": "الدوريات والبطولات · جداول الترتيب والهدافين | كورقليف",
        "desc": "كل الدوريات الكبرى في مكان واحد: جدول الترتيب، الهدافين، مباريات اليوم ونتائج الأمس.",
        "path": "/leagues/", "h1": "الدوريات والبطولات", "body": "".join(body)}))

    # صفحة لكل دوري
    for l in leagues:
        slug, name = l["slug"], l["name"]
        rows = (data.get("tables") or {}).get(slug) or []
        body = ["<h2>جدول ترتيب %s</h2>" % esc(name)]
        if rows:
            body.append("<table><tr><th>#</th><th>الفريق</th><th>لعب</th><th>فوز</th><th>تعادل</th><th>خسارة</th><th>له</th><th>عليه</th><th>نقاط</th></tr>")
            for i, r in enumerate(rows):
                body.append("<tr><td>%d</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
                    i + 1, esc(r.get("n")), r.get("gp") or 0, r.get("w") or 0, r.get("d") or 0,
                    r.get("l") or 0, r.get("gf") or 0, r.get("ga") or 0, r.get("pts") or 0))
            body.append("</table>")
        sc = (data.get("scorers") or {}).get(slug) or []
        if sc:
            body.append("<h2>الهدافون</h2><ul>")
            body += ["<li>%s — %s هدف</li>" % (esc(x.get("n")), x.get("g")) for x in sc[:10]]
            body.append("</ul>")
        lg_ms = [m for m in ms if m.get("lg") == slug]
        _t = data.get("today") or ""
        ltod = [m for m in lg_ms if (m.get("kick") or "")[:10] == _t]
        lprev = sorted([m for m in lg_ms if (m.get("kick") or "")[:10] < _t], key=lambda m: m.get("kick") or "", reverse=True)
        lnxt = sorted([m for m in lg_ms if (m.get("kick") or "")[:10] > _t], key=lambda m: m.get("kick") or "")
        if ltod:
            body.append("<h2>مباريات اليوم في %s</h2><ul>" % esc(name))
            body += [match_line(m) for m in ltod]
            body.append("</ul>")
        if lnxt:
            body.append("<h2>مباريات قادمة في %s</h2><ul>" % esc(name))
            body += [match_line(m) for m in lnxt]
            body.append("</ul>")
        if lprev:
            body.append("<h2>نتائج سابقة في %s</h2><ul>" % esc(name))
            body += [match_line(m) for m in lprev]
            body.append('</ul><p><a href="/archive/%s/">أرشيف نتائج %s</a></p>' % (esc(slug), esc(name)))
        out.append(("/league/%s/" % slug, "/league/" + slug, {
            "title": "جدول ترتيب %s والهدافين ومباريات اليوم | كورقليف" % name,
            "desc": "جدول ترتيب %s محدث، قائمة الهدافين، ومباريات اليوم ونتائجها بالعربي." % name,
            "path": "/league/%s/" % slug, "h1": (name if name.startswith("الدوري") or name.startswith("كأس") or name.startswith("دوري") else "دوري " + name), "body": "".join(body)}))
    # صفحة لكل مباراة النهاردة
    for m in ms:
        mid = m.get("id")
        if not mid:
            continue
        pr = m.get("pr") or {}
        h, a = m.get("h"), m.get("a")
        score = ("%s - %s" % (m.get("hs"), m.get("as"))) if (m.get("st") == "post" and m.get("hs") is not None) else ""
        title = "%s × %s: %s" % (h, a, ("النتيجة %s" % score) if score else (("توقع %s" % pr.get("pick")) if pr else "موعد المباراة"))
        body = ["<h2>%s × %s</h2>" % (esc(h), esc(a))]
        body.append("<p>%s · %s%s</p>" % (esc(m.get("lgn")), _fmt(m.get("kick")), (" · انتهت " + score) if score else ""))
        if pr and not pr.get("nodata"):
            prob = int(round(max(pr.get("hp") or 0, pr.get("dp") or 0, pr.get("ap") or 0) * 100 + 1e-9))
            body.append("<h3>التوقع</h3><ul><li>%s</li><li>النتيجة المتوقعة: %s</li><li>الاحتمال: %s%%</li></ul>" % (
                esc(pr.get("pick")), esc(pr.get("score")), prob))
            trow = [("فوز " + str(h), "%d%%" % round((pr.get("hp") or 0) * 100)),
                    ("تعادل", "%d%%" % round((pr.get("dp") or 0) * 100)),
                    ("فوز " + str(a), "%d%%" % round((pr.get("ap") or 0) * 100)),
                    ("النتيجة الأكثر احتمالًا", str(pr.get("score")))]
            trow += [(str(x[0]), str(x[1])) for x in (pr.get("inputs") or [])]
            body.append("<h3>إحصائيات التوقع</h3><table><thead><tr><th>البند</th><th>القيمة</th></tr></thead><tbody>%s</tbody></table>"
                        % "".join("<tr><td>%s</td><td>%s</td></tr>" % (esc(k), esc(v)) for k, v in trow))
            body.append("<p>النسبة محسوبة من أرقام الموسم وأفضلية الأرض على توزيع بواسون، وهي تقدير محسوب مش ضمان.</p>")
            for w in (pr.get("why") or [])[:3]:
                body.append("<p>%s</p>" % esc(w))
            body.append("<p>التوقعات تحليلية مش ضمان، ومفيش أي نصيحة مالية أو مراهنات.</p>")
        body.append('<p><a href="/league/%s/">جدول ترتيب %s</a></p>' % (esc(m.get("lg")), esc(m.get("lgn"))))
        out.append(("/match/%s/" % mid, "/match/" + str(mid), {
            "title": "%s | كورقليف" % title,
            "desc": "%s × %s في %s: الموعد، النتيجة، والتوقع التحليلي بالعربي." % (h, a, m.get("lgn")),
            "path": "/match/%s/" % mid, "h1": "%s × %s" % (h, a), "body": "".join(body)}))

    return out


def sitemap(data, paths, base="https://tips.zmenu.us.ci"):
    import datetime
    today = datetime.date.today().isoformat()
    items = "".join(
        "<url><loc>%s%s</loc><lastmod>%s</lastmod><changefreq>daily</changefreq><priority>%s</priority></url>"
        % (base, p, today, "1.0" if p == "/" else "0.8") for p in paths)
    return ('<?xml version="1.0" encoding="UTF-8"?>'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">%s</urlset>' % items)


ROBOTS = "User-agent: *\nAllow: /\n\nSitemap: https://tips.zmenu.us.ci/sitemap.xml\n"
