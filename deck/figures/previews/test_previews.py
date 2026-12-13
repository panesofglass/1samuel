import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).parent
SVG = ROOT / "06-samuel-kings-continuous.svg"
NOTES = ROOT / "06-samuel-kings-continuous-notes.md"
NS = {"s": "http://www.w3.org/2000/svg"}


class ContinuousPreviewTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.root = ET.parse(SVG).getroot()
        cls.labels = ["".join(node.itertext()) for node in cls.root.findall("s:text", NS)]

    def test_flattened_shape_is_unchanged(self):
        arc = self.root.find("s:path[@class='samuel']", NS)
        self.assertEqual("M65,330 Q550,50 1035,330", arc.attrib["d"])
        points = self.root.findall("s:circle[@class='samuel-point']", NS)
        self.assertEqual(9, len(points))
        peak = points[4]
        self.assertEqual(("550.0", "190.0"), (peak.attrib["cx"], peak.attrib["cy"]))

    def test_office_and_house_labels_are_visible(self):
        for label in ("PROPHET + PRIEST", "KING", "HOUSE", "PROPHET"):
            with self.subTest(label=label):
                self.assertIn(label, self.labels)

    def test_more_key_points_are_labeled(self):
        for label in ("Samuel", "given to Eli", "David", "Saul vs David",
                      "Solomon’s temple", "Elijah + Elisha", "Temple destroyed"):
            with self.subTest(label=label):
                self.assertIn(label, self.labels)

    def test_speaker_notes_cover_the_roles_and_house(self):
        notes = NOTES.read_text(encoding="utf-8")
        bullets = [line for line in notes.splitlines() if line.startswith("- ")]
        self.assertGreaterEqual(len(bullets), 4)
        self.assertLessEqual(len(bullets), 6)
        for term in ("Priest", "Prophet", "King", "House", "temple"):
            with self.subTest(term=term):
                self.assertIn(term, notes)


class StackedPreviewTests(unittest.TestCase):
    def labels(self, filename):
        root = ET.parse(ROOT / filename).getroot()
        self.assertEqual("0 0 1100 500", root.attrib["viewBox"])
        return root, ["".join(node.itertext()) for node in root.findall("s:text", NS)]

    def test_exodus_judges_layer(self):
        root, labels = self.labels("07-exodus-judges-stacked.svg")
        for label in ("Moses", "Covenant at Sinai", "Tabernacle + priesthood",
                      "Joshua", "No king", "Samuel", "David’s house", "Temple destroyed"):
            with self.subTest(label=label):
                self.assertIn(label, labels)
        self.assertIsNotNone(root.find("s:path[@class='exodus']", NS))
        self.assertIsNotNone(root.find("s:path[@class='samuel']", NS))

    def test_genesis_layer_is_added_without_losing_lower_layers(self):
        root, labels = self.labels("08-genesis-stacked.svg")
        for label in ("Sarah + Isaac", "Jacob chosen", "Jacob becomes Israel",
                      "Brothers at strife", "Joseph rises", "Joseph or Judah?",
                      "Egypt", "Tabernacle + priesthood",
                      "No king", "David’s house", "Temple destroyed"):
            with self.subTest(label=label):
                self.assertIn(label, labels)
        for kind in ("genesis", "exodus", "samuel"):
            with self.subTest(kind=kind):
                self.assertIsNotNone(root.find(f"s:path[@class='{kind}']", NS))

    def test_stacked_speaker_notes(self):
        for number in ("07", "08"):
            path = ROOT / f"{number}-stacked-notes.md"
            notes = path.read_text(encoding="utf-8")
            bullets = [line for line in notes.splitlines() if line.startswith("- ")]
            self.assertGreaterEqual(len(bullets), 4)
            self.assertLessEqual(len(bullets), 6)
            self.assertLessEqual(max(map(len, bullets)), 240)


class LukeActsPreviewTests(unittest.TestCase):
    def test_samuel_and_luke_acts_stand_alone(self):
        root = ET.parse(ROOT / "09-samuel-luke-acts.svg").getroot()
        labels = ["".join(node.itertext()) for node in root.findall("s:text", NS)]
        for label in ("OPPRESSION", "Feels like exile", "Longing for God",
                      "Hannah", "Samuel", "Elizabeth + Mary", "John",
                      "Saul dies", "David’s house promised", "The cross",
                      "Jesus enthroned", "TRUE KING", "Right in God’s eyes",
                      "Creation restored"):
            with self.subTest(label=label):
                self.assertIn(label, labels)
        self.assertIsNotNone(root.find("s:path[@class='samuel']", NS))
        self.assertIsNotNone(root.find("s:path[@class='luke']", NS))
        for kind in ("genesis", "exodus", "kings"):
            with self.subTest(removed_layer=kind):
                self.assertIsNone(root.find(f"s:path[@class='{kind}']", NS))

    def test_luke_acts_speaker_notes(self):
        notes = (ROOT / "09-samuel-luke-acts-notes.md").read_text(encoding="utf-8")
        bullets = [line for line in notes.splitlines() if line.startswith("- ")]
        self.assertGreaterEqual(len(bullets), 4)
        self.assertLessEqual(len(bullets), 6)
        self.assertLessEqual(max(map(len, bullets)), 240)
        for term in ("oppression", "Hannah", "Elizabeth", "Mary", "Samuel", "John",
                     "cross", "enthroned", "exile", "restoration", "right in God’s eyes"):
            with self.subTest(term=term):
                self.assertIn(term, notes)


