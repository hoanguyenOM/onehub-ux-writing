"""Lấy glossary OneHub, lưu bản chụp CSV, và so với terms-ui.md.

Dùng: python3 -I tools/sync_glossary.py [--url URL | --file PATH] [--min-rows 400]
                                        [--out glossary/glossary-snapshot.csv] [--terms PATH]
Script không sửa terms-ui.md; chỉ in danh sách thuật ngữ mới và thuật ngữ không còn trong glossary.
"""
import argparse
import csv
import html
import os
import re
import sys
import urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
URL = "https://onehubguide.vercel.app/glossary.html"
TERMS = os.path.join(ROOT, "onehub-ux-writing", "references", "terms-ui.md")
OUT = os.path.join(ROOT, "glossary", "glossary-snapshot.csv")
FIELDS = ["section", "en", "vn", "definition", "source", "warn"]


def _txt(fragment: str) -> str:
    t = re.sub(r"<[^>]+>", " ", fragment)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def _clean(name: str):
    warn = "⚠" in name
    return name.replace("⚠", "").strip(), warn


def parse(page: str) -> list:
    terms, section = [], ""
    for m in re.finditer(r"(?s)<h2[^>]*>(.*?)</h2>|<tr[^>]*>(.*?)</tr>", page):
        if m.group(1) is not None:
            section = _txt(m.group(1))
            continue
        row = m.group(2)
        if "<th" in row or "nên tránh" in section.lower():
            continue
        cells = re.findall(r"(?s)<td[^>]*>(.*?)</td>", row)
        if len(cells) < 3:
            continue
        core = re.search(r"(?s)<h3[^>]*>(.*?)</h3>.*?core-vi[^>]*>(.*?)<", cells[0])
        if core:
            en, vn = _txt(core.group(1)), _txt(core.group(2))
            definition, source = _txt(cells[1]), _txt(cells[-1])
        else:
            en, vn = _txt(cells[0]), _txt(cells[1])
            definition, source = _txt(cells[2]), _txt(cells[-1]) if len(cells) > 3 else ""
        en, w1 = _clean(en)
        vn, w2 = _clean(vn)
        terms.append({"section": section, "en": en, "vn": vn, "definition": definition,
                      "source": source, "warn": w1 or w2})
    return terms


def load_terms_ui(md_path: str = TERMS) -> set:
    keys = set()
    if not os.path.exists(md_path):
        return keys
    with open(md_path, encoding="utf-8") as f:
        for line in f:
            if not line.startswith("|"):
                continue
            first = line.strip().strip("|").split("|")[0].strip()
            if first and not set(first) <= set("-: ") and not first.startswith("Khái niệm"):
                keys.add(first.replace("⚠", "").strip())
    return keys


def diff(terms: list, ui_keys: set) -> dict:
    gloss = {t["en"] for t in terms}
    return {"new": sorted(gloss - ui_keys), "missing": sorted(ui_keys - gloss)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default=URL)
    ap.add_argument("--file")
    ap.add_argument("--min-rows", type=int, default=400)
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--terms", default=TERMS)
    a = ap.parse_args(argv)
    if a.file:
        with open(a.file, encoding="utf-8") as f:
            page = f.read()
    else:
        with urllib.request.urlopen(a.url, timeout=30) as r:
            page = r.read().decode("utf-8")
    terms = parse(page)
    if len(terms) < a.min_rows:
        print(f"Lỗi: glossary có ít hơn {a.min_rows} dòng (đọc được {len(terms)}). "
              "Trang có thể đã đổi cấu trúc; không ghi CSV.", file=sys.stderr)
        return 2
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(terms)
    d = diff(terms, load_terms_ui(a.terms))
    print(f"Đã ghi {len(terms)} thuật ngữ vào {a.out}")
    print(f"Có trong glossary, chưa có trong terms-ui.md: {len(d['new'])}")
    vn = {t["en"]: t["vn"] for t in terms}
    for k in d["new"]:
        print("  +", k, "→", vn.get(k, ""))
    print(f"Có trong terms-ui.md, không có trong glossary: {len(d['missing'])}")
    for k in d["missing"]:
        print("  -", k)
    return 0


if __name__ == "__main__":
    sys.exit(main())
