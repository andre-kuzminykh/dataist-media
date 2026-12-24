"""News: content fields <-> rendered page (layout theme/layouts/news.html)."""
from __future__ import annotations

import html as _html
import json
import os
import re
import sys

from . import body as bodymod
from . import inline
from .html import canon, esc, parse
from . import newspage
from markupsafe import Markup

# keys of the generator's meta.json, in its order
META_KEYS = ["title", "teaser", "source", "category", "score", "published_at", "recent_note",
             "has_cover", "cover_from_source", "cover_ref"]


# ------------------------------------------------------------- authors ---
def author_of(fm, site):
    a = fm.get("author")
    if a is None:
        a = site.data["default_author"][fm["lang"]]
    if isinstance(a, str):
        a = site.data["authors"][a]
    a = dict(a)
    a.setdefault("alt", a["name"])
    a.setdefault("img", a["avatar"])
    return a


def _author_key(found, site, lang):
    """Name of the preset that matches, or the dict itself."""
    for name, a in site.data["authors"].items():
        full = dict(a)
        full.setdefault("alt", full["name"])
        full.setdefault("img", full["avatar"])
        if full == found:
            return None if name == site.data["default_author"][lang] else name
    return found


# --------------------------------------------------------- page context ---
def context(item, site):
    fm = item.fm
    lang = fm["lang"]
    ui = site.data["ui"][lang]
    page_base = {"site": site.base, "url": item.url, "lang": lang}
    body_html = bodymod.render(item.body, page_base, "news")
    if fm.get("recent_note"):
        c = dict(bodymod.NEWS["inline"], link_attrs=bodymod.NEWS["recent_link"])
        body_html += f'\n<p class="recent-note">{inline.render(fm["recent_note"], c)}</p>'
    cover = fm.get("cover", "cover.jpg")
    cover_url = cover if re.match(r"^https?://", cover) else (
        site.base + cover if cover.startswith("/") else site.base + item.url + cover)
    pair = fm.get("translation")
    pair_ru = pair_en = None
    if pair:
        pair_ru, pair_en = (item.abs_url, site.base + pair) if lang == "ru" else (site.base + pair, item.abs_url)
    published_at = fm["published_at"]
    related = []
    for r in fm.get("related") or []:
        if isinstance(r, dict):
            related.append(r)
            continue
        tgt = site.by_url(r)
        if tgt is None:
            # the material was removed: the rail simply has one card less
            print(f"warning: content/{item.rel}/index.md: related {r} not found", file=sys.stderr)
            continue
        related.append({"url": tgt.abs_url, "cover": news_cover_url(tgt, site),
                        "date": news_date(tgt), "title": tgt.fm["title"]})
    sources = []
    for s in fm.get("sources") or ([fm["source"]] if fm.get("source") else []):
        if isinstance(s, str):
            s = {"url": s}
        sources.append({"url": s["url"], "label": s.get("label", ui["source"])})
    page = {
        "lang": lang,
        "title": fm["title"],
        "description": fm.get("description", fm["teaser"]),
        "lead_html": Markup(fm["lead_html"] if "lead_html" in fm else esc(fm["teaser"], quote=False)),
        "abs_url": item.abs_url,
        "cover_url": cover_url,
        "published_at": published_at,
        "date": news_date(item),
        "author": author_of(fm, site),
        "pair_ru": pair_ru, "pair_en": pair_en,
        "pair_url": pair or ui["other_home"],
        "sources": sources,
        "related": related,
        "topics": topics_of(fm, ui, site),
        "robots": fm.get("robots"),
    }
    return {"page": page, "ui": ui, "nav": site.data["nav"][lang], "body_html": Markup(body_html)}


def topics_of(fm, ui, site):
    """The line under the text: topics and two links; None when there is none."""
    if "topics" not in fm:
        return None
    return {"topics": [{"url": f"{site.base}/topic/{t}", "label": ui["topics"][t]} for t in fm["topics"] or []],
            "links": [{"url": site.base + p, "label": l} for p, l in ui["reference"]]}


def news_date(item):
    return item.fm.get("date") or item.fm["published_at"][:10]


def news_cover_url(item, site):
    cover = item.fm.get("cover", "cover.jpg")
    if re.match(r"^https?://", cover):
        return cover
    return site.base + cover if cover.startswith("/") else item.abs_url + cover


def meta_json(item):
    """The generator's meta.json, written next to the page."""
    fm = item.fm
    if "category" not in fm:
        return None
    m = {}
    over = fm.get("meta") or {}
    for k in META_KEYS:
        if k in over:
            m[k] = over[k]
        elif k == "published_at":
            m[k] = fm.get("listed_at", fm["published_at"])
        elif k == "source":
            if "source" in fm:
                m[k] = fm["source"]
        elif k in fm:
            m[k] = fm[k]
    for k, v in over.items():
        m.setdefault(k, v)
    return m


def render(item, site):
    tpl = site.template("layouts/news.html")
    return tpl.render(**context(item, site))


# ------------------------------------------------------------ migration ---
class _C:
    pass


