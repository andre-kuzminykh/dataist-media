"""Article body: Markdown dialect <-> HTML.

The body is plain Markdown with a few fenced blocks for things Markdown has
no words for (figures, video, cards, small infographics). See CONTENT.md.

    Text paragraph with **bold**, *italic*, `code` and [links](https://…).

    ## Heading            → starts a new section
    ### Subheading
    ---                   → starts a new section without a heading
    - item / 1. item      → lists
    > quote               → quote

    ```figure             ```video            ```cards [numbered]
    src: fig_0.jpg        embed: https://…     - **Term.** text
    caption: …            source: "…"
    ```                   ```                  ```

    ```facts cols=2       ```compare           ```chips       ```steps cols=2
    12 мес | рост         До | текст           a | b | c      Шаг 1
    ```                   ```                  ```            ```

    ```prompt Промт       → a prompt or code box; the word(s) after ``` prompt are
    text as is              its heading, the lines are shown as they are
    ```

    ```html               → kept exactly as written (anything else)
    ```

A fence with the word `outside` (```video outside) stands between sections,
not inside one.
"""
from __future__ import annotations

import html as _html
import re

import yaml

from . import inline
from .html import canon, esc, parse, slice_outer

FENCE_RE = re.compile(r"^```([a-z]+)?(.*)$")
WS = " \t\r\n"  # HTML whitespace; a no-break space is text


# ------------------------------------------------------------- profiles ---
def _a(*pairs):
    return list(pairs)


NEWS = {
    "name": "news",
    "sectioned": True,
    "p": "<p>{}</p>",
    "h2": "<h2>{}</h2>",
    "h3": "<h3>{}</h3>",
    "inline": {"code_class": "inline-code", "link_attrs": []},
    "quote": '<blockquote class="border-l-4 border-cyber-orange pl-5 my-6 italic opacity-90">{}</blockquote>',
    "ul": "<ul>{}</ul>",
    "ol": "<ol>{}</ol>",
    "li": "<li>{}</li>",
    "fig_class": "my-10 md:my-14 fade-in max-w-4xl mx-auto w-full",
    "fig_inner": "arxiv-chart flex flex-col items-center",
    "fig_img": "w-full object-contain rounded-lg",
    "fig_cap": "text-sm md:text-base text-gray-800 dark:text-gray-300 mt-5 text-center font-mono max-w-3xl leading-relaxed",
    "fig_src": "text-xs md:text-sm text-gray-500 dark:text-gray-400 mt-2 text-center font-mono",
    "fig_src_link": _a(("target", "_blank"), ("rel", "noopener nofollow"), ("class", "underline hover:no-underline")),
    "vid_src_link": _a(("target", "_blank"), ("rel", "noopener nofollow")),
    "recent_link": _a(("style", "color:#7c4df0;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:3px")),
}

PROFILES = {"news": NEWS}


class Unsupported(Exception):
    pass


# ---------------------------------------------------------------- utils ---
def _q(v: str) -> str:
    """YAML scalar: plain when safe, otherwise JSON-style double quotes."""
    if v == "" or v != v.strip() or re.search(r'[:#\[\]{},&*!|>\'"%@`\\\n]', v) or \
            v.lower() in ("yes", "no", "true", "false", "null", "on", "off", "~") or \
            re.match(r"^[-?\d.+]", v):
        import json
        return json.dumps(v, ensure_ascii=False)
    return v


def _media_url(src: str, page) -> str:
    """Relative file name → absolute URL of the file in the page's folder."""
    if re.match(r"^(https?:)?//", src) or src.startswith("/"):
        return src if not src.startswith("/") or src.startswith("//") else page["site"] + src
    return page["site"] + page["url"] + src


def _media_src(url: str, page) -> str:
    base = page["site"] + page["url"]
    if url.startswith(base) and "/" not in url[len(base):]:
        return url[len(base):]
    return url


def _rows(body):
    return [ln for ln in body.split("\n") if ln.strip()]


def _cells(line):
    parts = re.split(r"(?<!\\) \| ", line)
    return [p.replace("\\|", "|") for p in parts]


