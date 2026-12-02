# OneHub UX Writing skill · Bản thiết kế

Ngày: 02/12/2026 · Trạng thái: **chờ duyệt** (đã gộp nghiên cứu và soát của builder) · Hướng đã chọn: **C** (skill là nguồn duy nhất, gắn vào design system)

---

## 1. Mục đích và lý do

PO đang dựng prototype trên Claude Design (nay là Design artifact trong Claude) với design system **OneHub PlatForm DS**. Chữ trên giao diện sinh ra đọc gượng, không giống cách người Việt viết. Ví dụ (thẻ "Kế hoạch tài chính"):

> Khách hỏi "mỗi tháng trả bao nhiêu?" - trả lời ngay
> Nhập giá căn, tiền có sẵn và mức trả mong muốn. Có ngay số trả tháng đầu, lịch trả nợ từng năm, tổng lãi và dòng tiền còn lại để tư vấn khách tự tin.
> [Lập kế hoạch ngay]

Thẻ này **không vi phạm** quy tắc nội dung nào đang có trong README của design system (7 dòng: xưng "bạn", sentence case, nút động từ + danh từ, số kiểu Việt, không emoji, không "!"). Lỗi nằm ở chỗ chưa có quy tắc: tiêu đề dựng theo khuôn quảng cáo tiếng Anh (trích lời thoại + gạch nối), "ngay" lặp 3 lần, cụm từ bị cắt cụt, văn dịch ("Có ngay"), một kết quả gọi 4 tên, nút hứa "kế hoạch" nhưng thứ nhận được là bảng số.

Skill này làm hai việc:
1. **Khi dựng prototype:** Claude viết chữ đúng ngay từ đầu, PO không phải nhớ gọi gì.
2. **Khi rà lại:** PO bảo "rà chữ màn này", Claude trả về danh sách lỗi, bản sửa, và những chỗ cần PO quyết.

Người dùng chính: PO (không phải người viết chuyên nghiệp). Người dùng phụ: bất kỳ ai viết chữ giao diện OneHub trong Claude (chat, Claude Code).

## 2. Mục tiêu, không làm, và thế nào là thất bại

**Mục tiêu**
- G1. Prototype dựng trên OneHub PlatForm DS tự tuân thủ quy tắc nội dung, không cần PO yêu cầu.
- G2. PO rà được chữ của một màn hoặc cả prototype, nhận bảng lỗi + bản sửa, giữ nguyên số liệu và ý nghĩa.
- G3. Thuật ngữ thống nhất: mỗi khái niệm có đúng một cách hiển thị trên mỗi portal, lấy từ glossary.
- G4. Disclaimer có mặt ở mọi chỗ bắt buộc.

**Không làm (v1)**
- Copy marketing, key visual, quảng cáo, mạng xã hội (thuộc OneHub Graphic DS). Thẻ giới thiệu tính năng *bên trong* sản phẩm (như thẻ ở trên) vẫn thuộc phạm vi.
- Viết PRD, tài liệu, email; làm "humanizer" cho văn bản dài.
- Thay đổi định nghĩa trong glossary hay tự chốt các thuật ngữ đang gắn ⚠.
- Thẩm định pháp lý: mẫu disclaimer cần pháp chế duyệt trước khi dùng thật.
- Giao diện tiếng Anh, i18n.

**Thất bại dù vẫn "chạy được" nếu**
- README dài ra tới mức lấn các quy tắc hình ảnh, hoặc Claude bỏ qua phần nội dung.
- Chữ sau khi sửa văn hoa hơn, nặng Hán-Việt hơn, hoặc cứng như văn bản hành chính.
- Bản sửa làm đổi số liệu, đổi mức cam kết (ví dụ "có thể" thành "sẽ"), hoặc đổi nghĩa trạng thái (Đã gửi thành Đã tiếp nhận).
- PO phải nhớ gọi skill thì chữ mới đúng.
- Tồn tại hai bộ quy tắc lệch nhau (README nói một kiểu, skill nói một kiểu).

## 3. Ràng buộc

