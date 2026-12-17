---
name: tdn-lop6-exam-builder
description: |
  Xây dựng trang web ôn thi tuyển sinh lớp 6 Trường THCS & THPT Trần Đại Nghĩa (TP.HCM) dưới dạng một file HTML đơn, hoàn chỉnh, không cần server, từ các file PDF đề thi gốc.

  Dùng skill này khi người dùng:
  - Upload PDF đề thi/đáp án TDN và muốn tạo trang ôn tập HTML
  - Muốn thêm câu hỏi, sửa đáp án, bổ sung năm thi mới vào file hiện có
  - Báo lỗi JS (SyntaxError, Illegal return...) hoặc lỗi hiển thị trong file HTML thi thử
  - Muốn kiểm tra câu hỏi không khớp đoạn văn, thiếu hình ảnh, thiếu phần Reading/Writing
  - Muốn export skill/prompt để tái sử dụng workflow này
---

# TDN Lớp 6 Exam Builder

Skill hướng dẫn Claude xây dựng và bảo trì file HTML thi thử tuyển sinh lớp 6 Trần Đại Nghĩa.

---

## 1. Kiến trúc file HTML

```
tran_dai_nghia_exam_vN.html  (single file, ~1200 dòng)
│
├── <style>
│   ├── CSS variables: --teal (#0e7490), --border, --r (radius)
│   ├── .reading-group    ← viền teal, bọc passage + câu hỏi cùng nhóm
│   ├── .q-card-standalone ← câu độc lập, append TRỰC TIẾP vào container
│   └── .writing-group    ← viền tím, bọc phần Writing
│
├── 4 screens: #start-screen | #exam-screen | #result-screen | #history-screen
│
└── <script>
    ├── PASSAGES = { key: {label, text} }      ← 12 passages
    ├── QB = [ ...127 câu hỏi... ]
    ├── groupQuestions()   → [{type, passageId?, items}]
    ├── renderExam()       → sinh DOM câu hỏi
    ├── submitExam()       → chấm điểm + lưu localStorage
    └── reviewExam()       → màu xanh/đỏ + giải thích
```

---

## 2. Cấu trúc câu hỏi QB

```js
// MCQ thông thường
{ id:'s22_1', year:'2022', topic:'science',
  text:'...', opts:['A','B','C','D'], ans:0, expl:'...' }

// Câu thuộc Reading passage
{ id:'e24_r1', year:'2024', topic:'english',
  passageId:'p2024_moon',
  text:'...', opts:[...], ans:N, expl:'...' }

// Câu thuộc đoạn văn Tiếng Việt/Lịch sử
{ id:'v23_3', year:'2023', topic:'viet',
  passageId:'p2023_chuquangtiem',
  text:'Câu nào dưới đây có thể dùng làm câu mở đoạn?',
  opts:[...], ans:3, expl:'...' }

// Câu Writing
{ id:'w24_1', year:'2024', topic:'english', type:'writing',
  instruction:'Write NO MORE THAN 15 words.',
  cue:'Lucy / her friends / do / group work //',
  example:'Katie / teacher / English //  →  Katie\'s teacher...',
  models:['Lucy and her friends are doing group work...'],
  expl:'...' }
```

**Quy tắc ID**: `[s|m|e|v][YY]_[N]` — s=science, m=math, e=english, v=viet  
**Passage key**: `p[YYYY]_[slug]` — ví dụ `p2024_moon`, `p2022_cayroi`

---

## 3. Passages hiện có (12 passages)

| Key | Năm | Nội dung |
|-----|-----|---------|
| `p2022_email` | 2022 | Email từ London (Ngoc Mai → Minh Anh) |
| `p2022_cayroi` | 2022 | Đoạn trích "Cây rơm" (Phạm Đức) |
| `p2022_mongol` | 2022 | Kublai Khan xâm lược Đại Việt |
| `p2023_recycling` | 2023 | Recycling around the World |
| `p2023_chuquangtiem` | 2023 | Đoạn trích "Bàn về đọc sách" (Chu Quang Tiềm) |
| `p2024_moon` | 2024 | Moon folktales (TakeAway English 3) |
| `p2024_ngamsao` | 2024 | Đoạn trích "Ngắm sao" (Nguyễn Phong Việt) |
| `p2024_quanh` | 2024 | Câu văn có từ "quánh" (Lữ Mai) |
| `p2025_bookfest` | 2025 | Book Festival letter (Minh Chau → Ngoc Thanh) |
| `p2025_longleat` | 2025 | Longleat Safari Park (fill-in-blank) |
| `p2025_thanglong` | 2025 | Thăng Long – Hà Nội history (Q9–Q10) |
| `p2025_hong` | 2025 | Đoạn trích "Quả Trung thu" (Băng Sơn) |