def _cell_md(s):
    return s.replace("|", "\\|")


# ------------------------------------------------------------- md → html ---
def parse_md(text: str):
    """Markdown → list of blocks. Sections are made by render()."""
    lines = text.split("\n")
    blocks = []
    i = 0
    n = len(lines)
    para = []

    def end_para():
        if para:
            blocks.append({"t": "p", "md": "\n".join(para)})
            para.clear()

    while i < n:
        ln = lines[i]
        m = FENCE_RE.match(ln)
        if ln.startswith("```") and m:
            end_para()
            kind = m.group(1) or "html"
            args = m.group(2).split()
            body = []
            i += 1
            while i < n and lines[i] != "```":
                body.append(lines[i])
                i += 1
            i += 1
            blocks.append({"t": "fence", "kind": kind, "args": args, "body": "\n".join(body)})
            continue
        if not ln.strip():
            end_para()
            i += 1
            continue
        if para and not para[-1].endswith("\\"):
            # a paragraph goes on until an empty line, unless a block starts
            if not (ln.startswith("## ") or ln.startswith("### ") or ln == "---"):
                para.append(ln)
                i += 1
                continue
        elif para:
            para.append(ln)
            i += 1
            continue
        end_para()
        if ln.startswith("### "):
            blocks.append({"t": "h3", "md": ln[4:]})
        elif ln.startswith("## "):
            blocks.append({"t": "h2", "md": ln[3:]})
        elif ln == "---":
            blocks.append({"t": "break"})
        elif re.match(r"^(- |\d+\. )", ln):
            ordered = not ln.startswith("- ")
            items = []
            while i < n and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]))
                i += 1
            blocks.append({"t": "ol" if ordered else "ul", "items": items})
            continue
        elif ln.startswith("> "):
            q = []
            while i < n and lines[i].startswith("> "):
                q.append(lines[i][2:])
                i += 1
            blocks.append({"t": "quote", "md": "\n".join(q)})
            continue
        else:
            para.append(ln)
        i += 1
    end_para()
    return blocks


def render_block(b, page, prof):
    ictx = prof["inline"]
    t = b["t"]
    if t == "p":
        return prof["p"].format(inline.render(b["md"], ictx))
    if t in ("h2", "h3"):
        return prof[t].format(inline.render(b["md"], ictx))
    if t == "quote":
        return prof["quote"].format(inline.render(b["md"], ictx))
    if t in ("ul", "ol"):
        return prof[t].format("".join(prof["li"].format(inline.render(x, ictx)) for x in b["items"]))
    if t == "fence":
        return render_fence(b, page, prof)
    raise ValueError(t)


