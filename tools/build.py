#!/usr/bin/env python3
"""Build the site from content/ into _site/.

    python tools/build.py                 # whole site → _site/
    python tools/build.py --only news     # only one folder of content/ (here all news)
    python tools/build.py --out /tmp/x    # another output folder

What it does:
  * every folder of content/ with an index.md becomes index.html at the same
    path: news through theme/layouts/news.html, pages kept whole (layout: page)
    by copying their page.html;
  * every other file of content/ (pictures, video, generator files, …) is
    placed at the same path;
  * news get their meta.json; the lists (news/index.json, papers.json, …)
    are written from the fields of the materials."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import time
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dmedia import feeds, news  # noqa: E402
from dmedia.site import ROOT, Site  # noqa: E402

SITE = None
OUT = None
PAGES_ONLY = False


def _init(out, pages_only=False):
    global SITE, OUT, PAGES_ONLY
    SITE = Site()
    SITE.items()
    OUT = out
    PAGES_ONLY = pages_only


def place(src, dst):
    """Hard link when possible (fast, no extra disk), else copy."""
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if os.path.lexists(dst):
        os.remove(dst)
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def out_dir(item):
    return os.path.join(OUT, item.url.strip("/")) if item.url != "/" else OUT


def build_item(rel):
    try:
        return _build_item(rel)
    except Exception as e:  # noqa: BLE001
        raise RuntimeError(f"content/{rel}/index.md: {type(e).__name__}: {e}") from None


def _build_item(rel):
    it = SITE.item(rel)
    folder = out_dir(it)
    os.makedirs(folder, exist_ok=True)
    if it.layout == "page":
        if not PAGES_ONLY:
            place(os.path.join(it.dir, "page.html"), os.path.join(folder, "index.html"))
        return rel
    if it.layout != "news":
        raise ValueError(f"{rel}: unknown layout {it.layout!r}")
    with open(os.path.join(folder, "index.html"), "w", encoding="utf-8") as f:
        f.write(news.render(it, SITE))
    m = news.meta_json(it)
    if m is not None:
        with open(os.path.join(folder, "meta.json"), "w", encoding="utf-8") as f:
            json.dump(m, f, ensure_ascii=False, indent=2)
    return rel


def under(rel, only):
    """Is the path rel inside the folder only ("" = everything)?"""
    return not only or rel == only or rel.startswith(only + "/")


def static_files(site, prefix):
    """(source, path in the site) of every file that is not a page source."""
    pages = {os.path.join(it.dir, "page.html") for it in site.items() if it.layout == "page"}
    for dp, dn, fn in os.walk(site.content_dir):
        dn.sort()
        for f in sorted(fn):
            p = os.path.join(dp, f)
            if f == "index.md" or p in pages:
                continue
            rel = os.path.relpath(p, site.content_dir).replace(os.sep, "/")
            if under(rel, prefix):
                yield p, rel


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "_site"))
    ap.add_argument("--only", default="", help="build one folder of content/, e.g. news/<slug>")
    ap.add_argument("-j", type=int, default=os.cpu_count())
    ap.add_argument("--pages-only", action="store_true",
                    help="only render news and lists (no pictures, no kept pages): a fast check")
    a = ap.parse_args()
    t0 = time.time()
    out = os.path.abspath(a.out)
    site = Site()
    only = a.only.strip("/")
    rels = [it.rel for it in site.items() if under(it.rel, only)]
    n_files = 0
    if not a.pages_only:
        for src, rel in static_files(site, only):
            place(src, os.path.join(out, rel))
            n_files += 1
    with Pool(a.j, initializer=_init, initargs=(out, a.pages_only)) as pool:
        n = sum(1 for _ in pool.imap_unordered(build_item, rels, chunksize=32))
    n_lists = 0
    if not only:
        for feed, data in feeds.build(site).items():
            feeds.dump(out, feed, data)
            n_lists += 1
    print(f"built {n} pages, {n_files} files, {n_lists} lists into {out} in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