---

## 4. Quy trình xử lý PDF đề thi

### Trích xuất
```python
import pdfminer.high_level
text = pdfminer.high_level.extract_text('path/to/file.pdf')
```

### Nhận diện loại file

| Pattern tên | Nội dung |
|------------|---------|
| `tn-de-trac-nghiem_*` / `de-trac-nghiem-ma-de-*` | 20 câu trắc nghiệm |
| `*-dap-an-*` / `tn-dap-an-*` | Đáp án |
| `thtd-de-tu-luan-toan_*` / `*-de-tu-luan-toan-*` | Toán tự luận |
| `ta-de-tu-luan-tieng-anh_*` / `*-de-tu-luan-tieng-anh-*` | Tiếng Anh |
| `dhlv-de-*` | Đọc hiểu & Làm văn |

### Quy trình xử lý

1. **Đọc đáp án TRƯỚC** khi viết câu hỏi
2. **Trắc nghiệm** → MCQ trực tiếp với 4 options A/B/C/D
3. **Toán tự luận** → MCQ với 4 đáp án số, đúng từ file đáp án
4. **Reading passage** → thêm vào PASSAGES + các câu hỏi con với `passageId`
5. **Đoạn văn TV/LS** → thêm vào PASSAGES + câu hỏi với `passageId` (xem Mục 5)
6. **Writing** → `type:'writing'` với `cue` và `models` từ đề gốc
7. **Câu có hình vẽ** → SVG inline (xem Mục 6)

---

## 5. ⚠️ QUAN TRỌNG: Câu hỏi có đoạn văn kèm theo

**Tất cả các dạng câu hỏi sau ĐỀU cần passage:**

- `"Đọc đoạn văn sau..."` + câu hỏi Tiếng Việt → thêm passage `p[YYYY]_[slug]`
- `"Read the following passage/letter/text..."` → thêm passage
- `"Use the data in the Calorie Table..."` → thêm bảng dữ liệu vào text
- `"The bar chart below gives information..."` → thêm SVG biểu đồ vào text
- Câu hỏi Q9 và Q10 cùng đề cập 1 passage → **cả 2 câu** phải có cùng `passageId`

**Dấu hiệu nhận biết trong PDF text:**
```
"Đọc đoạn văn sau."  → đoạn trích + câu hỏi = 1 entry QB với passageId
"I'd recommend..."   → đoạn mô tả địa danh → câu hỏi standalone (không cần passage)
"The bar chart..."   → SVG inline trong text field, không cần passage riêng
```

**Kiểm tra sau khi thêm đề mới:**
```python
# Quét toàn bộ đề PDF tìm câu có đoạn văn kèm
import re
questions = re.findall(r'Question (\d+)[.\s]+(.*?)(?=Question \d+|--- HẾT)', text, re.DOTALL)
for num, body in questions:
    if any(kw in body for kw in ['Đọc đoạn', 'Read the following', 'following passage',
                                  'following letter', 'following text', 'following email']):
        print(f"Q{num} CẦN PASSAGE: {body[:80]}")
```

---

## 6. Câu hỏi cần hình ảnh — SVG inline

Khi PDF gốc có hình, nhúng SVG trực tiếp vào trường `text`:

```js
text: 'Câu hỏi...<br><svg width="200" height="120" viewBox="0 0 200 120" ' +
      'style="display:block;margin:8px 0;background:#fafafa;border-radius:6px;border:1px solid #ddd">' +
      '<rect x="10" y="10" width="80" height="60" fill="#fff9c4" stroke="#f9a825" stroke-width="1.5"/>' +
      '<text x="50" y="44" text-anchor="middle" font-size="11" fill="#e65100">Label</text>' +
      '</svg>',
```

### ⚠️ Quy tắc bắt buộc

| Quy tắc | Lý do |
|---------|-------|
| Dùng `"` cho SVG attributes | Không cần escape trong JS single-quoted string |
| **KHÔNG** nhúng Python f-string comprehension | `''.join([...for...])` bị ghi nguyên vào file |
| Pre-render Python loop **trước** khi ghi | Evaluate → chuỗi kết quả → ghi vào file |
| **KHÔNG** dùng `<!-- -->` comment trong SVG string | Có thể gây parse error |
| Mỗi entry QB **phải có `,`** sau `}` | Trừ entry cuối cùng |
| **KHÔNG** dùng `\}` trong JS string | `\}` không phải escape hợp lệ trong JS → lỗi syntax |

### SVG hay dùng