def render_fence(b, page, prof):
    kind, args, body = b["kind"], b["args"], b["body"]
    ictx = prof["inline"]
    if kind == "html":
        return body
    opts = dict(a.split("=", 1) for a in args if "=" in a)
    if kind in ("figure", "video"):
        d = yaml.safe_load(body) or {}
        if kind == "figure":
            return _render_figure(d, page, prof)
        return _render_video(d, page, prof)
    if kind == "cards":
        out = []
        numbered = "numbered" in args
        for row in _rows(body):
            m = re.match(r"^(\d+)\. (.*)$", row) if numbered else re.match(r"^- (.*)$", row)
            if numbered:
                num, txt = m.group(1), m.group(2)
                out.append(f'<div class="tech-card tech-num rounded-xl px-5 py-3 mb-2"><span class="ig-num">{num}</span>'
                           f'<span class="text-sm">{inline.render(txt, ictx)}</span></div>')
            else:
                out.append(f'<div class="tech-card rounded-xl px-5 py-3 mb-2"><span class="text-sm">'
                           f'{inline.render(m.group(1), ictx)}</span></div>')
        return "\n".join(out)
    if kind == "facts":
        style = f' style="--cols:{opts["cols"]}"' if "cols" in opts else ""
        items = "".join(f'<div class="ig-fact"><span class="ig-big">{inline.render(a, ictx)}</span>'
                        f'<span class="ig-sub">{inline.render(b2, ictx)}</span></div>'
                        for a, b2 in (_cells(r) for r in _rows(body)))
        return f'<div class="ig ig-facts"{style}>{items}</div>'
    if kind == "compare":
        items = "".join(f'<div class="ig-col"><span class="ig-hd">{inline.render(a, ictx)}</span>'
                        f'<span class="ig-tx">{inline.render(b2, ictx)}</span></div>'
                        for a, b2 in (_cells(r) for r in _rows(body)))
        return f'<div class="ig ig-compare">{items}</div>'
    if kind == "chips":
        items = "".join(f'<span class="ig-chip">{inline.render(c, ictx)}</span>' for c in _cells(body.strip()))
        return f'<div class="ig ig-chips">{items}</div>'
    if kind == "steps":
        style = f' style="--cols:{opts["cols"]}"' if "cols" in opts else ""
        items = "".join(f'<div class="ig-step"><span class="ig-num">{k + 1}</span><span class="ig-lb">{inline.render(r, ictx)}</span></div>'
                        for k, r in enumerate(_rows(body)))
        return f'<div class="ig ig-steps"{style}>{items}</div>'
    if kind == "prompt":
        head = " ".join(a for a in args if a != "outside")
        code = _html.escape(body, quote=False)
        return (f'<div class="prompt-box"><div class="prompt-box__head">{esc(head, quote=False)}</div>'
                f'<pre><code>{code}</code></pre></div>')
    if kind == "recent":
        c = dict(ictx, link_attrs=prof["recent_link"])
        return f'<p class="recent-note">{inline.render(body, c)}</p>'
    raise ValueError(f"unknown block ```{kind}")


def _render_figure(d, page, prof):
    src = _media_url(str(d["src"]), page)
    if d.get("kind", "image" if not src.endswith((".mp4", ".webm", ".mov")) else "video") == "video":
        pre = d.get("preload", "metadata")
        media = (f'<video src="{esc(src)}" class="{prof["fig_img"]}" autoplay loop muted playsinline'
                 f' preload="{esc(pre)}"></video>')
    else:
        alt = d.get("alt", inline_text(d.get("caption", "")))
        media = f'<img src="{esc(src)}" alt="{esc(alt)}" class="{prof["fig_img"]}">'
    cap = ""
    if d.get("caption") is not None:
        cap = f'<p class="{prof["fig_cap"]}">{inline.render(str(d["caption"]), prof["inline"])}</p>'
    srcp = ""
    if d.get("source"):
        c = dict(prof["inline"], link_attrs=prof["fig_src_link"])
        srcp = f'<p class="{prof["fig_src"]}">{inline.render(str(d["source"]), c)}</p>'
    return (f'<figure class="{prof["fig_class"]}"><div class="{prof["fig_inner"]}">'
            f'{media}{cap}{srcp}</div></figure>')


def _render_video(d, page, prof):
    if d.get("embed"):
        title = d.get("title", "видео" if page.get("lang") == "ru" else "video")
        player = (f'<iframe src="{esc(d["embed"])}" class="vid-player" loading="lazy" '
                  f'referrerpolicy="strict-origin-when-cross-origin" '
                  f'allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen '
                  f'title="{esc(str(title))}"></iframe>')
    else:
        poster = f' poster="{esc(d["poster"])}"' if d.get("poster") else ""
        src = _media_url(str(d["src"]), page)
        player = (f'<video controls preload="metadata" playsinline{poster} class="vid-player">'
                  f'<source src="{esc(src)}" type="video/mp4"></video>')
    cap = f'<p class="vid-cap">{inline.render(str(d["caption"]), prof["inline"])}</p>' if d.get("caption") else ""
    srcp = ""
    if d.get("source"):
        c = dict(prof["inline"], link_attrs=prof["vid_src_link"])
        srcp = f'<p class="vid-src">{inline.render(str(d["source"]), c)}</p>'
    return f'<figure class="vid"><div class="vid-box">{player}</div>{cap}{srcp}</figure>'


