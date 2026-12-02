# OneHub UX Writing Skill Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the `onehub-ux-writing` skill (rules, term list, component patterns, disclaimers, examples), two maintenance tools, an eval set, and a README block for OneHub PlatForm DS.

**Architecture:** The skill folder is the single source. A machine-readable word table inside `anti-patterns.md` feeds `check_copy.py`, so rules and checker cannot drift. `sync_glossary.py` turns the Vercel glossary into a CSV and diffs it against `terms-ui.md`. Publishing to the Design System artifact happens only after the owner says yes.

**Tech Stack:** Markdown skill files; Python 3 standard library only (no pip installs); pytest if available, otherwise `python3 -m unittest`.

**Spec:** `DESIGN.md` (same folder). Research notes: `research/`.

**Root:** `/Users/hoangnguyen21/Downloads/OneHub 2027/01_Material/OneHub UX Writing/` (not a git repo: no commit steps; each task ends with its checks passing).

## Global Constraints

- All Vietnamese copy in the skill obeys its own rules: no em dash (—), no dash joining two clauses, no "!", no emoji, sentence case, curly quotes “ ”, ellipsis "…", tone marks "hoá, huỷ, xoá, khoẻ", "y" in "tỷ, kỹ, lý".
- Address the portal user as "bạn"; buyers/sellers are "khách hàng"; the platform as subject is "OneHub", never "chúng tôi"; AI is "OneHub AI".
- Numbers: 4,85 tỷ · 2.418 căn · 35 tr/m² · 100.000.000 đ; en dash only for numeric ranges in tables/stat cards.
- README block stays 25–30 lines.
- Customer Portal §0J.5 target labels are fixed; the skill never proposes changing them.
- Disclaimers carry "Bản nháp, chưa duyệt pháp chế" in the file (not in UI) until legal approves.
- Python tools: stdlib only, run with `python3 -I`.

## Review Focus

1. **Prototype HTML as input** to `check_copy.py`: text inside `<script>`/`<style>`, attributes and CSS must not produce findings; visible text and `placeholder`/`aria-label`/`title` attributes must.
2. **Legit dashes and capitals:** "2–3 tỷ", codes like "LS-172062009", proper names "Quận 1", "Luật Đất đai", "OneHub AI", "Deal Room" must not be flagged; "Khách hỏi … - trả lời ngay" must be.
3. **Glossary page changes shape:** `sync_glossary.py` must fail loudly (non-zero exit, message) if it parses fewer than 400 rows, instead of writing a near-empty CSV.
4. **Review mode changing numbers or hedges:** eval cases must check every number and "có thể/ước tính/tham khảo" in the input survives in the output.
5. **Mixed address forms** ("bạn" + "quý khách" on one screen) must be flagged.

---

### Task 1: Copy checker

**Files:**
- Create: `tools/check_copy.py`
- Create: `tools/test_check_copy.py`
- Create (stub for the word table, filled in Task 3): `onehub-ux-writing/references/anti-patterns.md`

**Interfaces:**
- Produces: `extract_text(html: str) -> list[str]` (visible text + placeholder/aria-label/title/alt values); `load_word_table(md_path: str) -> list[dict]` reading the table after the marker `<!-- machine-readable: words -->` with columns `Mẫu | Loại | Gợi ý` (Mẫu is a regex, Loại ∈ {cấm, tránh}); `check(lines: list[str], words: list[dict]) -> list[Finding]` where `Finding = dict(rule:str, text:str, match:str, hint:str)`; CLI `python3 -I tools/check_copy.py FILE [--json]`, exit 1 if any `cấm` finding.

Built-in rules (ids): `EM_DASH` (—), `CLAUSE_DASH` (letter + space + `-`/`–` + space + letter), `EXCLAIM` (!), `EMOJI`, `STRAIGHT_QUOTE` ("…" pairs around Vietnamese words), `THREE_DOTS` (...), `TITLE_CASE` (≥3 consecutive capitalised Vietnamese words not in the proper-name allowlist at the top of the file), `MIXED_ADDRESS` (both "bạn" and "quý khách" in one input), plus each row of the word table.

- [ ] **Step 1: Write failing tests** in `tools/test_check_copy.py`:
  - `test_flags_sample_card`: the DESIGN.md card text yields `CLAUSE_DASH`, `STRAIGHT_QUOTE`, and word-table hits for "ngay" (≥3) and "Có ngay".
  - `test_allows_ranges_codes_names`: "Giá 2–3 tỷ", "Mã LS-172062009", "Quận 1, Luật Đất đai", "Mở Deal Room", "OneHub AI gợi ý" → no findings.
  - `test_html_extraction`: `<style>.a{}</style><script>x="!"</script><button title="Lưu!">Lưu</button><input placeholder="Nhập giá...">` → findings only `EXCLAIM` (from title) and `THREE_DOTS`.
  - `test_mixed_address`: "Bạn đã lưu. Quý khách vui lòng…" → `MIXED_ADDRESS`.
  - `test_superlative_is_ban`: "Nền tảng số 1" → a `cấm` finding and exit code 1 via CLI.
