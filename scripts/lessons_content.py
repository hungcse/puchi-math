# -*- coding: utf-8 -*-
"""
Nội dung 6 chuyên đề Toán tư duy — viết theo mô hình sư phạm cho HS lớp 4:
  ① Khởi động (tình huống gợi tò mò) + mục tiêu "Sau bài này con sẽ..."
  ② Bí kíp chính (1 ý cốt lõi + hình minh hoạ)
  ③ Các bước giải (quy trình ngắn, ngôn ngữ của trẻ)
  ④ Cô làm mẫu (ví dụ mở dần từng bước, có hình ở mỗi bước)
  ⑤ Con thử nhé (bài tương tự, gợi ý theo bậc, tự kiểm tra)
  ⑥ Bẫy hay gặp (❌ sai thường gặp → ✅ cách sửa)
  ⑦ Từ vựng tiếng Anh (phục vụ phần Toán tiếng Anh của đề TDN)
  ⑧ Góc ba mẹ (câu hỏi dẫn dắt thay vì giảng lời giải)
"""


def T(vi, en):
    return {"vi": vi, "en": en}


# ---------------------------------------------------------------- visuals
def elim_table(cells, rows=("🟥 Đỏ", "🟦 Xanh", "🟨 Vàng"), cols=("🍎 Táo", "🍊 Cam", "🥭 Xoài")):
    """cells: dict {(r, c): 'x' | 'ok' | 'new-x' | 'new-ok'}"""
    head = "<tr><th></th>" + "".join(f"<th>{c}</th>" for c in cols) + "</tr>"
    body = ""
    for r, rn in enumerate(rows):
        body += f"<tr><th>{rn}</th>"
        for c in range(len(cols)):
            st = cells.get((r, c), "")
            sym = "✗" if "x" in st else ("✓" if "ok" in st else "")
            cls = st.replace("new-", "") + (" new" if st.startswith("new") else "")
            body += f"<td class='{cls}'>{sym}</td>"
        body += "</tr>"
    return f"<table class='lt'>{head}{body}</table>"


def chain(nums, jumps, highlight_last=False):
    out = "<div class='chain'>"
    for i, n in enumerate(nums):
        cls = "nb hl" if (highlight_last and i == len(nums) - 1) else "nb"
        out += f"<span class='{cls}'>{n}</span>"
        if i < len(jumps):
            out += f"<span class='jump'>{jumps[i]}</span>"
    return out + "</div>"


def bars(rows, total_label=None):
    """rows: list of (label, [(text, width, color)])"""
    out = "<div class='bars'>"
    for label, parts in rows:
        out += f"<div class='bar-row'><span class='bar-lbl'>{label}</span><div class='bar-track'>"
        for text, w, color in parts:
            out += f"<span class='bar-seg' style='width:{w}px;background:{color};'>{text}</span>"
        out += "</div></div>"
    if total_label:
        out += f"<div class='bar-total'>{total_label}</div>"
    return out + "</div>"


def arrow_chain(items):
    out = "<div class='chain'>"
    for i, it in enumerate(items):
        if i % 2 == 0:
            out += f"<span class='nb'>{it}</span>"
        else:
            out += f"<span class='jump'>{it}</span>"
    return out + "</div>"


def trees_svg(n_trees, gap_label, total_label):
    w = 60 + (n_trees - 1) * 56
    s = f"<svg viewBox='0 0 {w} 96' style='width:100%;max-width:{w}px;display:block;margin:6px auto;'>"
    s += f"<rect x='20' y='62' width='{w - 40}' height='8' rx='4' fill='#94a3b8'/>"
    for i in range(n_trees):
        x = 30 + i * 56
        s += f"<rect x='{x - 2}' y='40' width='4' height='22' fill='#92400e'/>"
        s += f"<circle cx='{x}' cy='32' r='12' fill='#22c55e'/>"
        s += f"<text x='{x}' y='36' text-anchor='middle' font-size='10' fill='#fff' font-weight='bold'>{i + 1}</text>"
        if i < n_trees - 1:
            s += f"<text x='{x + 28}' y='88' text-anchor='middle' font-size='10' fill='#0369a1' font-weight='bold'>{gap_label}</text>"
            s += f"<line x1='{x + 4}' y1='78' x2='{x + 52}' y2='78' stroke='#0369a1' stroke-width='1.5'/>"
    s += f"<text x='{w / 2}' y='12' text-anchor='middle' font-size='11' fill='#334155' font-weight='bold'>{total_label}</text>"
    return s + "</svg>"


def log_svg(pieces):
    w = 40 + pieces * 50
    s = f"<svg viewBox='0 0 {w} 80' style='width:100%;max-width:{w}px;display:block;margin:6px auto;'>"
    s += f"<rect x='20' y='26' width='{pieces * 50}' height='26' rx='6' fill='#d97706'/>"
    for i in range(pieces):
        s += f"<text x='{45 + i * 50}' y='44' text-anchor='middle' font-size='11' fill='#fff' font-weight='bold'>1 m</text>"
    for i in range(1, pieces):
        x = 20 + i * 50
        s += f"<line x1='{x}' y1='16' x2='{x}' y2='62' stroke='#dc2626' stroke-width='2.5' stroke-dasharray='4,3'/>"
        s += f"<text x='{x}' y='12' text-anchor='middle' font-size='10' fill='#dc2626'>✂{i}</text>"
    s += f"<text x='{w / 2}' y='76' text-anchor='middle' font-size='11' fill='#334155'>{pieces} đoạn → {pieces - 1} lần cưa</text>"
    return s + "</svg>"


def points_svg():
    s = "<svg viewBox='0 0 300 110' style='width:100%;max-width:300px;display:block;margin:6px auto;'>"
    s += "<line x1='30' y1='80' x2='270' y2='80' stroke='#0e7490' stroke-width='3'/>"
    for i, name in enumerate("ABCD"):
        x = 30 + i * 80
        s += f"<circle cx='{x}' cy='80' r='6' fill='#e11d48'/><text x='{x}' y='102' text-anchor='middle' font-size='13' font-weight='bold'>{name}</text>"
    arcs = [(30, 110, "#f59e0b"), (30, 190, "#f59e0b"), (30, 270, "#f59e0b")]
    for x1, x2, col in arcs:
        mid = (x1 + x2) / 2
        h = 80 - (x2 - x1) * 0.28
        s += f"<path d='M{x1},74 Q{mid},{h} {x2},74' fill='none' stroke='{col}' stroke-width='2'/>"
    s += "<text x='150' y='14' text-anchor='middle' font-size='11' fill='#92400e'>Từ A: AB, AC, AD (3 đoạn)</text>"
    return s + "</svg>"


def grid_svg(cols=4, rows=3):
    cell = 30
    w, h = cols * cell + 20, rows * cell + 20
    s = f"<svg viewBox='0 0 {w} {h + 18}' style='width:100%;max-width:{w + 40}px;display:block;margin:6px auto;'>"
    k = 1
    for r in range(rows):
        for c in range(cols):
            s += f"<rect x='{10 + c * cell}' y='{10 + r * cell}' width='{cell}' height='{cell}' fill='#dbeafe' stroke='#93c5fd'/>"
            s += f"<text x='{25 + c * cell}' y='{30 + r * cell}' text-anchor='middle' font-size='10' fill='#1e40af'>{k}</text>"
            k += 1
    s += f"<rect x='10' y='10' width='{cols * cell}' height='{rows * cell}' fill='none' stroke='#dc2626' stroke-width='3'/>"
    s += f"<text x='{w / 2}' y='{h + 12}' text-anchor='middle' font-size='10' fill='#334155'>Viền đỏ = chu vi • Ô xanh = diện tích</text>"
    return s + "</svg>"