class AllPreviewLetterTests(unittest.TestCase):
    def test_every_arc_has_its_full_chiastic_letter_sequence(self):
        samuel = ["A", "B", "C", "D", "E", "F", "G", "H",
                  "G′", "F′", "E′", "D′", "C′", "B′", "A′"]
        kings = ["A", "B", "C", "D", "C′", "B′", "A′"]
        nine = ["A", "B", "C", "D", "E", "D′", "C′", "B′", "A′"]
        expected = {
            "04-1-samuel.svg": samuel,
            "05-samuel-inverted.svg": samuel + kings,
            "06-samuel-kings-continuous.svg": nine,
            "07-exodus-judges-stacked.svg": nine * 2,
            "08-genesis-stacked.svg": nine * 3,
            "09-samuel-luke-acts.svg": nine * 2,
        }
        for filename, letters in expected.items():
            with self.subTest(filename=filename):
                root = ET.parse(ROOT / filename).getroot()
                actual = [
                    "".join(node.itertext())
                    for node in root.findall(".//s:text[@class='letter']", NS)
                ]
                self.assertEqual(letters, actual)


class OpeningPreviewTests(unittest.TestCase):
    CASES = {
        "01-opening-02-cycles": ("THREE CYCLES", "Samuel · chapters 1–25", "Saul · chapters 8–31",
                              "David on the rise", "chapters 16–31", "Saul dies · ch. 31"),
        "02-opening-03-samson-samuel": ("ELI: 40 YEARS", "PHILISTINE OPPRESSION: 40 YEARS",
                                     "Births near the same year", "Samson · birth to death", "Samuel · birth to Ebenezer",
                                     "Aphek", "Ebenezer"),
        "03-opening-06-height": ("HEAD AND SHOULDERS TALLER", "Still smaller than Goliath",
                              "Benjamin", "Not to scale"),
    }

    def test_all_opening_visuals_have_their_key_labels(self):
        for stem, expected in self.CASES.items():
            with self.subTest(stem=stem):
                root = ET.parse(ROOT / f"{stem}.svg").getroot()
                self.assertEqual("0 0 1100 500", root.attrib["viewBox"])
                labels = ["".join(node.itertext()) for node in root.findall(".//s:text", NS)]
                for label in expected:
                    self.assertIn(label, labels)

    def test_cycles_overlap_and_end_with_saul_falling_and_david_rising(self):
        root = ET.parse(ROOT / "01-opening-02-cycles.svg").getroot()
        arcs = {
            name: root.find(f".//s:path[@data-leader='{name}']", NS)
            for name in ("samuel", "saul", "david")
        }
        self.assertTrue(all(arc is not None for arc in arcs.values()))
        self.assertEqual(("1", "25"), (arcs["samuel"].attrib["data-start"], arcs["samuel"].attrib["data-end"]))
        self.assertEqual(("8", "31"), (arcs["saul"].attrib["data-start"], arcs["saul"].attrib["data-end"]))
        self.assertEqual(("16", "31"), (arcs["david"].attrib["data-start"], arcs["david"].attrib["data-end"]))
        self.assertGreater(float(arcs["saul"].attrib["data-end-y"]), float(arcs["saul"].attrib["data-peak-y"]))
        self.assertLess(float(arcs["david"].attrib["data-end-y"]), float(arcs["david"].attrib["data-start-y"]))
        labels = ["".join(node.itertext()) for node in root.findall(".//s:text", NS)]
        self.assertIn("Saul dies · ch. 31", labels)
        self.assertIn("David on the rise", labels)

    def test_eli_samson_samuel_share_a_historical_timeline(self):
        root = ET.parse(ROOT / "02-opening-03-samson-samuel.svg").getroot()
        arcs = {
            name: root.find(f".//s:path[@data-leader='{name}']", NS)
            for name in ("eli", "samson", "samuel")
        }
        self.assertTrue(all(arc is not None for arc in arcs.values()))
        self.assertEqual(("-20", "20"), (arcs["eli"].attrib["data-start-year"], arcs["eli"].attrib["data-end-year"]))
        self.assertEqual(("1", "39"), (arcs["samson"].attrib["data-start-year"], arcs["samson"].attrib["data-end-year"]))
        self.assertEqual(("1", "40"), (arcs["samuel"].attrib["data-start-year"], arcs["samuel"].attrib["data-end-year"]))
        self.assertGreater(float(arcs["eli"].attrib["data-end-y"]), float(arcs["eli"].attrib["data-peak-y"]))
        self.assertGreater(float(arcs["samson"].attrib["data-end-y"]), float(arcs["samson"].attrib["data-peak-y"]))
        self.assertLess(float(arcs["samuel"].attrib["data-end-y"]), float(arcs["samuel"].attrib["data-start-y"]))
        events = {
            node.attrib["data-event"]: node.attrib["data-year"]
            for node in root.findall(".//s:g[@data-event]", NS)
        }
        self.assertEqual({"births": "1", "aphek": "20", "dagon-temple": "39", "ebenezer": "40"}, events)
        labels = ["".join(node.itertext()) for node in root.findall(".//s:text", NS)]
        self.assertNotIn("Ark returned", labels)
        for label in ("Ark captured", "Eli dies", "Dagon’s temple destroyed",
                      "Mizpah renewal", "Samuel begins judging", "Oppression ends",
                      "Barren mothers", "Nazirite parallels", "Births near the same year",
                      "0 = oppression begins", "Eli · 40 years as judge"):
            self.assertIn(label, labels)
        births = root.find(".//s:g[@data-event='births']", NS)
        self.assertEqual("1", births.attrib["data-year"])
        axis = root.find(".//s:line[@class='axis']", NS)
        marker = births.find("s:circle", NS)
        self.assertAlmostEqual(float(axis.attrib["y1"]), float(marker.attrib["cy"]))
        self.assertAlmostEqual(float(axis.attrib["x1"]) + 21 * (float(axis.attrib["x2"]) - float(axis.attrib["x1"])) / 60, float(marker.attrib["cx"]), places=1)
        notes = (ROOT / "02-opening-03-samson-samuel-notes.md").read_text(encoding="utf-8")
        for term in ("Nazirite", "barren", "approximate", "1 Sam 1:11", "Judg 13"):
            self.assertIn(term, notes)

    def test_timeline_paths_start_and_end_on_the_axis(self):
        cases = (
            ("01-opening-02-cycles.svg", "data-start", "data-end", 1, 31,
             {"samuel": (1, 25), "saul": (8, 31), "david": (16, 31)}, "david"),
            ("02-opening-03-samson-samuel.svg", "data-start-year", "data-end-year", -20, 40,
             {"eli": (-20, 20), "samson": (1, 39), "samuel": (1, 40)}, "samuel"),
        )
        for filename, start_attr, end_attr, lo, hi, leaders, rising in cases:
            root = ET.parse(ROOT / filename).getroot()
            axis = root.find(".//s:line[@class='axis']", NS)
            axis_y = float(axis.attrib["y1"])
            x0, x1 = float(axis.attrib["x1"]), float(axis.attrib["x2"])
            for name, (start, end) in leaders.items():
                with self.subTest(filename=filename, leader=name):
                    arc = root.find(f".//s:path[@data-leader='{name}']", NS)
                    self.assertEqual((str(start), str(end)), (arc.attrib[start_attr], arc.attrib[end_attr]))
                    values = [float(value) for value in re.findall(r"-?\d+(?:\.\d+)?", arc.attrib["d"])]
                    self.assertEqual(8, len(values))
                    sx, sy, c1x, c1y, c2x, c2y, ex, ey = values
                    self.assertAlmostEqual(x0 + (start - lo) * (x1 - x0) / (hi - lo), sx, places=1)
                    self.assertAlmostEqual(x0 + (end - lo) * (x1 - x0) / (hi - lo), ex, places=1)
                    self.assertAlmostEqual(axis_y, sy)
                    samples = []
                    for i in range(101):
                        t = i / 100
                        samples.append((1-t)**3 * sy + 3*(1-t)**2*t*c1y + 3*(1-t)*t*t*c2y + t**3*ey)
                    if name == rising:
                        self.assertLess(ey, axis_y)
                        self.assertTrue(all(a >= b for a, b in zip(samples, samples[1:])))
                        self.assertAlmostEqual(ey, min(samples))
                    else:
                        self.assertAlmostEqual(axis_y, ey)
                        self.assertLess(min(samples), axis_y - 20)
                        self.assertTrue(all(y <= axis_y for y in samples))

    def test_all_opening_visuals_have_brief_speaker_notes(self):
        for stem in self.CASES:
            with self.subTest(stem=stem):
                notes = (ROOT / f"{stem}-notes.md").read_text(encoding="utf-8")
                bullets = [line for line in notes.splitlines() if line.startswith("- ")]
                self.assertGreaterEqual(len(bullets), 2)
                self.assertLessEqual(len(bullets), 4)
                self.assertLessEqual(max(map(len, bullets)), 240)


if __name__ == "__main__":
    unittest.main()