def inline_text(md: str) -> str:
    """Plain text of an inline Markdown string (for alt attributes)."""
    return _html.unescape(re.sub(r"<[^>]+>", "", inline.render(md, {})))


def render(text: str, page: dict, profile="news") -> str:
    prof = PROFILES[profile]
    blocks = parse_md(text)
    out = []
    cur = None

    def close():
        nonlocal cur
        if cur is not None:
            out.append("<section>\n" + "\n".join(cur) + "\n</section>")
            cur = None

    for b in blocks:
        if b["t"] == "break":
            close()
            cur = []
            continue
        if b["t"] == "fence" and "outside" in b["args"]:
            close()
            out.append(render_fence(b, page, prof))
            continue
        if b["t"] == "h2":
            close()
            cur = [render_block(b, page, prof)]
            continue
        if cur is None:
            cur = []
        cur.append(render_block(b, page, prof))
    close()
    return "\n".join(out)


# ------------------------------------------------------------ html → md ---
def _same(src_html, rendered):
    return canon(parse(src_html)) == canon(parse(rendered))


def _block_to_md(src, node, page, prof):
    """One HTML block → Markdown, or raise Unsupported."""
    ictx = prof["inline"]
    tag, cls = node.tag, node.classes
    attrs = dict(node.attrs)

    def inl(n, ctx=None):
        try:
            md = inline.from_nodes(n.children, ctx or ictx)
        except inline.InlineError as e:
            raise Unsupported(str(e))
        md = re.sub(r"[ \t\r\n]+", " ", md.replace("\\\n", "\x00")).replace("\x00", "\\\n").strip(WS)
        return md

    def guard_lines(md):
        out = []
        for ln in md.split("\n"):
            if re.match(r"^(#|```|---|> |- |\d+\. )", ln):
                ln = "\\" + ln if not re.match(r"^\d", ln) else re.sub(r"^(\d+)\.", r"\1\\.", ln)
            out.append(ln)
        return "\n".join(out)

    if tag == "p" and not attrs:
        md = guard_lines(inl(node))
        if not md:
            raise Unsupported("empty p")
        return md
    if tag in ("h2", "h3") and not attrs:
        md = inl(node)
        if "\n" in md or not md:
            raise Unsupported("heading")
        return ("## " if tag == "h2" else "### ") + md
    if tag == "blockquote":
        md = inl(node)
        return "\n".join("> " + ln for ln in md.split("\n"))
    if tag in ("ul", "ol") and not attrs:
        items = []
        for k, li in enumerate(node.elements()):
            if li.tag != "li" or li.attrs:
                raise Unsupported("list item")
            md = inl(li)
            if "\n" in md:
                raise Unsupported("multiline li")
            items.append(("- " if tag == "ul" else f"{k + 1}. ") + md)
        return "\n".join(items)
    if tag == "figure" and "vid" in cls:
        return _video_to_md(node, page, prof)
    if tag == "figure":
        return _figure_to_md(node, page, prof)
    if tag == "div" and "tech-card" in cls:
        raise Unsupported("card handled by grouping")
    if tag == "div" and "ig" in cls:
        kind = next((c[3:] for c in cls if c.startswith("ig-")), None)
        style = attrs.get("style")
        cols = None
        if style:
            m = re.match(r"^--cols:(\d+)$", style.strip())
            if not m:
                raise Unsupported("ig style")
            cols = m.group(1)
        head = f"```{kind}" + (f" cols={cols}" if cols else "")
        rows = []
        if kind in ("facts", "compare"):
            a, b2 = ("ig-big", "ig-sub") if kind == "facts" else ("ig-hd", "ig-tx")
            for it in node.elements():
                sp = it.elements()
                if len(sp) != 2:
                    raise Unsupported("ig row")
                rows.append(f"{_cell_md(inl(sp[0]))} | {_cell_md(inl(sp[1]))}")
        elif kind == "chips":
            rows.append(" | ".join(_cell_md(inl(sp)) for sp in node.elements()))
        elif kind == "steps":
            for it in node.elements():
                sp = it.elements()
                if len(sp) != 2:
                    raise Unsupported("ig step")
                rows.append(_cell_md(inl(sp[1])))
        else:
            raise Unsupported(f"ig {kind}")
        return head + "\n" + "\n".join(rows) + "\n```"
    if tag == "div" and cls == ["prompt-box"] and len(attrs) == 1:
        kids = node.elements()
        if len(kids) != 2 or kids[0].tag != "div" or kids[0].classes != ["prompt-box__head"] or kids[1].tag != "pre":
            raise Unsupported("prompt shape")
        code = kids[1].elements()
        if len(code) != 1 or code[0].tag != "code" or code[0].attrs or kids[1].attrs:
            raise Unsupported("prompt code")
        if any(c.tag not in (None,) for c in code[0].children) or any(c.tag for c in kids[0].children):
            raise Unsupported("prompt markup")
        head = kids[0].text_content()
        text = code[0].text_content()
        if "\n```" in "\n" + text or "\n" in head or head != head.strip():
            raise Unsupported("prompt text")
        return "```prompt " + head + "\n" + text + "\n```"
    if tag == "p" and cls == ["recent-note"]:
        c = dict(ictx, link_attrs=prof["recent_link"])
        return "```recent\n" + inl(node, c) + "\n```"
    raise Unsupported(f"{tag}.{'.'.join(cls)}")


