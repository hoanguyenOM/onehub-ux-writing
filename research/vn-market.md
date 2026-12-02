# Vietnamese UI copy: market research notes

Compiled 2026-12-02. All content paraphrased; direct quotes kept under 15 words. Tags: [P] primary source, [S] secondary/community, [C] corpus check run locally (actual shipped UI strings), [U] unverified or inferred.

---

## A. Official localization style guides

### A1. Microsoft Vietnamese Localization Style Guide [P]
URL: https://download.microsoft.com/download/b/f/e/bfecb1b4-21ab-48fd-a48c-c2471b026f8f/vie-vnm-StyleGuide.pdf (60 pp., current Microsoft Learn edition, includes Copilot-prompt section, so 2023 or later)
Normative refs: Từ điển Tiếng Việt 2008 (Hoàng Phê / Vietlex), Từ điển Chính tả (Hoàng Phê 2006), Chính tả tiếng Việt (2003).

**Voice**
- Clear, friendly, concise, like everyday conversation, not formal technical/commercial language (§2.1).
- Rewrite rather than translate: read the whole screen and write it as if you wrote it originally; cut unnecessary content (§2.1.1). Example: "Remember my password" becomes "Lưu mật khẩu của tôi"; "We recommend that you back up..." becomes "Bạn nên thường xuyên sao lưu tệp."
- No word-for-word translation; check strings in the live UI; split sentences; drop descriptors (§2.1.3).
  - Good "Không lưu được hình ảnh." / Bad "Lưu hình ảnh thất bại."
  - Bad: a literal joke ("Máy chủ tồi. Không có bánh rán cho bạn!"). Good: "Máy chủ đang gặp lỗi. Vui lòng thử lại sau!"
- "Modern" over "classic" wording (§2.1.4):
  - "Tải về không thành công" → "Không tải được"
  - "theo các bước sau đây" → "theo cách sau"
  - "giấu" → "ẩn"; "học" → "tìm hiểu"; "mã định danh" → "ID"
  - "Vui lòng đợi" → "Xin chờ"
  - "Xác định hành động mà máy chủ sẽ thực hiện..." → "Chỉ rõ thao tác cho máy chủ..." (drops "thực hiện")
- Short everyday words: "hủy" rather than "hủy bỏ", "nhập" rather than "nhập vào/đưa vào".
- Sentence fragments are fine: "Nếu bạn vẫn còn sự cố" → "Nếu còn sự cố"; "Dùng ngay phiên bản đầy đủ" (§4.1.15).
- Conjunctions for a conversational flow: "Nhờ kết nối qua các kênh dữ liệu mã hóa toàn bộ, nên..." rather than "Bởi vì mọi kết nối được hình thành qua..." (§4.1.7). The better version also removes "được".

**Form of address**
- Address the user directly as "bạn". Avoid third-person "user/người dùng" in addressing them (§2.1.2, §2.2.1). Example: "Bạn có muốn tiếp tục không?"
- Company voice "chúng tôi" for reassurance: "...chúng tôi sẽ tiếp tục từ nơi chúng tôi vừa rời khỏi."
- Generic references: no gendered pronouns (anh ấy, cô ấy, ông, bà, chú, bác). Instead use "bạn", a plural noun, the role ("khách hàng", "người dùng"), "người đó", or "họ" as a last resort (§3.1). For plural generalizations: "quý vị, các bạn, họ".
- Plain language: two syllables over three; avoid old-generation or regional words ("lavabo" → "chậu rửa/bồn rửa"; "cha/bố" not "thầy, tía, ba") (§3).
- Accessibility: "Chọn" not "Nhấp (vào)"; spell out "và", "cộng", "khoảng" rather than &, +, ~ (§3.2).

**Capitalization (§4.1.5)**
- Only the first letter of a sentence is capitalized. Menu, button, dialog title and command: capitalize the first word only.
  - "Chọn tất cả" not "Chọn Tất Cả"; "Máy chủ tự động" not "Máy Chủ Tự Động"; "Hiện Khởi động nhanh" not "Hiện Khởi Động Nhanh".
