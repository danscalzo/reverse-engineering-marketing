import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "skills/reverse-engineering-marketing/scripts"))
import check_report  # noqa: E402
import gtm_scan  # noqa: E402

LEDGER = """
| ID | Claim | Class | Evidence | Confidence | Search boundary | Unknowns |
|---|---|---|---|---|---|---|
| E01 | 38 ads | OBSERVED | screenshot | High | US, active | |
"""


class CheckReport(unittest.TestCase):
    def errors(self, body, ledger=LEDGER):
        return check_report.check(body + "\n" + ledger)[0]

    def test_sample_report_passes(self):
        errors, _ = check_report.check((ROOT / "examples/sample-report.md").read_text(encoding="utf-8"))
        self.assertEqual(errors, [])

    def test_valid_italian_report(self):
        self.assertEqual(self.errors("| # | Domanda | Classe |\n|---|---|---|\n| 1 | 38 annunci [E01] | OBSERVED |\n"), [])

    def test_cited_id_missing_from_ledger(self):
        self.assertIn("E09 is cited", self.errors("Claim [E09], and [E01].")[0])

    def test_range_is_expanded(self):
        self.assertEqual(len(self.errors("See E01-E03.")), 2)

    def test_classed_claim_without_id(self):
        self.assertIn("without an evidence ID", self.errors("| A | B |\n|---|---|\n| big claim | INFERRED |\n")[0])

    def test_unknown_needs_no_id(self):
        self.assertEqual(self.errors("| A | B |\n|---|---|\n| spend | UNKNOWN |\n"), [])

    def test_hypothesis_without_rival(self):
        self.assertIn("no rival", self.errors("| A | B |\n|---|---|\n| hook | H1 it sells, E01 |\n")[0])

    def test_ledger_problems(self):
        bad = LEDGER + "| E01 | again | OBSERVED | x | High | y | |\n| E02 | no class | | x | | y | |\n| E03 | no evidence | OBSERVED | | | y | |\n"
        text = " ".join(self.errors("", bad))
        for expected in ("twice", "E02 has no class", "E03 has no evidence"):
            self.assertIn(expected, text)

    def test_no_ledger(self):
        self.assertIn("no findings ledger", self.errors("text", "")[0])

    def test_evidence_folder(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertTrue(any("no file" in w for w in check_report.check("E01" + LEDGER, d)[1]))
            (pathlib.Path(d) / "E01-library.png").touch()
            self.assertFalse(any("no file" in w for w in check_report.check("E01" + LEDGER, d)[1]))


class GtmScan(unittest.TestCase):
    def test_escaped_custom_html(self):
        js = r'"vtp_html":"\u003Cscript\u003Efbq(\"init\",\"123456789012\");rdt(\x27init\x27,\x27a2_abc123\x27);\u003C\/script\u003E"'
        self.assertEqual(gtm_scan.scan(js), {"meta_pixel": ["123456789012"], "reddit": ["a2_abc123"]})

    def test_empty(self):
        self.assertEqual(gtm_scan.scan("var a=1;"), {})

    def test_rejects_bad_id(self):
        self.assertEqual(gtm_scan.main(["https://evil.example"]), 2)


if __name__ == "__main__":
    unittest.main()
