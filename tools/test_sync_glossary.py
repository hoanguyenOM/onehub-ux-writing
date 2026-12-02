import os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sync_glossary as sg  # noqa: E402

SAMPLE = os.path.join(HERE, "fixtures", "glossary_sample.html")


def sample():
    with open(SAMPLE, encoding="utf-8") as f:
        return f.read()


class SyncGlossaryTest(unittest.TestCase):
    def test_parse_sample(self):
        terms = sg.parse(sample())
        self.assertEqual(len(terms), 5)
        ahm = [t for t in terms if t["en"].startswith("AHM")][0]
        self.assertTrue(ahm["warn"])
        self.assertNotIn("⚠", ahm["en"])
        self.assertEqual(ahm["vn"], "Chỉ số Sức khoẻ Tài sản")
        self.assertEqual(ahm["section"], "3 Xếp hạng")
        core = terms[0]
        self.assertEqual((core["en"], core["vn"]), ("Agent", "Môi giới"))

    def test_min_rows_guard(self):
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "sync_glossary.py"),
                            "--file", SAMPLE, "--min-rows", "400",
                            "--out", os.path.join(tempfile.mkdtemp(), "x.csv")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)
        self.assertIn("glossary có ít hơn 400 dòng", r.stdout + r.stderr)

    def test_cli_lists_new_terms(self):
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "sync_glossary.py"),
                            "--file", SAMPLE, "--min-rows", "1",
                            "--out", os.path.join(tempfile.mkdtemp(), "x.csv")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("+ Suggestion", r.stdout)

    def test_diff(self):
        d = sg.diff(sg.parse(sample()), {"Listing ID", "Lưu"})
        self.assertEqual(d["missing"], ["Lưu"])
        self.assertIn("Suggestion", d["new"])
        self.assertNotIn("Listing ID", d["new"])

    def test_load_terms_ui(self):
        md = "# T\n\n| Khái niệm (tên gốc) | Hiển thị |\n|---|---|\n| Listing ID | Mã tin |\n| Lưu | Lưu |\n"
        p = os.path.join(tempfile.mkdtemp(), "terms-ui.md")
        with open(p, "w", encoding="utf-8") as f:
            f.write(md)
        self.assertEqual(sg.load_terms_ui(p), {"Listing ID", "Lưu"})


if __name__ == "__main__":
    unittest.main()
