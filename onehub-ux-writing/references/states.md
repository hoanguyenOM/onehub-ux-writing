# Nghĩa trạng thái

Nguồn: Customer Portal v1.12 §0J.5 (đã chốt). Mỗi trạng thái là một sự kiện khác nhau; không suy sự kiện này từ tên màn hình hay nút.

| Trạng thái | Dùng khi | Không dùng khi |
|---|---|---|
| Đã lưu | Bản lưu riêng, chỉ người dùng thấy | Đã chuyển cho người khác |
| Đã gửi | Người dùng đã bấm gửi và hệ thống đã chuyển đi | Bên nhận chưa phản hồi mà muốn ngụ ý đã nhận |
| Đã tiếp nhận | Bên nhận đã xác nhận | Mới gửi xong |
| Đang được tư vấn | Quan hệ tư vấn đã thật sự có hiệu lực | Mới gửi yêu cầu tư vấn |
| Chưa có dữ liệu | Hệ thống chưa có số liệu | Số liệu đã ghi nhận bằng 0 |
| Chưa nhập | Người dùng chưa điền | Ô không bắt buộc và người dùng đã bỏ qua có chủ ý |

Chuỗi sự kiện: lưu riêng → gửi có phạm vi → bên nhận tiếp nhận → bắt đầu thực hiện.

## Tiến trình

- **Đang …** khi việc đang chạy: “Đang tính khoản trả”, “Đang tải ảnh lên”.
- **Đã …** khi xong: “Đã gửi nhu cầu”.
- **Chưa …** khi trạng thái còn có thể đổi: “Chưa xác minh”, không viết “Không xác minh”.
- Việc chạy quá 10 giây thì nói còn bao lâu hoặc đã xong bao nhiêu phần trăm.

## Nhãn đã chốt của Customer Portal

Các nhãn dưới đây là cố định. Khi rà, không đề xuất sửa; xếp vào “Giữ nguyên”.

| Nhãn cũ (không dùng) | Nhãn chuẩn |
|---|---|
| Của tôi | Trang cá nhân |
| Nhu cầu đang theo dõi | Nhu cầu của tôi |
| BĐS của tôi | Bất động sản của tôi |
| Dịch vụ & giao dịch | Dịch vụ và giao dịch |
| Kết quả & tài liệu | Kết quả và tài liệu |
| Tạo nhu cầu mua | Thêm nhu cầu tìm mua (gửi thật: Gửi nhu cầu) |
| 3 căn mới khớp | Có 3 căn mới phù hợp |
| Khai báo tài sản | Thêm bất động sản |
| Nhờ chuyên gia xem danh mục của bạn | Nhờ chuyên gia tư vấn danh mục |
| Nhận tư vấn | Gửi yêu cầu tư vấn (khi mới tìm hiểu: Tìm hiểu dịch vụ) |
| Đề nghị chỉnh sửa (báo cáo Advisor) | Đề nghị kiểm tra lại |

Phân biệt: “Huỷ yêu cầu” khác “Thu hồi quyền chia sẻ”.
