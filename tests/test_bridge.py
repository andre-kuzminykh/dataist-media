"""sync.py and publish.py on two small repositories made of real materials.

    python -m unittest discover -s tests"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from dmedia import content, facts, inline, news  # noqa: E402
from dmedia.html import parse  # noqa: E402
from dmedia.newspage import slots  # noqa: E402
from dmedia.site import Site  # noqa: E402
from sync import Virtual  # noqa: E402

PAGE = """<!DOCTYPE html>
<html lang="ru"><head><title>Обзор</title><meta property="og:title" content="Обзор {n}"></head>
<body><h1>Обзор {n}</h1>
<p>Первый абзац.</p>
<p>Второй абзац.</p>
<p>Третий абзац.</p></body></html>
"""


def pick(n):
    """The newest Russian news without links to others."""
    out = []
    base = os.path.join(ROOT, "content", "news")
    for slug in sorted(os.listdir(base)):
        p = os.path.join(base, slug, "index.md")
        if os.path.exists(p):
            fm, _ = content.read(p)
            if fm.get("lang") == "ru" and "category" in fm and "index" not in fm and "topics" not in fm:
                out.append((fm["published_at"], slug))
    return [s for _, s in sorted(out)[-n:]]


class Bridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.slugs = pick(3)

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)
        self.m = os.path.join(self.tmp, "media")
        self.d = os.path.join(self.tmp, "dataist")
        self.bare = os.path.join(self.tmp, "dataist.git")
        for part in ("tools", "theme", "data"):
            shutil.copytree(os.path.join(ROOT, part), os.path.join(self.m, part),
                            ignore=shutil.ignore_patterns("__pycache__", "legacy"))
        for s in self.slugs:
            fm, body = content.read(os.path.join(ROOT, "content/news", s, "index.md"))
            fm.pop("related", None)
            content.write(os.path.join(self.m, "content/news", s, "index.md"), fm, body)
            self.put(self.m, f"content/news/{s}/cover.jpg", "cover of " + s)
        self.put(self.m, "content/research/a/page.html", PAGE.format(n=1))
        content.write(os.path.join(self.m, "content/research/a/index.md"),
                      {"layout": "page", "lang": "ru", "title": "Обзор 1",
                       "lists": {"papers.json": {"date": "2026-12-01", "title": "Обзор 1"}}})
        self.put(self.m, "content/pics/x.png", "png")
        self.put(self.m, "editor/rules/article.md", "правило\n")
        self.run_(self.m, "build.py")
        shutil.copytree(os.path.join(self.m, "_site"), self.d)      # not hard links
        self.put(self.d, "editor_rules/article.md", "правило\n")
        self.git(self.d, "init", "-q", "-b", "main")
        self.commit(self.d)
        subprocess.run(["git", "clone", "-q", "--bare", self.d, self.bare], check=True)
        self.git(self.d, "remote", "add", "origin", self.bare)
        self.git(self.d, "fetch", "-q", "origin")
        self.put(self.m, "migration/synced.json", json.dumps({"dataist": self.head(self.d)}))
        self.git(self.m, "init", "-q", "-b", "main")
        self.commit(self.m)

    # --- helpers
    def put(self, root, path, text):
        p = os.path.join(root, path)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)

    def get(self, root, path):
        with open(os.path.join(root, path), encoding="utf-8") as f:
            return f.read()

    def edit(self, root, path, a, b):
        t = self.get(root, path)
        self.assertIn(a, t)
        self.put(root, path, t.replace(a, b))

    def git(self, root, *args):
        return subprocess.run(["git", "-C", root, "-c", "user.name=t", "-c", "user.email=t@t", *args],
                              check=True, capture_output=True, text=True).stdout.strip()

    def head(self, root, ref="HEAD"):
        return self.git(root, "rev-parse", ref)

    def commit(self, root):
        if os.path.isdir(os.path.join(root, "tools")):
            self.put(root, ".gitignore", "_site/\n__pycache__/\n")
        self.git(root, "add", "-A")
        self.git(root, "commit", "-q", "--allow-empty", "-m", "x")

    def run_(self, root, tool, *args, code=0):
        env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t",
               "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@t"}
        env.pop("GITHUB_STEP_SUMMARY", None)
        r = subprocess.run([sys.executable, os.path.join(root, "tools", tool), *args],
                           capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, code, r.stdout + r.stderr)
        return r.stdout

    def sync(self, code=0):
        out = self.run_(self.m, "sync.py", self.d, code=code)
        self.commit(self.m)
        return out

    def publish(self, *args, code=0):
        if self.git(self.d, "log", "--format=%H", "origin/main..HEAD"):
            self.git(self.d, "push", "-q", "origin", "HEAD:main")
        out = self.run_(self.m, "publish.py", self.d, "--push", *args, code=code)
        self.git(self.d, "fetch", "-q", "origin")
        self.git(self.d, "reset", "-q", "--hard", "origin/main")
        return out

    def md(self, i):
        return f"content/news/{self.slugs[i]}/index.md"

    def title(self, i):
        return content.read(os.path.join(self.m, self.md(i)))[0]["title"]

    def retitle_page(self, i, new, old=None):
        """What a generator tool does: the title everywhere in the finished page."""
        import html
        s, old = self.slugs[i], old or self.title(i)
        p = os.path.join(self.d, "news", s, "index.html")
        t = self.get(self.d, f"news/{s}/index.html")
        for a, b in ((html.escape(old), html.escape(new)), (html.escape(old, quote=False), html.escape(new, quote=False)),
                     (json.dumps(old)[1:-1], json.dumps(new)[1:-1]), (old, new)):
            t = t.replace(a, b)
        with open(p, "w", encoding="utf-8") as f:
            f.write(t)
        for path in (f"news/{s}/meta.json", "news/index.json"):
            data = json.loads(self.get(self.d, path))
            for e in data if isinstance(data, list) else [data]:
                if e["title"] == old:
                    e["title"] = new
            self.put(self.d, path, json.dumps(data, ensure_ascii=False, indent=2))

    # --- tests
    def test_nothing_changed(self):
        self.assertIn("nothing new", self.sync())
        self.assertIn("0 pages, 0 other files, 0 deleted", self.publish())

    def test_new_changed_and_deleted_in_dataist(self):
        s = self.slugs[0]
        before = self.get(self.m, self.md(0))
        # the news leaves dataist …
        shutil.rmtree(os.path.join(self.d, "news", s))
        lst = json.loads(self.get(self.d, "news/index.json"))
        self.put(self.d, "news/index.json", json.dumps([e for e in lst if e["slug"] != s], ensure_ascii=False, indent=2))
        self.put(self.d, "editor_rules/article.md", "правило\nновое правило\n")
        self.commit(self.d)
        self.sync()
        self.assertFalse(os.path.exists(os.path.join(self.m, "content/news", s)))
        self.assertIn("новое", self.get(self.m, "editor/rules/article.md"))
        # … and comes back as a new one
        self.git(self.d, "revert", "--no-edit", "HEAD")
        self.put(self.d, "news/" + self.slugs[1] + "/cover.jpg", "another cover")
        self.commit(self.d)
        self.sync()
        self.assertEqual(self.get(self.m, self.md(0)), before)
        self.assertEqual(self.get(self.m, f"content/news/{self.slugs[1]}/cover.jpg"), "another cover")
        self.assertIn("0 pages, 0 other files, 0 deleted", self.publish())

    def test_edit_here_goes_out_and_does_not_come_back(self):
        old = self.title(0)
        self.edit(self.m, self.md(0), old, "Новый заголовок")
        self.edit(self.m, "content/research/a/page.html", "Второй абзац.", "Второй абзац, исправлен.")
        self.commit(self.m)
        out = self.publish()
        self.assertIn("2 pages", out)
        self.assertIn("Новый заголовок", self.get(self.d, f"news/{self.slugs[0]}/index.html"))
        self.assertIn("Новый заголовок", self.get(self.d, "news/index.json"))
        self.assertIn("исправлен", self.get(self.d, "research/a/index.html"))
        mine = self.get(self.m, self.md(0))
        self.assertIn("0 materials", self.sync())
        self.assertEqual(self.get(self.m, self.md(0)), mine)
        self.assertIn("0 pages, 0 other files, 0 deleted", self.publish())

    def test_theme_change_repaints_all_news(self):
        self.edit(self.m, "theme/layouts/news.html", "</body>", "<!-- c --><p>Новый подвал</p></body>")
        self.commit(self.m)
        self.assertIn("3 pages, 0 other files, 0 deleted", self.publish())
        self.assertIn("0 materials", self.sync())

    def test_edits_on_both_sides(self):
        # different places: both stay
        fm, body = content.read(os.path.join(self.m, self.md(0)))
        content.write(os.path.join(self.m, self.md(0)), fm, body.rstrip("\n") + "\n\nАбзац, дописанный здесь.\n")
        self.edit(self.m, "content/research/a/page.html", "Третий абзац.", "Третий, здесь.")
        self.commit(self.m)
        self.retitle_page(0, "Заголовок от генератора")
        self.edit(self.d, "research/a/index.html", "Первый абзац.", "Первый, там.")
        self.commit(self.d)
        out = self.sync()
        self.assertNotIn("both sides", out)
        self.assertEqual(self.title(0), "Заголовок от генератора")
        self.assertIn("дописанный здесь", self.get(self.m, self.md(0)))
        page = self.get(self.m, "content/research/a/page.html")
        self.assertTrue("Первый, там." in page and "Третий, здесь." in page)
        # the same place: this repository wins, and it is reported
        self.edit(self.m, self.md(0), "Заголовок от генератора", "Заголовок отсюда")
        self.commit(self.m)
        # the generator starts from its own title
        self.retitle_page(0, "Ещё один заголовок", old="Заголовок от генератора")
        self.commit(self.d)
        out = self.sync(code=2)
        self.assertIn("changed on both sides, kept as here (1)", out)
        self.assertEqual(self.title(0), "Заголовок отсюда")

    def test_deleted_here(self):
        shutil.rmtree(os.path.join(self.m, "content/news", self.slugs[2]))
        self.commit(self.m)
        out = self.publish("--max-delete", "1", code=1)
        self.assertTrue(os.path.exists(os.path.join(self.d, "news", self.slugs[2], "index.html")), out)
        self.publish()
        self.assertFalse(os.path.exists(os.path.join(self.d, "news", self.slugs[2])))
        self.assertNotIn(self.slugs[2], self.get(self.d, "news/index.json"))
        self.assertTrue(os.path.exists(os.path.join(self.d, "editor_rules/article.md")))

    def test_dataist_moves_on_while_publishing(self):
        other = os.path.join(self.tmp, "generator")
        subprocess.run(["git", "clone", "-q", self.bare, other], check=True)
        # another file: both changes stay
        self.edit(self.m, "content/research/a/page.html", "Второй абзац.", "Второй, здесь.")
        self.commit(self.m)
        self.put(other, "news/new/cover.jpg", "new")
        self.commit(other)
        self.git(other, "push", "-q", "origin", "main")
        self.publish()
        self.assertIn("Второй, здесь.", self.get(self.d, "research/a/index.html"))
        self.assertEqual(self.get(self.d, "news/new/cover.jpg"), "new")
        self.sync()
        # the same file: not overwritten, the caller has to import and repeat
        self.edit(self.m, "content/research/a/page.html", "Третий абзац.", "Третий, здесь.")
        self.commit(self.m)
        self.git(other, "pull", "-q", "--ff-only", "origin", "main")
        self.edit(other, "research/a/index.html", "Первый абзац.", "Первый, там.")
        self.commit(other)
        self.git(other, "push", "-q", "origin", "main")
        self.publish(code=75)
        self.assertNotIn("Третий, здесь.", self.get(self.d, "research/a/index.html"))
        self.sync()
        self.publish()
        page = self.get(self.d, "research/a/index.html")
        self.assertTrue("Первый, там." in page and "Третий, здесь." in page)

    def test_publish_needs_the_import(self):
        self.put(self.d, "pics/y.png", "y")
        self.commit(self.d)
        self.run_(self.m, "publish.py", self.d, code=1)

    def test_damaged_page_is_held(self):
        s = self.slugs[0]
        p = f"news/{s}/index.html"
        good = self.get(self.d, p)
        bad = good.replace('"headline": "', '"headline": "?')
        self.assertNotEqual(good, bad)
        self.put(self.d, p, bad)
        self.edit(self.d, "research/a/index.html", "Первый абзац.", "Первый, там.")
        self.commit(self.d)
        before = self.get(self.m, self.md(0))
        out = self.sync(code=2)
        self.assertIn("held, not imported (1)", out)
        # the rest is imported, the page is left alone on both sides
        self.assertIn("Первый, там.", self.get(self.m, "content/research/a/page.html"))
        self.assertEqual(self.get(self.m, self.md(0)), before)
        self.edit(self.m, self.md(1), self.title(1), "Новый заголовок")
        self.commit(self.m)
        self.assertIn("1 pages", self.publish())
        self.assertEqual(self.get(self.d, p), bad)
        self.assertIn(s, self.get(self.d, "news/index.json"))
        # still held: known already, so no alarm
        self.assertIn("held", self.sync())
        # repaired in dataist: imported
        self.put(self.d, p, good)
        self.retitle_page(0, "Исправлено")
        self.commit(self.d)
        self.assertNotIn("held", self.sync())
        self.assertEqual(self.title(0), "Исправлено")

    def test_damaged_new_page_does_not_leave_dataist(self):
        s = self.slugs[0]
        shutil.rmtree(os.path.join(self.m, "content/news", s))
        self.commit(self.m)
        self.publish()
        self.sync()
        self.git(self.d, "revert", "--no-edit", "HEAD")
        p = f"news/{s}/index.html"
        self.put(self.d, p, re.sub(r"(?s)<title>.*?</title>", "", self.get(self.d, p)).replace('"headline": "', '"headline": "?'))
        self.commit(self.d)
        self.sync(code=2)
        self.assertIn("0 pages, 0 other files, 0 deleted", self.publish())
        self.assertTrue(os.path.exists(os.path.join(self.d, p)))


class OldPages(unittest.TestCase):
    """What the first migration lost without a word."""

    def test_bare_ampersand(self):
        for src, md in (("S&P 500, AT&T, R&D; E&Y", "S&P 500, AT&T, R&D; E&Y"), ("a &amp; b&nbsp;c &lt;d&gt; &#8212;", "a & b\u00a0c <d> —")):
            self.assertEqual(inline.from_nodes(parse(src).children), md)
        for tail in ("AT&T", "S&P.", "a &", "&amp", "x &#8212;", "&#38", "p <"):
            self.assertEqual("".join(c.text for c in parse(tail).children), tail)

    def test_facts_see_what_a_browser_sees(self):
        a = "<p>S&P 500, p < 0.001 <b>x</b></p>"
        self.assertEqual(facts.facts(a), facts.facts("<p>S&amp;P 500, p &lt; 0.001 <b>x</b></p>"))
        lost, gained = facts.changes(a, a.replace("S&P", "S&P;"))
        self.assertTrue(lost and gained)
        lost, _ = facts.changes('<nav><a href="/topic/rl">RL</a></nav>', "<nav></nav>")
        self.assertEqual(set(lost), {("href", "/topic/rl"), ("text", "RL")})

    def test_topics_and_robots(self):
        site = Site()
        base = os.path.join(ROOT, "content", "news")
        for lang, slug in (("ru", "cpu-snova-v-igre-blagodaria-ii-agentam-chto-eto-znachit-dlia-vas"),
                           ("en", "700-openai-agents-attacked-hugging-face-during-an-internal-test")):
            fm, body = content.read(os.path.join(base, slug, "index.md"))
            fm = dict(fm, topics=["agents", "safety"], robots="max-image-preview:large")
            fm.pop("related", None)
            s = slots(news.render(Virtual(site, "news/" + slug, fm, body), site))
            head = site.data["ui"][lang]["topics_head"]
            self.assertTrue(s["topics"]["text"].startswith(head))
            self.assertEqual([u for u, _ in s["topics"]["links"]],
                             [site.base + p for p in ("/topic/agents", "/topic/safety", "/papers", "/glossary")])
            self.assertEqual(s["meta"]["robots"], "max-image-preview:large")


if __name__ == "__main__":
    unittest.main()
