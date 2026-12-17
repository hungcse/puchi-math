# Prompt tái sử dụng — Thi thử lớp 6 Trần Đại Nghĩa

## Prompt 1: Khởi tạo mới từ PDF

```
Tôi muốn xây dựng trang web ôn thi tuyển sinh lớp 6 Trường THCS & THPT Trần Đại Nghĩa (TP.HCM)
dưới dạng một file HTML đơn, hoàn chỉnh, không cần server.
Tôi đính kèm các file PDF đề thi và đáp án năm [LIỆT KÊ NĂM].

=== TÍNH NĂNG ===
- Trang start: chọn số câu (10/15/20/30/40), thời gian (15–60 phút), lọc chủ đề và năm
- Đồng hồ đếm ngược, thanh tiến trình, xáo trộn câu ngẫu nhiên
- Reading: passage hiển thị trong khung viền teal TRƯỚC các câu hỏi tương ứng
- Grammar/Vocabulary (không có passage) phải hoàn toàn tách biệt khỏi khung bài đọc
- Writing: ô nhập text, đếm từ, giới hạn 15 từ, gợi ý câu mẫu
- Sau nộp: vòng tròn điểm animation, thống kê, xem lại màu xanh/đỏ + giải thích tiếng Việt
- Lịch sử localStorage, tối đa 50 lần, có nút xóa

=== QUY TRÌNH XỬ LÝ PDF ===
1. Đọc file đáp án TRƯỚC khi viết câu hỏi
2. Đọc đề trắc nghiệm: lấy đủ 20 câu, không bỏ sót
3. Chuyển toán tự luận thành MCQ 4 đáp án số
4. Với câu "Đọc đoạn văn sau" hoặc "Read the following...":
   → tạo entry trong PASSAGES + các câu hỏi với passageId
   → ĐÂY LÀ BƯỚC HAY BỊ BỎ SÓT NHẤT
5. Câu có hình vẽ → SVG inline (pre-render Python loop trước, không nhúng f-string)
6. Thêm giải thích tiếng Việt cho mỗi câu
7. Validate: node --check, passageId consistency, comma separators
8. Kiểm tra không có \} hoặc {{id: trong file

=== CẤU TRÚC QB ===
MCQ:     { id, year, topic, text, opts:[4], ans, expl }
Passage: { id, year, topic, passageId, text, opts:[4], ans, expl }
Writing: { id, year, topic, type:'writing', instruction, cue, example, models:[], expl }
topic: 'science' | 'math' | 'english' | 'viet'
```

---

## Prompt 2: Cập nhật — thêm năm thi mới

```
File HTML hiện tại có đề các năm [CÁC NĂM CŨ].
Tôi đính kèm đề thi và đáp án năm [NĂM MỚI].

Hãy:
1. Đọc đáp án trước
2. Lấy đủ 20 câu trắc nghiệm, không bỏ sót
3. Quét toàn bộ để tìm câu có đoạn văn kèm:
   - "Đọc đoạn văn sau" + câu hỏi TV → tạo passage
   - "Read the following..." → tạo passage tiếng Anh
   - Q9 và Q10 cùng một passage → cả 2 dùng cùng passageId
4. Chuyển toán tự luận thành MCQ
5. Câu có hình → SVG inline (evaluate Python loop trước)
6. Thêm Writing với type:'writing'
7. Validate đầy đủ: node --check, passageId, comma, double-brace, \}
8. Xuất file mới (tăng version)
```

---

## Prompt 3: Kiểm tra & sửa toàn diện

