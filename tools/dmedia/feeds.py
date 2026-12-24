"""Lists the site and the app read: written by the build from the materials.

  news/index.json        Russian news (newest first)
  papers.json            research reviews in Russian
  papers_en.json         research reviews in English
  education/index.json   lessons
  technology/index.json  technology longreads

A news item is in news/index.json when it is in Russian and has a category;
its entry is made of its fields, and `index:` in its fields overrides single
values (or `index: false` keeps it out). Any other material is in a list when
its fields have `lists: {<list>: {…}}` — the entry itself, without slug and
url, which come from the folder."""
from __future__ import annotations

import json
import os

from . import content

GENERATED = {"news/index.json", "papers.json", "papers_en.json", "education/index.json", "technology/index.json"}
PAGE_FEEDS = ["papers.json", "papers_en.json", "education/index.json", "technology/index.json"]
NEWS_KEYS = ["slug", "title", "teaser", "cover", "url", "date", "published_at", "category", "source"]


def _slug(feed, rel):
    if feed in ("education/index.json", "technology/index.json"):
        return rel.split("/", 1)[1]
    return rel


def news_entry(item, site):
    fm = item.fm
    if fm.get("index") is False:
        return None
    if fm.get("lang") != "ru" or "category" not in fm:
        if not isinstance(fm.get("index"), dict):
            return None
    over = fm.get("index") if isinstance(fm.get("index"), dict) else {}
    meta = fm.get("meta") or {}
    when = fm.get("listed_at", fm["published_at"])
    e = {
        "slug": item.rel.split("/", 1)[1],
        "title": meta.get("title", fm["title"]),
        "teaser": meta.get("teaser", fm["teaser"]),
        "cover": item.abs_url + "cover.jpg",
        "url": item.abs_url,
        "date": when[:10],
        "published_at": when,
        "category": fm.get("category"),
        "source": meta.get("source", fm.get("source")),
    }
    e.update(over)
    return {k: e[k] for k in NEWS_KEYS if k in e} | {k: v for k, v in e.items() if k not in NEWS_KEYS}


def build(site):
    """{path: list} for every generated list."""
    out = {}
    news_items = []
    for it in site.items():
        if it.layout == "news":
            e = news_entry(it, site)
            if e is not None:
                news_items.append(e)
    news_items.sort(key=lambda e: e["published_at"], reverse=True)
    out["news/index.json"] = news_items
    for feed in PAGE_FEEDS:
        rows = []
        for it in site.items():
            lists = it.fm.get("lists") or {}
            if feed not in lists:
                continue
            e = dict(lists[feed])
            order = e.pop("order", 0)
            keys = e.pop("keys", None) or FEED_KEYS[feed]
            full = {"slug": _slug(feed, it.rel), "url": it.abs_url}
            full.update(e)
            full = {k: full[k] for k in keys if k in full} | {k: v for k, v in full.items() if k not in keys}
            rows.append((full.get("date", ""), order, full))
        # newest first; entries of one date keep their order (0, -1, -2, …)
        rows.sort(key=lambda r: (r[0], r[1]), reverse=True)
        out[feed] = [r[2] for r in rows]
    return out


FEED_KEYS = {
    "papers.json": ["slug", "date", "url", "title", "cover", "arxiv"],
    "papers_en.json": ["slug", "date", "url", "title", "cover", "arxiv"],
    "education/index.json": NEWS_KEYS,
    "technology/index.json": NEWS_KEYS,
}


# how each list is written (as the old generators wrote it, byte for byte)
FORMAT = {
    "news/index.json": dict(indent=2, newline=""),
    "papers.json": dict(separators=(",", ":"), newline="\n"),
    "papers_en.json": dict(separators=(",", ":"), newline="\n"),
    "education/index.json": dict(indent=2, newline="\n"),
    "technology/index.json": dict(indent=2, newline="\n"),
}


def text(feed, data):
    fmt = dict(FORMAT[feed])
    nl = fmt.pop("newline")
    return json.dumps(data, ensure_ascii=False, **fmt) + nl


def dump(out_dir, feed, data):
    path = os.path.join(out_dir, feed)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text(feed, data))


# ------------------------------------------------------------ migration ---
def page_entries(feed, entries, base, exists):
    """Old list → ({folder: entry for its `lists:` field}, entries without a
    material). exists(rel): is there such a material?"""
    out, missing = {}, []
    prev_date, same_date = None, 0
    section = feed.split("/", 1)[0] if "/" in feed else ""
    for e in entries:
        # the folder is named by the slug (the url may point elsewhere)
        rel = (section + "/" + e["slug"]) if section else e.get("slug")
        if not rel or not exists(rel):
            missing.append(e)
            continue
        own_url = base + "/" + rel + "/"
        ent = {k: v for k, v in e.items() if not (k == "slug" and v == _slug(feed, rel))
               and not (k == "url" and v == own_url)}
        if list(e.keys()) != [k for k in FEED_KEYS[feed] if k in e]:
            ent["keys"] = list(e.keys())
        # entries of the same date keep their order
        same_date = same_date + 1 if e.get("date") == prev_date else 0
        prev_date = e.get("date")
        if same_date:
            ent["order"] = -same_date
        out[rel] = ent
    return out, missing


def with_index(item, entry, site):
    """Fields of a news item whose entry in the old news/index.json is entry
    (None: not in the list): `index:` holds what the fields do not give."""
    fm = {k: v for k, v in item.fm.items() if k != "index"}
    bare = type("Bare", (), {"fm": fm, "rel": item.rel, "abs_url": item.abs_url})
    built = news_entry(bare, site)
    if entry is None:
        if built is not None:
            fm["index"] = False
    elif built is None:
        fm["index"] = dict(entry)
    else:
        over = {k: v for k, v in entry.items() if built.get(k) != v}
        if over:
            fm["index"] = over
    return fm


def migrate(src, site, report):
    """Put the entries of the old lists into the fields of the materials."""
    rep = report.setdefault("lists", {})
    for feed in PAGE_FEEDS:
        with open(os.path.join(src, feed), encoding="utf-8") as f:
            entries = json.load(f)

        def path(rel):
            return os.path.join(site.content_dir, rel, "index.md")
        found, missing = page_entries(feed, entries, site.base, lambda rel: os.path.exists(path(rel)))
        for rel, ent in found.items():
            fm, body = content.read(path(rel))
            fm.setdefault("lists", {})[feed] = ent
            content.write(path(rel), fm, body)
        rep[feed] = {"entries": len(entries), "not_found": missing}
    # news/index.json: differences from the fields
    with open(os.path.join(src, "news/index.json"), encoding="utf-8") as f:
        entries = json.load(f)
    by_slug = {e["slug"]: e for e in entries}
    site._items = None
    site._by_url = None
    seen = set()
    diffs = 0
    for it in site.items():
        if it.layout != "news" or not it.rel.startswith("news/"):
            continue
        slug = it.rel.split("/", 1)[1]
        e = by_slug.get(slug)
        if e is not None:
            seen.add(slug)
        fm = with_index(it, e, site)
        if fm != it.fm:
            diffs += 1
            content.write(os.path.join(it.dir, "index.md"), fm, it.body)
    rep["news/index.json"] = {"entries": len(entries), "with_overrides": diffs,
                              "not_found": [e for s, e in by_slug.items() if s not in seen]}