- Claude Design bản riêng đóng cửa 14/12/2026; design system đã chuyển thành Design System artifact. OneHub PlatForm DS: `https://claude.ai/artifact/Sbth5XETtUU4tjxx7SQmET` (bạn sở hữu, chia sẻ trong tổ chức).
- Khi dựng màn hình, Claude đọc **toàn bộ README** mỗi lần, và mở file khác qua đường dẫn ghi trong README. Anthropic khuyên giữ README ngắn, và lưu ý skill chỉ được nhắc tên trong README thì không phải lúc nào cũng được dùng. Vì vậy quy tắc cốt lõi phải viết thẳng trong README.
- Chưa có tài liệu nào xác nhận skill cấp tổ chức được nạp trong phiên dựng Design. Thiết kế không phụ thuộc vào điều này.
- Design system mặc định của tổ chức hiện là "OMRE Design System". PO không chọn OneHub PlatForm DS thì không nhận quy tắc.
- Glossary (`onehubguide.vercel.app/glossary.html`, cập nhật 25/08/2026): 557 dòng, 17 nhóm; có cột tên tiếng Anh, tên tiếng Việt, định nghĩa, nguồn; **không có** cột "hiển thị trên UI thế nào". Nhiều dòng là tên trường kỹ thuật (`is_onboarded`, `XPTransaction`). Tên tiếng Việt viết hoa từng chữ ("Chỉ số Sức khoẻ Tài sản"). Khoảng 30% tên tiếng Việt dài từ 5 âm tiết. 70 dòng gắn ⚠ chưa chốt.
- Nguồn quy tắc đã có trong project: README design system (mục Nội dung), Master v5.18 ("Dễ hiểu. Có căn cứ. Tôn trọng lựa chọn."), Customer Portal v1.12 §0J.5 (bảng nhãn và nghĩa trạng thái), `work-voice-onehub.md` (không em dash, tránh buzzword; giọng làm việc nội bộ, không dùng nguyên cho UI).
- 4 skill tham khảo trên GitHub đều giấy phép MIT; lấy ý tưởng và cấu trúc, ghi nguồn khi chuyển thể nội dung.

## 4. Các cách đã cân nhắc

| Cách | Mô tả | Được | Mất |
|---|---|---|---|
| A | Chỉ viết thêm quy tắc vào README design system | Đơn giản, luôn có hiệu lực khi dựng | README phình to; chỉ dùng được trên một design system; không dùng lại khi chat hay viết ở nơi khác |
| B | Skill riêng, cài cho tổ chức; README chỉ trỏ sang | Dùng mọi nơi, PO gọi ra để rà | Chưa chắc được nạp khi dựng Design; chữ lúc dựng prototype vẫn có thể sai |
| **C (đã chọn)** | Skill là nguồn duy nhất. Khối quy tắc cốt lõi (~25 dòng) đặt trong README. Cả thư mục skill đặt bên trong design system để Claude mở khi cần. Cùng thư mục đó nén lại để cài làm skill tổ chức | Đúng ngay lúc dựng; rà được ở mọi nơi; một nguồn duy nhất | Mỗi lần sửa quy tắc phải đồng bộ sang design system |

Bạn chọn C ngày 02/12/2026.

## 5. Thiết kế

### 5.1 Bố cục thư mục (bản gốc nằm trong project local)

```
01_Material/OneHub UX Writing/
  DESIGN.md                      bản thiết kế này
  onehub-ux-writing/             thư mục skill (nguồn duy nhất)
    SKILL.md                     cách dùng: chế độ Viết, chế độ Rà, quy trình
    references/
      core-rules.md              khối quy tắc cốt lõi (bản gốc của đoạn trong README)
      terms-ui.md                thuật ngữ hiển thị theo portal
      components.md              mẫu chữ cho từng thành phần + giới hạn độ dài
      anti-patterns.md           lỗi văn dịch, từ thúc giục, dấu câu, khuôn tiêu đề; cặp sai → đúng
      states.md                  nghĩa trạng thái (Đã lưu / Đã gửi / Đã tiếp nhận …)
      disclaimers.md             mẫu disclaimer theo ngữ cảnh
      examples.md                ví dụ trước/sau để hiệu chỉnh giọng
  research/                      ghi chú nghiên cứu có nguồn (vn-market, global-ds, disclaimers)
  tools/
    sync_glossary.py             lấy glossary từ Vercel, so với terms-ui.md, báo thuật ngữ mới/đổi/bỏ
    check_copy.py                kiểm tra máy các lỗi cơ học (em dash, "!", emoji, viết hoa từng chữ, từ cấm, thuật ngữ sai)
  evals/
    cases.jsonl                  bộ ca kiểm thử sai → đúng
  dist/
    onehub-ux-writing.zip        gói để cài làm skill tổ chức
```