def migrate(src: str, rel: str, meta: dict | None, site):
    """Old page + meta.json → (front matter, body markdown, notes)."""
    s = newspage.slots(src)
    url = "/" + rel + "/"
    abs_url = site.base + url
    lang = s["lang"]
    m = s["meta"]
    notes = []
    fm = {}
    fm["lang"] = lang
    fm["title"] = s["title"]
    desc = m.get("description")
    lead_html = s["lead"] or ""
    lead_text = _html.unescape(re.sub(r"<[^>]+>", "", lead_html)).strip(" \t\r\n")
    if canon(parse(lead_html)) == canon(parse(esc(lead_text, quote=False))):
        fm["teaser"] = lead_text
    else:
        fm["teaser"] = desc
        fm["lead_html"] = lead_html.strip(" \t\r\n")
        notes.append("lead_html")
    if desc != fm["teaser"]:
        fm["description"] = desc
    fm["published_at"] = m.get("article:published_time")
    lab = re.search(r"\d{4}-\d{2}-\d{2}", s["label"] or "")
    if lab and lab.group(0) != fm["published_at"][:10]:
        fm["date"] = lab.group(0)
    # meta.json fields
    if meta:
        for k in ("category", "score"):
            if k in meta:
                fm[k] = meta[k]
        if meta.get("published_at") != fm["published_at"]:
            fm["listed_at"] = meta.get("published_at")
    srcs = [u for u, _ in s["sources"]]
    labels = [l for _, l in s["sources"]]
    ui = site.data["ui"][lang]
    if len(srcs) == 1 and labels[0] == ui["source"]:
        fm["source"] = srcs[0]
    elif srcs:
        fm["sources"] = [u if l == ui["source"] else {"url": u, "label": l} for u, l in s["sources"]]
    if meta:
        for k in ("has_cover", "cover_from_source", "cover_ref"):
            if k in meta:
                fm[k] = meta[k]
    # the note under the text ("Любопытно, что …")
    recent_raw = None
    if s["recent"] is not None:
        c = dict(bodymod.NEWS["inline"], link_attrs=bodymod.NEWS["recent_link"])
        try:
            rn = inline.from_nodes(parse(s["recent"]).children, c).strip(bodymod.WS)
            if canon(parse(inline.render(rn, c))) != canon(parse(s["recent"])) or "\n" in rn:
                raise inline.InlineError("recent differs")
            fm["recent_note"] = rn
        except inline.InlineError:
            recent_raw = '<p class="recent-note">' + s["recent"] + "</p>"
            notes.append("recent_raw")
    cover = m.get("og:image")
    if cover != abs_url + "cover.jpg":
        fm["cover"] = cover[len(site.base):] if cover.startswith(site.base + "/") else cover
    # author
    found = None
    if s["author"]:
        found = {"name": s["author"]["name"], "url": s["author"]["href"], "avatar": m.get("article:author:avatar"),
                 "meta": m.get("article:author"), "alt": s["author"]["alt"], "img": s["author"]["img"]}
        found = {k: v for k, v in found.items() if not (k == "alt" and v == found["name"])
                 and not (k == "img" and v == found["avatar"])}
        full = dict(found)
        full.setdefault("alt", full["name"])
        full.setdefault("img", full["avatar"])
        key = _author_key(full, site, lang)
        if key is not None:
            fm["author"] = key
    else:
        notes.append("no_author_block")
    # language pair
    other = [h for l, h in s["alternates"] if l != lang]
    if other:
        fm["translation"] = other[0][len(site.base):]
    if m.get("robots"):
        fm["robots"] = m["robots"]
    if s["topics"]:
        pre = site.base + "/topic/"
        fm["topics"] = [u[len(pre):] for u, _ in s["topics"]["links"] if u.startswith(pre)]
        t = topics_of(fm, ui, site)
        if [(x["url"], x["label"]) for x in t["topics"] + t["links"]] != s["topics"]["links"]:
            raise ValueError(f"topics: {s['topics']['links']}")
    if s["related"]:
        fm["related"] = [it["url"][len(site.base):] for it in s["related"]["items"]]
    # meta.json values that differ from the page
    if meta:
        over = {}
        page_vals = {"title": fm["title"], "teaser": fm["teaser"], "source": fm.get("source"),
                     "recent_note": fm.get("recent_note")}
        for k, v in page_vals.items():
            if k in meta and meta[k] != v:
                over[k] = meta[k]
        extra = [k for k in meta if k not in META_KEYS]
        for k in extra:
            over[k] = meta[k]
        if over:
            fm["meta"] = over
            notes.append("meta_override:" + ",".join(over))
    # body
    page = {"site": site.base, "url": url, "lang": lang}
    cont = _C()
    cont.children = s["body_nodes"]
    try:
        md, raws = bodymod.to_md(src, cont, page, "news")
        ok = canon(parse(s["body_html"])) == canon(parse(bodymod.render(md, page, "news")))
    except bodymod.Unsupported as e:
        ok, raws = False, [str(e)]
    if not ok:
        md = "```html outside\n" + s["body_html"].strip("\n") + "\n```\n"
        notes.append("body_raw")
    elif raws:
        notes.append("raw_blocks:" + ",".join(sorted(set(raws))))
    if recent_raw:
        md = md.rstrip("\n") + "\n\n```html outside\n" + recent_raw + "\n```\n"
    order = ["lang", "title", "teaser", "description", "lead_html", "published_at", "listed_at", "date",
             "category", "score", "source", "sources", "recent_note", "cover", "has_cover",
             "cover_from_source", "cover_ref", "author", "translation", "robots", "topics", "related", "meta"]
    assert set(fm) <= set(order), set(fm) - set(order)
    fm = {k: fm[k] for k in order if k in fm}
    return fm, md, notes