- [ ] **Step 2:** Run `cd tools && python3 -I -m pytest -q test_check_copy.py` (or `python3 -I -m unittest test_check_copy`). Expected: fail (module missing).
- [ ] **Step 3:** Implement `tools/check_copy.py` with `html.parser.HTMLParser`; put a minimal word table (ngay, Có ngay, số 1, duy nhất, tốt nhất, nhất, thất bại, một cách, thực hiện việc, tiến hành, được … bởi, chỉ cần, dễ dàng) in the stub `anti-patterns.md` so tests can load it.
- [ ] **Step 4:** Re-run tests. Expected: all pass.

### Task 2: Glossary sync

**Files:**
- Create: `tools/sync_glossary.py`, `tools/test_sync_glossary.py`, `tools/fixtures/glossary_sample.html` (3 sections, ~6 rows, including one core-concept row whose EN and VN share a cell, one ⚠ row)
- Output: `glossary/glossary-snapshot.csv`

**Interfaces:**
- Produces: `parse(html: str) -> list[Term]` with `Term = dict(section, en, vn, definition, source, warn: bool)`; `load_terms_ui(md_path) -> set[str]` (EN keys from first column of `terms-ui.md`); `diff(terms, ui_keys) -> dict(new=list, missing=list)`; CLI `python3 -I tools/sync_glossary.py [--url URL | --file PATH] [--min-rows 400]` writes the CSV and prints the diff.

- [ ] **Step 1: Failing tests:** `test_parse_sample` (row count, ⚠ → `warn=True` and stripped from names, VN Title Case preserved raw), `test_min_rows_guard` (sample with `--min-rows 400` → exit code 2 and message "glossary có ít hơn 400 dòng"), `test_diff` (keys present in terms-ui but not glossary go to `missing`).
- [ ] **Step 2:** Run tests, expect fail.
- [ ] **Step 3:** Implement (reuse the parsing approach already proven in the scratchpad `parse_glossary.py`: section from `<h2>/<h3>`, rows from `<tr>`; fetch with `urllib.request`).
- [ ] **Step 4:** Tests pass; then run live: `python3 -I tools/sync_glossary.py --url https://onehubguide.vercel.app/glossary.html --min-rows 400`. Expected: ~557 rows written.

### Task 3: Rule references