`tools/` và `evals/` chỉ dùng khi bảo trì skill, PO không cần chạy.

### 5.2 Hai chế độ của skill

**Viết** (mặc định, khi Claude tạo hoặc sửa chữ giao diện):
1. Xác định portal (Agent / Customer / Operations), người đang dùng màn, và loại thành phần.
2. Lấy thuật ngữ từ `terms-ui.md` theo đúng portal.
3. Áp mẫu trong `components.md`.
4. Nếu màn có ước tính, phép tính, nội dung AI, tư vấn, dữ liệu bên thứ ba, hoặc thông tin pháp lý: thêm disclaimer từ `disclaimers.md`.
5. Tự rà theo danh sách kiểm trong `core-rules.md` trước khi trả kết quả.

**Rà** (khi PO yêu cầu "rà chữ", "sửa văn phong", "check UX writing" …):
- Đầu vào: một màn, cả prototype, hoặc đoạn chữ dán vào.
- Nếu chưa rõ portal hoặc người dùng, hỏi tối đa 3 câu; nếu đoán được thì ghi rõ đã đoán gì.
- Đầu ra: bảng `Vị trí | Hiện tại | Đề xuất | Lý do | Loại`. Loại gồm: **Sửa luôn**, **Cần PO quyết** (ảnh hưởng nghĩa, thuật ngữ ⚠, cam kết), **Giữ nguyên**. Sau bảng là bản chữ đã sửa hoàn chỉnh.
- Không bao giờ đổi số liệu, mức cam kết, nghĩa trạng thái. Chỗ nào buộc phải đổi thì xếp vào "Cần PO quyết".
- Trong Design artifact, nếu PO đồng ý thì Claude sửa thẳng trên prototype.

### 5.3 Khối quy tắc cốt lõi trong README (bản nháp)

Thay mục "Nội dung (content fundamentals)" hiện tại của README bằng khối dưới (khoảng 25 dòng, ~2,5 KB). Các quy tắc cũ đều được giữ lại bên trong.

```markdown
## Nội dung (UX writing)
Bộ quy tắc đầy đủ ở `ux-writing/SKILL.md`. Mở file đó khi viết hoặc rà chữ cho cả màn hình, khi cần thuật ngữ, thông báo lỗi, màn hình trống, hộp xác nhận hay disclaimer.

- **Giọng:** như một đồng nghiệp am hiểu nghề đang nói chuyện: rõ, đủ ý, không quảng cáo. Đọc to lên không thấy gượng.
- **Xưng hô:** gọi người đang dùng portal là "bạn". Người mua, người bán là "khách hàng". AI tự gọi là "OneHub AI".
- **Thuật ngữ:** dùng đúng cách hiển thị trong `ux-writing/references/terms-ui.md`. Một khái niệm một tên trên toàn portal. Viết tắt theo ngành khi phổ biến (PN, WC, HĐMB, CCCD, HH).
- **Viết hoa:** chỉ chữ đầu câu và tên riêng, kể cả với thuật ngữ ("Hồ sơ khách hàng"). In hoa toàn bộ chỉ cho overline.
- **Tiêu đề:** nói thẳng người dùng làm được gì hoặc đang xem gì. Không trích lời thoại trong ngoặc kép, không ghép hai vế bằng gạch hay dấu hai chấm, không hỏi rồi tự trả lời.
- **Nút:** động từ + đối tượng, gọi đúng thứ người dùng nhận được ("Tính khoản trả", không phải "Lập kế hoạch ngay").
- **Đủ chữ:** không cắt cụt cụm từ ("giá căn hộ", "vốn tự có", "tổng tiền lãi").
- **Tránh văn dịch:** "một cách + tính từ", "được … bởi …", "thực hiện việc", "tiến hành", "cho phép bạn …", chuỗi "của … của …", "Có ngay …".
- **Tránh thúc giục, phóng đại:** "ngay", "chỉ cần", "dễ dàng", "tốt nhất", "hàng đầu", "số 1".
- **Dấu câu:** không dùng gạch dài (—) và không dùng gạch để nối hai vế câu; khoảng số viết "2–3 tỷ". Ngoặc kép “ ”, dấu ba chấm "…". Không dấu chấm than, không emoji.
- **Trạng thái:** gọi đúng sự kiện: Đã lưu (chỉ mình thấy), Đã gửi (đã chuyển đi), Đã tiếp nhận (bên nhận đã xác nhận). Chưa có dữ liệu thì ghi "Chưa có dữ liệu", không ghi 0.
- **Số liệu:** 4,85 tỷ · 2.418 căn · 35 tr/m² · 100.000.000 đ.
- **Disclaimer:** bắt buộc ở mọi chỗ có số ước tính, kết quả tính toán, nội dung do AI tạo, lời tư vấn, dữ liệu của bên thứ ba hoặc thông tin pháp lý. Lấy mẫu trong `ux-writing/references/disclaimers.md`, đặt ngay dưới kết quả.
```

