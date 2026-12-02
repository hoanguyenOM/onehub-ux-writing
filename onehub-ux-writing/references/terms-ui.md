# Thuật ngữ hiển thị trên giao diện

**Bản đầu do builder soạn, chờ chủ sở hữu duyệt.** Các dòng ghi “Cần chốt” là chỗ nguồn đang mâu thuẫn.

## Cách dùng

- Chữ trên giao diện dùng đúng cột **Hiển thị**. Portal nào có tên khác thì xem cột **Ngoại lệ theo portal** (AP = Agent Portal, CP = Customer Portal, OP = Operations Portal).
- Cột **Không dùng** liệt kê cách gọi cần tránh, phân cách bằng dấu chấm phẩy. Công cụ kiểm chữ của người duy trì skill đọc cột này để cảnh báo.
- Tên tiếng Việt dài từ 5 âm tiết, hoặc là từ dịch người trong nghề không nói, thì giữ tên tiếng Anh. Quyết định một lần cho mỗi thuật ngữ; không đổi qua lại giữa các màn.
- Viết hoa: chỉ chữ đầu khi đứng đầu câu, nhãn hoặc nút. Giữa câu viết thường (“mở hồ sơ khách hàng”), trừ tên riêng sản phẩm (Deal Room, OneHub AI, 360 Feed).
- ⚠ = glossary chưa chốt định nghĩa. Khi rà, mọi chỗ dùng thuật ngữ ⚠ xếp vào “Cần PO quyết”.
- Nguồn: glossary (bản chụp `glossary/glossary-snapshot.csv`), Customer Portal v1.12 §0J.5 (đã chốt), cây điều hướng Agent Portal `10_OH_AgentFoundationIA_v2.2.md` và Operations Portal `14_OH_OperationsPortal_v0.6.md` (Working), README design system.
- Thuật ngữ mới: chủ sở hữu bảng đối chiếu với glossary và quyết định có đưa vào bảng không.

## Người và vai trò

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Agent | Môi giới | AP: “Agent” chỉ trong tên nghề (Agent BĐS, Agent Đầu tư) | nhà môi giới; sale | ⚠ trong nhóm Vai trò |
| Customer | Khách hàng | CP: không gọi người dùng là khách hàng, gọi “bạn” | quý khách; cust | Giữa câu viết thường |
| Seller Agent | Môi giới đầu chủ | | seller agent | |
| Buyer Agent | Môi giới đầu khách | | buyer agent | |
| Referral Agent | Người giới thiệu | | | |
| Master Agent (MA) | Đại lý | | | ⚠ |
| MA Admin | Quản trị viên đại lý | | | |
| Operator / Admin | Quản trị viên | | | |
| Mentor | Người cố vấn | | | Glossary có hai tên (Người cố vấn, Đối tác cố vấn); Cần chốt |
| Leader | Trưởng đơn vị | | | Glossary có hai tên (Quản lý đơn vị, Trưởng đơn vị); Cần chốt |
| Member | Thành viên | | | |
| Verifier | Người xác thực | | | ⚠ |
| Flipper | Nhà đầu tư lướt sóng | | | |
| Investor Tag | Nhà đầu tư | | | Nhãn trên hồ sơ khách hàng |
| OneHub AI | OneHub AI | | trợ lý ảo; chatbot; bot | Tên sản phẩm |

