# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Norsk Anki contributors

import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from split_audio import form_variants, split_card, validate_segments


class SegmentAudioTests(unittest.TestCase):
    def make_card(self, forms=""):
        return {"guid": "stable-guid", "due": 1, "tags": ["verb"],
                "audioFile": "norsk50_ga.mp3", "audioScript": "å gå. går. Jeg går hjem.",
                "fields": {"Audio": "[sound:norsk50_ga.mp3]", "Sentence": "Jeg går hjem.",
                           "Forms": forms, "EnglishForms": '<tr><th scope="row">går</th><td>walks</td></tr>'}}

    def test_present_and_future_are_independent(self):
        original = self.make_card('<tr><th scope="row">Presens</th><td>går</td></tr>'
                                  '<tr><th scope="row">Futurum</th><td>skal gå / vil gå</td></tr>')
        card = split_card(original, {"lemma": "gå"})
        parts = card["audioSegments"]
        self.assertEqual([p["script"] for p in parts if p["label"] == "Presens"], ["går."])
        self.assertEqual([p["script"] for p in parts if p["label"] == "Futurum"], ["skal gå.", "vil gå."])
        self.assertNotIn("Jeg", next(p["script"] for p in parts if p["label"] == "Presens"))
        self.assertIn('data-audio-label="Presens: går"', card["fields"]["Forms"])
        self.assertIn('[sound:', card["fields"]["EnglishForms"])
        self.assertEqual(card["guid"], original["guid"])
        self.assertEqual(original["audioFile"], "norsk50_ga.mp3")
        validate_segments(card)

    def test_missing_forms_and_descriptions_have_no_audio(self):
        original = self.make_card('<tr><th scope="row">Imperativ</th><td>—</td></tr>'
                                  '<tr><th scope="row">Bøyning</th><td>Bøyes ikke i denne bruken</td></tr>')
        card = split_card(original, {"lemma": "gå"})
        self.assertEqual(len(card["audioSegments"]), 2)
        self.assertNotIn('[sound:', card["fields"]["Forms"])

    def test_noun_article_shorthand_reads_full_forms(self):
        self.assertEqual(form_variants("ei / en bok"), ["ei bok", "en bok"])
        self.assertEqual(form_variants("en / ei / et"), ["en", "ei", "et"])
        self.assertEqual(form_variants("boka / boken"), ["boka", "boken"])

    def test_variant_and_example_controls_are_separate(self):
        original = self.make_card()
        original["fields"]["Variants"] = '<div class="aliases">kjommi</div>'
        card = split_card(original, {"lemma": "tjommi", "display": "tjommi", "aliases": ["kjommi"]})
        parts = card["audioSegments"]
        self.assertEqual(next(p["script"] for p in parts if p["label"] == "Variant"), "kjommi.")
        self.assertEqual(next(p["script"] for p in parts if p["id"] == "example"), "Jeg går hjem.")
        self.assertIn('data-audio-label="Variant: kjommi"', card["fields"]["Variants"])
        self.assertEqual(split_card(card, {}), card)
        broken = copy.deepcopy(card)
        broken["fields"]["Variants"] = "kjommi"
        with self.assertRaises(ValueError):
            validate_segments(broken)


if __name__ == "__main__":
    unittest.main()
