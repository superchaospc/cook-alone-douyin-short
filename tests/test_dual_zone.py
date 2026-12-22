import json
from fractions import Fraction
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from continuous_subtitles import ass_events, build, ingredient_events
from verify_delivery import subtitles


class DualZone(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.ass = self.folder / "en_subtitles.ass"
        self.srt = self.folder / "en_subtitles.srt"
        self.lists = self.folder / "ingredients.srt"
        doc = (ROOT / "references/dual-zone.md").read_text(encoding="utf-8")
        self.data = json.JSONDecoder().raw_decode(doc.split("json\n", 1)[1].lstrip())[0]

    def generate(self):
        source = self.folder / "cues.json"
        source.write_text(json.dumps(self.data), encoding="utf-8")
        build(SimpleNamespace(cues=source, out_dir=self.folder, video_duration=None))

    def test_documented_example(self):
        self.generate()
        report = subtitles(self.ass, self.srt, 12)
        self.assertEqual(report["last_end_ms"], 12000)
        self.assertEqual((report["cues"], report["ingredient_groups"]), (5, 2))
        text = self.ass.read_text()
        self.assertEqual(text.count(r"\an4\pos(60,365)"), 2)
        self.assertEqual(text.count(r"\an5\pos(540,1388)"), 5)
        self.assertIn("MINCED GINGER\nSCALLION WHITES", self.lists.read_text())
        self.assertNotIn("MINCED GINGER", self.srt.read_text())
        self.assertNotIn("15g", self.lists.read_text())
        groups = ass_events(self.ass, ingredients=True)
        self.assertEqual([(a, b) for a, b, _ in groups], [(2800, 5300), (5400, 7600)])

    def test_edges_and_units(self):
        for rate in (30, Fraction(30000, 1001), 60):
            data = dict(fps=str(rate), ingredients=[
                dict(start_frame=1, end_frame=2, cy=350, lines=["15 GRAMS GINGER"]),
                dict(start_frame=2, end_frame=97, cy=400, lines=["SALT"])])
            groups = ingredient_events(data, 97 / rate)
            self.assertEqual(groups[0][-1], "15g GINGER")
            for a, b, _, text in groups:
                visible = [i for i in range(99) if a <= i * 100 / rate < b]
                self.assertEqual(visible, [1] if "GINGER" in text else list(range(2, 97)))

    def test_reject_invalid_ranges_and_markup(self):
        for changes in [dict(start_frame=158), dict(end_frame=241), dict(end_frame=162),
                        dict(lines=[r"{\an5}SALT"]), dict(lines=[]), dict(cy=1400)]:
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                data = dict(self.data)
                data["ingredients"] = [self.data["ingredients"][0], dict(self.data["ingredients"][1], **changes)]
                ingredient_events(data, 8)

    def test_missing_or_changed_layer(self):
        self.generate()
        self.lists.write_text(self.lists.read_text().replace("SALT", "15g SALT"))
        with self.assertRaisesRegex(ValueError, "Ingredient ASS"):
            subtitles(self.ass, self.srt, 12)
        self.ass.write_text(self.ass.read_text().replace(r"\an4", r"\an5"))
        with self.assertRaisesRegex(ValueError, "left alignment"):
            ass_events(self.ass)

    def test_single_zone_default(self):
        del self.data["ingredients"], self.data["cy"]
        self.generate()
        self.assertFalse(self.lists.exists())
        self.assertIn(r"\an5\pos(540,363)", self.ass.read_text())
        self.assertNotIn("ingredient_groups", subtitles(self.ass, self.srt, 12))
