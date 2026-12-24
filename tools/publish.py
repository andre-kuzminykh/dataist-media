#!/usr/bin/env python3
"""Put the built site into the dataist repository, from where it is served.

    python tools/sync.py /path/to/dataist && python tools/publish.py /path/to/dataist
    python tools/publish.py /path/to/dataist --push       # commit and push to main

Without --push it only says what would change. Only differences go out:
a news page is written when its markup really differs from the one there
(comments and indentation do not count), a list when its data differ, any
other file when its bytes differ. Folders that are not part of the site
(scripts/, .github/, editor_rules/, editor_state/) are never touched.

Pages held by sync.py (migration/synced.json) stay in dataist as they are.
It refuses to run when dataist has commits this repository has not imported
yet, and when more than --max-delete files would disappear."""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from multiprocessing import get_context

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dmedia import feeds, news  # noqa: E402
from dmedia.gitrepo import Repo  # noqa: E402
from dmedia.html import canon, parse  # noqa: E402
from dmedia.site import ROOT, Site  # noqa: E402
from migrate import MOVED, PLACEHOLDERS  # noqa: E402
from sync import STATE  # noqa: E402

SITE = THEIRS = None


def render(rel):
    """Files the build makes for one news item, where they differ from dataist."""
    it = SITE.item(rel)
    base = it.url.strip("/") + "/"
    out = {}
    html = news.render(it, SITE)
    old = THEIRS.get(base + "index.html")
    if old is None or (old != html.encode() and canon(parse(old.decode("utf-8"))) != canon(parse(html))):
        out[base + "index.html"] = html.encode()
    meta = news.meta_json(it)
    if meta is not None:
        old = THEIRS.get(base + "meta.json")
        if old is None or json.loads(old) != meta:
            out[base + "meta.json"] = json.dumps(meta, ensure_ascii=False, indent=2).encode()
    return [base + "index.html"] + ([base + "meta.json"] if meta is not None else []), out


def plan(media, old_repo, head, jobs, held=()):
    """{path: bytes | (blob id here) | None to delete} for dataist."""
    global SITE, THEIRS
    SITE = Site()
    tree = old_repo.tree(head)
    items = SITE.items()
    whole = {("content/" + it.rel + "/" if it.rel else "content/") + "page.html" for it in items if it.layout == "page"}
    known, changes = set(), {}
    for path, oid in media.index().items():
        if not path.startswith("content/") or path.endswith("/index.md"):
            continue
        dst = path[len("content/"):]
        if path in whole:
            dst = dst[:-len("page.html")] + "index.html"
        known.add(dst)
        if tree.get(dst) != oid:
            changes[dst] = oid
    rels = [it.rel for it in items if it.layout == "news"]
    urls = [it.url.strip("/") for it in items if it.layout == "news"]
    want = [u + n for u in urls for n in ("/index.html", "/meta.json") if u + n in tree]
    lists = [f for f in feeds.GENERATED if f in tree]
    blobs = old_repo.read([tree[p] for p in want + lists])
    THEIRS = {p: blobs[tree[p]] for p in want}
    SITE.item(rels[0])          # indexes are ready before the workers start
    SITE.by_url("/")
    with get_context("fork").Pool(jobs) as pool:
        for paths, out in pool.imap_unordered(render, rels, chunksize=32):
            known.update(paths)
            changes.update(out)
    for feed, data in feeds.build(SITE).items():
        known.add(feed)
        if held and feed == "news/index.json" and feed in tree:
            slugs = {d.split("/", 1)[1] for d in held}
            data = [e for e in data if e["slug"] not in slugs] + \
                   [e for e in json.loads(blobs[tree[feed]]) if e["slug"] in slugs]
            data.sort(key=lambda e: e["published_at"], reverse=True)
        if feed not in tree or json.loads(blobs[tree[feed]]) != data:
            changes[feed] = feeds.text(feed, data).encode()
    for path in tree:
        if path not in known and path not in PLACEHOLDERS and path.split("/", 1)[0] not in MOVED:
            changes[path] = None
    return {p: v for p, v in changes.items() if p.rsplit("/", 1)[0] not in held}


def push(old_repo, head, ids, message, branch):
    """Commit on top of the branch; when it has moved on and the new commits
    did not touch our files, on top of those. False: they did."""
    for attempt in range(6):
        commit = old_repo.commit_on(head, ids, message)
        r = old_repo.git("push", "origin", f"{commit}:refs/heads/{branch}", check=False)
        if r.returncode == 0:
            print(f"pushed {commit[:8]} to {branch}")
            return True
        print(r.stderr.decode("utf-8", "replace").strip()[-400:])
        time.sleep(3 * attempt)
        old_repo.git("fetch", "-q", "--no-tags", "--depth=1", "--filter=blob:none", "origin", branch)
        new = old_repo.rev("FETCH_HEAD")
        a, b = old_repo.tree(head), old_repo.tree(new)
        if any(a.get(p) != b.get(p) for p in ids):
            return False
        head = new
    raise SystemExit("could not push")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dst", help="a clone of dataist")
    ap.add_argument("--ref", default="HEAD")
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--branch", default="main")
    ap.add_argument("--max-delete", type=int, default=20)
    ap.add_argument("-j", type=int, default=os.cpu_count())
    a = ap.parse_args()
    media, old_repo = Repo(ROOT), Repo(a.dst)
    head = old_repo.rev(a.ref)
    with open(os.path.join(ROOT, STATE), encoding="utf-8") as f:
        state = json.load(f)
    synced, held = state["dataist"], set(state.get("held") or ())
    if synced != head:
        sys.exit(f"imported up to {synced[:8]}, but dataist is at {head[:8]}: run tools/sync.py first")
    changes = plan(media, old_repo, head, a.j, held)
    pages = sorted(p for p, v in changes.items() if v is not None and p.endswith("/index.html"))
    gone = sorted(p for p, v in changes.items() if v is None)
    text = f"{len(pages)} pages, {len(changes) - len(pages) - len(gone)} other files, {len(gone)} deleted"
    print(text)
    for p in pages[:20] + gone[:40]:
        print("  " + ("- " if changes[p] is None else "  ") + p)
    if len(gone) > a.max_delete:
        sys.exit(f"{len(gone)} files would be deleted, the limit is {a.max_delete}: "
                 "check them and raise --max-delete if this is meant")
    if not a.push or not changes:
        return 0
    media.prefetch([v for v in changes.values() if isinstance(v, str)])
    ids = {p: old_repo.add_blob(media.git("cat-file", "blob", v)) if v is not None else None
           for p, v in changes.items() if not isinstance(v, bytes)}
    made = [p for p, v in changes.items() if isinstance(v, bytes)]
    ids.update(zip(made, old_repo.add_blobs([changes[p] for p in made])))
    here = os.environ.get("MEDIA_SHA") or media.rev("HEAD")
    message = f"site: {text} из dataist-media@{here[:8]}\n"
    if not push(old_repo, head, ids, message, a.branch):
        print("dataist changed the same files meanwhile: import again and repeat")
        return 75
    return 0


if __name__ == "__main__":
    sys.exit(main())