- Proper names: every syllable capitalized ("Việt Nam", not "Việt nam").
- Translated feature names: capitalize the first word of the compound ("Trình hướng dẫn Tăng kích cỡ").
- Names of departments and policies: first letter of the compound ("Bộ Lao động - Thương binh và Xã hội").
- Inconsistency: §4.1.10 says title capitalization "is accepted" (Mô tả Nhà cung cấp Dữ liệu Tin cậy). This conflicts with §4.1.5. Treat §4.1.5 as the rule.

**Punctuation (§4.1.14, §4.1.16)**
- No space before . , ; : ! ? ) ] } ”. One space after. No space after ( [ { “.
- No comma before "và" or "hoặc".
- Colon: no space before it, one after. A list continuing the sentence after a colon starts lowercase. Bulleted items on new lines start uppercase. Never use ":-".
- Hyphen: do not use hyphens to translate English compounds ("Easy-to-use" → "Dễ sử dụng").
- En dash for ranges ("2–5 giờ chiều"). Em dash only for interruptions, and the guide's own examples are inconsistent about spacing.
- Ellipsis "…" and "v.v." for et cetera.
- Quotes: double “…” or single ‘…’. Closing quote goes before the period or comma: “Chào anh Frank”, HAL chào.
- Parentheses: no inner spaces.
- Number + unit: non-breaking space ("250 GB"). No space before %: "80%".
- Error messages end with a period (§5.5.2).

**Numbers**
- Decimal comma ("5,25 cm"). Thousands separator is a period ("1.526"; "$ 1.526,75"). Use a period rather than a space, to avoid line-wrap issues.
- Version numbers keep the period ("Phiên bản 5.1").
- Numerals: cardinals in digits; ordinals usually in words ("thứ nhất, thứ hai").

**Loanwords and acronyms (§4.1.2, §4.1.4)**
- Keep established English terms when a translation would be ambiguous, too long, or less familiar (OK, tab, PC, USB, monitor, modem).
- Keep English acronyms. Do not invent Vietnamese acronyms. On first use in documentation: Vietnamese term (English term, ACRONYM).
- Common acronyms (ISO, ANSI) are used alone.
- Do not abbreviate expressive words: "Vui lòng/Làm ơn", "Cảm ơn", "Xin lỗi/Rất tiếc".
- Acceptable UI abbreviations: "v.v.", "CNTT".

**Word order and grammar**
- Vietnamese compounds reverse English order ("Internet Accounts" → "Tài khoản Internet").
- Adjective after the noun, adverb before the verb.
- "Của" only when needed for clarity. Do not add "việc" before a verb used as a gerund ("Đọc cuốn sách này là bắt buộc", not "Việc đọc...").
- Tense markers (đã/đang/sẽ) only when emphasis is needed.
- Negation nuance: "không" means no; "chưa" means not yet; "chẳng" signals indifference. Use "chưa" for states that can still change.
- Prepositions: "update/upgrade to" → "cập nhật/nâng cấp lên"; "on the menu/page" → "trên".
- Imperatives: "Hãy + verb" for instructions; "Vui lòng + verb" for a polite request; drop "hãy" in subordinate clauses.

**Error messages (§5.5.2)**
- Write them as declarative statements. Use "lỗi" consistently: "An error occurred" → "Có lỗi."
- Collapse English variants into one Vietnamese pattern:
  - Could not / Cannot / Unable to find → "Không tìm thấy..."
  - Failed to connect → "Không kết nối được"
  - Not enough / Insufficient memory → "Không đủ bộ nhớ"
  - "... is not available / unavailable" → "Không có ..."
- Model sample: "Mật khẩu không đúng, xin thử lại. Mật khẩu có phân biệt chữ hoa/chữ thường."
- Model sample: "Khóa sản phẩm này không đúng. Vui lòng kiểm tra và nhập lại."
- Placeholders: find out what fills %s or %d so the grammar still works.

**Tone-mark style (implicit; checked by text count) [C]**
- The guide uses old/"classic" placement throughout: xóa ×6, hủy ×5, hóa ×3, khóa ×1, tùy ×1. No "hoá", "xoá" or "huỷ" appears.
- Microsoft Word and Teams Vietnamese UI strings on this Mac are also old style (xóa, hủy).

### A2. Proton, "Guidance for Vietnamese" (localization community guide, updated Oct 28, 2025) [P for Proton]
URL: https://localize.proton.me/t/guidance-for-vietnamese/3345
- Capitalize the first word of a sentence, title or UI command, plus proper names. "internet" and "web" are lowercase mid-sentence. Days and months are lowercase ("thứ Hai", "tháng Chín").
- Lowercase after a colon on the same line.
- Avoid abbreviations unless space-limited. Days: T2–T7, CN. Months: Thg1–Thg12.
- Omit "we/you" subjects and possessives where possible.
- Infinitive for actions and titles ("Nhập"). "Đang + verb" for progress ("Đang nhập dữ liệu").
- No period on titles, links, buttons, checkboxes or short error labels ("Lỗi xác minh chữ ký"). Periods on full sentences.
- **Replace exclamation marks with periods.** Bad: "Đã đặt lại chủ đề!" Good: "Đã đặt lại chủ đề. Đang điều hướng lại…"
- Avoid parentheses where possible.
- **Avoid em dashes** between ideas; use a comma or period. Ranges: "Từ ... đến ...".
- Replace "&" with "và".
- Non-breaking space for number + unit ("1 GB"). Decimal comma, leading zero ("0,5"). Thousands with a period ("15.000"). No separator in years.
- Time "9:25 chiều". Date dd/mm/yyyy ("31/01/2022").
- Currency code after the number ("30 EUR").
- Loanwords: pick the English term or the Vietnamese one by which is used more. No plural "-s" on English loans. Avoid excessive anglicisms.
- "and much more" → "…" or "v.v.".
- CTAs: neutral infinitive ("Sao chép tệp", "Tham gia ngay"). For engagement, a first-person-plural company voice ("Liên hệ với chúng tôi").

### A3. Unbabel, Language Guidelines: Vietnamese [S, vendor guide]
URL: https://help.unbabel.com/hc/en-us/articles/360022945614-Language-Guidelines-Vietnamese
- Polite neutral pronouns are tôi, chúng tôi, bạn, các bạn. Kinship terms depend on the relationship.
- Quotes “ ” with no inner space. No space around a slash. No space before %.
- Em dash with spaces around it (this differs from the Microsoft examples).
- Thousands separator "." and decimal ",". Avoid "1,000" and "1 000".
- Dates dd/mm/yyyy or dd-mm-yyyy. 12-hour clock with sáng/chiều/tối ("7:30 sáng").
- Currency symbol before the number with no space ("$5"). ISO codes untranslated ("5 USD").
- No comma before "và".

### A4. Apple [C: Apple's public style guide has no Vietnamese volume]
- Apple's Style Guide (US English) defers to language-specific resources, and its Vietnamese guide is internal. A job posting mentions Vietnamese style guides and glossaries. https://support.apple.com/guide/applestyleguide/toc
- **Corpus check: macOS 26.6 system Vietnamese strings, ~169k strings in /System/Library/*Frameworks/*/Resources/*.loctable:**
  - Tone marks: entirely old style. AppKit: xóa 63, hủy 41, tùy 31, khóa 28, hòa 2, and **0** new-style forms.
  - Buttons: Cancel = "Hủy", Done = "Xong", Delete/Remove = "Xóa", Save = "Lưu", Close = "Đóng", Not Now = "Để sau", Undo = "Hoàn tác", Edit = "Sửa", Next = "Tiếp", OK = "OK".
  - Mostly sentence case. Quirk: some command-reference buttons keep a capital on the second word ("Không Lưu", "Vẫn Lưu", "Xem Nhanh"), because they name a command or feature.
  - Curly quotes “%@” in 7,277 strings vs straight " in 342. Single-character ellipsis "…" in 2,538 vs "..." in 113 ("Đang xuất…", "Lưu thành…").
  - "bạn" in 21k strings, "của bạn" in 10.8k. **"quý khách" in 0.** "!" in only 119 of 169k strings. Em dash in 41 strings, en dash in 307.
  - Errors follow "Không thể + verb + object." ("Không thể lưu bảng màu.", "Không thể mở tài liệu “%@” vì...") and "Đã xảy ra lỗi" for generic errors. Please = "Vui lòng ...".
  - Apple overuses "được/bị/của bạn", for example "Mục này sẽ bị xóa ngay lập tức." Its strings are themselves translated copy, not a model of native-first writing.

### A5. Google / Android / Material [C + P]
- No public Vietnamese style guide from Google. The Material communication codelab exists in Vietnamese, but it is **AI-translated**, so it is not a style reference. https://codelabs.developers.google.com/codelabs/material-communication-guidance?hl=vi
- Google developer style "Write for a global audience" is source-side guidance only. https://developers.google.com/style/translation
- **Corpus check: Chrome 158 Vietnamese locale.pak:** tone marks are **mostly new style but mixed**: hoá 251 vs hóa 102, xoá 243 vs xóa 85, khoá 147 vs khóa 80, tuỳ 66 vs tùy 43, huỷ 12 vs hủy 9 ("Huỷ" 10 vs "Hủy" 6 as labels).
  - The Chromium/Electron locale bundled in Figma shows the same pattern (new 784 vs old 398). Google appears to be migrating to the 2018 MOET style but is inconsistent.
  - Chrome uses "Hãy thử lại" (208 "Hãy") more than "Vui lòng" (83), "Đã xảy ra lỗi. Hãy thử lại sau", "Không thể + verb", "Đang tải xuống…". No "quý khách".

---

## B. Vietnamese orthography standards

### B1. Quyết định 1989/QĐ-BGDĐT (25/5/2018): Spelling rules for general-education curricula and textbooks [P via hoatieu.vn copy of the text]
URL: https://hoatieu.vn/phap-luat/quyet-dinh-1989-qd-bgddt-2018-quy-dinh-chinh-ta-chuong-trinh-sach-giao-khoa-giao-duc-pho-thong-214530
- Scope: textbooks and school materials only. **Not binding on commercial software**, but it is the most recent official orthography ruling.
- **Điều 8, tone marks:** the mark goes on the main vowel. Its own examples are "hoà nhạc, quý hoá, thuỷ thủ, mạnh khoẻ" (new style). For ia/ua/ưa the mark goes on the first letter (bìa, lụa, lửa). For iê/yê/uô/ươ it goes on the second letter (biển, thuyền, được).
- **Điều 9, i/y:** write "i" directly after an initial consonant (hi vọng, kỉ niệm, lí luận, mĩ thuật, bác sĩ, tỉ lệ). Personal and place names keep their own spelling (Nguyễn Vỹ). In practice most media and software still write "lý, kỹ, mỹ, tỷ". Tỷ lệ/tỉ lệ is a live example of the conflict.
- **Điều 10, dates:** without "tháng/năm" use hyphens (20-11-2017), or slashes (20/11/2017), consistently within one document. Ranges: "15/10/2017 - 20/11/2017".
- **Điều 11, numbers:** decimal comma (3,8). **Digit groups separated by a space** (3 809 008). This conflicts with software practice, where the period is used.
- **Điều 5:** keep Latin-script foreign names as written (Paris). Non-Latin names follow English spelling (Tokyo). Keep acronyms (UNESCO, WB).
- **Điều 6–7:** use a Vietnamese term when a clear one exists. Keep international technical terms in their original form rather than phonetic transliteration.
- **Điều 4:** capitalize every syllable of Vietnamese proper names.
- I could not open the official text on vbpl.vn or moet.gov.vn (thuvienphapluat returned 403). The content was read from a hoatieu.vn copy, and the details should be checked against the official gazette.

### B2. Nghị định 30/2020/NĐ-CP, Phụ lục II, capitalization in administrative documents [S summaries]
URLs: https://luatvietnam.vn/hanh-chinh/cac-truong-hop-phai-viet-hoa-theo-nghi-dinh-30-570-24161-article.html ; https://luatvietnam.vn/hanh-chinh/viet-hoa-trong-van-ban-570-25574-article.html ; https://thuviennhadat.vn/phap-luat/sau-dau-hai-cham-viet-hoa-hay-viet-thuong-554499.html
- Capitalize the first syllable of a full sentence: after . ? ! and at the start of a new line.
- It does not require a capital after a colon, so lowercase is acceptable.
- Personal names: every syllable (Nguyễn Văn A).
- Places: capitalize the proper part ("thành phố Thái Nguyên", "tỉnh Nam Định"). A generic word followed by a number or a person's name is also capitalized ("Quận 1", "Phường Điện Biên Phủ"). Special cases: "Thủ đô Hà Nội", "Thành phố Hồ Chí Minh". Terrain word plus proper noun: "chợ Bến Thành".
- Organizations: the type word and the field word ("Bộ Tài nguyên và Môi trường"). Foreign abbreviations in capitals (WTO).
- Legal document titles: the type word plus the first syllable of the name ("Bộ luật Hình sự", "Luật Tổ chức Quốc hội"). By the same rule: Luật Đất đai, Luật Nhà ở, Luật Kinh doanh bất động sản.
- Citing articles: "Điều 103". Clauses and points are no longer capitalized.
- Months and days: "tháng Năm". Holidays: "ngày Quốc khánh 2-9".
- Added capitalized special nouns: "Nhân dân", "Nhà nước".
- Relevant to a real-estate UI: address display ("Phường 7, Quận 3, Thành phố Hồ Chí Minh" vs "phường Bến Nghé"), legal-document names, and government body names (Sở Tài nguyên và Môi trường).

---

## C. Vietnamese in-house and community UX writing practice

Public, primary in-house Vietnamese UI-writing guides are scarce. What was found:

### C1. MoMo developer Mini App design guideline [P, but not readable]
URL: https://developers.momo.vn/v3/docs/app-center/design-guideline/general-ux-principles/
- Search snippets say Mini App copy should be simple, consistent and universal, and they point to a separate "UX Writing Guidelines" page.
- **Could not read it**: HTTP 403 for both the automated fetch and the built-in browser. Unverified beyond the snippet.

### C2. MoMo public help center (observed) [C]
URL: https://www.momo.vn/hoi-dap
- Addresses the user as "bạn", with soft particles ("Bạn yên tâm nhé"). Refers to itself by brand name ("MoMo luôn sẵn sàng...") or "chúng tôi".
- FAQ titles are in the user's first person ("Tôi muốn khóa tài khoản MoMo").
- Uses exclamation marks, including one with a space before "!" (an anti-pattern).
- Mixed tone marks ("hủy" and "huỷ" on the same page).

### C3. Cake by VPBank FAQ (observed) [C]
URL: https://cake.vn/cau-hoi-thuong-gap
- "bạn" throughout. The brand calls itself "mình" ("Chào bạn, mình là Cake by VPBank"). No "Quý khách".
- Also hype filler: "bạn chỉ cần phải tải ứng dụng".

### C4. Vietcombank FAQ (observed) [C]
- No second-person pronoun, only impersonal imperatives: "Vui lòng nhập tối thiểu 3 ký tự để thực hiện tìm kiếm". Self-reference "chúng tôi".
- The common belief that traditional banks say "Quý khách" in apps and SMS was **not verified** in this pass.

### C5. Great UX Writing, by Thùy Dương (Vietnamese UX writing newsletter, podcast and course) [S, community]
- "9 mẹo cải thiện nội dung UX" (Oct 25, 2022): https://greatuxwriting.substack.com/p/9-meo-cai-thien-noi-dung-ux
  - Pick labels with data: Google Trends showed "mua hàng" beating "đặt mua".
  - One term per function across flows.
  - Use the user's vocabulary, e.g. "thẻ" vs "tab" for Chrome users.
  - Avoid slang: "Tài khoản của bồ" is bad.
  - "bạn" sets a friendly, equal relationship. Avoid over-intimate address ("Bé yêu ơi!").
  - Switch to "tôi" when the user confirms something ("Tôi đồng ý điều khoản..."). Record the pronoun standard in the style guide.
  - Errors should sound human. The author prefers "Chúng tôi không thể thực hiện giao dịch. Bạn vui lòng thử lại." over "Giao dịch thất bại. Vui lòng thử lại." Note it still uses "thực hiện".
  - Grade-8 reading level, about 11 words per sentence, 1–3 sentences per paragraph.
  - Lead with the benefit and end with the action.
- "Một sai lầm phổ biến của UX Writer mới vào nghề" (Nov 2, 2024): https://greatuxwriting.substack.com/p/mot-sai-lam-pho-bien-cua-ux-writer
  - Familiar words beat clever ones: "Xem thêm" over "Xem kỹ hơn"; "Mật khẩu" over "Mật mã".
  - Save creativity for promos, re-engagement and celebrations, not instructions or errors.
- "Một vài nguyên tắc viết đơn giản..." (Nov 6, 2024): https://greatuxwriting.substack.com/p/cach-viet-ngan-gon-de-hieu
  - Under 15 words per sentence. Avoid jargon, slang and dialect. No Vietnamese readability tool exists, so edit by hand.
- "Cấu trúc và cách viết Bộ Quy chuẩn nội dung" (Nov 15, 2022): https://greatuxwriting.substack.com/p/cau-truc-va-cach-viet-bo-quy-chuan
  - Style-guide skeleton: principles / inclusive language / voice & tone / grammar (address, capitalization, punctuation, numbers, currency, units) / word list.
  - Cites ND 30/2020 for capitalization. Exact brand spelling ("LinkedIn").
  - "v.v." over "vân vân" or "v.v…".
  - Lists competing formats it leaves open: "05/05" vs "5Th5"; "5 giờ" vs "5h"; "90.000đ" vs "90.000 VNĐ" vs "90K".
  - No playful humor when the user is frustrated.

### C6. Others checked, nothing citable found
- ZaloPay, Zalo/VNG, Grab VN, Be, Tiki, Shopee VN, Techcombank, Timo, MB Bank, FPT, Base.vn, Got It, Teko: no public UI writing guidelines or talks found. There are LinkedIn profiles and job posts showing in-house UX writers at Zalo, Cake, PayME and ABBank, but no published rules.
- Viblo, ITviec and TopDev: no substantive Vietnamese microcopy articles surfaced.
- Vendor blogs (gtelocalize, 1stopasia, translatedesk, nguyenlnp.com checklist) give secondary claims:
  - "bạn" is the default; "quý khách" is for formal contexts. Many UI strings need no pronoun.
  - Never mix pronoun registers.
  - Vietnamese text expands about 15–25% over English (unverified figure).
- VideoLAN Vietnamese style page: blocked by bot protection. Mozilla's vi style guide is flagged as outdated (Bugzilla 1426808).

---

## D. Anti-patterns: translated or non-writer Vietnamese UI copy

(Source in brackets. Where marked "synthesis", the point is my inference from the corpus or sources, not a published rule.)

1. **Noun-heavy "thất bại/thành công" status lines.**
   - "Lưu hình ảnh thất bại", "Tải về không thành công". Use "Không lưu được hình ảnh" or "Không tải được". [MS §2.1.3–2.1.4]
2. **Literal "Failed to/Unable to/Could not" variety.** Collapse to one pattern ("Không ... được" or "Không thể ..."). [MS §5.5.2]
3. **Gratuitous "được/bị" passive.**
   - "Mục này sẽ bị xóa" → "Mục này sẽ bị xóa vĩnh viễn" only if "bị" carries the negative meaning. Otherwise use active voice ("Bạn sẽ xóa vĩnh viễn mục này").
   - "Tài liệu đã được lưu" → "Đã lưu tài liệu". MS rewrites "Bởi vì mọi kết nối được hình thành..." without "được". [MS §4.1.7; synthesis]
4. **"Thực hiện / tiến hành" as empty verbs.**
   - "Chỉ rõ thao tác cho máy chủ" replaces "Xác định hành động mà máy chủ sẽ thực hiện". [MS]
   - Vietcombank's "để thực hiện tìm kiếm" → "để tìm". [synthesis]
5. **"Việc/sự" nominalizing a gerund.** "Việc đọc..." → "Đọc..." [MS §4.1.17]
6. **Overuse of "của".** Add it only for clarity ("Tuổi tối đa của bộ đệm"). Drop "của bạn" where ownership is obvious; Proton says omit possessives. [MS §4.1.3; Proton]
7. **Archaic, formal or long forms.** "hủy bỏ" → "hủy"; "nhập vào" → "nhập"; "theo các bước sau đây" → "theo cách sau"; "giấu" → "ẩn". [MS]
8. **English compound order and hyphens.** "Dễ-sử-dụng"-style hyphenation and calques are wrong. Reverse the order ("Tài khoản Internet"). [MS §4.1.6, dashes]
9. **Title Case.** "Chọn Tất Cả", "Máy Chủ Tự Động" are wrong; write "Chọn tất cả". [MS §4.1.5; Proton]
10. **Em dash as an English rhythm device.** Avoid it; use a comma or period. [Proton] MS allows it only for interruptions. Apple uses it in 41 of 169k strings. [C]
11. **Exclamation marks.**
   - Proton replaces them with periods. Apple uses them in 0.07% of strings. [Proton; C]
   - MoMo uses them heavily, including with a space before "!", which is wrong. [C2; MS spacing rule]
12. **Comma before "và/hoặc"** (Oxford comma calque). [MS; Unbabel]
13. **Space before punctuation; "..." instead of "…"; straight quotes.** [MS §4.1.16; Apple corpus]
14. **Gendered or kinship pronouns for generic users** ("anh ấy", "cô ấy", "anh/chị" in generic copy). [MS §3.1]
15. **Over-intimate or slang address** ("Bé yêu ơi", "bồ"). [Great UX Writing]
16. **Mixing pronoun registers** (bạn / quý khách / anh chị / mình in one product). [Great UX Writing; vendor guides]
17. **Clever wording in functional UI** ("Xem kỹ hơn", "Mật mã"). [Great UX Writing]
18. **Hype fillers "ngay", "chỉ cần", "chỉ với 1 chạm".** No source bans these outright. MS itself uses "Dùng ngay..." and "chỉ cần xem..." in samples. Cake's "chỉ cần phải" is redundant. Treat as a judgment call: keep "ngay" only when the action really is instant. [synthesis, low evidence]
19. **Literal "Please" everywhere.** MS prefers dropping it or using "Hãy". Chrome favours "Hãy thử lại" over "Vui lòng" about 2.5:1. Keep "Vui lòng" for real requests to the user. [MS §4.1.17; C]
20. **Unnecessary tense markers** "đã/đang/sẽ". Use them only for emphasis. Exception: status labels that need "Đang ..." or "Đã ...". [MS §4.1.17; Proton]
21. **Wrong negation** "không" vs "chưa". For a pending state use "Chưa xác minh", not "Không xác minh". [MS §4.1.17]

---

## E. Points of disagreement

| Topic | Position A | Position B |
|---|---|---|
| Tone-mark placement | Old style "hòa, hủy, xóa, khóa, tùy": Microsoft guide and products, Apple macOS 26 (100%), Microsoft's normative dictionaries | New style "hoà, huỷ, xoá, khoá, tuỳ": QĐ 1989/2018 Điều 8 examples; Google Chrome mostly (~2:1, still mixed) |
| i vs y | QĐ 1989: "i" after a consonant (kỉ, lí, mĩ, tỉ) | Market and software: "kỹ, lý, mỹ, tỷ" (MS dictionary, banks, media) [U: not counted] |
| Digit grouping | Period: MS, Proton, Unbabel, all software | Space: QĐ 1989 Điều 11 (textbooks) |
| Exclamation | Avoid: Proton; Apple practice | MS sample allows "Vui lòng thử lại sau!"; MoMo uses it freely |
| Em dash | Avoid: Proton | Allowed for interruptions (MS), spaced (Unbabel) or unspaced (MS examples) |
| Quote placement | Period outside the closing quote: MS, Proton | Unbabel silent; Apple corpus puts the period after ” |
| Address | "bạn": MS, Apple, Chrome, MoMo, Cake, Great UX Writing | No pronoun: Proton, Vietcombank. "quý khách" for formal: vendor blogs only |
| "Please" | "Vui lòng" (MS polite form; Apple) | "Hãy" or no softener (Chrome; MS "modern" Xin chờ) |
| Button periods / capital after colon | No period on buttons, lowercase after a colon (Proton, ND 30) | MS: a list after a colon is lowercase if it continues the sentence, capitalized if on new lines |
| Title case | Never (MS §4.1.5, Proton) | MS §4.1.10 "accepts" it (internal contradiction); Apple keeps a 2nd-word capital for command names ("Không Lưu") |
