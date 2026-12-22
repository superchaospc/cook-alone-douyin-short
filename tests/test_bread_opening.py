import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from continuous_subtitles import build
from verify_delivery import BREAD_LINE, check_series, read_srt, subtitles


class BreadOpening(unittest.TestCase):
    def test_opening_and_optional_texture_ending(self):
        hook = ["I love pulling apart", "those soft, feathery layers."]
        for line, expected in [
            ("Wayne still cooks alone.", "WAYNE STILL\nCOOKS ALONE"),
            ("Wayne didn't cook alone.", "WAYNE DIDN'T\nCOOK ALONE"),
        ]:
            for texture in (hook, []):
                with self.subTest(line=line, texture=texture), TemporaryDirectory() as tmp:
                    folder = Path(tmp)
                    source = folder / "cues.json"
                    cues = [{"start": start, "text": text} for start, text in
                            enumerate([line, "I MAKE BUNS"] + texture + ["Done and dusted.", "Out of this world!"])]
                    source.write_text(json.dumps(cues), encoding="utf-8")
                    build(SimpleNamespace(cues=source, out_dir=folder, video_duration=7))
                    ass, srt = [folder / f"en_subtitles.{ext}" for ext in ("ass", "srt")]
                    self.assertEqual(subtitles(ass, srt, 7)["cues"], len(cues))
                    check_series((text for _, _, text in read_srt(srt)), BREAD_LINE if texture else None)
                    for path in (ass, srt):
                        result = path.read_text(encoding="utf-8").replace(r"\N", "\n")
                        self.assertNotIn("TODAY", result.upper())
                        series = result.index(expected)
                        self.assertLess(result.index("DONE AND DUSTED"), result.index("OUT OF THIS WORLD"))
                        if texture:
                            first = result.index("I LOVE PULLING APART")
                            second = result.index("THOSE SOFT,\nFEATHERY LAYERS")
                            self.assertLess(first, second)
                            self.assertLess(series, first)
                            self.assertLess(second, result.index("DONE AND DUSTED"))
                        else:
                            self.assertNotIn("FEATHERY", result)

    def test_reject_old_openings_and_missing_or_duplicate_closing_lines(self):
        opening = "WAYNE STILL COOKS ALONE"
        done, world = "DONE AND DUSTED", "OUT OF THIS WORLD"
        for cues in (
            ["TODAY, " + opening, done, world],
            ["TODAY", opening, done, world],
            [opening, "TODAY I'M MAKING BUNS", done, world],
            [opening, opening, done, world],
            [opening, done], [opening, world], [opening, world, done],
            [opening, done, world, "MORE"], [opening, done, done, world],
            [opening, done + " " + world],
        ):
            with self.subTest(cues=cues), self.assertRaises(ValueError):
                check_series(cues)

    def test_bread_order_and_count(self):
        intro = ["WAYNE STILL COOKS ALONE", "I'M MAKING BREAD"]
        end = ["DONE AND DUSTED", "OUT OF THIS WORLD"]
        phrase = ["I LOVE PULLING APART", "THOSE SOFT FEATHERY LAYERS"]
        for cues in (phrase + intro + end, intro + phrase + ["I KNEAD IT"] + end,
                     intro + phrase + phrase + end, intro + end, intro + phrase[:1] + end):
            with self.subTest(cues=cues), self.assertRaises(ValueError):
                check_series(cues, BREAD_LINE)
        with self.assertRaises(ValueError):
            check_series(intro + phrase + ["I KNEAD IT"] + end)
        alt = "I love how soft and springy it feels."
        check_series(intro + [alt] + end, alt)
        with self.assertRaises(ValueError):
            check_series(intro + phrase + [alt] + end, alt)
