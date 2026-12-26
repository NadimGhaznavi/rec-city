"""Check the public proposal without starting an application or publishing a site."""
from pathlib import Path
import re
import unittest
import xml.etree.ElementTree as ET

import yaml


ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


class ProposalTests(unittest.TestCase):
    def test_site_identity_and_delivery(self):
        site = yaml.safe_load(read("_config.yml"))
        self.assertEqual(site["url"], "https://" + read("CNAME").strip())
        self.assertEqual(site["baseurl"], "")
        self.assertEqual(site["remote_theme"], "NadimGhaznavi/bmtheme")
        self.assertEqual(site["repository"], "NadimGhaznavi/rec-city")
        self.assertEqual(site["mycount"]["site"], "rec-city")
        self.assertTrue((ROOT / site["logo"].lstrip("/")).is_file())
        self.assertTrue({".agents", "scripts", "tests", "diagrams"} <= set(site["exclude"]))
        workflow = yaml.load(read(".github/workflows/jekyll-gh-pages.yml"), Loader=yaml.BaseLoader)
        self.assertEqual(workflow["on"]["push"]["branches"], ["main"])
        self.assertEqual(workflow["jobs"]["build"]["if"], "github.ref == 'refs/heads/main'")
        self.assertEqual(workflow["jobs"]["deploy"]["needs"], "build")

    def test_public_pages_and_links(self):
        keys = set()
        routes = {}
        for page in [ROOT / "index.md", *sorted((ROOT / "pages").glob("*.md"))]:
            raw = page.read_text(encoding="utf-8")
            _, front, body = raw.split("---", 2)
            meta = yaml.safe_load(front)
            self.assertEqual((meta["lang"], meta["locale"], meta["language_name"]),
                             ("en", "en-US", "English"))
            self.assertNotIn(meta["translation_key"], keys)
            keys.add(meta["translation_key"])
            self.assertNotIn(meta["permalink"], routes)
            self.assertNotRegex(body, r"(?m)^# ")
            self.assertNotRegex(raw, r"__[A-Z_]+__|/api/|\.lab\.|/opt/|/docs/up/|/\.agents/")
            links = re.findall(r"{{ '(/[^']*)' \| relative_url }}", body)
            routes[meta["permalink"]] = set(links)
            for target in links:
                if not target.endswith("/"):
                    self.assertTrue((ROOT / target[1:]).is_file(), target)
        nav = yaml.safe_load(read("_config.yml"))["masthead"]["en"]
        self.assertEqual({item["url"] for item in nav}, set(routes))
        for route, links in routes.items():
            self.assertLessEqual({url for url in links if url.endswith("/")}, set(routes))
            if route != "/":
                self.assertIn("/", links)
                self.assertIn(route, routes["/"])
        for artwork in (ROOT / "pages/images").glob("*.svg"):
            root = ET.parse(artwork).getroot()
            self.assertTrue(root.findtext("{*}title"))
            self.assertIsNone(root.find(".//{*}script"))

    def test_sample_handoffs(self):
        table = read("pages/trip.md").split("<tbody>")[1].split("</tbody>")[0]
        rows = [[int(v) for v in re.findall(r"<td>(\d+)</td>", row)]
                for row in re.findall(r"<tr>(.*?)</tr>", table)]
        self.assertEqual(rows, [
            [3, 0, 0, 0, 0, 0], [0, 3, 0, 0, 0, 3],
            [0, 2, 1, 0, 0, 4], [0, 1, 1, 1, 0, 5],
            [0, 1, 1, 1, 0, 5], [1, 0, 1, 1, 0, 6],
        ])
