"""Inline Markdown: **strong**, *em*, `code`, [text](url), hard break "\\" at line end.

Rendering depends on context (which classes a link or code gets), so every
function takes a `ctx` dict:  {"code_class": "inline-code",
"link_attrs": [("target", "_blank"), ("rel", "noopener")]}.
"""
from __future__ import annotations

import html as _html
import re

SPECIAL = set("\\*`[]")


class InlineError(Exception):
    pass


def esc_text(s: str) -> str:
    return _html.escape(s, quote=False)


def esc_attr(s: str) -> str:
    return _html.escape(s, quote=True)


# ---------------------------------------------------------------- render ---
def _find_close(s, i, delim):
    """Index of the closing delimiter for an opening at i (after the opener)."""
    j = i
    n = len(s)
    while j < n:
        ch = s[j]
        if ch == "\\":
            j += 2
            continue
        if ch == "`":
            k = s.find("`", j + 1)
            if k < 0:
                return -1
            j = k + 1
            continue
        if delim == "**":
            if s.startswith("**", j):
                return j
            j += 1
            continue
        # single *
        if s.startswith("**", j):
            k = _find_close(s, j + 2, "**")
            if k < 0:
                return -1
            j = k + 2
            continue
        if ch == "*":
            return j
        j += 1
    return -1


def _find_bracket(s, i):
    depth = 1
    j = i
    while j < len(s):
        ch = s[j]
        if ch == "\\":
            j += 2
            continue
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
            if depth == 0:
                return j
        j += 1
    return -1


def render(s: str, ctx: dict | None = None) -> str:
    ctx = ctx or {}
    out = []
    i = 0
    n = len(s)
    buf = []

    def flush():
        if buf:
            out.append(esc_text("".join(buf)))
            buf.clear()

    while i < n:
        ch = s[i]
        if ch == "\\":
            if i + 1 < n and s[i + 1] == "\n":
                flush()
                out.append("<br>")
                i += 2
                continue
            if i + 1 < n:
                buf.append(s[i + 1])
                i += 2
                continue
            buf.append(ch)
            i += 1
            continue
        if ch == "`":
            k = s.find("`", i + 1)
            if k > i:
                flush()
                cls = ctx.get("code_class", "inline-code")
                attr = f' class="{cls}"' if cls else ""
                out.append(f"<code{attr}>{esc_text(s[i + 1:k])}</code>")
                i = k + 1
                continue
        if s.startswith("**", i):
            k = _find_close(s, i + 2, "**")
            if k > i + 2:
                flush()
                out.append(f"<strong>{render(s[i + 2:k], ctx)}</strong>")
                i = k + 2
                continue
        if ch == "*":
            k = _find_close(s, i + 1, "*")
            if k > i + 1:
                flush()
                out.append(f"<em>{render(s[i + 1:k], ctx)}</em>")
                i = k + 1
                continue
        if ch == "[":
            k = _find_bracket(s, i + 1)
            if k > 0 and k + 1 < n and s[k + 1] == "(":
                m = s.find(")", k + 2)
                # url may contain balanced parentheses
                depth = 1
                j = k + 2
                while j < n:
                    if s[j] == "\\":
                        j += 2
                        continue
                    if s[j] == "(":
                        depth += 1
                    elif s[j] == ")":
                        depth -= 1
                        if depth == 0:
                            break
                    j += 1
                if j < n:
                    flush()
                    url = re.sub(r"\\(.)", r"\1", s[k + 2:j])
                    attrs = "".join(f' {a}="{esc_attr(v)}"' if v is not None else f" {a}"
                                    for a, v in ctx.get("link_attrs", []))
                    out.append(f'<a href="{esc_attr(url)}"{attrs}>{render(s[i + 1:k], ctx)}</a>')
                    i = j + 1
                    continue
        buf.append(ch)
        i += 1
    flush()
    return "".join(out)


# ------------------------------------------------------------- from html ---
def md_escape(t: str, at_start=False) -> str:
    out = []
    for ch in t:
        if ch in SPECIAL:
            out.append("\\" + ch)
        else:
            out.append(ch)
    s = "".join(out)
    return s


def from_nodes(nodes, ctx: dict | None = None) -> str:
    """Convert inline HTML nodes to Markdown. Raises InlineError on anything
    that the renderer would not reproduce."""
    ctx = ctx or {}
    parts = []
    for c in nodes:
        if c.tag == "#comment":
            raise InlineError("comment")
        if c.tag is None:
            parts.append(md_escape(_html.unescape(c.text)))
            continue
        attrs = dict(c.attrs)
        if c.tag in ("strong", "em"):
            if attrs:
                raise InlineError(f"{c.tag} with attrs")
            inner = from_nodes(c.children, ctx)
            if not inner.strip() or inner != inner.strip():
                raise InlineError("emphasis with edge spaces")
            d = "**" if c.tag == "strong" else "*"
            parts.append(f"{d}{inner}{d}")
        elif c.tag == "code":
            want = ctx.get("code_class", "inline-code")
            if (attrs.get("class") or "") != (want or "") or set(attrs) - {"class"}:
                raise InlineError("code attrs")
            if any(x.tag is not None for x in c.children):
                raise InlineError("code with tags")
            txt = _html.unescape("".join(x.text for x in c.children))
            if "`" in txt or not txt:
                raise InlineError("backtick in code")
            parts.append(f"`{txt}`")
        elif c.tag == "a":
            href = attrs.pop("href", None)
            if href is None:
                raise InlineError("a without href")
            want = dict(ctx.get("link_attrs", []))
            if attrs != {k: (v if v is not None else None) for k, v in want.items()}:
                raise InlineError(f"link attrs {attrs} != {want}")
            label = from_nodes(c.children, ctx)
            url = _html.unescape(href)
            if any(ch in url for ch in " \n") or url.count("(") != url.count(")"):
                raise InlineError("url needs escaping")
            parts.append(f"[{label}]({url})")
        elif c.tag == "br":
            parts.append("\\\n")
        else:
            raise InlineError(f"tag {c.tag}")
    return "".join(parts)
