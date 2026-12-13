import pathlib
import re
import unittest
import xml.etree.ElementTree as ET

import build_deck


ROOT = pathlib.Path(__file__).parent
SOURCE = ROOT / "Samuel.md"


class DeckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.lines = SOURCE.read_text(encoding="utf-8").splitlines()
        cls.slides = build_deck.parse(cls.lines)
        cls.visible = [slide for slide in cls.slides if not slide["appendix"]]
        cls.visual = [slide for slide in cls.visible if slide["figure"]]

    def test_twelve_slides_nine_visual_summary_and_application(self):
        self.assertEqual(12, len(self.visible))
        self.assertEqual(9, len(self.visual))
        self.assertEqual(
            ["King", "Priest", "House", "Exodus/Exile"],
            [d["title"].replace("Dive: ", "") for d in self.visible[-2]["dives"]],
        )
        self.assertTrue(build_deck.first_figure(self.lines))
        for slide in self.visual:
            with self.subTest(slide=slide["title"]):
                self.assertEqual([], slide["highlights"])

    def test_every_figure_exists_and_is_valid_svg(self):
        figures = [build_deck.first_figure(self.lines)]
        figures.extend(slide["figure"] for slide in self.visual)
        self.assertEqual(10, len(figures))
        title, visual = figures[0], figures[1:]
        with self.subTest(figure=title["src"]):
            self.assertTrue((ROOT / title["src"]).is_file())
            self.assertTrue(title["src"].endswith(".jpg"))
            self.assertTrue(title["caption"])
        for figure in visual:
            with self.subTest(figure=figure["src"]):
                path = ROOT / figure["src"]
                self.assertTrue(path.is_file())
                root = ET.parse(path).getroot()
                self.assertTrue(root.tag.endswith("svg"))
                self.assertEqual("0 0 1100 500", root.attrib["viewBox"])
                self.assertTrue(figure["caption"])

    def test_speaker_notes_keep_key_point_and_detail(self):
        for slide in self.visible:
            with self.subTest(slide=slide["title"]):
                notes = slide["notes"]
                self.assertGreaterEqual(len(notes["key"]), 1)
                self.assertGreaterEqual(len(notes["detail"]), 1)
                self.assertEqual([], notes["flat"])

    def test_built_html_has_local_assets_and_notes(self):
        html = (ROOT / "slides.html").read_text(encoding="utf-8")
        self.assertGreaterEqual(
            len(re.findall(r"<section(?: class=|>)", html)), len(self.visible)
        )
        self.assertGreaterEqual(html.count('<aside class="notes">'), len(self.visible))
        self.assertNotIn("http://", html)
        self.assertNotIn("https://", html)
        for slide in self.visual:
            self.assertIn(slide["figure"]["src"], html)


if __name__ == "__main__":
    unittest.main()