**Files (all under `onehub-ux-writing/references/`):**
- `core-rules.md`: the README block (DESIGN 5.3 + the three research additions) followed by a 12-item self-check list.
- `anti-patterns.md`: sections Văn dịch · Thúc giục và phóng đại · Dấu câu · Khuôn tiêu đề · Cụm bị cắt cụt · Một khái niệm nhiều tên; each item a Không nên / Nên pair in BĐS context; ends with the full machine-readable word table (replaces Task 1 stub, same columns).
- `components.md`: one block per component listed in DESIGN 5.5, fixed template: Mục đích · Khuôn · Độ dài (ký tự) · Nên · Không nên. Length limits (builder's call, record them here): nút ≤ 24, tiêu đề thẻ ≤ 40, toast ≤ 40, nhãn ô nhập ≤ 24, tiêu đề hộp xác nhận ≤ 40, tiêu đề màn trống ≤ 48.
- `states.md`: Đã lưu / Đã gửi / Đã tiếp nhận / Đang được tư vấn / Chưa có dữ liệu / Chưa nhập, plus Đang … / Đã … / Chưa …, from Customer Portal v1.12 §0J.5.
- `disclaimers.md`: 8 contexts from DESIGN 5.6, short + long each, adapted from `research/disclaimers.md` ("chúng tôi" → "OneHub"), each tagged "Bản nháp, chưa duyệt pháp chế"; then the 8 lawyer questions.
- `examples.md`: 12–20 trước/sau pairs incl. the financial-plan card, §0J.5 historical → target pairs (marked cố định), 3–5 strings from the DS `ui_kits`.

- [ ] **Step 1:** Write the files.
- [ ] **Step 2:** Run `python3 -I tools/check_copy.py` over every reference file's "Nên" / "Sau" text (extract with a small loop in the shell, or add `--section-after "Nên"` if simpler). Expected: zero findings on good copy.
- [ ] **Step 3:** Run it over every "Không nên" / "Trước" text. Expected: each item flagged by ≥1 rule, or marked `(chỉ người đọc phát hiện)` in the file when no mechanical rule applies.
- [ ] **Step 4:** Run `python3 -I tools/test_check_copy.py` again (the word table changed). Expected: pass.

### Task 4: UI term list draft

**Files:**
- Create: `onehub-ux-writing/references/terms-ui.md`

Table columns exactly: `Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú`. Sources and rules: DESIGN 5.4 (glossary snapshot from Task 2, §0J.5, navigation trees in `00_Context/01_Canonical_00-14/10_OH_AgentFoundationIA_v2.2.md` and `14_OH_OperationsPortal_v0.6.md`). Include common UI labels (Lưu, Huỷ, Thử lại, Để sau, Xem tất cả, Hoàn tác, Giữ lại). Mark ⚠ terms; mark Working-source labels in Ghi chú. Header note: "Bản đầu do builder soạn, chờ chủ sở hữu duyệt."

- [ ] **Step 1:** Draft 120–180 rows.
- [ ] **Step 2:** `python3 -I tools/sync_glossary.py --file glossary/... ` diff: every `missing` key is either a common UI label or a §0J.5 label (list printed must contain nothing else).
- [ ] **Step 3:** Run `check_copy.py` on the Hiển thị column. Expected: no `TITLE_CASE` or `cấm` findings.

### Task 5: SKILL.md and README block

**Files:**
- Create: `onehub-ux-writing/SKILL.md` (frontmatter `name: onehub-ux-writing`; description in Vietnamese + English trigger words: viết chữ giao diện, UX writing, microcopy, rà chữ, sửa văn phong, nhãn nút, thông báo lỗi, disclaimer, OneHub). Body: when to read which reference; Viết workflow (5 steps, DESIGN 5.2); Rà workflow with output table `Vị trí | Hiện tại | Đề xuất | Lý do | Loại` and Loại ∈ {Sửa luôn, Cần PO quyết, Giữ nguyên}; hard rules (never change numbers, hedges, state meaning, §0J.5 labels; ⚠ terms → Cần PO quyết; ask ≤3 questions). Paths written relative to the skill folder so they resolve both as an org skill and at `project/ux-writing/` in the DS.
- Create: `dist/README-block.md`: the exact text to paste into the DS README, identical to the first part of `core-rules.md`, with paths `ux-writing/...`.

- [ ] **Step 1:** Write both files; SKILL.md under 250 lines.
- [ ] **Step 2:** `check_copy.py` on both. Expected: zero findings except quoted "Không nên" examples (wrap those in a fenced block the checker skips, or allowlist with `<!-- check:skip -->`).
- [ ] **Step 3:** `wc -l dist/README-block.md` → 25–35 lines.

### Task 6: Evals

**Files:**
- Create: `evals/cases.jsonl`: 30 cases `{id, portal, component, mode, input, expected_rules, must_keep, notes}`. `must_keep` lists numbers and hedge words. Mix: 10 Agent, 10 Customer, 5 Operations, 5 AI/disclaimer; include the 5 Review Focus inputs.
- Create: `evals/run_mechanical.py`: for each case, run `check(...)` on `input` and assert `expected_rules ⊆ found`.
- Create: `evals/results.md`.

- [ ] **Step 1:** Write cases and runner; run `python3 -I evals/run_mechanical.py`. Expected: all pass.
- [ ] **Step 2 (judgment):** dispatch one fresh subagent with only the skill folder + `cases.jsonl`, asked to run Rà mode on each input. Then check each output with `check_copy.py` (zero `cấm`) and verify every `must_keep` string is present. Record pass/fail per case in `results.md`.
- [ ] **Step 3 (Viết A/B):** dispatch two subagents with the same prompt "dựng thẻ công cụ tính khoản trả hằng tháng cho môi giới, và màn danh sách nhu cầu của khách hàng", one given the current DS README content section, one given `dist/README-block.md` + the skill. Count `check_copy.py` findings for both; record in `results.md`. Expected: new version has fewer findings and zero `cấm`.
- [ ] **Step 4:** Fix rules or examples for any failing case and rerun until Steps 1–2 pass.

### Task 7: Package and hand off publishing

**Files:**
- Create: `dist/onehub-ux-writing.zip` (only the `onehub-ux-writing/` folder).

- [ ] **Step 1:** `cd` to root and `zip -r dist/onehub-ux-writing.zip onehub-ux-writing -x '.*'`; `unzip -l` shows SKILL.md at `onehub-ux-writing/SKILL.md`.
- [ ] **Step 2:** Ask the owner, naming exactly what changes: replace the "Nội dung (content fundamentals)" section of `project/README.md` in `https://claude.ai/artifact/Sbth5XETtUU4tjxx7SQmET` with `dist/README-block.md`, add `project/ux-writing/**`, add one CHANGELOG line. Publish only after an explicit yes (read the artifact first, merge onto the live version).
- [ ] **Step 3:** Tell the owner the remaining manual steps: upload the zip to org Skills, review `terms-ui.md`, send `disclaimers.md` to legal, decide the default design system for POs.
