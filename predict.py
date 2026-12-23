# -*- coding: utf-8 -*-
"""أسباب التوقع بالعربي + سجل التوقعات الحقيقي."""
import json, os

LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "predictions_log.json")


def _fmt1(x):
    return ("%.1f" % x).replace(".0", "")


def reasons(m, rows, pr):
    """سطرين بالعربي من أرقام حقيقية: الترتيب والنقاط، والأهداف، والمواجهات لو متاحة."""
    out = []
    by = {r["id"]: r for r in (rows or [])}
    hr, ar = by.get(m.get("hid")), by.get(m.get("aid"))
    pick = pr.get("pick") or ""

    # ١) الترتيب والفارق
    if hr and ar and hr.get("gp") and ar.get("gp"):
        i = sorted([r.get("pts") or 0 for r in rows], reverse=True)
        ph = i.index(hr.get("pts") or 0) + 1 if (hr.get("pts") or 0) in i else None
        pa = i.index(ar.get("pts") or 0) + 1 if (ar.get("pts") or 0) in i else None
        gap = (hr.get("pts") or 0) - (ar.get("pts") or 0)
        if ph and pa:
            out.append("%s في المركز %d و%s في المركز %d، والفارق بينهم %d نقطة."
                       % (m["h"], ph, m["a"], pa, abs(gap)))
        else:
            out.append("%s عنده %d نقطة و%s عنده %d نقطة."
                       % (m["h"], hr.get("pts") or 0, m["a"], ar.get("pts") or 0))

    # ٢) الأهداف لكل مباراة
    if hr and ar and hr.get("gp") and ar.get("gp"):
        hgf = (hr.get("gf") or 0) / float(hr["gp"])
        hga = (hr.get("ga") or 0) / float(hr["gp"])
        agf = (ar.get("gf") or 0) / float(ar["gp"])
        aga = (ar.get("ga") or 0) / float(ar["gp"])
        out.append("%s بيسجل %s ويستقبل %s في الماتش، و%s بيسجل %s ويستقبل %s."
                   % (m["h"], _fmt1(hgf), _fmt1(hga), m["a"], _fmt1(agf), _fmt1(aga)))

    # ٣) المواجهات المباشرة لو موجودة
    ex = m.get("ex") or {}
    h2h = ex.get("h2h") or []
    if h2h:
        hw = sum(1 for r in h2h if r[2] is not None and r[3] is not None and int(r[2]) > int(r[3]))
        aw = sum(1 for r in h2h if r[2] is not None and r[3] is not None and int(r[3]) > int(r[2]))
        out.append("في آخر %d مواجهة: %s كسب %d و%s كسب %d." % (len(h2h), m["h"], hw, m["a"], aw))

    # ٤) سطر يوضح الأساس
    if pick:
        try:
            pp = int(round(max(pr.get("hp") or 0, pr.get("dp") or 0, pr.get("ap") or 0) * 100 + 1e-9))
        except Exception:
            pp = pr.get("conf") or 0
        out.append("على الأساس ده التوقع %s، واحتماله %d%%." % (pick, pp))
    return out[:3]


def load_log():
    try:
        d = json.load(open(LOG, encoding="utf-8"))
        d.setdefault("pending", {})
        d.setdefault("history", {})
        return d
    except Exception:
        return {"pending": {}, "history": {}}


def _which(m, pick):
    if pick.startswith("فوز "):
        return "home" if (m.get("h") or "") in pick else "away"
    return "draw"


def update_log(data):
    log = load_log()
    pending, history = log["pending"], log["history"]
    now = {m.get("id"): m for m in (data.get("matches") or [])}

    for m in data.get("matches") or []:
        pr = m.get("pr") or {}
        mid = m.get("id")
        if not pr or not mid or mid in history or mid in pending:
            continue
        if pr.get("nodata"):
            continue
        if m.get("st") not in ("pre", "in"):
            continue
        pending[mid] = {
            "d": (m.get("kick") or "")[:10], "lg": m.get("lgn") or "",
            "h": m.get("h"), "a": m.get("a"),
            "pick": pr.get("pick") or "", "pred": pr.get("score") or "",
            "hp": pr.get("hp"), "dp": pr.get("dp"), "ap": pr.get("ap"),
        }

    for mid in list(pending.keys()):
        m = now.get(mid)
        if not m or m.get("st") != "post" or m.get("hs") is None or m.get("as") is None:
            continue
        e = pending.pop(mid)
        hs, as_ = int(m["hs"]), int(m["as"])
        actual = "home" if hs > as_ else ("away" if as_ > hs else "draw")
        e.update({"hs": hs, "as": as_, "hit": _which(m, e.get("pick") or "") == actual})
        history[mid] = e

    try:
        json.dump({"pending": pending, "history": history}, open(LOG, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=1)
    except Exception:
        pass

    items = sorted(history.values(), key=lambda x: (x.get("d") or "", x.get("h") or ""))
    total = len(items)
    hits = sum(1 for x in items if x.get("hit"))
    # Brier score (multi-class): متوسط مربع الفرق بين النسبة والنتيجة الفعلية. أقل = أدق.
    brier = None
    prob_items = [x for x in items if x.get("hp") is not None and x.get("dp") is not None and x.get("ap") is not None]
    if prob_items:
        acc = 0.0
        for x in prob_items:
            hs, as_ = int(x.get("hs") or 0), int(x.get("as") or 0)
            oh = 1.0 if hs > as_ else 0.0
            od = 1.0 if hs == as_ else 0.0
            oa = 1.0 if as_ > hs else 0.0
            acc += (float(x["hp"]) - oh) ** 2 + (float(x["dp"]) - od) ** 2 + (float(x["ap"]) - oa) ** 2
        brier = round(acc / len(prob_items), 3)
    return {
        "total": total, "hits": hits,
        "rate": (round(hits * 100.0 / total) if total else None),
        "brier": brier, "prob_n": len(prob_items),
        "pending": len(pending),
        "unlogged": sum(1 for m in (data.get("matches") or [])
                        if m.get("st") == "post"
                        and m.get("id") not in history and m.get("id") not in pending),
        "last": list(reversed(items))[:10],
    }
