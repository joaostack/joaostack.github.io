"""Validate the published static files, links, SEO and public prompt continuity."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import subprocess
import unittest
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://joaostack.github.io"
PAGES = ["index.html", "projetos/index.html", "setup/index.html", "dotfiles/index.html",
         "neovim/index.html", "jarvis/index.html", "jarvis/metacognition/index.html",
         "jarvis/escrita-humana/index.html", "jarvis/prompt-engineer/index.html", "jarvis/reprompter/index.html", "404.html"]


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids = set()
        self.duplicates = []
        self.links = []
        self.h1_count = 0
        self.current = 0
        self.metas = {}
        self.images = []
        self.canonical = None
        self.feed(file.read_text())

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            if attrs["id"] in self.ids:
                self.duplicates.append(attrs["id"])
            self.ids.add(attrs["id"])
        if tag == "h1":
            self.h1_count += 1
        if attrs.get("aria-current") in {"page", "location"}:
            self.current += 1
        for k in ("href", "src"):
            if k in attrs:
                self.links.append(attrs[k])
        if tag == "img":
            self.images.append(attrs)
        if tag == "meta":
            self.metas[attrs.get("name") or attrs.get("property")] = attrs.get("content")
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs.get("href")


class SiteTests(unittest.TestCase):
    def test_generated_files(self):
        subprocess.run(["python3", "tools/build.py", "--check"], cwd=ROOT, check=True)

    def test_links_and_anchors(self):
        for path in PAGES:
            source = ROOT / path
            page = Page(source)
            for href in page.links:
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                if url.path.startswith("/"):
                    target = ROOT / unquote(url.path[1:])
                elif url.path:
                    target = source.parent / unquote(url.path)
                else:
                    target = source
                if target.is_dir():
                    target = target / "index.html"
                self.assertTrue(target.is_file(), f"{path} broken link {href}")
                if url.fragment and target.suffix == ".html":
                    self.assertIn(unquote(url.fragment), Page(target).ids, f"{path}: {href}")

    def test_accessible_structure(self):
        for path in PAGES:
            page = Page(ROOT / path)
            self.assertEqual(page.h1_count, 1, path)
            self.assertFalse(page.duplicates, path)
            self.assertIn("content", page.ids, path)
            if path != "404.html":
                self.assertEqual(page.current, 1, path)
            for img in page.images:
                self.assertTrue(img.get("alt"), path)
                self.assertTrue(img.get("width") and img.get("height"), path)

    def test_metadata(self):
        for path in PAGES:
            page = Page(ROOT / path)
            self.assertTrue(page.metas.get("description"), path)
            self.assertTrue(page.metas.get("og:title"), path)
            self.assertTrue(page.metas.get("og:image"), path)
            if path != "404.html":
                expected = ORIGIN + "/" + path.removesuffix("index.html")
                self.assertEqual(page.canonical, expected, path)
        self.assertEqual(Page(ROOT/"404.html").metas.get("robots"), "noindex")

    def test_sitemap(self):
        tree = ET.parse(ROOT/"sitemap.xml")
        namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locs = {loc.text for loc in tree.findall(".//s:loc", namespace)}
        self.assertEqual(locs, {ORIGIN + "/" + p.removesuffix("index.html") for p in PAGES if p != "404.html"})
        self.assertIn(ORIGIN + "/sitemap.xml", (ROOT/"robots.txt").read_text())

    def test_public_prompt_navigation(self):
        original = (ROOT/"content/jarvis-prompt.txt").read_text().strip()
        self.assertTrue(original.startswith("# JARVIS"))
        rendered = (ROOT/"jarvis/index.html").read_text()
        from html import escape
        self.assertIn(escape(original), rendered)
        self.assertIn("jarvis-prompt", Page(ROOT/"index.html").ids)
        self.assertIn("jarvis-prompt", Page(ROOT/"jarvis/index.html").ids)

    def test_metacognition_source(self):
        from html import escape
        original = (ROOT/"downloads/metacognition.md").read_text().strip()
        page = ROOT/"jarvis/metacognition/index.html"
        rendered = page.read_text()
        header, body = original.split("\n---\n", 1)
        self.assertTrue(header.startswith("---\nname: metacognition\n"))
        self.assertRegex(header, r"(?m)^description: \S")
        self.assertTrue(body.lstrip().startswith("# Identity and Cognitive Protocol"))
        self.assertIn(escape(original), rendered)
        self.assertIn('data-copy="metacognition-source"', rendered)
        self.assertIn('href="/downloads/metacognition.md" download="SKILL.md"', rendered)
        self.assertIn("/jarvis/metacognition/", Page(ROOT/"jarvis/index.html").links)
        self.assertIn("/jarvis/metacognition/", Page(ROOT/"index.html").links)

    def test_writing_skill(self):
        from html import escape
        source = (ROOT/"content/escrita-humana/SKILL.md").read_text()
        download = (ROOT/"downloads/escrita-humana.txt").read_text()
        header, body = download.split("\n---\n", 1)
        self.assertEqual(header, "---\nlayout: null")
        self.assertEqual(body, source)
        rendered = (ROOT/"jarvis/escrita-humana/index.html").read_text()
        self.assertIn(f'<code id="escrita-humana-source">{escape(source.strip())}</code>', rendered)
        self.assertIn('data-copy="escrita-humana-source"', rendered)
        self.assertIn('href="/downloads/escrita-humana.txt" download="SKILL.md"', rendered)
        for path in ("index.html", "jarvis/index.html"):
            self.assertIn("/jarvis/escrita-humana/", Page(ROOT/path).links)

    def test_prompt_engineer_skill(self):
        from html import escape
        source = (ROOT/"content/prompt-engineer/SKILL.md").read_text()
        download = (ROOT/"downloads/prompt-engineer.txt").read_text()
        header, body = download.split("\n---\n", 1)
        self.assertEqual(header, "---\nlayout: null")
        self.assertEqual(body, source)
        rendered = (ROOT/"jarvis/prompt-engineer/index.html").read_text()
        self.assertIn(f'<code id="prompt-engineer-source">{escape(source.strip())}</code>', rendered)
        self.assertIn('data-copy="prompt-engineer-source"', rendered)
        self.assertIn('href="/downloads/prompt-engineer.txt" download="SKILL.md"', rendered)
        for path in ("index.html", "jarvis/index.html"):
            self.assertIn("/jarvis/prompt-engineer/", Page(ROOT/path).links)

    def test_reprompter_skill(self):
        from html import escape
        source = (ROOT/"content/reprompter/SKILL.md").read_text()
        download = (ROOT/"downloads/reprompter.txt").read_text()
        header, body = download.split("\n---\n", 1)
        self.assertEqual(header, "---\nlayout: null")
        self.assertEqual(body, source)
        rendered = (ROOT/"jarvis/reprompter/index.html").read_text()
        self.assertIn(f'<code id="reprompter-source">{escape(source.strip())}</code>', rendered)
        self.assertIn('data-copy="reprompter-source"', rendered)
        self.assertIn('href="/downloads/reprompter.txt" download="SKILL.md"', rendered)
        for path in ("index.html", "jarvis/index.html"):
            self.assertIn("/jarvis/reprompter/", Page(ROOT/path).links)

    def test_reprompter_research_links(self):
        page = Page(ROOT/"jarvis/reprompter/index.html")
        source = (ROOT/"content/reprompter/SKILL.md").read_text()
        for paper in ("2311.04205", "2303.17651", "2310.01798"):
            url = "https://arxiv.org/abs/" + paper
            self.assertIn(url, page.links)
            self.assertIn(url, source)

    def test_assets_size(self):
        self.assertLess((ROOT/"img/neon-haze.jpg").stat().st_size, 500000)
        self.assertTrue((ROOT/"fonts/OFL.txt").is_file())


if __name__ == "__main__":
    unittest.main()
