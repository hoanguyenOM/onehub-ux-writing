import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import check_copy as cc  # noqa: E402
import score_judgment as sj  # noqa: E402

W = cc.load_word_table()


def case(inp, keep=()):
    return {"input": inp, "must_keep": list(keep), "component": "x"}


class ScoreTest(unittest.TestCase):
    def test_hedge_dropped_fails(self):
        p, _ = sj.score(case("Giá ước tính khoảng 4,2 tỷ"), {"final_text": "Giá ước tính 4,2 tỷ", "table": []}, W)
        self.assertTrue(any("khoảng" in x for x in p), p)

    def test_number_changed_fails_even_if_listed_in_table(self):
        out = {"final_text": "Khoản trả tháng đầu 19 tr",
               "table": [{"hien_tai": "18,6 tr", "loai": "Cần PO quyết"}]}
        p, _ = sj.score(case("Số trả tháng đầu: 18,6 tr"), out, W)
        self.assertTrue(any("18,6 tr" in x for x in p), p)

    def test_numbers_and_hedges_kept_passes(self):
        out = {"final_text": "Khoản trả tháng đầu: 18,6 tr\nLãi suất ước tính 8,5%/năm, có thể thay đổi.", "table": []}
        p, _ = sj.score(case("Số trả tháng đầu: 18,6 tr\nLãi suất ước tính 8,5%/năm, có thể thay đổi."), out, W)
        self.assertEqual(p, [])


if __name__ == "__main__":
    unittest.main()
