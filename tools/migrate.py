#!/usr/bin/env python3
"""One-time move of the old dataist repository into this one.

    python tools/migrate.py /path/to/dataist

What goes where:
  news/<slug>/, news/en/<slug>/  → content/…/index.md (fields + Markdown text);
                                   pictures and generator files next to it;
                                   meta.json is rebuilt from the fields
  every other page (research, lessons, longreads, section pages, the root
  page)                          → content/…/index.md (fields) + page.html
                                   (the finished page, kept as it is)
  lists (news/index.json, papers.json, papers_en.json, education/index.json,
  technology/index.json)         → entries in the fields of each material;
                                   the build writes the lists again
  any other file                 → content/<same path>
  editor_rules/, editor_state/   → editor/rules/, editor/state/
  scripts/, .github/             → tools/legacy/ (kept for reference)
  placeholder files named "1"    → dropped

Writes migration/report.json. Run it on a clean content/ folder."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dmedia import content, feeds, news, pages  # noqa: E402
from dmedia.site import ROOT, Site  # noqa: E402

SRC = None
SITE = None

PLACEHOLDERS = {"news/1", "news/en/1", "news/robotics_olympiad/1", "research/1", "education/auto_2_1/1"}
MOVED = {"editor_rules": "editor/rules", "editor_state": "editor/state",
         "scripts": "tools/legacy/scripts", ".github": "tools/legacy/github"}


def link_or_copy(a, b):
    os.makedirs(os.path.dirname(b), exist_ok=True)
    if os.path.lexists(b):
        os.remove(b)
    try:
        os.link(a, b)
    except OSError:
        shutil.copy2(a, b)


def _init(src):
    global SRC, SITE
    SRC = src
    SITE = Site()


def is_news(rel):
    parts = rel.split("/")
    return (len(parts) == 2 and parts[0] == "news" and parts[1] not in ("en", "robotics_olympiad")) or \
        (len(parts) == 3 and parts[:2] == ["news", "en"])


def migrate_news(rel):
    d = os.path.join(SRC, rel)
    with open(os.path.join(d, "index.html"), encoding="utf-8") as f:
        src = f.read()
    meta = None
    if os.path.exists(os.path.join(d, "meta.json")):
        with open(os.path.join(d, "meta.json"), encoding="utf-8") as f:
            meta = json.load(f)
    fm, md, notes = news.migrate(src, rel, meta, SITE)
    return rel, fm, md, notes


def migrate_page(rel):
    d = os.path.join(SRC, rel)
    with open(os.path.join(d, "index.html"), encoding="utf-8") as f:
        src = f.read()
    url = "/" + rel + "/" if rel else "/"
    fm = {"layout": "page"}
    fm.update(pages.head_fields(src, SITE.base, url))
    return rel, fm, None, []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("-j", type=int, default=os.cpu_count())
    a = ap.parse_args()
    src = os.path.abspath(a.src)
    _init(src)
    cdir = SITE.content_dir

    # 1. what is where
    page_dirs, files = [], []
    for dp, dn, fn in os.walk(src):
        dn[:] = sorted(d for d in dn if not (dp == src and d == ".git"))
        rel_dir = os.path.relpath(dp, src).replace(os.sep, "/")
        rel_dir = "" if rel_dir == "." else rel_dir
        if "index.html" in fn:
            page_dirs.append(rel_dir)
        for f in fn:
            files.append((rel_dir + "/" + f) if rel_dir else f)
    news_dirs = [r for r in page_dirs if is_news(r)]
    other_dirs = [r for r in page_dirs if not is_news(r)]
    report = {"news": {}, "pages": {}, "dropped": [], "moved": {}, "generated": sorted(feeds.GENERATED)}

    # 2. news and pages → index.md
    with Pool(a.j, initializer=_init, initargs=(src,)) as pool:
        for rel, fm, md, notes in pool.imap_unordered(migrate_news, news_dirs, chunksize=16):
            content.write(os.path.join(cdir, rel, "index.md"), fm, md)
            report["news"][rel] = notes
        for rel, fm, md, notes in pool.imap_unordered(migrate_page, other_dirs, chunksize=8):
            content.write(os.path.join(cdir, rel, "index.md"), fm, "")
            link_or_copy(os.path.join(src, rel, "index.html"), os.path.join(cdir, rel, "page.html"))
            report["pages"][rel] = notes

    # 3. list entries → fields of the materials
    feeds.migrate(src, SITE, report)

    # 4. all other files
    news_set = set(news_dirs)
    for rel in files:
        top = rel.split("/", 1)[0]
        d = rel.rsplit("/", 1)[0] if "/" in rel else ""
        name = rel.rsplit("/", 1)[-1]
        if rel in PLACEHOLDERS:
            report["dropped"].append(rel)
            continue
        if top in MOVED:
            dst = MOVED[top] + rel[len(top):]
            link_or_copy(os.path.join(src, rel), os.path.join(ROOT, dst))
            report["moved"][rel] = dst
            continue
        if rel in feeds.GENERATED:
            continue
        if name == "index.html" and (d in news_set or d in other_dirs or (d == "" and "" in other_dirs)):
            continue
        if name == "meta.json" and d in news_set:
            continue          # rebuilt from the fields
        link_or_copy(os.path.join(src, rel), os.path.join(cdir, rel))

    os.makedirs(os.path.join(ROOT, "migration"), exist_ok=True)
    with open(os.path.join(ROOT, "migration", "report.json"), "w", encoding="utf-8") as f:
        json.dump({k: (dict(sorted(v.items())) if isinstance(v, dict) else v) for k, v in report.items()},
                  f, ensure_ascii=False, indent=1)
    print(f"news: {len(news_dirs)}, pages: {len(other_dirs)}, files: {len(files)}, "
          f"dropped: {len(report['dropped'])}, moved: {len(report['moved'])}")


if __name__ == "__main__":
    main()