## Khách hàng và nhu cầu

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Customer Profile | Hồ sơ khách hàng | AP điều hướng: Hồ sơ khách | contact; danh bạ khách | Thay cho Contact |
| Contact Book | Danh bạ | | | |
| 360° Customer View | Chi tiết khách hàng | | khách hàng 360° | |
| Inquiry | Yêu cầu | CP: Nhu cầu | inquiry; INQ | Agent nhận “yêu cầu”; khách hàng tạo “nhu cầu” |
| Customer need (CP) | Nhu cầu của tôi | | Nhu cầu đang theo dõi | §0J.5, cố định |
| Add buy need (CP) | Thêm nhu cầu tìm mua | | Tạo nhu cầu mua | §0J.5, cố định |
| Send need (CP) | Gửi nhu cầu | | | §0J.5: chỉ khi gửi thật |
| Lead | Khách hàng tiềm năng | | lead | |
| Customer temperature | Nóng; Ấm; Lạnh; Tiềm năng | | HOT; WARM; COLD | |
| Customer segment | Nhóm khách hàng | | segment | |
| Tagging (Color Tags) | Gắn nhãn | | tag | |
| Consent | Đồng ý chia sẻ dữ liệu | | consent; sự đồng thuận | |
| Refer | Giới thiệu | | refer | |
| Refer-on-behalf | Giới thiệu hộ | | refer hộ | |
| Drip campaign hoặc sequences | Chiến dịch chăm sóc | | Kế hoạch Thông minh; sequence | Điều hướng AP: Chiến dịch; Cần chốt |
| Duplicate detection | Kiểm tra trùng | | | |
| Lead Distribution Rule | Phân bổ khách hàng | | phân bổ lead | |
| Reallocation | Phân bổ lại | | tái phân bổ | |
| Reclaim | Thu hồi | | | ⚠ |
| DRAFT | Nháp | | | |
| DISTRIBUTING | Đang phân bổ | | | |
| Inquiry status CONSULTING | Đang tư vấn | | | ⚠ |
| IN_TRANSACTION | Đang giao dịch | | | |
| SUCCESS | Đã hoàn tất | | Thành công | |
| STOPPED | Dừng chăm sóc | | | ⚠ |
| NOT_YET_ASSIGNED | Chưa phân bổ | | | |
| S/C (Source/Channel) | Nguồn; Kênh | | S/C | |

## Nguồn hàng và tin đăng

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Listing | Tin đăng | AP điều hướng: Nguồn hàng | listing | Glossary: Tin đăng; README và điều hướng AP: Nguồn hàng; Cần chốt khi nào dùng tên nào |
| Inventory (3 Views) | Nguồn hàng | | kho hàng | AP: Hàng của tôi; Nguồn hàng Sàn; Hàng hệ thống |
| 4 Reals Standard (TrustGuard Standard) | Nguồn hàng Bốn Thật | | 4 Reals; TrustGuard Standard | Tên thương hiệu |
| Real Property | Nhà thật; Giá thật; Người thật; Ảnh thật | | | Glossary ghi “Nhà xác thực…”; Cần chốt |
| Listing Request | Yêu cầu niêm yết | | | |
| Listing ID | Mã tin | | mã niêm yết; listing code | |
| Asset | Tài sản | CP: Bất động sản | asset | |
| Property | Bất động sản | AP, OP (bảng, hồ sơ): BĐS | | §0J.5: điều hướng CP viết đầy đủ |
| My properties (CP) | Bất động sản của tôi | | BĐS của tôi | §0J.5, cố định |
| Add property (CP) | Thêm bất động sản | | Khai báo tài sản | §0J.5, cố định |
| Digital Asset | Tài sản số | | | |
| Project | Dự án | | | |
| Master project | Đại dự án | | | |
| Sector | Phân khu | | | |
| property_type | Loại hình | | | |
| Unlisted | Đã hạ tin | | | |
| price_per_m2 (unit_price) | Đơn giá | Bảng: Giá/m² | | ⚠ |
| Favorites | Đã lưu | | yêu thích | |
| "Gu" (Saved Search Criteria) | Tiêu chí đã lưu | | Gu | |
| Map view | Bản đồ | | | |
| Grid View | Lưới; Bảng | | | |
| Quick View Card | Xem nhanh | | | |
| Sort options | Sắp xếp | | sort | |
| Default Sort ("Best Match") | Phù hợp | | Phù hợp nhất | Theo glossary |
| 3D Tour | Tour 3D | | | |
| Isolated Listing Sharing | Chia sẻ giỏ hàng riêng | | | |
| InventoryBucket | Giỏ hàng | | | |
| handover_status | Tình trạng bàn giao | | | ⚠ |
| Legal status | Pháp lý | | | Luôn kèm disclaimer số 6 |
| Pink book | Sổ hồng | | | |