Khi viết bản chính, builder thêm ba ý từ nghiên cứu (mục 5.9): báo lỗi theo khuôn "Không … được", cấm "nhất / duy nhất / số 1", nhãn AI hiện ngay khi nội dung AI xuất hiện; khối vẫn giữ trong khoảng 25–30 dòng.

### 5.4 Thuật ngữ hiển thị (`terms-ui.md`)

Cột: `Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú`. Chỉ có một cột hiển thị chung; khi một portal cần tên khác (thường là Customer Portal cần tên phổ thông hơn) thì ghi vào cột ngoại lệ. Lý do: chỉ Customer Portal có bảng nhãn đã chốt; Agent và Operations chỉ có cây điều hướng ở mức Working, chưa đủ căn cứ để dựng ba cột riêng.

- **Nguồn nhãn:** glossary; Customer Portal v1.12 §0J.5 (đã chốt); cây điều hướng trong `10_OH_AgentFoundationIA_v2.2.md` và `14_OH_OperationsPortal_v0.6.md` (Working, ghi chú rõ trong cột Ghi chú).
- **Viết tắt ngành** (PN, WC, HĐMB, CCCD, HH): dùng được ở Agent và Operations Portal; ở Customer Portal viết đầy đủ ("phòng ngủ", "hợp đồng mua bán").

- **Chọn lọc:** chỉ đưa vào khái niệm, đối tượng, hành động, trạng thái mà người dùng thấy trên giao diện. Bỏ tên trường, công thức, chỉ số nội bộ không hiển thị. Ước tính 120–180 dòng.
- **Tiếng Việt hay tiếng Anh** (theo câu trả lời của bạn): mặc định dùng tên tiếng Việt. Dùng tên tiếng Anh khi tên tiếng Việt dài từ 5 âm tiết, hoặc là từ dịch gượng mà người trong nghề không nói. Quyết định **một lần cho mỗi thuật ngữ** và ghi vào bảng; không đổi qua lại giữa các màn.
- **Viết hoa:** chuyển tên trong glossary về sentence case ("Chỉ số sức khoẻ tài sản").
- **Thuật ngữ ⚠:** vẫn đưa vào bảng nếu đang hiện trên UI, kèm cờ ⚠. Ở chế độ Rà, mọi chỗ dùng thuật ngữ ⚠ xếp vào "Cần PO quyết".
- **Nguồn ưu tiên khi mâu thuẫn:** Customer Portal §0J.5 (nhãn đã chốt) > README design system > glossary.
- **Ngoài glossary:** thêm các nhãn UI phổ biến (Lưu, Huỷ, Thử lại, Để sau, Xem tất cả …) để tránh mỗi màn một kiểu.
- Mình soạn bản đầu từ glossary; **bạn duyệt bảng này** trước khi phát hành (đây là phần quyết định thuộc về bạn, không phải builder).

`sync_glossary.py`: chạy khi glossary cập nhật. Tải trang, lưu bản chụp CSV, so với `terms-ui.md`, in danh sách thuật ngữ mới, đổi tên, bị bỏ. Người duyệt quyết định đưa gì vào bảng; script không tự sửa bảng.

