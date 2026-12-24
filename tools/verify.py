#!/usr/bin/env python3
"""Compare the built site with the old dataist repository, file by file.

    python tools/build.py && python tools/verify.py /path/to/dataist

Every file of the old repository is looked up in _site/:
Every news page is compared twice, by two independent parsers.
  news pages   identical     the whole page is the same (markup, text, links,
                             scripts; comments and indentation not compared)
               same-content  the page had an older template (nrnm-news 2, 3):
                             header and footer are now the current ones, and
                             every part of the material is the same — title,
                             lead, date, author, cover, text, figures,
                             sources, related, language pair, meta tags,
                             JSON-LD; its files and meta.json too
               DIFF          something of the material differs
  other files  same bytes at the same path (lists: the same bytes too)
  moved        editor_rules/, editor_state/, scripts/, .github/ — present
               at their new place outside the site
Writes migration/verify.json, prints a summary, exits 1 on any difference."""
from __future__ import annotations

import argparse
import collections
import filecmp
import json
import os
import re
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dmedia import facts, newspage  # noqa: E402
from dmedia.html import canon, first_diff, parse  # noqa: E402
from dmedia.site import ROOT, Site  # noqa: E402

OLD = NEW = None
UI = Site().data["ui"]

# meta tags that belong to the material (the rest is template)
NEWS_META = ["og:title", "og:description", "og:url", "og:image", "og:type", "og:site_name",
             "article:published_time", "article:author", "article:author:avatar",
             "description", "twitter:card", "twitter:image"]
LD_KEYS = ["@type", "headline", "description", "image", "url", "mainEntityOfPage",
           "datePublished", "inLanguage"]


def _init(old, new):
    global OLD, NEW
    OLD, NEW = old, new


def news_fields(src):
    s = newspage.slots(src)
    ld = s["ld"] if isinstance(s["ld"], dict) else {}
    f = {
        "lang": s["lang"],
        "title": s["title"],
        "meta": {k: s["meta"].get(k) for k in NEWS_META},
        "canonical": s["canonical"],
        "alternates": s["alternates"],
        "ld": {k: ld.get(k) for k in LD_KEYS},
        "lang_switch": s["lang_switch"],
        "label": s["label"],
        "h1": s["h1"],
        "author": s["author"],
        "lead": s.get("lead_canon"),
        "cover": s["cover"],
        "body": canon(parse(s["body_html"])),
        "recent": canon(parse(s["recent"])) if s["recent"] is not None else None,
        "sources": s["sources"],
        "related": s["related"],
        "topics": s["topics"],
    }
    return f


def compare(old, new, ui, related=True):
    """(status, names of the parts that differ, details) for two news pages.

    Twice, by two independent parsers: part by part (dmedia.newspage) and as a
    plain list of texts, links and meta tags (dmedia.facts). related=False: the
    cards of «Читайте также» do not count (they show the present titles)."""
    co, cn = canon(parse(old)), canon(parse(new))
    same = co == cn
    detail = {}
    fo = fn_ = None
    if not same:
        fo, fn_ = news_fields(old), news_fields(new)
        for k in fo:
            if fo[k] != fn_[k] and (related or k != "related"):
                detail[k] = str(first_diff(fo[k], fn_[k]))[:600] if k == "body" else [str(fo[k])[:300], str(fn_[k])[:300]]
    lost, gained = facts.changes(old, new, None if same else ui)
    if not related and fo:
        cards = {str(v) for f in (fo, fn_) if f["related"] for it in f["related"]["items"] for v in it.values()}
        lost, gained = ([x for x in c if x[-1] not in cards] for c in (lost, gained))
    if lost or gained:
        detail["facts"] = [str(list(lost)[:5])[:600], str(list(gained)[:5])[:600]]
    return ("DIFF" if detail else "identical" if same else "same-content"), sorted(detail), detail


def check_files(rel):
    """Other files of the old folder: present, same bytes."""
    od, nd = os.path.join(OLD, rel), os.path.join(NEW, rel)
    problems = []
    for dp, dn, fn in os.walk(od):
        dn[:] = [d for d in dn if not os.path.exists(os.path.join(dp, d, "index.html"))]
        for f in fn:
            r = os.path.relpath(os.path.join(dp, f), od)
            if r == "index.html":
                continue
            a, b = os.path.join(od, r), os.path.join(nd, r)
            if not os.path.exists(b):
                problems.append(f"missing file {r}")
            elif r == "meta.json":
                with open(a, encoding="utf-8") as x, open(b, encoding="utf-8") as y:
                    if json.load(x) != json.load(y):
                        problems.append("meta.json differs")
            elif not (os.path.samefile(a, b) or filecmp.cmp(a, b, shallow=False)):
                problems.append(f"file differs {r}")
    if os.path.isdir(nd):
        for dp, dn, fn in os.walk(nd):
            dn[:] = [d for d in dn if not os.path.exists(os.path.join(dp, d, "index.html"))]
            for f in fn:
                r = os.path.relpath(os.path.join(dp, f), nd)
                if not os.path.exists(os.path.join(od, r)):
                    problems.append(f"extra file {r}")
    return problems