def notch_svg():
    s = "<svg viewBox='0 0 160 160' style='width:100%;max-width:170px;display:block;margin:6px auto;'>"
    s += "<rect x='20' y='20' width='120' height='120' fill='none' stroke='#94a3b8' stroke-dasharray='4,3'/>"
    s += ("<polygon points='44,20 116,20 116,44 140,44 140,116 116,116 116,140 44,140 44,116 20,116 20,44 44,44' "
          "fill='#e0f2fe' stroke='#0284c7' stroke-width='2.5'/>")
    for x1, y1, x2, y2 in [(44, 20, 44, 44), (20, 44, 44, 44), (116, 20, 116, 44), (116, 44, 140, 44),
                           (140, 116, 116, 116), (116, 116, 116, 140), (44, 140, 44, 116), (44, 116, 20, 116)]:
        s += f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#dc2626' stroke-width='3.5'/>"
    s += "<text x='80' y='86' text-anchor='middle' font-size='10' fill='#0369a1'>Cạnh đỏ chỉ</text>"
    s += "<text x='80' y='99' text-anchor='middle' font-size='10' fill='#0369a1'>“dời chỗ” vào trong</text>"
    return s + "</svg>"


def slots(parts):
    """parts: list of (label, count) -> ô trống × ô trống = ..."""
    out = "<div class='chain'>"
    total = 1
    for i, (label, n) in enumerate(parts):
        total *= n
        out += f"<span class='slot'><b>{n}</b><small>{label}</small></span>"
        if i < len(parts) - 1:
            out += "<span class='jump'>×</span>"
    out += f"<span class='jump'>=</span><span class='nb hl'>{total}</span>"
    return out + "</div>"


def tree_list(branches):
    out = "<div class='tree'>"
    for root, leaves in branches:
        out += f"<div class='tree-branch'><span class='nb'>{root}</span><span class='jump'>→</span>"
        out += " ".join(f"<span class='leaf'>{root}{l}</span>" for l in leaves)
        out += "</div>"
    return out + "</div>"


def marbles(seq, note=""):
    return f"<div class='marbles'>{seq}</div>" + (f"<div class='marble-note'>{note}</div>" if note else "")


# ---------------------------------------------------------------- lessons
LESSONS = {}

# ============================== C1 ==============================
LESSONS["c1"] = {
    "hook": T(
        "🕵️ Ba chiếc hộp Đỏ, Xanh, Vàng đựng ba loại quả. Chỉ với hai lời gợi ý, con có đoán đúng hộp nào đựng quả gì không? Hôm nay con sẽ làm <b>thám tử nhí</b>!",
        "🕵️ Three boxes — Red, Blue, Yellow — hold three fruits. With just two clues, can you tell which box holds which fruit? Today you are a <b>little detective</b>!"),
    "goals": [
        T("Kẻ <b>bảng loại trừ</b> và điền dấu ✗ / ✓ cho đúng.", "Draw an <b>elimination table</b> and fill in ✗ / ✓."),
        T("Biết bắt đầu từ manh mối <b>chắc chắn nhất</b>.", "Start from the <b>strongest clue</b>."),
        T("Giải bài “ai nói thật, ai nói dối” bằng cách tìm 2 câu <b>cãi nhau</b>.", "Solve truth/lie puzzles by finding two statements that <b>contradict</b> each other."),
    ],
    "key": T(
        "Trong bảng loại trừ, <b>mỗi hàng và mỗi cột chỉ có ĐÚNG MỘT dấu ✓</b>.<br>👉 Khi một hàng chỉ còn <b>1 ô trống</b> → ô đó chắc chắn là ✓.",
        "In an elimination table, <b>each row and each column has EXACTLY ONE ✓</b>.<br>👉 When a row has only <b>one empty cell left</b>, that cell must be ✓."),
    "key_visual": elim_table({(0, 0): "x", (1, 0): "x", (1, 1): "x", (1, 2): "new-ok"}),
    "method": [
        T("<b>Đọc & gạch chân</b>: tên người/đồ vật và các chữ <i>không, chỉ, đúng 1, ngay trước</i>.",
          "<b>Read & underline</b> names and key words: <i>not, only, exactly one, right before</i>."),
        T("<b>Kẻ bảng</b>: hàng là người (hoặc hộp), cột là món đồ.",
          "<b>Draw a table</b>: rows = people (or boxes), columns = items."),
        T("<b>Điền ✗ trước</b>: mỗi chữ “không” là một dấu ✗.",
          "<b>Fill in ✗ first</b>: every “not” becomes an ✗."),
        T("<b>Tìm ô duy nhất</b> còn trống → ✓, rồi gạch ✗ cả hàng và cả cột của nó. Lặp lại đến hết.",
          "<b>Find the only empty cell</b> → ✓, then cross out its row and column. Repeat."),
        T("<b>Kiểm tra lại</b>: đọc lại TỪNG manh mối xem đáp án có đúng hết không.",
          "<b>Check</b>: re-read EVERY clue and test your answer."),
    ],
    "examples": [
        {
            "title": T("Cô làm mẫu: Ba chiếc hộp", "Worked example: Three boxes"),
            "problem": T(
                "Hộp Đỏ, Xanh, Vàng đựng Táo, Cam, Xoài (mỗi hộp một loại).<br>• Manh mối 1: Hộp Đỏ <u>không</u> đựng Táo.<br>• Manh mối 2: Hộp Xanh <u>không</u> đựng Táo và <u>không</u> đựng Cam.<br>Hỏi mỗi hộp đựng quả gì?",
                "Red, Blue and Yellow boxes hold an Apple, an Orange and a Mango (one each).<br>• Clue 1: Red does <u>not</u> hold the Apple.<br>• Clue 2: Blue holds <u>neither</u> the Apple <u>nor</u> the Orange.<br>Which fruit is in each box?"),
            "steps": [
                {**T("Kẻ bảng 3 × 3. Manh mối 1 → đánh ✗ ở ô (Đỏ, Táo).",
                     "Draw a 3 × 3 table. Clue 1 → put ✗ at (Red, Apple)."),
                 "visual": elim_table({(0, 0): "new-x"})},
                {**T("Manh mối 2 → đánh ✗ ở (Xanh, Táo) và (Xanh, Cam).",
                     "Clue 2 → put ✗ at (Blue, Apple) and (Blue, Orange)."),
                 "visual": elim_table({(0, 0): "x", (1, 0): "new-x", (1, 1): "new-x"})},
                {**T("Hàng Xanh chỉ còn 1 ô trống là Xoài → ✓. Cột Xoài đã có ✓ nên gạch ✗ ở Đỏ và Vàng.",
                     "Blue's row has only Mango left → ✓. The Mango column now has its ✓, so cross out Red and Yellow."),
                 "visual": elim_table({(0, 0): "x", (1, 0): "x", (1, 1): "x", (1, 2): "new-ok", (0, 2): "new-x", (2, 2): "new-x"})},
                {**T("Hàng Đỏ chỉ còn Cam → ✓. Hàng Vàng chỉ còn Táo → ✓.",
                     "Red's row has only Orange left → ✓. Yellow's row has only Apple left → ✓."),
                 "visual": elim_table({(0, 0): "x", (1, 0): "x", (1, 1): "x", (1, 2): "ok", (0, 2): "x", (2, 2): "x",
                                       (0, 1): "new-ok", (2, 0): "new-ok", (2, 1): "new-x"})},
            ],
            "answer": T("Đỏ – Cam, Xanh – Xoài, Vàng – Táo.", "Red – Orange, Blue – Mango, Yellow – Apple."),
            "check": T("Đỏ đựng Cam (không phải Táo ✔). Xanh đựng Xoài (không Táo, không Cam ✔). Đúng cả 2 manh mối!",
                       "Red has Orange (not Apple ✔). Blue has Mango (not Apple, not Orange ✔). Both clues are satisfied!"),
        },
        {
            "title": T("Nâng cao: Ai nói thật?", "Challenge: Who tells the truth?"),
            "problem": T(
                "Minh, Nam, Lan mỗi bạn học một môn: Cờ vua, Vẽ, Bơi. Chỉ có <b>đúng 1 câu nói thật</b>.<br>• Minh: “Tớ học Bơi.”<br>• Nam: “Minh <u>không</u> học Bơi.”<br>• Lan: “Tớ <u>không</u> học Bơi.”<br>Ai học Bơi?",
                "Minh, Nam and Lan each take one class: Chess, Art, Swimming. <b>Exactly one statement is true</b>.<br>• Minh: “I take Swimming.”<br>• Nam: “Minh does <u>not</u> take Swimming.”<br>• Lan: “I do <u>not</u> take Swimming.”<br>Who takes Swimming?"),
            "steps": [
                T("Tìm 2 câu <b>cãi nhau</b>: Minh nói “Minh học Bơi”, Nam nói “Minh không học Bơi”. Hai câu này ngược nhau hoàn toàn.",
                  "Find two statements that <b>contradict</b>: Minh says “Minh swims”, Nam says “Minh doesn't swim”. They are exact opposites."),
                T("Hai câu ngược nhau thì luôn có <b>1 câu đúng, 1 câu sai</b>. Vậy câu đúng duy nhất nằm ở Minh hoặc Nam.",
                  "Two opposite statements always give <b>one true and one false</b>. So the only true statement is Minh's or Nam's."),
                T("Suy ra câu của Lan <b>sai</b>. Lan nói “Tớ không học Bơi” là sai → Lan <b>có</b> học Bơi.",
                  "So Lan's statement is <b>false</b>. “I don't take Swimming” is false → Lan <b>does</b> take Swimming."),
            ],
            "answer": T("Lan học Bơi.", "Lan takes Swimming."),
            "check": T("Lan học Bơi → câu của Minh sai, câu của Nam đúng, câu của Lan sai → đúng 1 câu thật ✔.",
                       "Lan swims → Minh's is false, Nam's is true, Lan's is false → exactly one true ✔."),
        },
    ],
    "try": {
        "problem": T("An, Bình, Chi mỗi bạn nuôi một con vật: Chó, Mèo, Thỏ. An <u>không</u> nuôi Chó. Bình <u>không</u> nuôi Chó, cũng <u>không</u> nuôi Mèo. Hỏi <b>Chi</b> nuôi con gì?",
                     "An, Binh and Chi each keep one pet: a Dog, a Cat, a Rabbit. An does <u>not</u> have the Dog. Binh has <u>neither</u> the Dog <u>nor</u> the Cat. Which pet does <b>Chi</b> have?"),
        "opts_vi": ["🐶 Chó", "🐱 Mèo", "🐰 Thỏ"],
        "opts_en": ["🐶 Dog", "🐱 Cat", "🐰 Rabbit"],
        "ans": 0,
        "hints": [
            T("Bạn nào có nhiều chữ “không” nhất? Bắt đầu từ bạn đó.", "Who has the most “not”s? Start with that person."),
            T("Hàng của Bình chỉ còn 1 ô trống — đó là con gì?", "Binh's row has only one empty cell — which pet?"),
            T("Bình nuôi Thỏ. An không nuôi Chó, Thỏ đã có chủ → An nuôi gì? Chi còn lại con nào?", "Binh has the Rabbit. An can't have the Dog, the Rabbit is taken → An has…? What's left for Chi?"),
        ],
        "expl": T("Bình: không Chó, không Mèo → Thỏ. An: không Chó, Thỏ đã có chủ → Mèo. Chi còn lại <b>Chó</b>.",
                  "Binh: no Dog, no Cat → Rabbit. An: no Dog, Rabbit taken → Cat. Chi gets the <b>Dog</b>."),
    },
    "mistakes": [
        {"wrong": T("Giữ hết manh mối trong đầu, không kẻ bảng → dễ rối.", "Keeping all clues in your head → easy to get lost."),
         "fix": T("Luôn kẻ bảng nhỏ ra giấy nháp.", "Always draw a small table on scrap paper.")},
        {"wrong": T("Nhầm “đứng <b>ngay</b> trước” với “đứng trước”.", "Mixing up “<b>right</b> before” and “before”."),
         "fix": T("“Ngay trước” nghĩa là <b>sát bên</b>, không có ai chen giữa.", "“Right before” means <b>next to</b>, nobody in between.")},
        {"wrong": T("Tìm ra đáp án rồi nộp luôn.", "Handing in as soon as you find an answer."),
         "fix": T("Đọc lại TỪNG manh mối để kiểm tra.", "Re-check EVERY clue.")},
    ],
    "vocab": [["clue", "manh mối"], ["table", "bảng"], ["not", "không"], ["exactly one", "đúng một"],
              ["true / false", "đúng / sai"], ["next to", "bên cạnh"], ["right before", "ngay trước"]],
    "parent": T("Đừng đọc lời giải cho con. Hãy hỏi: <i>“Manh mối nào chắc chắn nhất?”</i>, <i>“Hàng nào chỉ còn một ô trống?”</i>. Cho con tự kẻ bảng ra giấy và tự kiểm tra lại.",
                "Don't read the solution to your child. Ask: <i>“Which clue is the strongest?”</i>, <i>“Which row has only one empty cell?”</i>. Let them draw the table and check by themselves."),
}