def _figure_to_md(node, page, prof):
    inner = node.elements()
    if len(inner) != 1 or not inner[0].has_class("arxiv-chart"):
        raise Unsupported("figure shape")
    kids = inner[0].elements()
    if not kids:
        raise Unsupported("empty figure")
    media = kids[0]
    d = {}
    if media.tag == "img":
        d["src"] = _media_src(media.get("src", ""), page)
        alt = media.get("alt")
    elif media.tag == "video":
        d["src"] = _media_src(media.get("src", ""), page)
        if media.get("preload", "metadata") != "metadata":
            d["preload"] = media.get("preload")
        alt = None
    else:
        raise Unsupported("figure media")
    for p in kids[1:]:
        if p.tag != "p":
            raise Unsupported("figure child")
        if "mt-5" in p.classes:
            d["caption"] = inline.from_nodes(p.children, prof["inline"]).strip(WS)
        elif "mt-2" in p.classes:
            d["source"] = inline.from_nodes(p.children, dict(prof["inline"], link_attrs=prof["fig_src_link"])).strip(WS)
        else:
            raise Unsupported("figure p")
    if alt is not None:
        cap_txt = inline_text(d.get("caption", "")) if "caption" in d else ""
        if alt != cap_txt:
            d["alt"] = alt
    keys = ["src", "alt", "caption", "source", "preload"]
    return "```figure\n" + "\n".join(f"{k}: {_q(str(d[k]))}" for k in keys if k in d) + "\n```"


def _video_to_md(node, page, prof):
    kids = node.elements()
    if not kids or not kids[0].has_class("vid-box"):
        raise Unsupported("video shape")
    pl = kids[0].elements()
    if len(pl) != 1:
        raise Unsupported("video player")
    pl = pl[0]
    d = {}
    if pl.tag == "iframe":
        d["embed"] = pl.get("src")
        d["title"] = pl.get("title")
    elif pl.tag == "video":
        srcs = pl.elements()
        if len(srcs) != 1 or srcs[0].tag != "source":
            raise Unsupported("video sources")
        d["src"] = _media_src(srcs[0].get("src", ""), page)
        if pl.get("poster"):
            d["poster"] = pl.get("poster")
    else:
        raise Unsupported("player tag")
    for p in kids[1:]:
        if p.tag == "p" and p.classes == ["vid-cap"]:
            d["caption"] = inline.from_nodes(p.children, prof["inline"]).strip(WS)
        elif p.tag == "p" and p.classes == ["vid-src"]:
            d["source"] = inline.from_nodes(p.children, dict(prof["inline"], link_attrs=prof["vid_src_link"])).strip(WS)
        else:
            raise Unsupported("video child")
    keys = ["embed", "src", "poster", "title", "caption", "source"]
    return "```video\n" + "\n".join(f"{k}: {_q(str(d[k]))}" for k in keys if k in d) + "\n```"


