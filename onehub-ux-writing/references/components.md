# Mẫu chữ theo thành phần

Tên thành phần theo OneHub PlatForm DS. Mỗi mục cùng một khuôn: Mục đích · Khuôn · Độ dài · Nên / Không nên. Độ dài tính bằng ký tự tiếng Việt có dấu, kể cả khoảng trắng; vượt giới hạn thì viết lại ngắn hơn, không cắt chữ bằng “…”.

Nguồn: Atlassian, Polaris, Carbon, Material 3, GOV.UK, Intuit, NN/g, hướng dẫn tiếng Việt của Microsoft.

## Button

- **Mục đích:** gọi đúng hành động và kết quả.
- **Khuôn:** động từ + đối tượng. Không dấu chấm. Một nút chính trên mỗi vùng. Tránh “OK”, “Xác nhận”, “Gửi đi”, “Tiếp tục” khi có động từ cụ thể hơn.
- **Độ dài:** tối đa 24 ký tự (1–4 từ).
- Không nên: Lập kế hoạch ngay
- Nên: Tính khoản trả
- Không nên: Xác nhận
- Nên: Gửi nhu cầu

## Dialog (hộp xác nhận)

- **Mục đích:** chặn hành động không hoàn tác được. Hành động hoàn tác được thì dùng Toast có “Hoàn tác” thay cho hộp xác nhận.
- **Khuôn:** tiêu đề là câu hỏi cụ thể; nội dung nói hậu quả; nút chính nhắc lại hành động; nút phụ là “Giữ lại” hoặc “Quay lại”. Không dùng “Có / Không”, không hỏi “Bạn có chắc không?”. Khi hành động chính là “Huỷ …” thì nút phụ không ghi “Huỷ”.
- **Độ dài:** tiêu đề tối đa 40 ký tự; nội dung 1–2 câu.
- Không nên: Bạn có chắc không? [Có] [Không]
- Nên: Xoá tin đăng này? Tin đăng và lịch sử xem sẽ bị xoá vĩnh viễn. [Xoá tin đăng] [Giữ lại]

## Toast

- **Mục đích:** báo việc vừa xong.
- **Khuôn:** “Đã + động từ + đối tượng”. Không “thành công”, không dấu chấm than. Tối đa một hành động (“Hoàn tác”, “Xem”). Không dùng Toast cho lỗi cần người dùng xử lý; dùng Alert.
- **Độ dài:** tối đa 40 ký tự.
- Không nên: Lưu tin đăng thành công!
- Nên: Đã lưu tin đăng

## Alert và thông báo lỗi

- **Mục đích:** nói chuyện gì xảy ra và cách sửa.
- **Khuôn:** “Không … được” hoặc “Không thể …” + cách sửa. Nêu nguyên nhân khi giúp người dùng sửa. Không đổ lỗi, không đùa, không mã lỗi trên giao diện.
- **Lỗi ô nhập:** hiện ngay dưới ô, giữ nguyên dữ liệu đã nhập. Khuôn “Nhập …”, “Chọn …”, “[Tên ô] tối đa N ký tự”.
- **Độ dài:** tiêu đề 3–6 từ; nội dung 1–2 câu.
- Không nên: Tải ảnh thất bại. Vui lòng thử lại sau!
- Nên: Không tải được ảnh. Ảnh cần nhỏ hơn 10 MB.
- Không nên: Số điện thoại không hợp lệ
- Nên: Nhập số điện thoại 10 chữ số, bắt đầu bằng 0

## EmptyState

- **Mục đích:** giải thích vì sao trống và việc nên làm tiếp.
- **Khuôn:** 4 loại. Lần đầu: nói lợi ích + nút tạo. Không có kết quả: nói lý do + cách nới bộ lọc. Đã xử lý hết: xác nhận ngắn. Không có quyền: nói ai cấp quyền. Không hiện khi còn đang tải.
- **Độ dài:** tiêu đề tối đa 48 ký tự; nội dung 1–2 câu; tối đa 2 nút.
- Không nên: Không có dữ liệu
- Nên: Chưa có nhu cầu nào. Thêm nhu cầu tìm mua để môi giới gợi ý căn phù hợp. [Thêm nhu cầu tìm mua]
- Không nên: Oops, không tìm thấy gì cả
- Nên: Không có căn nào khớp bộ lọc. Thử bỏ bớt tiêu chí về hướng hoặc tầng.