# ============================== C2 ==============================
LESSONS["c2"] = {
    "hook": T(
        "🦢 Ngày đầu Pichu gấp 3 con hạc giấy. Mỗi ngày sau gấp nhiều hơn hôm trước 4 con. Ngày thứ 10 Pichu gấp bao nhiêu con? Con có cần viết hết 10 ngày ra không? <b>Không cần</b> — nếu con biết bí mật của dãy số!",
        "🦢 On day 1 Pichu folds 3 paper cranes. Each day she folds 4 more than the day before. How many on day 10? Do you need to write out all 10 days? <b>No</b> — not if you know the secret of sequences!"),
    "goals": [
        T("Tìm quy luật bằng cách nhìn <b>khoảng cách</b> giữa hai số liền nhau.", "Find the rule by looking at the <b>gap</b> between neighbouring numbers."),
        T("Tìm <b>số thứ 10, thứ 20…</b> mà không cần viết hết dãy.", "Find the <b>10th, 20th… term</b> without writing them all."),
        T("Nhận ra dãy có khoảng cách <b>tăng dần</b>.", "Spot sequences whose gaps <b>keep growing</b>."),
    ],
    "key": T(
        "Đừng chỉ nhìn các số — hãy nhìn <b>KHOẢNG CÁCH</b> giữa chúng.<br>🪜 10 số thì chỉ có <b>9 bước nhảy</b> (giống 10 bậc thang, con chỉ bước lên 9 lần).<br><b>Số thứ n = Số đầu + (n − 1) × khoảng cách</b>",
        "Don't just look at the numbers — look at the <b>GAPS</b> between them.<br>🪜 10 numbers have only <b>9 jumps</b> (like climbing 10 stairs: you step up 9 times).<br><b>n-th term = first term + (n − 1) × gap</b>"),
    "key_visual": chain([3, 7, 11, 15, "…"], ["+4", "+4", "+4", "+4"]),
    "method": [
        T("<b>Viết khoảng cách</b> (hiệu) bên dưới mỗi cặp số liền nhau.", "<b>Write the gap</b> under each pair of neighbouring numbers."),
        T("<b>Khoảng cách bằng nhau</b> → dãy cách đều. <b>Khoảng cách tăng đều</b> → viết tiếp dãy khoảng cách.",
          "<b>Equal gaps</b> → arithmetic sequence. <b>Growing gaps</b> → continue the list of gaps."),
        T("Nếu không phải hai loại trên → thử <b>cộng 2 số đứng trước</b> hoặc <b>nhân</b>.", "If neither → try <b>adding the two previous terms</b> or <b>multiplying</b>."),
        T("<b>Kiểm tra</b>: thử công thức với số thứ 2, thứ 3 xem có ra đúng không.", "<b>Check</b>: test your rule on the 2nd and 3rd terms."),
    ],
    "examples": [
        {
            "title": T("Cô làm mẫu: Dãy cách đều", "Worked example: Equal gaps"),
            "problem": T("Cho dãy 3, 7, 11, 15, … Tìm <b>số thứ 10</b>.", "Sequence: 3, 7, 11, 15, … Find the <b>10th term</b>."),
            "steps": [
                {**T("Tính khoảng cách: 7 − 3 = 4, 11 − 7 = 4, 15 − 11 = 4. Khoảng cách luôn là <b>4</b>.",
                     "Gaps: 7 − 3 = 4, 11 − 7 = 4, 15 − 11 = 4. The gap is always <b>4</b>."),
                 "visual": chain([3, 7, 11, 15], ["+4", "+4", "+4"])},
                {**T("Từ số thứ 1 đến số thứ 10 có <b>10 − 1 = 9</b> bước nhảy.", "From the 1st to the 10th term there are <b>10 − 1 = 9</b> jumps."),
                 "visual": chain(["số 1", "…", "số 10"], ["9 bước nhảy", ""])},
                T("9 bước, mỗi bước +4 → tăng thêm 9 × 4 = <b>36</b>.", "9 jumps of +4 → it grows by 9 × 4 = <b>36</b>."),
                {**T("Số thứ 10 = 3 + 36 = <b>39</b>.", "10th term = 3 + 36 = <b>39</b>."),
                 "visual": chain([3, "+36", 39], ["", ""], highlight_last=True)},
            ],
            "answer": T("Số thứ 10 là 39.", "The 10th term is 39."),
            "check": T("Thử với số thứ 4: 3 + 3 × 4 = 15 — đúng với dãy ✔.", "Test the 4th term: 3 + 3 × 4 = 15 — matches ✔."),
        },
        {
            "title": T("Nâng cao: Khoảng cách tăng dần", "Challenge: Growing gaps"),
            "problem": T("Cho dãy 2, 5, 10, 17, 26, … Số tiếp theo là bao nhiêu?", "Sequence: 2, 5, 10, 17, 26, … What comes next?"),
            "steps": [
                {**T("Viết khoảng cách: 3, 5, 7, 9. Không bằng nhau!", "Write the gaps: 3, 5, 7, 9. Not equal!"),
                 "visual": chain([2, 5, 10, 17, 26], ["+3", "+5", "+7", "+9"])},
                T("Nhìn dãy khoảng cách: 3, 5, 7, 9 → mỗi lần <b>tăng 2</b>. Khoảng cách tiếp theo là <b>11</b>.",
                  "Look at the gaps: 3, 5, 7, 9 → each grows by <b>2</b>. The next gap is <b>11</b>."),
                {**T("Số tiếp theo = 26 + 11 = <b>37</b>.", "Next term = 26 + 11 = <b>37</b>."),
                 "visual": chain([26, 37], ["+11"], highlight_last=True)},
            ],
            "answer": T("Số tiếp theo là 37.", "The next term is 37."),
            "check": None,
        },
    ],
    "try": {
        "problem": T("Cho dãy 5, 8, 11, 14, … Số thứ <b>20</b> là bao nhiêu?", "Sequence: 5, 8, 11, 14, … What is the <b>20th</b> term?"),
        "opts_vi": ["60", "62", "65", "57"], "opts_en": ["60", "62", "65", "57"], "ans": 1,
        "hints": [
            T("Khoảng cách giữa 2 số liền nhau là bao nhiêu?", "What is the gap between neighbouring numbers?"),
            T("Từ số thứ 1 đến số thứ 20 có bao nhiêu bước nhảy?", "How many jumps from the 1st to the 20th term?"),
            T("19 bước × 3 = ? Rồi cộng với số đầu là 5.", "19 jumps × 3 = ? Then add the first term 5."),
        ],
        "expl": T("Khoảng cách 3. Có 19 bước nhảy → 19 × 3 = 57. Số thứ 20 = 5 + 57 = <b>62</b>.",
                  "Gap 3. 19 jumps → 19 × 3 = 57. 20th term = 5 + 57 = <b>62</b>."),
    },
    "mistakes": [
        {"wrong": T("Nhân với n thay vì (n − 1): 3 + 10 × 4 = 43.", "Multiplying by n instead of (n − 1): 3 + 10 × 4 = 43."),
         "fix": T("Nhớ hình bậc thang: 10 số chỉ có 9 bước nhảy.", "Remember the stairs: 10 numbers, only 9 jumps.")},
        {"wrong": T("Chỉ nhìn 2 số đầu đã đoán quy luật.", "Guessing the rule from just two numbers."),
         "fix": T("Xem ít nhất 3–4 số, rồi kiểm tra lại.", "Look at 3–4 numbers, then check.")},
    ],
    "vocab": [["sequence", "dãy số"], ["term", "số hạng"], ["pattern", "quy luật"], ["difference", "hiệu / khoảng cách"],
              ["next", "tiếp theo"], ["the 10th term", "số hạng thứ 10"]],
    "parent": T("Dùng que tính hoặc bậc cầu thang thật để con thấy “10 số có 9 khoảng”. Khi con làm sai, hỏi: <i>“Con thử kiểm tra với số thứ 3 xem công thức có đúng không?”</i>",
                "Use sticks or real stairs so your child sees “10 numbers, 9 gaps”. When wrong, ask: <i>“Can you test your rule on the 3rd number?”</i>"),
}

