"""Pages kept whole: research reviews, lessons, longreads, section pages.

Such a folder holds index.md (the fields: title, date, cover, language pair,
entries for the lists) and page.html — the finished page, served as it is.
The build copies page.html to index.html; nothing in it is rewritten."""
from __future__ import annotations

import re

from .html import parse

_WS = re.compile(r"[ \t\n\r\f]+")


def head_fields(src: str, site_base: str, url: str) -> dict:
    """Fields of a finished page, read from its <head> and header."""
    root = parse(src)
    out = {}
    h = root.find(lambda n: n.tag == "html")
    if h is not None and h.get("lang"):
        out["lang"] = h.get("lang")
    head = root.find(lambda n: n.tag == "head")
    if head is None:
        return out
    metas = {}
    for m in head.find_all(lambda n: n.tag == "meta"):
        k = m.get("property") or m.get("name")
        if k and k not in metas:
            metas[k] = m.get("content")
    t = head.find(lambda n: n.tag == "title")
    title = metas.get("og:title") or (t.text_content() if t else None)
    if title:
        out["title"] = _WS.sub(" ", title).strip(" ")
    if metas.get("description") or metas.get("og:description"):
        out["description"] = metas.get("og:description") or metas.get("description")
    pt = metas.get("article:published_time")
    if pt:
        out["date"] = pt
    img = metas.get("og:image")
    if img:
        own = site_base + url
        out["cover"] = img[len(own):] if img.startswith(own) and "/" not in img[len(own):] else img
    lang = out.get("lang")
    for ln in head.find_all(lambda n: n.tag == "link"):
        if ln.get("rel") == "alternate" and ln.get("hreflang") and ln.get("hreflang") != lang:
            href = ln.get("href") or ""
            if href.startswith(site_base + "/") and href != site_base + url:
                out["translation"] = href[len(site_base):]
    return out