### 5.5 Mẫu cho từng thành phần (`components.md`)

Bám theo component có trong OneHub PlatForm DS: Button, Dialog (xác nhận, xoá), Toast, EmptyState, SystemState, Alert, AccessBanner, Tooltip, Input (nhãn, gợi ý, placeholder, lỗi), Tabs/NavItem, StatCard, DataTable (tiêu đề cột), ListingCard, DealCard, AIActionCard / AgentSuggestion, thông báo, và thẻ giới thiệu tính năng.

Mỗi thành phần viết theo cùng một khuôn (theo Atlassian): mục đích, tiêu đề, nội dung, nút, giọng, cặp Nên / Không nên lấy từ bối cảnh BĐS. Giới hạn độ dài tính bằng ký tự tiếng Việt, đặt theo cỡ chữ của design system (nút 15px, mobile 375px); số cụ thể builder tự chốt khi viết.

Quy tắc chính rút từ nghiên cứu:
- **Nút:** động từ + đối tượng, 1–4 từ, không dấu chấm. Gọi đúng kết quả. Không dùng "OK", "Xác nhận", "Gửi đi" khi có động từ cụ thể hơn.
- **Lỗi:** chuyện gì xảy ra + cách sửa; nêu nguyên nhân khi có ích. Dùng khuôn "Không … được" hoặc "Không thể …", không dùng "… thất bại". Lỗi theo ô nhập hiện ngay dưới ô, giữ nguyên dữ liệu đã nhập. Không đổ lỗi, không đùa, không "Rất tiếc!".
- **Toast:** danh từ + "đã …" ngắn gọn ("Đã lưu tin đăng"), không "thành công", không "!"; tối đa một hành động (ví dụ "Hoàn tác"). Không dùng toast cho lỗi cần xử lý.
- **Hộp xác nhận:** chỉ cho hành động không hoàn tác được. Tiêu đề là câu hỏi cụ thể ("Xoá tin đăng này?"), nút nhắc lại hành động ("Xoá tin đăng"), không "Có / Không". Khi hành động chính là "Huỷ …" thì nút đóng ghi "Giữ lại", không ghi "Huỷ".
- **Màn hình trống:** 4 loại: lần đầu, không có kết quả, đã xử lý hết, không có quyền. Một dòng tiêu đề + 1–2 câu + tối đa 2 nút. Không hiện "Không có kết quả" khi còn đang tải.
- **Ô nhập:** nhãn 1–3 từ, luôn hiện phía trên ô, không dấu hai chấm. Không để nhãn, hướng dẫn hay định dạng bắt buộc trong placeholder. Thông tin quan trọng không chỉ nằm trong tooltip.
- **Trạng thái tiến trình:** "Đang …" khi chạy, "Đã …" khi xong, "Chưa …" khi có thể còn thay đổi ("Chưa xác minh").
- **Nội dung AI:** nhãn chữ + biểu tượng, hiện ngay khi nội dung xuất hiện (khớp Luật Trí tuệ nhân tạo 134/2025). Không nhân cách hoá AI, không nói quá. Có nguồn, và độ tin cậy ghi Cao / Trung bình / Thấp, không ghi phần trăm giả.

### 5.6 Disclaimer (`disclaimers.md`)

Theo câu trả lời của bạn, disclaimer là bắt buộc. Ngữ cảnh bắt buộc: kết quả công cụ tính khoản vay/khoản trả; ước tính giá, định giá (CMA); dự phóng lợi nhuận đầu tư; nội dung do OneHub AI tạo hoặc tóm tắt; thông tin niêm yết do bên thứ ba cung cấp; tình trạng pháp lý; dữ liệu thị trường; ước tính hoa hồng, thu nhập của môi giới.

Mỗi ngữ cảnh có bản ngắn (một dòng, đặt ngay dưới con số và trước nút hành động) và bản đầy đủ (mở rộng tại chỗ hoặc ở trang chi tiết; không chỉ nằm trong tooltip vì tooltip không bấm được trên điện thoại).