## Ghép nối và hợp tác

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Co-broking | Hợp tác | AP: co-broke trong nhãn ngắn | | README giữ “Co-Broker”, “co-broke” |
| Co-Broker | Co-Broker | | | Tên sản phẩm |
| Match | Ghép nối | | | |
| Match Opportunity | Cơ hội | | | |
| Match Now | Match Now | | Ghép nối Ngay | Tên tính năng, giữ tiếng Anh |
| Match score | Mức phù hợp | | điểm match | Ghi Cao; Trung bình; Thấp hoặc %, có nguồn |
| Hard requirement (strict / non_strict) | Tiêu chí bắt buộc; Tiêu chí mong muốn | | tiêu chí cứng; tiêu chí mềm | |
| CBA (Co-Broker Agreement) | Lời mời hợp tác | | CBA | |
| Offer | Đề nghị | | offer | |
| Buy/Sell Proposal | Đề nghị mua bán | | | |
| Deal Room | Deal Room | | Phòng Giao dịch Số; Dealroom | Tên VN dài 5 âm tiết, giữ tiếng Anh |
| Deal Case | Thương vụ | | ca giao dịch; deal case | Theo điều hướng AP |
| Collaboration | Hợp tác | | | |
| ON_HOLD (Deal Room) | Tạm khoá | | | |

## Giao dịch

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Transaction | Giao dịch | | transaction | |
| Softbooking | Cọc thiện chí | | softbooking | |
| Phase 1 — Deposit | Đặt cọc | | | |
| Phase 2 — Sale Contract | Hợp đồng mua bán | AP, OP: HĐMB | | CP viết đầy đủ |
| Phase 3 — Ownership Transfer | Sang tên | | | |
| Handover | Bàn giao | | | |
| Closing | Hoàn tất | | closing | |
| Phase Tracker | Tiến độ giao dịch | | bảng theo dõi tiến độ | |
| Primary Transaction | Sơ cấp; Thứ cấp | | | |
| Transaction history | Lịch sử giao dịch | | | |
| Documents & contracts | Hồ sơ và hợp đồng | | Hồ sơ & hợp đồng | Điều hướng AP đang dùng “&”; §0J.5 dùng “và” |
| VAS (Value-Added Services) | Dịch vụ gia tăng | | VAS | |
| Services and transactions (CP) | Dịch vụ và giao dịch | | Dịch vụ & giao dịch | §0J.5, cố định |
| Results and documents (CP) | Kết quả và tài liệu | | Kết quả & tài liệu | §0J.5, cố định |

## Hoa hồng và thu nhập

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Transaction Commission (HHMG) | Hoa hồng | AP, OP: HH | | |
| GCI (Gross Commission Income) | Tổng hoa hồng | | GCI | |
| Net Commission | Hoa hồng thực nhận | | hoa hồng ròng | Không lẫn với GCI |
| Income | Thu nhập | | | |
| Network Income | Thu nhập mạng lưới | | | |
| Available Balance | Số dư khả dụng | | | |
| Held Amount | Đang tạm giữ | | | |
| Payout | Chi trả | | payout | |
| Payout Account | Tài khoản nhận tiền | | tài khoản thanh toán chi trả | |
| Reconciliation | Đối soát | | | |
| Clawback | Điều chỉnh giảm | | clawback | |
| Fee_OH (Platform Fee) | Phí nền tảng | | Fee_OH | |
| Service Fee | Phí dịch vụ | | | |
| Wallet | Ví | | | |
| GSM (Grow Share Model) | GSM | | | Tên chương trình; giải thích bằng tooltip “Chia sẻ thu nhập từ mạng lưới” |
| Network Tree | Mạng lưới | | cây mạng lưới; network tree | Điều hướng AP: Mạng lưới |
| Upline | Tuyến trên; Tuyến dưới | | | |
| Referral code | Mã giới thiệu | | | |

