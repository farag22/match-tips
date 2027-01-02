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


    # صفحات مطلوبة للمعلنين: الخصوصية، عن الموقع، تنبيه التوقعات
    out.append(("/privacy/", "/privacy", {
        "title": "سياسة الخصوصية | كورقليف",
        "desc": "سياسة الخصوصية في موقع كورقليف: إيه البيانات اللي بنجمعها، الكوكيز، وإعلانات الطرف الثالث.",
        "path": "/privacy/", "h1": "سياسة الخصوصية",
        "body": "<p>الموقع ده صفحة كورة عربية بتعرض مباريات اليوم والنتايج والجداول والتوقعات التحليلية. بنحترم خصوصيتك وبنقولك هنا بالظبط إيه اللي بيحصل.</p>"
                "<h2>البيانات اللي بنجمعها</h2><ul><li>مفيش تسجيل ومفيش حساب ومفيش كلمة سر. مش بنطلب منك اسمك ولا ايميلك ولا رقمك.</li>"
                "<li>بيانات مجهولة عن الزيارة (الصفحة، الوقت، نوع الجهاز، البلد) بتتسجل عند مزود الاستضافة ومزود الإعلانات.</li>"
                "<li>لو راسلتنا، بنحتفظ بالرسالة وبالميل اللي كتبت منه عشان نرد.</li></ul>"
                "<h2>الكوكيز</h2><p>الموقع بيستخدم كوكيز ضرورية لتشغيل الصفحة، ومزود الإعلانات بيستخدم كوكيز لتخصيص الإعلانات وقياس الأداء. تقدر تمنع الكوكيز من إعدادات المتصفح، والصفحة هتفضل شغالة.</p>"
                "<h2>إعلانات الطرف الثالث</h2><p>الإعلانات بتتقدم من شبكة Adsterra. الشبكة هي المسؤولة عن الكوكيز وبيانات القياس الخاصة بها، وبنطلب منها استبعاد إعلانات المواعدة والمقامرة والمحتوى للبالغين من وحداتنا.</p>"
                "<h2>روابط خارجية</h2><p>في مصادر بنذكرها بالاسم (ESPN و365Scores وغيرها). لما تخرج من الموقع، سياسة خصوصية الموقع التاني هي اللي بتنطبق.</p>"
                "<h2>تواصل</h2><p>لأي سؤال عن الخصوصية أو طلب حذف رسالة راسلنا على بريد الموقع المسجل عند مزود الاستضافة.</p>"
                "<p>آخر تحديث للصفحة: يناير 2027.</p>"}))
    out.append(("/about/", "/about", {
        "title": "عن الموقع | كورقليف",
        "desc": "كورقليف: مباريات اليوم ونتايج وجداول الدوريات الكبرى بالعربي، مع توقعات تحليلية مبنية على أرقام حقيقية.",
        "path": "/about/", "h1": "عن الموقع",
        "body": "<p>كورقليف صفحة كورة عربية واحدة الهدف منها إنك تلاقي بسرعة: مباريات اليوم بتوقيت القاهرة، النتايج، جداول الدوريات، الهدافين، وأرشيف لكل ماتش خلص بنتيجته.</p>"
                "<h2>التوقعات عندنا</h2><p>لكل ماتش بنحسب نسبة احتمال للفوز والتعادل والخسارة، من أرقام حقيقية: أهداف كل فريق مسجلة ومستقبلة في الموسم، متوسط أهداف الدوري، وأفضلية الأرض. لو البيانات مش كافية، بنكتب «البيانات مش كافية» ومش بنحط رقم.</p>"
                "<h2>السجل</h2><p>كل توقع بيتسجل بنتيجته الحقيقية بعد صافرة النهاية: صح أو غلط، وبنعرض نسبة الإصابة الحقيقية ومتوسط خطأ الاحتمال. مفيش نتيجة بنحطها من عندنا، ومفيش توقع بيتضاف بعد ما الماتش يبدأ.</p>"
                "<h2>المصادر</h2><p>البيانات من ESPN و365Scores (مصادر مجانية)، والأخبار من مواقع عربية بنذكر اسمها. الأخطاء واردة في النقل، وبنصححها لما نلاقيها.</p>"
                "<h2>الإعلانات</h2><p>الموقع بيتموّل من إعلانات عرض. مفيش محتوى مدفوع من أندية أو وكلاء مراهنات، ومفيش نصايح مالية.</p>"}))
    out.append(("/disclaimer/", "/disclaimer", {
        "title": "تنبيه: التوقعات مش ضمان | كورقليف",
        "desc": "التوقعات على كورقليف تحليلية مش ضمان، ومفيش أي نصيحة مالية أو مراهنات.",
        "path": "/disclaimer/", "h1": "التوقعات مش ضمان",
        "body": "<p>كل الأرقام اللي بنعرضها تقديرات محسوبة من بيانات الموسم، مش نبوءة. كورة بتتلعب على الملعب، وأي ماتش ممكن تخلص عكس كل التوقعات.</p>"
                "<h2>اللي بنضمنه واللي مش بنضمنه</h2><ul><li>بنضمن إن الأرقام دي محسوبة بطريقة موثقة ومكتوبة على الصفحة، وإن السجل بيتسجل بنتايج حقيقية زي ما هي.</li>"
                "<li>مش بنضمن أي نتيجة، ومفيش نسبة إصابة مضمونة.</li></ul>"
                "<h2>مفيش نصيحة مالية</h2><p>الموقع مش بيقدم نصايح مالية أو مراهنات، ومش بيدعي لأي شكل من أشكال المقامرة. لو بتلعب أو بتراهن، ده قرارك ومسؤوليتك، والقوانين بتختلف من بلد لبلد.</p>"
                "<h2>الأعمار</h2><p>المحتوى مش موجّه لمن هم تحت ١٨ سنة بخصوص أي نشاط مالي.</p>"}))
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