Khuôn mỗi câu: **đây là gì + chưa tính khoản nào + ai quyết định hoặc bước tiếp theo**. Ví dụ bản ngắn cho công cụ tính: "Kết quả chỉ để tham khảo. Lãi suất và khoản trả thực tế do ngân hàng quyết định." Nói "OneHub" khi nền tảng là chủ ngữ, không "chúng tôi". Không dùng câu chối bỏ trách nhiệm toàn bộ ("hoàn toàn không chịu trách nhiệm"). Chỉ ghi "đã xác thực" khi thật sự đã kiểm tra, kèm kiểm tra gì và ngày nào. Cấm "nhất", "duy nhất", "số 1", "chính xác tuyệt đối" (Luật Quảng cáo sửa đổi 2025).

Bản nháp 8 ngữ cảnh và 8 câu hỏi cho luật sư nằm trong `research/disclaimers.md`.

Trạng thái duyệt: nếu pháp chế đã có câu disclaimer được duyệt thì dùng làm gốc. Nếu chưa, prototype dùng bản nháp của builder để màn hình đủ thành phần; trong `disclaimers.md` mỗi mẫu ghi "Bản nháp, chưa duyệt pháp chế" (ghi trong file, không hiện trên giao diện). Trước khi đưa vào sản phẩm thật, pháp chế phải duyệt.

### 5.7 Ví dụ hiệu chỉnh (`examples.md`)

10–20 cặp trước/sau, gồm: thẻ "Kế hoạch tài chính", các cặp "nhãn lịch sử → nhãn hướng đích" trong Customer Portal §0J.5 (nhãn hướng đích là cố định: skill không bao giờ đề xuất sửa, chế độ Rà xếp chúng vào "Giữ nguyên"), chữ đang có trong `ui_kits/` của design system, và ví dụ từ nghiên cứu thị trường. Sau này PO gặp chỗ nào đọc gượng thì bổ sung vào đây; đây là phần giúp skill viết đúng giọng nhiều nhất.

### 5.8 Phát hành và đồng bộ

1. Bản gốc: thư mục `onehub-ux-writing/` trong project local.
2. Đẩy lên OneHub PlatForm DS: thay mục Nội dung trong `project/README.md` bằng khối ở 5.3, và thêm thư mục skill vào `project/ux-writing/`. Vì design system được chia sẻ cho cả tổ chức, **mình sẽ hỏi bạn trước khi đẩy**.
3. Skill tổ chức: nén thành `dist/onehub-ux-writing.zip`; bạn (hoặc admin) tải lên phần Skills của tổ chức trên claude.ai.
4. Khi sửa quy tắc: sửa bản gốc → chạy kiểm thử → đẩy lại lên design system và tải lại gói zip. Ghi một dòng vào `CHANGELOG.md` của design system.
5. Đề xuất (bạn quyết): đặt OneHub PlatForm DS làm mặc định cho nhóm PO, hoặc dặn PO luôn chọn nó khi dựng prototype OneHub.

### 5.9 Nghiên cứu thị trường (đã xong, ghi chú đầy đủ có nguồn trong `research/`)

- **Tiếng Việt** (`research/vn-market.md`): nguồn chính là hướng dẫn bản địa hoá tiếng Việt của Microsoft, hướng dẫn của Proton, Quyết định 1989/QĐ-BGDĐT, Nghị định 30/2020 (viết hoa tên hành chính), và thống kê ~169 nghìn chuỗi tiếng Việt của macOS, Chrome. Gần như không có công ty Việt nào công bố hướng dẫn viết giao diện. Điểm đưa vào skill: viết lại chứ không dịch; "Không … được" thay cho "… thất bại"; bỏ "việc", "sự", "thực hiện"; câu chủ động; "chưa" cho trạng thái còn đổi; nút bắt đầu bằng động từ; ngoặc kép cong, "…" một ký tự; không dấu phẩy trước "và"; khoảng trắng giữa số và đơn vị; không trộn "bạn" với "quý khách"; dùng "Hãy" cho hướng dẫn, "Vui lòng" cho lời nhờ thật sự.
- **Design system lớn** (`research/global-ds.md`): Polaris, Atlassian, Carbon, Material 3, Microsoft, GOV.UK, Intuit, NN/g, Salesforce. Đã gộp vào 5.5. Cấu trúc file tham khảo theo khuôn cố định của Atlassian và bảng giọng "X, không phải Y" của Polaris.
- **Disclaimer và pháp lý** (`research/disclaimers.md`): Luật KDBĐS 29/2023, Luật Quảng cáo sửa đổi 2025 + Thông tư 12/2026, Luật Bảo vệ quyền lợi người tiêu dùng 2023, Luật Bảo vệ dữ liệu cá nhân 91/2025, Luật Trí tuệ nhân tạo 134/2025; cách VIB, MB, Batdongsan, Zillow, Redfin, Domain đang viết. Đã gộp vào 5.6. Đây là nghiên cứu, chưa phải ý kiến pháp lý.
- **Bổ sung vào khối README (5.3):** câu báo lỗi theo khuôn "Không … được"; cấm "nhất", "duy nhất", "số 1"; nhãn AI hiện ngay khi nội dung AI xuất hiện.
- **Chỗ các nguồn không thống nhất và cách chọn:** kiểu bỏ dấu (xem mục 7); dấu chấm cuối câu: có với thông báo là câu đủ, không với nút, tiêu đề, nhãn; khoảng số dùng en dash trong bảng và thẻ số, "từ … đến …" trong câu văn.

