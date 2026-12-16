"""The site: content items, shared data and the template environment."""
from __future__ import annotations

import json
import os

import jinja2
from markupsafe import Markup
import yaml

from . import content

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _jsonq(v):
    """JSON value as Python's json.dumps writes it (non-ASCII as \\uXXXX),
    for use inside <script>: no HTML escaping, but "</" cannot end the tag."""
    return Markup(json.dumps(v).replace("</", "<\\/"))


def _jsonu(v):
    """The same, with non-ASCII letters as they are."""
    return Markup(json.dumps(v, ensure_ascii=False).replace("</", "<\\/"))


class Item:
    """One folder of content/: index.md plus its files."""

    def __init__(self, site, rel):
        self.site = site
        self.rel = rel                        # "news/some-slug"; "" for the root page
        self.dir = os.path.join(site.content_dir, rel)
        self.fm, self.body = content.read(os.path.join(self.dir, "index.md"))
        self.url = self.fm.get("url") or ("/" + rel + "/" if rel else "/")

    @property
    def layout(self):
        return self.fm.get("layout") or self.rel.split("/", 1)[0]

    @property
    def abs_url(self):
        return self.site.base + self.url

    def files(self):
        out = []
        for dp, dn, fn in os.walk(self.dir):
            dn[:] = [d for d in dn if not os.path.exists(os.path.join(dp, d, "index.md"))]
            for f in fn:
                if dp == self.dir and f == "index.md":
                    continue
                out.append(os.path.relpath(os.path.join(dp, f), self.dir))
        return sorted(out)


class Site:
    def __init__(self, root=ROOT):
        self.root = root
        self.content_dir = os.path.join(root, "content")
        with open(os.path.join(root, "data", "site.yml"), encoding="utf-8") as f:
            self.data = yaml.safe_load(f)
        self.base = self.data["site"]
        self.env = jinja2.Environment(
            loader=jinja2.FileSystemLoader(os.path.join(root, "theme")),
            autoescape=True, keep_trailing_newline=True, undefined=jinja2.StrictUndefined)
        self.env.filters["jsonq"] = _jsonq
        self.env.filters["jsonu"] = _jsonu
        self._items = None
        self._by_url = None

    def items(self):
        if self._items is None:
            found = []
            for dp, dn, fn in os.walk(self.content_dir):
                dn.sort()
                if "index.md" in fn:
                    rel = os.path.relpath(dp, self.content_dir).replace(os.sep, "/")
                    found.append("" if rel == "." else rel)
            self._items = [Item(self, rel) for rel in found]
        return self._items

    def item(self, rel):
        if not hasattr(self, "_by_rel") or self._by_rel is None:
            self._by_rel = {it.rel: it for it in self.items()}
        return self._by_rel[rel]

    def by_url(self, url):
        if self._by_url is None:
            self._by_url = {it.url: it for it in self.items()}
        return self._by_url.get(url)

    def template(self, name):
        return self.env.get_template(name)