## Xếp hạng và uy tín

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| TierLevel (Tier, Rank) | Hạng | | level; cấp bậc; Lv | Không dùng “Lv1/Lv2” (glossary, mục nên tránh) |
| L0 - New Agent (NA) | L0 · Tân binh | | | |
| L1 - Verified Agent (VA) | L1 · Môi giới triển vọng | | | |
| L2 - Qualified Agent (QA) | L2 · Đối tác đạt chuẩn | | L2 - Đối tác cố vấn | Glossary có hai tên; Cần chốt |
| L3A - Senior Expert (SE) | L3A · Chuyên gia cấp cao; L4A · Chuyên gia bậc thầy | | | |
| L3B - Senior Leader (SL) | L3B · Trưởng nhóm cấp cao; L4B · Trưởng nhóm bậc thầy | | | |
| L5 - Partner Agent (PA) | L5 · Đối tác điều hành | | | |
| Promotion | Lên hạng; Xuống hạng | | thăng hạng; hạ hạng | |
| QA (Qualified Agent) | Môi giới đạt chuẩn | | QA | |
| XP (Experience Point) | XP | | điểm kinh nghiệm | Ngắn, quen trong ứng dụng |
| TrustScore (currentTrustScore) | Điểm uy tín | | trust score | |
| Benefit | Quyền lợi | | | |
| Proficiency (Độ lành nghề) | Độ lành nghề | | | Điều hướng AP |

## Tài khoản và xác thực

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| User Account (Account) | Tài khoản | | | |
| User Profile (Agent Profile) | Hồ sơ cá nhân | | | |
| OTP (One-Time Password) | Mã OTP | | mã xác thực một lần | |
| eKYC (Electronic Know Your Customer) | Định danh điện tử | | | |
| ID Document (CCCD/GTTT) | Giấy tờ tuỳ thân | AP, OP: CCCD | | |
| Real Estate Broker Certificate (CCHNMG/CCMG) | Chứng chỉ hành nghề | | CCHNMG; CCMG | |
| Onboarding | Làm quen | | onboarding; hội nhập | Cần chốt |
| Active | Đang hoạt động | | | |
| Deactivated | Tạm ngưng | | | |
| Banned | Bị khoá do vi phạm | | | |
| Pending Deletion | Chờ xoá | | | |
| Verified | Đã xác thực | | | Chỉ khi đã kiểm tra thật |
| Not yet verified | Chưa xác thực | | | |

## Tổ chức và quyền

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Organization | Tổ chức | | | Với sàn: “Sàn” khi nói về sàn môi giới |
| Brokerage firm | Sàn | | | |
| Department | Phòng ban; Đội nhóm; Đơn vị | | | |
| Branch | Chi nhánh | | | ⚠ |
| Role | Vai trò | | role | |
| Permission | Quyền | | | “Phân quyền” là tên trang |
| Task | Công việc | | task; nhiệm vụ | Điều hướng AP: Công việc |
| Sub-task | Việc con | | sub-task | |
| Team members | Đội ngũ | | | Điều hướng AP |
| Assigned agent | Người phụ trách | | | |

