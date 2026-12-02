from pathlib import Path
import unittest
from xml.etree import ElementTree

from build import section


SITE = Path(__file__).resolve().parents[1] / "_site"


class SiteTest(unittest.TestCase):
    def test_language_pages(self):
        papers = section("papers.md")
        for lang in ("zh", "en"):
            page = (SITE / lang / "index.html").read_text(encoding="utf-8")
            self.assertIn(papers, page)
            self.assertIn("tongxi_wang@seu.edu.cn", page)
            self.assertIn(f'<html lang="{lang}">', page)

    def test_feed_articles(self):
        items = ElementTree.parse(SITE / "rss.xml").findall(".//item")
        self.assertTrue(items)
        for item in items:
            route = item.findtext("link").removeprefix("https://wtxwns.github.io/")
            self.assertTrue((SITE / route / "index.html").is_file())