### 5.10 Kiểm thử

- **Kiểm tra máy** (`check_copy.py`): 0 lỗi cơ học (em dash, gạch nối hai vế, "!", emoji, viết hoa từng chữ, từ trong danh sách tránh, thuật ngữ không có trong `terms-ui.md`).
- **Chế độ Viết:** dựng 3 màn mẫu (một màn Agent Portal có công cụ tính, một màn Customer Portal, một màn Operations Portal) với README cũ và README mới, cùng một câu lệnh; so số lỗi và độ tự nhiên.
- **Chế độ Rà:** chạy trên thẻ "Kế hoạch tài chính" và 5 màn khác; kiểm tra bắt đủ lỗi, giữ nguyên số liệu, xếp đúng "Cần PO quyết".
- **Bộ ca** `evals/cases.jsonl`: 25–40 cặp sai → đúng.
- **Chốt chất lượng:** bạn đọc 5 màn sau khi sửa và xác nhận đúng giọng.

## 6. Quyết định của bạn (đã chốt 02/12/2026)

1. PO dựng prototype bằng Claude Design.
2. Xưng hô theo góc nhìn người dùng của từng portal; người mua, người bán gọi là "khách hàng".
3. Thuật ngữ tiếng Việt dài quá thì được dùng tiếng Anh.
4. Nghiên cứu và tham khảo thông lệ thị trường.
5. Luôn có disclaimer cho người dùng.
6. Không dùng em dash.
7. Đi theo hướng C.
8. Các phần còn lại theo đề xuất của builder.

## 7. Builder tự quyết (bạn có thể sửa)

- Cách hiểu câu 2: "bạn" cho người dùng mọi portal; "khách hàng" viết thường khi ở giữa câu.
- Cách hiểu câu 3: ngưỡng 5 âm tiết hoặc từ dịch gượng; quyết định theo từng thuật ngữ, không theo từng màn.
- Cách hiểu câu 5: bắt buộc ở các ngữ cảnh liệt kê ở 5.6, không phải mọi màn.
- Cách hiểu câu 6: cấm cả em dash và gạch nối hai vế câu; giữ en dash cho khoảng số.
- Kiểu bỏ dấu thanh: theo kiểu project đang dùng ("hoá", "khoẻ", "huỷ", "xoá"), cũng là kiểu của Quyết định 1989/2018 và Chrome. Microsoft và Apple dùng kiểu cũ ("hòa", "hủy"); bạn đổi được nếu muốn.
- i/y: giữ "y" như thị trường và design system ("tỷ", "kỹ", "lý").
- Tên file, cách chia file tham khảo, giới hạn độ dài cụ thể, thành phần của bộ kiểm thử.
- Phạm vi v1 chỉ OneHub PlatForm DS; OneHub Graphic DS để sau.

## 8. Việc cần bạn sau khi duyệt

- Duyệt bảng `terms-ui.md` (bản đầu do builder soạn).
- Chuyển mẫu disclaimer cho pháp chế.
- Cho phép đẩy bản cập nhật lên OneHub PlatForm DS.
- Tải gói zip lên Skills của tổ chức.
- Quyết định design system mặc định cho PO.
