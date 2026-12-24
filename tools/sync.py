#!/usr/bin/env python3
"""Bring in what changed in the dataist repository since the last time.

    python tools/sync.py /path/to/dataist              # up to its HEAD
    python tools/sync.py /path/to/dataist --ref origin/main

The generators still write finished HTML to dataist. This turns every new or
changed page into a material here (news → fields + Markdown, other pages →
fields + page.html), copies the other files and carries deletions over. Only
what changed between the last synced commit (migration/synced.json) and the
given one is touched, so it takes seconds.

This repository is the source: where a material was edited here as well, both
edits are merged; if they touch the same lines, the text from here stays and
the material is listed in the output (and in $GITHUB_STEP_SUMMARY).

Every imported news page is rendered back and compared with the original. A
page that does not come out the same is held: it is not imported (the version
from here stays), publish.py leaves it alone in dataist, and every next run
tries it again. The held ones are listed in migration/synced.json.

The result is staged in git, not committed. Clones without files
(--filter=blob:none, sparse) are enough on both sides.
Exit code: 0 — done, 2 — done, but there is something new to look at (a held
page or an edit on both sides), 1 — failed."""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dmedia import content, feeds, news, pages  # noqa: E402
from dmedia.gitrepo import Repo, merge3  # noqa: E402
from dmedia.html import canon, parse  # noqa: E402
from dmedia.site import ROOT, Site  # noqa: E402
from migrate import MOVED, PLACEHOLDERS, is_news  # noqa: E402
from verify import news_fields  # noqa: E402

STATE = "migration/synced.json"
TEXT = (".html", ".txt", ".md", ".json", ".xml", ".csv", ".py", ".yml", ".js", ".css", ".svg")


def split(path):
    d, _, name = path.rpartition("/")
    return d, name


def target(path, tree):
    """Where a file of dataist lives here as it is; None: it is not kept as a file."""
    d, name = split(path)
    top = path.split("/", 1)[0]
    if path in PLACEHOLDERS or path in feeds.GENERATED:
        return None
    if top in MOVED:
        return MOVED[top] + path[len(top):]
    if name == "index.html":
        return None if is_news(d) else "content/" + (d + "/" if d else "") + "page.html"
    if name == "meta.json" and is_news(d) and d + "/index.html" in tree:
        return None
    return "content/" + path


class Side:
    """dataist at one commit."""

    def __init__(self, repo, sha, site):
        self.repo, self.sha, self.site = repo, sha, site
        self.tree = repo.tree(sha)
        self.files = {}
        for p, o in self.tree.items():
            t = target(p, self.tree)
            if t:
                self.files[t] = o
        self.pages = {split(p)[0] for p in self.tree if split(p)[1] == "index.html"}
        blobs = repo.read([self.tree[f] for f in feeds.GENERATED if f in self.tree])
        self.raw_lists = {f: json.loads(blobs[self.tree[f]]) if f in self.tree else [] for f in feeds.GENERATED}
        self.news_list = {e["slug"]: e for e in self.raw_lists["news/index.json"]}
        self.page_lists = {f: feeds.page_entries(f, self.raw_lists[f], site.base, lambda r: r in self.pages)[0]
                           for f in feeds.PAGE_FEEDS}
        self.blobs = {}

    def page_key(self, d):
        """Changes when the page or the generator's fields change."""
        if d not in self.pages:
            return None
        pre = d + "/" if d else ""
        return self.tree[pre + "index.html"], self.tree.get(pre + "meta.json") if is_news(d) else None

    def load(self, dirs):
        self.blobs.update(self.repo.read([o for d in dirs for o in (self.page_key(d) or ()) if o]))

    def html(self, d):
        return self.blobs[self.page_key(d)[0]].decode("utf-8")

    def lists_of(self, d):
        return {f: self.page_lists[f][d] for f in feeds.PAGE_FEEDS if d in self.page_lists[f]}

    def news_entry(self, d):
        return self.news_list.get(d[len("news/"):])

    def material(self, d):
        """index.md of the folder, as the migration writes it."""
        if d not in self.pages:
            return None
        if is_news(d):
            m = self.page_key(d)[1]
            fm, md, _ = news.migrate(self.html(d), d, json.loads(self.blobs[m]) if m else None, self.site)
            fm = feeds.with_index(Virtual(self.site, d, fm, md), self.news_entry(d), self.site)
            return content.render(fm, md)
        fm = {"layout": "page"}
        fm.update(pages.head_fields(self.html(d), self.site.base, "/" + d + "/" if d else "/"))
        if self.lists_of(d):
            fm["lists"] = self.lists_of(d)
        return content.render(fm)


class Virtual:
    """A material that is not on disk yet (what the templates need of Item)."""

    def __init__(self, site, rel, fm, body):
        self.site, self.rel, self.fm, self.body = site, rel, fm, body
        self.url = fm.get("url") or ("/" + rel + "/" if rel else "/")
        self.abs_url = site.base + self.url
        self.layout = fm.get("layout") or rel.split("/", 1)[0]


