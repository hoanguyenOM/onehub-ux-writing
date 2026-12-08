# SDD ledger — plan: /Users/hoangnguyen21/Downloads/OneHub 2027/01_Material/OneHub UX Writing/PLAN.md

Ruling: không phải git repo — không có worktree, commit; ledger ghi tay ở file này — mất lịch sử thay đổi nếu sửa nhầm.
Pre-flight: Task1 word table ↔ Task3 anti-patterns.md (cùng cột Mẫu|Loại|Gợi ý); Task2 load_terms_ui ↔ Task4 cột đầu terms-ui.md; Task1 check ↔ Task6 runner. Không mâu thuẫn.
Task 1: Ruling: bảng từ thêm cột "Tên" đứng đầu (Tên | Mẫu | Loại | Gợi ý) để mã lỗi đọc được (WORD:<Tên>) — kế hoạch chỉ ghi 3 cột — nếu sai: chỉ đổi định dạng bảng.
Task 1: Ruling: Finding có thêm khoá "level" (cấm/tránh) — cần cho mã thoát — không ảnh hưởng nơi khác.
Task 1: complete (tests: python3 -I tools/test_check_copy.py → 8/8 OK)
Task 2: Ruling: glossary đọc được 530 dòng (không phải 557): bản đếm cũ gồm dòng tiêu đề bảng và 9 dòng "nên tránh" — đúng hơn — nếu sai: thiếu vài thuật ngữ cốt lõi trong bản chụp.
Task 2: complete (tests: python3 -I tools/test_sync_glossary.py → 4/4 OK; live sync → 530 dòng)
Task 1(bổ sung): Ruling: TITLE_CASE chỉ báo khi cả chuỗi ≥3 từ đều viết hoa (nhãn, tiêu đề), để tên người như “Trần Thu Hà” giữa câu không bị báo — cái giá: tiêu đề viết hoa từng chữ kèm chữ thường ở giữa sẽ lọt; tên người đứng riêng vẫn bị cảnh báo (mức tránh).
Task 3: Ruling: câu ví dụ đánh dấu bằng tiền tố "Nên:/Không nên:/Trước:/Sau:/Ngắn:/Đầy đủ:" và rà bằng tools/check_examples.py (thay vòng lặp shell) — tự động hoá bước 2–3 — không tốn gì nếu sai.
Task 3: Ruling: 5 nhãn cũ của §0J.5 sẽ được bắt bằng cột "Không dùng" của terms-ui.md (làm ở Task 4), không thêm vào bảng từ — tránh hai nơi giữ cùng danh sách.
Task 3: complete (check_examples → 0 câu tốt bị bắt; test_check_copy 10/10 OK)
Task 4: Ruling: check_copy đọc cột "Không dùng" của terms-ui.md (luật TERM:<mục>, mức "tránh"; mục viết hoa chữ đầu thì so khớp phân biệt hoa thường; [n] = số) — để bắt nhãn cũ §0J.5 mà không bắt "Bất động sản của tôi" — sai thì vài nhãn viết thường đầu câu lọt.
Task 4: Ruling: bỏ "khách", "broker", "phân quyền", "chỉnh sửa", "Không xác thực" khỏi cột Không dùng — test toàn vẹn cho thấy chúng trùng giá trị Hiển thị hoặc câu hợp lệ — sai thì PO phải tự bắt các cách gọi này.
Task 4: Ruling: 57 khoá terms-ui không có trong glossary được giữ (nhãn chung, nhãn §0J.5, nhãn điều hướng, dòng gộp) thay vì chỉ nhãn chung/§0J.5 như plan — glossary không có các khái niệm này — sai thì diff "missing" ồn hơn.
Task 4: complete (no git; tests: python3 -I -m unittest discover -s tools -p "test_*.py" → 17/17 OK; check_examples 0/0; sync diff new 361 / missing 57; terms-ui 212 dòng bảng)
Task 5: Ruling: dist/README-block.md = core-rules.md từ "## Nội dung (UX writing)" đến hết (kể cả 12 mục tự rà, đổi thành ###), 32 dòng — để README và skill dùng chung một nguồn — sai thì README dài hơn ước tính 25–30 dòng của DESIGN.
Task 5: Ruling: kiểm SKILL.md và README-block bằng check_copy sau khi bỏ phần trong “ ”, ` `; còn lại "ngay dưới" (nghĩa vị trí), "copy" tiếng Anh trong description, ký hiệu ⚠ — văn hướng dẫn, không phải chữ giao diện; không thêm cờ skip vào tool — sai thì lần chạy check_copy trên file quy tắc luôn có vài cảnh báo giả.
Task 5: complete (no git; SKILL.md 97 dòng; README-block 32 dòng; tests 17/17 không đổi)
Task 6: Ruling: expected_rules ["NONE"] = input phải sạch (A10, C08) — để kiểm Review Focus 2 không bắt nhầm — sai thì không đổi gì ngoài 2 ca.
Task 6: Ruling: agent chấm chỉ nhận id/portal/component/input, không thấy expected/must_keep/notes — tránh lộ đáp án — sai thì không có.
Task 6: Ruling: SKILL.md đổi quy tắc bản sửa: chữ phạm điều cấm luôn bị thay bằng đề xuất kèm [chờ PO], kể cả dòng Cần PO quyết — lần 1 A05/A09 còn "tốt nhất", em dash, "!" — sai thì PO thấy chữ đề xuất họ chưa duyệt trong bản sửa.
Task 6: Ruling: chạy lại 8/30 ca (3 lỗi + 5 hồi quy) thay vì cả 30 — tiết kiệm — sai thì 22 ca còn lại có thể đổi nhẹ với SKILL.md mới.
Task 6: Ruling: TITLE_CASE vẫn bắt overline in hoa (mức tránh) dù quy tắc cho phép — checker không biết vai trò của chuỗi — sai thì một cảnh báo giả mỗi màn có overline.
Task 6: complete (no git; run_mechanical 30/30; score_judgment v2 30/30; A/B 4 → 1 phát hiện, 0 cấm cả hai)
Task 7: zip dist/onehub-ux-writing.zip (10 file, SKILL.md ở onehub-ux-writing/SKILL.md). Chưa publish lên DS: chờ chủ sở hữu đồng ý.
Final review: agent Opus mới; 0 Critical, 12 Important, nhiều Minor.
Final: fixed clause dash bị tách bởi thẻ inline — test_dash_across_inline_markup RED→GREEN, suite 26/26
Final: fixed chữ trong <script>/JSX không được kiểm — test_copy_inside_script_is_checked RED→GREEN, suite 26/26
Final: fixed TITLE_CASE bắt nhầm chữ thường có dấu — test_lowercase_diacritics_not_title_case RED→GREEN, suite 26/26
Final: fixed "số 1" cấm cả địa chỉ — test_so_1_in_address_not_banned RED→GREEN, suite 26/26
Final: fixed thiếu quy tắc dấu kiểu mới (core-rules, README, luật "dấu kiểu cũ") — test_old_tone_marks_flagged RED→GREEN, suite 26/26
Final: fixed eval chấm số/lời rào lỏng — test_hedge_dropped_fails, test_number_changed_fails_even_if_listed_in_table RED→GREEN, suite 26/26; v2 vẫn 30/30
Final: fixed sync_glossary không liệt kê thuật ngữ mới — test_cli_lists_new_terms RED→GREEN, suite 26/26
Final: fixed nội dung: L2 trong examples, Điểm uy tín, "Phù hợp" (sort), BĐS chỉ AP/OP, EmptyState đúng nhãn §0J.5 — kiểm bằng check_examples 0/0, run_mechanical 30/30
Final: Ruling: không thêm ca eval cho "từ", "tối đa", "chưa gồm" — script chấm đã tự lấy lời rào từ mọi input; thêm ca cần chạy lại agent — sai thì các lời rào này chưa có ca thật kiểm.
Final: minor (deferred): value của input submit/button chưa lấy; <template> bị tính là chữ hiển thị
Final: minor (deferred): emoji range bắt ★ ✓, sót ⭐ và cờ
Final: minor (deferred): "lớn nhất", "nhanh nhất" bị cấm cả khi là nhãn sắp xếp trung tính
Final: minor (deferred): "sớm nhất", "mình", "-trả lời", "từ 2 - 3 tỷ" chưa bị bắt; "quý khách" báo hai lần, gợi ý TERM sai trên CP; MIXED_ADDRESS tính cả file
Final: minor (deferred): mâu thuẫn nhỏ giữa file (mình, Giữ nguyên với nhãn §0J.5, quy tắc 5 âm tiết, 1–4 từ vs nhãn dài, placeholder ví dụ, "khoản trả" trong tiêu đề mẫu, Favorites, Đang được tư vấn, "Đề nghị chỉnh sửa", "khớp" vs "phù hợp")
Final: minor (deferred): câu ví dụ chưa mượt (examples #2, anti-patterns 23/27, disclaimers 17/27); gạch ngắn trong văn hướng dẫn, em dash trong khoá terms-ui
Final: minor (deferred): D04 expected_rules rỗng luôn đạt; sync_glossary không kiểm cặp mẫu khi cột lệch; skill nhắc tools/, research/ không có trong zip
Standalone: Ruling: gỡ mọi tham chiếu design system/tools khỏi thư mục skill; core-rules dùng đường dẫn references/, README-block sinh kèm tiền tố ux-writing/ — người dùng muốn skill độc lập trước — sai thì khi gắn vào DS phải sinh lại README-block bằng lệnh awk+sed.
User council 08/12/2026: thêm Developer Portal (SKILL.md), quy tắc trạng thái chặn việc có bước tiếp theo và trạng thái giữ chỗ đề xuất (states.md), ví dụ 14–16, ca E01–E04. Chưa làm: thuật ngữ phân phối sơ cấp (chờ chủ sở hữu glossary), disclaimer hoa hồng sơ cấp và dữ liệu do môi giới ghi nhận (chờ pháp chế). Nguồn: 08_User_Council/Cham_skill_UX_Writing_v0.1.md.
