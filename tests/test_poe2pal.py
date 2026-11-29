import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_index  # noqa: E402
import poe2pal  # noqa: E402

CASES = sorted((ROOT / "tests" / "cases").glob("*.json"))
CHECKPOINTS = poe2pal.load_checkpoints(ROOT / "checkpoints.json")


def load_case(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


class CaseCorpus(unittest.TestCase):
    def test_corpus_not_empty(self):
        self.assertTrue(CASES, "no case files found in tests/cases")

    def test_each_case_matches_expected(self):
        for path in CASES:
            with self.subTest(case=path.name):
                case = load_case(path)
                runs = poe2pal.parse_lines(case["log"], CHECKPOINTS)
                actual = [poe2pal.run_to_dict(r, CHECKPOINTS) for r in runs]
                self.assertEqual(actual, case["expected"], case["description"])

    def test_every_checkpoint_reached_in_some_case(self):
        reached = set()
        for path in CASES:
            for run in load_case(path)["expected"]:
                reached.update(name for name, ts in run.items() if ts is not None)
        for checkpoint in CHECKPOINTS:
            with self.subTest(checkpoint=checkpoint.name):
                self.assertIn(
                    checkpoint.name, reached,
                    f"checkpoint '{checkpoint.name}' is not reached in any case",
                )

    def test_index_is_up_to_date(self):
        on_disk = (ROOT / "tests" / "cases" / "INDEX.md").read_text(encoding="utf-8")
        self.assertEqual(
            on_disk, build_index.build_index(),
            "INDEX.md is stale: run python tests/build_index.py",
        )


class Durations(unittest.TestCase):
    def test_minutes_seconds(self):
        self.assertEqual(poe2pal.format_duration(132), "2:12")

    def test_hours(self):
        self.assertEqual(poe2pal.format_duration(3725), "1:02:05")

    def test_unreached(self):
        self.assertEqual(poe2pal.format_duration(None), "-")


if __name__ == "__main__":
    unittest.main()
