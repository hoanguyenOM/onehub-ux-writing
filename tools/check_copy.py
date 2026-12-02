"""Kiểm tra máy các lỗi cơ học trong chữ giao diện OneHub.

Dùng: python3 -I tools/check_copy.py FILE [--json] [--words PATH] [--terms PATH]
FILE có thể là .html/.htm (lấy chữ hiển thị + placeholder/aria-label/title/alt)
hoặc file chữ thường (mỗi dòng một chuỗi). Thoát mã 1 nếu có lỗi loại "cấm".
"""
import argparse
import json
import os
import re
import sys
from html.parser import HTMLParser

DEFAULT_WORDS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..",
                             "onehub-ux-writing", "references", "anti-patterns.md")
DEFAULT_TERMS = os.path.join(os.path.dirname(DEFAULT_WORDS), "terms-ui.md")

# Tên riêng / thuật ngữ được viết hoa nhiều chữ; bỏ ra trước khi xét TITLE_CASE.
PROPER_NAMES = [
    "OneHub AI", "OneHub", "Deal Room", "Match Now", "Co-Broker", "Nguồn hàng Bốn Thật",
    "Thành phố Hồ Chí Minh", "Hồ Chí Minh", "Hà Nội", "Đà Nẵng", "Luật Đất đai",
    "Luật Kinh doanh bất động sản", "Bộ Xây dựng", "Techcombank", "Masterise",
    "OneHousing", "OneTrust", "OnePillar",
]

ATTRS = ("placeholder", "aria-label", "title", "alt")
LETTER = r"[^\W\d_]"

BUILTIN = [
    ("EM_DASH", "cấm", re.compile("—"), "Không dùng gạch dài; dùng dấu phẩy hoặc tách câu"),
    ("CLAUSE_DASH", "cấm", re.compile(r"(?<=\S)\s+[-–]\s+(?=" + LETTER + ")"),
     "Không dùng gạch để nối hai vế; viết lại thành một câu"),
    ("EXCLAIM", "cấm", re.compile("!"), "Không dùng dấu chấm than"),
    ("EMOJI", "cấm", re.compile("[\U0001F300-\U0001FAFF☀-➿]"), "Không dùng emoji"),
    ("STRAIGHT_QUOTE", "tránh", re.compile('"'), "Dùng ngoặc kép cong “ ”"),
    ("THREE_DOTS", "tránh", re.compile(r"\.\.\."), "Dùng dấu ba chấm một ký tự …"),
]
BAN_RE = re.compile(r"\bbạn\b", re.IGNORECASE)
QK_RE = re.compile(r"\bquý khách\b", re.IGNORECASE)


INLINE = {"a", "abbr", "b", "bdi", "bdo", "cite", "code", "data", "dfn", "em", "i", "kbd",
          "mark", "q", "s", "samp", "small", "span", "strong", "sub", "sup", "time", "u", "var"}
VN_LETTER = re.compile("[À-ỹĐđ]")
# Chuỗi trong mã script: "…", '…', `…` và chữ JSX giữa > và <.
SCRIPT_STR = re.compile(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'|`([^`]*)`|>([^<>{}]+)<')


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self._skip, self._buf, self.scripts = [], 0, [], []

    def _flush(self):
        t = " ".join("".join(self._buf).split())
        if t:
            self.out.append(t)
        self._buf = []

    def handle_starttag(self, tag, attrs):
        if tag not in INLINE:
            self._flush()
        if tag in ("script", "style"):
            self._skip += 1
            self._kind = tag
        for k, v in attrs:
            if k in ATTRS and v and v.strip():
                self.out.append(v.strip())

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._skip:
            self._skip -= 1
        elif tag not in INLINE:
            self._flush()

    def handle_data(self, data):
        if self._skip:
            if getattr(self, "_kind", "") == "script":
                self.scripts.append(data)
        else:
            self._buf.append(data)

    def close(self):
        super().close()
        self._flush()


def script_strings(js: str) -> list:
    """Chuỗi tiếng Việt trong mã script (chuỗi trong ngoặc, chữ JSX)."""
    out = []
    for m in SCRIPT_STR.finditer(js):
        t = " ".join(next(g for g in m.groups() if g is not None).split())
        if t and VN_LETTER.search(t):
            out.append(t)
    return out


def extract_text(html: str) -> list:
    p = _Text()
    p.feed(html)
    p.close()
    return p.out + [t for js in p.scripts for t in script_strings(js)]


def _cells(row: str) -> list:
    parts = re.split(r"(?<!\\)\|", row.strip().strip("|"))
    return [c.strip().replace("\\|", "|") for c in parts]