# ============================== C3 ==============================
LESSONS["c3"] = {
    "hook": T(
        "🍬 Hai anh em có tất cả 24 viên kẹo. Anh nhiều hơn em 6 viên. Mỗi người có bao nhiêu viên? Thử từng số thì rất lâu — vẽ <b>sơ đồ đoạn thẳng</b> thì ra ngay!",
        "🍬 Two brothers have 24 sweets in total. The older one has 6 more. How many does each have? Guessing takes ages — a <b>bar model</b> solves it at once!"),
    "goals": [
        T("Vẽ <b>sơ đồ đoạn thẳng</b> cho bài Tổng – Hiệu.", "Draw a <b>bar model</b> for sum–difference problems."),
        T("Hiểu <b>vì sao</b> phải “trừ đi rồi chia 2”.", "Understand <b>why</b> we “subtract, then divide by 2”."),
        T("Giải bài “tìm số ban đầu” bằng cách <b>đi ngược</b>.", "Find the starting number by <b>working backwards</b>."),
    ],
    "key": T(
        "<b>Tổng – Hiệu:</b> Cắt phần “dư” của đoạn dài đi → còn <b>2 đoạn bằng nhau</b>.<br>Số bé = (Tổng − Hiệu) : 2 &nbsp;•&nbsp; Số lớn = Số bé + Hiệu<br><b>Tính ngược:</b> đi từ cuối về đầu và làm phép tính <b>ngược lại</b>: + ↔ −, × ↔ :",
        "<b>Sum – Difference:</b> Cut off the “extra” part of the longer bar → <b>two equal bars</b> remain.<br>Smaller = (Sum − Difference) ÷ 2 &nbsp;•&nbsp; Larger = Smaller + Difference<br><b>Working backwards:</b> go from the end to the start and do the <b>opposite</b>: + ↔ −, × ↔ ÷"),
    "key_visual": bars([("Anh", [("?", 120, "#34d399"), ("6", 50, "#fbbf24")]), ("Em", [("?", 120, "#34d399")])], "Tổng cả hai = 24"),
    "method": [
        T("<b>Vẽ 2 đoạn thẳng</b>: đoạn của số lớn dài hơn một khúc = Hiệu.", "<b>Draw two bars</b>: the larger one is longer by a piece = the Difference."),
        T("<b>Cắt khúc dư</b>: Tổng − Hiệu → còn 2 đoạn bằng nhau.", "<b>Cut off the extra</b>: Sum − Difference → two equal bars."),
        T("<b>Chia 2</b> → ra Số bé.", "<b>Divide by 2</b> → the smaller number."),
        T("<b>Số lớn</b> = Số bé + Hiệu. Kiểm tra: cộng lại có bằng Tổng không?", "<b>Larger</b> = Smaller + Difference. Check: do they add up to the Sum?"),
    ],
    "examples": [
        {
            "title": T("Cô làm mẫu: Chia kẹo", "Worked example: Sharing sweets"),
            "problem": T("Hai anh em có 24 viên kẹo, anh nhiều hơn em 6 viên. Mỗi người có bao nhiêu viên?",
                         "Two brothers have 24 sweets; the older has 6 more. How many does each have?"),
            "steps": [
                {**T("Vẽ sơ đồ: đoạn của Anh dài hơn đoạn của Em đúng 6 viên.", "Draw it: the older brother's bar is longer by exactly 6."),
                 "visual": bars([("Anh", [("?", 120, "#34d399"), ("6", 50, "#fbbf24")]), ("Em", [("?", 120, "#34d399")])], "Tổng = 24")},
                {**T("Cắt 6 viên dư đi: 24 − 6 = <b>18</b>. Bây giờ hai đoạn bằng nhau.", "Remove the extra 6: 24 − 6 = <b>18</b>. Now the bars are equal."),
                 "visual": bars([("Anh", [("?", 120, "#34d399"), ("✂", 50, "#e5e7eb")]), ("Em", [("?", 120, "#34d399")])], "Còn lại = 18")},
                {**T("Hai đoạn bằng nhau → mỗi đoạn: 18 : 2 = <b>9</b>. Em có 9 viên.", "Two equal bars → each is 18 ÷ 2 = <b>9</b>. Younger: 9."),
                 "visual": bars([("Anh", [("9", 120, "#34d399")]), ("Em", [("9", 120, "#34d399")])])},
                {**T("Anh có: 9 + 6 = <b>15</b> viên.", "Older: 9 + 6 = <b>15</b>."),
                 "visual": bars([("Anh", [("9", 120, "#34d399"), ("6", 50, "#fbbf24")]), ("Em", [("9", 120, "#34d399")])], "15 + 9 = 24 ✔")},
            ],
            "answer": T("Anh 15 viên, Em 9 viên.", "Older 15, younger 9."),
            "check": T("15 + 9 = 24 ✔ và 15 − 9 = 6 ✔.", "15 + 9 = 24 ✔ and 15 − 9 = 6 ✔."),
        },
        {
            "title": T("Cô làm mẫu: Tính ngược", "Worked example: Working backwards"),
            "problem": T("Nghĩ một số. Nhân số đó với 3 rồi cộng 5 thì được 26. Số đó là bao nhiêu?",
                         "Think of a number. Multiply by 3, then add 5, and you get 26. What is the number?"),
            "steps": [
                {**T("Viết đường đi xuôi: <b>?</b> → ×3 → … → +5 → <b>26</b>.", "Write the forward path: <b>?</b> → ×3 → … → +5 → <b>26</b>."),
                 "visual": arrow_chain(["?", "× 3", "…", "+ 5", "26"])},
                {**T("Đi ngược từ 26. Ngược của “+5” là “−5”: 26 − 5 = <b>21</b>.", "Go back from 26. The opposite of “+5” is “−5”: 26 − 5 = <b>21</b>."),
                 "visual": arrow_chain(["26", "− 5", "21"])},
                {**T("Ngược của “×3” là “:3”: 21 : 3 = <b>7</b>.", "The opposite of “×3” is “÷3”: 21 ÷ 3 = <b>7</b>."),
                 "visual": arrow_chain(["21", ": 3", "7"])},
            ],
            "answer": T("Số đó là 7.", "The number is 7."),
            "check": T("Thử xuôi: 7 × 3 = 21, 21 + 5 = 26 ✔.", "Forward check: 7 × 3 = 21, 21 + 5 = 26 ✔."),
        },
    ],
    "try": {
        "problem": T("Lan có một số nhãn vở. Lan cho bạn <b>một nửa</b>, sau đó mẹ cho thêm <b>5</b> cái thì Lan có <b>14</b> cái. Lúc đầu Lan có bao nhiêu nhãn vở?",
                     "Lan has some stickers. She gives away <b>half</b>, then Mum gives her <b>5</b> more, and now she has <b>14</b>. How many did she have at first?"),
        "opts_vi": ["16", "18", "19", "38"], "opts_en": ["16", "18", "19", "38"], "ans": 1,
        "hints": [
            T("Viết đường đi xuôi: ? → chia đôi → +5 → 14.", "Write the forward path: ? → halve → +5 → 14."),
            T("Đi ngược: ngược của “+5” là gì?", "Go backwards: what is the opposite of “+5”?"),
            T("14 − 5 = 9. Ngược của “chia đôi” là “nhân 2”.", "14 − 5 = 9. The opposite of “halve” is “× 2”."),
        ],
        "expl": T("14 − 5 = 9 (trước khi mẹ cho). 9 × 2 = <b>18</b> (trước khi chia đôi).", "14 − 5 = 9 (before Mum). 9 × 2 = <b>18</b> (before halving)."),
    },
    "mistakes": [
        {"wrong": T("Lấy Tổng − Hiệu rồi quên chia 2.", "Doing Sum − Difference but forgetting ÷ 2."),
         "fix": T("Nhìn sơ đồ: còn <b>2 đoạn</b> bằng nhau → phải chia 2.", "Look at the bars: <b>two</b> equal bars → divide by 2.")},
        {"wrong": T("Tính ngược nhưng vẫn giữ nguyên phép tính (26 + 5).", "Working backwards but keeping the same operation (26 + 5)."),
         "fix": T("Đi ngược thì đổi phép: + thành −, × thành :.", "Backwards means flip: + to −, × to ÷.")},
        {"wrong": T("Đi ngược sai thứ tự (chia trước, trừ sau).", "Undoing in the wrong order."),
         "fix": T("Làm ngược từ <b>bước cuối cùng</b> trở về.", "Undo starting from the <b>last step</b>.")},
    ],
    "vocab": [["sum", "tổng"], ["difference", "hiệu"], ["more than", "nhiều hơn"], ["bar model", "sơ đồ đoạn thẳng"],
              ["work backwards", "tính ngược"], ["half", "một nửa"]],
    "parent": T("Dùng kẹo hoặc que tính thật: đưa con 24 que, bảo “anh hơn em 6 que”. Để con tự cất 6 que ra rồi chia đôi phần còn lại — con sẽ tự hiểu công thức.",
                "Use real sweets or sticks: give 24 and say “older has 6 more”. Let your child set 6 aside and split the rest — they will discover the rule."),
}