## SystemState và AccessBanner

- **Khuôn:** nói trạng thái bằng “Đang …”, “Chưa …”; nói ai mở được quyền và bằng cách nào.
- Không nên: Bạn không có quyền truy cập
- Nên: Bạn chưa có quyền xem hồ sơ này. Quản trị viên đại lý cấp quyền trong mục Phân quyền.

## Input (nhãn, gợi ý, placeholder)

- **Khuôn:** nhãn 1–3 từ, luôn hiện phía trên ô, không dấu hai chấm. Gợi ý là một câu ngắn dưới ô. Placeholder chỉ là ví dụ giá trị, không chứa nhãn, hướng dẫn hay định dạng bắt buộc. Đánh dấu nhóm ít hơn (bắt buộc hoặc không bắt buộc).
- **Độ dài:** nhãn tối đa 24 ký tự.
- Không nên: Nhập giá căn hộ vào đây
- Nên: Giá căn hộ (ví dụ: 4,85 tỷ)

## Tooltip

- **Khuôn:** giải thích thuật ngữ hoặc chỉ số, một câu. Không chứa lỗi, điều kiện hay disclaimer bắt buộc (tooltip không bấm được trên điện thoại).
- Nên: Điểm uy tín tính từ chất lượng tin đăng và phản hồi của khách hàng trong 90 ngày.

## Tabs, NavItem, Breadcrumb

- **Khuôn:** danh từ ngắn, dùng đúng tên trong `terms-ui.md`; tên điều hướng giống tên tiêu đề trang mở ra.
- **Độ dài:** tối đa 20 ký tự.
- Không nên: Quản Lý Nhu Cầu Của Tôi
- Nên: Nhu cầu của tôi

## StatCard, DataTable

- **Khuôn:** tiêu đề cột và thẻ là danh từ, có đơn vị khi cần (“Giá (tỷ)”, “Diện tích (m²)”). Thiếu dữ liệu ghi “Chưa có dữ liệu” hoặc “Chưa nhập”, không ghi 0. Khoảng số dùng “2–3 tỷ”.
- Không nên: Tổng GT (chỉ người đọc phát hiện)
- Nên: Tổng giá trị giao dịch

## ListingCard, DealCard

- **Khuôn:** giá, diện tích, số phòng theo định dạng Việt Nam. Chỉ hiện chip “Đã xác thực” khi đã kiểm tra thật; nói kiểm tra gì trong phần chi tiết.
- Nên: 4,85 tỷ · 72 m² · 2 PN · Quận 7

## AIActionCard, AgentSuggestion, AIPanel

- **Khuôn:** nhãn “OneHub AI” + biểu tượng hiện ngay khi nội dung xuất hiện. Nói AI đã làm gì và dựa trên dữ liệu nào. Không nhân cách hoá (“Mình nghĩ là…”), không nói quá. Độ tin cậy ghi Cao, Trung bình, Thấp. Việc ghi dữ liệu hoặc gửi ra ngoài luôn chờ người dùng xác nhận. Kèm disclaimer nội dung AI.
- Không nên: Tuyệt vời, mình đã tìm được căn hoàn hảo cho khách
- Nên: OneHub AI tìm thấy 3 căn khớp nhu cầu, dựa trên tin đăng cập nhật trong 7 ngày.

## Thông báo (notification)

- **Khuôn:** tiêu đề nói sự kiện, nội dung nói việc cần làm. Không dùng “Bạn có thông báo mới”.
- **Độ dài:** tiêu đề tối đa 40 ký tự.
- Không nên: Bạn có cập nhật mới (chỉ người đọc phát hiện)
- Nên: Khách hàng đã xác nhận lịch xem nhà

## Thẻ giới thiệu tính năng (trong sản phẩm)

- **Mục đích:** cho người dùng biết công cụ giúp gì và mời dùng thử. Vẫn là chữ giao diện, không phải quảng cáo.
- **Khuôn:** nhãn nhóm (overline) · tiêu đề nói việc công cụ làm · 1–2 câu: nhập gì, nhận gì · nút động từ + đối tượng.
- **Độ dài:** tiêu đề tối đa 40 ký tự; nội dung tối đa 2 câu.
- Không nên: Khách hỏi "mỗi tháng trả bao nhiêu?" - trả lời ngay
- Nên: Tính số tiền khách hàng trả mỗi tháng
