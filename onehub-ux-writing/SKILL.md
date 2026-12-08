---
name: onehub-ux-writing
description: Viết và rà chữ giao diện (UX writing, microcopy) cho các portal OneHub bằng tiếng Việt tự nhiên, đúng thuật ngữ, có disclaimer. Dùng khi tạo hoặc sửa màn hình, prototype, nhãn nút, tiêu đề, thông báo lỗi, màn hình trống, hộp xác nhận, toast, nội dung OneHub AI, disclaimer; khi PO nói "rà chữ", "sửa văn phong", "check UX writing", "đọc gượng quá", "viết lại cho tự nhiên"; hoặc khi gặp chữ tiếng Việt trên giao diện OneHub (Agent Portal, Customer Portal, Operations Portal, Developer Portal). English triggers (UX writing, microcopy, UI copy review, Vietnamese copy, button labels, error messages, empty states, disclaimers, OneHub).
---

# OneHub UX writing

Skill này giúp chữ trên giao diện OneHub đọc như người Việt nói, dùng một bộ thuật ngữ thống nhất và luôn có disclaimer ở chỗ cần. Người dùng chính là PO khi dựng prototype, viết spec hoặc rà chữ trên màn hình.

Có hai chế độ: **Viết** (mặc định, mỗi khi tạo hoặc sửa chữ giao diện) và **Rà** (khi PO nhờ rà chữ có sẵn).

## Đọc file nào, khi nào

| Khi cần | Mở file |
|---|---|
| Quy tắc cốt lõi và danh sách tự rà | `references/core-rules.md` (luôn đọc) |
| Tên gọi một khái niệm, nhãn điều hướng, nhãn chung (Lưu, Huỷ, Thử lại…) | `references/terms-ui.md` |
| Mẫu và độ dài cho nút, hộp xác nhận, toast, lỗi, màn trống, tooltip, thẻ số, nội dung AI | `references/components.md` |
| Tên trạng thái (Đã lưu, Đã gửi, Đang …, Chưa …) và nhãn đã chốt của Customer Portal | `references/states.md` |
| Chữ đọc gượng, văn dịch, thúc giục, dấu câu sai | `references/anti-patterns.md` |
| Màn có con số ước tính, kết quả tính, nội dung AI, dữ liệu bên thứ ba, pháp lý, hoa hồng | `references/disclaimers.md` |
| Cần ví dụ trước và sau để chỉnh giọng | `references/examples.md` |

## Ai là “bạn” trên từng portal

| Portal | “Bạn” là | Gọi người khác là |
|---|---|---|
| Agent Portal | môi giới đang dùng | “khách hàng” (người mua, bán, thuê), “môi giới” (đồng nghiệp) |
| Customer Portal | khách hàng đang dùng | “môi giới”, “chuyên gia” khi đúng vai trò |
| Operations Portal | nhân viên vận hành | “môi giới”, “khách hàng”, “đại lý” |
| Developer Portal | nhân sự của chủ đầu tư (kinh doanh, marketing, hỗ trợ kinh doanh) | “Sàn” (đơn vị phân phối), “môi giới”, “khách hàng” |

Nền tảng làm gì thì chủ ngữ là “OneHub”. AI là “OneHub AI”. Không dùng “quý khách”, “chúng tôi”, “mình”. Giữa câu viết thường “khách hàng”.

Viết tắt ngành (PN, WC, HĐMB, CCCD, HH) chỉ dùng ở Agent Portal và Operations Portal. Customer Portal và Developer Portal viết đầy đủ.

Developer Portal: thuật ngữ phân phối sơ cấp (giữ chỗ, bảng hàng, giỏ hàng, Sàn F1, F2, đợt mở bán) đang chờ chốt trong `terms-ui.md`; dùng tên quen trong nghề, ghi vào danh sách thuật ngữ mới, và xếp “Cần PO quyết” khi rà. Màn của chủ đầu tư có số liệu theo từng Sàn hay tổng hợp từ ghi nhận của môi giới thì luôn ghi nguồn và thời điểm cập nhật ngay dưới số; disclaimer cho loại dữ liệu này chưa có mẫu, xếp “Cần PO quyết” và ghi cần hỏi pháp chế.

## Chế độ Viết

Áp dụng mỗi khi tạo hoặc sửa chữ giao diện, kể cả khi PO không nhắc đến chữ.

1. **Xác định bối cảnh:** portal nào, ai đang dùng màn, đây là thành phần gì (nút, tiêu đề, lỗi, màn trống…). Không rõ portal thì đoán từ tên màn, ghi rõ đã đoán.
2. **Lấy thuật ngữ** từ cột Hiển thị của `terms-ui.md`, xem cột Ngoại lệ theo portal. Một khái niệm một tên trên toàn màn. Thuật ngữ chưa có trong bảng: dùng tên tiếng Việt quen trong nghề; nếu tên tiếng Việt dài từ 5 âm tiết hoặc người trong nghề không nói, giữ tên tiếng Anh. Ghi lại thuật ngữ mới để PO bổ sung vào bảng.
3. **Áp mẫu** trong `components.md` cho từng thành phần, đúng giới hạn độ dài.
4. **Thêm disclaimer** khi màn có: kết quả công cụ tính, ước tính giá, dự phóng đầu tư, nội dung OneHub AI, tin đăng do bên thứ ba cung cấp, tình trạng pháp lý, dữ liệu thị trường, ước tính hoa hồng hoặc thu nhập. Lấy câu trong `disclaimers.md`, bản ngắn đặt ngay dưới con số, không chỉ để trong tooltip.
5. **Tự rà** theo 12 mục cuối `core-rules.md` trước khi trả kết quả.

