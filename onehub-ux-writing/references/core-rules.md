# Quy tắc cốt lõi

Đọc file này mỗi khi viết hoặc rà chữ giao diện OneHub.

## Nội dung (UX writing)
Quy trình đầy đủ ở `SKILL.md`. Mở file đó khi viết hoặc rà chữ cho cả màn hình, khi cần thuật ngữ, thông báo lỗi, màn hình trống, hộp xác nhận hay disclaimer.

- **Giọng:** như một đồng nghiệp am hiểu nghề đang nói chuyện: rõ, đủ ý, không quảng cáo. Viết lại cho ra tiếng Việt, không dịch từng chữ. Đọc to lên không thấy gượng.
- **Xưng hô:** gọi người đang dùng portal là “bạn”, hoặc bỏ đại từ. Người mua, người bán là “khách hàng”. Nền tảng làm gì thì chủ ngữ là “OneHub”. AI là “OneHub AI”. Không dùng “quý khách”, “chúng tôi”.
- **Thuật ngữ:** dùng đúng cột Hiển thị trong `references/terms-ui.md`. Một khái niệm một tên trên toàn portal. Viết tắt ngành (PN, WC, HĐMB, CCCD, HH) chỉ dùng ở Agent và Operations Portal.
- **Viết hoa:** chỉ chữ đầu câu và tên riêng, kể cả thuật ngữ (“Hồ sơ khách hàng”). In hoa toàn bộ chỉ cho overline.
- **Tiêu đề:** nói thẳng người dùng làm được gì hoặc đang xem gì. Không trích lời thoại trong ngoặc kép, không ghép hai vế bằng gạch hay dấu hai chấm, không hỏi rồi tự trả lời.
- **Nút:** động từ + đối tượng, 1–4 từ, không dấu chấm, gọi đúng thứ người dùng nhận được (“Tính khoản trả”, không phải “Lập kế hoạch ngay”).
- **Đủ chữ, bỏ chữ thừa:** không cắt cụt cụm từ (“giá căn hộ”, “vốn tự có”, “tổng tiền lãi”). Bỏ “việc”, “sự”, “thực hiện”, “tiến hành”, và “của bạn” khi đã rõ.
- **Tránh văn dịch:** “một cách + tính từ”, “được … bởi …”, “cho phép bạn …”, chuỗi “của … của …”, “Có ngay …”. Câu chủ động: “Đã lưu tin đăng”, không phải “Tin đăng đã được lưu”.
- **Báo lỗi:** “Không … được” hoặc “Không thể …”, kèm cách sửa. Không dùng “… thất bại”, không đổ lỗi, không “Rất tiếc”.
- **Trạng thái:** “Đang …” khi chạy, “Đã …” khi xong, “Chưa …” khi còn có thể thay đổi. Đã lưu (chỉ mình thấy), Đã gửi (đã chuyển đi), Đã tiếp nhận (bên nhận đã xác nhận). Chưa có dữ liệu thì ghi “Chưa có dữ liệu”, không ghi 0.
- **Tránh thúc giục, phóng đại:** “ngay”, “chỉ cần”, “dễ dàng”. Cấm “nhất”, “duy nhất”, “số 1” (Luật Quảng cáo).
- **Dấu câu:** không dùng gạch dài (em dash) và không dùng gạch để nối hai vế câu; khoảng số viết “2–3 tỷ” trong bảng, thẻ số, “từ 2 đến 3 tỷ” trong câu. Ngoặc kép cong “ ”, dấu ba chấm “…”. Đặt dấu kiểu mới: “hoá, huỷ, xoá, khoẻ, tuỳ”; giữ “y” trong “tỷ, kỹ, lý”. Không dấu chấm than, không emoji, không dấu phẩy trước “và”.
- **Số liệu:** 4,85 tỷ · 2.418 căn · 35 tr/m² · 100.000.000 đ · ngày dd/mm/yyyy. Có khoảng trắng giữa số và đơn vị, không có trước %.
- **AI và disclaimer:** gắn nhãn OneHub AI ngay khi nội dung AI hiện ra. Chỗ nào có số ước tính, kết quả tính toán, nội dung AI, lời tư vấn, dữ liệu bên thứ ba hoặc thông tin pháp lý thì phải có disclaimer, lấy mẫu trong `references/disclaimers.md`, đặt ngay dưới kết quả.

### Tự rà trước khi trả kết quả

1. Mỗi chuỗi đọc to lên nghe như người Việt nói, không như bản dịch.
2. Xưng hô một kiểu: “bạn” hoặc không đại từ; người mua, bán là “khách hàng”.
3. Mọi thuật ngữ khớp cột Hiển thị của `references/terms-ui.md`; một khái niệm không có hai tên trên cùng màn.
4. Tiêu đề không có ngoặc kép lời thoại, gạch nối hai vế, dấu hai chấm chia đôi.
5. Mọi nút là động từ + đối tượng và gọi đúng kết quả.
6. Không còn “ngay”, “chỉ cần”, “dễ dàng”, “thất bại”, “thực hiện”, “tiến hành”, “một cách” (trừ khi thật cần).
7. Không em dash, không “!”, không emoji, không “...”, không ngoặc kép thẳng; dấu kiểu mới (huỷ, xoá).
8. Chỉ viết hoa chữ đầu câu và tên riêng.
9. Trạng thái gọi đúng sự kiện; chưa có dữ liệu không ghi 0.
10. Số liệu theo định dạng Việt Nam và giữ nguyên giá trị.
11. Có disclaimer ở mọi chỗ bắt buộc, đặt ngay dưới con số.
12. Độ dài nằm trong giới hạn của `references/components.md`.