# ============================== C4 ==============================
LESSONS["c4"] = {
    "hook": T(
        "🌳 Hàng rào dài 20 m, cứ 5 m trồng 1 cây, trồng ở cả hai đầu. Nhiều bạn trả lời ngay “4 cây” — nhưng <b>sai rồi</b>! Vì sao nhỉ? Hãy vẽ ra xem.",
        "🌳 A 20 m fence has a tree every 5 m, including both ends. Many kids answer “4 trees” at once — but that's <b>wrong</b>! Why? Let's draw it."),
    "goals": [
        T("Phân biệt <b>số khoảng</b> và <b>số cây</b> (số đoạn và số lần cưa).", "Tell <b>gaps</b> from <b>trees</b> (pieces from cuts)."),
        T("Hiểu <b>Quãng đường = Vận tốc × Thời gian</b> qua ý “mỗi giờ đi được bao nhiêu”.", "Understand <b>Distance = Speed × Time</b> as “how far each hour”."),
        T("Đổi đúng <b>giờ – phút</b>.", "Convert <b>hours – minutes</b> correctly."),
    ],
    "key": T(
        "Đếm <b>KHOẢNG</b> trước, rồi mới đếm <b>CÂY</b>.<br>🖐️ Giống bàn tay: 5 ngón tay có 4 khe.<br>Trồng cả 2 đầu: <b>Số cây = Số khoảng + 1</b>",
        "Count the <b>GAPS</b> first, then the <b>TREES</b>.<br>🖐️ Like your hand: 5 fingers, 4 gaps.<br>Trees at both ends: <b>Trees = Gaps + 1</b>"),
    "key_visual": trees_svg(5, "5 m", "20 m → 4 khoảng → 5 cây"),
    "method": [
        T("<b>Vẽ hình</b>: đoạn đường, cây, khúc gỗ… (vẽ thử với số nhỏ nếu số lớn quá).", "<b>Draw it</b>: road, trees, log… (try small numbers first if needed)."),
        T("<b>Tính số khoảng</b> = Độ dài : Khoảng cách.", "<b>Gaps</b> = Length ÷ Spacing."),
        T("<b>Xem 2 đầu</b>: cả 2 đầu có cây → +1; không đầu nào có → −1.", "<b>Check the ends</b>: both ends → +1; neither end → −1."),
        T("<b>Chuyển động</b>: mỗi giờ đi bao nhiêu km → nhân với số giờ.", "<b>Motion</b>: km per hour × number of hours."),
    ],
    "examples": [
        {
            "title": T("Cô làm mẫu: Trồng cây", "Worked example: Planting trees"),
            "problem": T("Đường dài 40 m, trồng cây cách đều 5 m, trồng cả hai đầu. Có bao nhiêu cây?",
                         "A 40 m road has a tree every 5 m, at both ends too. How many trees?"),
            "steps": [
                {**T("Thử với số nhỏ trước: đường 10 m → 2 khoảng → vẽ ra thấy <b>3 cây</b>. Vậy số cây nhiều hơn số khoảng 1.",
                     "Try a small case: 10 m → 2 gaps → drawing shows <b>3 trees</b>. Trees are one more than gaps."),
                 "visual": trees_svg(3, "5 m", "10 m → 2 khoảng → 3 cây")},
                T("Số khoảng của đường 40 m: 40 : 5 = <b>8</b> khoảng.", "Gaps on 40 m: 40 ÷ 5 = <b>8</b> gaps."),
                {**T("Trồng cả 2 đầu → số cây = 8 + 1 = <b>9</b> cây.", "Both ends → trees = 8 + 1 = <b>9</b>."),
                 "visual": trees_svg(9, "5", "40 m → 8 khoảng → 9 cây")},
            ],
            "answer": T("Có 9 cây.", "There are 9 trees."),
            "check": T("Đếm cây trên hình: đúng 9 cây ✔.", "Count the trees in the picture: exactly 9 ✔."),
        },
        {
            "title": T("Cô làm mẫu: Đi xe đạp", "Worked example: Cycling"),
            "problem": T("Xe đạp mỗi giờ đi được 12 km. Trong 2 giờ 30 phút, xe đi được bao nhiêu km?",
                         "A bike goes 12 km each hour. How far does it go in 2 hours 30 minutes?"),
            "steps": [
                {**T("Mỗi giờ 12 km → 2 giờ: 12 + 12 = 12 × 2 = <b>24 km</b>.", "12 km each hour → 2 hours: 12 × 2 = <b>24 km</b>."),
                 "visual": arrow_chain(["1 giờ: 12 km", "+", "1 giờ: 12 km", "=", "24 km"])},
                {**T("30 phút là <b>nửa giờ</b> → đi được một nửa của 12 km: 12 : 2 = <b>6 km</b>.", "30 minutes is <b>half an hour</b> → half of 12 km: <b>6 km</b>."),
                 "visual": arrow_chain(["½ giờ", "→", "6 km"])},
                T("Tổng: 24 + 6 = <b>30 km</b>.", "Total: 24 + 6 = <b>30 km</b>."),
            ],
            "answer": T("Xe đi được 30 km.", "The bike travels 30 km."),
            "check": None,
        },
    ],
    "try": {
        "problem": T("Bác thợ cưa khúc gỗ dài 6 m thành các đoạn 1 m. Mỗi lần cưa mất 4 phút. Bác cưa xong hết bao nhiêu phút?",
                     "A carpenter cuts a 6 m log into 1 m pieces. Each cut takes 4 minutes. How long does it take?"),
        "opts_vi": ["24 phút", "20 phút", "28 phút", "16 phút"], "opts_en": ["24 min", "20 min", "28 min", "16 min"], "ans": 1,
        "hints": [
            T("Khúc gỗ được chia thành bao nhiêu đoạn?", "How many pieces will the log be cut into?"),
            T("Vẽ khúc gỗ ra: 6 đoạn thì cần mấy nhát cưa? (Giống 6 cây có mấy khoảng.)", "Draw the log: 6 pieces need how many cuts? (Like 6 trees have how many gaps.)"),
        ],
        "expl": T("6 đoạn → chỉ cần 6 − 1 = 5 lần cưa. Thời gian: 5 × 4 = <b>20 phút</b>.", "6 pieces → only 6 − 1 = 5 cuts. Time: 5 × 4 = <b>20 minutes</b>."),
        "visual": log_svg(6),
    },
    "mistakes": [
        {"wrong": T("Lấy số khoảng làm số cây (quên +1).", "Using gaps as trees (forgetting +1)."),
         "fix": T("Vẽ thử với số nhỏ rồi đếm.", "Draw a small case and count.")},
        {"wrong": T("Khúc gỗ: lấy số đoạn làm số lần cưa.", "Log: using pieces as cuts."),
         "fix": T("Số lần cưa = Số đoạn − 1.", "Cuts = Pieces − 1.")},
        {"wrong": T("Coi 30 phút là 0,3 giờ.", "Treating 30 minutes as 0.3 hours."),
         "fix": T("1 giờ = 60 phút → 30 phút = nửa giờ.", "1 hour = 60 min → 30 min = half an hour.")},
    ],
    "vocab": [["distance", "quãng đường"], ["speed", "vận tốc"], ["time", "thời gian"], ["gap", "khoảng cách"],
              ["per hour", "mỗi giờ"], ["both ends", "hai đầu"]],
    "parent": T("Cho con xòe bàn tay đếm ngón và đếm khe. Khi đi đường, chỉ hàng cột điện và hỏi: <i>“Có mấy cột, mấy khoảng?”</i>",
                "Let your child count fingers vs gaps on their hand. On walks, point at lamp posts: <i>“How many posts? How many gaps?”</i>"),
}