def same_page(a, b):
    """Is the news page a the same material as b (template aside)?"""
    if canon(parse(a)) == canon(parse(b)):
        return []
    fa, fb = news_fields(a), news_fields(b)
    # a card of «Читайте также» shows the present title of the other news
    return sorted(k for k in fa if fa[k] != fb[k] and k != "related")


class Sync:
    def __init__(self, src, ref):
        self.media, self.old_repo = Repo(ROOT), Repo(src)
        self.site = Site()
        with open(os.path.join(ROOT, STATE), encoding="utf-8") as f:
            state = json.load(f)
        self.since, self.was_held = state["dataist"], state.get("held") or {}
        self.head = self.old_repo.rev(ref)
        self.ours = self.media.index()
        self.write, self.conflicts, self.held = {}, [], {}     # write: path → bytes, blob id or None

    def run(self):
        if self.since == self.head:
            return False
        dirty = self.media.git("status", "--porcelain", "-uno").decode("utf-8", "replace").rstrip()
        if dirty:
            sys.exit("there are uncommitted changes here, commit them first:\n" + dirty[:2000])
        self.old_repo.ensure_commit(self.since)
        self.old = Side(self.old_repo, self.since, self.site)
        self.new = Side(self.old_repo, self.head, self.site)
        self.materials()
        self.lists()
        self.other_files()
        self.save()
        return True

    # --- index.md of the changed pages
    def materials(self):
        old, new = self.old, self.new
        dirs = sorted(d for d in old.pages | new.pages if d in self.was_held or old.page_key(d) != new.page_key(d))
        old.load(d for d in dirs if d not in self.was_held)
        new.load(dirs)
        texts = {}
        known = {it.rel: it for it in self.site.items()}
        done = {d for d in dirs if self.published(d, known)}
        for d in dirs:
            if d in done:
                continue
            try:
                texts[d] = (None if d in self.was_held else old.material(d), new.material(d))
            except Exception as e:  # noqa: BLE001
                self.held[d] = f"{type(e).__name__}: {e}"[:200]
        # the pages link to each other: show the site all the new ones first
        virtual = dict(known)
        for d, (_, theirs) in texts.items():
            virtual.pop(d, None)
            if theirs is not None:
                virtual[d] = Virtual(self.site, d, *content.parse(theirs))
        self.show(virtual)
        self.changed = set(dirs)
        for d, (base, theirs) in texts.items():
            path = "content/" + (d + "/" if d else "") + "index.md"
            ours = None
            if path in self.ours:
                with open(os.path.join(ROOT, path), encoding="utf-8") as f:
                    ours = f.read()
            if theirs is not None and is_news(d):
                try:
                    bad = ", ".join(same_page(new.html(d), news.render(virtual[d], self.site)))
                except Exception as e:  # noqa: BLE001
                    bad = f"{type(e).__name__}: {e}"[:200]
                if bad:
                    self.held[d] = "not the same after the import: " + bad
                    continue
                if ours is not None and d in known and ours != theirs and \
                        canon(parse(news.render(known[d], self.site))) == canon(parse(new.html(d))):
                    continue       # published from here
            if d in self.was_held:
                base = ours        # its last imported version is not known any more
            self.take(path, *(x.encode() if x is not None else None for x in (base, ours, theirs)))
        for d in set(texts) - set(self.held):
            known.pop(d, None)
            if d in virtual:
                known[d] = virtual[d]
        self.show(known)

    def published(self, d, known):
        """Is the page in dataist the one built from the material here?"""
        if not is_news(d) or d not in known or d not in self.new.pages or d in self.was_held:
            return False
        meta = self.new.page_key(d)[1]
        return news.render(known[d], self.site).encode() == self.new.blobs[self.new.page_key(d)[0]] and \
            news.meta_json(known[d]) == (json.loads(self.new.blobs[meta]) if meta else None)

    def show(self, items):
        self.site._items = [items[k] for k in sorted(items)]
        self.site._by_url = self.site._by_rel = None

    def take(self, path, base, ours, theirs):
        """Three versions of a text → what to write."""
        if ours == theirs or base == theirs:
            return
        if ours == base:
            self.write[path] = theirs
            return
        merged = merge3(base, ours, theirs) if None not in (base, ours, theirs) else None
        if merged is None:
            self.conflicts.append(path)
        else:
            self.write[path] = merged

    # --- entries of the lists that changed on their own
    def lists(self):
        old, new = self.old, self.new
        todo = {}
        for f in feeds.PAGE_FEEDS:
            for d in set(old.page_lists[f]) | set(new.page_lists[f]):
                if old.page_lists[f].get(d) != new.page_lists[f].get(d):
                    todo.setdefault(d, None)
        for slug in set(old.news_list) | set(new.news_list):
            if old.news_list.get(slug) != new.news_list.get(slug):
                todo.setdefault("news/" + slug, None)
        for d in sorted(set(todo) - self.changed):
            path = "content/" + d + "/index.md"
            if path not in self.ours:
                continue
            it = self.site.item(d)
            if is_news(d):
                fm = feeds.with_index(it, new.news_entry(d), self.site)
            else:
                fm = dict(it.fm)
                fm["lists"] = {f: new.lists_of(d).get(f) if old.lists_of(d).get(f) != new.lists_of(d).get(f)
                               else (it.fm.get("lists") or {}).get(f) for f in feeds.PAGE_FEEDS}
                fm["lists"] = {f: e for f, e in fm["lists"].items() if e is not None}
                if not fm["lists"]:
                    del fm["lists"]
            if fm != it.fm:
                self.write[path] = content.render(fm, it.body).encode()

    # --- everything kept as it is
    def other_files(self):
        old, new, ours = self.old.files, self.new.files, self.ours
        merge = []
        for path in sorted(set(old) | set(new)):
            base, theirs, mine = old.get(path), new.get(path), ours.get(path)
            if base == theirs or mine == theirs:
                continue
            if mine == base:
                self.write[path] = theirs
            elif base and theirs and mine and path.endswith(TEXT):
                merge.append((path, base, mine, theirs))
            else:
                self.conflicts.append(path)
        blobs = self.old_repo.read([o for _, b, _, t in merge for o in (b, t)])
        mine = self.media.read([m for _, _, m, _ in merge])
        for path, b, m, t in merge:
            self.take(path, blobs[b], mine[m], blobs[t])

    # --- to the working tree and the index
    def save(self):
        ids = [v for v in self.write.values() if isinstance(v, str)]
        have = set(self.ours.values())
        self.old_repo.prefetch([o for o in ids if o not in have])
        sparse = self.media.git("config", "--get", "core.sparseCheckout", check=False).stdout.strip() == b"true"
        changes = {}
        for path, v in self.write.items():
            dst = os.path.join(ROOT, path)
            if v is None:
                changes[path] = None
                if os.path.lexists(dst):
                    os.remove(dst)
                    if not os.listdir(os.path.dirname(dst)):
                        os.removedirs(os.path.dirname(dst))
                continue
            if isinstance(v, str):
                src = self.media if v in have else self.old_repo
                data = src.git("cat-file", "blob", v)
            else:
                data = v
            changes[path] = self.media.add_blob(data)
            # without the pictures on disk only the texts are written there
            if not sparse or os.path.exists(dst) or path.endswith("/index.md"):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                # a new file, not new bytes in the old one: build.py and
                # migrate.py hard-link files between folders
                if os.path.lexists(dst):
                    os.remove(dst)
                with open(dst, "wb") as f:
                    f.write(data)
        state = {"dataist": self.head}
        if self.held:
            state["held"] = dict(sorted(self.held.items()))
        state = json.dumps(state, ensure_ascii=False, indent=1) + "\n"
        with open(os.path.join(ROOT, STATE), "w", encoding="utf-8") as f:
            f.write(state)
        changes[STATE] = self.media.add_blob(state.encode())
        self.media.update_index(changes)
        if sparse:
            self.skip_missing(changes)
        self.media.git("update-index", "-q", "--refresh", check=False)

    def skip_missing(self, changes):
        """Files left out of a sparse checkout are not deletions."""
        gone = [p for p, o in changes.items() if o and not os.path.exists(os.path.join(ROOT, p))]
        self.media.git("update-index", "-z", "--skip-worktree", "--stdin",
                       input=b"".join(p.encode("utf-8", "surrogateescape") + b"\0" for p in gone))

    def report(self):
        pages_n = sum(1 for p, v in self.write.items() if p.endswith("/index.md") and v is not None)
        gone = sum(1 for v in self.write.values() if v is None)
        lines = [f"dataist {self.since[:8]} → {self.head[:8]}: {pages_n} materials, "
                 f"{len(self.write) - pages_n - gone} other files, {gone} deleted"]
        if self.conflicts:
            lines.append(f"changed on both sides, kept as here ({len(self.conflicts)}):")
            lines += ["  " + p for p in self.conflicts]
        if self.held:
            lines.append(f"held, not imported ({len(self.held)}):")
            lines += [f"  {d}: {why}" for d, why in self.held.items()]
        return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", help="a clone of dataist")
    ap.add_argument("--ref", default="HEAD")
    a = ap.parse_args()
    s = Sync(a.src, a.ref)
    if not s.run():
        print("nothing new in dataist")
        return 0
    lines = s.report()
    print("\n".join(lines))
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write("```\n" + "\n".join(lines) + "\n```\n")
    return 2 if s.conflicts or set(s.held) - set(s.was_held) else 0


if __name__ == "__main__":
    sys.exit(main())