def verify_news(rel):
    op = os.path.join(OLD, rel, "index.html")
    np_ = os.path.join(NEW, rel, "index.html")
    if not os.path.exists(np_):
        return rel, {"status": "MISSING"}
    with open(op, encoding="utf-8") as f:
        old = f.read()
    with open(np_, encoding="utf-8") as f:
        new = f.read()
    gen = re.search(r'<meta name="generator" content="([^"]*)"', old)
    res = {"template": gen.group(1) if gen else None}
    lang = re.search(r'<html[^>]*lang="(\w+)', old).group(1)
    res["status"], fields, detail = compare(old, new, UI[lang])
    if fields:
        res["fields"], res["detail"] = fields, detail
    elif res["template"] == "nrnm-news 4" and res["status"] != "identical":
        res["page_diff"] = str(first_diff(canon(parse(old)), canon(parse(new))))[:600]
    files = check_files(rel)
    if files:
        res["files"] = files
        if res["status"] != "DIFF":
            res["status"] = "DIFF"
    return rel, res


def is_news(rel):
    parts = rel.split("/")
    return (len(parts) == 2 and parts[0] == "news" and parts[1] not in ("en", "robotics_olympiad")) or \
        (len(parts) == 3 and parts[:2] == ["news", "en"])


def same_bytes(a, b):
    return os.path.samefile(a, b) or filecmp.cmp(a, b, shallow=False)


def check_other(rel):
    """Any file but a news page: the same bytes at the same path."""
    a, b = os.path.join(OLD, rel), os.path.join(NEW, rel)
    if not os.path.exists(b):
        return rel, "MISSING"
    if same_bytes(a, b):
        return rel, "same"
    if rel.endswith(".json"):
        with open(a, encoding="utf-8") as x, open(b, encoding="utf-8") as y:
            if json.load(x) == json.load(y):
                return rel, "same-data"
    return rel, "DIFF"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("--site", default=os.path.join(ROOT, "_site"))
    ap.add_argument("-j", type=int, default=os.cpu_count())
    a = ap.parse_args()
    old, new = os.path.abspath(a.old), os.path.abspath(a.site)
    with open(os.path.join(ROOT, "migration", "report.json"), encoding="utf-8") as f:
        mig = json.load(f)
    dropped, moved = set(mig["dropped"]), mig["moved"]
    files = []
    for dp, dn, fn in os.walk(old):
        dn[:] = [d for d in dn if not (dp == old and d == ".git")]
        for f in fn:
            files.append(os.path.relpath(os.path.join(dp, f), old).replace(os.sep, "/"))
    news_pages = sorted(r.rsplit("/", 1)[0] for r in files if r.endswith("/index.html") and is_news(r.rsplit("/", 1)[0]))
    news_set = set(news_pages)
    report = {"news": {}, "files": {}, "moved": {}, "dropped": sorted(dropped), "extra": []}
    others = []
    for r in files:
        d = r.rsplit("/", 1)[0] if "/" in r else ""
        name = r.rsplit("/", 1)[-1]
        if r in dropped:
            continue
        if r in moved:
            ok = os.path.exists(os.path.join(ROOT, moved[r])) and same_bytes(os.path.join(old, r), os.path.join(ROOT, moved[r]))
            report["moved"][r] = moved[r] if ok else "MISSING"
            continue
        if d in news_set and name in ("index.html", "meta.json"):
            continue      # checked with the page
        others.append(r)
    with Pool(a.j, initializer=_init, initargs=(old, new)) as pool:
        for rel, res in pool.imap_unordered(verify_news, news_pages, chunksize=16):
            report["news"][rel] = res
        for rel, res in pool.imap_unordered(check_other, others, chunksize=256):
            report["files"][rel] = res
    # files the old site did not have
    old_set = set(files)
    for dp, dn, fn in os.walk(new):
        for f in fn:
            r = os.path.relpath(os.path.join(dp, f), new).replace(os.sep, "/")
            if r not in old_set:
                report["extra"].append(r)
    report["extra"].sort()

    print(f"old repository: {len(files)} files")
    c = collections.Counter((r.get("template"), r["status"]) for r in report["news"].values())
    print(f"news pages: {len(report['news'])}")
    for k in sorted(c, key=str):
        print(f"  {c[k]:6d}  {k[0]}  {k[1]}")
    c = collections.Counter(report["files"].values())
    print(f"other files: {len(report['files'])}  " + ", ".join(f"{k}: {v}" for k, v in sorted(c.items())))
    print(f"moved out of the site: {len(report['moved'])} ({sum(1 for v in report['moved'].values() if v == 'MISSING')} missing)")
    print(f"dropped: {len(report['dropped'])}   new files in the site: {len(report['extra'])}")
    bad = [k for k, v in report["news"].items() if v["status"] in ("DIFF", "MISSING")] + \
          [k for k, v in report["files"].items() if v in ("DIFF", "MISSING")] + \
          [k for k, v in report["moved"].items() if v == "MISSING"]
    for k in bad[:30]:
        print("  BAD", k, report["news"].get(k) or report["files"].get(k) or report["moved"].get(k))
    # the record: news page by page; other files only when they are not the same bytes
    record = dict(report)
    record["files"] = {"same_bytes": sum(1 for v in report["files"].values() if v == "same"),
                       "other": {k: v for k, v in report["files"].items() if v != "same"}}
    record["news"] = {k: {x: y for x, y in v.items() if x in ("template", "status", "fields", "detail", "files")}
                      for k, v in report["news"].items()}
    with open(os.path.join(ROOT, "migration", "verify.json"), "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=0, sort_keys=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