# ============================== C5 ==============================
LESSONS["c5"] = {
    "hook": T(
        "✂️ Cắt bớt 4 góc của một tờ giấy hình vuông. <b>Chu vi</b> nhỏ đi, to ra hay giữ nguyên? Con hãy đoán trước, rồi cùng kiểm tra nhé!",
        "✂️ Cut a small square off each corner of a square sheet. Does the <b>perimeter</b> get smaller, bigger or stay the same? Guess first, then let's check!"),
    "goals": [
        T("Phân biệt <b>chu vi</b> (đường viền) và <b>diện tích</b> (phần mặt bên trong).", "Tell <b>perimeter</b> (the border) from <b>area</b> (the inside)."),
        T("Dùng mẹo <b>“dời cạnh”</b> cho hình bị cắt góc, hình bậc thang.", "Use the <b>“move the edges”</b> trick for cut-corner and step shapes."),
        T("<b>Đếm hình</b> theo thứ tự, không sót, không trùng.", "<b>Count shapes</b> in order — none missed, none twice."),
    ],
    "key": T(
        "🐜 <b>Chu vi</b> = quãng đường con kiến bò <b>một vòng quanh</b> hình (đơn vị cm).<br>🟦 <b>Diện tích</b> = số <b>ô vuông</b> phủ kín hình (đơn vị cm²).<br>Hình chữ nhật: Chu vi = (dài + rộng) × 2 &nbsp;•&nbsp; Diện tích = dài × rộng",
        "🐜 <b>Perimeter</b> = how far an ant walks <b>once around</b> the shape (cm).<br>🟦 <b>Area</b> = how many <b>unit squares</b> cover it (cm²).<br>Rectangle: Perimeter = (length + width) × 2 &nbsp;•&nbsp; Area = length × width"),
    "key_visual": grid_svg(4, 3),
    "method": [
        T("<b>Đánh số</b> các phần nhỏ nhất (1, 2, 3…).", "<b>Number</b> the smallest parts (1, 2, 3…)."),
        T("Đếm hình gồm <b>1 phần</b>.", "Count shapes made of <b>1 part</b>."),
        T("Đếm hình gồm <b>2 phần liền nhau</b>, rồi 3 phần…", "Count shapes of <b>2 neighbouring parts</b>, then 3…"),
        T("<b>Cộng lại</b> tất cả các nhóm.", "<b>Add</b> all the groups."),
    ],
    "examples": [
        {
            "title": T("Cô làm mẫu: Đếm đoạn thẳng", "Worked example: Counting segments"),
            "problem": T("Trên một đường thẳng có 4 điểm A, B, C, D. Có tất cả bao nhiêu đoạn thẳng?",
                         "Four points A, B, C, D lie on a line. How many segments are there?"),
            "steps": [
                {**T("Bắt đầu từ điểm A, nối sang bên phải: AB, AC, AD → <b>3</b> đoạn.", "Start at A, join to the right: AB, AC, AD → <b>3</b> segments."),
                 "visual": points_svg()},
                T("Từ điểm B (không quay lại A vì AB đã đếm): BC, BD → <b>2</b> đoạn.", "From B (don't go back to A — AB is counted): BC, BD → <b>2</b>."),
                T("Từ điểm C: CD → <b>1</b> đoạn. Điểm D không còn điểm nào bên phải.", "From C: CD → <b>1</b>. Nothing to the right of D."),
                T("Cộng lại: 3 + 2 + 1 = <b>6</b> đoạn.", "Add up: 3 + 2 + 1 = <b>6</b>."),
            ],
            "answer": T("Có 6 đoạn thẳng.", "There are 6 segments."),
            "check": T("Liệt kê: AB, AC, AD, BC, BD, CD — đúng 6 đoạn, không trùng ✔.", "List: AB, AC, AD, BC, BD, CD — 6, no repeats ✔."),
        },
        {
            "title": T("Cô làm mẫu: Hình vuông bị cắt góc", "Worked example: Cut-corner square"),
            "problem": T("Hình vuông cạnh 10 cm, cắt ở mỗi góc một hình vuông nhỏ cạnh 2 cm. Chu vi phần còn lại là bao nhiêu?",
                         "A 10 cm square has a 2 cm square cut from each corner. What is the new perimeter?"),
            "steps": [
                {**T("Nhìn mỗi góc bị cắt: mất 2 đoạn cạnh ngoài (2 cm + 2 cm) nhưng lại có thêm 2 đoạn cạnh đỏ bên trong (2 cm + 2 cm).",
                     "At each corner: we lose 2 outer pieces (2 cm + 2 cm) but gain 2 red inner pieces (2 cm + 2 cm)."),
                 "visual": notch_svg()},
                T("Mất bao nhiêu thì được thêm bấy nhiêu → cạnh chỉ <b>“dời chỗ”</b>, tổng độ dài không đổi.",
                  "What we lose, we gain back → the edges just <b>move</b>; the total length is the same."),
                T("Chu vi = chu vi hình vuông ban đầu = 10 × 4 = <b>40 cm</b>.", "Perimeter = original square's = 10 × 4 = <b>40 cm</b>."),
            ],
            "answer": T("Chu vi vẫn là 40 cm (diện tích thì nhỏ đi).", "The perimeter is still 40 cm (the area gets smaller)."),
            "check": None,
        },
    ],
    "try": {
        "problem": T("Hình chữ nhật có chu vi 36 cm, chiều dài hơn chiều rộng 4 cm. Tính <b>diện tích</b>.",
                     "A rectangle has perimeter 36 cm; its length is 4 cm more than its width. Find the <b>area</b>."),
        "opts_vi": ["80 cm²", "72 cm²", "77 cm²", "36 cm²"], "opts_en": ["80 cm²", "72 cm²", "77 cm²", "36 cm²"], "ans": 2,
        "hints": [
            T("Dài + Rộng = nửa chu vi = 36 : 2 = ?", "Length + Width = half the perimeter = 36 ÷ 2 = ?"),
            T("Đây là bài Tổng – Hiệu (Chuyên đề 3): Tổng 18, Hiệu 4.", "This is a sum–difference problem (Topic 3): sum 18, difference 4."),
            T("Rộng = (18 − 4) : 2 = 7. Dài = ? Rồi nhân lại.", "Width = (18 − 4) ÷ 2 = 7. Length = ? Then multiply."),
        ],
        "expl": T("Dài + Rộng = 18. Rộng = (18 − 4) : 2 = 7 cm, Dài = 11 cm. Diện tích = 11 × 7 = <b>77 cm²</b>.",
                  "L + W = 18. W = (18 − 4) ÷ 2 = 7 cm, L = 11 cm. Area = 11 × 7 = <b>77 cm²</b>."),
    },
    "mistakes": [
        {"wrong": T("Dùng cả chu vi làm Dài + Rộng.", "Using the full perimeter as Length + Width."),
         "fix": T("Dài + Rộng = <b>nửa</b> chu vi.", "Length + Width = <b>half</b> the perimeter.")},
        {"wrong": T("Viết đơn vị diện tích là cm.", "Writing area in cm."),
         "fix": T("Chu vi: cm • Diện tích: cm².", "Perimeter: cm • Area: cm².")},
        {"wrong": T("Đếm hình lung tung, bị sót hoặc trùng.", "Counting shapes randomly — missing or repeating."),
         "fix": T("Đếm theo nhóm: 1 phần → 2 phần → 3 phần.", "Count by groups: 1 part → 2 parts → 3 parts.")},
    ],
    "vocab": [["perimeter", "chu vi"], ["area", "diện tích"], ["rectangle", "hình chữ nhật"], ["square", "hình vuông"],
              ["length / width", "chiều dài / rộng"], ["triangle", "hình tam giác"]],
    "parent": T("Dùng giấy kẻ ô: cho con tô viền (chu vi) bằng bút đỏ và tô ô bên trong (diện tích) bằng bút xanh. Thử cắt góc giấy thật để con tự đo lại chu vi.",
                "Use squared paper: border in red (perimeter), inside squares in blue (area). Cut real paper corners and let your child re-measure."),
}

