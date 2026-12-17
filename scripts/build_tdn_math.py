# -*- coding: utf-8 -*-
import argparse, json, subprocess, re, os, sys
from lessons_content import LESSONS

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_OUT = os.path.join(ROOT_DIR, "TDN", "tdn_luyen_toan_lop4_song_ngu.html")

TOPICS = [
    {
        "id": "c1",
        "num": 1,
        "icon": "🧩",
        "color": "#0e7490",
        "title_vi": "Suy luận Logic & Bảng loại trừ",
        "title_en": "Logical Reasoning & Elimination Tables",
        "desc_vi": "Kẻ bảng đánh dấu ✗ / ✓, tìm câu nói mâu thuẫn và xếp thứ tự.",
        "desc_en": "Elimination tables (✗ / ✓), contradicting clues, and ordering.",
        "lesson": LESSONS["c1"]
    },
    {
        "id": "c2",
        "num": 2,
        "icon": "🔢",
        "color": "#7c3aed",
        "title_vi": "Quy luật Dãy số & Dãy hình",
        "title_en": "Number & Shape Patterns",
        "desc_vi": "Nhìn khoảng cách giữa các số, đếm bước nhảy và đoán hình tiếp theo.",
        "desc_en": "Spot gaps between numbers, count jumps, and extend shape patterns.",
        "lesson": LESSONS["c2"]
    },
    {
        "id": "c3",
        "num": 3,
        "icon": "⚖️",
        "color": "#059669",
        "title_vi": "Sơ đồ đoạn thẳng & Tính ngược",
        "title_en": "Bar Models & Working Backwards",
        "desc_vi": "Vẽ sơ đồ Tổng – Hiệu, chia phần bằng nhau và đi ngược từ cuối về đầu.",
        "desc_en": "Sum–Difference bar models, equal parts, and working backwards.",
        "lesson": LESSONS["c3"]
    },
    {
        "id": "c4",
        "num": 4,
        "icon": "🚲",
        "color": "#d97706",
        "title_vi": "Trồng cây, Cưa gỗ & Chuyển động",
        "title_en": "Intervals, Cuts & Motion",
        "desc_vi": "Đếm khoảng cách trước khi đếm cây, đổi giờ – phút và tính quãng đường.",
        "desc_en": "Count gaps vs trees/cuts, convert hours–minutes, and find distance.",
        "lesson": LESSONS["c4"]
    },
    {
        "id": "c5",
        "num": 5,
        "icon": "📐",
        "color": "#dc2626",
        "title_vi": "Chu vi, Diện tích & Đếm hình",
        "title_en": "Perimeter, Area & Counting Shapes",
        "desc_vi": "Phân biệt đường viền với mặt bên trong, mẹo dời cạnh và đếm hình theo nhóm.",
        "desc_en": "Border vs inside area, edge-shifting trick, and systematic shape counting.",
        "lesson": LESSONS["c5"]
    },
    {
        "id": "c6",
        "num": 6,
        "icon": "🎯",
        "color": "#db2777",
        "title_vi": "Lập số & Bốc bi chắc chắn",
        "title_en": "Making Numbers & Worst-Case Picks",
        "desc_vi": "Vẽ ô trống lập số (nhớ số 0!) và nghĩ tình huống xui nhất để chắc chắn.",
        "desc_en": "Digit-box counting (watch out for 0!) and worst-case guarantees.",
        "lesson": LESSONS["c6"]
    }
]

