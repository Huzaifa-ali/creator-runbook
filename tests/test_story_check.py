import json
from pathlib import Path
import sys
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills/creator-runbook"
sys.path.insert(0, str(SKILL / "scripts"))
import story_check


class StoryTests(unittest.TestCase):
    def setUp(self):
        recipe = (SKILL / "references/suspense-reaction.md").read_text(encoding="utf8")
        self.story = json.loads(recipe.split("```json")[1].split("```")[0])

    def test_worked_example_and_portable_format(self):
        self.assertEqual(story_check.validate(self.story, 50)["reveal"], 33)
        fmt = json.loads((SKILL / "examples/suspense-reaction.json").read_text())
        self.assertEqual(fmt["opening"], fmt["closing"])
        self.assertNotIn("voice", fmt["speech"])

    def test_reject_spoiled_order_and_truncated_close(self):
        for name, when in [("opening", .5), ("clue", -1), ("mechanism", 33),
                           ("reveal", 43), ("return", float("nan")), ("last_word_end", 49.98)]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                story_check.validate(dict(self.story, seconds={**self.story["seconds"], name: when}), 50)

    def test_missing_evidence_limit_or_decision(self):
        for key in ["source", "limit", "decision"]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                story_check.validate({**self.story, key: " "}, 50)

    def test_select_declared_cues_only_and_keep_them_in_order(self):
        self.story["seconds"]["other"] = 21
        self.story["seconds"] = dict(reversed(list(self.story["seconds"].items())))
        self.assertEqual(tuple(story_check.validate(self.story, 50)), story_check.CUES)