# ============================== C6 ==============================
LESSONS["c6"] = {
    "hook": T(
        "🎒 Trong túi tối om có 5 bi xanh và 4 bi đỏ. Phải bốc ít nhất mấy viên để <b>CHẮC CHẮN</b> có 1 bi đỏ? Bốc 1 viên có chắc không? Bốc 2 viên thì sao?",
        "🎒 A dark bag holds 5 blue and 4 red marbles. What is the fewest you must take to be <b>SURE</b> of getting a red one? Is 1 enough? What about 2?"),
    "goals": [
        T("Đếm số cách lập số bằng <b>ô trống</b> và <b>phép nhân</b>.", "Count how many numbers can be made using <b>empty boxes</b> and <b>multiplication</b>."),
        T("Nhớ: chữ số <b>0 không đứng đầu</b>.", "Remember: <b>0 can't be the first digit</b>."),
        T("Giải bài “chắc chắn” bằng <b>tình huống xui nhất</b>.", "Solve “for sure” problems using the <b>unluckiest case</b>."),
    ],
    "key": T(
        "🔢 <b>Lập số:</b> vẽ các ô trống, ghi số cách chọn vào từng ô, rồi <b>NHÂN</b> lại.<br>🍀 <b>Chắc chắn:</b> tưởng tượng mình <b>XUI NHẤT</b> — bốc hết những viên không mong muốn trước — rồi <b>+1</b>.",
        "🔢 <b>Making numbers:</b> draw empty boxes, write how many choices each has, then <b>MULTIPLY</b>.<br>🍀 <b>For sure:</b> imagine you are <b>as unlucky as possible</b> — take all the unwanted ones first — then <b>+1</b>."),
    "key_visual": slots([("Chục", 2), ("Đơn vị", 2)]),
    "method": [
        T("<b>Vẽ ô trống</b> cho mỗi chữ số: __ __ (chục, đơn vị).", "<b>Draw a box</b> for each digit: __ __ (tens, ones)."),
        T("Điền <b>ô khó nhất trước</b> (hàng đầu không được là 0).", "Fill the <b>hardest box first</b> (the first digit can't be 0)."),
        T("Mỗi ô sau <b>bớt đi</b> chữ số đã dùng (nếu đề nói “khác nhau”).", "Each next box <b>loses</b> the digits already used (if “different”)."),
        T("<b>Nhân</b> các số trong ô. Kiểm tra bằng cách liệt kê nếu ít.", "<b>Multiply</b> the box numbers. List them to check if small."),
    ],
    "examples": [
        {
            "title": T("Cô làm mẫu: Lập số có chữ số 0", "Worked example: Numbers with a 0"),
            "problem": T("Từ các chữ số 0, 2, 5 lập được bao nhiêu số có 2 chữ số khác nhau?",
                         "Using digits 0, 2, 5, how many 2-digit numbers with different digits can you make?"),
            "steps": [
                T("Vẽ 2 ô: <b>Chục</b> và <b>Đơn vị</b>.", "Draw 2 boxes: <b>Tens</b> and <b>Ones</b>."),
                T("Hàng chục <b>không được là 0</b> → chỉ chọn 2 hoặc 5 → <b>2 cách</b>.", "Tens <b>can't be 0</b> → only 2 or 5 → <b>2 ways</b>."),
                T("Hàng đơn vị: còn 2 chữ số chưa dùng (có thể là 0) → <b>2 cách</b>.", "Ones: 2 unused digits left (0 is allowed) → <b>2 ways</b>."),
                {**T("Nhân lại: 2 × 2 = <b>4</b> số.", "Multiply: 2 × 2 = <b>4</b> numbers."),
                 "visual": slots([("Chục", 2), ("Đơn vị", 2)])},
            ],
            "answer": T("Lập được 4 số.", "4 numbers."),
            "check": T("Liệt kê bằng sơ đồ cây: 20, 25, 50, 52 — đúng 4 số ✔.", "List with a tree: 20, 25, 50, 52 — exactly 4 ✔."),
            "check_visual": tree_list([("2", ["0", "5"]), ("5", ["0", "2"])]),
        },
        {
            "title": T("Cô làm mẫu: Bốc bi chắc chắn", "Worked example: Sure to get red"),
            "problem": T("Túi có 5 bi xanh, 4 bi đỏ. Bốc ít nhất mấy viên để chắc chắn có 1 bi đỏ?",
                         "A bag has 5 blue, 4 red marbles. Fewest to be sure of 1 red?"),
            "steps": [
                {**T("Tưởng tượng xui nhất: con bốc trúng <b>toàn bi xanh</b> trước — hết cả 5 viên xanh.", "Unluckiest case: you pick <b>only blue</b> first — all 5 blue."),
                 "visual": marbles("🔵🔵🔵🔵🔵", "5 viên rồi vẫn chưa có bi đỏ 😢")},
                {**T("Trong túi chỉ còn bi đỏ → bốc thêm <b>1</b> viên nữa là chắc chắn đỏ.", "Only red marbles remain → <b>1</b> more is surely red."),
                 "visual": marbles("🔵🔵🔵🔵🔵 + 🔴", "5 + 1 = 6 viên")},
            ],
            "answer": T("Ít nhất 6 viên.", "At least 6 marbles."),
            "check": T("Bốc 5 viên thì có thể toàn xanh → chưa chắc. 6 viên thì chắc chắn ✔.", "With 5 you might get all blue → not sure. With 6 you're sure ✔."),
        },
    ],
    "try": {
        "problem": T("Hộp có 7 bi xanh, 6 bi đỏ, 5 bi vàng. Bốc ít nhất mấy viên để chắc chắn có <b>đủ cả 3 màu</b>?",
                     "A box has 7 blue, 6 red, 5 yellow marbles. Fewest to be sure of <b>all 3 colours</b>?"),
        "opts_vi": ["3", "13", "14", "18"], "opts_en": ["3", "13", "14", "18"], "ans": 2,
        "hints": [
            T("Xui nhất là con bốc được rất nhiều mà vẫn chỉ có <b>2 màu</b>.", "Unluckiest: you take lots but still only have <b>2 colours</b>."),
            T("Hai màu nào có nhiều bi nhất? Bốc hết 2 màu đó là bao nhiêu viên?", "Which two colours have the most? How many if you take them all?"),
        ],
        "expl": T("Xui nhất: bốc hết 7 xanh + 6 đỏ = 13 viên (mới 2 màu). Bốc thêm 1 viên chắc chắn là vàng → <b>14</b> viên.",
                  "Unluckiest: all 7 blue + 6 red = 13 (only 2 colours). One more must be yellow → <b>14</b>."),
    },
    "mistakes": [
        {"wrong": T("Cho chữ số 0 đứng đầu (ví dụ “05”).", "Putting 0 first (like “05”)."),
         "fix": T("Điền hàng đầu tiên trước và bỏ số 0 ra.", "Fill the first place first, leaving out 0.")},
        {"wrong": T("Cộng số cách thay vì nhân.", "Adding the choices instead of multiplying."),
         "fix": T("Mỗi ô là một lần chọn nối tiếp → nhân.", "Each box is a step in a row → multiply.")},
        {"wrong": T("Bài “chắc chắn” quên +1, hoặc bốc hết màu ít bi nhất.", "Forgetting +1, or emptying the smallest colour."),
         "fix": T("Xui nhất = lấy hết các màu <b>nhiều nhất</b> không mong muốn, rồi +1.", "Unluckiest = take all of the <b>biggest</b> unwanted groups, then +1.")},
    ],
    "vocab": [["digit", "chữ số"], ["different", "khác nhau"], ["ways", "cách"], ["at least", "ít nhất"],
              ["for sure", "chắc chắn"], ["worst case", "trường hợp xấu nhất"]],
    "parent": T("Chơi thật với bi hoặc kẹo màu trong túi kín. Hỏi con: <i>“Nếu con xui nhất thì sao?”</i>. Với bài lập số, cho con viết sơ đồ cây ra giấy để tự kiểm tra.",
                "Play with real marbles or coloured sweets in a closed bag. Ask: <i>“What if you're as unlucky as possible?”</i>. For number problems, let them draw a tree to check."),
}
