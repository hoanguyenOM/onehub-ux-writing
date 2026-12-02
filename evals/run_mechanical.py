"""Chạy check_copy trên input của từng ca; expected_rules phải nằm trong kết quả.

expected_rules == ["NONE"] nghĩa là input phải sạch (không có phát hiện nào).
Dùng: python3 -I evals/run_mechanical.py
"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_copy as cc  # noqa: E402


def lines_of(case):
    if case["component"] == "html":
        return cc.extract_text(case["input"])
    return [l for l in case["input"].split("\n") if l.strip()]


def main():
    words = cc.load_word_table() + cc.load_terms_avoid()
    fails = 0
    with open(os.path.join(ROOT, "evals", "cases.jsonl"), encoding="utf-8") as fh:
        cases = [json.loads(l) for l in fh if l.strip()]
    for c in cases:
        found = {f["rule"] for f in cc.check(lines_of(c), words)}
        if c["expected_rules"] == ["NONE"]:
            ok, miss = not found, sorted(found)
        else:
            miss = sorted(set(c["expected_rules"]) - found)
            ok = not miss
        fails += not ok
        print(("PASS" if ok else "FAIL"), c["id"], "" if ok else miss)
    print(f"{len(cases) - fails}/{len(cases)} ca đạt")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
