"""What a reader and a search robot get from a page: every text, link, picture,
meta tag and JSON-LD block, with no knowledge of templates or Markdown.

A second opinion for the verification. The migration reads pages with
dmedia.html; an error there is the same on both sides of a comparison made
with it and stays unseen (once «S&P 500» became «S&P; 500» that way). This
module shares no code with it: Python's own parser, entities as in a browser."""
from __future__ import annotations

import collections
import json
import re
from html.parser import HTMLParser

ATTRS = ("href", "src", "srcset", "poster", "alt", "datetime", "data-src")
_WS = re.compile(r"[ \t\n\r\f]+")


class _Reader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = collections.Counter()
        self.skip = None
        self.ld = self.title = False
        self.buf = []

    def flush(self):
        """The text up to a tag. The parser gives «p < 0.001» in pieces."""
        text = _WS.sub(" ", "".join(self.buf)).strip(" ")
        self.buf.clear()
        if text:
            self.out["title" if self.title else "text", text] += 1

    def handle_starttag(self, tag, attrs):
        self.flush()
        a = dict(attrs)
        if tag == "script":
            self.ld = a.get("type") == "application/ld+json"
        if tag in ("script", "style"):
            self.skip = tag
        self.title = tag == "title"
        if tag == "meta":
            self.out["meta", a.get("name") or a.get("property") or a.get("charset") or a.get("http-equiv"), a.get("content")] += 1
        elif tag == "link":
            self.out["link", a.get("rel"), a.get("hreflang"), a.get("href")] += 1
        else:
            for k in ATTRS:
                if a.get(k):
                    self.out[k, a[k].strip()] += 1

    def handle_endtag(self, tag):
        self.flush()
        if tag == self.skip:
            self.skip = None
        self.title = False

    def handle_data(self, data):
        if self.skip:
            if self.ld and data.strip():
                try:
                    data = json.dumps(json.loads(data), sort_keys=True, ensure_ascii=False)
                except ValueError:
                    pass
                self.out["ld", data] += 1
            return
        self.buf.append(data)


def facts(src: str) -> collections.Counter:
    r = _Reader()
    # one old page has a stray quote before the doctype
    r.feed(src[max(src.lower().find("<!doctype"), 0):])
    r.close()
    r.flush()
    return r.out


# what the current template has instead of the older ones (nrnm-news 2, 3)
_RAW = "https://raw.githubusercontent.com/andre-kuzminykh/dataist/refs/heads/main/"
LOST = {
    ("meta", "generator", "nrnm-news 2"), ("meta", "generator", "nrnm-news 3"),
    ("text", "Tech"), ("href", "/?cat=tech"),
    ("src", "https://unpkg.com/lucide@latest"), ("src", "https://cdn.tailwindcss.com"),
    ("link", "icon", None, _RAW + "favicon.png"), ("link", "apple-touch-icon", None, _RAW + "favicon.png"),
    ("text", "Telegram"),              # the label of the link to X on English pages
    ("text", "Каждый день отбираем важные новости об ИИ, роботах и метавселенных и рассказываем главное — "
             "без хайпа и воды. Если хотите понимать, что происходит в ИИ раньше остальных, — подписывайтесь."),
}
GAINED = {
    ("meta", "generator", "nrnm-news 4"),
    ("src", "https://unpkg.com/lucide@1.31.0"), ("link", "stylesheet", None, "/static/css/tailwind.css"),
    ("link", "icon", None, "https://dataist.ai/favicon.png"),
    ("link", "apple-touch-icon", None, "https://dataist.ai/favicon.png"),
}
# the author in JSON-LD: a nickname before, the publisher now
OLD_AUTHOR = {"@type": "Person", "name": "@neuronium_ai"}
NEW_AUTHOR = {"@type": "Organization", "@id": "https://dataist.ai/#organization", "name": "Dataist",
              "url": "https://dataist.ai/"}


def _new_author(fact):
    if fact[0] == "ld":
        try:
            d = json.loads(fact[1])
        except ValueError:
            return fact
        if isinstance(d, dict) and d.get("author") == OLD_AUTHOR:
            return "ld", json.dumps(dict(d, author=NEW_AUTHOR), sort_keys=True, ensure_ascii=False)
    return fact


def changes(old: str, new: str, ui: dict | None = None):
    """(lost, gained): facts that differ. With ui (the texts of the template
    in the language of the page) the changes of the template do not count."""
    a, b = facts(old), facts(new)
    if ui:
        a = collections.Counter({_new_author(k): v for k, v in a.items()})
    lost, gained = a - b, b - a
    if ui:
        own = {("text", ui[k]) for k in ("cta_head", "cta_text", "cta_tagline", "cta_button", "channel_label")}
        own |= {("href", ui["channel_url"])} | GAINED
        lost = collections.Counter({k: v for k, v in lost.items() if k not in LOST})
        gained = collections.Counter({k: v for k, v in gained.items() if k not in own})
    return lost, gained
