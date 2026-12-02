import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
WORDS = os.path.join(HERE, "..", "onehub-ux-writing", "references", "anti-patterns.md")
TERMS = os.path.join(HERE, "..", "onehub-ux-writing", "references", "terms-ui.md")

import check_copy as cc  # noqa: E402


def rules(lines):
    return [f["rule"] for f in cc.check(lines, cc.load_word_table(WORDS))]


CARD = [
    "Kế hoạch tài chính",
    'Khách hỏi "mỗi tháng trả bao nhiêu?" - trả lời ngay',
    "Nhập giá căn, tiền có sẵn và mức trả mong muốn. Có ngay số trả tháng đầu, "
    "lịch trả nợ từng năm, tổng lãi và dòng tiền còn lại để tư vấn khách tự tin.",
    "Lập kế hoạch ngay",
]


class CheckCopyTest(unittest.TestCase):
    def test_flags_sample_card(self):
        found = rules(CARD)
        self.assertIn("CLAUSE_DASH", found)
        self.assertIn("STRAIGHT_QUOTE", found)
        self.assertGreaterEqual(found.count("WORD:ngay"), 3)
        self.assertIn("WORD:Có ngay", found)

    def test_allows_ranges_codes_names(self):
        ok = ["Giá 2–3 tỷ", "Mã LS-172062009", "Quận 1, Luật Đất đai",
              "Mở Deal Room", "OneHub AI gợi ý", "Hồ sơ khách hàng"]
        self.assertEqual(rules(ok), [])

    def test_dash_after_code_before_word(self):
        self.assertIn("CLAUSE_DASH", rules(["L2 - Đối tác cố vấn"]))
        self.assertEqual(rules(["Giá 2 - 3 tỷ"]), [])

    def test_em_dash(self):
        self.assertIn("EM_DASH", rules(["Tính khoản trả — nhanh"]))

    def test_html_extraction(self):
        html = ('<style>.a{}</style><script>x="!"</script>'
                '<button title="Lưu!">Lưu</button><input placeholder="Nhập giá...">')
        found = rules(cc.extract_text(html))
        self.assertEqual(sorted(found), ["EXCLAIM", "THREE_DOTS"])

    def test_mixed_address(self):
        self.assertIn("MIXED_ADDRESS", rules(["Bạn đã lưu nhu cầu.", "Quý khách vui lòng chờ."]))

    def test_title_case(self):
        self.assertIn("TITLE_CASE", rules(["Đăng Nguồn Hàng Mới"]))

    def test_person_name_mid_sentence_not_title_case(self):
        self.assertEqual(rules(["Gọi lại chị Trần Thu Hà lúc 15:00"]), [])

    def test_superlative_is_ban_and_cli_exit(self):
        found = cc.check(["Nền tảng số 1"], cc.load_word_table(WORDS))
        self.assertTrue(any(f["level"] == "cấm" for f in found))
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("Nền tảng số 1\n")
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "check_copy.py"), f.name],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)

    def test_clean_file_exit_zero(self):
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("Tính khoản trả hằng tháng\n")
        r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "check_copy.py"), f.name],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_terms_avoid_flags_old_cp_labels(self):
        words = cc.load_word_table(WORDS) + cc.load_terms_avoid(TERMS)
        for old in ["BĐS của tôi", "Tạo nhu cầu mua", "3 căn mới khớp",
                    "Khai báo tài sản", "Nhận tư vấn", "Hồ sơ & hợp đồng"]:
            found = [f["rule"] for f in cc.check([old], words)]
            self.assertTrue(any(r.startswith("TERM:") for r in found), old)

    def test_terms_avoid_uppercase_entry_is_case_sensitive(self):
        avoid = cc.load_terms_avoid(TERMS)
        self.assertTrue(cc.check(["Của tôi"], avoid))
        self.assertEqual(cc.check(["Bất động sản của tôi"], avoid), [])

    def test_terms_avoid_never_hits_display_values(self):
        avoid = cc.load_terms_avoid(TERMS)
        shown = cc.load_terms_display(TERMS)
        self.assertGreater(len(shown), 100)
        hits = [(f["text"], f["rule"]) for f in cc.check(shown, avoid)]
        self.assertEqual(hits, [])

    def test_dash_across_inline_markup(self):
        html = "<h2>Khách hỏi <em>“mỗi tháng trả bao nhiêu?”</em> - trả lời ngay</h2>"
        self.assertIn("CLAUSE_DASH", rules(cc.extract_text(html)))

    def test_copy_inside_script_is_checked(self):
        html = ('<div id="root"></div><script type="text/babel">'
                'const T = () => <h1>Quản Lý Nhu Cầu Của Tôi</h1>; const b = "Lập kế hoạch ngay!";'
                '</script>')
        found = rules(cc.extract_text(html))
        self.assertIn("TITLE_CASE", found)
        self.assertIn("EXCLAIM", found)

    def test_lowercase_diacritics_not_title_case(self):
        self.assertNotIn("TITLE_CASE", rules(["Đã đăng ảnh ở đây", "Đã đăng ảnh"]))

    def test_so_1_in_address_not_banned(self):
        found = cc.check(["Tháp số 1", "Căn hộ tầng số 1, Quận 1"], cc.load_word_table(WORDS))
        self.assertFalse([f for f in found if f["level"] == "cấm"])

    def test_old_tone_marks_flagged(self):
        self.assertIn("WORD:dấu kiểu cũ", rules(["Hủy yêu cầu"]))
        self.assertIn("WORD:dấu kiểu cũ", rules(["Xóa tin đăng"]))
        self.assertNotIn("WORD:dấu kiểu cũ", rules(["Huỷ yêu cầu", "Xoá tin đăng"]))


if __name__ == "__main__":
    unittest.main()
