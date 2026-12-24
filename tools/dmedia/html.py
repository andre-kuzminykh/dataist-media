"""Small HTML toolkit: a tolerant tree with source offsets, and a canonical
token stream used to compare two pages "by meaning".

Why our own parser: migration must cut exact pieces of the original pages
(a component that cannot be expressed in Markdown is kept byte for byte), and
the check must compare the original page with the rebuilt one without caring
about indentation, attribute order, comments or how a character was escaped.
"""
from __future__ import annotations

import html as _html
import json
import re
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
RAW_TEXT = {"script", "style"}
BLOCK = {"html", "head", "body", "main", "article", "section", "header", "footer",
         "nav", "div", "p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "li",
         "figure", "figcaption", "blockquote", "pre", "table", "thead", "tbody",
         "tr", "td", "th", "details", "summary", "aside", "title", "meta", "link",
         "script", "style", "noscript", "video", "iframe", "source", "img", "button",
         "picture", "hr", "br", "form", "label", "input", "select", "option"}


class Node:
    __slots__ = ("tag", "attrs", "children", "parent", "start", "end",
                 "inner_start", "inner_end", "text")

    def __init__(self, tag, attrs=None, parent=None, start=0):
        self.tag = tag            # None for text, "#comment" for comments
        self.attrs = attrs or []  # list of (name, value) in source order
        self.children = []
        self.parent = parent
        self.start = start        # offset of "<" of the start tag
        self.end = None           # offset right after the end tag
        self.inner_start = None
        self.inner_end = None
        self.text = None          # for text/comment nodes: raw source text

    # -- helpers -----------------------------------------------------------
    def get(self, name, default=None):
        for k, v in self.attrs:
            if k == name:
                return v if v is not None else ""
        return default

    @property
    def classes(self):
        return (self.get("class") or "").split()

    def has_class(self, c):
        return c in self.classes

    def elements(self):
        return [c for c in self.children if c.tag not in (None, "#comment")]

    def iter(self):
        yield self
        for c in self.children:
            yield from c.iter()

    def find(self, pred):
        for n in self.iter():
            if n.tag not in (None, "#comment") and pred(n):
                return n
        return None

    def find_all(self, pred):
        return [n for n in self.iter() if n.tag not in (None, "#comment") and pred(n)]

    def text_content(self):
        if self.tag is None:
            return _html.unescape(self.text)
        if self.tag == "#comment":
            return ""
        return "".join(c.text_content() for c in self.children)

    def __repr__(self):
        return f"<Node {self.tag} {self.get('class') or ''}>"


class _Builder(HTMLParser):
    def __init__(self, src):
        super().__init__(convert_charrefs=False)
        self.src = src
        self.line_starts = [0]
        for m in re.finditer("\n", src):
            self.line_starts.append(m.end())
        self.root = Node("#root", start=0)
        self.root.inner_start = 0
        self.stack = [self.root]
        self.errors = 0

    def _off(self):
        line, col = self.getpos()
        return self.line_starts[line - 1] + col

    def handle_starttag(self, tag, attrs):
        start = self._off()
        text = self.get_starttag_text() or ""
        n = Node(tag, attrs, self.stack[-1], start)
        n.inner_start = start + len(text)
        self.stack[-1].children.append(n)
        if tag in VOID or text.endswith("/>"):
            n.end = n.inner_start
            n.inner_end = n.inner_start
        else:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        start = self._off()
        text = self.get_starttag_text() or ""
        n = Node(tag, attrs, self.stack[-1], start)
        n.inner_start = n.inner_end = n.end = start + len(text)
        self.stack[-1].children.append(n)

    def handle_endtag(self, tag):
        off = self._off()
        close = self.src.find(">", off)
        close = len(self.src) if close < 0 else close + 1
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                for j in range(len(self.stack) - 1, i, -1):   # unclosed children
                    n = self.stack[j]
                    n.inner_end = off
                    n.end = off
                    self.errors += 1
                n = self.stack[i]
                n.inner_end = off
                n.end = close
                del self.stack[i:]
                return
        self.errors += 1   # stray end tag: ignored, like a browser would

    def _text(self, data, kind=None):
        off = self._off()
        n = Node(kind, None, self.stack[-1], off)
        n.text = data
        n.end = off + len(data)
        self.stack[-1].children.append(n)

    def handle_data(self, data):
        self._text(data)

    def _ref(self, ref):
        # «S&P 500»: a bare ampersand comes here as well, and it has no ";"
        end = self._off() + len(ref)
        self._text(ref + (";" if self.src[end:end + 1] == ";" else ""))

    def handle_entityref(self, name):
        self._ref("&" + name)

    def handle_charref(self, name):
        self._ref("&#" + name)

    def handle_comment(self, data):
        off = self._off()
        n = Node("#comment", None, self.stack[-1], off)
        n.text = data
        n.end = off + len(data) + 7
        self.stack[-1].children.append(n)

    def handle_decl(self, decl):
        pass

    def unknown_decl(self, data):
        pass