```
Kiểm tra toàn diện file HTML và sửa TẤT CẢ lỗi. Báo cáo trước, sửa sau.

Checklist:
1. JS SYNTAX         → node --check trên <script> tag
2. PASSAGE MAP       → tất cả passageId phải có key trong PASSAGES
3. COMMA SEPARATOR   → không entry QB nào kết thúc '} mà không có phẩy
4. PYTHON CODE       → không f-string comprehension nào bị nhúng nguyên vào JS
5. BAD ESCAPES       → không có \} hoặc {{id: trong QB entries
6. READING ISOLATION → câu không có passageId phải tách hoàn toàn khỏi khung bài đọc
7. MISSING PASSAGES  → câu "Đọc đoạn văn sau" hay "Read the following" phải có passageId
8. MISSING IMAGES    → câu đề gốc có hình mà chưa có SVG → bổ sung
9. MISSING QUESTIONS → so sánh với đề gốc từng năm, liệt kê câu còn thiếu
10. CORRECT CONTENT  → câu hỏi Reading phải đúng với passage tương ứng
```

---

## Prompt 4: Sửa lỗi JS cụ thể

```
File HTML báo lỗi [TÊN LỖI]. Hãy:

1. Trích xuất script tag, chạy: node --check /tmp/check.js
2. Xác định dòng và nguyên nhân chính xác
3. Kiểm tra các pattern sau bằng Python regex:

# Thiếu phẩy giữa entries
re.findall(r"'\}\n  \{id:", content)
→ fix: content.replace("'}\n  {id:", "'},\n  {id:")

# Python comprehension nhúng nguyên vào file
re.findall(r"'\.join\(\[", content)
→ fix: pre-evaluate Python, ghi kết quả string vào file

# Backslash trước brace: \'} hoặc \}
re.findall(r"\\'\\\\?\}", content)
→ fix: re.sub(r"\.'\\\}", ".'}", content)

# Double brace: {{id:
re.findall(r"\{\{id:", content)
→ fix: remove extra { at position

4. Sửa tất cả, validate lại, xuất file
```

---

## Lỗi nhanh — bảng tra cứu

| Triệu chứng | Nguyên nhân | Fix 1 dòng |
|-------------|-------------|------------|
| `Unexpected string` | Thiếu `,` | `.replace("'}\n  {id:", "'},\n  {id:")` |
| `Unexpected string` | Python code trong file | Pre-evaluate loop |
| `Unexpected string` | `\}` trong JS string | `re.sub(r"\.'\\\}", ".'}", c)` |
| `Unexpected string` | `{{id:` double brace | `c[:idx] + c[idx+1:]` |
| `Illegal return` | Function header bị xóa | Khôi phục `function name(...){` |
| Grammar trong passage | Standalone không tách | `cont.appendChild(card)` trực tiếp |
| Câu thiếu đoạn văn | passageId không gán | Thêm PASSAGES entry + `passageId` vào QB |

---

## Danh sách passages (v3 — 12 passages)

| Key | Năm | Nội dung |
|-----|-----|---------|
| `p2022_email` | 2022 | Email từ London (Ngoc Mai) |
| `p2022_cayroi` | 2022 | "Cây rơm" (Phạm Đức) — câu kết nối từ |
| `p2022_mongol` | 2022 | Kublai Khan xâm lược Đại Việt |
| `p2023_recycling` | 2023 | Recycling around the World |
| `p2023_chuquangtiem` | 2023 | "Bàn về đọc sách" (Chu Quang Tiềm) |
| `p2024_moon` | 2024 | Moon folktales (TakeAway English 3) |
| `p2024_ngamsao` | 2024 | "Ngắm sao" (Nguyễn Phong Việt) |
| `p2024_quanh` | 2024 | Câu văn từ "quánh" (Lữ Mai) |
| `p2025_bookfest` | 2025 | Book Festival letter |
| `p2025_longleat` | 2025 | Longleat Safari Park (fill-in-blank) |
| `p2025_thanglong` | 2025 | Thăng Long – Hà Nội (Q9 + Q10) |
| `p2025_hong` | 2025 | "Quả Trung thu" — Hồng (Băng Sơn) |

## Thống kê (v3 — 127 câu)

| Năm | Sci | Math | EN | TV | Tổng |
|-----|-----|------|----|----|------|
| 2022 | 11 | 5 | 10 | 6 | 32 |
| 2023 | 11 | 5 | 10 | 3 | 29 |
| 2024 | 15 | 4 | 10 | 4 | 33 |
| 2025 | 13 | 5 | 12 | 3 | 33 |
