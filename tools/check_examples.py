"""Rà các dòng "Nên:/Sau:" (phải sạch) và "Không nên:/Trước:" (phải bị bắt, trừ khi ghi chú) trong references/."""
import glob, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_copy as cc

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "onehub-ux-writing")
words = cc.load_word_table() + cc.load_terms_avoid()
bad_clean, good_dirty = [], []
for p in sorted(glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)):
    manual = False
    for line in open(p, encoding="utf-8"):
        if line.startswith("**") or line.startswith("#"):
            manual = "(chỉ người đọc phát hiện)" in line
        m = re.match(r"\s*- (Nên|Sau|Không nên|Trước|Ngắn|Đầy đủ[^:]*|Chỉ khi[^:]*): (.+)", line)
        if not m:
            continue
        kind, text = m.group(1), m.group(2).strip()
        text = re.sub(r"\[[^\]]+\]", "", text)  # bỏ [nút] và [placeholder]
        found = [f for f in cc.check([text], words)]
        name = os.path.relpath(p, ROOT)
        if kind in ("Không nên", "Trước"):
            if not found and not manual and "(chỉ người đọc phát hiện)" not in line:
                bad_clean.append(f"{name}: {text}")
        else:
            if found:
                good_dirty.append(f"{name}: {text} -> {[f['rule'] for f in found]}")
print("Câu tốt bị bắt:", len(good_dirty)); [print("  ", x) for x in good_dirty]
print("Câu xấu không bị bắt:", len(bad_clean)); [print("  ", x) for x in bad_clean]
sys.exit(1 if good_dirty else 0)
