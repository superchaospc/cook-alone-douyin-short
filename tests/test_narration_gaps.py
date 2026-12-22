from array import array
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from narration_gaps import RATE, analyze


class NarrationGaps(unittest.TestCase):
    def test_measures_across_channels_excludes_head_tail_and_internal_pause(self):
        audio = array("f", [0]) * (RATE * 8)
        audio[200] = .3
        audio[2*RATE-1] = -.2
        audio[5*RATE] = .1
        rows = [{"id": "A", "start": 0}, {"id": "B", "start": 2}]
        report = analyze(audio, rows)
        self.assertEqual(report["gaps"], [dict(after="A", before="B", start=1.0,
                                               end=2.5, seconds=1.5, review=True)])
        self.assertEqual(report["mean_seconds"], 1.5)
        self.assertEqual(analyze(audio, rows, 1.5)["review_count"], 0)

    def test_handles_one_line_and_rejects_bad_windows(self):
        audio = [.2, .2, 0, 0]
        self.assertIsNone(analyze(audio, [{"start": 0}])["max_seconds"])
        for starts in ([], [0, 0], [-1], [0, 2], [0, 1/RATE]):
            with self.subTest(starts=starts), self.assertRaises(ValueError):
                analyze(audio, [{"start": t} for t in starts])
