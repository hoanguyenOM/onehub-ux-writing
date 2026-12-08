# OneHub UX writing skill

## Dành cho PO: cài skill

1. Tải bản mới nhất: [dist/onehub-ux-writing.zip](dist/onehub-ux-writing.zip) (bấm vào file, rồi bấm nút tải xuống).
2. Trên claude.ai, vào Settings, mục Skills, tải file zip lên và bật skill **onehub-ux-writing**. Nếu đã cài bản cũ, xoá bản cũ trước.
3. Dùng: nhờ Claude viết chữ cho một màn (nói rõ portal), hoặc dán chữ có sẵn và gõ “rà chữ”.

Khi skill được cập nhật, tải lại file zip ở link trên và cài lại. Lịch sử thay đổi xem ở mục Commits.

Skill giúp chữ trên giao diện OneHub (Agent Portal, Customer Portal, Operations Portal, Developer Portal) đọc tự nhiên bằng tiếng Việt, dùng một bộ thuật ngữ thống nhất và luôn có disclaimer ở chỗ cần.

## Thư mục

| Đường dẫn | Nội dung |
|---|---|
| `onehub-ux-writing/` | Skill gửi cho PO: `SKILL.md` và `references/` |
| `tools/` | Công cụ kiểm chữ (`check_copy.py`), đồng bộ glossary (`sync_glossary.py`), kiểm câu ví dụ (`check_examples.py`) và test |
| `evals/` | 30 ca eval, script chạy và chấm, kết quả |
| `glossary/` | Bản chụp glossary dùng để đối chiếu |
| `research/` | Ghi chú nghiên cứu, có nguồn |
| `dist/README-block.md` | Khối quy tắc để dán vào README của design system (dùng sau) |
| `DESIGN.md`, `PLAN.md`, `progress.md` | Thiết kế, kế hoạch, sổ ghi các quyết định |

## Cập nhật skill

1. Sửa file trong `onehub-ux-writing/`. Thuật ngữ sửa ở `references/terms-ui.md`; câu ví dụ thêm vào `references/examples.md`.
2. Chạy kiểm tra (Python 3.9 trở lên, không cần cài thêm gì):

   ```bash
   python3 -I -m unittest discover -s tools -p "test_*.py"
   python3 -I tools/check_examples.py
   python3 -I evals/run_mechanical.py
   ```

3. Đóng gói lại file zip, rồi commit và push để PO tải bản mới từ GitHub:

   ```bash
   zip -rq dist/onehub-ux-writing.zip onehub-ux-writing -x '.*' '*/.*'
   ```

4. Nếu sửa `references/core-rules.md` và đang dùng khối README cho design system, sinh lại khối đó:

   ```bash
   awk '/^## Nội dung \(UX writing\)/{f=1} f' onehub-ux-writing/references/core-rules.md | sed 's#`SKILL.md`#`ux-writing/SKILL.md`#; s#`references/#`ux-writing/references/#g' > dist/README-block.md
   ```

## Đối chiếu glossary

```bash
python3 -I tools/sync_glossary.py
```

Lệnh tải glossary, ghi lại `glossary/glossary-snapshot.csv` và liệt kê thuật ngữ mới chưa có trong `terms-ui.md`. Chủ sở hữu bảng quyết định có đưa vào hay không.

## Lưu ý

- `references/disclaimers.md` là bản nháp, chưa duyệt pháp chế.
- Các dòng “Cần chốt” trong `terms-ui.md` đang chờ chủ sở hữu thuật ngữ quyết định.
