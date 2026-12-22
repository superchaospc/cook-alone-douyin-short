import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from continuous_subtitles import build
from verify_delivery import check_series, read_srt, subtitles


class BreadOpening(unittest.TestCase):
    def test_series_line_with_and_without_bread_hook(self):
        hook = ["I love pulling apart", "those soft, feathery layers."]
        for line, expected in [
            ("Wayne still cooks alone.", "WAYNE STILL\nCOOKS ALONE"),
            ("Wayne didn't cook alone.", "WAYNE DIDN'T\nCOOK ALONE"),
        ]:
            for prefix in (hook, []):
                with self.subTest(line=line, prefix=prefix), TemporaryDirectory() as tmp:
                    folder = Path(tmp)
                    source = folder / "cues.json"
                    cues = [{"start": start, "text": text} for start, text in
                            enumerate(prefix + [line, "I MAKE BUNS", "Done and dusted.", "Out of this world!"])]
                    source.write_text(json.dumps(cues), encoding="utf-8")
                    build(SimpleNamespace(cues=source, out_dir=folder, video_duration=7))
                    ass, srt = [folder / f"en_subtitles.{ext}" for ext in ("ass", "srt")]
                    self.assertEqual(subtitles(ass, srt, 7)["cues"], len(cues))
                    check_series(text for _, _, text in read_srt(srt))
                    for path in (ass, srt):
                        result = path.read_text(encoding="utf-8").replace(r"\N", "\n")
                        self.assertNotIn("TODAY", result.upper())
                        series = result.index(expected)
                        self.assertLess(result.index("DONE AND DUSTED"), result.index("OUT OF THIS WORLD"))
                        if prefix:
                            first = result.index("I LOVE PULLING APART")
                            second = result.index("THOSE SOFT,\nFEATHERY LAYERS")
                            self.assertLess(first, second)
                            self.assertLess(second, series)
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