| Loại câu hỏi | SVG gợi ý |
|-------------|----------|
| Bảng calorie / số liệu | `<table>` HTML inline |
| Biểu đồ cột dân số | `<rect>` height tỷ lệ + `<text>` nhãn |
| Lưới ô vuông (area) | `<rect>` pre-rendered (Python loop trước) |
| Mạch điện bóng đèn | `<line>` + `<circle>` + `<rect>` |
| Bậc tam cấp / hình học | `<rect>` xếp bậc thang |
| Sơ đồ đường A→C→D | `<line>` + `<marker>` mũi tên + `<circle>` |
| Quả cầu / latitude lines | `<circle>` + `<ellipse>` |
| 4 đồng hồ | `<circle>` + 2 `<line>` kim |
| Food web | `<rect>` node + `<line>` mũi tên |
| Bảng số theo mẫu 2023 | `<table>` HTML với header teal |

---

## 7. Render logic

```js
renderExam() {
  groups.forEach(g => {
    if (g.type === 'group') {
      // Reading/Passage group: wrapper + passage + cards
      const wrapper = document.createElement('div');
      wrapper.className = 'reading-group';
      // append passage block vào wrapper
      // append từng card vào wrapper
      cont.appendChild(wrapper);       // ← wrapper vào container
    } else {
      // Standalone: KHÔNG tạo wrapper
      card.className = 'q-card q-card-standalone';
      cont.appendChild(card);          // ← card TRỰC TIẾP vào container
    }
  });
}
```

**Lỗi thường gặp**: câu grammar hiển thị trong khung bài đọc → nguyên nhân standalone card bị bọc chung wrapper. Fix: standalone → `cont.appendChild(card)` trực tiếp.

---

## 8. Writing — chấm điểm tự động

```js
scoreWriting(q, answer)
// So sánh bigrams của answer với q.models[]
// → 1.0 nếu ≥75% match | 0.5 nếu 40–74% | 0.0 nếu <40% hoặc >15 từ
// Writing: 4 điểm/câu; MCQ: 2 điểm/câu
```

---

## 9. Checklist kiểm tra sau mỗi lần sửa

```python
import re, subprocess

with open('output.html') as f:
    content = f.read()

# 1. JS Syntax
script = content[content.find('<script>')+8:content.rfind('</script>')]
with open('/tmp/check.js', 'w') as f: f.write(script)
r = subprocess.run(['node','--check','/tmp/check.js'], capture_output=True, text=True)
print('JS:', '✓' if r.returncode==0 else r.stderr[:200])

# 2. passageId consistency
used = set(re.findall(r"passageId:'(p[^']+)'", content))
defined = set(re.findall(r"  (p[a-z0-9_]+): \{", content))
print('PassageId gaps:', used - defined or '✓ none')

# 3. Missing commas between entries
bad = re.findall(r"'\}\n  \{id:", content)
print('Missing commas:', len(bad) or '✓ none')

# 4. Python comprehensions leaking into file
leaks = re.findall(r"'\.join\(\[", content)
print('Python leaks:', len(leaks) or '✓ none')

# 5. Escaped backslash-brace \} in entries
bad_escape = re.findall(r"\\'\\\\?\}", content)
print('Bad \\} escapes:', len(bad_escape) or '✓ none')
```

### Lỗi JS thường gặp

| Lỗi | Nguyên nhân | Fix |
|-----|-------------|-----|
| `Unexpected string` | Thiếu `,` giữa entries | `content.replace("'}\n  {id:", "'},\n  {id:")` |
| `Unexpected string` | Python f-string comprehension nhúng nguyên | Pre-evaluate Python, ghi kết quả |
| `Unexpected string` | `\}` trong JS string | `re.sub(r"\.'\\\}", ".'}", content)` |
| `Unexpected string` | `{{id:` double brace | `content = content[:bad_idx] + content[bad_idx+1:]` |
| `Illegal return` | `str_replace` xóa mất function header | Khôi phục `function buildCard(...){` |
| Grammar trong passage | Standalone không tách wrapper | Standalone → `cont.appendChild(card)` trực tiếp |
| passageId không tìm thấy | Key không khớp | Sync key `PASSAGES` ↔ `passageId` trong QB |

---

## 10. Thống kê câu hỏi hiện tại (v3 — 127 câu)

| Năm | Science | Math | English | TV/LS | Tổng |
|-----|---------|------|---------|-------|------|
| 2022 | 11 | 5 | 10 | 6 | **32** |
| 2023 | 11 | 5 | 10 | 3 | **29** |
| 2024 | 15 | 4 | 10 | 4 | **33** |
| 2025 | 13 | 5 | 12 | 3 | **33** |
| **Tổng** | **50** | **19** | **42** | **16** | **127** |

English = Reading + Grammar + Writing (`type:'writing'`)  
TV/LS = Tiếng Việt + Lịch sử + Địa lý (topic:'viet')

