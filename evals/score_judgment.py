"""Chấm kết quả chế độ Rà của agent.

Dùng: python3 -I evals/score_judgment.py OUTPUTS.jsonl
Mỗi ca đạt khi: final_text không còn lỗi "cấm"; final_text giữ mọi chuỗi must_keep và mọi
số kèm đơn vị, lời rào (có thể, ước tính, tham khảo, dự kiến, khoảng, chưa gồm, tối đa) trong input;
mỗi dòng bảng có Loại hợp lệ.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_copy as cc  # noqa: E402

HEDGES = ["có thể", "ước tính", "tham khảo", "dự kiến", "khoảng", "chưa gồm", "tối đa"]
NUM = re.compile(r"\d[\d.,]*(?:\s?(?:tỷ|tr|triệu|đ|m²|%/năm|%|năm|tháng|căn))?")


def numbers_and_hedges(case):
    """Số kèm đơn vị và lời rào có trong input; bản sửa phải giữ nguyên."""
    src = " ".join(cc.extract_text(case["input"])) if case["component"] == "html" else case["input"]
    low = src.lower()
    return [m.group(0).rstrip(".,") for m in NUM.finditer(src)] + [h for h in HEDGES if h in low]


LOAI = {"Sửa luôn", "Cần PO quyết", "Giữ nguyên"}


def score(case, out, words):
    problems = []
    text = out.get("final_text", "")
    # Bỏ ghi chú [chờ PO …] trước khi kiểm: đó là ghi chú cho PO, không phải chữ giao diện.
    lines = [re.sub(r"\[[^\]]*\]", "", l) for l in text.split("\n")]
    lines = [l for l in lines if l.strip()]
    found = cc.check(lines, words)
    bans = [f"{f['rule']}:{f['match']}" for f in found if f["level"] == "cấm"]
    if bans:
        problems.append("còn lỗi cấm " + ", ".join(bans))
    for k in list(case["must_keep"]) + numbers_and_hedges(case):
        if k not in text:
            problems.append("mất “" + k + "”")
    bad = [r.get("loai") for r in out.get("table", []) if r.get("loai") not in LOAI]
    if bad:
        problems.append("Loại sai " + str(bad))
    warn = [f"{f['rule']}:{f['match']}" for f in found if f["level"] != "cấm"]
    return problems, warn


def main(path):
    words = cc.load_word_table() + cc.load_terms_avoid()
    with open(os.path.join(ROOT, "evals", "cases.jsonl"), encoding="utf-8") as fh:
        cases = {c["id"]: c for c in map(json.loads, filter(str.strip, fh))}
    with open(path, encoding="utf-8") as fh:
        outs = {o["id"]: o for o in map(json.loads, filter(str.strip, fh))}
    ok = 0
    for cid, case in cases.items():
        if cid not in outs:
            print(f"FAIL {cid} | không có kết quả")
            continue
        problems, warn = score(case, outs[cid], words)
        ok += not problems
        print(("PASS" if not problems else "FAIL"), cid, "|", "; ".join(problems) or "-",
              "| cảnh báo:", ", ".join(warn) or "-")
    print(f"{ok}/{len(cases)} ca đạt")
    return 0 if ok == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
