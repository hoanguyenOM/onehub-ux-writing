# Kết quả eval (02/12/2026)

## 1. Kiểm máy: `python3 -I evals/run_mechanical.py`

30/30 ca đạt. Mỗi ca: các luật trong `expected_rules` đều được `check_copy` bắt; hai ca `["NONE"]` (A10, C08) không có phát hiện nào (khoảng số, mã, tên riêng, lời rào không bị bắt nhầm).

## 2. Chế độ Rà (agent mới, chỉ có thư mục skill và input)

Chấm bằng `python3 -I evals/score_judgment.py FILE`: bản sửa không còn lỗi “cấm”, giữ mọi chuỗi `must_keep` (số, lời rào), Loại hợp lệ.

| Lượt | Kết quả | Ghi chú |
|---|---|---|
| Lần 1 (`judgment-outputs.jsonl`) | 27/30 | A05, A09: dòng “Cần PO quyết” giữ nguyên chữ cũ nên “tốt nhất”, gạch dài, “!” còn trong bản sửa. C05: script chấm đếm nhầm ghi chú “[chờ PO: disclaimer số 1]”. |
| Sửa | | SKILL.md: chữ phạm điều cấm không bao giờ còn trong bản sửa, dùng chữ đề xuất và đánh dấu [chờ PO]. Script chấm bỏ ghi chú trong ngoặc vuông. |
| Lần 2 (`judgment-outputs-v2.jsonl`: chạy lại A01, A05, A09, C01, C05, C08, D01, D02; 22 ca còn lại giữ kết quả lần 1, chưa chạy lại với SKILL.md mới) | 30/30 | Còn 1 cảnh báo mức “tránh”: C07 giữ nút “Gửi đi” và xếp “Gửi nhu cầu” vào Cần PO quyết (hợp lý vì chưa rõ nút gửi gì). |

Số liệu và lời rào: sau review tổng, script chấm tự lấy mọi số kèm đơn vị và lời rào (có thể, ước tính, tham khảo, dự kiến, khoảng, chưa gồm, tối đa) từ input và chỉ tìm trong bản sửa. Chấm lại `judgment-outputs-v2.jsonl` theo cách này: vẫn 30/30.

## 3. Chế độ Viết, so A/B

Cùng đề “dựng thẻ công cụ tính khoản trả hằng tháng cho môi giới, và màn danh sách nhu cầu của khách hàng”, hai agent mới.

| Bản | Phát hiện `check_copy` | Lỗi cấm | Nhận xét |
|---|---|---|---|
| README hiện tại của DS (mục Nội dung, 8 dòng) | 4 | 0 | Dùng “ngay”, “chúng tôi”, nhãn cũ “Tạo nhu cầu mua”, “khách”, “Xóa” kiểu cũ; có disclaimer ngắn nhưng tự viết. |
| README mới + skill | 1 | 0 | Đúng nhãn §0J.5 (Nhu cầu của tôi, Thêm nhu cầu tìm mua, Có 3 căn mới phù hợp); disclaimer số 1 bản ngắn và đầy đủ; trạng thái Đã lưu / Đã gửi / Đã tiếp nhận; hộp xác nhận xoá đúng mẫu. Phát hiện duy nhất là overline in hoa (quy tắc cho phép). |

Đầu ra thô: `evals/ab/old-readme.txt`, `evals/ab/new-skill.txt`.

## Giới hạn

- Agent eval chạy trong Claude Code, không phải trong Claude Design; cách Claude Design đọc README và skill có thể khác.
- Một lượt mỗi ca, chưa đo độ dao động giữa các lượt.
- Chấm máy chỉ bắt lỗi cơ học; độ tự nhiên của câu vẫn cần người đọc.
