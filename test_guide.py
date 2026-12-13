import json
import unittest
import xml.etree.ElementTree as ET
import re
from html.parser import HTMLParser

from build import build, read, ROOT


class Index(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.targets, self.scripts = [], [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if a.get("href", "").startswith("#"):
            self.targets.append(a["href"][1:])
        if tag == "script" and "src" in a:
            self.scripts.append(a["src"])


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(read("data/evidence.json"))

    def test_build_is_current(self):
        for name, body in build().items():
            self.assertEqual((ROOT / name).read_text(), body, "Run python3 build.py")

    def test_sources_and_registry(self):
        registry = json.loads(read("data/registry.json"))
        self.assertEqual(set(registry), {s["trial"] for s in self.data if "trial" in s})
        for s in self.data:
            self.assertIn(s["track"], ("Preserve", "Replace", "Protect"))
            self.assertTrue(all(s[k] for k in ["population","window","result","limit","sources","signal","design"]))
            for label, url in s["sources"]:
                self.assertTrue(label and url.startswith("https://"))
        for nct, snapshot in registry.items():
            self.assertRegex(nct, r"^NCT\d{8}$")
            self.assertIn(snapshot["enrollment"]["type"], ("ACTUAL", "ESTIMATED"))
            self.assertTrue(snapshot["primary_outcome_sha256"])
            self.assertIsInstance(snapshot["registry_results"], bool)
            self.assertIn("secondary_outcome_sha256", snapshot)
            self.assertIn(nct, read("endpoints.md"))
            self.assertIn(snapshot["updated"], read("endpoints.md"))

    def test_guide_links_and_offline_content(self):
        page = read("index.html")
        index = Index()
        index.feed(page)
        self.assertFalse(index.scripts)
        self.assertFalse(set(index.targets) - set(index.ids))
        self.assertEqual(len(index.ids), len(set(index.ids)))
        self.assertEqual(page.count("data-track="), len(self.data))
        self.assertNotIn("@@", page)
        self.assertEqual(len(re.findall(r"<button data-mode=", page)), 5)
        ET.fromstring(read("src/scene.svg"))
        ET.fromstring(read("durability.svg"))
        ET.fromstring(read("src/immunity.svg"))

    def test_tissue_preprint_is_labelled(self):
        html = build()["index.html"]
        self.assertIn("2026 donor preprint", html)
        self.assertIn("Read the donor preprint", html)
        self.assertIn("has not been peer reviewed", html)

    def test_immune_walkthrough(self):
        page = read("index.html")
        self.assertEqual(re.findall(r'<button data-immune-step="(.*?)"', page),
                         ["restraint", "recognition", "injury", "function"])
        for condition in ("quiet", "active"):
            for cells in ("few", "many"):
                self.assertIn(condition + "_" + cells + ":", page)
        for pmid in ("29429978", "22245737", "42327043"):
            self.assertIn("pubmed.ncbi.nlm.nih.gov/" + pmid, page)

    def test_durability_points_are_cohort_estimates(self):
        cohort = next(s for s in self.data if s["id"] == "alberta")
        self.assertIn("35588757", cohort["sources"][0][1])
        self.assertEqual(cohort["series"], [[1,61,54,67],[5,32,25,39],[10,20,14,27],[15,11,6,18],[20,8,2,17]])
        for _, point, low, high in cohort["series"]:
            self.assertTrue(0 <= low <= point <= high <= 100)

    def test_keep_cohorts_and_claims_separate(self):
        studies = {s["id"]: s for s in self.data}
        self.assertIn("10 of 12", studies["zimislecel"]["signal"])
        self.assertIn("immunosuppression", studies["zimislecel"]["population"])
        self.assertIn("did not establish insulin independence", studies["up421"]["limit"])
        self.assertIn("Missed", studies["vx264"]["signal"])


if __name__ == "__main__":
    unittest.main()