# Carefully verified bilingual question bank across C1-C6 and Levels 1 (HK1 Lop 4), 2 (Van dung), 3 (TDN Past Papers)
QUESTIONS = [
    # ==================== C1: LOGIC ====================
    {
        "id": "c1_1", "topic": "c1", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Ba chiếc hộp màu Đỏ, Xanh, Vàng đựng 3 loại quả: Táo, Cam, Xoài (mỗi hộp 1 loại). Biết hộp Đỏ không đựng Táo; hộp Xanh không đựng Táo và không đựng Cam. Hỏi hộp Vàng đựng quả gì?",
        "text_en": "Three boxes (Red, Blue, Yellow) each hold one fruit: Apple, Orange, or Mango. Red does not hold Apple. Blue holds neither Apple nor Orange. What is in the Yellow box?",
        "opts_vi": ["Táo", "Cam", "Xoài", "Không xác định được"],
        "opts_en": ["Apple", "Orange", "Mango", "Cannot be determined"],
        "ans": 0,
        "hint_vi": "Hãy bắt đầu từ hộp có nhiều điều kiện loại trừ nhất: hộp Xanh không đựng Táo và Cam, vậy hộp Xanh đựng gì?",
        "hint_en": "Start with the most restricted box: Blue has neither Apple nor Orange, so what must Blue hold?",
        "expl_vi": "Hộp Xanh không đựng Táo và không đựng Cam nên hộp Xanh đựng Xoài. Còn Táo và Cam cho Đỏ và Vàng. Vì hộp Đỏ không đựng Táo nên hộp Đỏ đựng Cam. Vậy hộp Vàng đựng Táo.",
        "expl_en": "Blue holds neither Apple nor Orange, so Blue holds Mango. Red does not hold Apple, so Red holds Orange. Therefore, the Yellow box holds Apple."
    },
    {
        "id": "c1_2", "topic": "c1", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "An, Bình, Chi xếp hàng dọc. An đứng ngay trước Bình. Chi không đứng đầu hàng. Hỏi bạn nào đứng đầu hàng?",
        "text_en": "An, Binh, and Chi stand in a line. An stands right in front of Binh. Chi is not first in line. Who is first?",
        "opts_vi": ["An", "Bình", "Chi", "An hoặc Chi"],
        "opts_en": ["An", "Binh", "Chi", "An or Chi"],
        "ans": 0,
        "hint_vi": "Vẽ 3 vị trí: 1 - 2 - 3. Bình đứng sau An nên Bình có đứng đầu được không?",
        "hint_en": "Draw 3 slots: 1 - 2 - 3. Since Binh is behind An, can Binh be first?",
        "expl_vi": "Vì Bình đứng ngay sau An nên Bình không thể đứng đầu. Chi cũng không đứng đầu hàng. Vậy An chắc chắn đứng đầu hàng (thứ tự: An - Bình - Chi).",
        "expl_en": "Binh is behind An, so Binh cannot be first. Chi is not first either. Thus An must be first (order: An - Binh - Chi)."
    },
    {
        "id": "c1_3", "topic": "c1", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Nam cao hơn Minh. Hùng thấp hơn Minh. Hỏi trong 3 bạn, bạn nào cao nhất?",
        "text_en": "Nam is taller than Minh. Hung is shorter than Minh. Who is the tallest among the three?",
        "opts_vi": ["Nam", "Minh", "Hùng", "Bằng nhau"],
        "opts_en": ["Nam", "Minh", "Hung", "All equal"],
        "ans": 0,
        "hint_vi": "Sắp xếp từ thấp đến cao trên một đường thẳng: Hùng < Minh < ?",
        "hint_en": "Order them from shortest to tallest: Hung < Minh < ?",
        "expl_vi": "Hùng thấp hơn Minh, mà Minh lại thấp hơn Nam. Ta có thứ tự từ thấp đến cao: Hùng, Minh, Nam. Vậy Nam cao nhất.",
        "expl_en": "Hung < Minh and Minh < Nam. From shortest to tallest: Hung, Minh, Nam. So Nam is the tallest."
    },
    {
        "id": "c1_4", "topic": "c1", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Một hộp có 12 viên bi gồm bi xanh và bi đỏ. Biết số bi xanh nhiều hơn số bi đỏ là 4 viên. Hỏi có bao nhiêu viên bi xanh?",
        "text_en": "A box has 12 marbles, either blue or red. There are 4 more blue marbles than red marbles. How many blue marbles are there?",
        "opts_vi": ["4 viên", "6 viên", "8 viên", "10 viên"],
        "opts_en": ["4 marbles", "6 marbles", "8 marbles", "10 marbles"],
        "ans": 2,
        "hint_vi": "Đây là bài toán Tổng - Hiệu: Tổng = 12, Hiệu = 4. Bi xanh là số lớn.",
        "hint_en": "Use Sum-Difference: Sum = 12, Difference = 4. Blue is the larger number.",
        "expl_vi": "Số bi xanh = (12 + 4) chia 2 = 16 chia 2 = 8 viên. (Kiểm tra lại: bi đỏ = 8 - 4 = 4 viên, tổng 8 + 4 = 12 viên).",
        "expl_en": "Blue marbles = (12 + 4) ÷ 2 = 16 ÷ 2 = 8. (Check: red = 8 - 4 = 4, sum 8 + 4 = 12)."
    },
    {
        "id": "c1_5", "topic": "c1", "level": 2, "source": "Vận dụng",
        "text_vi": "Bốn bạn Hưng, Khôi, Lâm, Minh nói về người làm vỡ bình hoa:\n• Hưng: 'Khôi làm vỡ.'\n• Khôi: 'Lâm làm vỡ.'\n• Lâm: 'Khôi nói dối.'\n• Minh: 'Tớ không làm vỡ.'\nBiết chỉ có 1 bạn nói thật. Ai làm vỡ bình hoa?",
        "text_en": "Four friends talk about who broke a vase:\n• Hung: 'Khoi did it.'\n• Khoi: 'Lam did it.'\n• Lam: 'Khoi is lying.'\n• Minh: 'I didn't do it.'\nOnly 1 person tells the truth. Who broke the vase?",
        "opts_vi": ["Hưng", "Khôi", "Lâm", "Minh"],
        "opts_en": ["Hung", "Khoi", "Lam", "Minh"],
        "ans": 3,
        "hint_vi": "Tìm cặp câu nói mâu thuẫn trực tiếp với nhau (Khôi và Lâm). Trong 2 bạn đó chắc chắn có 1 người nói thật!",
        "hint_en": "Find two statements that directly contradict each other (Khoi and Lam). One of them MUST be telling the truth!",
        "expl_vi": "Khôi nói 'Lâm làm vỡ' và Lâm nói 'Khôi nói dối' là hai câu mâu thuẫn nhau, nên trong 2 bạn này có đúng 1 người nói thật. Vì cả nhóm chỉ có 1 người nói thật nên Hưng và Minh đều nói dối. Minh nói 'Tớ không làm vỡ' là dối, suy ra Minh là người làm vỡ bình hoa.",
        "expl_en": "Khoi and Lam contradict each other, so exactly 1 of them tells the truth. Since there is only 1 truth-teller overall, Hung and Minh must both lie. Minh's 'I didn't do it' is a lie, so Minh broke the vase."
    },
    {
        "id": "c1_6", "topic": "c1", "level": 2, "source": "Vận dụng",
        "text_vi": "Ba bạn Minh, Nam, Lan tham gia 3 câu lạc bộ khác nhau: Cờ vua, Mỹ thuật, Bơi lội. Minh: 'Tớ học Bơi lội.' Nam: 'Minh không học Bơi lội.' Lan: 'Tớ không học Bơi lội.' Biết chỉ có ĐÚNG 1 bạn nói thật. Ai học Bơi lội?",
        "text_en": "Minh, Nam, and Lan each join one club: Chess, Art, or Swimming. Minh: 'I am in Swimming.' Nam: 'Minh is not in Swimming.' Lan: 'I am not in Swimming.' Only ONE statement is true. Who is in Swimming?",
        "opts_vi": ["Minh", "Nam", "Lan", "Không xác định"],
        "opts_en": ["Minh", "Nam", "Lan", "Cannot tell"],
        "ans": 2,
        "hint_vi": "Minh và Nam nói trái ngược nhau. Vậy câu của Lan là đúng hay sai?",
        "hint_en": "Minh and Nam contradict each other. So is Lan's statement true or false?",
        "expl_vi": "Nhận định của Minh và Nam mâu thuẫn nhau nên có 1 đúng, 1 sai. Vì chỉ có 1 câu đúng nên câu của Lan ('Tớ không học Bơi lội') chắc chắn sai. Suy ra Lan học Bơi lội.",
        "expl_en": "Minh and Nam contradict each other, so 1 of them is true and 1 is false. Thus Lan's statement ('I am not in Swimming') must be false, meaning Lan is in Swimming."
    },
    {
        "id": "c1_7", "topic": "c1", "level": 2, "source": "Vận dụng",
        "text_vi": "Trong cuộc thi chạy có 4 bạn A, B, C, D (không đồng hạng). Biết: B về sau A; C về ngay trước D; A không về nhất. Hỏi bạn nào KHÔNG THỂ về nhất?",
        "text_en": "In a race with 4 runners A, B, C, D (no ties): B finishes after A; C finishes right before D; A is not first. Who CANNOT finish first?",
        "opts_vi": ["Chỉ mình A", "A, B và D", "Chỉ B và D", "Chỉ C"],
        "opts_en": ["Only A", "A, B, and D", "Only B and D", "Only C"],
        "ans": 1,
        "hint_vi": "Kiểm tra từng bạn: A không về nhất. B về sau A nên B có về nhất được không? D về ngay sau C nên D có về nhất được không?",
        "hint_en": "Check each runner: A is not first. B is behind A, so can B be first? D is right behind C, so can D be first?",
        "expl_vi": "A không về nhất. B về sau A nên B không thể về nhất. D về sau C nên D cũng không thể về nhất. Vậy A, B, D đều không thể về nhất (chỉ có C có thể về nhất trong cả 2 trường hợp B-A-C-D và C-D-A-B).",
        "expl_en": "A is not 1st. B is after A, so B cannot be 1st. D is after C, so D cannot be 1st. Thus A, B, and D cannot finish first (only C can, e.g., C-D-A-B)."
    },
    {
        "id": "c1_8", "topic": "c1", "level": 3, "source": "Đề TDN 2023",
        "text_vi": "An về đích ngay sau Bình và xếp thứ 15. Bình xếp thứ 4 tính từ dưới lên. Hỏi có tất cả bao nhiêu vận động viên tham gia cuộc đua?",
        "text_en": "An finished right behind Binh and ranked 15th. Binh ranked 4th from the bottom. How many runners participated in the race?",
        "opts_vi": ["16", "17", "18", "19"],
        "opts_en": ["16", "17", "18", "19"],
        "ans": 1,
        "hint_vi": "An về sau Bình và An xếp thứ 15, vậy Bình xếp thứ mấy từ trên xuống? Sau đó cộng thêm số người đứng sau Bình.",
        "hint_en": "An is right behind Binh and is 15th, so what is Binh's rank from the top? Then count how many are below Binh.",
        "expl_vi": "An về ngay sau Bình và An hạng 15, nên Bình hạng 14 (tính từ trên xuống). Bình hạng 4 từ dưới lên nghĩa là sau Bình còn 3 người nữa. Tổng số vận động viên = 14 + 3 = 17 người.",
        "expl_en": "An is right behind Binh and ranked 15th, so Binh is 14th from the top. Being 4th from the bottom means there are 3 runners behind Binh. Total = 14 + 3 = 17 runners."
    },
    {
        "id": "c1_9", "topic": "c1", "level": 3, "source": "Đề TDN 2025",
        "text_vi": "Giá 2 cây bút bi bằng giá 5 cây bút chì. Mai mua 3 cây bút bi và 10 cây bút chì hết 112.000 đồng. Hỏi giá 1 cây bút chì là bao nhiêu?",
        "text_en": "2 pens cost the same as 5 pencils. Mai buys 3 pens and 10 pencils for 112,000 VND. How much does 1 pencil cost?",
        "opts_vi": ["3.200 đồng", "4.800 đồng", "6.400 đồng", "8.000 đồng"],
        "opts_en": ["3,200 VND", "4,800 VND", "6,400 VND", "8,000 VND"],
        "ans": 2,
        "hint_vi": "Gấp đôi số lượng để bỏ số lẻ: 2 bút bi = 5 bút chì. Hãy đổi 10 bút chì thành bao nhiêu bút bi nhé!",
        "hint_en": "Convert 10 pencils into pens! Since 5 pencils = 2 pens, how many pens equal 10 pencils?",
        "expl_vi": "Vì 5 bút chì = 2 bút bi nên 10 bút chì = 4 bút bi. Mai mua 3 bút bi và 10 bút chì tức là tương đương 3 + 4 = 7 bút bi với giá 112.000 đồng. Giá 1 bút bi = 112.000 chia 7 = 16.000 đồng. Giá 2 bút bi = 32.000 đồng = 5 bút chì. Vậy 1 bút chì = 32.000 chia 5 = 6.400 đồng.",
        "expl_en": "5 pencils = 2 pens, so 10 pencils = 4 pens. 3 pens + 10 pencils = 7 pens = 112,000 VND. So 1 pen = 16,000 VND. 2 pens = 32,000 VND = 5 pencils, so 1 pencil = 32,000 ÷ 5 = 6,400 VND."
    },

    # ==================== C2: SEQUENCES ====================
    {
        "id": "c2_1", "topic": "c2", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Cho dãy số: 3, 7, 11, 15, 19, ... Số tiếp theo của dãy là số nào?",
        "text_en": "Given the sequence: 3, 7, 11, 15, 19, ... What is the next number?",
        "opts_vi": ["21", "22", "23", "24"],
        "opts_en": ["21", "22", "23", "24"],
        "ans": 2,
        "hint_vi": "Tìm hiệu giữa hai số đứng liền nhau: 7 - 3 = ?, 11 - 7 = ?",
        "hint_en": "Find the difference between consecutive numbers: 7 - 3 = ?, 11 - 7 = ?",
        "expl_vi": "Mỗi số đứng sau hơn số đứng trước 4 đơn vị (3 + 4 = 7, 7 + 4 = 11...). Số tiếp theo là 19 + 4 = 23.",
        "expl_en": "Each term increases by 4. The next number is 19 + 4 = 23."
    },
    {
        "id": "c2_2", "topic": "c2", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Cho dãy số: 2, 5, 10, 17, 26, ... Số tiếp theo là bao nhiêu?",
        "text_en": "Sequence: 2, 5, 10, 17, 26, ... What is the next number?",
        "opts_vi": ["35", "37", "39", "41"],
        "opts_en": ["35", "37", "39", "41"],
        "ans": 1,
        "hint_vi": "Viết hiệu giữa các số liên tiếp: 5 - 2 = 3; 10 - 5 = 5; 17 - 10 = 7...",
        "hint_en": "Write the differences: 5 - 2 = 3; 10 - 5 = 5; 17 - 10 = 7...",
        "expl_vi": "Hiệu liên tiếp là 3, 5, 7, 9 (tăng dần 2 đơn vị). Hiệu tiếp theo là 11. Vậy số tiếp theo = 26 + 11 = 37.",
        "expl_en": "Consecutive differences are 3, 5, 7, 9 (increasing by 2). The next difference is 11, so 26 + 11 = 37."
    },
    {
        "id": "c2_3", "topic": "c2", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Cho dãy số Fibonacci: 1, 1, 2, 3, 5, 8, 13, ... Số tiếp theo là số nào?",
        "text_en": "Given the Fibonacci sequence: 1, 1, 2, 3, 5, 8, 13, ... What is the next number?",
        "opts_vi": ["18", "20", "21", "24"],
        "opts_en": ["18", "20", "21", "24"],
        "ans": 2,
        "hint_vi": "Thử cộng hai số đứng liền trước nhau xem có ra số đứng sau không: 1 + 1 = 2; 1 + 2 = 3; 2 + 3 = 5...",
        "hint_en": "Try adding two consecutive numbers: 1 + 1 = 2; 1 + 2 = 3; 2 + 3 = 5...",
        "expl_vi": "Quy luật: mỗi số kể từ số thứ 3 bằng tổng hai số liền trước nó. Số tiếp theo = 8 + 13 = 21.",
        "expl_en": "Rule: each term from the 3rd onward is the sum of the two previous terms. Next = 8 + 13 = 21."
    },
    {
        "id": "c2_4", "topic": "c2", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Cho dãy số cách đều: 3, 7, 11, 15, ... Hỏi số hạng thứ 15 của dãy là bao nhiêu?",
        "text_en": "In the sequence 3, 7, 11, 15, ... what is the 15th term?",
        "opts_vi": ["55", "59", "63", "67"],
        "opts_en": ["55", "59", "63", "67"],
        "ans": 1,
        "hint_vi": "Từ số thứ 1 đến số thứ 15 cần cộng thêm bao nhiêu lần khoảng cách 4?",
        "hint_en": "From the 1st term to the 15th term, how many steps of 4 do you add?",
        "expl_vi": "Số hạng thứ 15 = Số đầu + (15 - 1) nhân 4 = 3 + 14 nhân 4 = 3 + 56 = 59.",
        "expl_en": "15th term = 3 + (15 - 1) × 4 = 3 + 56 = 59."
    },
    {
        "id": "c2_5", "topic": "c2", "level": 2, "source": "Vận dụng",
        "text_vi": "Người ta xếp que tăm thành các hình tam giác nối tiếp nhau: Hình 1 có 3 que (1 tam giác), Hình 2 có 5 que (2 tam giác), Hình 3 có 7 que (3 tam giác). Hỏi Hình 20 cần bao nhiêu que tăm?",
        "text_en": "Toothpicks form connected triangles: Figure 1 has 3 picks (1 triangle), Figure 2 has 5 picks (2 triangles), Figure 3 has 7 picks (3 triangles). How many toothpicks are needed for Figure 20?",
        "opts_vi": ["39", "40", "41", "43"],
        "opts_en": ["39", "40", "41", "43"],
        "ans": 2,
        "hint_vi": "Mỗi tam giác thêm vào chỉ cần thêm 2 que tăm. Hình 1 = 2×1 + 1; Hình 2 = 2×2 + 1...",
        "hint_en": "Each extra triangle adds 2 toothpicks. Fig 1 = 2×1 + 1; Fig 2 = 2×2 + 1...",
        "expl_vi": "Số que tăm ở Hình n là 2 nhân n + 1. Vậy Hình 20 cần: 2 nhân 20 + 1 = 41 que tăm.",
        "expl_en": "Toothpicks in Figure n = 2 × n + 1. For Figure 20: 2 × 20 + 1 = 41 toothpicks."
    },
    {
        "id": "c2_6", "topic": "c2", "level": 2, "source": "Vận dụng",
        "text_vi": "Tính tổng của 30 số chẵn đầu tiên kể từ 2: S = 2 + 4 + 6 + ... + 60.",
        "text_en": "Find the sum of the first 30 even numbers starting from 2: S = 2 + 4 + 6 + ... + 60.",
        "opts_vi": ["900", "930", "960", "1860"],
        "opts_en": ["900", "930", "960", "1860"],
        "ans": 1,
        "hint_vi": "Áp dụng công thức tính tổng dãy cách đều: (Số đầu + Số cuối) × Số số hạng : 2.",
        "hint_en": "Use the arithmetic sum formula: (First + Last) × Count ÷ 2.",
        "expl_vi": "Số đầu là 2, số cuối là 60, có 30 số hạng. Tổng = (2 + 60) nhân 30 chia 2 = 62 nhân 15 = 930.",
        "expl_en": "First = 2, Last = 60, Count = 30. Sum = (2 + 60) × 30 ÷ 2 = 62 × 15 = 930."
    },
    {
        "id": "c2_7", "topic": "c2", "level": 3, "source": "Đề TDN 2022",
        "text_vi": "Cho A = 1 + 3 + 5 + ... + 2021 + 2023 và B = 2 + 4 + 6 + ... + 2020 + 2022. Tính A - B.",
        "text_en": "Let A = 1 + 3 + 5 + ... + 2021 + 2023 and B = 2 + 4 + 6 + ... + 2020 + 2022. Find A - B.",
        "opts_vi": ["1011", "1012", "1013", "2023"],
        "opts_en": ["1011", "1012", "1013", "2023"],
        "ans": 1,
        "hint_vi": "Đừng tính tổng A và B riêng! Hãy ghép từng cặp: 2023 - 2022, 2021 - 2020, ..., 3 - 2, và còn dư số 1 ở đầu.",
        "hint_en": "Don't sum A and B separately! Pair them from the end: (2023 - 2022) + (2021 - 2020) + ... + (3 - 2) + 1.",
        "expl_vi": "Từ 2 đến 2022 có (2022 - 2) chia 2 + 1 = 1011 số chẵn. Ghép từng cặp (3 - 2) + (5 - 4) + ... + (2023 - 2022), mỗi cặp bằng 1, có 1011 cặp. Cộng thêm số 1 ở đầu của A: 1 + 1011 = 1012.",
        "expl_en": "There are 1011 even numbers from 2 to 2022. Pair (3-2) + (5-4) + ... + (2023-2022) = 1011 pairs of 1. Plus the starting 1 in A: 1 + 1011 = 1012."
    },
    {
        "id": "c2_8", "topic": "c2", "level": 3, "source": "Đề TDN 2025",
        "text_vi": "Các lon nước ngọt xếp theo quy luật: hộp 1 có 1 lon, hộp 2 có 7 lon, hộp 3 có 19 lon, hộp 4 có 37 lon. Hỏi hộp thứ 5 có bao nhiêu lon?",
        "text_en": "Soda cans are packed in a pattern: Box 1 has 1 can, Box 2 has 7 cans, Box 3 has 19 cans, Box 4 has 37 cans. How many cans are in Box 5?",
        "opts_vi": ["49", "55", "61", "73"],
        "opts_en": ["49", "55", "61", "73"],
        "ans": 2,
        "hint_vi": "Tính hiệu giữa các hộp liên tiếp: 7 - 1 = 6; 19 - 7 = 12; 37 - 19 = 18. Quy luật cộng thêm là gì?",
        "hint_en": "Find the differences: 7 - 1 = 6; 19 - 7 = 12; 37 - 19 = 18. What is the next increase?",
        "expl_vi": "Số lon tăng thêm sau mỗi hộp là: +6, +12, +18 (bảng nhân 6). Vậy từ hộp 4 sang hộp 5 tăng thêm 24 lon. Hộp 5 có: 37 + 24 = 61 lon.",
        "expl_en": "The increases are +6, +12, +18 (multiples of 6). Next increase is +24. Box 5 has 37 + 24 = 61 cans."
    },

    # ==================== C3: SUM-DIFF, RATIOS, BACKWARDS ====================
    {
        "id": "c3_1", "topic": "c3", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Nghĩ ra một số. Lấy số đó nhân với 4 rồi trừ đi 6 thì được 30. Hỏi số ban đầu là bao nhiêu?",
        "text_en": "Think of a number. Multiply it by 4, then subtract 6 to get 30. What is the starting number?",
        "opts_vi": ["6", "8", "9", "12"],
        "opts_en": ["6", "8", "9", "12"],
        "ans": 2,
        "hint_vi": "Đi ngược từ cuối (30): trừ 6 đổi thành cộng 6; nhân 4 đổi thành chia 4.",
        "hint_en": "Work backwards from 30: flip '- 6' to '+ 6', and '× 4' to '÷ 4'.",
        "expl_vi": "Trước khi trừ 6 thì có: 30 + 6 = 36. Trước khi nhân 4 thì số ban đầu là: 36 chia 4 = 9.",
        "expl_en": "Before subtracting 6: 30 + 6 = 36. Before multiplying by 4: 36 ÷ 4 = 9."
    },
    {
        "id": "c3_2", "topic": "c3", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Tổng số tuổi của hai anh em là 24 tuổi. Anh hơn em 6 tuổi. Hỏi em bao nhiêu tuổi?",
        "text_en": "The sum of two brothers' ages is 24. The older brother is 6 years older than the younger. How old is the younger brother?",
        "opts_vi": ["8 tuổi", "9 tuổi", "10 tuổi", "15 tuổi"],
        "opts_en": ["8 years", "9 years", "10 years", "15 years"],
        "ans": 1,
        "hint_vi": "Áp dụng công thức tìm số bé khi biết Tổng và Hiệu: Số bé = (Tổng - Hiệu) : 2.",
        "hint_en": "Smaller number = (Sum - Difference) ÷ 2.",
        "expl_vi": "Tuổi em = (24 - 6) chia 2 = 18 chia 2 = 9 tuổi. (Kiểm tra: anh 9 + 6 = 15 tuổi, tổng 15 + 9 = 24 tuổi).",
        "expl_en": "Younger brother's age = (24 - 6) ÷ 2 = 18 ÷ 2 = 9 years old."
    },
    {
        "id": "c3_3", "topic": "c3", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Lan có một số nhãn vở. Lan cho bạn một nửa số nhãn vở của mình, rồi mẹ cho thêm 5 cái nữa thì Lan có 14 nhãn vở. Hỏi lúc đầu Lan có bao nhiêu nhãn vở?",
        "text_en": "Lan had some stickers. She gave half of them to a friend, then her mom gave her 5 more, leaving her with 14 stickers. How many did she have at first?",
        "opts_vi": ["16", "18", "20", "22"],
        "opts_en": ["16", "18", "20", "22"],
        "ans": 1,
        "hint_vi": "Tính ngược: trước khi mẹ cho thêm 5 cái thì Lan có mấy cái? Số đó là một nửa ban đầu.",
        "hint_en": "Work backwards: before getting 5 more, how many stickers did Lan have? That is half of the start.",
        "expl_vi": "Trước khi mẹ cho thêm 5 cái, Lan có: 14 - 5 = 9 cái. Vì 9 cái là một nửa số ban đầu nên lúc đầu Lan có: 9 nhân 2 = 18 nhãn vở.",
        "expl_en": "Before getting 5 more: 14 - 5 = 9 stickers. That was half of the start, so initially Lan had 9 × 2 = 18 stickers."
    },
    {
        "id": "c3_4", "topic": "c3", "level": 2, "source": "Vận dụng",
        "text_vi": "Hai giỏ có tất cả 84 quả cam. Biết 1/3 số cam ở giỏ thứ nhất bằng 1/4 số cam ở giỏ thứ hai. Hỏi giỏ thứ nhất có bao nhiêu quả cam?",
        "text_en": "Two baskets have 84 oranges in total. 1/3 of the oranges in the 1st basket equals 1/4 of the oranges in the 2nd basket. How many oranges are in the 1st basket?",
        "opts_vi": ["28 quả", "36 quả", "42 quả", "48 quả"],
        "opts_en": ["28", "36", "42", "48"],
        "ans": 1,
        "hint_vi": "Nếu 1/3 giỏ 1 bằng 1/4 giỏ 2, thì giỏ 1 gồm 3 phần bằng nhau và giỏ 2 gồm 4 phần như thế.",
        "hint_en": "If 1/3 of Basket 1 equals 1/4 of Basket 2, then Basket 1 has 3 equal parts and Basket 2 has 4 parts.",
        "expl_vi": "Tổng số phần bằng nhau là 3 + 4 = 7 phần. Giá trị 1 phần là 84 chia 7 = 12 quả. Giỏ thứ nhất có: 12 nhân 3 = 36 quả cam.",
        "expl_en": "Total parts = 3 + 4 = 7 parts. One part = 84 ÷ 7 = 12 oranges. Basket 1 has 12 × 3 = 36 oranges."
    },
    {
        "id": "c3_5", "topic": "c3", "level": 2, "source": "Vận dụng",
        "text_vi": "Một thùng chứa nước. Buổi sáng dùng hết 2/5 lượng nước, buổi chiều dùng tiếp 1/2 lượng nước CÒN LẠI thì trong thùng còn 18 lít. Hỏi lúc đầu thùng có bao nhiêu lít?",
        "text_en": "A water tank is used: 2/5 of the water is used in the morning, and 1/2 of the REMAINING water is used in the afternoon, leaving 18 liters. How many liters were there at first?",
        "opts_vi": ["45 lít", "50 lít", "60 lít", "72 lít"],
        "opts_en": ["45 L", "50 L", "60 L", "72 L"],
        "ans": 2,
        "hint_vi": "Buổi chiều dùng 1/2 phần còn lại và còn 18 lít. Vậy trước buổi chiều có bao nhiêu lít?",
        "hint_en": "Afternoon used half of the remainder and left 18 L. How much was left after the morning?",
        "expl_vi": "Trước buổi chiều còn: 18 nhân 2 = 36 lít. Buổi sáng dùng 2/5 nên 36 lít này ứng với 3/5 lượng nước ban đầu. Lúc đầu có: 36 chia 3 nhân 5 = 60 lít.",
        "expl_en": "After morning, 18 × 2 = 36 L remained, which is 3/5 of the initial water. Initial = 36 ÷ 3 × 5 = 60 liters."
    },
    {
        "id": "c3_6", "topic": "c3", "level": 3, "source": "Nâng cao",
        "text_vi": "Một cửa hàng bán vải: Ngày 1 bán 1/3 tấm vải và 4 m. Ngày 2 bán 1/2 phần vải còn lại sau ngày 1 và thêm 3 m. Cuối cùng còn 10 m. Hỏi tấm vải dài bao nhiêu mét?",
        "text_en": "A shop sells fabric: Day 1 sells 1/3 of the roll plus 4 m. Day 2 sells 1/2 of what remained plus 3 m. Finally, 10 m is left. How long was the roll?",
        "opts_vi": ["36 m", "42 m", "45 m", "48 m"],
        "opts_en": ["36 m", "42 m", "45 m", "48 m"],
        "ans": 2,
        "hint_vi": "Tính ngược từ 10 m: trước khi bán thêm 3 m ở ngày 2 thì còn 13 m. 13 m là một nửa phần còn lại sau ngày 1.",
        "hint_en": "Work backwards from 10 m: before the extra 3 m on Day 2, 13 m was left, which was half of what remained after Day 1.",
        "expl_vi": "Trước khi bán thêm 3 m ở ngày 2 còn: 10 + 3 = 13 m. Sau ngày 1 còn: 13 nhân 2 = 26 m. Trước khi bán thêm 4 m ở ngày 1 còn: 26 + 4 = 30 m, ứng với 2/3 tấm vải. Tấm vải dài: 30 chia 2 nhân 3 = 45 m.",
        "expl_en": "Before Day 2's extra 3 m: 10 + 3 = 13 m. After Day 1: 13 × 2 = 26 m. Before Day 1's extra 4 m: 26 + 4 = 30 m (2/3 of the roll). Total length = 30 ÷ 2 × 3 = 45 m."
    },
    {
        "id": "c3_7", "topic": "c3", "level": 3, "source": "Đề TDN 2023",
        "text_vi": "Có bao nhiêu số tự nhiên n mà khi lấy 86 chia cho n đều có số dư là 5?",
        "text_en": "How many natural numbers n leave a remainder of 5 when 86 is divided by n?",
        "opts_vi": ["2", "3", "4", "5"],
        "opts_en": ["2", "3", "4", "5"],
        "ans": 1,
        "hint_vi": "86 chia n dư 5 nghĩa là (86 - 5) = 81 chia hết cho n, và số chia n phải LỚN HƠN số dư 5.",
        "hint_en": "86 ÷ n has remainder 5 means 86 - 5 = 81 is divisible by n, and divisor n > 5.",
        "expl_vi": "Ta có 86 - 5 = 81 chia hết cho n và n > 5. Các ước của 81 là: 1, 3, 9, 27, 81. Chọn các số lớn hơn 5 ta được: 9, 27, 81. Vậy có 3 số.",
        "expl_en": "81 is divisible by n and n > 5. Divisors of 81 are 1, 3, 9, 27, 81. Those > 5 are 9, 27, 81. So there are 3 numbers."
    },

    # ==================== C4: MOTION & REAL-WORLD ====================
    {
        "id": "c4_1", "topic": "c4", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Trên một đoạn đường thẳng dài 40 m, người ta trồng cây cách đều 5 m ở cả hai đầu đường. Hỏi có tất cả bao nhiêu cây?",
        "text_en": "Along a 40 m straight road, trees are planted every 5 m including both ends. How many trees are there in total?",
        "opts_vi": ["7 cây", "8 cây", "9 cây", "10 cây"],
        "opts_en": ["7 trees", "8 trees", "9 trees", "10 trees"],
        "ans": 2,
        "hint_vi": "Tính số khoảng cách trước (40 : 5). Vì trồng ở cả 2 đầu nên Số cây = Số khoảng + 1.",
        "hint_en": "Find the number of intervals (40 ÷ 5) first. Since both ends have trees, Trees = Intervals + 1.",
        "expl_vi": "Số khoảng cách giữa các cây là 40 chia 5 = 8 khoảng. Vì có trồng cây ở cả hai đầu đường nên số cây là 8 + 1 = 9 cây.",
        "expl_en": "Number of intervals = 40 ÷ 5 = 8. Planting at both ends gives 8 + 1 = 9 trees."
    },
    {
        "id": "c4_2", "topic": "c4", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Một xe đạp đi mỗi giờ được 12 km. Hỏi trong 2 giờ 30 phút, xe đạp đi được bao nhiêu ki-lô-mét?",
        "text_en": "A bicycle travels 12 km every hour. How far does it travel in 2 hours 30 minutes?",
        "opts_vi": ["24 km", "28 km", "30 km", "36 km"],
        "opts_en": ["24 km", "28 km", "30 km", "36 km"],
        "ans": 2,
        "hint_vi": "Tách ra: 2 giờ đi được bao nhiêu km? 30 phút là nửa giờ thì đi được bao nhiêu km?",
        "hint_en": "Split it: how far in 2 hours? 30 minutes is half an hour, so how far in 30 minutes?",
        "expl_vi": "Trong 2 giờ xe đi được 12 nhân 2 = 24 km. Trong 30 phút (nửa giờ) xe đi được 12 chia 2 = 6 km. Tổng cộng đi được: 24 + 6 = 30 km.",
        "expl_en": "In 2 hours: 12 × 2 = 24 km. In 30 minutes (half an hour): 12 ÷ 2 = 6 km. Total = 24 + 6 = 30 km."
    },
    {
        "id": "c4_3", "topic": "c4", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Bác thợ mộc cưa một khúc gỗ dài 6 m thành các đoạn ngắn, mỗi đoạn dài 1 m. Mỗi lần cưa mất 4 phút. Hỏi bác cưa xong khúc gỗ hết bao nhiêu phút?",
        "text_en": "A carpenter cuts a 6 m log into 1 m pieces. Each cut takes 4 minutes. How many minutes does it take to finish?",
        "opts_vi": ["20 phút", "24 phút", "28 phút", "16 phút"],
        "opts_en": ["20 mins", "24 mins", "28 mins", "16 mins"],
        "ans": 0,
        "hint_vi": "Để chia khúc gỗ thành 6 đoạn bằng nhau thì cần cưa bao nhiêu nhát? (Vẽ hình khúc gỗ ra nhé!)",
        "hint_en": "To get 6 pieces, how many cuts are needed? (Draw the log!)",
        "expl_vi": "Số đoạn là 6 chia 1 = 6 đoạn. Để có 6 đoạn chỉ cần cưa 6 - 1 = 5 lần. Thời gian cưa là: 5 nhân 4 = 20 phút.",
        "expl_en": "There are 6 pieces, which requires 6 - 1 = 5 cuts. Total time = 5 × 4 = 20 minutes."
    },
    {
        "id": "c4_4", "topic": "c4", "level": 2, "source": "Vận dụng",
        "text_vi": "Quãng đường AB dài 120 km. Lúc 7 giờ, xe máy đi từ A với vận tốc 35 km/h, đồng thời ô tô đi ngược chiều từ B về A với vận tốc 45 km/h. Hai xe gặp nhau lúc mấy giờ?",
        "text_en": "Road AB is 120 km long. At 7:00, a motorbike leaves A at 35 km/h while a car leaves B toward A at 45 km/h. At what time do they meet?",
        "opts_vi": ["8 giờ 00 phút", "8 giờ 30 phút", "8 giờ 45 phút", "9 giờ 00 phút"],
        "opts_en": ["8:00", "8:30", "8:45", "9:00"],
        "ans": 1,
        "hint_vi": "Mỗi giờ hai xe đi ngược chiều lại gần nhau được 35 + 45 = 80 km.",
        "hint_en": "Every hour, going in opposite directions, they close the gap by 35 + 45 = 80 km.",
        "expl_vi": "Tổng vận tốc hai xe là 35 + 45 = 80 km/h. Thời gian gặp nhau là 120 chia 80 = 1 giờ 30 phút. Hai xe gặp nhau lúc 7 giờ + 1 giờ 30 phút = 8 giờ 30 phút.",
        "expl_en": "Combined speed = 35 + 45 = 80 km/h. Time to meet = 120 ÷ 80 = 1.5 hours = 1 h 30 min. Meeting time = 7:00 + 1:30 = 8:30."
    },
    {
        "id": "c4_5", "topic": "c4", "level": 2, "source": "Vận dụng",
        "text_vi": "Anh An đi bộ với vận tốc 4 km/h. Sau khi anh đi được 30 phút, em Bình đạp xe đuổi theo với vận tốc 12 km/h. Hỏi sau bao lâu kể từ lúc Bình xuất phát thì Bình đuổi kịp anh An?",
        "text_en": "An walks at 4 km/h. 30 minutes later, Binh cycles after him at 12 km/h. How long after Binh starts will he catch up to An?",
        "opts_vi": ["10 phút", "15 phút", "20 phút", "30 phút"],
        "opts_en": ["10 mins", "15 mins", "20 mins", "30 mins"],
        "ans": 1,
        "hint_vi": "Tính xem trong 30 phút đi trước, anh An đã đi được mấy km? Mỗi giờ Bình rút ngắn khoảng cách bao nhiêu km?",
        "hint_en": "How far did An walk in 30 minutes? How much closer does Binh get each hour (12 - 4)?",
        "expl_vi": "Trong 30 phút (nửa giờ), anh An đi trước: 4 chia 2 = 2 km. Mỗi giờ Bình rút ngắn khoảng cách là 12 - 4 = 8 km. Thời gian đuổi kịp là 2 chia 8 = 1/4 giờ = 15 phút.",
        "expl_en": "In 30 mins (0.5 h), An walked 4 × 0.5 = 2 km. Binh closes the gap by 12 - 4 = 8 km/h. Time = 2 ÷ 8 = 0.25 h = 15 minutes."
    },
    {
        "id": "c4_6", "topic": "c4", "level": 3, "source": "Đề TDN 2022",
        "text_vi": "Xe máy xuất phát từ A lúc 6:47 với vận tốc 36 km/h. Ô tô xuất phát lúc 7:02 cùng chiều từ A với vận tốc 54 km/h. Ô tô đuổi kịp xe máy lúc mấy giờ?<br><svg width='250' height='50' viewBox='0 0 250 50' style='display:block;margin:6px 0'><line x1='20' y1='25' x2='235' y2='25' stroke='#555' stroke-width='2'/><circle cx='20' cy='25' r='5' fill='#e53935'/><text x='20' y='16' text-anchor='middle' font-size='11' fill='#e53935' font-weight='bold'>A</text><circle cx='140' cy='25' r='5' fill='#1976d2'/><text x='140' y='16' text-anchor='middle' font-size='11' fill='#1976d2' font-weight='bold'>C (Gặp nhau)</text></svg>",
        "text_en": "A motorbike leaves A at 6:47 at 36 km/h. A car leaves A at 7:02 in the same direction at 54 km/h. At what time does the car catch up to the motorbike?<br><svg width='250' height='50' viewBox='0 0 250 50' style='display:block;margin:6px 0'><line x1='20' y1='25' x2='235' y2='25' stroke='#555' stroke-width='2'/><circle cx='20' cy='25' r='5' fill='#e53935'/><text x='20' y='16' text-anchor='middle' font-size='11' fill='#e53935' font-weight='bold'>A</text><circle cx='140' cy='25' r='5' fill='#1976d2'/><text x='140' y='16' text-anchor='middle' font-size='11' fill='#1976d2' font-weight='bold'>C (Meet)</text></svg>",
        "opts_vi": ["7 giờ 22 phút", "7 giờ 32 phút", "7 giờ 42 phút", "8 giờ 02 phút"],
        "opts_en": ["7:22", "7:32", "7:42", "8:02"],
        "ans": 1,
        "hint_vi": "Từ 6:47 đến 7:02 là 15 phút (1/4 giờ). Xe máy đi trước bao nhiêu km? Hiệu vận tốc là 54 - 36.",
        "hint_en": "From 6:47 to 7:02 is 15 minutes (1/4 hour). How far ahead is the motorbike? Speed difference is 54 - 36.",
        "expl_vi": "Xe máy đi trước 15 phút (1/4 giờ), được quãng đường: 36 chia 4 = 9 km. Hiệu vận tốc: 54 - 36 = 18 km/h. Thời gian ô tô đuổi kịp: 9 chia 18 = 0,5 giờ = 30 phút. Lúc gặp nhau là 7:02 + 30 phút = 7 giờ 32 phút.",
        "expl_en": "Motorbike starts 15 mins (0.25 h) earlier, covering 36 × 0.25 = 9 km. Speed difference = 54 - 36 = 18 km/h. Catch-up time = 9 ÷ 18 = 0.5 h = 30 mins. Meeting time = 7:02 + 30 mins = 7:32."
    },

    # ==================== C5: GEOMETRY & COUNTING ====================
    {
        "id": "c5_1", "topic": "c5", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Một hình chữ nhật có chiều dài 14 cm, chiều rộng bằng một nửa chiều dài. Tính diện tích hình chữ nhật đó.",
        "text_en": "A rectangle has a length of 14 cm, and its width is half of its length. Find its area.",
        "opts_vi": ["42 cm²", "84 cm²", "98 cm²", "49 cm²"],
        "opts_en": ["42 cm²", "84 cm²", "98 cm²", "49 cm²"],
        "ans": 2,
        "hint_vi": "Tìm chiều rộng trước (14 : 2), sau đó lấy Dài × Rộng.",
        "hint_en": "Find the width first (14 ÷ 2), then compute Length × Width.",
        "expl_vi": "Chiều rộng hình chữ nhật là 14 chia 2 = 7 cm. Diện tích = 14 nhân 7 = 98 cm².",
        "expl_en": "Width = 14 ÷ 2 = 7 cm. Area = 14 × 7 = 98 cm²."
    },
    {
        "id": "c5_2", "topic": "c5", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Trên một đoạn thẳng, lấy 4 điểm phân biệt (tạo thành 3 đoạn nhỏ liên tiếp). Hỏi có tất cả bao nhiêu đoạn thẳng được tạo thành?<br><svg width='220' height='36' viewBox='0 0 220 36' style='display:block;margin:6px 0'><line x1='20' y1='18' x2='200' y2='18' stroke='#0e7490' stroke-width='2.5'/><circle cx='20' cy='18' r='4' fill='#e11d48'/><circle cx='80' cy='18' r='4' fill='#e11d48'/><circle cx='140' cy='18' r='4' fill='#e11d48'/><circle cx='200' cy='18' r='4' fill='#e11d48'/></svg>",
        "text_en": "There are 4 points on a straight line segment (forming 3 small consecutive parts). How many line segments are there in total?<br><svg width='220' height='36' viewBox='0 0 220 36' style='display:block;margin:6px 0'><line x1='20' y1='18' x2='200' y2='18' stroke='#0e7490' stroke-width='2.5'/><circle cx='20' cy='18' r='4' fill='#e11d48'/><circle cx='80' cy='18' r='4' fill='#e11d48'/><circle cx='140' cy='18' r='4' fill='#e11d48'/><circle cx='200' cy='18' r='4' fill='#e11d48'/></svg>",
        "opts_vi": ["3", "4", "6", "8"],
        "opts_en": ["3", "4", "6", "8"],
        "ans": 2,
        "hint_vi": "Đếm theo thứ tự: đoạn đơn (3 đoạn) + đoạn ghép 2 (2 đoạn) + đoạn ghép 3 (1 đoạn).",
        "hint_en": "Count systematically: single parts (3) + 2-part segments (2) + 3-part segment (1).",
        "expl_vi": "Số đoạn thẳng là: 3 + 2 + 1 = 6 đoạn thẳng.",
        "expl_en": "Total segments = 3 + 2 + 1 = 6 segments."
    },
    {
        "id": "c5_3", "topic": "c5", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Có bao nhiêu hình tam giác trong hình vẽ dưới đây?<br><svg width='160' height='100' viewBox='0 0 160 100' style='display:block;margin:6px 0'><polygon points='80,10 15,90 145,90' fill='#fef3c7' stroke='#d97706' stroke-width='2'/><line x1='80' y1='10' x2='60' y2='90' stroke='#d97706' stroke-width='2'/><line x1='80' y1='10' x2='105' y2='90' stroke='#d97706' stroke-width='2'/></svg>",
        "text_en": "How many triangles are there in the figure below?<br><svg width='160' height='100' viewBox='0 0 160 100' style='display:block;margin:6px 0'><polygon points='80,10 15,90 145,90' fill='#fef3c7' stroke='#d97706' stroke-width='2'/><line x1='80' y1='10' x2='60' y2='90' stroke='#d97706' stroke-width='2'/><line x1='80' y1='10' x2='105' y2='90' stroke='#d97706' stroke-width='2'/></svg>",
        "opts_vi": ["3", "4", "5", "6"],
        "opts_en": ["3", "4", "5", "6"],
        "ans": 3,
        "hint_vi": "Đánh số 3 tam giác nhỏ: 1, 2, 3. Sau đó đếm tam giác ghép 2 (1+2, 2+3) và tam giác lớn nhất (1+2+3).",
        "hint_en": "Count 3 single triangles, then 2-part triangles, then the 1 largest triangle.",
        "expl_vi": "Có 3 tam giác đơn, 2 tam giác ghép đôi, và 1 tam giác lớn gồm cả 3 phần. Tổng cộng: 3 + 2 + 1 = 6 hình tam giác.",
        "expl_en": "3 single + 2 double + 1 triple = 6 triangles in total."
    },
    {
        "id": "c5_4", "topic": "c5", "level": 2, "source": "Vận dụng",
        "text_vi": "Cho một hình vuông cạnh 10 cm. Người ta cắt ở mỗi góc đi một hình vuông nhỏ cạnh 2 cm. Hỏi chu vi phần còn lại là bao nhiêu?<br><svg width='110' height='110' viewBox='0 0 110 110' style='display:block;margin:6px 0'><polygon points='25,10 85,10 85,25 100,25 100,85 85,85 85,100 25,100 25,85 10,85 10,25 25,25' fill='#e0f2fe' stroke='#0284c7' stroke-width='2'/></svg>",
        "text_en": "A 10 cm square has a 2 cm square cut out from each of its 4 corners. What is the perimeter of the remaining shape?<br><svg width='110' height='110' viewBox='0 0 110 110' style='display:block;margin:6px 0'><polygon points='25,10 85,10 85,25 100,25 100,85 85,85 85,100 25,100 25,85 10,85 10,25 25,25' fill='#e0f2fe' stroke='#0284c7' stroke-width='2'/></svg>",
        "opts_vi": ["32 cm", "36 cm", "40 cm", "48 cm"],
        "opts_en": ["32 cm", "36 cm", "40 cm", "48 cm"],
        "ans": 2,
        "hint_vi": "Hãy tưởng tượng đẩy các cạnh bị lõm vào ở 4 góc ra phía ngoài. Chu vi có thay đổi so với hình vuông ban đầu không?",
        "hint_en": "Imagine pushing the cut-in edges at the 4 corners back outward. Does the perimeter change?",
        "expl_vi": "Khi đẩy các đoạn cạnh bị cắt ở 4 góc ra ngoài, tổng độ dài đường viền vẫn đúng bằng chu vi hình vuông ban đầu: 10 nhân 4 = 40 cm.",
        "expl_en": "Pushing the inner corner edges outward restores the exact perimeter of the original square: 10 × 4 = 40 cm."
    },
    {
        "id": "c5_5", "topic": "c5", "level": 2, "source": "Vận dụng",
        "text_vi": "Một hình chữ nhật có chu vi là 36 cm. Nếu chiều dài hơn chiều rộng 4 cm, tính diện tích hình chữ nhật đó.",
        "text_en": "A rectangle has a perimeter of 36 cm. Its length is 4 cm more than its width. Find its area.",
        "opts_vi": ["64 cm²", "72 cm²", "77 cm²", "80 cm²"],
        "opts_en": ["64 cm²", "72 cm²", "77 cm²", "80 cm²"],
        "ans": 2,
        "hint_vi": "Tìm nửa chu vi (Dài + Rộng) trước: 36 : 2 = 18 cm. Sau đó dùng Tổng-Hiệu với Tổng = 18, Hiệu = 4.",
        "hint_en": "Find half the perimeter (L + W) first: 36 ÷ 2 = 18 cm. Then use Sum-Diff with Sum = 18, Diff = 4.",
        "expl_vi": "Nửa chu vi = 36 chia 2 = 18 cm. Chiều dài = (18 + 4) chia 2 = 11 cm. Chiều rộng = 18 - 11 = 7 cm. Diện tích = 11 nhân 7 = 77 cm².",
        "expl_en": "Half perimeter = 18 cm. Length = (18 + 4) ÷ 2 = 11 cm. Width = 18 - 11 = 7 cm. Area = 11 × 7 = 77 cm²."
    },
    {
        "id": "c5_6", "topic": "c5", "level": 3, "source": "Đề TDN 2025",
        "text_vi": "Một hình chữ nhật được chia thành 6 hình vuông (1 lớn, 2 vừa, 3 nhỏ) như hình vẽ. Biết cạnh hình vuông nhỏ là 2 cm. Tính diện tích hình chữ nhật lớn.<br><svg width='210' height='120' viewBox='0 0 210 120' style='display:block;margin:6px 0'><rect x='10' y='10' width='190' height='100' fill='none' stroke='#333' stroke-width='2'/><rect x='10' y='10' width='100' height='100' fill='#fff9c4' stroke='#f9a825' stroke-width='1.5'/><text x='60' y='64' text-anchor='middle' font-size='11' fill='#e65100' font-weight='bold'>Lớn</text><rect x='110' y='10' width='45' height='45' fill='#c8e6c9' stroke='#388e3c' stroke-width='1.5'/><text x='132' y='36' text-anchor='middle' font-size='9' fill='#2e7d32'>Vừa</text><rect x='155' y='10' width='45' height='45' fill='#c8e6c9' stroke='#388e3c' stroke-width='1.5'/><text x='177' y='36' text-anchor='middle' font-size='9' fill='#2e7d32'>Vừa</text><rect x='110' y='55' width='30' height='55' fill='#bbdefb' stroke='#1976d2' stroke-width='1.5'/><rect x='140' y='55' width='30' height='55' fill='#bbdefb' stroke='#1976d2' stroke-width='1.5'/><rect x='170' y='55' width='30' height='55' fill='#bbdefb' stroke='#1976d2' stroke-width='1.5'/><text x='155' y='86' text-anchor='middle' font-size='9' fill='#1565c0'>3 ô nhỏ</text></svg>",
        "text_en": "A rectangle is split into 6 squares (1 large, 2 medium, 3 small) as shown. If the small square has side 2 cm, find the area of the whole rectangle.<br><svg width='210' height='120' viewBox='0 0 210 120' style='display:block;margin:6px 0'><rect x='10' y='10' width='190' height='100' fill='none' stroke='#333' stroke-width='2'/><rect x='10' y='10' width='100' height='100' fill='#fff9c4' stroke='#f9a825' stroke-width='1.5'/><text x='60' y='64' text-anchor='middle' font-size='11' fill='#e65100' font-weight='bold'>Large</text><rect x='110' y='10' width='45' height='45' fill='#c8e6c9' stroke='#388e3c' stroke-width='1.5'/><text x='132' y='36' text-anchor='middle' font-size='9' fill='#2e7d32'>Med</text><rect x='155' y='10' width='45' height='45' fill='#c8e6c9' stroke='#388e3c' stroke-width='1.5'/><text x='177' y='36' text-anchor='middle' font-size='9' fill='#2e7d32'>Med</text><rect x='110' y='55' width='30' height='55' fill='#bbdefb' stroke='#1976d2' stroke-width='1.5'/><rect x='140' y='55' width='30' height='55' fill='#bbdefb' stroke='#1976d2' stroke-width='1.5'/><rect x='170' y='55' width='30' height='55' fill='#bbdefb' stroke='#1976d2' stroke-width='1.5'/><text x='155' y='86' text-anchor='middle' font-size='9' fill='#1565c0'>3 Small</text></svg>",
        "opts_vi": ["45 cm²", "50 cm²", "55 cm²", "60 cm²"],
        "opts_en": ["45 cm²", "50 cm²", "55 cm²", "60 cm²"],
        "ans": 2,
        "hint_vi": "3 cạnh hình nhỏ (3×2=6 cm) bằng 2 cạnh hình vừa, nên cạnh hình vừa = 3 cm. Cạnh hình lớn = cạnh vừa + cạnh nhỏ!",
        "hint_en": "3 small sides (6 cm) = 2 medium sides, so medium side = 3 cm. Large side = medium + small!",
        "expl_vi": "Cạnh hình nhỏ = 2 cm, suy ra 2 cạnh hình vừa = 3 nhân 2 = 6 cm, vậy cạnh hình vừa = 3 cm. Cạnh hình lớn = 3 + 2 = 5 cm. Chiều rộng HCN = 5 cm, chiều dài HCN = 5 + 6 = 11 cm. Diện tích = 11 nhân 5 = 55 cm².",
        "expl_en": "Small side = 2 cm. 2 medium sides = 3 × 2 = 6 cm, so medium side = 3 cm. Large side = 3 + 2 = 5 cm. Rectangle width = 5 cm, length = 5 + 6 = 11 cm. Area = 11 × 5 = 55 cm²."
    },

    # ==================== C6: COMBINATORICS & PIGEONHOLE ====================
    {
        "id": "c6_1", "topic": "c6", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Từ các chữ số 1, 2, 3, lập được bao nhiêu số tự nhiên có 2 chữ số khác nhau?",
        "text_en": "From the digits 1, 2, 3, how many 2-digit numbers with distinct digits can be formed?",
        "opts_vi": ["3 số", "6 số", "9 số", "12 số"],
        "opts_en": ["3", "6", "9", "12"],
        "ans": 1,
        "hint_vi": "Hàng chục có 3 cách chọn (1, 2 hoặc 3). Sau khi chọn 1 số ở hàng chục, hàng đơn vị còn mấy cách chọn?",
        "hint_en": "Tens place has 3 choices (1, 2, or 3). After picking one, how many choices remain for the ones place?",
        "expl_vi": "Hàng chục có 3 cách chọn. Hàng đơn vị khác hàng chục nên còn 2 cách chọn. Tổng cộng lập được: 3 nhân 2 = 6 số (12, 13, 21, 23, 31, 32).",
        "expl_en": "3 choices for tens × 2 choices for ones = 6 numbers (12, 13, 21, 23, 31, 32)."
    },
    {
        "id": "c6_2", "topic": "c6", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Trong hộp có 5 viên bi xanh và 4 viên bi đỏ. Hỏi không nhìn vào hộp, phải lấy ra ít nhất bao nhiêu viên bi để CHẮC CHẮN có ít nhất 1 viên bi đỏ?",
        "text_en": "A box has 5 blue marbles and 4 red marbles. Without looking, at least how many marbles must you pick to GUARANTEE getting at least 1 red marble?",
        "opts_vi": ["2 viên", "5 viên", "6 viên", "9 viên"],
        "opts_en": ["2", "5", "6", "9"],
        "ans": 2,
        "hint_vi": "Nghĩ đến trường hợp xui nhất: bạn toàn bốc trúng bi xanh trước khi thấy bi đỏ!",
        "hint_en": "Think of the worst case: you pick all the blue marbles before getting a red one!",
        "expl_vi": "Trường hợp xui xẻo nhất là lấy hết cả 5 viên bi xanh mà vẫn chưa có bi đỏ. Chỉ cần lấy thêm 1 viên nữa (tổng 5 + 1 = 6 viên) thì chắc chắn có ít nhất 1 viên bi đỏ.",
        "expl_en": "Worst case: picking all 5 blue marbles first. Taking 1 more marble (5 + 1 = 6) guarantees at least 1 red marble."
    },
    {
        "id": "c6_3", "topic": "c6", "level": 1, "source": "HK1 Lớp 4",
        "text_vi": "Từ các chữ số 0, 2, 5, lập được bao nhiêu số có 2 chữ số khác nhau?",
        "text_en": "From the digits 0, 2, 5, how many 2-digit numbers with distinct digits can be formed?",
        "opts_vi": ["4 số", "6 số", "8 số", "9 số"],
        "opts_en": ["4", "6", "8", "9"],
        "ans": 0,
        "hint_vi": "Chú ý: chữ số 0 KHÔNG THỂ đứng ở hàng chục!",
        "hint_en": "Watch out: digit 0 CANNOT be in the tens place!",
        "expl_vi": "Hàng chục chỉ có 2 cách chọn (2 hoặc 5, bỏ số 0). Hàng đơn vị có 2 cách chọn (kể cả số 0, bỏ số đã chọn ở hàng chục). Tổng cộng: 2 nhân 2 = 4 số (20, 25, 50, 52).",
        "expl_en": "Tens place has 2 choices (2 or 5). Ones place has 2 choices (including 0). Total = 2 × 2 = 4 numbers (20, 25, 50, 52)."
    },
    {
        "id": "c6_4", "topic": "c6", "level": 2, "source": "Vận dụng",
        "text_vi": "Từ các chữ số 0, 2, 5, 8, lập được bao nhiêu số tự nhiên có 3 chữ số khác nhau?",
        "text_en": "From the digits 0, 2, 5, 8, how many 3-digit numbers with distinct digits can be formed?",
        "opts_vi": ["12 số", "18 số", "24 số", "27 số"],
        "opts_en": ["12", "18", "24", "27"],
        "ans": 1,
        "hint_vi": "Hàng trăm có 3 cách (bỏ số 0), hàng chục có 3 cách (lấy lại số 0), hàng đơn vị có 2 cách.",
        "hint_en": "Hundreds: 3 choices (no 0). Tens: 3 choices (0 allowed). Ones: 2 choices.",
        "expl_vi": "Hàng trăm có 3 cách (2, 5, 8). Hàng chục có 3 cách (bỏ số hàng trăm). Hàng đơn vị có 2 cách. Tổng số: 3 nhân 3 nhân 2 = 18 số.",
        "expl_en": "3 choices for hundreds × 3 for tens × 2 for ones = 18 numbers."
    },
    {
        "id": "c6_5", "topic": "c6", "level": 2, "source": "Vận dụng",
        "text_vi": "Trong hộp có 7 viên bi xanh, 6 viên bi đỏ và 5 viên bi vàng. Phải lấy ít nhất bao nhiêu viên để CHẮC CHẮN có đủ cả 3 màu?",
        "text_en": "A box has 7 blue, 6 red, and 5 yellow marbles. At least how many must be picked to GUARANTEE having all 3 colors?",
        "opts_vi": ["12 viên", "13 viên", "14 viên", "15 viên"],
        "opts_en": ["12", "13", "14", "15"],
        "ans": 2,
        "hint_vi": "Trường hợp xấu nhất là lấy hết 2 màu có số lượng nhiều nhất (xanh và đỏ) mà vẫn chưa có màu thứ 3!",
        "hint_en": "Worst case: picking all marbles of the two largest colors (blue and red) without getting yellow!",
        "expl_vi": "Xấu nhất là bốc hết 7 bi xanh và 6 bi đỏ (7 + 6 = 13 viên) mà chỉ mới có 2 màu. Lấy thêm 1 viên nữa (13 + 1 = 14 viên) chắc chắn trúng bi vàng, đủ cả 3 màu.",
        "expl_en": "Worst case: 7 blue + 6 red = 13 marbles (only 2 colors). Picking 1 more (14 marbles) guarantees yellow, giving all 3 colors."
    },
    {
        "id": "c6_6", "topic": "c6", "level": 3, "source": "Đề TDN 2025",
        "text_vi": "Có bao nhiêu cách đặt 3 hạt đậu vào lưới 3×3 sao cho mỗi hàng và mỗi cột có đúng 1 hạt đậu?<br><svg width='95' height='95' viewBox='0 0 95 95' style='display:block;margin:6px 0'><rect x='5' y='5' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='5' y='33' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='5' y='61' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='33' y='5' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='33' y='33' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='33' y='61' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='61' y='5' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='61' y='33' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='61' y='61' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><circle cx='19' cy='19' r='8' fill='#4caf50'/><circle cx='47' cy='47' r='8' fill='#4caf50'/><circle cx='75' cy='75' r='8' fill='#4caf50'/></svg>",
        "text_en": "How many ways can 3 beans be placed on a 3×3 grid so that each row and each column has exactly 1 bean?<br><svg width='95' height='95' viewBox='0 0 95 95' style='display:block;margin:6px 0'><rect x='5' y='5' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='5' y='33' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='5' y='61' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='33' y='5' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='33' y='33' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='33' y='61' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='61' y='5' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='61' y='33' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><rect x='61' y='61' width='28' height='28' fill='none' stroke='#888' stroke-width='1.5'/><circle cx='19' cy='19' r='8' fill='#4caf50'/><circle cx='47' cy='47' r='8' fill='#4caf50'/><circle cx='75' cy='75' r='8' fill='#4caf50'/></svg>",
        "opts_vi": ["3 cách", "4 cách", "5 cách", "6 cách"],
        "opts_en": ["3", "4", "5", "6"],
        "ans": 3,
        "hint_vi": "Hàng 1 có 3 ô để chọn đặt hạt 1. Hàng 2 tránh cột đã chọn nên còn 2 ô. Hàng 3 còn 1 ô.",
        "hint_en": "Row 1 has 3 column choices. Row 2 has 2 remaining columns. Row 3 has 1 choice.",
        "expl_vi": "Hàng 1 có 3 cách đặt. Hàng 2 còn 2 cột trống nên có 2 cách. Hàng 3 còn 1 cách. Tổng số cách = 3 nhân 2 nhân 1 = 6 cách.",
        "expl_en": "Row 1: 3 choices × Row 2: 2 choices × Row 3: 1 choice = 6 ways."
    },
    {
        "id": "c6_7", "topic": "c6", "level": 3, "source": "Đề TDN 2022",
        "text_vi": "Từ 400 đến 900, có bao nhiêu số tự nhiên có tổng các chữ số bằng 10?",
        "text_en": "From 400 to 900, how many natural numbers have a digit sum equal to 10?",
        "opts_vi": ["20", "23", "25", "27"],
        "opts_en": ["20", "23", "25", "27"],
        "ans": 2,
        "hint_vi": "Xét từng chữ số hàng trăm a từ 4 đến 8 (cộng thêm số 910 có tổng = 10 không? 9+1+0=10 nhưng 910 > 900 nên bỏ!).",
        "hint_en": "Check hundreds digit a = 4, 5, 6, 7, 8 (note 900 has digit sum 9, so a=9 has none <= 900).",
        "expl_vi": "Với a=4: b+c=6 có 7 số (06 đến 60). Với a=5: b+c=5 có 6 số. Với a=6: b+c=4 có 5 số. Với a=7: b+c=3 có 4 số. Với a=8: b+c=2 có 3 số. Tổng cộng: 7 + 6 + 5 + 4 + 3 = 25 số.",
        "expl_en": "For a=4: 7 numbers; a=5: 6; a=6: 5; a=7: 4; a=8: 3. Total = 7 + 6 + 5 + 4 + 3 = 25 numbers."
    }
]

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Luyện Toán Tư Duy TDN Lớp 6 — Song Ngữ (Lộ trình từ HK1 Lớp 4)</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<style>
  :root {
    --primary: #0e7490;
    --primary-dark: #155e75;
    --primary-light: #ecfeff;
    --accent: #f59e0b;
    --success: #16a34a;
    --success-bg: #dcfce7;
    --danger: #dc2626;
    --danger-bg: #fee2e2;
    --bg: #f8fafc;
    --card: #ffffff;
    --text: #0f172a;
    --muted: #64748b;
    --border: #e2e8f0;
    --r: 18px;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: #f1f5f9; color: var(--text); line-height: 1.65; font-size: 16px;
  }
  header {
    background: linear-gradient(135deg, #0e7490, #0369a1);
    color: #fff; padding: 18px 24px; position: sticky; top: 0; z-index: 50;
    box-shadow: 0 4px 16px rgba(0,0,0,0.08);
  }
  .header-inner {
    max-width: 1100px; margin: 0 auto; display: flex; flex-wrap: wrap;
    align-items: center; justify-content: space-between; gap: 16px;
  }
  .brand h1 { margin: 0; font-size: 1.25rem; font-weight: 800; letter-spacing: -0.01em; }
  .brand p { margin: 4px 0 0; font-size: 0.85rem; opacity: 0.92; }
  .controls-bar { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; }
  .pill-select, .tts-speed {
    background: rgba(255,255,255,0.18); color: #fff; border: 1px solid rgba(255,255,255,0.35);
    border-radius: 999px; padding: 8px 14px; font-size: 0.85rem; font-weight: 600; cursor: pointer;
  }
  .pill-select option, .tts-speed option { color: #0f172a; background: #fff; }
  .nav-tabs {
    max-width: 1100px; margin: 22px auto 0; padding: 0 20px;
    display: flex; gap: 10px; flex-wrap: wrap;
  }
  .nav-btn {
    border: 1px solid var(--border); background: #fff; color: var(--muted);
    padding: 12px 20px; border-radius: 14px; font-weight: 700; font-size: 0.95rem;
    cursor: pointer; transition: all .15s;
  }
  .nav-btn:hover { border-color: #94a3b8; color: var(--text); }
  .nav-btn.active {
    background: var(--primary); color: #fff; border-color: var(--primary);
    box-shadow: 0 4px 14px rgba(14,116,144,0.25);
  }
  main { max-width: 1100px; margin: 22px auto 64px; padding: 0 20px; }
  .screen { display: none; }
  .screen.active { display: block; }
  .card {
    background: var(--card); border: 1px solid var(--border); border-radius: var(--r);
    padding: 26px 28px; margin-bottom: 22px; box-shadow: 0 4px 20px rgba(15,23,42,0.04);
  }
  .hero-rec {
    background: linear-gradient(135deg, #ecfeff, #f0f9ff);
    border: 2px solid #67e8f9;
  }
  .badge {
    display: inline-block; padding: 4px 12px; border-radius: 999px;
    font-size: 0.78rem; font-weight: 700;
  }
  .badge-lv1 { background: #dcfce7; color: #166534; }
  .badge-lv2 { background: #fef3c7; color: #92400e; }
  .badge-lv3 { background: #fee2e2; color: #991b1b; }
  .badge-warn { background: #fef2f2; color: #b91c1c; border: 1px solid #fecaca; }
  .grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 20px; }
  .topic-card {
    border: 1px solid var(--border); border-radius: var(--r); padding: 22px 24px;
    background: #fff; display: flex; flex-direction: column; justify-content: space-between;
    gap: 16px; box-shadow: 0 2px 10px rgba(15,23,42,0.03);
  }
  .prog-bar { height: 12px; background: #e2e8f0; border-radius: 999px; overflow: hidden; margin: 12px 0 8px; }
  .prog-fill { height: 100%; background: var(--primary); transition: width .3s; }
  .btn {
    border: none; border-radius: 12px; padding: 11px 18px; font-weight: 700;
    font-size: 0.92rem; cursor: pointer; display: inline-flex; align-items: center; gap: 8px;
    transition: transform .1s, background .15s;
  }
  .btn:active { transform: scale(0.98); }
  .btn-primary { background: var(--primary); color: #fff; }
  .btn-primary:hover { background: var(--primary-dark); }
  .btn-outline { background: #fff; color: var(--primary); border: 1.5px solid var(--primary); }
  .btn-outline:hover { background: var(--primary-light); }
  .btn-tts { background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; }
  .btn-tts:hover { background: #fde68a; }
  .btn-danger { background: #fee2e2; color: #b91c1c; }
  .btn-sm { padding: 8px 14px; font-size: 0.84rem; }
  .en-sub {
    color: #475569; font-size: 0.92em; margin-top: 8px;
    background: #f8fafc; border-radius: 8px;
    border-left: 3px solid #94a3b8; padding: 7px 12px;
  }
  .opts-grid {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
    gap: 12px; margin-top: 16px;
  }
  .opt-btn {
    width: 100%; text-align: left; background: #f8fafc; border: 1.5px solid var(--border);
    border-radius: 14px; padding: 15px 18px; cursor: pointer;
    font-size: 1rem; line-height: 1.45; transition: all .15s;
    display: flex; align-items: flex-start; gap: 10px;
  }
  .opt-letter {
    background: #e2e8f0; color: #334155; font-weight: 800; font-size: 0.85rem;
    min-width: 28px; height: 28px; border-radius: 8px;
    display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
  }
  .opt-btn:hover:not(:disabled) { border-color: var(--primary); background: var(--primary-light); }
  .opt-btn.selected { border-color: var(--primary); background: #cffafe; font-weight: 700; }
  .opt-btn.selected .opt-letter { background: var(--primary); color: #fff; }
  .opt-btn.correct { border-color: var(--success); background: var(--success-bg); color: #14532d; font-weight: 700; }
  .opt-btn.correct .opt-letter { background: var(--success); color: #fff; }
  .opt-btn.wrong { border-color: var(--danger); background: var(--danger-bg); color: #7f1d1d; }
  .opt-btn.wrong .opt-letter { background: var(--danger); color: #fff; }
  .q-text { font-size: 1.12rem; line-height: 1.65; margin: 12px 0; }
  .q-nav-bar {
    display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 12px;
  }
  .q-dot {
    width: 36px; height: 36px; border-radius: 10px; border: 1.5px solid var(--border);
    background: #fff; font-weight: 700; font-size: 0.9rem; cursor: pointer;
    display: inline-flex; align-items: center; justify-content: center;
  }
  .q-dot.current { border-color: var(--primary); background: var(--primary); color: #fff; }
  .q-dot.answered { background: #e0f2fe; border-color: #38bdf8; color: #0369a1; }
  .q-dot.right { background: var(--success-bg); border-color: var(--success); color: #166534; }
  .q-dot.wrong { background: var(--danger-bg); border-color: var(--danger); color: #991b1b; }
  .hint-box {
    background: #fffbeb; border: 1px solid #fde68a; border-radius: 14px;
    padding: 16px 18px; margin-top: 14px; display: none;
  }
  .expl-box {
    background: #f0fdf4; border: 1px solid #bbf7d0; border-radius: 14px;
    padding: 18px 20px; margin-top: 16px; display: none;
  }
  .expl-grid {
    display: grid; grid-template-columns: minmax(260px, 340px) 1fr;
    gap: 18px; margin-top: 12px; align-items: start;
  }
  @media (max-width: 720px) {
    .expl-grid { grid-template-columns: 1fr; }
  }
  .three-wrap {
    position: relative; width: 100%; height: 220px; border-radius: 12px;
    background: linear-gradient(160deg, #e0f2fe, #f8fafc);
    border: 1px solid #bae6fd; overflow: hidden; cursor: grab;
    touch-action: none; -webkit-user-select: none; user-select: none;
  }
  .three-wrap:active { cursor: grabbing; }
  .three-badge {
    position: absolute; bottom: 6px; right: 8px; font-size: 0.72rem;
    background: rgba(255,255,255,0.85); color: #334155; padding: 2px 8px;
    border-radius: 999px; pointer-events: none; font-weight: 600;
  }
  .expl-steps {
    margin: 0; padding-left: 18px; font-size: 0.96rem; line-height: 1.6;
  }
  .expl-steps li { margin-bottom: 6px; }
  .lesson-block {
    background: #f8fafc; border-left: 4px solid var(--primary);
    padding: 16px 20px; border-radius: 12px; margin-bottom: 16px;
  }
  .lesson-pills {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 10px; margin-bottom: 24px;
  }
  /* Pedagogical 8-part Lesson Styles */
  .lesson-header {
    display: flex; align-items: center; gap: 16px; margin-bottom: 22px;
    padding-bottom: 16px; border-bottom: 2px solid #f1f5f9;
  }
  .lesson-icon {
    width: 56px; height: 56px; border-radius: 16px; color: #fff; font-size: 1.7rem;
    display: flex; align-items: center; justify-content: center; flex-shrink: 0;
    box-shadow: 0 4px 12px rgba(15,23,42,0.12);
  }
  .lesson-kicker {
    font-size: 0.78rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.06em; color: var(--primary);
  }
  .sec-en { font-weight: 500; font-size: 0.9rem; color: var(--muted); }
  .lesson-sec {
    background: #ffffff; border: 1px solid var(--border); border-radius: 16px;
    padding: 20px 22px; margin-bottom: 18px;
  }
  .sec-try { background: #fffbeb; border-color: #fde68a; }
  .sec-head {
    display: flex; align-items: center; gap: 10px; margin-bottom: 12px;
  }
  .sec-head h3 { margin: 0; font-size: 1.06rem; }
  .sec-num {
    width: 28px; height: 28px; border-radius: 999px; background: var(--primary); color: #fff;
    font-weight: 800; font-size: 0.85rem; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
  }
  .hook-box {
    background: #f0f9ff; border: 1px solid #bae6fd; border-radius: 12px;
    padding: 14px 16px; font-size: 1.04rem; display: flex; justify-content: space-between; align-items: flex-start; gap: 10px;
  }
  .goal-title { font-weight: 700; margin: 14px 0 6px; font-size: 0.94rem; color: #334155; }
  .goal-list { margin: 0; padding-left: 0; list-style: none; }
  .goal-list li { padding: 4px 0; font-size: 0.96rem; }
  .key-box {
    background: linear-gradient(135deg, #ecfeff, #f0fdf4); border: 1.5px solid #67e8f9;
    border-radius: 14px; padding: 16px 18px;
  }
  .key-text { font-size: 1.02rem; line-height: 1.65; display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
  .key-visual, .step-visual { margin-top: 12px; overflow-x: auto; }
  .method-list { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }
  .method-list li {
    display: flex; align-items: flex-start; gap: 12px; background: #f8fafc;
    padding: 12px 14px; border-radius: 12px; border: 1px solid #e2e8f0;
  }
  .m-num {
    width: 26px; height: 26px; border-radius: 8px; background: #e0f2fe; color: #0369a1;
    font-weight: 800; font-size: 0.85rem; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
  }
  .example-box {
    background: #f8fafc; border: 1px solid var(--border); border-radius: 14px;
    padding: 16px 18px; margin-bottom: 14px;
  }
  .ex-title { font-weight: 800; color: var(--primary-dark); margin-bottom: 8px; font-size: 1rem; }
  .ex-problem {
    background: #fff; border: 1px solid var(--border); border-radius: 12px;
    padding: 12px 14px; display: flex; justify-content: space-between; align-items: flex-start; gap: 10px;
  }
  .ex-progress { height: 6px; background: #e2e8f0; border-radius: 999px; overflow: hidden; margin: 12px 0; }
  .ex-progress > div { height: 100%; background: var(--success); transition: width .25s; }
  .steps-wrap { display: grid; gap: 10px; margin-bottom: 12px; }
  .step-row {
    display: flex; align-items: flex-start; gap: 12px; background: #fff;
    border: 1px solid #e2e8f0; border-radius: 12px; padding: 12px 14px;
  }
  .step-row.step-new { border-color: #38bdf8; box-shadow: 0 2px 10px rgba(56,189,248,0.14); }
  .step-dot {
    width: 26px; height: 26px; border-radius: 999px; background: #dcfce7; color: #166534;
    font-weight: 800; font-size: 0.84rem; display: inline-flex; align-items: center; justify-content: center; flex-shrink: 0;
  }
  .step-body { flex: 1; min-width: 0; }
  .ex-actions { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .ex-tip { font-size: 0.86rem; color: var(--muted); font-style: italic; }
  .ex-answer {
    background: #dcfce7; color: #14532d; border-radius: 10px; padding: 10px 14px; margin-bottom: 8px;
  }
  .ex-check {
    background: #f0f9ff; color: #0c4a6e; border-radius: 10px; padding: 10px 14px; margin-bottom: 10px; font-size: 0.93rem;
  }
  .hint-line {
    background: #fff; border: 1px dashed #f59e0b; border-radius: 10px; padding: 9px 12px; margin-top: 8px; font-size: 0.94rem;
  }
  .try-ok { background: #dcfce7; border: 1px solid #86efac; border-radius: 12px; padding: 12px 14px; margin-top: 12px; }
  .try-bad { background: #fee2e2; border: 1px solid #fca5a5; border-radius: 12px; padding: 12px 14px; margin-top: 12px; }
  .mistake-grid { display: grid; gap: 10px; }
  .mistake-row {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 10px; background: #f8fafc; border-radius: 12px; padding: 12px 14px; border: 1px solid var(--border);
  }
  .mk-wrong { color: #991b1b; background: #fef2f2; padding: 8px 12px; border-radius: 8px; font-size: 0.93rem; }
  .mk-fix { color: #14532d; background: #f0fdf4; padding: 8px 12px; border-radius: 8px; font-size: 0.93rem; }
  .vocab-grid {
    display: grid; grid-template-columns: repeat(auto-fill, minmax(170px, 1fr)); gap: 10px;
  }
  .vocab-item {
    background: #f8fafc; border: 1px solid var(--border); border-radius: 12px; padding: 10px 12px;
    text-align: left; cursor: pointer; display: flex; flex-direction: column; gap: 2px; position: relative;
  }
  .vocab-item:hover { border-color: var(--primary); background: var(--primary-light); }
  .vocab-item b { color: var(--primary-dark); font-size: 0.96rem; }
  .vocab-item span { color: var(--muted); font-size: 0.85rem; }
  .vocab-item i { position: absolute; top: 8px; right: 10px; font-style: normal; font-size: 0.85rem; }
  .parent-box {
    background: #faf5ff; border: 1px solid #e9d5ff; color: #581c87;
    border-radius: 14px; padding: 14px 18px; font-size: 0.94rem;
  }
  .en-details {
    margin-top: 6px; font-size: 0.88rem; color: #475569;
  }
  .en-details summary {
    cursor: pointer; color: #0369a1; font-weight: 600; font-size: 0.82rem; user-select: none;
  }
  .en-details > div, .en-details > ol {
    margin-top: 4px; background: #f8fafc; border-left: 3px solid #94a3b8;
    padding: 6px 12px; border-radius: 6px;
  }
  .tts-mini { flex-shrink: 0; padding: 5px 9px; }
  /* Visual helpers inside lessons */
  table.lt { border-collapse: collapse; margin: 6px auto; background: #fff; border-radius: 10px; overflow: hidden; }
  table.lt th, table.lt td { border: 1.5px solid #cbd5e1; padding: 7px 14px; text-align: center; font-size: 0.93rem; }
  table.lt th { background: #f1f5f9; font-weight: 700; }
  table.lt td.x { color: #dc2626; font-weight: 800; background: #fef2f2; }
  table.lt td.ok { color: #16a34a; font-weight: 800; background: #dcfce7; }
  table.lt td.new { outline: 2.5px solid #0284c7; outline-offset: -2px; }
  .chain { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 6px; margin: 6px 0; }
  .nb {
    background: #fff; border: 2px solid #7c3aed; color: #4c1d95; font-weight: 800;
    padding: 5px 12px; border-radius: 10px; font-size: 0.98rem;
  }
  .nb.hl { background: #dcfce7; border-color: #16a34a; color: #14532d; }
  .jump { color: #d97706; font-weight: 800; font-size: 0.88rem; padding: 0 2px; }
  .bars { display: grid; gap: 8px; margin: 6px 0; }
  .bar-row { display: flex; align-items: center; gap: 10px; }
  .bar-lbl { min-width: 48px; font-weight: 700; font-size: 0.9rem; }
  .bar-track { display: flex; gap: 3px; align-items: center; }
  .bar-seg {
    height: 28px; border-radius: 6px; color: #0f172a; font-weight: 800; font-size: 0.86rem;
    display: inline-flex; align-items: center; justify-content: center;
  }
  .bar-total { font-size: 0.86rem; color: #0369a1; font-weight: 700; margin-left: 58px; }
  .slot {
    background: #fdf2f8; border: 2px dashed #db2777; border-radius: 10px; padding: 6px 12px;
    display: inline-flex; flex-direction: column; align-items: center; min-width: 64px;
  }
  .slot b { font-size: 1.05rem; color: #9d174d; }
  .slot small { font-size: 0.74rem; color: #64748b; }
  .tree { display: grid; gap: 6px; justify-content: center; margin: 6px 0; }
  .tree-branch { display: flex; align-items: center; gap: 8px; }
  .leaf { background: #e0f2fe; color: #0369a1; font-weight: 800; padding: 4px 10px; border-radius: 8px; }
  .marbles { font-size: 1.35rem; text-align: center; letter-spacing: 3px; }
  .marble-note { text-align: center; font-size: 0.85rem; color: #475569; margin-top: 2px; }
  .stat-row {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 14px; margin: 16px 0 24px;
  }
  .stat-pill {
    background: #fff; border: 1px solid var(--border); border-radius: 14px;
    padding: 16px 18px; box-shadow: 0 2px 8px rgba(15,23,42,0.03);
  }
  .stat-pill .stat-val { font-size: 1.4rem; font-weight: 800; color: var(--primary); margin-top: 4px; }
  .stat-pill .stat-lbl { font-size: 0.84rem; color: var(--muted); font-weight: 600; }
  textarea.note-input {
    width: 100%; border: 1px solid var(--border); border-radius: 10px;
    padding: 10px 12px; font-family: inherit; font-size: 16px; margin-top: 8px;
  }
  select, button { -webkit-tap-highlight-color: transparent; }
  .hidden { display: none !important; }
</style>
</head>
<body>

<header>
  <div class="header-inner">
    <div class="brand">
      <h1>🎓 Luyện Toán TDN Lớp 6 — Song Ngữ (HK1 Lớp 4 → TDN)</h1>
      <p>Lộ trình thích ứng theo kết quả • Hướng dẫn giải có giọng đọc (TTS)</p>
    </div>
    <div class="controls-bar">
      <select id="lang-mode" class="pill-select" onchange="setLangMode(this.value)">
        <option value="bi">🌐 Song ngữ (VI + EN)</option>
        <option value="vi">🇻🇳 Tiếng Việt</option>
        <option value="en">🇬🇧 English</option>
      </select>
      <select id="tts-rate" class="tts-speed" title="Tốc độ đọc">
        <option value="0.82">🐢 Đọc chậm (0.8x)</option>
        <option value="0.95" selected>🔊 Tốc độ vừa (1.0x)</option>
        <option value="1.15">⚡ Đọc nhanh (1.15x)</option>
      </select>
      <button class="pill-select" onclick="stopTTS()">⏹ Dừng đọc</button>
      <span id="server-sync-badge" class="pill-select" style="cursor:pointer;" onclick="document.querySelectorAll('.nav-btn')[3].click()" title="Trạng thái đồng bộ Google Sheets Server">☁️ Chưa kết nối Server</span>
    </div>
  </div>
</header>

<div class="nav-tabs">
  <button class="nav-btn active" onclick="showTab('roadmap', this)">🗺️ Lộ trình thích ứng</button>
  <button class="nav-btn" onclick="showTab('learn', this)">📘 Học phương pháp (6 CĐ)</button>
  <button class="nav-btn" onclick="showTab('practice', this)">✏️ Luyện tập & Thi thử</button>
  <button class="nav-btn" onclick="showTab('notebook', this)">📒 Sổ tay lỗi sai & Lưu trữ</button>
</div>

<main>
  <!-- TAB 1: ADAPTIVE ROADMAP -->
  <section id="tab-roadmap" class="screen active">
    <div class="card hero-rec" id="adaptive-rec-card"></div>
    <div class="card" id="schedule-overdue-card"></div>
    <div class="stat-row" id="overall-stats"></div>
    <h2 style="margin: 18px 0 10px; font-size: 1.05rem;">📊 Tiến độ 6 Chuyên đề Toán Tư Duy (Tự động điều chỉnh theo kết quả)</h2>
    <div class="grid-2" id="topic-roadmap-grid"></div>
  </section>

  <!-- TAB 2: LEARN TIMO 4-BLOCK LESSONS -->
  <section id="tab-learn" class="screen">
    <div class="card">
      <div class="lesson-pills" id="lesson-topic-pills"></div>
      <div id="lesson-content"></div>
    </div>
  </section>

  <!-- TAB 3: PRACTICE & MOCK EXAM -->
  <section id="tab-practice" class="screen">
    <div class="card" id="practice-setup">
      <h2 style="margin-top:0;">⚙️ Chọn bài luyện tập</h2>
      <div class="grid-2">
        <div>
          <label><strong>Chuyên đề:</strong></label><br>
          <select id="sel-topic" style="width:100%;padding:9px;border-radius:8px;border:1px solid var(--border);margin-top:4px;">
            <option value="adaptive">🤖 Tự động theo Lộ trình (Ưu tiên phần yếu)</option>
            <option value="all">🎲 Tổng hợp cả 6 chuyên đề</option>
          </select>
        </div>
        <div>
          <label><strong>Cấp độ:</strong></label><br>
          <select id="sel-level" style="width:100%;padding:9px;border-radius:8px;border:1px solid var(--border);margin-top:4px;">
            <option value="adaptive">🎯 Theo cấp độ đang mở khóa của bé</option>
            <option value="1">Cấp 1: Cơ bản (HK1 Lớp 4)</option>
            <option value="2">Cấp 2: Vận dụng (Lớp 4 – 5)</option>
            <option value="3">Cấp 3: Nâng cao (Đề thi thật TDN)</option>
            <option value="all">Tất cả cấp độ</option>
          </select>
        </div>
        <div>
          <label><strong>Số câu hỏi:</strong></label><br>
          <select id="sel-count" style="width:100%;padding:9px;border-radius:8px;border:1px solid var(--border);margin-top:4px;">
            <option value="5" selected>5 câu (Buổi ngắn 15 phút)</option>
            <option value="8">8 câu (Buổi chuẩn 30 phút)</option>
            <option value="12">12 câu (Thi thử tổng hợp)</option>
          </select>
        </div>
        <div>
          <label><strong>Chế độ:</strong></label><br>
          <select id="sel-mode" style="width:100%;padding:9px;border-radius:8px;border:1px solid var(--border);margin-top:4px;">
            <option value="practice">🌱 Luyện tập (Có gợi ý + Giải thích ngay)</option>
            <option value="exam">⏱️ Thi thử bấm giờ (20 phút)</option>
          </select>
        </div>
      </div>
      <div style="margin-top:16px;">
        <button class="btn btn-primary" onclick="startQuiz()">🚀 Bắt đầu làm bài</button>
      </div>
    </div>

    <div id="quiz-area" class="hidden">
      <div class="card" style="padding:18px 24px;">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
          <div>
            <strong id="quiz-progress-text" style="font-size:1.05rem;">Câu 1/5</strong>
            <span id="quiz-timer" style="margin-left:12px;font-weight:700;color:var(--danger);"></span>
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button class="btn btn-outline btn-sm" id="btn-toggle-all" onclick="toggleShowAll()">📋 Xem tất cả</button>
            <button class="btn btn-outline btn-sm" onclick="exitQuiz()">↩ Thoát</button>
          </div>
        </div>
        <div class="q-nav-bar" id="quiz-nav-dots"></div>
      </div>
      <div id="quiz-questions-container"></div>
      <div id="quiz-pager" class="card" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;padding:18px 24px;">
        <button class="btn btn-outline" id="btn-prev-q" onclick="moveQuestion(-1)">⬅️ Câu trước</button>
        <button class="btn btn-primary" onclick="finishQuiz()">✅ Nộp bài & Cập nhật Lộ trình</button>
        <button class="btn btn-outline" id="btn-next-q" onclick="moveQuestion(1)">Câu sau ➡️</button>
      </div>
      <div id="quiz-submit-bar" class="hidden"></div>
      <div id="quiz-summary" class="card hidden"></div>
    </div>
  </section>

  <!-- TAB 4: ERROR NOTEBOOK & STORAGE -->
  <section id="tab-notebook" class="screen">
    <div class="card" id="server-config-card">
      <h2 style="margin-top:0;">☁️ Lưu tiến độ & Bài trễ hạn lên Google Sheets Server</h2>
      <p style="color:var(--muted);font-size:0.92rem;">Kết nối với Google Sheets (Apps Script) để lưu toàn bộ kết quả, tiến độ và số bài trễ hạn lên Server — đồng bộ tự động giữa iPad mini, máy Mac và điện thoại của ba mẹ.</p>
      <div class="grid-2" style="margin-bottom:12px;">
        <div>
          <label><strong>Google Apps Script Web App URL:</strong></label><br>
          <input id="inp-server-url" type="url" placeholder="https://script.google.com/macros/s/.../exec"
            style="width:100%;padding:10px 12px;border-radius:10px;border:1px solid var(--border);font-size:16px;margin-top:4px;">
        </div>
        <div>
          <label><strong>Mã học sinh (Student ID):</strong></label><br>
          <input id="inp-student-id" type="text" placeholder="puchi-g4"
            style="width:100%;padding:10px 12px;border-radius:10px;border:1px solid var(--border);font-size:16px;margin-top:4px;">
        </div>
      </div>
      <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
        <button class="btn btn-primary btn-sm" onclick="saveServerConfig()">💾 Lưu kết nối & Đồng bộ lên Server</button>
        <button class="btn btn-outline btn-sm" onclick="loadFromServer(false)">⬇️ Tải tiến độ từ Server về máy</button>
        <span id="server-msg" style="font-size:0.86rem;color:var(--muted);"></span>
      </div>
    </div>
    <div class="card">
      <h2 style="margin-top:0;">💾 Sao lưu dự phòng (.json)</h2>
      <p style="color:var(--muted);font-size:0.9rem;">Lộ trình học của bé được tự động lưu trên trình duyệt này. Ba mẹ có thể xuất file dự phòng hoặc chuyển sang máy khác (iPad/Laptop).</p>
      <div style="display:flex;flex-wrap:wrap;gap:10px;">
        <button class="btn btn-primary btn-sm" onclick="exportProgress()">⬇️ Tải file Lộ trình (.json)</button>
        <label class="btn btn-outline btn-sm" style="cursor:pointer;">
          ⬆️ Nhập file Lộ trình
          <input type="file" accept=".json" style="display:none;" onchange="importProgress(event)">
        </label>
        <button class="btn btn-danger btn-sm" onclick="resetProgress()">🗑️ Đặt lại lộ trình ban đầu</button>
      </div>
    </div>
    <div class="card">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;">
        <h2 style="margin:0;">📒 Sổ tay lỗi sai (<span id="wrong-count">0</span> câu)</h2>
        <button class="btn btn-primary btn-sm" id="btn-retry-wrong" onclick="startWrongRetry()">🔁 Làm lại các câu đã sai</button>
      </div>
      <div id="wrong-list" style="margin-top:12px;"></div>
    </div>
    <div class="card">
      <h2 style="margin-top:0;">🕒 Lịch sử các buổi học</h2>
      <div id="history-list"></div>
    </div>
  </section>
</main>

<script>
const TOPICS = __TOPICS_JSON__;
const QB = __QB_JSON__;

const STORAGE_KEY = 'tdn_math_g4_adaptive_v1';
const SERVER_CFG_KEY = 'tdn_server_config_v1';

function todayStr() {
  return new Date().toISOString().slice(0, 10);
}

function defaultState() {
  const topics = {};
  TOPICS.forEach(t => {
    topics[t.id] = { unlockedLevel: 1, attempts: 0, correct: 0, mastery: 0, needsReview: false };
  });
  return {
    gradePhase: 'HK1 Lớp 4 — Xây nền tảng',
    langMode: 'bi',
    schedule: { startDate: todayStr(), sessionsPerWeek: 2 },
    topics,
    wrongIds: [],
    wrongNotes: {},
    history: []
  };
}

let state = loadState();
let serverConfig = loadServerConfig();
let currentLessonId = 'c1';
let quizSession = null;
let timerInterval = null;

function loadServerConfig() {
  try {
    const raw = localStorage.getItem(SERVER_CFG_KEY);
    if (!raw) return { url: '', studentId: 'puchi-g4' };
    const p = JSON.parse(raw);
    return { url: p.url || '', studentId: p.studentId || 'puchi-g4' };
  } catch (e) {
    return { url: '', studentId: 'puchi-g4' };
  }
}

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return defaultState();
    const parsed = JSON.parse(raw);
    const def = defaultState();
    return {
      ...def,
      ...parsed,
      schedule: { ...def.schedule, ...(parsed.schedule || {}) },
      topics: { ...def.topics, ...(parsed.topics || {}) }
    };
  } catch (e) {
    return defaultState();
  }
}

function saveState(syncNow = false, newSession = null) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  if (syncNow && serverConfig.url) {
    syncToServer(newSession);
  }
}

function computeScheduleStats() {
  const start = new Date((state.schedule && state.schedule.startDate) || todayStr());
  const now = new Date();
  const diffDays = Math.max(0, Math.floor((now - start) / 86400000));
  const perWeek = Math.max(1, parseInt((state.schedule && state.schedule.sessionsPerWeek) || 2, 10));
  // Expected sessions: at least 1 if started, growing by perWeek every 7 days
  const expectedSessions = Math.max(1, Math.floor(((diffDays + 1) * perWeek) / 7));
  const completedSessions = state.history.length;
  const overdueCount = Math.max(0, expectedSessions - completedSessions);

  let totalAttempts = 0, totalCorrect = 0;
  TOPICS.forEach(t => {
    totalAttempts += state.topics[t.id].attempts;
    totalCorrect += state.topics[t.id].correct;
  });
  const accuracyPct = totalAttempts ? Math.round(totalCorrect * 100 / totalAttempts) : 0;

  return { diffDays, perWeek, expectedSessions, completedSessions, overdueCount, accuracyPct };
}

function setSyncBadge(text, bg = '') {
  const el = document.getElementById('server-sync-badge');
  if (!el) return;
  el.textContent = text;
  if (bg) el.style.background = bg;
  else el.style.background = '';
}

async function syncToServer(newSession = null) {
  if (!serverConfig.url) {
    setSyncBadge('☁️ Chưa kết nối Server');
    return;
  }
  setSyncBadge('⏳ Đang lưu Server...');
  const stats = computeScheduleStats();
  try {
    const res = await fetch(serverConfig.url, {
      method: 'POST',
      headers: { 'Content-Type': 'text/plain;charset=utf-8' },
      body: JSON.stringify({
        studentId: serverConfig.studentId || 'puchi-g4',
        state,
        stats,
        newSession
      })
    });
    const data = await res.json();
    if (data && data.ok) {
      setSyncBadge('☁️ Đã lưu Server', 'rgba(22,163,74,0.45)');
      const msgEl = document.getElementById('server-msg');
      if (msgEl) msgEl.textContent = `✅ Đã đồng bộ lên Google Sheets lúc ${data.savedAt || ''}`;
    } else {
      setSyncBadge('⚠️ Lỗi lưu Server', 'rgba(220,38,38,0.45)');
    }
  } catch (err) {
    setSyncBadge('⚠️ Lỗi mạng Server', 'rgba(217,119,6,0.45)');
  }
}

async function loadFromServer(silent = false) {
  if (!serverConfig.url) {
    setSyncBadge('☁️ Chưa kết nối Server');
    return;
  }
  setSyncBadge('⏳ Đang tải từ Server...');
  try {
    const sep = serverConfig.url.includes('?') ? '&' : '?';
    const url = `${serverConfig.url}${sep}studentId=${encodeURIComponent(serverConfig.studentId || 'puchi-g4')}`;
    const res = await fetch(url);
    const data = await res.json();
    if (data && data.ok && data.found && data.state && data.state.topics) {
      const def = defaultState();
      state = {
        ...def,
        ...data.state,
        schedule: { ...def.schedule, ...(data.state.schedule || {}) },
        topics: { ...def.topics, ...(data.state.topics || {}) }
      };
      localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
      renderAll();
      setSyncBadge('☁️ Đã đồng bộ Server', 'rgba(22,163,74,0.45)');
      const msgEl = document.getElementById('server-msg');
      if (msgEl) msgEl.textContent = `✅ Đã tải tiến độ từ Server (cập nhật: ${data.updatedAt || ''})`;
      if (!silent) alert('Đã tải tiến độ mới nhất từ Google Sheets Server!');
    } else if (data && data.ok && !data.found) {
      setSyncBadge('☁️ Server sẵn sàng');
      if (!silent) alert('Chưa có dữ liệu trên Server cho mã học sinh này. Hãy bấm Lưu & Đồng bộ lên Server.');
    }
  } catch (err) {
    setSyncBadge('⚠️ Không tải được Server', 'rgba(217,119,6,0.45)');
    if (!silent) alert('Không kết nối được tới Google Sheets URL.');
  }
}

function saveServerConfig() {
  const url = (document.getElementById('inp-server-url').value || '').trim();
  const studentId = (document.getElementById('inp-student-id').value || 'puchi-g4').trim();
  serverConfig = { url, studentId };
  localStorage.setItem(SERVER_CFG_KEY, JSON.stringify(serverConfig));
  if (url) {
    syncToServer(null);
  } else {
    setSyncBadge('☁️ Chưa kết nối Server');
  }
}

function saveScheduleSettings() {
  const sd = document.getElementById('inp-start-date').value;
  const spw = parseInt(document.getElementById('inp-sessions-week').value, 10) || 2;
  state.schedule = { startDate: sd || todayStr(), sessionsPerWeek: spw };
  saveState(true, null);
  renderRoadmap();
}

function setLangMode(mode) {
  state.langMode = mode;
  saveState();
  renderAll();
}

// ==================== TEXT-TO-SPEECH (BROWSER DEFAULT) ====================
function cleanTextForSpeech(html, lang) {
  const tmp = document.createElement('div');
  tmp.innerHTML = html.replace(/<svg[\s\S]*?<\/svg>/gi, ' ');
  let txt = tmp.textContent || tmp.innerText || '';
  if (lang === 'vi') {
    txt = txt
      .replace(/×/g, ' nhân ')
      .replace(/÷/g, ' chia ')
      .replace(/=/g, ' bằng ')
      .replace(/→/g, ' suy ra ')
      .replace(/cm²/g, ' xăng ti mét vuông ')
      .replace(/dm²/g, ' đề xi mét vuông ');
  } else {
    txt = txt
      .replace(/×/g, ' times ')
      .replace(/÷/g, ' divided by ')
      .replace(/=/g, ' equals ')
      .replace(/→/g, ' therefore ');
  }
  return txt.replace(/\s+/g, ' ').trim();
}

function speakText(text, langCode) {
  if (!('speechSynthesis' in window)) {
    alert('Trình duyệt của bạn chưa hỗ trợ Text-to-Speech.');
    return;
  }
  window.speechSynthesis.cancel();
  const cleaned = cleanTextForSpeech(text, langCode.startsWith('vi') ? 'vi' : 'en');
  if (!cleaned) return;
  const utter = new SpeechSynthesisUtterance(cleaned);
  utter.lang = langCode;
  utter.rate = parseFloat(document.getElementById('tts-rate').value || '0.95');
  const voices = window.speechSynthesis.getVoices();
  const match = voices.find(v => v.lang && v.lang.toLowerCase().startsWith(langCode.slice(0,2).toLowerCase()));
  if (match) utter.voice = match;
  window.speechSynthesis.speak(utter);
}

function speakBilingual(viText, enText) {
  const mode = state.langMode;
  if (mode === 'en') {
    speakText(enText, 'en-US');
  } else if (mode === 'vi') {
    speakText(viText, 'vi-VN');
  } else {
    // Bilingual: speak Vietnamese first, then English if available
    if (!('speechSynthesis' in window)) return;
    window.speechSynthesis.cancel();
    const rate = parseFloat(document.getElementById('tts-rate').value || '0.95');
    const voices = window.speechSynthesis.getVoices();
    const u1 = new SpeechSynthesisUtterance(cleanTextForSpeech(viText, 'vi'));
    u1.lang = 'vi-VN'; u1.rate = rate;
    const vVi = voices.find(v => v.lang && v.lang.toLowerCase().startsWith('vi'));
    if (vVi) u1.voice = vVi;

    const u2 = new SpeechSynthesisUtterance(cleanTextForSpeech(enText, 'en'));
    u2.lang = 'en-US'; u2.rate = rate;
    const vEn = voices.find(v => v.lang && v.lang.toLowerCase().startsWith('en'));
    if (vEn) u2.voice = vEn;

    window.speechSynthesis.speak(u1);
    window.speechSynthesis.speak(u2);
  }
}

function stopTTS() {
  if ('speechSynthesis' in window) window.speechSynthesis.cancel();
}

// ==================== BILINGUAL RENDER HELPER ====================
function renderBi(vi, en) {
  if (state.langMode === 'vi') return `<span>${vi}</span>`;
  if (state.langMode === 'en') return `<span>${en}</span>`;
  return `<div>${vi}</div><div class="en-sub">${en}</div>`;
}

// ==================== NAVIGATION ====================
function showTab(tabId, btn) {
  stopTTS();
  document.querySelectorAll('.screen').forEach(s => s.classList.remove('active'));
  document.getElementById('tab-' + tabId).classList.add('active');
  document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
  if (btn) btn.classList.add('active');
  renderAll();
}

// ==================== ADAPTIVE ENGINE ====================
function getAdaptiveRecommendation() {
  // Priority 1: Wrong questions waiting in notebook
  if (state.wrongIds.length >= 3) {
    return {
      type: 'review_wrong',
      topicId: null,
      level: 1,
      title_vi: `Ôn lại ${state.wrongIds.length} câu trong Sổ tay lỗi sai`,
      title_en: `Review ${state.wrongIds.length} missed questions in Error Notebook`,
      reason_vi: 'Bé đang có một số câu làm sai. Ôn lại giúp bé nhớ chắc phương pháp trước khi qua bài mới.',
      reason_en: 'Reviewing missed questions reinforces core methods before advancing.',
      actionLabel: '🔁 Ôn câu sai ngay'
    };
  }
  // Priority 2: Topic flagged needsReview
  const weak = TOPICS.find(t => state.topics[t.id].needsReview);
  if (weak) {
    const st = state.topics[weak.id];
    return {
      type: 'reinforce',
      topicId: weak.id,
      level: 1,
      title_vi: `Củng cố: ${weak.title_vi} (Cấp ${st.unlockedLevel})`,
      title_en: `Reinforce: ${weak.title_en} (Level ${st.unlockedLevel})`,
      reason_vi: 'Kết quả gần đây ở chuyên đề này dưới 60%. Hệ thống điều chỉnh cho bé làm lại mức Cơ bản kèm gợi ý Đọc – Lọc – Vẽ.',
      reason_en: 'Recent accuracy was below 60%. Let us reinforce the basics with step-by-step hints.',
      actionLabel: '✏️ Luyện củng cố ngay'
    };
  }
  // Priority 3: Next topic in HK1 Grade 4 order with low attempts or <80% mastery
  const nextTopic = TOPICS.find(t => state.topics[t.id].attempts < 3 || state.topics[t.id].mastery < 80) || TOPICS[0];
  const st = state.topics[nextTopic.id];
  return {
    type: 'advance',
    topicId: nextTopic.id,
    level: st.unlockedLevel,
    title_vi: `Bài học tiếp theo: ${nextTopic.title_vi} (Cấp ${st.unlockedLevel})`,
    title_en: `Next Lesson: ${nextTopic.title_en} (Level ${st.unlockedLevel})`,
    reason_vi: st.unlockedLevel === 1
      ? 'Phù hợp trình độ HK1 Lớp 4. Bé làm 5 câu Cấp 1 đạt từ 80% trở lên để mở khóa Cấp 2!'
      : `Bé đã mở khóa Cấp ${st.unlockedLevel}! Tiếp tục luyện để chinh phục đề thi thật Trần Đại Nghĩa.`,
    reason_en: `Tailored to your current progress. Score 80%+ to unlock the next level!`,
    actionLabel: '🚀 Bắt đầu buổi học (5 câu)'
  };
}

function startRecommendedSession() {
  const rec = getAdaptiveRecommendation();
  if (rec.type === 'review_wrong') {
    startWrongRetry();
    return;
  }
  document.querySelectorAll('.nav-btn')[2].click();
  document.getElementById('sel-topic').value = rec.topicId;
  document.getElementById('sel-level').value = String(rec.level);
  document.getElementById('sel-count').value = '5';
  document.getElementById('sel-mode').value = 'practice';
  startQuiz();
}

// ==================== RENDER ALL ====================
function renderAll() {
  document.getElementById('lang-mode').value = state.langMode;
  renderRoadmap();
  renderLessons();
  renderPracticeDropdowns();
  renderNotebook();
}

function renderRoadmap() {
  const rec = getAdaptiveRecommendation();
  const recCard = document.getElementById('adaptive-rec-card');
  recCard.innerHTML = `
    <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:12px;">
      <div>
        <span class="badge badge-lv1">🎯 Lộ trình đề xuất hôm nay (${state.gradePhase})</span>
        <h2 style="margin:8px 0 6px;">${renderBi(rec.title_vi, rec.title_en)}</h2>
        <div style="color:#334155;font-size:0.92rem;">${renderBi(rec.reason_vi, rec.reason_en)}</div>
      </div>
      <button class="btn btn-primary" onclick="startRecommendedSession()">${rec.actionLabel}</button>
    </div>
  `;

  const sched = computeScheduleStats();
  const schedCard = document.getElementById('schedule-overdue-card');
  const overdueBadge = sched.overdueCount > 0
    ? `<span class="badge badge-warn" style="font-size:0.88rem;padding:6px 14px;">⚠️ Đang trễ ${sched.overdueCount} buổi học</span>`
    : `<span class="badge badge-lv1" style="font-size:0.88rem;padding:6px 14px;">✅ Đúng tiến độ (0 bài trễ)</span>`;

  schedCard.innerHTML = `
    <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;">
      <div>
        <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
          <strong style="font-size:1.05rem;">⏰ Theo dõi Lịch học & Bài trễ hạn</strong>
          ${overdueBadge}
        </div>
        <div style="color:var(--muted);font-size:0.9rem;margin-top:6px;">
          Mục tiêu: <strong>${sched.perWeek} buổi/tuần</strong> • Dự kiến đến hôm nay: <strong>${sched.expectedSessions} buổi</strong> • Đã hoàn thành: <strong>${sched.completedSessions} buổi</strong>
        </div>
      </div>
      <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
        <label style="font-size:0.82rem;color:var(--muted);">Ngày bắt đầu:
          <input id="inp-start-date" type="date" value="${state.schedule.startDate}" onchange="saveScheduleSettings()"
            style="padding:5px 8px;border:1px solid var(--border);border-radius:8px;font-size:0.85rem;">
        </label>
        <label style="font-size:0.82rem;color:var(--muted);">Buổi/tuần:
          <select id="inp-sessions-week" onchange="saveScheduleSettings()"
            style="padding:5px 8px;border:1px solid var(--border);border-radius:8px;font-size:0.85rem;">
            <option value="2" ${sched.perWeek === 2 ? 'selected' : ''}>2 buổi/tuần</option>
            <option value="3" ${sched.perWeek === 3 ? 'selected' : ''}>3 buổi/tuần</option>
            <option value="4" ${sched.perWeek === 4 ? 'selected' : ''}>4 buổi/tuần</option>
            <option value="5" ${sched.perWeek === 5 ? 'selected' : ''}>5 buổi/tuần</option>
          </select>
        </label>
        ${sched.overdueCount > 0 ? `<button class="btn btn-primary btn-sm" onclick="startRecommendedSession()">🚀 Học bù ngay</button>` : ''}
      </div>
    </div>
  `;

  let totalAttempts = 0, totalCorrect = 0, unlockedSum = 0;
  TOPICS.forEach(t => {
    totalAttempts += state.topics[t.id].attempts;
    totalCorrect += state.topics[t.id].correct;
    unlockedSum += state.topics[t.id].unlockedLevel;
  });
  const acc = totalAttempts ? Math.round(totalCorrect * 100 / totalAttempts) : 0;
  document.getElementById('overall-stats').innerHTML = `
    <div class="stat-pill"><div class="stat-lbl">📝 Số câu đã làm</div><div class="stat-val">${totalAttempts} câu</div></div>
    <div class="stat-pill"><div class="stat-lbl">✅ Tỷ lệ chính xác</div><div class="stat-val">${acc}%</div></div>
    <div class="stat-pill"><div class="stat-lbl">⏰ Bài học trễ hạn</div><div class="stat-val" style="color:${sched.overdueCount > 0 ? 'var(--danger)' : 'var(--success)'};">${sched.overdueCount} buổi</div></div>
    <div class="stat-pill"><div class="stat-lbl">🔓 Cấp độ mở khóa</div><div class="stat-val">${unlockedSum} / ${TOPICS.length * 3}</div></div>
  `;

  const grid = document.getElementById('topic-roadmap-grid');
  grid.innerHTML = TOPICS.map(t => {
    const st = state.topics[t.id];
    const lvClass = st.unlockedLevel === 1 ? 'badge-lv1' : (st.unlockedLevel === 2 ? 'badge-lv2' : 'badge-lv3');
    const lvName = st.unlockedLevel === 1 ? 'Cấp 1: HK1 Lớp 4' : (st.unlockedLevel === 2 ? 'Cấp 2: Vận dụng' : 'Cấp 3: Đề TDN');
    const warnHtml = st.needsReview ? `<span class="badge badge-warn">⚠️ Cần củng cố</span>` : '';
    return `
      <div class="topic-card">
        <div>
          <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;flex-wrap:wrap;">
            <strong>${t.icon} CĐ ${t.num}: ${t.title_vi}</strong>
            <span class="badge ${lvClass}">${lvName}</span>
          </div>
          <div style="font-size:0.82rem;color:var(--muted);margin-top:2px;">${t.title_en} ${warnHtml}</div>
          <div class="prog-bar"><div class="prog-fill" style="width:${st.mastery}%;background:${t.color};"></div></div>
          <div style="font-size:0.8rem;color:var(--muted);">Mức độ thành thạo: <strong>${st.mastery}%</strong> (${st.correct}/${st.attempts} câu đúng)</div>
        </div>
        <div style="display:flex;gap:8px;margin-top:12px;flex-wrap:wrap;">
          <button class="btn btn-outline btn-sm" onclick="openTopicLesson('${t.id}')">📘 Học lý thuyết</button>
          <button class="btn btn-primary btn-sm" onclick="quickPracticeTopic('${t.id}')">✏️ Luyện Cấp ${st.unlockedLevel}</button>
        </div>
      </div>
    `;
  }).join('');
}

function openTopicLesson(topicId) {
  currentLessonId = topicId;
  document.querySelectorAll('.nav-btn')[1].click();
}

function quickPracticeTopic(topicId) {
  document.querySelectorAll('.nav-btn')[2].click();
  document.getElementById('sel-topic').value = topicId;
  document.getElementById('sel-level').value = String(state.topics[topicId].unlockedLevel);
  document.getElementById('sel-count').value = '5';
  document.getElementById('sel-mode').value = 'practice';
  startQuiz();
}

// ==================== TAB 2: LESSONS ====================
function renderLessons() {
  const pills = document.getElementById('lesson-topic-pills');
  pills.innerHTML = TOPICS.map(t => `
    <button class="btn btn-sm ${t.id === currentLessonId ? 'btn-primary' : 'btn-outline'}"
      onclick="currentLessonId='${t.id}';renderLessons();stopTTS();">
      ${t.icon} CĐ ${t.num}: ${t.title_vi}
    </button>
  `).join('');

  const t = TOPICS.find(x => x.id === currentLessonId);
  const D = t.lesson;
  const tid = t.id;
  const isEn = state.langMode === 'en';
  const H = (vi, en) => isEn ? en : (state.langMode === 'bi' ? `${vi} <span class="sec-en">· ${en}</span>` : vi);
  const tts = (part, i, j) => `<button class="btn btn-tts btn-sm tts-mini" title="Nghe đọc" onclick="speakLessonPart('${tid}','${part}',${i},${j})">🔊</button>`;
  const sec = (num, icon, vi, en, body, extraCls = '') => `
    <section class="lesson-sec ${extraCls}">
      <div class="sec-head"><span class="sec-num">${num}</span><h3>${icon} ${H(vi, en)}</h3></div>
      ${body}
    </section>`;

  // ① Hook + goals
  const goalsHtml = `<ul class="goal-list">${D.goals.map(g => `<li>🎯 ${LT(g)}</li>`).join('')}</ul>${enListDetails(D.goals)}`;
  const s1 = sec(1, '🎬', 'Khởi động', 'Warm-up', `
    <div class="hook-box"><div>${LT(D.hook)}</div>${tts('hook', 0, 0)}</div>
    ${enDetails(D.hook)}
    <div class="goal-title">${isEn ? 'After this lesson you can:' : 'Sau bài này con sẽ:'}</div>
    ${goalsHtml}`);

  // ② Key idea
  const s2 = sec(2, '💡', 'Bí kíp chính', 'Key idea', `
    <div class="key-box">
      <div class="key-text"><div>${LT(D.key)}</div>${tts('key', 0, 0)}</div>
      ${D.key_visual ? `<div class="key-visual">${D.key_visual}</div>` : ''}
    </div>
    ${enDetails(D.key)}`);

  // ③ Method steps
  const s3 = sec(3, '🪜', 'Các bước làm bài', 'Step-by-step method', `
    <ol class="method-list">${D.method.map((m, i) => `<li><span class="m-num">${i + 1}</span><div>${LT(m)}</div></li>`).join('')}</ol>
    ${enListDetails(D.method)}`);

  // ④ Worked examples (progressive step-by-step reveal)
  const exHtml = D.examples.map((ex, i) => {
    const k = `${tid}_${i}`;
    const shown = lessonReveal[k] || 0;
    const total = ex.steps.length;
    const stepsHtml = ex.steps.slice(0, shown).map((s, j) => `
      <div class="step-row ${j === shown - 1 ? 'step-new' : ''}">
        <span class="step-dot">${j + 1}</span>
        <div class="step-body">
          <div>${LT(s)}</div>${enDetails(s)}
          ${s.visual ? `<div class="step-visual">${s.visual}</div>` : ''}
        </div>
        ${tts('step', i, j)}
      </div>`).join('');
    const done = shown >= total;
    const progress = `<div class="ex-progress"><div style="width:${Math.round(shown * 100 / total)}%"></div></div>`;
    return `
      <div class="example-box">
        <div class="ex-title">${LT(ex.title)}</div>
        <div class="ex-problem"><div>📝 ${LT(ex.problem)}</div>${tts('problem', i, 0)}</div>
        ${enDetails(ex.problem)}
        ${progress}
        <div class="steps-wrap">${stepsHtml}</div>
        ${!done ? `
          <div class="ex-actions">
            <button class="btn btn-primary btn-sm" onclick="revealStep('${tid}',${i},1)">👉 ${isEn ? 'Show step' : 'Mở bước'} ${shown + 1}/${total}</button>
            ${shown === 0
              ? `<span class="ex-tip">${isEn ? 'Think first, then open one step at a time!' : 'Con tự nghĩ thử trước, rồi bấm mở từng bước để so sánh nhé!'}</span>`
              : `<button class="btn btn-outline btn-sm" onclick="revealStep('${tid}',${i},99)">${isEn ? 'Show all' : 'Mở hết các bước'}</button>`}
          </div>` : `
          <div class="ex-answer">🎯 <b>${isEn ? 'Answer' : 'Đáp số'}:</b> ${LT(ex.answer)}</div>
          ${ex.check ? `<div class="ex-check">🔍 <b>${isEn ? 'Double-check' : 'Kiểm tra lại'}:</b> ${LT(ex.check)}${ex.check_visual ? `<div class="step-visual">${ex.check_visual}</div>` : ''}</div>` : ''}
          <button class="btn btn-outline btn-sm" onclick="revealStep('${tid}',${i},-99)">↺ ${isEn ? 'Start over' : 'Xem lại từng bước'}</button>`}
      </div>`;
  }).join('');
  const s4 = sec(4, '👀', 'Làm mẫu từng bước', 'Worked examples', exHtml);

  // ⑤ Try it right away
  const tr = D.try;
  const ts = lessonTry[tid] || { hints: 0, picked: null };
  const optLabels = isEn ? tr.opts_en : tr.opts_vi;
  const answered = ts.picked !== null;
  const optsHtml = optLabels.map((o, i) => {
    let cls = 'opt-btn';
    if (answered) {
      if (i === tr.ans) cls += ' correct';
      else if (i === ts.picked) cls += ' wrong';
    }
    return `<button class="${cls}" ${answered ? 'disabled' : ''} onclick="pickTry('${tid}',${i})"><span class="opt-letter">${String.fromCharCode(65 + i)}</span><span>${o}</span></button>`;
  }).join('');
  const hintsHtml = tr.hints.slice(0, ts.hints).map((h, i) => `<div class="hint-line">💡 <b>${isEn ? 'Hint' : 'Gợi ý'} ${i + 1}:</b> ${LT(h)}</div>`).join('');
  const s5 = sec(5, '✋', 'Con thử sức ngay', 'Your turn', `
    <div class="ex-problem"><div>${LT(tr.problem)}</div>${tts('try', 0, 0)}</div>
    ${enDetails(tr.problem)}
    ${hintsHtml}
    ${!answered && ts.hints < tr.hints.length ? `<button class="btn btn-outline btn-sm" style="margin-top:10px;" onclick="showTryHint('${tid}')">💡 ${isEn ? 'Need a hint?' : 'Cần gợi ý?'} (${ts.hints}/${tr.hints.length})</button>` : ''}
    <div class="opts-grid">${optsHtml}</div>
    ${answered ? `
      <div class="${ts.picked === tr.ans ? 'try-ok' : 'try-bad'}">
        <b>${ts.picked === tr.ans ? (isEn ? '🎉 Awesome! You nailed it!' : '🎉 Giỏi quá! Con hiểu bài rồi đấy!') : (isEn ? '💪 Almost! Read the tip below and try again.' : '💪 Chưa trúng rồi — con xem giải thích ngắn bên dưới nhé.')}</b>
        <div style="margin-top:6px;">${LT(tr.expl)}</div>
        ${tr.visual ? `<div class="step-visual">${tr.visual}</div>` : ''}
        <button class="btn btn-outline btn-sm" style="margin-top:8px;" onclick="resetTry('${tid}')">↺ ${isEn ? 'Try again' : 'Thử lại'}</button>
      </div>` : ''}`, 'sec-try');

  // ⑥ Common traps
  const s6 = sec(6, '⚠️', 'Bẫy hay gặp (Con nhớ tránh nhé!)', 'Common traps', `
    <div class="mistake-grid">${D.mistakes.map(m => `
      <div class="mistake-row">
        <div class="mk-wrong">❌ ${LT(m.wrong)}</div>
        <div class="mk-fix">✅ ${LT(m.fix)}</div>
      </div>`).join('')}</div>`);

  // ⑦ English Math Vocabulary (tap to hear pronunciation)
  const s7 = sec(7, '🔤', 'Từ khóa Toán Tiếng Anh (Chạm để nghe 🔊)', 'Math English Keywords', `
    <div class="vocab-grid">${D.vocab.map(([en, vi]) => `
      <button class="vocab-item" onclick="speakText('${en.replace(/'/g, '')}','en-US')"><b>${en}</b><span>${vi}</span><i>🔊</i></button>`).join('')}</div>`);

  // ⑧ Parent coaching tip
  const s8 = `<div class="parent-box">👨‍👩‍👧 <b>${isEn ? 'For parents' : 'Góc ba mẹ đồng hành'}:</b> ${LT(D.parent)}</div>`;

  document.getElementById('lesson-content').innerHTML = `
    <div class="lesson-header">
      <div class="lesson-icon" style="background:${t.color};">${t.icon}</div>
      <div>
        <div class="lesson-kicker">${isEn ? 'Topic' : 'Chuyên đề'} ${t.num}</div>
        <h2 style="margin:2px 0 0;">${isEn ? t.title_en : t.title_vi}</h2>
        ${state.langMode === 'bi' ? `<div class="sec-en">${t.title_en}</div>` : ''}
      </div>
    </div>
    ${s1}${s2}${s3}${s4}${s5}${s6}${s7}${s8}
    <div style="margin-top:20px;text-align:center;">
      <button class="btn btn-primary" onclick="quickPracticeTopic('${tid}')">🚀 ${isEn ? 'Practise Topic' : 'Vào luyện 5 câu Chuyên đề'} ${t.num}</button>
    </div>`;
}

// ---------- Pedagogical Lesson Interactive Helpers ----------
let lessonReveal = {};
let lessonTry = {};

function LT(obj) {
  if (!obj) return '';
  return state.langMode === 'en' ? (obj.en || obj.vi) : obj.vi;
}
function enDetails(obj) {
  if (state.langMode !== 'bi' || !obj || !obj.en) return '';
  return `<details class="en-details"><summary>🇬🇧 Xem bản Tiếng Anh (English)</summary><div>${obj.en}</div></details>`;
}
function enListDetails(list) {
  if (state.langMode !== 'bi' || !list || !list.length) return '';
  return `<details class="en-details"><summary>🇬🇧 Xem bản Tiếng Anh (English)</summary><ol style="margin:4px 0;padding-left:20px;">${list.map(x => `<li>${x.en}</li>`).join('')}</ol></details>`;
}
function revealStep(tid, i, n) {
  const k = `${tid}_${i}`;
  const total = TOPICS.find(x => x.id === tid).lesson.examples[i].steps.length;
  lessonReveal[k] = Math.max(0, Math.min(total, (lessonReveal[k] || 0) + n));
  renderLessons();
}
function showTryHint(tid) {
  const ts = lessonTry[tid] || { hints: 0, picked: null };
  ts.hints++;
  lessonTry[tid] = ts;
  renderLessons();
}
function pickTry(tid, i) {
  const ts = lessonTry[tid] || { hints: 0, picked: null };
  ts.picked = i;
  lessonTry[tid] = ts;
  renderLessons();
}
function resetTry(tid) {
  lessonTry[tid] = { hints: 0, picked: null };
  renderLessons();
}
function speakLessonPart(tid, part, i, j) {
  const D = TOPICS.find(x => x.id === tid).lesson;
  let obj = null;
  if (part === 'hook') obj = D.hook;
  else if (part === 'key') obj = D.key;
  else if (part === 'problem') obj = D.examples[i].problem;
  else if (part === 'step') obj = D.examples[i].steps[j];
  else if (part === 'try') obj = D.try.problem;
  if (obj) speakBilingual(obj.vi, obj.en);
}

// ==================== TAB 3: PRACTICE & QUIZ ====================
function renderPracticeDropdowns() {
  const sel = document.getElementById('sel-topic');
  const currentVal = sel.value;
  if (sel.options.length <= 2) {
    TOPICS.forEach(t => {
      const opt = document.createElement('option');
      opt.value = t.id;
      opt.textContent = `${t.icon} CĐ ${t.num}: ${t.title_vi}`;
      sel.appendChild(opt);
    });
  }
  if (currentVal) sel.value = currentVal;
}

function shuffle(arr) {
  const a = arr.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

function startQuiz(customQuestions) {
  stopTTS();
  let pool = [];
  let mode = document.getElementById('sel-mode').value;
  if (customQuestions) {
    pool = customQuestions;
    mode = 'practice';
  } else {
    const topicVal = document.getElementById('sel-topic').value;
    const levelVal = document.getElementById('sel-level').value;
    const count = parseInt(document.getElementById('sel-count').value, 10);

    let candidates = QB.slice();
    if (topicVal === 'adaptive') {
      const rec = getAdaptiveRecommendation();
      if (rec.topicId) {
        const prio = candidates.filter(q => q.topic === rec.topicId);
        const others = candidates.filter(q => q.topic !== rec.topicId);
        candidates = shuffle(prio).concat(shuffle(others));
      } else {
        candidates = shuffle(candidates);
      }
    } else if (topicVal !== 'all') {
      candidates = shuffle(candidates.filter(q => q.topic === topicVal));
    } else {
      candidates = shuffle(candidates);
    }

    if (levelVal === 'adaptive') {
      candidates = candidates.filter(q => q.level <= state.topics[q.topic].unlockedLevel);
    } else if (levelVal !== 'all') {
      const lv = parseInt(levelVal, 10);
      const exact = candidates.filter(q => q.level === lv);
      candidates = exact.length >= count ? exact : exact.concat(candidates.filter(q => q.level !== lv));
    }

    pool = candidates.slice(0, count);
  }

  if (!pool.length) {
    alert('Không có câu hỏi phù hợp bộ lọc.');
    return;
  }

  quizSession = {
    questions: pool,
    answers: {},
    checked: {},
    mode,
    finished: false,
    currentIdx: 0,
    showAll: false,
    secondsLeft: mode === 'exam' ? 20 * 60 : 0
  };

  document.getElementById('practice-setup').classList.add('hidden');
  document.getElementById('quiz-area').classList.remove('hidden');
  document.getElementById('quiz-summary').classList.add('hidden');
  document.getElementById('quiz-pager').classList.remove('hidden');
  document.getElementById('btn-toggle-all').textContent = '📋 Xem tất cả';

  if (timerInterval) clearInterval(timerInterval);
  if (mode === 'exam') {
    updateTimerDisplay();
    timerInterval = setInterval(() => {
      quizSession.secondsLeft--;
      updateTimerDisplay();
      if (quizSession.secondsLeft <= 0) {
        clearInterval(timerInterval);
        finishQuiz();
      }
    }, 1000);
  } else {
    document.getElementById('quiz-timer').textContent = '';
  }

  renderQuizQuestions();
}

function updateTimerDisplay() {
  const s = Math.max(0, quizSession.secondsLeft);
  const m = String(Math.floor(s / 60)).padStart(2, '0');
  const sec = String(s % 60).padStart(2, '0');
  document.getElementById('quiz-timer').textContent = `⏱️ ${m}:${sec}`;
}

function exitQuiz() {
  stopTTS();
  if (timerInterval) clearInterval(timerInterval);
  quizSession = null;
  document.getElementById('quiz-area').classList.add('hidden');
  document.getElementById('practice-setup').classList.remove('hidden');
}

function goToQuestion(idx) {
  if (!quizSession) return;
  quizSession.currentIdx = Math.max(0, Math.min(idx, quizSession.questions.length - 1));
  renderQuizQuestions();
}

function moveQuestion(delta) {
  if (!quizSession) return;
  goToQuestion(quizSession.currentIdx + delta);
}

function toggleShowAll() {
  if (!quizSession) return;
  quizSession.showAll = !quizSession.showAll;
  document.getElementById('btn-toggle-all').textContent = quizSession.showAll ? '🎯 Xem từng câu' : '📋 Xem tất cả';
  renderQuizQuestions();
}

function renderQuizQuestions() {
  const cont = document.getElementById('quiz-questions-container');
  const total = quizSession.questions.length;
  const cur = quizSession.currentIdx;
  document.getElementById('quiz-progress-text').textContent =
    quizSession.showAll
      ? `Đang xem tất cả ${total} câu (${quizSession.mode === 'exam' ? 'Thi thử' : 'Luyện tập'})`
      : `Câu ${cur + 1} / ${total} (${quizSession.mode === 'exam' ? 'Thi thử' : 'Luyện tập'})`;

  // Render question dots navigator
  const dotsEl = document.getElementById('quiz-nav-dots');
  dotsEl.innerHTML = quizSession.questions.map((q, idx) => {
    const userAns = quizSession.answers[q.id];
    const isChecked = quizSession.checked[q.id] || quizSession.finished;
    let cls = 'q-dot';
    if (!quizSession.showAll && idx === cur) cls += ' current';
    else if (isChecked) cls += (userAns === q.ans ? ' right' : ' wrong');
    else if (userAns !== undefined) cls += ' answered';
    return `<button class="${cls}" onclick="goToQuestion(${idx})">${idx + 1}</button>`;
  }).join('');

  // Update Prev/Next button states
  const btnPrev = document.getElementById('btn-prev-q');
  const btnNext = document.getElementById('btn-next-q');
  if (btnPrev && btnNext) {
    btnPrev.disabled = cur === 0 || quizSession.showAll;
    btnNext.disabled = cur === total - 1 || quizSession.showAll;
  }

  const itemsToShow = quizSession.showAll
    ? quizSession.questions.map((q, idx) => ({ q, idx }))
    : [{ q: quizSession.questions[cur], idx: cur }];

  cont.innerHTML = itemsToShow.map(({ q, idx }) => {
    const t = TOPICS.find(x => x.id === q.topic);
    const lvBadge = `<span class="badge badge-lv${q.level}">Cấp ${q.level} (${q.source})</span>`;
    const userAns = quizSession.answers[q.id];
    const isChecked = quizSession.checked[q.id] || quizSession.finished;

    const optsHtml = [0, 1, 2, 3].map(i => {
      let cls = 'opt-btn';
      if (isChecked) {
        if (i === q.ans) cls += ' correct';
        else if (userAns === i) cls += ' wrong';
      } else if (userAns === i) {
        cls += ' selected';
      }
      const label = state.langMode === 'vi' ? q.opts_vi[i]
        : (state.langMode === 'en' ? q.opts_en[i]
        : (q.opts_vi[i] === q.opts_en[i] ? q.opts_vi[i] : `${q.opts_vi[i]}<br><span style="color:#64748b;font-size:0.9em;">${q.opts_en[i]}</span>`));
      return `<button class="${cls}" ${isChecked ? 'disabled' : ''} onclick="selectOption('${q.id}', ${i})"><span class="opt-letter">${String.fromCharCode(65+i)}</span><span>${label}</span></button>`;
    }).join('');

    return `
      <div class="card" id="qcard-${q.id}">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:12px;">
          <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
            <strong style="font-size:1.05rem;">Câu ${idx + 1}</strong>
            <span style="color:var(--muted);">• ${t.icon} ${t.title_vi}</span>
            ${lvBadge}
          </div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button class="btn btn-tts btn-sm" onclick="speakQ('${q.id}')">🔊 Đọc đề</button>
            <button class="btn btn-outline btn-sm" onclick="toggleHint('${q.id}')">💡 Gợi ý Đọc–Lọc–Vẽ</button>
          </div>
        </div>
        <div class="q-text">${renderBi(q.text_vi, q.text_en)}</div>
        <div class="hint-box" id="hint-${q.id}">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
            <strong>💡 Gợi ý phân tích:</strong>
            <button class="btn btn-tts btn-sm" onclick="speakHint('${q.id}')">🔊 Nghe gợi ý</button>
          </div>
          <div style="margin-top:6px;">${renderBi(q.hint_vi, q.hint_en)}</div>
        </div>
        <div class="opts-grid">${optsHtml}</div>
        <div class="expl-box" id="expl-${q.id}" style="display:${isChecked ? 'block' : 'none'};">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;">
            <strong>✅ Hướng dẫn giải & Minh họa 3D:</strong>
            <button class="btn btn-tts btn-sm" onclick="speakExpl('${q.id}')">🔊 Nghe hướng dẫn giải (TTS)</button>
          </div>
          <div class="expl-grid">
            <div class="three-wrap" id="three-${q.id}"><span class="three-badge">🖱️ Kéo để xoay 3D</span></div>
            <div>${renderBiSteps(q.expl_vi, q.expl_en)}</div>
          </div>
        </div>
      </div>
    `;
  }).join('');
  mountAllVisible3D(itemsToShow.filter(x => quizSession.checked[x.q.id] || quizSession.finished).map(x => x.q));
}

function toBulletSteps(txt) {
  const parts = txt.replace(/([.!?])\s+/g, '$1\\n').split('\\n').map(s => s.trim()).filter(Boolean);
  if (parts.length <= 1) return `<p style="margin:0;">${txt}</p>`;
  return `<ul class="expl-steps">${parts.map(p => `<li>${p}</li>`).join('')}</ul>`;
}

function renderBiSteps(vi, en) {
  if (state.langMode === 'vi') return toBulletSteps(vi);
  if (state.langMode === 'en') return toBulletSteps(en);
  return `${toBulletSteps(vi)}<div class="en-sub">${toBulletSteps(en)}</div>`;
}

// ==================== THREE.JS 3D SOLUTION VISUALIZER ====================
let active3DScenes = [];

function disposeAll3D() {
  active3DScenes.forEach(s => {
    if (s.raf) cancelAnimationFrame(s.raf);
    if (s.renderer) {
      s.renderer.dispose();
      if (s.renderer.domElement && s.renderer.domElement.parentNode) {
        s.renderer.domElement.parentNode.removeChild(s.renderer.domElement);
      }
    }
  });
  active3DScenes = [];
}

function makeLabelSprite(text, bg = '#ffffff', fg = '#0f172a', scale = 1.1) {
  const canvas = document.createElement('canvas');
  canvas.width = 256; canvas.height = 96;
  const ctx = canvas.getContext('2d');
  ctx.fillStyle = bg;
  ctx.beginPath();
  ctx.roundRect ? ctx.roundRect(8, 12, 240, 72, 18) : ctx.fillRect(8, 12, 240, 72);
  ctx.fill();
  ctx.strokeStyle = '#94a3b8';
  ctx.lineWidth = 4;
  ctx.stroke();
  ctx.fillStyle = fg;
  ctx.font = 'bold 34px -apple-system, sans-serif';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(text, 128, 49);
  const tex = new THREE.CanvasTexture(canvas);
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true });
  const sp = new THREE.Sprite(mat);
  sp.scale.set(1.8 * scale, 0.7 * scale, 1);
  return sp;
}

function addBox(group, w, h, d, color, x, y, z, opacity = 1) {
  const geo = new THREE.BoxGeometry(w, h, d);
  const mat = new THREE.MeshStandardMaterial({
    color, roughness: 0.4, metalness: 0.05,
    transparent: opacity < 1, opacity
  });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.position.set(x, y, z);
  group.add(mesh);
  return mesh;
}

function addSphere(group, r, color, x, y, z) {
  const geo = new THREE.SphereGeometry(r, 20, 20);
  const mat = new THREE.MeshStandardMaterial({ color, roughness: 0.3, metalness: 0.1 });
  const mesh = new THREE.Mesh(geo, mat);
  mesh.position.set(x, y, z);
  group.add(mesh);
  return mesh;
}

function populate3DGroup(group, q) {
  const id = q.id;
  if (id === 'c1_1') {
    // 3 boxes: Red(Orange), Blue(Mango), Yellow(Apple)
    addBox(group, 1.1, 0.9, 1.1, 0xef4444, -1.6, 0, 0);
    addBox(group, 1.1, 0.9, 1.1, 0x3b82f6, 0, 0, 0);
    addBox(group, 1.1, 0.9, 1.1, 0xeab308, 1.6, 0, 0);
    addSphere(group, 0.32, 0xf97316, -1.6, 0.75, 0);
    addSphere(group, 0.32, 0x22c55e, 0, 0.75, 0);
    addSphere(group, 0.32, 0xdc2626, 1.6, 0.75, 0);
    const l1 = makeLabelSprite('Đỏ: Cam', '#fee2e2', '#991b1b', 0.85); l1.position.set(-1.6, 1.45, 0);
    const l2 = makeLabelSprite('Xanh: Xoài', '#dbeafe', '#1e40af', 0.85); l2.position.set(0, 1.45, 0);
    const l3 = makeLabelSprite('Vàng: Táo', '#fef9c3', '#854d0e', 0.85); l3.position.set(1.6, 1.45, 0);
    group.add(l1, l2, l3);
  } else if (['c1_2', 'c1_3', 'c1_7', 'c1_8'].includes(id)) {
    // Ranked podium / heights
    const heights = id === 'c1_8' ? [1.7, 1.4, 1.0, 0.6] : [1.8, 1.3, 0.8];
    const colors = [0x0e7490, 0x3b82f6, 0x8b5cf6, 0xf59e0b];
    const labels = id === 'c1_2' ? ['1. An', '2. Bình', '3. Chi']
      : id === 'c1_3' ? ['Nam', 'Minh', 'Hùng']
      : id === 'c1_8' ? ['14. Bình', '15. An', '16', '17 (Cuối)']
      : ['1. C', '2. D', '3. A', '4. B'];
    heights.forEach((h, i) => {
      const x = (i - (heights.length - 1) / 2) * 1.25;
      addBox(group, 0.85, h, 0.85, colors[i % colors.length], x, h / 2 - 0.8, 0);
      const sp = makeLabelSprite(labels[i], '#ffffff', '#0f172a', 0.78);
      sp.position.set(x, h - 0.3, 0);
      group.add(sp);
    });
  } else if (id === 'c1_4') {
    // 8 blue vs 4 red marbles
    for (let i = 0; i < 8; i++) addSphere(group, 0.22, 0x2563eb, -1.7 + (i % 4) * 0.5, i < 4 ? 0.25 : -0.25, 0.3);
    for (let i = 0; i < 4; i++) addSphere(group, 0.22, 0xdc2626, 0.7 + (i % 2) * 0.55, i < 2 ? 0.25 : -0.25, 0.3);
    const l1 = makeLabelSprite('Xanh: 8', '#dbeafe', '#1e40af', 0.9); l1.position.set(-1.0, 1.0, 0);
    const l2 = makeLabelSprite('Đỏ: 4', '#fee2e2', '#991b1b', 0.9); l2.position.set(1.0, 1.0, 0);
    group.add(l1, l2);
  } else if (q.topic === 'c1') {
    // Contradiction / Equivalence blocks
    addBox(group, 1.5, 0.9, 0.5, 0xef4444, -1.1, 0.3, 0);
    addBox(group, 1.5, 0.9, 0.5, 0x22c55e, 1.1, 0.3, 0);
    const l1 = makeLabelSprite(id === 'c1_9' ? '2 Bút bi' : 'Mâu thuẫn (1 Đúng)', '#fee2e2', '#991b1b', 0.85); l1.position.set(-1.1, 1.15, 0);
    const l2 = makeLabelSprite(id === 'c1_9' ? '= 5 Bút chì' : 'Còn lại = Sai', '#dcfce7', '#166534', 0.85); l2.position.set(1.1, 1.15, 0);
    group.add(l1, l2);
  } else if (id === 'c2_5') {
    // 3D Toothpick Triangles (1, 2, 3...)
    const mat = new THREE.MeshStandardMaterial({ color: 0xf59e0b, roughness: 0.4 });
    const makeRod = (x1, y1, x2, y2) => {
      const dx = x2 - x1, dy = y2 - y1, len = Math.hypot(dx, dy);
      const geo = new THREE.CylinderGeometry(0.06, 0.06, len, 10);
      const m = new THREE.Mesh(geo, mat);
      m.position.set((x1 + x2) / 2, (y1 + y2) / 2, 0);
      m.rotation.z = Math.atan2(dy, dx) - Math.PI / 2;
      group.add(m);
    };
    for (let k = 0; k < 3; k++) {
      const x0 = -1.8 + k * 1.1;
      makeRod(x0, -0.5, x0 + 1.1, -0.5);
      makeRod(x0, -0.5, x0 + 0.55, 0.55);
      makeRod(x0 + 0.55, 0.55, x0 + 1.1, -0.5);
    }
    const sp = makeLabelSprite('+2 que / hình', '#fef3c7', '#92400e', 0.95);
    sp.position.set(0, 1.25, 0);
    group.add(sp);
  } else if (id === 'c2_8') {
    // Hexagonal soda cans
    const cGeo = new THREE.CylinderGeometry(0.24, 0.24, 0.65, 16);
    const cMat1 = new THREE.MeshStandardMaterial({ color: 0xef4444 });
    const cMat2 = new THREE.MeshStandardMaterial({ color: 0x3b82f6 });
    group.add(new THREE.Mesh(cGeo, cMat1));
    for (let a = 0; a < 6; a++) {
      const ang = (a * Math.PI) / 3;
      const m = new THREE.Mesh(cGeo, cMat2);
      m.position.set(Math.cos(ang) * 0.62, 0, Math.sin(ang) * 0.62);
      group.add(m);
    }
    const sp = makeLabelSprite('1 → 7 → 19 → 37 → 61', '#fee2e2', '#991b1b', 1.0);
    sp.position.set(0, 1.1, 0);
    group.add(sp);
  } else if (q.topic === 'c2') {
    // Ascending sequence bars
    const vals = id === 'c2_2' ? [2, 5, 10, 17, 26] : id === 'c2_3' ? [1, 1, 2, 3, 5, 8] : [3, 7, 11, 15, 19];
    const maxV = Math.max(...vals);
    vals.forEach((v, i) => {
      const h = 0.4 + (v / maxV) * 1.6;
      const x = (i - (vals.length - 1) / 2) * 0.95;
      addBox(group, 0.6, h, 0.6, 0x7c3aed, x, h / 2 - 0.9, 0);
      const sp = makeLabelSprite(String(v), '#ede9fe', '#5b21b6', 0.65);
      sp.position.set(x, h - 0.55, 0);
      group.add(sp);
    });
  } else if (id === 'c3_5') {
    // 3D Water Tank
    addBox(group, 2.0, 2.0, 1.4, 0x94a3b8, 0, 0, 0, 0.25);
    addBox(group, 1.9, 0.65, 1.3, 0x0284c7, 0, -0.62, 0, 0.85);
    const l1 = makeLabelSprite('Còn lại: 18 lít (3/10)', '#e0f2fe', '#0369a1', 0.95);
    l1.position.set(0, 1.35, 0);
    group.add(l1);
  } else if (q.topic === 'c3') {
    // 3D Bar Model comparison (parts)
    const topParts = id === 'c3_4' ? 3 : 4;
    const botParts = id === 'c3_4' ? 4 : 2;
    for (let i = 0; i < topParts; i++) addBox(group, 0.72, 0.45, 0.6, 0x059669, -1.2 + i * 0.82, 0.4, 0);
    for (let i = 0; i < botParts; i++) addBox(group, 0.72, 0.45, 0.6, 0xf59e0b, -1.2 + i * 0.82, -0.35, 0);
    const sp = makeLabelSprite('Sơ đồ đoạn thẳng 3D', '#dcfce7', '#166534', 0.95);
    sp.position.set(0, 1.2, 0);
    group.add(sp);
  } else if (id === 'c4_1') {
    // Road with 9 3D trees
    addBox(group, 4.4, 0.15, 0.9, 0x64748b, 0, -0.6, 0);
    for (let i = 0; i < 9; i++) {
      const x = -1.9 + i * 0.475;
      addBox(group, 0.08, 0.45, 0.08, 0x78350f, x, -0.3, 0);
      addSphere(group, 0.18, 0x16a34a, x, 0.05, 0);
    }
    const sp = makeLabelSprite('8 khoảng → 9 cây', '#dcfce7', '#166534', 0.95);
    sp.position.set(0, 0.9, 0);
    group.add(sp);
  } else if (id === 'c4_3') {
    // Wooden log cut into 6 pieces (5 cuts)
    for (let i = 0; i < 6; i++) {
      const x = -1.75 + i * 0.7;
      const geo = new THREE.CylinderGeometry(0.28, 0.28, 0.56, 16);
      const mat = new THREE.MeshStandardMaterial({ color: 0xb45309 });
      const m = new THREE.Mesh(geo, mat);
      m.rotation.z = Math.PI / 2;
      m.position.set(x, -0.1, 0);
      group.add(m);
    }
    const sp = makeLabelSprite('6 đoạn = 5 lần cưa', '#fef3c7', '#92400e', 0.95);
    sp.position.set(0, 0.85, 0);
    group.add(sp);
  } else if (q.topic === 'c4') {
    // Motion track with two moving vehicles
    addBox(group, 4.4, 0.14, 1.0, 0x475569, 0, -0.5, 0);
    addBox(group, 0.6, 0.35, 0.45, 0xef4444, -1.4, -0.22, 0);
    addBox(group, 0.6, 0.35, 0.45, 0x3b82f6, 1.2, -0.22, 0);
    const l1 = makeLabelSprite('A →', '#fee2e2', '#991b1b', 0.75); l1.position.set(-1.4, 0.5, 0);
    const l2 = makeLabelSprite(id === 'c4_4' ? '← B' : 'Đuổi kịp C', '#dbeafe', '#1e40af', 0.85); l2.position.set(1.2, 0.5, 0);
    group.add(l1, l2);
  } else if (id === 'c5_4') {
    // Cut-corner square
    addBox(group, 2.2, 0.25, 2.2, 0x0284c7, 0, 0, 0);
    [[-1.1,-1.1],[1.1,-1.1],[-1.1,1.1],[1.1,1.1]].forEach(([cx, cz]) => {
      addBox(group, 0.55, 0.35, 0.55, 0xfef08a, cx * 0.82, 0.08, cz * 0.82, 0.8);
    });
    const sp = makeLabelSprite('Chu vi = 10 × 4 = 40 cm', '#e0f2fe', '#0369a1', 0.95);
    sp.position.set(0, 1.0, 0);
    group.add(sp);
  } else if (id === 'c5_6') {
    // 6-square decomposition in 3D
    addBox(group, 1.4, 0.35, 1.4, 0xfef08a, -0.9, 0, 0);
    addBox(group, 0.84, 0.35, 0.84, 0x86efac, 0.3, 0, -0.35);
    addBox(group, 0.84, 0.35, 0.84, 0x86efac, 1.2, 0, -0.35);
    for (let i = 0; i < 3; i++) addBox(group, 0.56, 0.35, 0.56, 0x93c5fd, 0.16 + i * 0.6, 0, 0.45);
    const sp = makeLabelSprite('Lớn(5) • Vừa(3) • Nhỏ(2)', '#fef9c3', '#854d0e', 0.95);
    sp.position.set(0.1, 1.05, 0);
    group.add(sp);
  } else if (q.topic === 'c5') {
    // Geometry area or counting triangles
    addBox(group, 2.4, 0.3, 1.5, 0x0e7490, 0, -0.2, 0);
    const sp = makeLabelSprite(id === 'c5_2' ? '3 + 2 + 1 = 6 đoạn' : id === 'c5_3' ? '3 + 2 + 1 = 6 tam giác' : 'Diện tích = Dài × Rộng', '#ecfeff', '#0e7490', 0.95);
    sp.position.set(0, 0.85, 0);
    group.add(sp);
  } else if (id === 'c6_6') {
    // 3x3 grid with 3 green spheres
    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 3; c++) {
        addBox(group, 0.75, 0.15, 0.75, (r + c) % 2 === 0 ? 0xe2e8f0 : 0xcbd5e1, (c - 1) * 0.82, -0.2, (r - 1) * 0.82);
      }
      addSphere(group, 0.24, 0x16a34a, (r - 1) * 0.82, 0.12, (r - 1) * 0.82);
    }
    const sp = makeLabelSprite('3 × 2 × 1 = 6 cách', '#dcfce7', '#166534', 0.95);
    sp.position.set(0, 1.05, 0);
    group.add(sp);
  } else if (id === 'c6_2' || id === 'c6_5') {
    // Pigeonhole worst-case marbles
    const nBlue = id === 'c6_2' ? 5 : 7;
    const nRed = id === 'c6_2' ? 0 : 6;
    for (let i = 0; i < nBlue; i++) addSphere(group, 0.2, 0x2563eb, -1.6 + (i % 4) * 0.48, i < 4 ? 0.2 : -0.25, 0);
    for (let i = 0; i < nRed; i++) addSphere(group, 0.2, 0xdc2626, 0.3 + (i % 3) * 0.48, i < 3 ? 0.2 : -0.25, 0);
    addSphere(group, 0.26, id === 'c6_2' ? 0xdc2626 : 0xfacc15, 1.8, 0.25, 0);
    const sp = makeLabelSprite(id === 'c6_2' ? '5 xanh + 1 đỏ = 6' : '7 + 6 + 1 = 14 viên', '#fef3c7', '#92400e', 0.95);
    sp.position.set(0, 1.05, 0);
    group.add(sp);
  } else {
    // Digit slots (Hàng trăm - Chục - Đơn vị)
    const slots = id === 'c6_1' || id === 'c6_3' ? ['Chục', 'Đơn vị'] : ['Trăm', 'Chục', 'Đơn vị'];
    slots.forEach((lbl, i) => {
      const x = (i - (slots.length - 1) / 2) * 1.35;
      addBox(group, 1.05, 0.9, 0.6, 0xdb2777, x, -0.1, 0);
      const sp = makeLabelSprite(lbl, '#fce7f3', '#9d174d', 0.85);
      sp.position.set(x, 0.8, 0);
      group.add(sp);
    });
  }
}

function mountSingle3D(q) {
  const el = document.getElementById('three-' + q.id);
  if (!el) return;
  if (typeof THREE === 'undefined') {
    el.innerHTML = `<div style="padding:20px;text-align:center;color:#475569;font-size:0.9rem;">📐 Minh họa trực quan (cần kết nối mạng lần đầu để tải Three.js 3D)</div>`;
    return;
  }
  // Keep at most 4 active WebGL contexts for iPad Safari stability
  if (active3DScenes.length >= 4) {
    const oldest = active3DScenes.shift();
    if (oldest.raf) cancelAnimationFrame(oldest.raf);
    if (oldest.renderer) {
      oldest.renderer.dispose();
      if (oldest.renderer.domElement && oldest.renderer.domElement.parentNode) {
        const oldWrap = oldest.renderer.domElement.parentNode;
        oldWrap.removeChild(oldest.renderer.domElement);
        oldWrap.innerHTML = `<div style="height:100%;display:flex;align-items:center;justify-content:center;"><button class="btn btn-outline btn-sm" onclick="mountSingle3DById('${oldest.qid}')">🎲 Mở lại hình 3D</button></div>`;
      }
    }
  }
  el.innerHTML = `<span class="three-badge">🖱️ Kéo để xoay 3D</span>`;
  const w = el.clientWidth || 300;
  const h = el.clientHeight || 220;
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(42, w / h, 0.1, 100);
  camera.position.set(0, 1.6, 5.2);
  camera.lookAt(0, 0, 0);

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setSize(w, h);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  el.insertBefore(renderer.domElement, el.firstChild);

  scene.add(new THREE.AmbientLight(0xffffff, 0.8));
  const dir = new THREE.DirectionalLight(0xffffff, 0.75);
  dir.position.set(4, 7, 5);
  scene.add(dir);

  const group = new THREE.Group();
  populate3DGroup(group, q);
  scene.add(group);

  let dragging = false, prevX = 0, prevY = 0;
  const dom = renderer.domElement;
  dom.addEventListener('pointerdown', e => { dragging = true; prevX = e.clientX; prevY = e.clientY; });
  window.addEventListener('pointerup', () => { dragging = false; });
  window.addEventListener('pointermove', e => {
    if (!dragging) return;
    group.rotation.y += (e.clientX - prevX) * 0.012;
    group.rotation.x += (e.clientY - prevY) * 0.008;
    prevX = e.clientX; prevY = e.clientY;
  });

  const record = { qid: q.id, renderer, raf: 0 };
  function animate() {
    record.raf = requestAnimationFrame(animate);
    if (!dragging) group.rotation.y += 0.005;
    renderer.render(scene, camera);
  }
  animate();
  active3DScenes.push(record);
}

function mountSingle3DById(qid) {
  const q = QB.find(x => x.id === qid);
  if (q) mountSingle3D(q);
}

function mountAllVisible3D(questionsList) {
  disposeAll3D();
  if (!questionsList || !questionsList.length) return;
  questionsList.forEach((q, idx) => {
    if (idx < 4) {
      mountSingle3D(q);
    } else {
      const el = document.getElementById('three-' + q.id);
      if (el) {
        el.innerHTML = `<div style="height:100%;display:flex;align-items:center;justify-content:center;"><button class="btn btn-outline btn-sm" onclick="mountSingle3DById('${q.id}')">🎲 Xem hình 3D</button></div>`;
      }
    }
  });
}

function speakQ(qid) {
  const q = QB.find(x => x.id === qid);
  if (q) speakBilingual(q.text_vi, q.text_en);
}
function speakHint(qid) {
  const q = QB.find(x => x.id === qid);
  if (q) speakBilingual(q.hint_vi, q.hint_en);
}
function speakExpl(qid) {
  const q = QB.find(x => x.id === qid);
  if (q) speakBilingual(q.expl_vi, q.expl_en);
}

function toggleHint(qid) {
  const el = document.getElementById('hint-' + qid);
  el.style.display = el.style.display === 'block' ? 'none' : 'block';
}

function selectOption(qid, optIdx) {
  if (quizSession.finished) return;
  quizSession.answers[qid] = optIdx;
  if (quizSession.mode === 'practice') {
    quizSession.checked[qid] = true;
  }
  renderQuizQuestions();
}

function finishQuiz() {
  if (!quizSession || quizSession.finished) return;
  if (timerInterval) clearInterval(timerInterval);
  quizSession.finished = true;

  let correctCount = 0;
  const perTopic = {};

  quizSession.questions.forEach(q => {
    const ans = quizSession.answers[q.id];
    const isRight = ans === q.ans;
    if (!perTopic[q.topic]) perTopic[q.topic] = { total: 0, right: 0 };
    perTopic[q.topic].total++;

    state.topics[q.topic].attempts++;
    if (isRight) {
      correctCount++;
      perTopic[q.topic].right++;
      state.topics[q.topic].correct++;
      state.wrongIds = state.wrongIds.filter(id => id !== q.id);
    } else {
      if (!state.wrongIds.includes(q.id)) state.wrongIds.push(q.id);
    }
  });

  // Adaptive Roadmap Adjustment
  const adjustments = [];
  Object.keys(perTopic).forEach(tid => {
    const tp = perTopic[tid];
    const ratio = tp.right / tp.total;
    const st = state.topics[tid];
    const tObj = TOPICS.find(x => x.id === tid);
    st.mastery = Math.min(100, Math.round((st.correct / Math.max(1, st.attempts)) * 100));

    if (ratio < 0.6) {
      st.needsReview = true;
      adjustments.push(`⚠️ ${tObj.title_vi}: Đạt ${Math.round(ratio*100)}% → Hệ thống gắn cờ "Cần củng cố" ở Cấp 1.`);
    } else {
      st.needsReview = false;
      if (ratio >= 0.8 && tp.total >= 2 && st.unlockedLevel < 3) {
        st.unlockedLevel++;
        adjustments.push(`🎉 ${tObj.title_vi}: Đạt ${Math.round(ratio*100)}% → Đã mở khóa Cấp ${st.unlockedLevel}!`);
      }
    }
  });

  const newSessionObj = {
    date: new Date().toLocaleString('vi-VN'),
    score: `${correctCount}/${quizSession.questions.length}`,
    pct: Math.round(correctCount * 100 / quizSession.questions.length),
    adjustments
  };
  state.history.unshift(newSessionObj);
  state.history = state.history.slice(0, 40);
  saveState(true, newSessionObj);

  quizSession.showAll = true;
  document.getElementById('btn-toggle-all').textContent = '🎯 Xem từng câu';
  renderQuizQuestions();
  document.getElementById('quiz-pager').classList.add('hidden');
  document.getElementById('quiz-submit-bar').classList.add('hidden');
  const sumBox = document.getElementById('quiz-summary');
  sumBox.classList.remove('hidden');
  sumBox.innerHTML = `
    <h2 style="margin-top:0;">🎉 Kết quả: ${correctCount} / ${quizSession.questions.length} câu (${Math.round(correctCount*100/quizSession.questions.length)}%)</h2>
    ${adjustments.length ? `<div class="lesson-block"><strong>🤖 Điều chỉnh Lộ trình tự động:</strong><br>${adjustments.join('<br>')}</div>` : ''}
    <p style="color:var(--muted);">Bé có thể bấm nút <strong>🔊 Nghe hướng dẫn giải</strong> ở từng câu bên trên để nghe giải thích chi tiết.</p>
    <button class="btn btn-primary" onclick="exitQuiz();document.querySelectorAll('.nav-btn')[0].click();">🗺️ Xem Lộ trình mới</button>
  `;
  sumBox.scrollIntoView({ behavior: 'smooth' });
}

// ==================== TAB 4: NOTEBOOK & STORAGE ====================
function renderNotebook() {
  const urlInp = document.getElementById('inp-server-url');
  const idInp = document.getElementById('inp-student-id');
  if (urlInp) urlInp.value = serverConfig.url || '';
  if (idInp) idInp.value = serverConfig.studentId || 'puchi-g4';

  document.getElementById('wrong-count').textContent = state.wrongIds.length;
  document.getElementById('btn-retry-wrong').disabled = state.wrongIds.length === 0;

  const wrongList = document.getElementById('wrong-list');
  if (!state.wrongIds.length) {
    wrongList.innerHTML = '<p style="color:var(--success);font-weight:600;">Tuyệt vời! Bé hiện không còn câu sai nào chưa ôn lại.</p>';
  } else {
    wrongList.innerHTML = state.wrongIds.map(qid => {
      const q = QB.find(x => x.id === qid);
      if (!q) return '';
      const t = TOPICS.find(x => x.id === q.topic);
      const note = state.wrongNotes[qid] || '';
      return `
        <div class="card" style="background:#fffafb;">
          <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:6px;">
            <strong>${t.icon} ${t.title_vi} (Cấp ${q.level})</strong>
            <button class="btn btn-tts btn-sm" onclick="speakExpl('${q.id}')">🔊 Nghe hướng dẫn giải</button>
          </div>
          <div style="margin:6px 0;">${renderBi(q.text_vi, q.text_en)}</div>
          <div style="color:var(--success);font-size:0.9rem;"><strong>Đáp án đúng:</strong> ${q.opts_vi[q.ans]}</div>
          <div style="font-size:0.88rem;color:#334155;margin-top:4px;">${renderBi(q.expl_vi, q.expl_en)}</div>
          <textarea class="note-input" rows="2" placeholder="Ghi chú của ba mẹ/bé (Nguyên nhân sai – Cách khắc phục)..."
            onchange="saveWrongNote('${q.id}', this.value)">${note}</textarea>
        </div>
      `;
    }).join('');
  }

  const histEl = document.getElementById('history-list');
  if (!state.history.length) {
    histEl.innerHTML = '<p style="color:var(--muted);">Chưa có buổi học nào được ghi lại.</p>';
  } else {
    histEl.innerHTML = state.history.map(h => `
      <div style="border-bottom:1px solid var(--border);padding:8px 0;font-size:0.88rem;">
        <strong>${h.date}</strong> — Kết quả: <strong>${h.score} (${h.pct}%)</strong>
        ${h.adjustments && h.adjustments.length ? `<div style="color:var(--primary);font-size:0.82rem;">${h.adjustments.join(' | ')}</div>` : ''}
      </div>
    `).join('');
  }
}

function saveWrongNote(qid, val) {
  state.wrongNotes[qid] = val;
  saveState(true, null);
}

function startWrongRetry() {
  const wrongQs = QB.filter(q => state.wrongIds.includes(q.id));
  if (!wrongQs.length) return;
  document.querySelectorAll('.nav-btn')[2].click();
  startQuiz(wrongQs);
}

function exportProgress() {
  const blob = new Blob([JSON.stringify(state, null, 2)], { type: 'application/json' });
  const a = document.createElement('a');
  a.href = URL.createObjectURL(blob);
  a.download = `tdn_lo_trinh_hoc_${new Date().toISOString().slice(0,10)}.json`;
  a.click();
}

function importProgress(ev) {
  const file = ev.target.files[0];
  if (!file) return;
  const reader = new FileReader();
  reader.onload = e => {
    try {
      const data = JSON.parse(e.target.result);
      if (data && data.topics) {
        state = { ...defaultState(), ...data };
        saveState();
        renderAll();
        alert('Đã nhập lộ trình học thành công!');
      } else {
        alert('File JSON không hợp lệ.');
      }
    } catch (err) {
      alert('Không thể đọc file JSON.');
    }
  };
  reader.readAsText(file);
}

function resetProgress() {
  if (confirm('Bạn có chắc muốn xóa toàn bộ tiến độ và bắt đầu lại từ HK1 Lớp 4?')) {
    state = defaultState();
    saveState();
    renderAll();
  }
}

// Init voices, UI & auto-load from server
if ('speechSynthesis' in window) {
  window.speechSynthesis.onvoiceschanged = () => {};
}
renderAll();
if (serverConfig.url) {
  loadFromServer(true);
}
</script>
</body>
</html>
"""

parser = argparse.ArgumentParser(description="Build TDN Math bilingual HTML")
parser.add_argument("--out", default=DEFAULT_OUT, help="Output HTML path")
args = parser.parse_args()

out_dir = os.path.dirname(os.path.abspath(args.out))
if out_dir and not os.path.exists(out_dir):
    os.makedirs(out_dir, exist_ok=True)

html = HTML_TEMPLATE.replace("__TOPICS_JSON__", json.dumps(TOPICS, ensure_ascii=False))
html = html.replace("__QB_JSON__", json.dumps(QUESTIONS, ensure_ascii=False))

with open(args.out, "w", encoding="utf-8") as f:
    f.write(html)

# Validate JS syntax with node --check
script = html[html.find("<script>") + 8 : html.rfind("</script>")]
tmp_js = os.path.join(out_dir or "/tmp", "_check_tdn_math.js")
with open(tmp_js, "w", encoding="utf-8") as f:
    f.write(script)

res = subprocess.run(["node", "--check", tmp_js], capture_output=True, text=True)
if os.path.exists(tmp_js):
    os.remove(tmp_js)

print("Generated:", args.out)
print("Total topics:", len(TOPICS), "Total questions:", len(QUESTIONS))
print("JS check:", "PASS" if res.returncode == 0 else res.stderr)
if res.returncode != 0:
    sys.exit(res.returncode)
