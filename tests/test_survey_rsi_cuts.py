from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import survey_round as sr


class SurveyRoundRsiAdversarialCutsTest(unittest.TestCase):
    def test_labels_and_placeholder_caches_resist_caller_mutation(self) -> None:
        lbl = sr.labels("en")
        orig_first = lbl["brief_headings"][0]
        lbl["brief_headings"].append("POISON")
        lbl["empty"] = "POISON"
        fresh = sr.labels("en")
        self.assertEqual(fresh["brief_headings"][0], orig_first)
        self.assertNotIn("POISON", fresh["brief_headings"])
        self.assertNotEqual(fresh["empty"], "POISON")

        ph = sr.placeholder_values("en")
        ph.add("POISON_LINE")
        self.assertTrue(sr.is_substantive_line("POISON_LINE", "en"))

    def test_section_body_and_has_heading_handle_eof_crlf_and_regex_metachars(self) -> None:
        self.assertTrue(sr.has_heading("## A  \r\n", "A"))
        self.assertEqual(sr.section_body("## A\nhello\n## B", "B"), "")
        self.assertEqual(sr.section_body("## A\r\nhello\r\n## B\r\nworld", "A"), "hello\r\n")
        self.assertEqual(sr.section_body("## C++ (v2) [beta]  \nline1\n## Next", "C++ (v2) [beta]"), "line1\n")
        self.assertEqual(sr.section_body("## A\n## B\nbody", "A"), "")

    def test_compute_discrete_cvar_ignores_zero_prob_extremes_at_alpha_one(self) -> None:
        self.assertAlmostEqual(sr.compute_discrete_cvar([10.0, 999.0], [1.0, 0.0], 1.0), 10.0, places=9)
        self.assertAlmostEqual(sr.compute_discrete_cvar([999.0, -5.0, 10.0], [0.0, 0.4, 0.6], 1.0), 10.0, places=9)
        self.assertAlmostEqual(sr.compute_discrete_cvar([5.0, 10.0], [0.0, 0.0], 1.0), 0.0, places=9)
        self.assertAlmostEqual(sr.compute_discrete_cvar([-10.0, -2.0], [0.5, 0.5], 1.0), -2.0, places=9)
        self.assertAlmostEqual(sr.compute_discrete_cvar([10.0, 999.0], [1.0, 0.0], 1.2), 10.0, places=9)


if __name__ == "__main__":
    unittest.main()