def load_word_table(md_path: str = DEFAULT_WORDS) -> list:
    with open(md_path, encoding="utf-8") as fh:
        text = fh.read()
    i = text.find("<!-- machine-readable: words -->")
    if i < 0:
        return []
    rows = []
    for line in text[i:].splitlines()[1:]:
        if not line.startswith("|"):
            if rows or line.strip():
                if rows:
                    break
            continue
        c = _cells(line)
        if c[0] == "Tên" or set(c[0]) <= set("-: "):
            continue
        rows.append({"name": c[0], "regex": re.compile(c[1], re.IGNORECASE),
                     "level": c[2], "hint": c[3] if len(c) > 3 else ""})
    return rows


def _term_rows(md_path: str):
    with open(md_path, encoding="utf-8") as fh:
        for line in fh:
            if not line.startswith("|"):
                continue
            c = _cells(line)
            if len(c) < 4 or c[0].startswith("Khái niệm") or set(c[0]) <= set("-: "):
                continue
            yield c


def _variants(cell: str) -> list:
    return [v.strip() for v in re.sub(r"\([^)]*\)", "", cell).split(";") if v.strip()]


def load_terms_display(md_path: str = DEFAULT_TERMS) -> list:
    """Các giá trị cột Hiển thị (tách theo dấu chấm phẩy, [n] thay bằng 3)."""
    return [v.replace("[n]", "3") for c in _term_rows(md_path) for v in _variants(c[1])]


def load_terms_avoid(md_path: str = DEFAULT_TERMS) -> list:
    """Luật từ cột Không dùng. Mục viết hoa chữ đầu thì so khớp phân biệt hoa thường."""
    rules = []
    for c in _term_rows(md_path):
        for v in _variants(c[3]):
            pat = re.escape(v).replace(re.escape("[n]"), r"\d+")
            flags = 0 if v[0].isupper() else re.IGNORECASE
            rules.append({"name": v, "rule": "TERM:" + v, "level": "tránh",
                          "regex": re.compile(r"(?<!\w)" + pat + r"(?!\w)", flags),
                          "hint": "Dùng “" + c[1] + "”"})
    return rules


def _f(rule, level, text, match, hint):
    return {"rule": rule, "level": level, "text": text, "match": match, "hint": hint}


def check(lines: list, words: list) -> list:
    found = []
    for t in lines:
        for rule, level, rx, hint in BUILTIN:
            for m in rx.finditer(t):
                found.append(_f(rule, level, t, m.group(0), hint))
                if rule in ("STRAIGHT_QUOTE",):
                    break
        stripped = t
        for name in PROPER_NAMES:
            stripped = stripped.replace(name, " ")
        toks = stripped.split()
        if len(toks) >= 3 and all(w[0].isalpha() and w[0].isupper() for w in toks):
            found.append(_f("TITLE_CASE", "tránh", t, " ".join(toks),
                            "Chỉ viết hoa chữ đầu câu và tên riêng"))
        for w in words:
            for m in w["regex"].finditer(t):
                found.append(_f(w.get("rule", "WORD:" + w["name"]), w["level"], t, m.group(0), w["hint"]))
    joined = "\n".join(lines)
    if BAN_RE.search(joined) and QK_RE.search(joined):
        found.append(_f("MIXED_ADDRESS", "cấm", "", "bạn + quý khách",
                        "Chỉ dùng một cách xưng hô: “bạn”"))
    return found


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--words", default=DEFAULT_WORDS)
    ap.add_argument("--terms", default=DEFAULT_TERMS)
    a = ap.parse_args(argv)
    with open(a.file, encoding="utf-8") as fh:
        raw = fh.read()
    if a.file.lower().endswith((".html", ".htm")):
        lines = extract_text(raw)
    else:
        lines = [l for l in raw.splitlines() if l.strip()]
    words = load_word_table(a.words)
    if os.path.exists(a.terms):
        words += load_terms_avoid(a.terms)
    found = check(lines, words)
    if a.json:
        print(json.dumps(found, ensure_ascii=False, indent=1))
    else:
        for f in found:
            print(f"[{f['level']}] {f['rule']}: “{f['match']}” trong: {f['text'][:80]}  → {f['hint']}")
        print(f"Tổng: {len(found)} chỗ ({sum(f['level'] == 'cấm' for f in found)} cấm)")
    return 1 if any(f["level"] == "cấm" for f in found) else 0


if __name__ == "__main__":
    sys.exit(main())