def parse(src: str) -> Node:
    b = _Builder(src)
    b.feed(src)
    if b.rawdata.startswith("&"):      # «…, E&Y» at the very end: Python 3.12 loses the «&»
        b._text(b.rawdata)
        b.rawdata = ""
    b.close()
    end = len(src)
    for n in b.stack[1:]:
        n.inner_end = n.inner_end or end
        n.end = n.end or end
        b.errors += 1
    b.root.end = b.root.inner_end = end
    b.root.text = str(b.errors)   # number of structural errors
    return b.root


def slice_outer(src, n):
    return src[n.start:n.end]


def slice_inner(src, n):
    return src[n.inner_start:n.inner_end]


# ---------------------------------------------------------------------------
# Canonical tokens
# ---------------------------------------------------------------------------
# HTML whitespace only: a no-break space is text, not layout
_WS = re.compile(r"[ \t\n\r\f]+")


def _norm_attr(name, value):
    value = _html.unescape(value) if value is not None else ""
    if name == "class":
        value = " ".join(value.split())
    elif name == "style":
        value = ";".join(p.strip() for p in value.split(";") if p.strip())
    else:
        value = value.strip() if name in ("href", "src") else value
    return value


def _script_text(node):
    raw = "".join(c.text or "" for c in node.children)
    if (node.get("type") or "") == "application/ld+json":
        try:
            return "JSON:" + json.dumps(json.loads(raw), sort_keys=True, ensure_ascii=False)
        except Exception:
            pass
    return _WS.sub(" ", raw).strip(" ")


def tokens(node: Node, out=None):
    """Flatten a subtree into comparable tokens."""
    if out is None:
        out = []
    for c in node.children:
        if c.tag == "#comment":
            continue
        if c.tag is None:
            t = _WS.sub(" ", _html.unescape(c.text))
            if t:
                out.append(("t", t))
            continue
        attrs = tuple(sorted((k, _norm_attr(k, v)) for k, v in c.attrs))
        out.append(("<", c.tag, attrs))
        if c.tag in RAW_TEXT:
            out.append(("raw", _script_text(c)))
        else:
            tokens(c, out)
        if c.tag not in VOID:
            out.append((">", c.tag))
    return out


def canon(node: Node):
    """Tokens with whitespace collapsed and whitespace around block tags removed."""
    toks = tokens(node)
    # merge adjacent text
    merged = []
    for t in toks:
        if t[0] == "t" and merged and merged[-1][0] == "t":
            merged[-1] = ("t", merged[-1][1] + t[1])
        else:
            merged.append(t)
    toks = [("t", _WS.sub(" ", t[1])) if t[0] == "t" else t for t in merged]

    def is_block(t):
        return t[0] in ("<", ">") and t[1] in BLOCK

    res = []
    n = len(toks)
    for i, t in enumerate(toks):
        if t[0] == "t":
            s = t[1]
            if i > 0 and is_block(toks[i - 1]):
                s = s.lstrip(" ")
            if i + 1 < n and is_block(toks[i + 1]):
                s = s.rstrip(" ")
            if i == 0:
                s = s.lstrip(" ")
            if i == n - 1:
                s = s.rstrip(" ")
            if s:
                res.append(("t", s))
        else:
            res.append(t)
    return res


def canon_html(src: str):
    return canon(parse(src))


def first_diff(a, b, context=2):
    """Return a human-readable description of the first difference."""
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            lo = max(0, i - context)
            return {"index": i, "expected": a[lo:i + context + 1], "got": b[lo:i + context + 1]}
    if len(a) != len(b):
        i = min(len(a), len(b))
        return {"index": i, "expected": a[i:i + 3], "got": b[i:i + 3], "length": (len(a), len(b))}
    return None


def esc(s: str, quote=True) -> str:
    return _html.escape(s, quote=quote)
