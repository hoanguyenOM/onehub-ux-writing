# Ví dụ trước và sau

Dùng để hiệu chỉnh giọng. Khi PO gặp chỗ nào đọc gượng, thêm một cặp vào đây kèm lý do. Mỗi cặp ghi portal và thành phần.

## 1. Thẻ giới thiệu công cụ tính (Agent Portal · thẻ giới thiệu tính năng)

Trước:
- Trước: Khách hỏi "mỗi tháng trả bao nhiêu?" - trả lời ngay
- Trước: Nhập giá căn, tiền có sẵn và mức trả mong muốn. Có ngay số trả tháng đầu, lịch trả nợ từng năm, tổng lãi và dòng tiền còn lại để tư vấn khách tự tin.
- Trước: Lập kế hoạch ngay

Sau:
- Sau: Kế hoạch tài chính
- Sau: Tính số tiền khách hàng trả mỗi tháng
- Sau: Nhập giá căn hộ, vốn tự có và số tiền khách hàng muốn trả mỗi tháng. Bạn sẽ có khoản trả tháng đầu, lịch trả nợ theo năm, tổng tiền lãi và số tiền còn lại sau khi trả nợ.
- Sau: Tính khoản trả

Lý do: tiêu đề cũ là khuôn quảng cáo tiếng Anh (trích lời thoại, gạch nối, không rõ ai trả lời); “ngay” lặp 3 lần; cụm bị cắt (“giá căn”, “tiền có sẵn”, “tổng lãi”); “Có ngay” là văn dịch; một kết quả gọi 4 tên; nút hứa “kế hoạch” nhưng người dùng nhận bảng số; “để tư vấn khách tự tin” không rõ ai tự tin. Màn kết quả của công cụ này phải có disclaimer số 1 trong `disclaimers.md`.

## 2. Gợi ý của OneHub AI (Agent Portal · AgentMessage)

- Trước: Có 6 căn phù hợp. Căn tốt nhất là Masteri T2-1208: 71 m², 4,85 tỷ, sổ hồng đã xác thực.
- Sau: Có 6 căn phù hợp. Nên xem trước Masteri T2-1208 (71 m², 4,85 tỷ) vì khớp cả giá, diện tích và đã đối chiếu sổ hồng.

Lý do: “tốt nhất” là so sánh nhất không có căn cứ; nói rõ vì sao nên xem trước. “Đã xác thực” chỉ dùng khi đã kiểm tra thật.

## 3. Nhãn nhóm việc (Agent Portal · 360 Feed)

- Trước: Cần làm ngay
- Sau: Cần xử lý hôm nay

Lý do: “ngay” không cho biết hạn; “hôm nay” cụ thể hơn.

## 4. Cấp bậc (Agent Portal · RoleBadge)

- Trước: L2 - Đối tác cố vấn
- Sau: L2 · Đối tác đạt chuẩn

Lý do: không dùng gạch nối hai phần; dùng dấu chấm giữa như các dòng thông tin khác của design system. Tên hạng L2 lấy theo `terms-ui.md` (đang chờ chốt).

## 5. Ghi nhận xác thực (Agent Portal · ActivityTimeline)

- Trước: CCCD khách hàng · đã xác thực bởi Nguyễn Minh Anh, 28/09/2026.
- Sau: Nguyễn Minh Anh đã xác thực CCCD của khách hàng ngày 28/09/2026

Lý do: “được/đã … bởi” là văn dịch; câu chủ động, người làm đứng đầu.

## 6. Trạng thái giao dịch (Agent Portal · KanbanBoard)

- Trước: Giao dịch thành công
- Sau: Đã hoàn tất

Lý do: tên cột trạng thái là sự kiện “Đã …”; “thành công” là từ thừa.

## 7. Toast sau khi lưu

- Trước: Lưu tin đăng thành công!
- Sau: Đã lưu tin đăng

## 8. Báo lỗi tải ảnh

- Trước: Upload ảnh thất bại. Vui lòng thử lại!
- Sau: Không tải được ảnh. Ảnh cần nhỏ hơn 10 MB.

## 9. Màn hình trống (Customer Portal · Nhu cầu của tôi)

- Trước: Không có dữ liệu
- Sau: Chưa có nhu cầu nào. Thêm nhu cầu tìm mua để môi giới gợi ý căn phù hợp.

## 10. Hộp xác nhận xoá (Agent Portal · Dialog)

- Trước: Bạn có chắc chắn muốn xóa không? [OK] [Hủy]
- Sau: Xoá tin đăng này? Tin đăng và lịch sử xem sẽ bị xoá vĩnh viễn. [Xoá tin đăng] [Giữ lại]

## 11. Xưng hô (Customer Portal · thông báo)

- Trước: Quý khách đã gửi yêu cầu thành công. Chúng tôi sẽ liên hệ trong thời gian sớm nhất!
- Sau: Bạn đã gửi yêu cầu tư vấn. Môi giới sẽ gọi lại trong giờ làm việc.

Lý do: trộn “quý khách”, “chúng tôi”; “sớm nhất” là lời hứa mơ hồ; “Đã gửi” không có nghĩa là đã được tiếp nhận (xem `states.md`).

## 12. Tiêu đề tính năng (Operations Portal · trang)

- Trước: Quản Lý Xác Thực Tin Đăng
- Sau: Xác thực tin đăng

## 13. Nhãn đã chốt của Customer Portal

Các cặp dưới đây lấy từ Customer Portal v1.12 §0J.5. Nhãn “Sau” là cố định; khi rà gặp nhãn “Sau”, xếp vào “Giữ nguyên”.

- Trước: BĐS của tôi
- Sau: Bất động sản của tôi
- Trước: Tạo nhu cầu mua
- Sau: Thêm nhu cầu tìm mua
- Trước: 3 căn mới khớp
- Sau: Có 3 căn mới phù hợp
- Trước: Khai báo tài sản
- Sau: Thêm bất động sản
- Trước: Nhận tư vấn
- Sau: Gửi yêu cầu tư vấn
