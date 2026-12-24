"""Read the parts of a rendered news page (any template version: 2, 3, 4).

Used twice: by the migration, to take fields out of the old pages, and by the
verification, to compare an old page with the page built from content/."""
from __future__ import annotations

import json
import re

from .html import canon, parse, slice_inner, slice_outer

_WS = re.compile(r"[ \t\n\r\f]+")


def _txt(n):
    return _WS.sub(" ", n.text_content()).strip(" ") if n else None


def tail_kind(n):
    if n.tag is None or n.tag == "#comment":
        return None
    c = n.classes
    if n.tag == "div" and "mt-14" in c and "flex-wrap" in c:
        return "sources"
    if n.tag == "section" and "mt-16" in c:
        return "related"
    if n.tag == "div" and "relative" in c and "bg-white" in c:
        return "cta"
    if is_topics(n):
        return "topics"
    return None


def is_topics(n):
    return n.tag == "nav" and ("data-hub-nav", None) in [(k, v or None) for k, v in n.attrs]


def slots(src: str) -> dict:
    root = parse(src)
    out = {"parse_errors": root.text}
    html_el = root.find(lambda n: n.tag == "html")
    out["lang"] = html_el.get("lang") if html_el else None
    head = root.find(lambda n: n.tag == "head")
    t = head.find(lambda n: n.tag == "title") if head else None
    out["title"] = t.text_content() if t else None
    metas = {}
    for m in head.find_all(lambda n: n.tag == "meta"):
        k = m.get("property") or m.get("name")
        if k:
            metas.setdefault(k, m.get("content"))
    out["meta"] = metas
    out["canonical"] = None
    out["alternates"] = []
    for ln in head.find_all(lambda n: n.tag == "link"):
        if ln.get("rel") == "canonical":
            out["canonical"] = ln.get("href")
        if ln.get("rel") == "alternate" and ln.get("hreflang"):
            out["alternates"].append((ln.get("hreflang"), ln.get("href")))
    ld = head.find(lambda n: n.tag == "script" and n.get("type") == "application/ld+json")
    try:
        out["ld"] = json.loads(ld.text_content()) if ld else None
    except ValueError:
        out["ld"] = "INVALID"
    ls = root.find(lambda n: n.tag == "nav" and n.get("id") == "lang-switch")
    out["lang_switch"] = [(a.get("href"), _txt(a)) for a in ls.find_all(lambda n: n.tag == "a")] if ls else None

    art = root.find(lambda n: n.tag == "article")
    hdr = art.find(lambda n: n.tag == "header") if art else None
    out["label"] = None
    out["h1"] = None
    out["author"] = None
    out["lead"] = None
    out["cover"] = None
    if hdr:
        badge = hdr.find(lambda n: n.tag == "div" and n.has_class("inline-flex"))
        if badge:
            sp = badge.find(lambda n: n.tag == "span")
            out["label"] = _txt(sp)
        h1 = hdr.find(lambda n: n.tag == "h1")
        out["h1"] = _txt(h1)
        au = hdr.find(lambda n: n.tag == "a" and n.has_class("group/author"))
        if au:
            img = au.find(lambda n: n.tag == "img")
            sp = au.find(lambda n: n.tag == "span")
            out["author"] = {"href": au.get("href"), "img": img.get("src") if img else None,
                             "alt": img.get("alt") if img else None, "name": _txt(sp)}
        lead = hdr.find(lambda n: n.tag == "p" and n.has_class("article-lead"))
        if lead:
            out["lead"] = slice_inner(src, lead)
            out["lead_canon"] = canon(parse(out["lead"]))
        box = hdr.find(lambda n: n.tag == "div" and n.has_class("overflow-hidden"))
        if box:
            img = box.find(lambda n: n.tag == "img")
            if img:
                out["cover"] = {"src": img.get("src"), "alt": img.get("alt")}
    ac = root.find(lambda n: n.tag == "div" and n.has_class("article-content"))
    out["has_content"] = ac is not None
    body, tail = [], []
    if ac:
        seen_tail = False
        for c in ac.children:
            if c.tag == "#comment":
                continue
            if tail_kind(c):
                seen_tail = True
            (tail if seen_tail else body).append(c)
    # recent note: last top-level body element
    els = [c for c in body if c.tag is not None]
    out["recent"] = None
    if els and els[-1].tag == "p" and els[-1].has_class("recent-note"):
        out["recent"] = slice_inner(src, els[-1])
        body = body[:body.index(els[-1])]
    out["body_nodes"] = body
    out["body_html"] = "".join(slice_outer(src, c) if c.tag else c.text for c in body)
    out["tail"] = [tail_kind(c) for c in tail if c.tag is not None]
    out["tail_unknown"] = [f"{c.tag}.{'.'.join(c.classes)}" for c in tail
                           if c.tag is not None and not tail_kind(c)]
    out["sources"] = []
    out["related"] = None
    for c in tail:
        k = tail_kind(c)
        if k == "sources":
            for a in c.find_all(lambda n: n.tag == "a"):
                sp = a.find(lambda n: n.tag == "span")
                out["sources"].append((a.get("href"), _txt(sp)))
        elif k == "related":
            wrap = c.find(lambda n: n.has_class("rel-wrap"))
            h2 = c.find(lambda n: n.tag == "h2")
            items = []
            rail = c.find(lambda n: n.has_class("rel-rail"))
            for a in (rail.elements() if rail else []):
                img = a.find(lambda n: n.tag == "img")
                tm = a.find(lambda n: n.tag == "time")
                tt = a.find(lambda n: n.has_class("rel-title"))
                items.append({"url": a.get("href"), "cover": img.get("src") if img else None,
                              "date": tm.get("datetime") if tm else None,
                              "date_text": _txt(tm), "title": _txt(tt)})
            out["related"] = {"heading": _txt(h2), "date": wrap.get("data-date") if wrap else None,
                              "left": wrap.get("data-left") if wrap else None,
                              "right": wrap.get("data-right") if wrap else None,
                              "items": items}
    # «Темы: … · Разобранные работы · Словарь терминов»: inside the section of
    # related news on Russian pages, after it on English ones
    nav = ac.find(is_topics) if ac else None
    out["topics"] = {"text": _txt(nav), "links": [(a.get("href"), _txt(a)) for a in nav.find_all(lambda n: n.tag == "a")]} \
        if nav else None
    return out