## Công cụ, AI và báo cáo

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| 360 Feed | 360 Feed | | | Tên trang |
| Market Insight | Thông tin thị trường | | market insight | Điều hướng AP |
| CMA (Comparative Market Analysis) | Định giá so sánh (CMA) | | Phân tích Thị trường So sánh | Luôn kèm disclaimer số 2 |
| AVM (Automated Valuation Model) | Giá ước tính tự động | | AVM | Luôn kèm disclaimer số 2 |
| Loan calculator | Tính khoản vay | | | Luôn kèm disclaimer số 1 |
| equity | Vốn tự có | | tiền có sẵn | |
| loan_amount | Số tiền vay | | | |
| loan_term | Thời hạn vay | | thời gian vay | |
| interest rate | Lãi suất (%/năm) | | | Ghi %/năm |
| monthly payment | Khoản trả hằng tháng | | số trả tháng | |
| monthly_interest / total_interest | Tổng tiền lãi | | tổng lãi | |
| TCO (Total Cost of Ownership) | Tổng chi phí sở hữu | | TCO | |
| registration_fee | Lệ phí trước bạ | | | |
| notary_fee | Phí công chứng | | | |
| ROI (Return on Investment) | Tỷ suất sinh lời | | ROI | Luôn kèm disclaimer số 3 |
| POI (Point of Interest) | Tiện ích xung quanh | | POI | |
| AI Lister | Đăng tin bằng AI | | Trợ lý AI Đăng tin | Cần chốt |
| AI Creator | AI Creator | | | Tên tính năng |
| AI-Generated Content | Nội dung do OneHub AI tạo | | nội dung tự động | Luôn kèm disclaimer số 4 |
| Draft | Bản nháp | | | |
| Performance Report | Hiệu suất | | | Điều hướng AP |
| Campaign | Chiến dịch | | | Điều hướng AP |

## Chính sách và tuân thủ

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Policy | Chính sách | | quy chế; bộ quy tắc | Cần chốt |
| Violation Level | Mức vi phạm | | | |
| Sanction | Biện pháp xử lý | | chế tài | |
| Feature Lock | Khoá tính năng | | | |
| Complaint | Khiếu nại | | | |
| Appeal | Kháng nghị | | phúc thẩm | Cần chốt |
| Whistleblowing | Báo cáo vi phạm | | tố giác | |
| Client Bypass | Vượt mặt môi giới | | cắt cầu | Cần chốt |
| Platform Circumvention | Giao dịch ngoài nền tảng | | đi đêm | |
| Personal Data (PII) | Dữ liệu cá nhân | | PII | |

## Nhãn giao diện chung

| Khái niệm (tên gốc) | Hiển thị | Ngoại lệ theo portal | Không dùng | Ghi chú |
|---|---|---|---|---|
| Save | Lưu | | lưu lại | |
| Cancel (đóng hộp thoại) | Huỷ | | huỷ bỏ | Khi hành động chính là “Huỷ …”, nút đóng ghi “Giữ lại” |
| Keep | Giữ lại | | | |
| Delete | Xoá | | | |
| Undo | Hoàn tác | | | |
| Retry | Thử lại | | | |
| Later | Để sau | | | |
| See all | Xem tất cả | | xem thêm tất cả | |
| See more | Xem thêm | | xem kỹ hơn | |
| Edit | Sửa | | | |
| Search | Tìm kiếm | | | |
| Filter | Bộ lọc | | | |
| Clear filters | Xoá bộ lọc | | | |
| Download | Tải xuống | | | |
| Upload | Tải lên | | upload | |
| Share | Chia sẻ | | | |
| Copy | Sao chép | | copy | |
| Close | Đóng | | | |
| Back | Quay lại | | | |
| Next (bước) | Tiếp theo | | | Chỉ dùng trong luồng nhiều bước |
| Personal page (CP) | Trang cá nhân | | Của tôi | §0J.5, cố định |
| Request advice (CP) | Gửi yêu cầu tư vấn | | Nhận tư vấn | §0J.5, cố định |
| Ask expert portfolio (CP) | Nhờ chuyên gia tư vấn danh mục | | Nhờ chuyên gia xem danh mục của bạn | §0J.5, cố định |
| Request re-check (CP) | Đề nghị kiểm tra lại | | | §0J.5, cố định |
| New matches (CP) | Có [n] căn mới phù hợp | | [n] căn mới khớp; 3 căn mới khớp | §0J.5, cố định |
| No data | Chưa có dữ liệu | | | Không ghi 0 |
| Not entered | Chưa nhập | | | |