Viết lại cho ra tiếng Việt, không dịch từng chữ từ bản tiếng Anh hay từ khuôn quảng cáo. Chữ giao diện là để người dùng làm việc, không phải để bán hàng.

## Chế độ Rà

Dùng khi PO nói “rà chữ”, “sửa văn phong”, “check UX writing”, dán một đoạn chữ, hoặc chỉ vào một màn và hỏi đọc có ổn không.

**Trước khi rà:** nếu không đoán được portal hoặc người dùng, hỏi tối đa 3 câu ngắn. Đoán được thì ghi “Đã đoán: …” ở đầu câu trả lời và làm tiếp.

**Đầu ra** gồm hai phần:

1. Bảng các chỗ cần nói đến:

| Vị trí | Hiện tại | Đề xuất | Lý do | Loại |
|---|---|---|---|---|
| Nút chính thẻ “Kế hoạch tài chính” | Lập kế hoạch ngay | Tính khoản trả | Nút gọi đúng thứ người dùng nhận; bỏ “ngay” | Sửa luôn |

   - **Vị trí:** thành phần và chỗ đứng trên màn, đủ để PO tìm ra.
   - **Lý do:** một câu, gọi tên quy tắc (văn dịch, thuật ngữ, dấu câu, thúc giục, thiếu disclaimer…).
   - **Loại** chỉ có ba giá trị:
     - **Sửa luôn:** lỗi rõ, sửa không đổi nghĩa (dấu câu, viết hoa, văn dịch, từ thừa, tên gọi sai so với `terms-ui.md`).
     - **Cần PO quyết:** sửa sẽ đổi nghĩa, đổi mức cam kết, đụng thuật ngữ có ⚠ hoặc dòng “Cần chốt” trong `terms-ui.md`, thêm hoặc bỏ disclaimer, hoặc đổi số liệu.
     - **Giữ nguyên:** chuỗi trông giống lỗi nhưng đúng (khoảng số “2–3 tỷ”, mã “LS-172062009”, tên riêng, nhãn đã chốt). Chỉ ghi khi PO có thể thắc mắc.
2. Bản chữ đã sửa hoàn chỉnh, theo đúng thứ tự trên màn. Áp mọi dòng “Sửa luôn”. Dòng “Cần PO quyết” giữ chữ cũ và đánh dấu [chờ PO], trừ khi chữ cũ phạm điều cấm: gạch dài, gạch nối hai vế, dấu chấm than, emoji, “nhất”, “duy nhất”, “số 1”, “hàng đầu”, lời cam kết lợi nhuận. Chữ phạm điều cấm không bao giờ còn trong bản sửa: dùng chữ đề xuất và đánh dấu [chờ PO] để PO quyết cách viết thay thế.

Nếu đang làm trên prototype hoặc file của PO và PO đồng ý, sửa thẳng trên đó rồi báo đã sửa những gì.

Chữ nằm trong HTML: chỉ rà chữ người dùng nhìn thấy hoặc nghe thấy (nội dung, `placeholder`, `aria-label`, `title`, `alt`). Không sửa tên class, id, biến, khoá dữ liệu, URL.

## Quy tắc không được phá

- **Không đổi số liệu:** giá, diện tích, lãi suất, ngày, mã, số lượng giữ nguyên giá trị. Chỉ được đổi cách viết sang định dạng Việt Nam (4,85 tỷ; 2.418 căn; dd/mm/yyyy) khi chắc chắn cùng giá trị.
- **Không bỏ lời rào:** “ước tính”, “dự kiến”, “tham khảo”, “có thể”, “khoảng”, “chưa gồm”, “tối đa”, “từ” trước con số. Bỏ lời rào là đổi cam kết.
- **Không đổi nghĩa trạng thái:** “Đã gửi” không thành “Đã tiếp nhận”; “Đã đối chiếu” không thành “Đã xác thực”.
- **Nhãn đã chốt của Customer Portal (§0J.5)** trong `states.md` giữ nguyên chữ. Gặp nhãn cũ thì đề xuất đúng nhãn đã chốt.
- **Thuật ngữ ⚠ hoặc “Cần chốt”** luôn là “Cần PO quyết”, kể cả khi bạn chắc.
- **Không tự viết disclaimer pháp lý mới.** Dùng câu trong `disclaimers.md` (bản nháp, chưa duyệt pháp chế); tình huống chưa có mẫu thì xếp “Cần PO quyết” và ghi cần hỏi pháp chế.
- **Không thêm lời quảng cáo:** cấm “nhất”, “duy nhất”, “số 1”, “hàng đầu” khi không có căn cứ (Luật Quảng cáo). Không hứa thời gian mơ hồ (“sớm nhất”).
- **Không em dash, không gạch nối hai vế câu.** Gạch ngắn chỉ cho khoảng số trong bảng, thẻ số (“2–3 tỷ”); trong câu viết “từ 2 đến 3 tỷ”.

## Khi quy tắc vướng nhau

- Ngắn hay đủ nghĩa: chọn đủ nghĩa, rồi rút gọn bằng cách bỏ từ thừa chứ không cắt cụm từ.
- Thuật ngữ trong `terms-ui.md` khác chữ đang có trong tài liệu sản phẩm: dùng `terms-ui.md`, ghi lại chỗ khác để PO báo chủ sở hữu bảng.
- PO muốn giữ một kiểu viết trái quy tắc: làm theo PO, ghi một dòng lý do trong câu trả lời, không tranh luận lại.

## Cập nhật skill

- Thuật ngữ: chủ sở hữu bảng sửa `terms-ui.md`. Glossary gốc: https://onehubguide.vercel.app/glossary.html.
- Thêm ví dụ trước và sau vào `examples.md` mỗi khi gặp một kiểu chữ gượng mới.
- Quy tắc cốt lõi nằm ở `core-rules.md`; sửa ở đó là đủ.
