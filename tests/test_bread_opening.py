import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from continuous_subtitles import build
from verify_delivery import subtitles


class BreadOpening(unittest.TestCase):
    def test_series_line_with_and_without_bread_hook(self):
        hook = ["I love pulling apart", "those soft, feathery layers."]
        for line, expected in [
            ("Today, Wayne still cooks alone.", "STILL COOKS ALONE"),
            ("Today, Wayne didn't cook alone.", "DIDN'T COOK ALONE"),
        ]:
            for prefix in (hook, []):
                with self.subTest(line=line, prefix=prefix), TemporaryDirectory() as tmp:
                    folder = Path(tmp)
                    source = folder / "cues.json"
                    cues = [{"start": start, "text": text} for start, text in
                            zip([0, 1.6, 4.2], prefix + [line])]
                    source.write_text(json.dumps(cues), encoding="utf-8")
                    build(SimpleNamespace(cues=source, out_dir=folder, video_duration=7))
                    ass, srt = [folder / f"en_subtitles.{ext}" for ext in ("ass", "srt")]
                    self.assertEqual(subtitles(ass, srt, 7)["cues"], len(cues))
                    for path in (ass, srt):
                        result = path.read_text(encoding="utf-8").replace(r"\N", "\n")
                        series = result.index("TODAY, WAYNE\n" + expected)
                        if prefix:
                            first = result.index("I LOVE PULLING APART")
                            second = result.index("THOSE SOFT,\nFEATHERY LAYERS")
                            self.assertLess(first, second)
                            self.assertLess(second, series)
                        else:
                            self.assertNotIn("FEATHERY", result)