def _cards_to_md(src, nodes, prof):
    numbered = nodes[0].has_class("tech-num")
    rows = []
    for k, n in enumerate(nodes):
        sp = n.elements()
        if numbered:
            if len(sp) != 2 or sp[0].classes != ["ig-num"]:
                raise Unsupported("card num")
            num = sp[0].text_content().strip()
            body = sp[1]
        else:
            if len(sp) != 1:
                raise Unsupported("card")
            body = sp[0]
            num = None
        try:
            md = inline.from_nodes(body.children, prof["inline"])
        except inline.InlineError as e:
            raise Unsupported(str(e))
        md = re.sub(r"[ \t\r\n]+", " ", md).strip(WS)
        rows.append(f"{num}. {md}" if numbered else f"- {md}")
    return "```cards" + (" numbered" if numbered else "") + "\n" + "\n".join(rows) + "\n```"


def to_md(src: str, container, page: dict, profile="news", stats=None):
    """Convert the children of `container` (the body region) to Markdown.

    Every block is rendered back and compared with the original; a block that
    does not come back identical is stored as ```html with its exact source.
    Returns (markdown, list_of_raw_block_kinds)."""
    prof = PROFILES[profile]
    out = []
    raws = []
    first_section = True

    def emit_blocks(children, outside=False):
        kids = [c for c in children if c.tag not in (None, "#comment")]
        # text directly inside the container would be lost
        for c in children:
            if c.tag is None and c.text.strip():
                raise Unsupported("bare text")
        i = 0
        while i < len(kids):
            n = kids[i]
            if n.tag == "div" and n.has_class("tech-card"):
                j = i
                numbered = n.has_class("tech-num")
                while j < len(kids) and kids[j].tag == "div" and kids[j].has_class("tech-card") \
                        and kids[j].has_class("tech-num") == numbered:
                    j += 1
                group = kids[i:j]
                orig = "".join(slice_outer(src, g) for g in group)
                try:
                    md = _cards_to_md(src, group, prof)
                    if not _same(orig, render_fence(parse_md(md)[0], page, prof)):
                        raise Unsupported("cards differ")
                    out.append(md)
                except Unsupported:
                    for g in group:
                        out.append("```html" + (" outside" if outside else "") + "\n" + slice_outer(src, g) + "\n```")
                        raws.append("tech-card")
                i = j
                continue
            orig = slice_outer(src, n)
            try:
                md = _block_to_md(src, n, page, prof)
                blocks = parse_md(md)
                if len(blocks) != 1:
                    raise Unsupported("splits")
                b = blocks[0]
                if outside:
                    if b["t"] != "fence":
                        raise Unsupported("outside non-fence")
                    md = md.replace("\n", " outside\n", 1)
                    b["args"].append("outside")
                if not _same(orig, render_block(b, page, prof)):
                    raise Unsupported("differs")
                out.append(md)
            except (Unsupported, yaml.YAMLError, KeyError, ValueError, inline.InlineError) as e:
                if "\n```" in orig or orig.startswith("```"):
                    raise Unsupported("fence inside raw html")
                out.append("```html" + (" outside" if outside else "") + "\n" + orig + "\n```")
                raws.append(f"{n.tag}.{'.'.join(n.classes)[:40]}")
            i += 1

    kids = [c for c in container.children if c.tag not in ("#comment",)]
    for c in kids:
        if c.tag is None:
            if c.text.strip():
                raise Unsupported("bare text in body")
            continue
        if c.tag == "section" and not c.attrs:
            els = c.elements()
            heading = els and els[0].tag == "h2"
            # a section without a heading starts with ---; the very first one
            # needs no marker unless it is empty
            if not heading and (not first_section or not els):
                out.append("---")
            emit_blocks(c.children)
            first_section = False
        else:
            emit_blocks([c], outside=True)
            # after an outside block the next headless section needs no marker:
            first_section = True
    md = "\n\n".join(out).strip() + "\n"
    return md, raws
